import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O QUE SAI DE DENTRO DO INTELECTO MAIOR (dono 18/12: "é como se o juiz e o intelecto da stella fossem separados" · "esse juiz é parte do
# intelecto" · "Sim" ao teste pequeno do B). Só LÊ e MEDE, na escola: faz ao maior que JÁ ESTÁ ligado (o da conversa; não liga, não desliga, não
# muda nada nele) as primeiras N perguntas da prova da situação, do mesmo jeito que a conversa faz (cerebro/intelecto/maior._entende), e pede junto
# 1) A CERTEZA DELA: a força com que ela escreveu o número da ficha e o "bate: sim/não" (as probabilidades de cada pedaço, n_probs);
# 2) O ESTADO DE DENTRO: se este servidor entrega o que ela pensa por dentro (o caminho /embedding) do jeito que está ligado.
# Responde: a certeza separa o que ela acerta do que ela erra? (se separa, a nota pode vir DELA, sem juiz de fora.) Pedido "estuda" (intelecto).
#   python3 mede_dentro.py [N]      (N = quantas perguntas; 150)
import os, re, json, math, time, urllib.error
sys.path[:0] = [casa.cerebro(), casa.escola()]
import juiz
from intelecto import maior
diz = juiz.diz


def pede(caminho, corpo=None, prazo=120):
    """o pedido ao maior → (a resposta, None) ou (None, o erro como ele veio)"""
    try: return maior._pede(maior.PORTA, caminho, corpo, prazo), None
    except urllib.error.HTTPError as e: return None, 'HTTP %s: %s' % (e.code, e.read().decode('utf-8', 'replace')[:300])
    except Exception as e: return None, '%s: %s' % (type(e).__name__, str(e)[:300])


def pedacos(r):
    """a resposta → [(o pedaço escrito, a força dele 0–1, [(a alternativa, a força)])], em qualquer dos formatos que o servidor usa"""
    P = []
    for it in r.get('completion_probabilities') or []:
        alt = it.get('top_probs') or it.get('top_logprobs') or it.get('probs') or []
        A = [(a.get('token', a.get('tok_str')), a['prob'] if 'prob' in a else math.exp(a['logprob'])) for a in alt if 'prob' in a or 'logprob' in a]
        t = it.get('token', it.get('content')); p = it['prob'] if 'prob' in it else math.exp(it['logprob']) if 'logprob' in it else dict(A).get(t)
        P.append((t, p, A))
    return P


def forca(P, campo, valor):
    """a força do pedaço em que o valor do campo começa a ser escrito ("bate": "s… · "mais_proxima": "3…) → (a força, as alternativas) ou None"""
    acc = ''
    for t, p, A in P:
        antes = acc; acc += t or ''
        if re.search(r'"%s"\s*:\s*"%s' % (campo, valor), acc) and not re.search(r'"%s"\s*:\s*"%s' % (campo, valor), antes): return p, A
    return None


def mede(n=150):
    n = int(n)
    if not maior.vivo(): sys.exit('o maior não está ligado: este teste não o liga (é só leitura do que está de pé)')
    props, e = pede('/props'); diz('o servidor: %s' % (json.dumps({k: props.get(k) for k in ('build_info', 'model_path', 'total_slots')}, ensure_ascii=False) if props else e))
    # 2) o estado de dentro, do jeito que ela está ligada
    for caminho, corpo in (('/embedding', {'content': 'cliente: caso quebre o meu'}), ('/v1/embeddings', {'input': 'cliente: caso quebre o meu'})):
        r, e = pede(caminho, corpo, 60)
        diz('O ESTADO DE DENTRO por %s: %s' % (caminho, e if e else 'VEIO — %s' % json.dumps(r, ensure_ascii=False)[:200]))
    # 1) a certeza dela
    N, g, ela = juiz.da_prova(); N, g, ela = N[:n], g[:n], ela[:n]; livro, forma = maior.aula('situacao')
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(6)]}))
    C = maior.carregados(); L = {'lora': [{'id': j, 'scale': 0.0} for j in C.values()]} if C else {}; diz('LoRAs carregados no servidor (todos em dose 0 neste teste): %s' % (sorted(C) or 'nenhum'))
    R = []; t0 = time.time()
    for i, q in enumerate(N):
        M = [{'role': 'system', 'content': livro}, {'role': 'user', 'content': q['frase']}]
        pr, e = pede('/apply-template', {'messages': M})
        r, e = pede('/completion', dict({'prompt': pr['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5}, **L)) if pr else (None, e)
        if not r: diz('pergunta %d: %s' % (i + 1, e)); continue
        txt = r.get('content') or ''; P = pedacos(r)
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {}
        agora = str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'
        fb = forca(P, 'bate', '[sn]'); fn = forca(P, 'mais_proxima', r'\d')
        R.append({'pergunta': i + 1, 'gabarito': g[i], 'ela_na_prova': ela[i], 'ela_agora': agora, 'bate': f.get('bate'), 'forca_bate': fb and fb[0], 'alt_bate': fb and fb[1], 'forca_numero': fn and fn[0], 'alt_numero': fn and fn[1]})
        if i < 2: diz('pergunta %d, os primeiros pedaços como vieram: %s' % (i + 1, json.dumps((r.get('completion_probabilities') or [])[:2], ensure_ascii=False)[:600])); diz('   a força do "bate": %s · do número: %s' % (fb, fn))
    diz('%d perguntas em %.0f s · iguais à resposta dela na prova: %d · com a força do "bate" lida: %d · do número: %d' % (len(R), time.time() - t0, sum(x['ela_agora'] == x['ela_na_prova'] for x in R),
        sum(x['forca_bate'] is not None for x in R), sum(x['forca_numero'] is not None for x in R)))
    V = [x for x in R if x['forca_bate'] is not None and x['forca_numero'] is not None]
    def grupo(nome, X):
        if not X: diz('   %-58s nenhuma' % nome); return
        b = sorted(x['forca_bate'] for x in X); k = sorted(x['forca_numero'] for x in X); meio = lambda v: v[len(v) // 2]
        diz('   %-58s %3d · força do "bate": a menor %.3f · meio %.3f · abaixo de 0,9: %d · força do número: a menor %.3f · meio %.3f · abaixo de 0,9: %d' % (nome, len(X), b[0], meio(b), sum(v < .9 for v in b), k[0], meio(k), sum(v < .9 for v in k)))
    diz('==== A CERTEZA DELA separa o certo do errado?')
    grupo('ela disse SIM e ACERTOU a ficha', [x for x in V if x['ela_agora'] != '0' and x['ela_agora'] == x['gabarito']])
    grupo('ela disse SIM e a ficha era OUTRA', [x for x in V if x['ela_agora'] != '0' and x['gabarito'] not in ('0', x['ela_agora'])])
    grupo('ela disse SIM e NENHUMA servia (forçou)', [x for x in V if x['ela_agora'] != '0' and x['gabarito'] == '0'])
    grupo('ela disse NÃO e de fato nenhuma servia', [x for x in V if x['ela_agora'] == '0' and x['gabarito'] == '0'])
    grupo('ela disse NÃO e HAVIA a ficha', [x for x in V if x['ela_agora'] == '0' and x['gabarito'] != '0'])
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True)
    json.dump(R, open(os.path.join(sai, 'certeza.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); diz('guardado na ESCOLA: %s' % os.path.join(sai, 'certeza.json'))


if __name__ == '__main__': mede(*sys.argv[1:2])
