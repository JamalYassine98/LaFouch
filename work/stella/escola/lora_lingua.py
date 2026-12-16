"""LoRA da língua real (Gemma 4 E4B, passo 3 — pedido traco-1216-114313-877, dono 16/12 11:42).

Ensina a frase SUJA do cliente -> a frase LIMPA, no molde de chat do Gemma:
  system = o "pedido" de intelecto/base/lingua-real/01-escrever-do-jeito-certo.json
  user   = 'Língua: <português|espanhol>\\nFala: <suja>'        (supergerar.gerar_real, parte='treino')
  modelo = {"frase_limpa": "<limpa>", "duvida": ""}
Perda SÓ na resposta (o modelo só calcula as palavras da resposta: logits_to_keep).
Textos de 700 tokens (exemplos inteiros juntados até 700), lote efetivo FIXO = ACUM textos por passo.

Adapta-se sozinho ao dono usar a placa:
  (a) normal: tudo do texto na placa;
  No Windows a placa é virtual e NÃO dá OOM sozinha (empurra memória para a RAM e tudo trava): o treino se dá
  um TETO pelo nvidia-smi (classe Teto) e, no APERTO (placa lotada ou micro-passo 4x mais lento), o teto cai
  ao tamanho do modo leve — passar do teto dá o OOM de verdade que liga (b) e (c).
  (b) faltou memória (OOM): limpa o cache, espera, refaz o MESMO micro-passo (o acumulado fica certo);
  (c) continuou faltando: modo LEVE — a tabela de palavras (embed_tokens, que é também a lm_head) vai
      para a RAM e a conta da saída roda na CPU (1,25 GB a menos na placa); volta ao normal quando
      torch.cuda.mem_get_info mostrar que a memória livrou;
  (d) estado completo (adaptador, otimizador, agendador, passo) salvo a cada SALVA_MIN minutos;
      ao abrir de novo, RETOMA do último ponto.
Parada: a cada AVALIA passos mede a perda na parte 'prova' (nunca treinada), guarda o MELHOR e para
depois de PACIENCIA medidas sem melhorar.

Rodar com o Python do venv do PC (Windows), o arquivo pelo caminho \\\\wsl.localhost\\Ubuntu\\...:
  vigia [opções do treina]   (o treino real: se cair, abre de novo e retoma sozinho)
  treina [--saida DIR] [--max-passos K] [--avalia N] [--n-prova N] [--salva-min M] [--volta-seg S]
  ocupa GB SEG          (a prova do dono usando a placa: ocupa memória e solta)
  prova adapta|mata     (as provas do passo 3; orquestram filhos e esperam por eles)
A carga só de texto vem de carga.py do passo 2 (importada, não copiada).
"""
import os, sys, json, time, math, gc, random, argparse, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = r"D:\LaFouch\Stella\escola\intelecto\lora\lingua-real"   # D:\Stella está vazia: a Stella mora em D:\LaFouch\Stella
PASSO2 = r"D:\LaFouch\Stella\escola\intelecto\candidatos\lora-passo2"
PEDIDO = os.path.join(AQUI, 'intelecto', 'base', 'lingua-real', '01-escrever-do-jeito-certo.json')
COLHEITA = os.path.join(AQUI, 'intelecto', 'colheita')
SEQ, ACUM, LR, EPOCAS, AQUECE = 700, 8, 2e-4, 2, 20
TENTATIVAS, ESPERA = 3, 5          # (b): quantas vezes refaz no mesmo modo e quanto espera (s)
GB = 1024 ** 3


def gb(x): return round(x / GB, 3)


class Log:
    def __init__(self, arq): os.makedirs(os.path.dirname(arq), exist_ok=True); self.f = open(arq, 'a', encoding='utf-8')
    def __call__(self, *a):
        s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True); self.f.write(s + '\n'); self.f.flush()


def ram_livre():
    import ctypes
    class M(ctypes.Structure):
        _fields_ = [('l', ctypes.c_ulong), ('c', ctypes.c_ulong), ('total', ctypes.c_ulonglong), ('livre', ctypes.c_ulonglong)] + [('x%d' % i, ctypes.c_ulonglong) for i in range(5)]
    m = M(); m.l = ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return gb(m.livre), gb(m.total)


def smi():
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total', '--format=csv,noheader'], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e: return 'ERRO %r' % e


