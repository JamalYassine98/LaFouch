"""A MEDIDA DO INTELECTO: ele lê frases que nunca viu, da memória, e diz os pedaços de cada uma (a categoria, e sobre o quê) e o peso dela; o leitor pequeno lê as mesmas, para comparar.

    algumas frases de cada categoria (_frases) → os dois leem (_le) → a conta (_conta): quantas categorias certas, e o tempo de cada frase

Só mede: nada vai ao cérebro. Uso: treina.py gerador. É um item da página "treino_outros" do circuito."""
import collections, json, os, random, time
import numpy as np
import casa, bibliotecaria, treino_fichas
from leitor import frase as cl; from indice_do_sentido import notas
from intelecto.modelo import GERADOR, ligado

POR_CATEGORIA = 4
PORTA = 8137                                         # a de medir: a da conversa fica com ela
PESOS = ('simples', 'normal', 'pesado', 'muito')      # os da régua da frase
PEDIDO = 'Leia e interprete a frase.'                 # uma ordem só: com um papel ("você é…"), ele gastava o limite pensando no papel
DO_DONO = [(None, 'argus', 'Argus, toque em Ajustes', 'dono'), (None, 'lulinet', 'Boa tarde, eu quero óculos polarizado', 'cliente')]      # sem resposta certa: só para ler


def mede():
    tr, P, C = _frases()
    forma = {'type': 'object', 'required': ['pedacos', 'peso'], 'additionalProperties': False, 'properties': {      # curta: cada pedaço escrito custa tempo
        'pedacos': {'type': 'array', 'minItems': 1, 'maxItems': 4, 'items': {'type': 'object', 'required': ['categoria', 'sobre'], 'additionalProperties': False,
                    'properties': {'categoria': {'type': 'string', 'enum': C}, 'sobre': {'type': 'string', 'maxLength': 60}}}},
        'peso': {'type': 'string', 'enum': list(PESOS)}}}
    with ligado(print, PORTA) as anota:
        L = bibliotecaria.ligado(); anota(PEDIDO, 'bom dia', forma)      # a primeira leitura esquenta
        R = [_le(anota, forma, L, tr, *p) for p in P]
    r = _conta(R); json.dump(r, open(casa.pc_escola('candidatos', GERADOR[0], 'medida-%s.json' % time.strftime('%Y%m%d-%H%M'), materia='intelecto'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('A MEDIDA DO GERADOR (%d frases nunca vistas): ' % r['frases'] + json.dumps({k: v for k, v in r.items() if k != 'linhas'}, ensure_ascii=False))


def _frases():
    """→ as fichas · algumas frases nunca vistas de cada categoria, e as do dono: (a ficha, de quem é, a frase, quem fala) · as categorias"""
    tr, _, prova = treino_fichas.le('pt'); rnd = random.Random(7); por = collections.defaultdict(list)
    for g, of, j in prova: por[tr[g][0].get('categoria')].append((g, of, j, 'cliente' if tr[g][0].get('para') == 'cliente' else 'dono'))
    C = sorted(c for c in por if c); return tr, [x for c in C for x in rnd.sample(por[c], min(POR_CATEGORIA, len(por[c])))] + DO_DONO, C


def _le(anota, forma, L, tr, g, of, j, quem):
    """os dois leem a frase → a linha da medida"""
    x = tr[g][0] if g else {}; robo = casa.quem_le(of); frase = j.replace('{robo}', robo.capitalize()).strip(' ,'); f, seg, n, tm = anota(PEDIDO, frase, forma, 600)
    r = {'frase': frase, 'robo': robo, 'quem': quem, 'categoria': x.get('categoria'), 'situacao': x.get('situacao'), 'ficha': f, 's': seg, 'pedacos_escritos': n, 'ms_ler': tm.get('prompt_ms'), 'ms_escrever': tm.get('predicted_ms')}
    V, regua = (L['gavetas'].get('pt'), L['regua'].get('pt')) if L else (None, None)
    if g and V is not None:      # o leitor pequeno: a categoria da ficha mais perto, e se a régua o deixava responder
        s = notas(V, L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], of, 'dono'); i = np.argsort(-s)[:2]
        r.update(hoje=tr.get(str(V['nomes'][i[0]]), ({},))[0].get('categoria'), hoje_certeza=bool(s[i[0]] >= regua['minimo'] and s[i[0]] - s[i[1]] >= regua['margem']))
    print('%.2f s · %s · %s → %s' % (seg, frase[:60], x.get('categoria') or '—', json.dumps(f, ensure_ascii=False)[:200])); return r


def _conta(R):
    """as linhas → a conta inteira"""
    M = [r for r in R if r['categoria']]; cem = lambda vale: round(100 * sum(map(bool, map(vale, M))) / (len(M) or 1), 1); meio = lambda T: T[len(T) // 2] if T else None
    pedacos = lambda r: [p for p in (r['ficha'].get('pedacos') or []) if isinstance(p, dict)]; categorias = lambda r: [p.get('categoria') for p in pedacos(r)]; certo = lambda r: r.get('hoje') == r['categoria']
    S = [(casa.sem_acento(str(p.get('sobre') or '').lower()), casa.sem_acento(r['frase'].lower())) for r in R for p in pedacos(r) if str(p.get('sobre') or '').strip()]; T = sorted(r['s'] for r in R)
    return {'candidato': GERADOR[1], 'frases': len(M), 'gerador_categoria_certa_%': cem(lambda r: r['categoria'] in categorias(r)), 'gerador_1o_pedaco_certo_%': cem(lambda r: categorias(r)[:1] == [r['categoria']]),
            'gerador_ilegiveis': sum('ilegivel' in r['ficha'] for r in R), 'gerador_pensou_em': sum(bool(r['ficha'].get('pensou')) for r in R), 'segundos_sem_pensar': meio(sorted(r['s'] for r in R if not r['ficha'].get('pensou'))),
            'sobre_escritos': len(S), 'sobre_inventados': sum(s not in f for s, f in S),      # inventado = palavras que não estão na frase
            'hoje_categoria_certa_%': cem(certo),
            'hoje_com_a_regua_%': {'certo': cem(lambda r: r.get('hoje_certeza') and certo(r)), 'errado': cem(lambda r: r.get('hoje_certeza') and not certo(r)), 'duvida': cem(lambda r: not r.get('hoje_certeza'))},
            'segundos_por_frase': {'mediana': meio(T), 'pior': T[-1] if T else None, 'melhor': T[0] if T else None}, 'linhas': R}
