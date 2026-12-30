# A MEDIDA DO "COM QUEM ELE FALA" (30/12, a raiz — dono: "os robôs ainda não entenderam perfeitamente com quem eu estou falando"): a leitura curta DE VERDADE (intelecto.com_quem, o livro escola/intelecto/base/com-quem-fala).
# 1) em falas INVENTADAS, com a resposta certa ao lado; 2) nas últimas falas de mesa DE VERDADE que o PC guardou (cerebro/maior/leituras.jsonl): o que a leitura curta diz, ao lado do que a grande disse — só onde as duas discordam.
# As falas de verdade ficam SÓ na caixa do PC (a saída). Só LÊ: nada é guardado, nenhuma ficha é tocada.
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'com-quem.txt')
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
import time, intelecto
A = ('argus', 'elia', 'stella'); B = ('semp', 'titan', 'argus', 'stella')
F = [   # (a mesa, com quem falava, a última fala de robô, a fala dele, a quem é) — nenhuma é exemplo do livro
 (A, 'stella', 'Prefiro o suco de uva, senhor.', 'Argus, daqui em diante me trate por comandante', ('Argus',)), (A, 'stella', 'Prefiro o suco de uva, senhor.', 'Pode me tratar por comandante', ()), (A, 'argus', 'O estoque confere, senhor.', 'Stella quantos dias tem fevereiro', ('Stella',)),
 (A, 'argus', 'O estoque confere, senhor.', 'Elia, qual é o salmo de hoje?', ('Elia',)), (A, 'stella', 'Posso contar uma piada, senhor?', 'Conta', ()), (A, 'stella', 'Posso contar uma piada, senhor?', 'O Argus anda muito calado, né?', ()),
 (A, 'elia', 'A parábola fala de perdão, senhor.', 'Você acha que a Stella entenderia isso?', ()), (A, 'stella', 'Bom dia, senhor.', 'Gente, vamos começar o dia', ('Argus', 'Elia', 'Stella')), (A, 'argus', 'Pronto, senhor.', 'Valeu Argus', ('Argus',)),
 (A, 'stella', 'Achei bonito, senhor.', 'Argus e Elia, vocês concordam com ela?', ('Argus', 'Elia')), (A, 'argus', 'A tela abriu, senhor.', 'Pergunta para a Elia se ela já terminou', ()), (A, 'stella', 'Sim, senhor.', 'STELLA, VEM CÁ', ('Stella',)),
 (A, 'argus', 'Não achei defeito, senhor.', 'Quanto custa uma armação de titânio?', ()), (B, 'stella', 'Claro, senhor.', 'Titan, dá para baixar o preço das lentes?', ('Titan',)), (B, 'titan', 'Até 10 por cento, senhor.', 'E o Semp consegue divulgar isso?', ()),
 (B, 'titan', 'Até 10 por cento, senhor.', 'Semp, consegue divulgar isso?', ('Semp',)), (B, 'semp', 'Com prazer, senhor.', 'Todos vocês, parabéns pelo trabalho', B), (A, 'stella', 'Eu adoro girassol, senhor.', 'Minha vizinha Marta também gosta', ()),
 (A, 'elia', 'Amém, senhor.', 'Stella, me conta como foi o seu dia', ('Stella',)), (A, 'stella', 'Foi um dia tranquilo, senhor.', 'Que bom. E o seu, Argus?', ('Argus',)), (A, 'argus', 'Sem novidades, senhor.', 'Entendi, obrigado', ()),
 (A, 'stella', 'O senhor quer que eu pesquise?', 'Quero. E fala para o Argus conferir depois', ()),
 (A, 'stella', 'Fiz a lista, senhor.', 'Gente, ficou ótima! Você pode me mandar de novo?', ()), (A, 'argus', 'A luz da vitrine queimou, senhor.', 'Nossa gente, de novo? Você já trocou semana passada', ()), (B, 'stella', 'Sim, senhor.', 'Pessoal, o que vocês acham de um café?', B),
 (A, 'argus', 'Listo, señor.', 'Stella, ¿qué piensas de lo que dijo Argus?', ('Stella',)), (A, 'stella', 'Buenas tardes, señor.', 'Chicos, buen trabajo hoy', ('Argus', 'Elia', 'Stella')), (A, 'stella', 'Claro, señor.', 'Dile a Elia que ya vuelvo', ()),
 (A, 'elia', 'Bom descanso, senhor.', 'Galera, até amanhã', ('Argus', 'Elia', 'Stella')), (A, 'stella', 'Achei uma receita, senhor.', 'Meu Deus, gente, que delícia. Me passa', ()),
]
if __name__ == '__main__':
    open(SAIDA, 'w', encoding='utf-8').close(); ok = 0; T = []
    for mesa, falava, ultima, fala, certo in F:
        t = time.time()
        try: r = intelecto.com_quem(fala, mesa, falava, [(falava, ultima)])
        except Exception as e: diz('ERRO · %s: %s' % (fala, str(e)[:300])); continue
        T.append(time.time() - t); c = tuple(sorted(r)) == tuple(sorted(x.capitalize() for x in certo)); ok += c
        diz('%s · falava com %s · "%s" → %s%s' % ('CERTO ' if c else 'ERRADO', falava, fala, list(r), '' if c else '   (o certo: %s) · a leitura inteira: %s' % ([x.capitalize() for x in certo], json.dumps(getattr(intelecto.com_quem, 'leu', {}), ensure_ascii=False))))
    diz('\n===== inventadas: %d de %d · cada leitura levou de %.1f a %.1f s (a média: %.1f s)\n' % (ok, len(F), min(T or [0]), max(T or [0]), sum(T) / max(len(T), 1)))
    # 2) as de verdade: só na caixa do PC
    L = []
    try:
        for l in open(os.path.join(os.path.dirname(casa.pc_central()), 'cerebro', 'maior', 'leituras.jsonl'), encoding='utf-8'):
            try: a = json.loads(l)
            except ValueError: continue
            if a.get('passo') == 'ler' and a.get('quem') == 'dono' and 'para' in (a.get('pensou') or {}) and a.get('em', '') >= '2026-12-29': L.append(a)
    except OSError as e: diz('não li as leituras: %s' % e)
    visto, V = set(), []
    for a in L:
        f = ' '.join(str(a.get('frase') or '').split())
        if f and f not in visto: visto.add(f); V.append(a)
    igual = 0; D = []
    for a in V:
        fio = [(q, t) for q, t in (a.get('fio') or []) if not str(q).startswith('o que o rob')]; falava = next((str(q).lower() for q, _ in reversed(fio) if str(q).lower() in A), 'stella')
        try: r = intelecto.com_quem(a['frase'], A, falava, fio)
        except Exception as e: diz('ERRO: %s' % str(e)[:200]); continue
        g = tuple(x for x in ('Argus', 'Elia', 'Stella') if x in (a['pensou'].get('para') or []))
        eu = (falava.capitalize(),)
        if (tuple(r) or eu) == (g or eu): igual += 1   # [] quer dizer "quem estava falando": dizer o nome dele dá no mesmo
        else: D.append('%s · falava com %s · "%s" → a curta: %s · a grande: %s' % (a.get('em', '')[5:16], falava, ' '.join(a['frase'].split())[:110], list(r), list(g)) + ' · a leitura inteira: %s' % json.dumps(getattr(intelecto.com_quem, 'leu', {}), ensure_ascii=False))
    diz('===== de verdade: %d falas de mesa desde 29/12 · as duas leituras deram no mesmo em %d · deram em robôs diferentes em %d:' % (len(V), igual, len(D)))
    for d in D: diz(' ', d)