def smi_mib():
    try: return int(smi().split(',')[0].split()[0])
    except Exception: return None


class Teto:
    """No Windows (WDDM) a placa é virtual: quando outro programa pega memória, NÃO vem erro — o sistema empurra
    memória para a RAM e tudo fica lento (o jogo do dono também). Por isso o treino se dá um TETO: o que a placa
    tem menos o que os OUTROS usam (nvidia-smi, que vê todos) menos uma folga. Passou do teto = OOM de verdade
    (set_per_process_memory_fraction) -> (b) -> (c). Medido antes de cada micro-passo."""
    base = ctx = None; total = None; folga = 300; cheia = 1024; outros = teto = livre = lixo = 0; lotada = aperto = False
    leve_mib = 3900      # o que o modo leve precisa (medido sozinho: pico 3,395 GB alocado, 3,51 reservado; + folga)

    @staticmethod
    def ajusta(sem_teto=False):
        import torch
        u = smi_mib()
        if u is None or Teto.ctx is None: return
        Teto.outros = max(0, u - (torch.cuda.memory_reserved() >> 20) - Teto.ctx)
        Teto.livre = Teto.total - Teto.outros - Teto.folga          # o teto que a conta do nvidia-smi dá
        # APERTO: placa LOTADA (o Windows já empurra memória para a RAM e o nvidia-smi para perto do limite, então
        # "outros" sai menor do que é) ou micro-passo muito lento (sinal do mesmo empurra-empurra). No aperto o teto
        # cai para o que o modo leve precisa: o normal dá OOM (b) e passa ao leve (c). Sai do aperto na volta (c).
        Teto.lotada = u >= Teto.total - Teto.cheia
        if Teto.lotada: Teto.aperto = True
        # lixo = pedaço da placa que o cache não consegue devolver (fragmentação; parado, o Windows o tira sem custo)
        Teto.teto = min(Teto.livre, Teto.leve_mib + Teto.lixo) if Teto.aperto else Teto.livre
        torch.cuda.set_per_process_memory_fraction(1.0 if sem_teto else max(0.05, min(1.0, Teto.teto / Teto.total)))


# ---------------- os dados ----------------
def dados(tok, log):
    """Gera (uma vez, guardado em SAIDA/dados.pt) os textos de 700 tokens do treino e da prova."""
    import torch
    arq = os.path.join(SAIDA, 'dados.pt')
    if os.path.exists(arq): return torch.load(arq)
    sys.path.insert(0, AQUI); import supergerar
    sistema = json.load(open(PEDIDO, encoding='utf-8'))['pedido']
    tr = supergerar.gerar_real(10 ** 6, COLHEITA, semente=1, parte='treino')
    pv = supergerar.gerar_real(10 ** 6, COLHEITA, semente=2, parte='prova')
    comum = {x['gabarito']['frase_limpa'] for x in tr} & {x['gabarito']['frase_limpa'] for x in pv}
    log('dados: gerar_real treino %d exemplos, prova %d exemplos, frases limpas em comum %d' % (len(tr), len(pv), len(comum)))
    assert not comum, 'a prova vazou para o treino'

    def exemplo(x, mostra=False):
        msgs = [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': x['frase']}]
        resp = json.dumps({'frase_limpa': x['gabarito']['frase_limpa'], 'duvida': ''}, ensure_ascii=False)
        cheio = tok.apply_chat_template(msgs + [{'role': 'assistant', 'content': resp}], tokenize=False)
        p = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)
        if not cheio.startswith(p): p = cheio[:cheio.rfind(resp)]
        if mostra: log('molde de um exemplo (a perda conta só a parte depois de [[RESPOSTA]]):\n' + p + '[[RESPOSTA]]' + cheio[len(p):])
        a = tok(p, add_special_tokens=False)['input_ids']; b = tok(cheio[len(p):], add_special_tokens=False)['input_ids']
        return a, b

    def junta(lst):
        seqs, ids, msk = [], [], []
        for k, x in enumerate(lst):
            a, b = exemplo(x, mostra=(k == 0 and lst is tr))
            if len(a) + len(b) > SEQ: continue
            if len(ids) + len(a) + len(b) > SEQ: seqs.append((torch.tensor(ids, dtype=torch.int32), torch.tensor(msk))); ids, msk = [], []
            ids += a + b; msk += [False] * len(a) + [True] * len(b)
        if ids: seqs.append((torch.tensor(ids, dtype=torch.int32), torch.tensor(msk)))
        return seqs
    d = {'treino': junta(tr), 'prova': junta(pv), 'n_treino': len(tr), 'n_prova': len(pv)}
    log('dados: %d textos de treino (até %d tokens, média %.0f) e %d textos de prova' % (
        len(d['treino']), SEQ, sum(len(s[0]) for s in d['treino']) / len(d['treino']), len(d['prova'])))
    torch.save(d, arq); return d


