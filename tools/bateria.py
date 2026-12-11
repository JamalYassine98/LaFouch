#!/usr/bin/env python3
"""A BATERIA DA SESSÃO (dono 08/12: "o Argus se encarrega de recarregar essa bateria dos olhos"; work/esbocos/reuniao-unica/ESBOCO.md):
mede, pela própria conversa da sessão (o arquivo .jsonl do Claude Code), se renascer (Fênix) sai mais barato que continuar.
A CONTA DO DONO (08/12 22:5x: "o gasto que é para renascer vs quanto eu estou gastando por manter a conversa longa demais"),
com o PONTO CERTO de 11/12 (dono 18:50–18:54, work/esbocos/sessoes-potenciadas/ESBOCO.md "AS CONTAS MEDIDAS"):

    R = o que custa RENASCER = o que esta conversa pagou para se ligar (do nascer até o 1º "status.py comeco": ler o cartão, as regras,
        o status, o código) — a nova paga o mesmo de novo
    G = o que esta conversa JÁ GASTOU A MAIS relendo o que cresceu desde que se ligou = LER · (C − P), somado passo a passo
        (C = o peso de cada passo; P = o peso logo depois de se ligar, o tamanho em que a nova vai trabalhar)
    RENASCER quando G ≥ R (o gasto de reler o que cresceu igualou o custo de nascer: daqui em diante continuar sai mais caro), ou
    quando a conversa ficou PARADA mais que a guarda do serviço (PAUSA) e acordá-la (ESCREVER · C: tudo relido pelo preço cheio)
    custa mais que nascer (R). Nunca no meio de um passo: no próximo intervalo natural.
    N = R / (LER · (C − P)) = em quantos passos, no peso de agora, renascer se paga (só informa).

Os preços (em "vezes o preço de entrada") saíram dos registros dos olhos–PC de 08–09/12: reler 0,20 e ler novo 8 por milhão, com a
entrada a 4 → LER 0,05 · ESCREVER 2. Antes (08/12–11/12) a regra era um limite fixo (N ≤ 20) com 0,1 e 1,25, e antes ainda
12,5·B/(C−B), que mandava renascer logo depois de se ligar (o dono: "a gente acabou de começar?").
Sem o registro da conversa nesta máquina (a sessão da nuvem depois de continuar por resumo: medido 11/12 19:45) não há como medir o
peso: a bateria DIZ isso e só aconselha pela pausa (sem_medida).

    python3 tools/bateria.py            → a linha da bateria (C, P, R, G e o conselho com o motivo)
    python3 tools/bateria.py --json     → o mesmo em JSON (para o Argus juntar)
"""
import glob, json, os, sys

LER, ESCREVER = 0.05, 2.0   # reler do cache e ler coisa nova, em vezes o preço de entrada (medido nos olhos–PC, 08–09/12)
PAUSA = 3600               # s: a guarda do serviço nos registros do PC (1 h); parada mais que isso, acordar relê tudo pelo preço cheio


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


def pausa(arq):
    """quanto a conversa ficou PARADA antes da última mensagem do dono (s): a hora dela − a hora da linha anterior. Sem horas = 0."""
    import datetime
    def hora(x):
        try: return datetime.datetime.fromisoformat(str(x.get('timestamp')).replace('Z', '+00:00')).timestamp()
        except (ValueError, TypeError, AttributeError): return None
    antes, ult = None, 0
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: x = json.loads(l)
        except ValueError: continue
        if not isinstance(x, dict): continue
        h = hora(x)
        if h is None: continue
        c = (x.get('message') or {}).get('content') if isinstance(x.get('message'), dict) else None
        dono = x.get('type') == 'user' and (isinstance(c, str) or (isinstance(c, list) and any(isinstance(k, dict) and k.get('type') == 'text' for k in c)))
        if dono and antes is not None: ult = h - antes
        antes = h
    return max(0, ult)


def mede(tam, ligou=None, parada=0):
    """C (agora), o nascer (o 1º passo depois do último resumo — uma queda de mais da metade), P (o peso ao se ligar), R, G, N e o conselho."""
    if not tam: return None
    ini = 0
    for i in range(1, len(tam)):
        if tam[i] < tam[i - 1] * 0.5: ini = i   # o resumo (a conversa foi compactada): ali ela "nasceu" de novo
    p = ligou if ligou is not None and ini <= ligou < len(tam) else ini
    R = ESCREVER * tam[ini] + sum(LER * tam[i - 1] + ESCREVER * max(0, tam[i] - tam[i - 1]) for i in range(ini + 1, p + 1))
    B, P, C = tam[ini], tam[p], tam[-1]
    G = sum(LER * max(0, tam[i] - P) for i in range(p + 1, len(tam)))
    E = LER * (C - P)
    N = R / E if E > 0 else float('inf')
    motivo = ('já gastou relendo o que cresceu o mesmo que custa nascer' if G >= R else
              'parada há mais de 1 h: acordar custa mais que nascer' if parada > PAUSA and ESCREVER * C > R else None)
    return {'C': C, 'B': B, 'P': P, 'R': round(R), 'G': round(G), 'N': round(N, 1) if N != float('inf') else None, 'passos': len(tam) - ini,
            'renascer': bool(motivo), 'motivo': motivo}


def sem_medida(ultima, agora=None):
    """sem o registro da conversa aqui: só a PAUSA fala (ultima = a hora do último trabalho anotado no status). None = nada a dizer."""
    import time
    if ultima and (agora or time.time()) - ultima > PAUSA:
        return {'C': 0, 'N': None, 'renascer': True, 'sem_medida': True,
                'motivo': 'sem medida desta conversa aqui; parada há mais de 1 h: acordar relê tudo pelo preço cheio'}
    return None


def linha(m):
    if not m: return 'bateria: não achei a conversa (sem medida)'
    if m.get('sem_medida'): return 'bateria: %s → RENASCER agora, antes de começar (FENIX.md)' % m['motivo']
    if m['N'] is None and not m['renascer']: return 'bateria: leve (C %dk = o peso de trabalho) — seguir' % (m['C'] // 1000)
    return ('bateria: C %dk · ligada em P %dk · nascer custa %dk · já gastou %dk relendo o que cresceu → %s' %
            (m['C'] // 1000, m['P'] // 1000, m['R'] // 1000, m['G'] // 1000,
             ('RENASCER no próximo intervalo (FENIX.md): ' + m['motivo']) if m['renascer'] else 'seguir'))


if __name__ == '__main__':
    a = conversa(); m = mede(*leitura(a), parada=pausa(a)) if a else None
    print(json.dumps(m) if '--json' in sys.argv else linha(m))
