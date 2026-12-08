#!/usr/bin/env python3
"""A BATERIA DA SESSÃO (dono 08/12: "o Argus se encarrega de recarregar essa bateria dos olhos"; work/esbocos/reuniao-unica/ESBOCO.md):
mede, pela própria conversa da sessão (o arquivo .jsonl do Claude Code), se renascer (Fênix) sai mais barato que continuar.
A CONTA DO DONO (08/12 22:5x: "o gasto que é para renascer vs quanto eu estou gastando por manter a conversa longa demais"):

    R = o que custa RENASCER = o que esta conversa pagou para se ligar (do nascer até o 1º "status.py comeco": ler FENIX, regras,
        status, código) — a nova paga o mesmo de novo
    E = o que se paga A MAIS por passo por continuar longa = 0,1 · (C − P)   (C = o peso agora; P = o peso logo depois de se ligar,
        o tamanho em que a nova vai trabalhar; reler do cache custa ~10%, escrever no cache ~125%)
    N = R / E = em quantos passos renascer se paga. Com N ≤ 20 e trabalho pela frente = renascer no próximo intervalo natural.

Antes (até 08/12) a conta era 12,5·B/(C−B): punha o nascer como só o 1º passo e mandava renascer logo depois de se ligar — uma
conversa que acabou de começar parecia "pesada" (o dono: "a gente acabou de começar?").

    python3 tools/bateria.py            → a linha da bateria (C, P, R, N e o conselho)
    python3 tools/bateria.py --json     → o mesmo em JSON (para o Argus juntar)
"""
import glob, json, os, sys

RENASCE_SE = 20   # passos: com N abaixo disto, renascer já se paga logo


def conversa(pasta=None):
    """o .jsonl mais novo das conversas deste projeto (a sessão que está rodando é a que escreveu por último)."""
    pasta = pasta or os.path.expanduser('~/.claude/projects')
    fs = sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl')), key=os.path.getmtime)
    return fs[-1] if fs else None


LIGOU = ('status.py comeco',)   # o 1º trabalho de verdade: a regra 1 manda marcar antes de mexer — até ali é o se ligar


def leitura(arq):
    """os passos (tokens de entrada de cada um: novos + lidos do cache + escritos no cache) e o passo em que a sessão se LIGOU."""
    out, ligou = [], None
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: m = json.loads(l).get('message')
        except ValueError: continue
        if not isinstance(m, dict): continue
        u = m.get('usage')
        if u: out.append(u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0))
        if ligou is None and out and isinstance(m.get('content'), list) and any(
                isinstance(c, dict) and c.get('type') == 'tool_use' and any(x in json.dumps(c.get('input', {})) for x in LIGOU) for c in m['content']):
            ligou = len(out) - 1
    return out, ligou


def passos(arq): return leitura(arq)[0]


def mede(tam, ligou=None):
    """C (agora), o nascer (o 1º passo depois do último resumo — uma queda de mais da metade), P (o peso ao se ligar), R, E e N."""
    if not tam: return None
    ini = 0
    for i in range(1, len(tam)):
        if tam[i] < tam[i - 1] * 0.5: ini = i   # o resumo (a conversa foi compactada): ali ela "nasceu" de novo
    p = ligou if ligou is not None and ini <= ligou < len(tam) else ini
    R = 1.25 * tam[ini] + sum(0.1 * tam[i - 1] + 1.25 * max(0, tam[i] - tam[i - 1]) for i in range(ini + 1, p + 1))
    B, P, C = tam[ini], tam[p], tam[-1]
    E = 0.1 * (C - P)
    N = R / E if E > 0 else float('inf')
    return {'C': C, 'B': B, 'P': P, 'R': round(R), 'N': round(N, 1) if N != float('inf') else None, 'passos': len(tam) - ini,
            'renascer': N <= RENASCE_SE}


def linha(m):
    if not m: return 'bateria: não achei a conversa'
    if m['N'] is None: return 'bateria: leve (C %dk = o peso de trabalho) — seguir' % (m['C'] // 1000)
    return ('bateria: C %dk · ligada em P %dk · renascer custa %dk · continuar custa %dk a mais por passo → renascer se paga em %s passos → %s' %
            (m['C'] // 1000, m['P'] // 1000, m['R'] // 1000, round(0.1 * (m['C'] - m['P'])) // 1000, m['N'],
             'RENASCER no próximo intervalo (FENIX.md)' if m['renascer'] else 'seguir'))


if __name__ == '__main__':
    a = conversa(); m = mede(*leitura(a)) if a else None
    print(json.dumps(m) if '--json' in sys.argv else linha(m))