# ---------------- o modelo e o modo leve ----------------
class Modo:
    leve = False; w32 = None; emb = None; head = None; pad = 0


def preparar_modo(m, log):
    """Prende a tabela de palavras (embed_tokens = lm_head, amarradas) a duas formas de rodar: na placa (normal) ou na CPU (leve)."""
    import torch, types
    import torch.nn.functional as F
    from accelerate.hooks import remove_hook_from_module
    emb, head = m.model.language_model.embed_tokens, m.lm_head
    log('embed_tokens e lm_head amarradas (o mesmo peso):', emb.weight is head.weight)
    for x in (emb, head): remove_hook_from_module(x)
    Modo.emb, Modo.head = emb, head
    Modo.w32 = emb.weight.detach().to('cpu', torch.float32)        # cópia da RAM (2,7 GB) que o modo leve usa
    Modo.pad = m.config.get_text_config().pad_token_id
    escala = torch.tensor(emb.scalar_embed_scale, dtype=torch.bfloat16)

    def f_emb(self, ids):
        if not Modo.leve: return F.embedding(ids, self.weight) * self.embed_scale.to(self.weight.dtype)
        return (F.embedding(ids.cpu(), Modo.w32).to(torch.bfloat16) * escala).to(ids.device)

    def f_head(self, h):
        if not Modo.leve: return F.linear(h, self.weight)
        return F.linear(h.to('cpu', torch.float32), Modo.w32).to(h.device, torch.bfloat16)
    emb.forward = types.MethodType(f_emb, emb); head.forward = types.MethodType(f_head, head)


def vai_leve(log, motivo):
    import torch
    if Modo.leve: return
    pad = Modo.pad   # o Gemma lê a linha do PAD direto do peso (modeling_gemma4: pad_embedding); só ela fica na placa
    antes = torch.cuda.memory_allocated()
    Modo.emb.weight.data = Modo.w32[:pad + 1].to('cuda', torch.bfloat16); Modo.leve = True
    gc.collect(); torch.cuda.empty_cache()
    Teto.lixo = (torch.cuda.memory_reserved() - torch.cuda.memory_allocated()) >> 20
    log('MODO LEVE (c): %s | a tabela de palavras foi para a RAM, a saída roda na CPU | alocado %s -> %s GB (reservado que não volta: %d MiB)' % (
        motivo, gb(antes), gb(torch.cuda.memory_allocated()), Teto.lixo))

def vai_normal(log, motivo):
    import torch
    try: Modo.emb.weight.data = Modo.w32.to('cuda', torch.bfloat16)
    except torch.cuda.OutOfMemoryError:
        gc.collect(); torch.cuda.empty_cache(); log('tentou voltar ao normal, ainda falta memória: segue LEVE'); return False
    Modo.leve = False
    log('VOLTA AO NORMAL: %s | placa livre %s GB | alocado %s GB' % (motivo, gb(torch.cuda.mem_get_info()[0]), gb(torch.cuda.memory_allocated())))
    return True


def carregar(log):
    import torch
    sys.path.insert(0, PASSO2); import carga
    m = carga.carregar(log); carga.ple_para_cpu(m, log)
    m.config.use_cache = False
    for p in m.parameters(): p.requires_grad_(False)
    preparar_modo(m, log)
    m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant': False})
    m.enable_input_require_grads()     # sem prepare_model_for_kbit_training (estoura a placa: passo 2)
    from peft import LoraConfig, get_peft_model
    pm = get_peft_model(m, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, bias='none', task_type='CAUSAL_LM',
                                      target_modules=r'.*language_model.*\.(q_proj|k_proj|v_proj|o_proj)'))
    log('LoRA r=16 q/k/v/o: %d parâmetros treináveis | placa alocado %s GB | RAM livre/total %s GB' % (
        sum(p.numel() for p in pm.parameters() if p.requires_grad), gb(torch.cuda.memory_allocated()), ram_livre()))
    return pm


