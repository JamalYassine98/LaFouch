"""LoRA da língua real (Gemma 4 E4B) — passo 3 (traco-1216-114313-877) + passo 4 (traco-1216-124145-376, dono 16/12).

Ensina a frase SUJA do cliente -> a frase LIMPA, no molde de chat do Gemma:
  system = o "pedido" de intelecto/base/lingua-real/01-escrever-do-jeito-certo.json
  user   = 'Língua: <português|espanhol>\\nFala: <suja>'        (supergerar.gerar_real, parte='treino')
  modelo = {"frase_limpa": "<limpa>", "duvida": ""}
Perda SÓ na resposta (o modelo só calcula as palavras da resposta: logits_to_keep).
UM exemplo por sequência (passo 4): cada micro-lote é preenchido (à esquerda, com o PAD) só até o maior exemplo dele;
SEQ_MAX=700 é só o teto de segurança (exemplo maior é DESCARTADO: cortar tiraria a resposta). Lote efetivo FIXO = LOTE
exemplos por passo; os 64 do passo vão do maior ao menor (micro-lotes de tamanho parecido, menos preenchimento).

Adapta-se sozinho ao dono usar a placa:
  ampliação (passo 4): placa livre pelo teto do nvidia-smi -> o micro-lote SOBE (MICROS, um degrau por vez) com o MESMO
      lote efetivo (menos micro-passos); outro programa ocupa -> DESCE ao degrau que cabe e devolve a memória;
  (a) normal: tudo na placa (micro-lote do primeiro degrau);
  No Windows a placa é virtual e NÃO dá OOM sozinha (empurra memória para a RAM e tudo trava): o treino se dá
  um TETO pelo nvidia-smi (classe Teto) e, no APERTO (placa lotada ou micro-passo 4x mais lento), o teto cai
  ao tamanho do modo leve — passar do teto dá o OOM de verdade que liga (b) e (c).
  (b) faltou memória (OOM): acima do primeiro degrau, DESCE um degrau e refaz os MESMOS exemplos em pedaços menores;
      no primeiro degrau, limpa o cache, espera, refaz o MESMO micro-passo (o acumulado fica certo);
  (c) continuou faltando: modo LEVE — a tabela de palavras (embed_tokens, que é também a lm_head) vai
      para a RAM e a conta da saída roda na CPU (1,25 GB a menos na placa); volta ao normal quando a conta do
      nvidia-smi mostrar que a memória livrou;
  (d) estado completo (adaptador, otimizador, agendador, passo) salvo a cada SALVA_MIN minutos;
      ao abrir de novo, RETOMA do último ponto.
O processo do treino roda com prioridade BAIXA de CPU (BELOW_NORMAL): o programa do dono passa na frente.
Parada: a cada AVALIA passos mede a perda na parte 'prova' (nunca treinada), guarda o MELHOR e para
depois de PACIENCIA medidas sem melhorar.

Rodar com o Python do venv do PC (Windows), o arquivo pelo caminho \\\\wsl.localhost\\Ubuntu\\...:
  vigia [opções do treina]   (o treino real: se cair, abre de novo e retoma sozinho)
  treina [--saida DIR] [--log ARQ] [--max-passos K] [--avalia N] [--n-prova N] [--salva-min M] [--volta-seg S] [--micro-fixo] [--confere]
  treina --so-mede      (passo 5: só a perda da prova; pasta nova = o Gemma base)
  respostas sem | respostas com --lora ARQ.gguf [--saida DIR] [--semente S]   (passo 5: 100 frases da prova pelo caminho de treina.py, sem nota;
                        passo 6: --semente 3 = outras 100, com a prova de 0 em comum com as do passo 5)
  aula <materia> <NN> <N> sem | com --lora ARQ.gguf [--saida DIR] [--semente S]   (passo 6: treina.aula <materia> <NN> super <N>, semente fixa)
  tamanhos [--log ARQ]  (o tamanho em tokens de cada exemplo de treino)
  ocupa GB SEG ARQ      (a prova do dono usando a placa: ocupa memória e solta)
  prova amplia|mata     (as provas; orquestram filhos e esperam por eles)
A carga só de texto vem de carga.py do passo 2 (importada, não copiada).
"""
import os, sys, json, time, math, gc, random, argparse, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = r"D:\LaFouch\Stella\escola\intelecto\lora\lingua-real"   # D:\Stella está vazia: a Stella mora em D:\LaFouch\Stella
PASSO4 = os.path.join(SAIDA, 'passo4')
PASSO2 = r"D:\LaFouch\Stella\escola\intelecto\candidatos\lora-passo2"
PEDIDO = os.path.join(AQUI, 'intelecto', 'base', 'lingua-real', '01-escrever-do-jeito-certo.json')
COLHEITA = os.path.join(AQUI, 'intelecto', 'colheita')
SEQ_MAX, LOTE, LR, EPOCAS, AQUECE = 700, 64, 2e-4, 2, 20
MICROS = (4, 8, 16)                # os degraus do micro-lote (exemplos); 64 é múltiplo de todos (16 é o máximo numa placa de 8 GB)
TENTATIVAS, ESPERA = 3, 5          # (b): quantas vezes refaz no mesmo modo e quanto espera (s)
GB = 1024 ** 3


def gb(x): return round(x / GB, 3)


class Log:
    def __init__(self, arq): os.makedirs(os.path.dirname(arq), exist_ok=True); self.f = open(arq, 'a', encoding='utf-8')
    def __call__(self, *a):
        s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True); self.f.write(s + '\n'); self.f.flush()


def smi():
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total,utilization.gpu', '--format=csv,noheader'], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e: return 'ERRO %r' % e


def smi_mib(s=None):
    try: return int((s or smi()).split(',')[0].split()[0])
    except Exception: return None


def sistema(s=None):
    """O uso TOTAL do sistema (todos os programas): placa pelo nvidia-smi, RAM e CPU pelo psutil."""
    import psutil
    v = psutil.virtual_memory()
    return 'SISTEMA placa %s | RAM usada %.1f/%.1f GB (%.0f%%) | CPU %.0f%%' % (
        s or smi(), (v.total - v.available) / GB, v.total / GB, v.percent, psutil.cpu_percent(None))


