import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA (dono 17/12 00:11–00:13: "eu acho que da para usar sim o mesmo intelecto tanto para estudar quanto para atender" · "Sim" às três
# medidas; estudo: work/esbocos/intelecto-maior-no-cerebro/ESTUDO-APRENDER-SEM-ESQUECER.md): UM Gemma só na placa — o que o programa do
# treino do LoRA carrega (4 bits, ~4,3 GB) — também serve para RESPONDER?  As mesmas perguntas da aula da situação, duas vezes:
#   L · pelo Intelecto de hoje (o llama-server que está de pé, com o formulário travado);
#   H · pelo Gemma carregado como o treino carrega (o mesmo carga.py do passo 2 do LoRA), sozinho na placa: o maior sai dela para a medida
#       e o plantão o religa quando ela acaba.
# Responde: 1 a velocidade (com o livro relido a cada pergunta e com o livro já lido guardado) · 2 sem a trava do formulário, quantas
# respostas saem no formulário · 3 a nota de cada um e em quantas perguntas os dois concordam.  SÓ MEDE: não treina, não guarda, não muda nada.
import re, json, time, copy, subprocess
sys.path[:0] = [casa.cerebro(), casa.escola()]
from intelecto import maior
import supergerar

COLHEITA = casa.escola('intelecto', 'colheita'); PASSO2 = casa.pc_escola('candidatos', 'lora-passo2', materia='intelecto')
diz = lambda *a: print(time.strftime('%H:%M:%S'), *a, flush=True)
certo = lambda f, g: (str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0') == g['numero']   # a leitura da conversa (maior.gaveta)
mediana = lambda L: sorted(L)[len(L) // 2] if L else None


def placa():
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total', '--format=csv,noheader'], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e: return 'ERRO %r' % e


def solta_a_placa():
    """o maior desta máquina sai da placa (o Gemma do treino precisa dela sozinho: os dois juntos não cabem); o plantão o religa depois do estudo"""
    ps = "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*llama-server.exe*--port %d*' } | ForEach-Object { $_.ProcessId }" % maior.PORTA
    o = subprocess.run(['powershell.exe', '-NoProfile', '-Command', ps], capture_output=True, text=True, timeout=60).stdout
    for w in o.split():
        if w.isdigit(): subprocess.run(['taskkill', '/PID', w, '/T', '/F'], capture_output=True)
    for _ in range(20):
        if not maior.vivo(prazo=2): break
        time.sleep(1)
    time.sleep(3); diz('o maior saiu da placa (vivo: %s) · a placa: %s' % (maior.vivo(prazo=2), placa()))


def main(n=100, semente=17120013):
    livro, forma = maior.aula('situacao'); campos = forma['properties']
    P = supergerar.gerar_situacao(n, COLHEITA, semente=semente, livro=livro)
    diz('MEDIDA: %d perguntas da situação · livro de %d letras · campos do formulário: %s · a placa: %s' % (len(P), len(livro), list(campos), placa()))
    # ── L · o Intelecto de hoje ──
    RL, TL = [], []
    with maior.ligado(diz) as anota:
        for q in P:
            f, seg, _n, _t = anota(livro, q['frase'], forma, 300); RL.append(f); TL.append(seg)
    L = {'certas': sum(certo(f, q['gabarito']) for f, q in zip(RL, P)), 'mediana_s': mediana(TL), 'pior_s': max(TL)}
    diz('RESULTADO L ' + json.dumps(L, ensure_ascii=False))
    # ── H · o Gemma do treino, sozinho na placa ──
    solta_a_placa()
    import torch
    sys.path.insert(0, PASSO2); import carga
    from transformers import AutoTokenizer
    t0 = time.time(); tok = AutoTokenizer.from_pretrained(carga.PASTA); m = carga.carregar(diz); carga.ple_para_cpu(m, diz); m.eval()
    diz('o Gemma do treino carregou em %.0f s · alocado %.2f GB · a placa: %s' % (time.time() - t0, torch.cuda.memory_allocated() / 2 ** 30, placa()))
    pede = ('\n\nResponda SÓ com um JSON, sem mais nada, com exatamente estes campos: ' +
            '; '.join('"%s"%s' % (k, ' (um de: %s)' % ', '.join(map(str, v['enum'])) if v.get('enum') else '') for k, v in campos.items()))
    def texto(corpo): return tok.apply_chat_template([{'role': 'system', 'content': livro + pede}, {'role': 'user', 'content': corpo}], add_generation_prompt=True, tokenize=False)
    def ids_de(t): return tok(t, add_special_tokens=False, return_tensors='pt').input_ids.cuda()
    def gera(ids, kv=None):
        t = time.time(); mais = {'past_key_values': kv} if kv is not None else {}
        with torch.no_grad(), torch.autocast('cuda', dtype=torch.bfloat16):
            o = m.generate(input_ids=ids, attention_mask=torch.ones_like(ids), max_new_tokens=200, do_sample=False, **mais)
        torch.cuda.synchronize(); novo = o[0, ids.shape[1]:]
        return tok.decode(novo, skip_special_tokens=True), time.time() - t, int(novo.numel())
    def le(txt):
        try: return json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: return None
    # o livro já lido, guardado (o que o llama-server faz com cache_prompt): a parte do pedido que é igual em todas as perguntas
    t1 = texto(P[0]['frase']); comum = t1[:t1.index(P[0]['frase'])]; pre = ids_de(comum); kv = None
    try:
        t = time.time()
        with torch.no_grad(), torch.autocast('cuda', dtype=torch.bfloat16): kv = m(input_ids=pre, use_cache=True).past_key_values
        diz('o livro lido e guardado: %d pedaços em %.1f s · alocado %.2f GB' % (pre.shape[1], time.time() - t, torch.cuda.memory_allocated() / 2 ** 30))
    except Exception as e: diz('NÃO consegui guardar o livro lido (%s: %s): só a medida relendo o livro' % (type(e).__name__, str(e)[:200]))
    RH, T_frio, T_guardado, V, falhou = [], [], [], [], None
    for i, q in enumerate(P):
        ids = ids_de(texto(q['frase'])); txt = None
        if i < 10:   # relendo o livro inteiro a cada pergunta: 10 bastam para o tempo
            try: txt, seg, nv = gera(ids); T_frio.append(seg); V.append(nv / seg)
            except Exception as e: falhou = '%s: %s' % (type(e).__name__, str(e)[:300]); diz('ERRO ao gerar (relendo o livro): ' + falhou); break
        if kv is not None and ids.shape[1] > pre.shape[1] and bool((ids[0, :pre.shape[1]] == pre[0]).all()):
            try: txt, seg, nv = gera(ids, copy.deepcopy(kv)); T_guardado.append(seg)
            except Exception as e: diz('o livro guardado falhou ao gerar (%s: %s): sigo relendo' % (type(e).__name__, str(e)[:200])); kv = None
        if txt is None:
            try: txt, seg, nv = gera(ids); T_frio.append(seg)
            except Exception as e: falhou = '%s: %s' % (type(e).__name__, str(e)[:300]); diz('ERRO ao gerar: ' + falhou); break
        f = le(txt); RH.append(f)
        if i < 6 or f is None: diz('  H %d · %s → %s' % (i, q['frase'].split('\n')[1][:70], txt.replace('\n', ' ')[:260]))
    k = len(RH); no_form = [f for f in RH if isinstance(f, dict) and set(campos) <= set(f) and all(f[c] in v['enum'] for c, v in campos.items() if v.get('enum'))]
    H = {'perguntas_feitas': k, 'erro': falhou, 'certas': sum(1 for f, q in zip(RH, P) if isinstance(f, dict) and certo(f, q['gabarito'])),
         'saiu_json': sum(isinstance(f, dict) for f in RH), 'saiu_no_formulario': len(no_form),
         'relendo_o_livro_mediana_s': mediana(T_frio), 'livro_guardado_mediana_s': mediana(T_guardado), 'pedacos_por_segundo': round(mediana(V), 1) if V else None,
         'concorda_com_L': sum(1 for f, g in zip(RH, RL) if isinstance(f, dict) and (str(f.get('mais_proxima')), f.get('bate')) == (str(g.get('mais_proxima')), g.get('bate'))),
         'L_certas_nas_mesmas': sum(certo(f, q['gabarito']) for f, q in zip(RL[:k], P[:k])), 'placa_no_fim': placa(), 'alocado_gb': round(torch.cuda.memory_allocated() / 2 ** 30, 2), 'pico_gb': round(torch.cuda.max_memory_allocated() / 2 ** 30, 2)}
    diz('RESULTADO H ' + json.dumps(H, ensure_ascii=False))
    diz('TABELA ' + json.dumps({'L': L, 'H': H}, ensure_ascii=False))


if __name__ == '__main__': main()