def perda(pm, ids, msk):
    """Soma da perda nas palavras da resposta e quantas são (o modelo só calcula a saída nelas)."""
    import torch
    import torch.nn.functional as F
    ids = ids.long(); pos = msk[1:].nonzero().squeeze(1)              # a posição j prevê a palavra j+1 (da resposta)
    with torch.autocast('cuda', dtype=torch.bfloat16):
        out = pm(input_ids=ids[None].cuda(), logits_to_keep=pos.cuda(), use_cache=False)
    return F.cross_entropy(out.logits[0].float(), ids[pos + 1].cuda(), reduction='sum'), len(pos)


# ---------------- o treino ----------------
def treina(a):
    import torch
    from peft import get_peft_model_state_dict, set_peft_model_state_dict
    os.makedirs(a.saida, exist_ok=True); log = Log(os.path.join(a.saida, 'treino.log'))
    log('==== abre (pid %d) saida=%s | SEQ %d ACUM %d (lote efetivo fixo) LR %g EPOCAS %d | avalia a cada %d passos em %d textos da prova | salva a cada %.2f min | volta-seg %d' % (
        os.getpid(), a.saida, SEQ, ACUM, LR, EPOCAS, a.avalia, a.n_prova, a.salva_min, a.volta_seg))
    Teto.base = smi_mib(); log('placa antes:', smi(), '| RAM livre/total', ram_livre())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(carga_pasta())
    d = dados(tok, log); tr, pv = d['treino'], d['prova'][:a.n_prova]
    pm = carregar(log); pm.train()
    torch.cuda.synchronize(); torch.cuda.empty_cache()
    Teto.total = torch.cuda.get_device_properties(0).total_memory >> 20
    Teto.ctx = max(0, smi_mib() - Teto.base - (torch.cuda.memory_reserved() >> 20)); Teto.ajusta()
    log('teto da placa: total %d MiB, outros programas %d MiB, contexto do treino %d MiB, folga %d MiB -> teto %d MiB' % (Teto.total, Teto.outros, Teto.ctx, Teto.folga, Teto.teto))
    params = [p for p in pm.parameters() if p.requires_grad]
    import bitsandbytes as bnb
    opt = bnb.optim.AdamW8bit(params, lr=LR, weight_decay=0.0)
    por_epoca = len(tr) // ACUM; total = por_epoca * EPOCAS
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / AQUECE) * 0.5 * (1 + math.cos(math.pi * min(s, total) / total)))
    est = {'passo': 0, 'hist': [], 'melhor': None, 'sem_melhora': 0, 'perda': None}
    arq_est = os.path.join(a.saida, 'estado.pt')
    if os.path.exists(arq_est):
        e = torch.load(arq_est, weights_only=False)
        set_peft_model_state_dict(pm, e['lora']); opt.load_state_dict(e['opt']); sched.load_state_dict(e['sched']); est = e['est']
        log('RETOMADO (d) do último ponto: passo %d, perda do passo %s, medidas da prova %s, melhor %s' % (est['passo'], est['perda'], est['hist'], est['melhor']))
    log('treino: %d textos = %d passos por época x %d épocas = %d passos' % (len(tr), por_epoca, EPOCAS, total))

    def salva(porque):
        tmp = arq_est + '.tmp'
        torch.save({'lora': get_peft_model_state_dict(pm), 'opt': opt.state_dict(), 'sched': sched.state_dict(), 'est': est}, tmp)
        os.replace(tmp, arq_est); log('SALVO (d) estado no passo %d, perda %s (%s)' % (est['passo'], est['perda'], porque))

    ultimo_olhar = time.time(); pico_normal = [None]; tempos = {False: [], True: []}

    def micro(ids, msk, n_tok, treinar):
        """Um micro-passo com (b) e (c): nunca perde o passo, nunca morre."""
        nonlocal ultimo_olhar
        tent = 0; sem_teto = False
        while True:
            Teto.ajusta(sem_teto)
            if Modo.leve and time.time() - ultimo_olhar >= a.volta_seg:      # (c) voltar ao normal?
                ultimo_olhar = time.time()
                livre = Teto.livre * 2 ** 20 - torch.cuda.memory_allocated(); livre_mgi = torch.cuda.mem_get_info()[0]
                precisa = (pico_normal[0] or 6.4 * GB) - torch.cuda.memory_allocated() + 0.3 * GB
                log('olhando a placa (modo leve): outros %d MiB%s, livre pela conta do nvidia-smi %s GB (mem_get_info diz %s GB: no Windows ele não vê os outros programas), o normal precisa %s GB' % (
                    Teto.outros, ' (placa LOTADA)' if Teto.lotada else '', gb(livre), gb(livre_mgi), gb(precisa)))
                if livre >= precisa and not Teto.lotada: Teto.aperto = False; Teto.ajusta(); vai_normal(log, 'a memória livrou')
            t = time.time()
            try:
                if not Modo.leve: torch.cuda.reset_peak_memory_stats()
                if treinar:
                    s, n = perda(pm, ids, msk); (s / n_tok).backward()
                else:
                    with torch.no_grad(): s, n = perda(pm, ids, msk)
                torch.cuda.synchronize(); dt = time.time() - t
                if not Modo.leve: pico_normal[0] = max(pico_normal[0] or 0, torch.cuda.max_memory_reserved())
                tn = sorted(tempos[False][-50:])
                if treinar and not Modo.leve and len(tn) >= 8 and dt > 4 * tn[len(tn) // 2] and not Teto.aperto:
                    Teto.aperto = True; log('APERTO: micro-passo de %.1f s contra %.2f s de costume — o Windows está empurrando a memória da placa (outro programa usando)' % (dt, tn[len(tn) // 2]))
                if treinar: tempos[Modo.leve].append(dt)
                return s.item(), n, dt
            except torch.cuda.OutOfMemoryError as e:
                erro = str(e).split('\n')[0][:200]
            s = n = None                                       # fora do except: o erro (e o que ele segurava na placa) já foi solto
            for p in params: p.grad = None                     # descarta só ESTE micro-passo
            gc.collect(); torch.cuda.empty_cache(); tent += 1
            log('OOM (b) tentativa %d no modo %s: %s | outros programas %d MiB, teto %d MiB%s' % (tent, 'LEVE' if Modo.leve else 'normal', erro, Teto.outros, Teto.teto, ' (placa LOTADA)' if Teto.lotada else ''))
            if not Modo.leve and tent >= TENTATIVAS: vai_leve(log, 'OOM %d vezes seguidas' % tent); tent = 0; ultimo_olhar = time.time(); continue
            if Modo.leve and tent >= TENTATIVAS:      # nem o leve cabe no teto: este micro-passo roda sem teto (o Windows empresta RAM; lento, mas não para)
                sem_teto = True; log('LEVE sem teto neste micro-passo: o Windows empresta RAM à placa; segue devagar, sem parar')
            time.sleep(ESPERA)

    def mede_prova():
        pm.eval(); s = n = 0
        for ids, msk in pv: x, k, _ = micro(ids, msk, 1, False); s += x; n += k
        pm.train(); return s / n

    if a.comeca_leve: vai_leve(log, 'pedido --comeca-leve (só para medir)')
    acum = [torch.zeros_like(p, dtype=torch.float32) for p in params]
    ult_salva = time.time(); feitos = 0
    while est['passo'] < total and est['sem_melhora'] < PACIENCIA and feitos < a.max_passos:
        passo = est['passo']; ep, i0 = divmod(passo, por_epoca)
        ordem = random.Random(1000 + ep).sample(range(len(tr)), len(tr))
        lote = [tr[j] for j in ordem[i0 * ACUM:(i0 + 1) * ACUM]]
        n_tok = sum(int(m[1:].sum()) for _, m in lote); soma = 0; t0 = time.time(); modos = []
        for k, (ids, msk) in enumerate(lote):
            x, _, dt = micro(ids, msk, n_tok, True); soma += x; modos.append('L' if Modo.leve else 'N')
            for g, p in zip(acum, params): g += p.grad.float(); p.grad = None       # o acumulado só cresce com micro-passo inteiro
            log('  passo %d micro %d/%d [%s] %.2f s | pico placa %s GB (reservado %s) | outros programas %d MiB, teto %d MiB%s' % (
                passo + 1, k + 1, ACUM, 'LEVE' if Modo.leve else 'normal', dt, gb(torch.cuda.max_memory_allocated()), gb(torch.cuda.max_memory_reserved()), Teto.outros, Teto.teto, (' (placa LOTADA)' if Teto.lotada else '') + (' APERTO' if Teto.aperto else '')))
        for g, p in zip(acum, params): p.grad = g.to(p.dtype)
        torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
        for g in acum: g.zero_()
        gc.collect(); torch.cuda.empty_cache()           # não segura memória à toa entre passos: a placa é do dono também
        est['passo'] += 1; est['perda'] = round(soma / n_tok, 4); feitos += 1
        log('passo %d ok: perda %.4f | %d tokens de resposta | %.1f s/passo (%d textos de %d) modos %s | época %d' % (
            est['passo'], est['perda'], n_tok, time.time() - t0, ACUM, SEQ, ''.join(modos), ep + 1))
        if est['passo'] % a.avalia == 0:
            t = time.time(); pp = round(mede_prova(), 4); est['hist'].append([est['passo'], pp])
            if est['melhor'] is None or pp < est['melhor'][1]:
                est['melhor'] = [est['passo'], pp]; est['sem_melhora'] = 0
                pm.save_pretrained(os.path.join(a.saida, 'melhor'))
                json.dump({'passo': est['passo'], 'perda_prova': pp}, open(os.path.join(a.saida, 'melhor', 'melhor.json'), 'w'))
                log('MEDIDA da prova no passo %d: perda %.4f (%d textos, %.1f s) — MELHOR, adaptador guardado em %s' % (est['passo'], pp, len(pv), time.time() - t, os.path.join(a.saida, 'melhor')))
            else:
                est['sem_melhora'] += 1
                log('MEDIDA da prova no passo %d: perda %.4f — sem melhora %d/%d (melhor %s)' % (est['passo'], pp, est['sem_melhora'], PACIENCIA, est['melhor']))
            salva('depois da medida')
        elif time.time() - ult_salva >= a.salva_min * 60: salva('a cada %.2f min' % a.salva_min); ult_salva = time.time()
    md = lambda l: ('%.2f' % (sum(l) / len(l))) if l else '-'
    log('FIM desta rodada: passo %d | micro-passos normal %d (média %s s) · leve %d (média %s s) | pico normal %s GB | motivo: %s' % (
        est['passo'], len(tempos[False]), md(tempos[False]), len(tempos[True]), md(tempos[True]), gb(pico_normal[0] or 0),
        'parada pela prova (%d sem melhora)' % PACIENCIA if est['sem_melhora'] >= PACIENCIA else 'fim das épocas' if est['passo'] >= total else 'max-passos %d' % a.max_passos))


def carga_pasta():
    sys.path.insert(0, PASSO2); import carga; return carga.PASTA


PACIENCIA = 3


# ---------------- a prova: o dono usando a placa ----------------
def ocupa(gbs, seg, arq):
    import torch
    log = Log(arq); blocos = []; t = time.time()
    log('OCUPADOR (pid %d) quer %.1f GB por %d s | placa livre %s GB' % (os.getpid(), gbs, seg, gb(torch.cuda.mem_get_info()[0])))
    while len(blocos) * 0.125 < gbs and time.time() - t < 180:
        try: blocos.append(torch.zeros(int(0.125 * GB), dtype=torch.uint8, device='cuda'))
        except torch.cuda.OutOfMemoryError: time.sleep(0.1)
    log('OCUPADOR segura %.2f GB (em %.1f s) | placa livre %s GB | nvidia-smi %s' % (len(blocos) * 0.125, time.time() - t, gb(torch.cuda.mem_get_info()[0]), smi()))
    t = time.time()
    while time.time() - t < seg:          # como um jogo: USA a memória o tempo todo (o Windows não pode empurrá-la para a RAM)
        for b in blocos: b.add_(1)
        torch.cuda.synchronize(); time.sleep(0.2)
    del blocos; torch.cuda.empty_cache()
    log('OCUPADOR SOLTOU | placa livre %s GB' % gb(torch.cuda.mem_get_info()[0]))


def matar(p):
    """O python do venv no Windows é um lançador que abre outro python: mata a árvore inteira."""
    subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True); p.wait()


def espera_linha(arq, texto, desde, limite):
    t = time.time()
    while time.time() - t < limite:
        if os.path.exists(arq):
            s = open(arq, encoding='utf-8').read()[desde:]
            if s.count(texto): return True
        time.sleep(1)
    return False


def prova(a):
    pasta = os.path.join(SAIDA, 'prova-passo3'); os.makedirs(pasta, exist_ok=True)
    log = Log(os.path.join(pasta, 'orquestra.log')); arq = os.path.join(pasta, 'treino.log')
    eu = [sys.executable, os.path.abspath(__file__)]
    base = eu + ['treina', '--saida', pasta, '--avalia', str(a.avalia), '--n-prova', str(a.n_prova), '--volta-seg', str(a.volta_seg)]
    desde = os.path.getsize(arq) if os.path.exists(arq) else 0; t_ini = time.time()
    if a.qual == 'adapta':
        t = subprocess.Popen(base + ['--max-passos', str(a.max_passos), '--salva-min', '99'])
        log('adapta: treino pid %d; espero o 1o passo inteiro' % t.pid)
        espera_linha(arq, 'passo ', desde, 400); espera_linha(arq, ' ok: perda', desde, 400)
        o = subprocess.Popen(eu + ['ocupa', str(a.gb), str(a.seg), os.path.join(pasta, 'ocupador.log')])
        log('adapta: ocupador pid %d (%.1f GB por %d s)' % (o.pid, a.gb, a.seg))
        for p, nome, lim in ((o, 'ocupador', a.seg + 120), (t, 'treino', 480)):     # a prova não pode passar do tempo da sessão
            try: p.wait(timeout=max(10, lim - (time.time() - t_ini))); log('adapta: %s terminou (%d)' % (nome, p.returncode))
            except subprocess.TimeoutExpired: matar(p); log('adapta: %s PASSOU DO TEMPO da prova (%d s) e foi parado' % (nome, lim))
    elif a.qual == 'mata':
        def mata(t):
            log('mata: espero um SALVO e mais um micro-passo')
            espera_linha(arq, 'SALVO (d)', desde, 500); d2 = os.path.getsize(arq); espera_linha(arq, ' micro ', d2, 200)
            matar(t); log('mata: MATEI o treino (pid %d, taskkill /F /T) no meio de um passo' % t.pid)
        vigia(base + ['--max-passos', str(a.max_passos), '--salva-min', '0'], log, mata)


def vigia(cmd, log, mata=None):
    """(d) sozinho: abre o treino e, se ele cair (código != 0), abre de novo — ele retoma do estado salvo."""
    quedas = 0
    while True:
        t = subprocess.Popen(cmd); log('vigia: treino aberto (pid %d)' % t.pid)
        if mata: mata(t); mata = None
        t.wait()
        if t.returncode == 0: log('vigia: treino terminou bem'); return
        quedas += 1; log('vigia: o treino CAIU (código %s, queda %d); abro de novo em 10 s e ele retoma do último salvo' % (t.returncode, quedas))
        if quedas > 50: log('vigia: caiu 50 vezes; paro e espero o dono'); return
        time.sleep(10)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('resto', nargs='*')
    ap.add_argument('--saida', default=SAIDA); ap.add_argument('--max-passos', type=int, default=10 ** 9)
    ap.add_argument('--avalia', type=int, default=25); ap.add_argument('--n-prova', type=int, default=60)
    ap.add_argument('--salva-min', type=float, default=5); ap.add_argument('--volta-seg', type=int, default=60)
    ap.add_argument('--comeca-leve', action='store_true'); ap.add_argument('--gb', type=float, default=3); ap.add_argument('--seg', type=int, default=60)
    a = ap.parse_args()
    if a.cmd == 'treina': treina(a)
    elif a.cmd == 'vigia':     # o jeito de rodar o treino real: cai -> abre de novo -> retoma
        vigia([sys.executable, os.path.abspath(__file__), 'treina'] + sys.argv[2:], Log(os.path.join(a.saida, 'vigia.log')))
    elif a.cmd == 'ocupa': ocupa(float(a.resto[0]), int(a.resto[1]), a.resto[2])
    elif a.cmd == 'prova': a.qual = a.resto[0]; prova(a)