class Teto:
    """No Windows (WDDM) a placa é virtual: quando outro programa pega memória, NÃO vem erro — o sistema empurra
    memória para a RAM e tudo fica lento (o jogo do dono também). Por isso o treino se dá um TETO: o que a placa
    tem menos o que os OUTROS usam (nvidia-smi, que vê todos) menos uma folga. Passou do teto = OOM de verdade
    (set_per_process_memory_fraction) -> (b) -> (c). Medido antes de cada micro-passo."""
    # cheia: a placa com menos que isto livre está LOTADA (passo 4, medido: o treino sozinho no degrau 16 deixou 922 MiB
    # livres e rodou sem lentidão; com o ocupador sobraram 347 MiB e o micro-passo ficou 7x mais lento)
    base = ctx = None; total = None; folga = 300; cheia = 512; outros = teto = livre = lixo = 0; lotada = aperto = False
    leve_mib = 3900      # o que o modo leve precisa (medido sozinho: pico 3,395 GB alocado, 3,51 reservado; + folga)
    txt = ''             # a última leitura do nvidia-smi (vai para o log)

    @staticmethod
    def ajusta(sem_teto=False):
        import torch
        Teto.txt = smi(); u = smi_mib(Teto.txt)
        if u is None or Teto.ctx is None: return
        Teto.outros = max(0, u - (torch.cuda.memory_reserved() >> 20) - Teto.ctx)
        Teto.livre = Teto.total - Teto.outros - Teto.folga          # o teto que a conta do nvidia-smi dá
        # placa LOTADA (o Windows já empurra memória para a RAM e o nvidia-smi para perto do limite, então "outros" sai
        # menor do que é). Acima do primeiro degrau, primeiro o micro-lote desce (Amplia.escolhe); no primeiro degrau
        # vira APERTO: o teto cai para o que o modo leve precisa, o normal dá OOM (b) e passa ao leve (c).
        Teto.lotada = u >= Teto.total - Teto.cheia
        if Teto.lotada and Amplia.nivel == 0: Teto.aperto = True
        # lixo = pedaço da placa que o cache não consegue devolver (fragmentação; parado, o Windows o tira sem custo)
        Teto.teto = min(Teto.livre, Teto.leve_mib + Teto.lixo) if Teto.aperto else Teto.livre
        torch.cuda.set_per_process_memory_fraction(1.0 if sem_teto else max(0.05, min(1.0, Teto.teto / Teto.total)))


class Amplia:
    """O degrau do micro-lote. Aprende quanto a placa RESERVA (o que o nvidia-smi vê) por posição (exemplo x token) acima
    do fixo (pesos, otimizador, acumulado) e escolhe o maior degrau que cabe no teto do nvidia-smi; sobe um degrau por
    vez, só se depois de subir a placa ainda ficar fora da faixa LOTADA (Teto.cheia) e só ESPERA segundos depois da
    última descida (logo depois de o outro programa entrar, o nvidia-smi ainda não o mostra inteiro); desce direto ao
    que cabe. O lote efetivo NÃO muda: só o número de micro-passos do passo."""
    nivel = 0; k = 0.0; log = None; degraus = MICROS; desceu = 0.0; espera = 60

    @staticmethod
    def aprende(m, L, gasto):
        Amplia.k = max(Amplia.k, gasto / (m * L))

    @staticmethod
    def precisa(m, L):
        import torch
        return (torch.cuda.memory_allocated() + Amplia.k * m * L) / 2 ** 20 + Teto.ctx     # MiB que o nvidia-smi vai ver do treino

    @staticmethod
    def muda(n, motivo):
        import torch
        if n == Amplia.nivel: return
        de = Amplia.degraus[Amplia.nivel]; Amplia.nivel = n
        if Amplia.degraus[n] < de: Amplia.desceu = time.time()
        gc.collect(); torch.cuda.empty_cache()       # devolve à placa o que o degrau anterior segurava
        Amplia.log('MICRO-LOTE %s %d -> %d (%s) | teto %d MiB, outros %d MiB | %s' % (
            'SOBE' if Amplia.degraus[n] > de else 'DESCE', de, Amplia.degraus[n], motivo, Teto.teto, Teto.outros, sistema(Teto.txt)))

    @staticmethod
    def escolhe(L):
        d = Amplia.degraus
        if Modo.leve or Teto.aperto: Amplia.muda(0, 'modo leve/aperto: só o primeiro degrau')
        elif Teto.lotada: Amplia.muda(0, 'placa LOTADA: outro programa ocupou')
        elif Amplia.k:
            n = Amplia.nivel
            while n > 0 and Amplia.precisa(d[n], L) > Teto.livre: n -= 1
            if n < Amplia.nivel: Amplia.muda(n, 'outro programa ocupou: o degrau %d precisaria %d MiB' % (d[Amplia.nivel], Amplia.precisa(d[Amplia.nivel], L)))
            elif n + 1 < len(d) and time.time() - Amplia.desceu >= Amplia.espera and Amplia.precisa(d[n + 1], L) + Teto.cheia <= Teto.livre:
                Amplia.muda(n + 1, 'placa livre: o degrau %d precisa %d MiB' % (d[n + 1], Amplia.precisa(d[n + 1], L)))
        return d[Amplia.nivel]


# ---------------- os dados ----------------
def dados(tok, log):
    """Gera (uma vez, guardado em SAIDA/exemplos.pt) cada exemplo do treino e da prova como (ids, palavras da resposta),
    sem juntar. Exemplo acima de SEQ_MAX é descartado (contado no log)."""
    import torch
    arq = os.path.join(SAIDA, 'exemplos.pt')
    if os.path.exists(arq): return torch.load(arq)
    sys.path.insert(0, AQUI); import supergerar
    sistema_txt = json.load(open(PEDIDO, encoding='utf-8'))['pedido']
    tr = supergerar.gerar_real(10 ** 6, COLHEITA, semente=1, parte='treino')
    pv = supergerar.gerar_real(10 ** 6, COLHEITA, semente=2, parte='prova')
    comum = {x['gabarito']['frase_limpa'] for x in tr} & {x['gabarito']['frase_limpa'] for x in pv}
    log('dados: gerar_real treino %d exemplos, prova %d exemplos, frases limpas em comum %d' % (len(tr), len(pv), len(comum)))
    assert not comum, 'a prova vazou para o treino'

    def exemplo(x, mostra=False):
        msgs = [{'role': 'system', 'content': sistema_txt}, {'role': 'user', 'content': x['frase']}]
        resp = json.dumps({'frase_limpa': x['gabarito']['frase_limpa'], 'duvida': ''}, ensure_ascii=False)
        cheio = tok.apply_chat_template(msgs + [{'role': 'assistant', 'content': resp}], tokenize=False)
        p = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)
        if not cheio.startswith(p): p = cheio[:cheio.rfind(resp)]
        if mostra: log('molde de um exemplo (a perda conta só a parte depois de [[RESPOSTA]]):\n' + p + '[[RESPOSTA]]' + cheio[len(p):])
        a = tok(p, add_special_tokens=False)['input_ids']; b = tok(cheio[len(p):], add_special_tokens=False)['input_ids']
        return a + b, len(b)

    def lista(lst, nome):
        todos = [exemplo(x, mostra=(k == 0 and nome == 'treino')) for k, x in enumerate(lst)]
        fica = [(torch.tensor(ids, dtype=torch.int32), nb) for ids, nb in todos if len(ids) <= SEQ_MAX]
        log('dados: %s %d exemplos, %d acima de %d tokens DESCARTADOS, ficam %d' % (nome, len(todos), len(todos) - len(fica), SEQ_MAX, len(fica)))
        return fica, [len(ids) for ids, _ in todos], [nb for _, nb in todos]
    d = {}
    d['treino'], d['tam_treino'], d['resp_treino'] = lista(tr, 'treino')
    d['prova'], d['tam_prova'], _ = lista(pv, 'prova')
    torch.save(d, arq); return d


def tamanhos(a):
    log = Log(a.log or os.path.join(PASSO4, '01-tamanhos.log'))
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(carga_pasta())
    d = dados(tok, log)

    def resumo(nome, t):
        s = sorted(t); n = len(s); q = lambda p: s[min(n - 1, int(math.ceil(p * n)) - 1)]
        acima = sum(1 for x in s if x > SEQ_MAX)
        log('%s: %d exemplos | tokens por exemplo: mínimo %d, mediana %d, p95 %d, máximo %d, média %.1f | acima de %d: %d (%.2f%%)' % (
            nome, n, s[0], (s[(n - 1) // 2] + s[n // 2]) // 2, q(0.95), s[-1], sum(s) / n, SEQ_MAX, acima, 100.0 * acima / n))
    log('==== tamanhos: cada exemplo sozinho (system curto + user "Língua/Fala" + resposta JSON), molde de chat do Gemma, sem juntar')
    resumo('treino (exemplo inteiro)', d['tam_treino'])
    resumo('treino (só a resposta, onde a perda conta)', d['resp_treino'])
    resumo('prova (exemplo inteiro)', d['tam_prova'])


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
    Modo.leve = False; Teto.lixo = 0          # o reservado que sobrava do leve voltou a ser usado pela tabela
    log('VOLTA AO NORMAL: %s | alocado %s GB | %s' % (motivo, gb(torch.cuda.memory_allocated()), sistema()))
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
    log('LoRA r=16 q/k/v/o: %d parâmetros treináveis | placa alocado %s GB | %s' % (
        sum(p.numel() for p in pm.parameters() if p.requires_grad), gb(torch.cuda.memory_allocated()), sistema()))
    return pm


def perda(pm, ex):
    """Um micro-lote de exemplos (ids, palavras da resposta), preenchido À ESQUERDA com o PAD até o maior: as respostas
    terminam todas na última posição, e o modelo só calcula a saída nas R últimas (R = a maior resposta).
    Devolve a soma da perda nas palavras da resposta, quantas são e as posições (reais, preenchidas)."""
    import torch
    import torch.nn.functional as F
    L = max(len(x) for x, _ in ex); R = max(nb for _, nb in ex)
    ids = torch.full((len(ex), L), Modo.pad, dtype=torch.long); am = torch.zeros((len(ex), L), dtype=torch.long)
    for i, (x, _) in enumerate(ex): ids[i, L - len(x):] = x.long(); am[i, L - len(x):] = 1
    pos = (am.cumsum(1) - 1).clamp(min=0)                               # posição de cada palavra no SEU exemplo
    vale = torch.arange(R)[None] >= (R - torch.tensor([nb for _, nb in ex]))[:, None]    # [B, R]: é palavra da resposta
    ids, am, pos, vale = ids.cuda(), am.cuda(), pos.cuda(), vale.cuda()
    with torch.autocast('cuda', dtype=torch.bfloat16):
        out = pm(input_ids=ids, attention_mask=am, position_ids=pos, logits_to_keep=torch.arange(L - 1 - R, L - 1, device='cuda'), use_cache=False)
    return F.cross_entropy(out.logits[vale].float(), ids[:, L - R:][vale], reduction='sum'), int(vale.sum()), (int(am.sum()), am.numel())


# ---------------- o treino ----------------
def treina(a):
    import torch, psutil
    from peft import get_peft_model_state_dict, set_peft_model_state_dict
    os.makedirs(a.saida, exist_ok=True); log = Log(a.log or os.path.join(a.saida, 'treino.log')); Amplia.log = log; Amplia.espera = a.volta_seg
    eu = psutil.Process(); eu.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS); psutil.cpu_percent(None)
    if a.micro_fixo: Amplia.degraus = MICROS[:1]
    log('==== abre (pid %d) saida=%s | UM exemplo por sequência (teto %d) | LOTE %d exemplos (lote efetivo fixo) | degraus do micro-lote %s | LR %g EPOCAS %d | avalia a cada %d passos em %d exemplos da prova | salva a cada %.2f min | volta-seg %d' % (
        os.getpid(), a.saida, SEQ_MAX, LOTE, Amplia.degraus, LR, EPOCAS, a.avalia, a.n_prova, a.salva_min, a.volta_seg))
    log('PRIORIDADE de CPU lida de volta: %s (BELOW_NORMAL=%d, NORMAL=%d) -> %s' % (eu.nice(), psutil.BELOW_NORMAL_PRIORITY_CLASS, psutil.NORMAL_PRIORITY_CLASS,
        'BAIXA aplicada' if eu.nice() == psutil.BELOW_NORMAL_PRIORITY_CLASS else 'NÃO APLICADA'))
    Teto.base = smi_mib(); log('antes de carregar:', sistema())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(carga_pasta())
    d = dados(tok, log); tr = d['treino']
    pv = sorted(d['prova'][:a.n_prova], key=lambda e: -len(e[0]))
    pm = carregar(log); pm.train()
    torch.cuda.synchronize(); torch.cuda.empty_cache()
    Teto.total = torch.cuda.get_device_properties(0).total_memory >> 20
    Teto.ctx = max(0, smi_mib() - Teto.base - (torch.cuda.memory_reserved() >> 20)); Teto.ajusta()
    log('teto da placa: total %d MiB, outros programas %d MiB, contexto do treino %d MiB, folga %d MiB -> teto %d MiB' % (Teto.total, Teto.outros, Teto.ctx, Teto.folga, Teto.teto))
    if a.confere:          # o preenchimento não muda a conta: o mesmo micro-lote junto x um exemplo por vez
        ex = sorted(tr[:MICROS[0]], key=lambda e: -len(e[0]))
        with torch.no_grad():
            s1, n1, _ = perda(pm, ex); s2 = sum(perda(pm, [e])[0].item() for e in ex)
        log('CONFERE preenchimento: %d exemplos (de %d a %d tokens) juntos perda %.4f/%d palavras = %.5f | um por vez %.4f = %.5f | diferença %.5f' % (
            len(ex), len(ex[-1][0]), len(ex[0][0]), s1.item(), n1, s1.item() / n1, s2, s2 / n1, abs(s1.item() - s2) / n1))
    params = [p for p in pm.parameters() if p.requires_grad]
    import bitsandbytes as bnb
    opt = bnb.optim.AdamW8bit(params, lr=LR, weight_decay=0.0)
    por_epoca = len(tr) // LOTE; total = por_epoca * EPOCAS
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / AQUECE) * 0.5 * (1 + math.cos(math.pi * min(s, total) / total)))
    est = {'passo': 0, 'hist': [], 'melhor': None, 'sem_melhora': 0, 'perda': None}
    arq_est = os.path.join(a.saida, 'estado.pt')
    if os.path.exists(arq_est):
        e = torch.load(arq_est, weights_only=False)
        set_peft_model_state_dict(pm, e['lora']); opt.load_state_dict(e['opt']); sched.load_state_dict(e['sched']); est = e['est']
        log('RETOMADO (d) do último ponto: passo %d, perda do passo %s, medidas da prova %s, melhor %s' % (est['passo'], est['perda'], est['hist'], est['melhor']))
    log('treino: %d exemplos = %d passos por época (%d exemplos por passo) x %d épocas = %d passos' % (len(tr), por_epoca, LOTE, EPOCAS, total))

    def salva(porque):
        tmp = arq_est + '.tmp'
        torch.save({'lora': get_peft_model_state_dict(pm), 'opt': opt.state_dict(), 'sched': sched.state_dict(), 'est': est}, tmp)
        os.replace(tmp, arq_est); log('SALVO (d) estado no passo %d, perda %s (%s)' % (est['passo'], est['perda'], porque))

    ultimo_olhar = time.time(); pico_normal = [None]; tempos = {False: [], True: []}

    def micro(ex, n_tok, treinar):
        """Um micro-passo com (b) e (c): nunca perde o passo, nunca morre. None = desceu um degrau: o chamador
        refaz os MESMOS exemplos em pedaços menores."""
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
                fixo = torch.cuda.memory_allocated(); torch.cuda.reset_peak_memory_stats()
                if treinar:
                    s, n, ocup = perda(pm, ex); (s / n_tok).backward()
                else:
                    with torch.no_grad(): s, n, ocup = perda(pm, ex)
                torch.cuda.synchronize(); dt = time.time() - t
                if not Modo.leve:
                    if Amplia.nivel == 0: pico_normal[0] = max(pico_normal[0] or 0, torch.cuda.max_memory_reserved())   # o que o normal precisa (para voltar do leve)
                    # só micro-passo cheio do degrau em curso: um pedaço menor herda o cache do maior e a conta sairia dobrada
                    if treinar and len(ex) == Amplia.degraus[Amplia.nivel]: Amplia.aprende(len(ex), ocup[1] // len(ex), torch.cuda.max_memory_reserved() - fixo)
                tn = sorted(tempos[False][-50:]); por_ex = dt / len(ex)
                if treinar and not Modo.leve and len(tn) >= 8 and por_ex > 4 * tn[len(tn) // 2] and not Teto.aperto:
                    log('APERTO: micro-passo de %.3f s por exemplo contra %.3f s de costume — o Windows está empurrando a memória da placa (outro programa usando)' % (por_ex, tn[len(tn) // 2]))
                    if Amplia.nivel > 0: Amplia.muda(0, 'micro-passo lento')
                    else: Teto.aperto = True
                if treinar: tempos[Modo.leve].append(por_ex)
                return s.item(), n, dt, ocup
            except torch.cuda.OutOfMemoryError as e:
                erro = str(e).split('\n')[0][:200]
            s = n = None                                       # fora do except: o erro (e o que ele segurava na placa) já foi solto
            for p in params: p.grad = None                     # descarta só ESTE micro-passo
            gc.collect(); torch.cuda.empty_cache(); tent += 1
            log('OOM (b) tentativa %d no modo %s, micro-lote %d: %s | outros programas %d MiB, teto %d MiB%s' % (tent, 'LEVE' if Modo.leve else 'normal', len(ex), erro, Teto.outros, Teto.teto, ' (placa LOTADA)' if Teto.lotada else ''))
            if not Modo.leve and Amplia.nivel > 0: Amplia.muda(Amplia.nivel - 1, 'OOM'); return None
            if not Modo.leve and tent >= TENTATIVAS: vai_leve(log, 'OOM %d vezes seguidas' % tent); tent = 0; ultimo_olhar = time.time(); continue
            if Modo.leve and tent >= TENTATIVAS:      # nem o leve cabe no teto: este micro-passo roda sem teto (o Windows empresta RAM; lento, mas não para)
                sem_teto = True; log('LEVE sem teto neste micro-passo: o Windows empresta RAM à placa; segue devagar, sem parar')
            time.sleep(ESPERA)

    def mede_prova():
        pm.eval(); s = n = 0
        for i in range(0, len(pv), MICROS[0]): x, k, _, _ = micro(pv[i:i + MICROS[0]], 1, False); s += x; n += k
        pm.train(); return s / n

    if a.so_mede:          # passo 5: a perda da prova sem treinar (pasta nova = o LoRA nasce zerado = o Gemma base) ou no estado salvo
        t = time.time(); pp = round(mede_prova(), 4)
        log('MEDIDA SÓ (--so-mede) da prova no passo %d: perda %.4f (%d exemplos, %.1f s)%s' % (est['passo'], pp, len(pv), time.time() - t,
            ' — o LoRA zerado = o Gemma BASE' if est['passo'] == 0 else '')); return
    if a.comeca_leve: vai_leve(log, 'pedido --comeca-leve (só para medir)')
    acum = [torch.zeros_like(p, dtype=torch.float32) for p in params]
    ult_salva = time.time(); feitos = 0
    while est['passo'] < total and est['sem_melhora'] < PACIENCIA and feitos < a.max_passos:
        passo = est['passo']; ep, i0 = divmod(passo, por_epoca)
        ordem = random.Random(1000 + ep).sample(range(len(tr)), len(tr))
        lote = sorted((tr[j] for j in ordem[i0 * LOTE:(i0 + 1) * LOTE]), key=lambda e: -len(e[0]))   # do maior ao menor
        n_tok = sum(nb for _, nb in lote); soma = 0; t0 = time.time(); modos = []; reais = slots = 0; i = k = 0
        while i < len(lote):            # o degrau pode mudar no meio do passo: o que já foi acumulado fica
            m = Amplia.escolhe(len(lote[i][0])); r = micro(lote[i:i + m], n_tok, True)
            if r is None: continue
            x, _, dt, ocup = r; j = i; i = min(i + m, len(lote)); nm = i - j
            soma += x; reais += ocup[0]; slots += ocup[1]; k += 1
            for g, p in zip(acum, params): g += p.grad.float(); p.grad = None       # o acumulado só cresce com micro-passo inteiro
            modos.append('%s%d' % ('L' if Modo.leve else 'N', nm))
            log('  passo %d micro %d [%s] %d exemplos (%d..%d/%d) de %d tokens: %d reais/%d com preenchimento | %.2f s | pico placa %s GB (reservado %s) | outros %d MiB, teto %d MiB%s | %s' % (
                passo + 1, k, 'LEVE' if Modo.leve else 'normal', nm, j + 1, i, len(lote), ocup[1] // nm, ocup[0], ocup[1], dt,
                gb(torch.cuda.max_memory_allocated()), gb(torch.cuda.max_memory_reserved()), Teto.outros, Teto.teto,
                (' (placa LOTADA)' if Teto.lotada else '') + (' APERTO' if Teto.aperto else ''), sistema(Teto.txt)))
        for g, p in zip(acum, params): p.grad = g.to(p.dtype)
        torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
        for g in acum: g.zero_()
        gc.collect(); torch.cuda.empty_cache()           # não segura memória à toa entre passos: a placa é do dono também
        est['passo'] += 1; est['perda'] = round(soma / n_tok, 4); feitos += 1; dtp = time.time() - t0
        log('passo %d ok: perda %.4f | %d exemplos, %d tokens de resposta | %.1f s/passo, %.2f exemplos/s | %d micro-passos %s | preenchimento %.1f%% | época %d' % (
            est['passo'], est['perda'], len(lote), n_tok, dtp, len(lote) / dtp, k, ' '.join(modos), 100.0 * (slots - reais) / slots, ep + 1))
        if est['passo'] % a.avalia == 0:
            t = time.time(); pp = round(mede_prova(), 4); est['hist'].append([est['passo'], pp])
            if est['melhor'] is None or pp < est['melhor'][1]:
                est['melhor'] = [est['passo'], pp]; est['sem_melhora'] = 0
                pm.save_pretrained(os.path.join(a.saida, 'melhor'))
                json.dump({'passo': est['passo'], 'perda_prova': pp}, open(os.path.join(a.saida, 'melhor', 'melhor.json'), 'w'))
                log('MEDIDA da prova no passo %d: perda %.4f (%d exemplos, %.1f s) — MELHOR, adaptador guardado em %s' % (est['passo'], pp, len(pv), time.time() - t, os.path.join(a.saida, 'melhor')))
            else:
                est['sem_melhora'] += 1
                log('MEDIDA da prova no passo %d: perda %.4f — sem melhora %d/%d (melhor %s)' % (est['passo'], pp, est['sem_melhora'], PACIENCIA, est['melhor']))
            salva('depois da medida')
        elif time.time() - ult_salva >= a.salva_min * 60: salva('a cada %.2f min' % a.salva_min); ult_salva = time.time()
    md = lambda l: ('%.3f' % (sum(l) / len(l))) if l else '-'
    log('FIM desta rodada: passo %d | micro-passos normal %d (média %s s por exemplo) · leve %d (média %s s por exemplo) | pico normal %s GB | motivo: %s' % (
        est['passo'], len(tempos[False]), md(tempos[False]), len(tempos[True]), md(tempos[True]), gb(pico_normal[0] or 0),
        'parada pela prova (%d sem melhora)' % PACIENCIA if est['sem_melhora'] >= PACIENCIA else 'fim das épocas' if est['passo'] >= total else 'max-passos %d' % a.max_passos))


def respostas(a):
    """Passo 5: as respostas do gerador em 100 frases da parte 'prova' pelo MESMO caminho de treina.py (o livro da matéria por capítulos,
    livro_da_lingua, o formulário em JSON restrito, temperatura 0, teto 300), uma rodada por chamada: 'sem' (o Gemma base) ou 'com'
    (--lora ARQ.gguf, o adaptador em arquivo separado). As 100 são gerar_real(parte='prova', semente=2)[400:500]: a mesma lista da medida,
    DEPOIS das 400 que escolheram o melhor (nem treinadas nem usadas para escolher), pt e es alternadas. Sem nota: só frase, gabarito e resposta."""
    sys.path.insert(0, AQUI); import treina, supergerar
    rodada = a.resto[0]; assert rodada in ('sem', 'com') and (rodada == 'sem' or a.lora), 'respostas sem | respostas com --lora ARQ.gguf'
    os.makedirs(a.saida, exist_ok=True); log = Log(os.path.join(a.saida, 'respostas-%s-lora.log' % rodada))
    A, ate, _, au, livro = treina.livro_da_materia('lingua-real')
    pv, origem = frases_prova(a.semente, log)
    log('==== respostas %s LoRA%s | %d frases (pt %d, es %d) | %s | livro %s (%d letras)' % (
        rodada.upper(), (' ' + a.lora) if rodada == 'com' else '', len(pv), sum(q['lingua'] == 'pt' for q in pv), sum(q['lingua'] == 'es' for q in pv), origem, os.path.basename(A[ate]), len(livro)))
    R = []; srv = os.path.join(a.saida, 'llama-server-%s-lora.log' % rodada)
    with treina._gerador_ligado(log, extra=('--lora', a.lora) if rodada == 'com' else (), registro=srv) as anota:
        for q in pv:
            f, seg, n, tm = anota(treina.livro_da_lingua(livro, q['frase']), q['frase'], au['formulario'], 300)
            R.append(dict(q, resposta=f, s=seg, pedacos_escritos=n, ms_ler=tm.get('prompt_ms'), ms_escrever=tm.get('predicted_ms')))
            log('%.2f s · %s → %s' % (seg, q['frase'].replace('\n', ' | '), json.dumps(f, ensure_ascii=False)[:300]))
    T = sorted(r['s'] for r in R)
    arq = os.path.join(a.saida, 'aula-lingua-real-%s-lora-%s.json' % (rodada, time.strftime('%Y%m%d-%H%M')))
    json.dump({'materia': 'lingua-real', 'aula': au.get('aula'), 'arquivo': os.path.basename(A[ate]), 'rodada': '%s LoRA' % rodada,
               'lora': a.lora if rodada == 'com' else None, 'modelo': treina.GERADOR[1], 'frases': origem,
               'perguntas': len(R), 'nota': 'sem nota (passo 5: só gerar)', 'llama_server_log': srv,
               'segundos_por_frase': {'mediana': T[len(T) // 2] if T else None, 'pior': T[-1] if T else None}, 'linhas': R},
              open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('GUARDADO %s (%d frases)' % (arq, len(R)))


def frases_prova(semente, log):
    """As 100 frases da parte 'prova' (pt e es alternadas) para as respostas. semente 2 = as do passo 5 (gerar_real(semente=2)[400:500],
    depois das 400 da medida). Outra semente (passo 6): gerar_real com a semente pedida, fora as 500 frases sujas da semente 2 (as 400 da medida
    + as 100 do passo 5) e fora as frases LIMPAS das 100 do passo 5, sem limpa repetida; a conta das frases em comum com os JSON do passo 5
    vai ao log e TEM de dar 0."""
    import glob, supergerar
    dois = supergerar.gerar_real(10 ** 6, COLHEITA, semente=2, parte='prova')
    if semente == 2: return dois[400:500], 'gerar_real(parte=prova, semente=2)[400:500]'
    p5 = dois[400:500]; sujas5 = {q['frase'] for q in dois[:500]}; limpas5 = {q['gabarito']['frase_limpa'] for q in p5}
    todas = supergerar.gerar_real(10 ** 6, COLHEITA, [q['frase'].split('\nFala: ', 1)[1] for q in dois[:500]], semente=semente, parte='prova')
    por = {'pt': [], 'es': []}; vistas = set()
    for q in todas:
        lm = q['gabarito']['frase_limpa']
        if q['frase'] in sujas5 or lm in limpas5 or lm in vistas or len(por[q['lingua']]) >= 50: continue
        vistas.add(lm); por[q['lingua']].append(q)
    pv = [x for par in zip(por['pt'], por['es']) for x in par]
    # a PROVA por código contra os arquivos do passo 5 (o que de fato rodou), não só contra a lista refeita
    J = sorted(glob.glob(os.path.join(SAIDA, 'passo5', 'aula-lingua-real-*-lora-*.json')))
    f5 = {l['frase'] for j in J for l in json.load(open(j, encoding='utf-8'))['linhas']}
    g5 = {l['gabarito']['frase_limpa'] for j in J for l in json.load(open(j, encoding='utf-8'))['linhas']}
    so = lambda s: s.split('\nFala: ', 1)[-1].strip().lower()
    c1 = len({q['frase'] for q in pv} & f5); c2 = len({so(q['frase']) for q in pv} & {so(x) for x in f5}); c3 = len({q['gabarito']['frase_limpa'] for q in pv} & g5)
    log('PROVA 0 EM COMUM: %d frases novas (semente %d, de %d geradas) x %d frases dos JSON do passo 5 (%s) | frase inteira igual: %d · fala suja igual (minúsculas): %d · frase limpa (gabarito) igual: %d | igual à lista refeita do passo 5: %s' % (
        len(pv), semente, len(todas), len(f5), ', '.join(os.path.basename(j) for j in J), c1, c2, c3, f5 == {q['frase'] for q in p5}))
    assert len(pv) == 100 and c1 == c2 == c3 == 0, 'as frases do passo 6 encostam nas do passo 5'
    return pv, 'gerar_real(parte=prova, semente=%d), fora as 500 sujas de semente=2[:500] e as limpas do passo 5; 50 pt + 50 es alternadas, limpa sem repetir' % semente


def aula_lora(a):
    """Passo 6: a prova das OUTRAS matérias pelo comando de sempre (treina.aula <materia> <NN> super <N>), SEM ou COM o LoRA no llama-server.
    O que muda do comando de sempre: o log do servidor e o JSON também vão à --saida, e a semente das frases é FIXA (--semente) para que a
    rodada sem e a com façam as MESMAS frases (no comando de sempre ela vem do relógio)."""
    sys.path.insert(0, AQUI); import treina, supergerar, functools
    materia, nome, n, rodada = a.resto[0], a.resto[1], int(a.resto[2]), a.resto[3]
    assert rodada in ('sem', 'com') and (rodada == 'sem' or a.lora), 'aula <materia> <NN> <N> sem | com --lora ARQ.gguf'
    os.makedirs(a.saida, exist_ok=True); base = 'aula-%s-%s-super%d-%s-lora' % (materia, nome, n, rodada)
    log = Log(os.path.join(a.saida, base + '.log')); srv = os.path.join(a.saida, 'llama-server-' + base + '.log')
    treina._gerador_ligado = functools.partial(treina._gerador_ligado, extra=('--lora', a.lora) if rodada == 'com' else (), registro=srv)
    # passo 7: a semente fixa em TODOS os geradores (cada matéria usa o seu), não só limites e língua certa
    for g in ('gerar', 'gerar_contexto', 'gerar_montar', 'gerar_situacao', 'gerar_limites', 'gerar_lingua'):
        f = getattr(supergerar, g)
        setattr(supergerar, g, functools.partial(lambda f, *x, **k: f(*x, **dict(k, semente=a.semente)), f))
    if materia == 'lingua-real': supergerar.gerar_real = functools.partial(real_fora_do_lora, supergerar.gerar_real, a.semente, log)
    # passo 7: a cópia do JSON da aula vai à --saida, não a candidatos\gemma-4-e4b (o caminho do modelo continua o de sempre)
    pc = treina.casa.pc_escola
    treina.casa.pc_escola = lambda *m, **k: os.path.join(a.saida, 'copia-' + m[2]) if len(m) == 3 and str(m[2]).startswith('aula-') else pc(*m, **k)
    log('==== aula %s %s super %d %s LoRA%s | semente fixa %d | servidor %s' % (materia, nome, n, rodada.upper(), (' ' + a.lora) if rodada == 'com' else '', a.semente, srv))
    try: t = time.time(); res = treina.aula(materia, nome, log=log, super_n=n)
    finally: treina.casa.pc_escola = pc
    arq = os.path.join(a.saida, '%s-%s.json' % (base, time.strftime('%Y%m%d-%H%M')))
    json.dump(dict(res, rodada='%s LoRA' % rodada, lora=a.lora if rodada == 'com' else None, semente=a.semente, llama_server_log=srv), open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('NOTA DO PROGRAMA %s %s LoRA: tudo_certo %s%% | por campo %s | %d perguntas | %.0f s | GUARDADO %s' % (
        materia, rodada.upper(), res['tudo_certo_%'], json.dumps(res['por_campo_%'], ensure_ascii=False), res['perguntas'], time.time() - t, arq))


def real_fora_do_lora(orig, fixa, log, n, colheita, provas=(), semente=None, livro='', parte='prova'):
    semente = fixa   # a do relógio (treina.aula) é trocada pela fixa
    """Passo 7, a aula da língua real pelo caminho de sempre: as frases da parte 'prova' com a semente fixa, FORA das 400 que escolheram o
    adaptador e das 100 do passo 5 (gerar_real(prova, semente=2)[:500]: a fala suja e a limpa), pt e es alternadas. O treino (parte 'treino')
    não entra por construção (a colheita é dividida por situação); a conta em comum com o treino, a escolha e o passo 5 vai ao log e TEM de dar 0."""
    dois = orig(10 ** 6, colheita, semente=2, parte='prova')[:500]
    so = lambda s: s.split('\nFala: ', 1)[-1].strip().lower()
    sujas, limpas = {so(q['frase']) for q in dois}, {q['gabarito']['frase_limpa'] for q in dois}
    todas = orig(10 ** 6, colheita, list(provas) + [q['frase'].split('\nFala: ', 1)[1] for q in dois], semente=semente, livro=livro, parte='prova')
    por = {'pt': [], 'es': []}
    for q in todas:
        if q['gabarito']['frase_limpa'] not in limpas and so(q['frase']) not in sujas: por[q['lingua']].append(q)
    pv = [x for par in zip(por['pt'], por['es']) for x in par][:n]
    tr = orig(10 ** 6, colheita, semente=1, parte='treino')
    c = lambda A, B: len(A & B)
    S, L = {so(q['frase']) for q in pv}, {q['gabarito']['frase_limpa'] for q in pv}
    log('PROVA 0 EM COMUM (língua real): %d frases (semente %d) | com o treino do LoRA (%d): fala suja %d · limpa %d | com as 400 da escolha + 100 do passo 5: fala suja %d · limpa %d' % (
        len(pv), semente, len(tr), c(S, {so(q['frase']) for q in tr}), c(L, {q['gabarito']['frase_limpa'] for q in tr}), c(S, sujas), c(L, limpas)))
    assert len(pv) == n and not (c(S, {so(q['frase']) for q in tr}) or c(L, {q['gabarito']['frase_limpa'] for q in tr}) or c(S, sujas) or c(L, limpas)), 'a prova da língua real encosta no treino ou na escolha'
    return pv


def carga_pasta():
    sys.path.insert(0, PASSO2); import carga; return carga.PASTA


PACIENCIA = 3


# ---------------- a prova: o dono usando a placa ----------------
def ocupa(gbs, seg, arq):
    import torch
    log = Log(arq); blocos = []; t = time.time()
    log('OCUPADOR (pid %d) quer %.1f GB por %d s | %s' % (os.getpid(), gbs, seg, sistema()))
    while len(blocos) * 0.125 < gbs and time.time() - t < 180:
        try: blocos.append(torch.zeros(int(0.125 * GB), dtype=torch.uint8, device='cuda'))
        except torch.cuda.OutOfMemoryError: time.sleep(0.1)
    log('OCUPADOR segura %.2f GB (em %.1f s) | %s' % (len(blocos) * 0.125, time.time() - t, sistema()))
    t = time.time()
    while time.time() - t < seg:          # como um jogo: USA a memória o tempo todo (o Windows não pode empurrá-la para a RAM)
        for b in blocos: b.add_(1)
        torch.cuda.synchronize(); time.sleep(0.2)
    del blocos; torch.cuda.empty_cache()
    log('OCUPADOR SOLTOU | %s' % sistema())


def matar(p):
    """O python do venv no Windows é um lançador que abre outro python: mata a árvore inteira."""
    subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True); p.wait()


def conta(arq, texto, desde):
    return open(arq, encoding='utf-8').read()[desde:].count(texto) if os.path.exists(arq) else 0


def espera_linha(arq, texto, desde, limite, vezes=1, log=None):
    t = time.time(); ult = 0
    while time.time() - t < limite:
        if conta(arq, texto, desde) >= vezes: return True
        if log and time.time() - ult >= 10: ult = time.time(); log('(esperando) ' + sistema())
        time.sleep(1)
    return False


def prova(a):
    import psutil
    pasta = os.path.join(PASSO4, 'ampliacao'); os.makedirs(pasta, exist_ok=True)
    log = Log(os.path.join(PASSO4, '03-orquestra.log')); arq = os.path.join(PASSO4, '03-ampliacao.log')
    eu = [sys.executable, os.path.abspath(__file__)]
    base = eu + ['treina', '--saida', pasta, '--log', arq, '--avalia', str(a.avalia), '--n-prova', str(a.n_prova), '--volta-seg', str(a.volta_seg)]
    desde = os.path.getsize(arq) if os.path.exists(arq) else 0; t_ini = time.time()
    if a.qual == 'amplia':
        # placa livre -> sobe; ocupador -> desce; solta -> sobe de novo
        t = subprocess.Popen(base + ['--max-passos', str(a.max_passos), '--salva-min', '99'])
        log('amplia: treino pid %d; espero %d passos com a placa livre | %s' % (t.pid, a.antes, sistema()))
        espera_linha(arq, ' ok: perda', desde, 300, 1, log)
        for f in [t] + psutil.Process(t.pid).children(recursive=True):
            log('amplia: prioridade de CPU do processo do treino pid %d lida de fora: %s (BELOW_NORMAL=%d)' % (f.pid, psutil.Process(f.pid).nice(), psutil.BELOW_NORMAL_PRIORITY_CLASS))
        espera_linha(arq, ' ok: perda', desde, 300, a.antes, log)
        o = subprocess.Popen(eu + ['ocupa', str(a.gb), str(a.seg), os.path.join(PASSO4, '03-ocupador.log')])
        log('amplia: ocupador pid %d (%.1f GB por %d s)' % (o.pid, a.gb, a.seg))
        for p, nome, lim in ((o, 'ocupador', a.seg + 200), (t, 'treino', a.limite)):     # a prova não pode passar do tempo da sessão
            while p.poll() is None and time.time() - t_ini < lim: log('(rodando %s) %s' % (nome, sistema())); time.sleep(10)
            if p.poll() is None: matar(p); log('amplia: %s PASSOU DO TEMPO da prova (%d s) e foi parado' % (nome, lim))
            else: log('amplia: %s terminou (%d)' % (nome, p.returncode))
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
    ap.add_argument('--saida', default=SAIDA); ap.add_argument('--log'); ap.add_argument('--max-passos', type=int, default=10 ** 9)
    ap.add_argument('--avalia', type=int, default=25); ap.add_argument('--n-prova', type=int, default=400)
    ap.add_argument('--salva-min', type=float, default=5); ap.add_argument('--volta-seg', type=int, default=60)
    ap.add_argument('--micro-fixo', action='store_true'); ap.add_argument('--confere', action='store_true')
    ap.add_argument('--comeca-leve', action='store_true'); ap.add_argument('--gb', type=float, default=2.2); ap.add_argument('--seg', type=int, default=90)
    ap.add_argument('--antes', type=int, default=5); ap.add_argument('--limite', type=int, default=540)
    ap.add_argument('--so-mede', action='store_true'); ap.add_argument('--lora'); ap.add_argument('--semente', type=int, default=2)
    a = ap.parse_args()
    if a.cmd == 'treina': treina(a)
    elif a.cmd == 'respostas': respostas(a)
    elif a.cmd == 'aula': aula_lora(a)
    elif a.cmd == 'tamanhos': tamanhos(a)
    elif a.cmd == 'vigia':     # o jeito de rodar o treino real: cai -> abre de novo -> retoma
        vigia([sys.executable, os.path.abspath(__file__), 'treina'] + sys.argv[2:], Log(os.path.join(a.saida, 'vigia.log')))
    elif a.cmd == 'ocupa': ocupa(float(a.resto[0]), int(a.resto[1]), a.resto[2])
    elif a.cmd == 'prova': a.qual = a.resto[0]; prova(a)
