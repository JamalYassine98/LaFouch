#!/usr/bin/env python3
"""A BATERIA DA SESSÃO (dono 08/12: "o Argus se encarrega de recarregar essa bateria dos olhos"; work/esbocos/reuniao-unica/ESBOCO.md):
mede, pela própria conversa da sessão (o arquivo .jsonl do Claude Code), se recarregar sai mais barato que continuar.
A CONTA DO DONO (08/12 22:5x: "o gasto que é para recarregar vs quanto eu estou gastando por manter a conversa longa demais"),
com o PONTO CERTO de 11/12 (dono 18:50–18:54, work/esbocos/sessoes-potenciadas/ESBOCO.md "AS CONTAS MEDIDAS"):

    R = o que custa RECARREGAR = o que esta conversa pagou para se ligar (do nascer até o 1º "status.py comeco": ler o cartão, as regras,
        o status, o código) — a nova paga o mesmo de novo
    G = o que esta conversa JÁ GASTOU A MAIS relendo o que cresceu desde que se ligou = LER · (C − P), somado passo a passo
        (C = o peso de cada passo; P = o peso logo depois de se ligar, o tamanho em que a nova vai trabalhar)
    E = LER · (C − P) = o que CADA PASSO daqui em diante custa a mais aqui do que na sessão nova
    N = R / E = em quantos passos, no peso de agora, recarregar se paga
    F = os passos que FALTAM: a média das tarefas desta conversa (de cada "status.py comeco" ao "fim" seguinte), ou o que a sessão disser
        (--faltam N) quando sabe que a próxima tarefa é maior
    RECARREGAR quando F ≥ N (o que ainda vai gastar aqui passa do custo de recarregar), ou quando a conversa ficou PARADA mais que a guarda do
    serviço (PAUSA) e acordá-la (ESCREVER · C: tudo relido pelo preço cheio) custa mais que recarregar (R). Nunca no meio de um passo.
    G = o que já gastou a mais (só informa). OLHAR PARA FRENTE (dono 12/12: "de essa melhoria na bateria"): até 12/12 a regra era G ≥ R —
    o que já foi gasto não volta, recarregando ou não; mandava recarregar mesmo com pouco trabalho pela frente.

Os preços (em "vezes o preço de entrada") saíram dos registros dos olhos–PC de 08–09/12: reler 0,20 e ler novo 8 por milhão, com a
entrada a 4 → LER 0,05 · ESCREVER 2. Antes (08/12–11/12) a regra era um limite fixo (N ≤ 20) com 0,1 e 1,25, e antes ainda
12,5·B/(C−B), que mandava recarregar logo depois de se ligar (o dono: "a gente acabou de começar?").
Sem o registro da conversa nesta máquina (a sessão da nuvem depois de continuar por resumo: medido 11/12 19:45) não há como medir o
peso: a bateria DIZ isso e só aconselha pela pausa (sem_medida).

    python3 work/stella/robos/argus/bateria.py            → a linha da bateria (C, P, R, G e o conselho com o motivo)
    python3 work/stella/robos/argus/bateria.py --json     → o mesmo em JSON (para o Argus juntar)
"""
import glob, json, os, sys

LER, ESCREVER = 0.05, 2.0   # reler do cache e ler coisa nova, em vezes o preço de entrada (medido nos olhos–PC, 08–09/12)
PAUSA = 3600               # s: a guarda do serviço nos registros do PC (1 h); parada mais que isso, acordar relê tudo pelo preço cheio


def conversa(pasta=None):
    """o .jsonl mais novo das conversas deste projeto (a sessão que está rodando é a que escreveu por último)."""
    pasta = pasta or os.path.expanduser('~/.claude/projects')
    fs = sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl')), key=os.path.getmtime)
    return fs[-1] if fs else None


LIGOU = ('status.py comeco',)
FIM = ('status.py fim',)   # o 1º trabalho de verdade: a regra 1 manda marcar antes de mexer — até ali é o se ligar


def leitura(arq, tarefas=None):
    """os passos (tokens de entrada de cada um: novos + lidos do cache + escritos no cache) e o passo em que a sessão se LIGOU.
    tarefas = uma lista: recebe o tamanho (em passos) de cada tarefa feita — de um "status.py comeco" ao "fim" seguinte."""
    out, ligou, comeco = [], None, None
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: m = json.loads(l).get('message')
        except ValueError: continue
        if not isinstance(m, dict): continue
        u = m.get('usage')
        if u: out.append(u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0))
        cmd = ' '.join(json.dumps(c.get('input', {})) for c in m.get('content') if isinstance(c, dict) and c.get('type') == 'tool_use') if out and isinstance(m.get('content'), list) else ''
        if any(x in cmd for x in LIGOU):
            if ligou is None: ligou = len(out) - 1
            comeco = len(out) - 1
        if any(x in cmd for x in FIM) and comeco is not None:
            if tarefas is not None: tarefas.append(len(out) - 1 - comeco)
            comeco = None
    return out, ligou


def passos(arq): return leitura(arq)[0]


def por_fala(arq):
    """os passos que uma fala COMUM do dono gasta nesta conversa: a do meio (a mediana), sem a 1ª — que é o nascer. None = só há o nascer (nada a dizer).
    (dono 24/12 15:17, work/esbocos/motor-demora: até aqui era a média com o nascer e os trabalhos grandes dentro — previa 73 passos para uma fala que gasta de 1 a 4,
    e a conversa nascia outra vez logo depois de nascer.) Um passo = uma resposta do motor (o registro repete a mesma em várias linhas: conta uma vez, pelo id)."""
    import statistics
    F, vistos = [], set()
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: x = json.loads(l)
        except ValueError: continue
        m = x.get('message') if isinstance(x, dict) and not x.get('isSidechain') and not x.get('isMeta') else None
        if not isinstance(m, dict): continue
        c = m.get('content')
        if x.get('type') == 'user' and (isinstance(c, str) or (isinstance(c, list) and any(isinstance(k, dict) and k.get('type') == 'text' for k in c))): F.append(0)
        elif m.get('usage') and F and m.get('id') not in vistos: vistos.add(m.get('id')); F[-1] += 1
    return statistics.median(F[1:]) if F[1:] else None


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


def mede(tam, ligou=None, parada=0, faltam=None):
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
    F = round(faltam) if faltam else None
    motivo = ('os ~%d passos que faltam custam aqui %dk a mais; recarregar custa %dk' % (F, F * E // 1000, R // 1000) if F and F >= N else
              'parada há mais de 1 h: acordar custa mais que recarregar' if parada > PAUSA and ESCREVER * C > R else None)
    return {'C': C, 'B': B, 'P': P, 'R': round(R), 'G': round(G), 'E': round(E), 'N': round(N, 1) if N != float('inf') else None, 'F': F,
            'passos': len(tam) - ini, 'recarregar': bool(motivo), 'motivo': motivo}


def sem_medida(ultima, agora=None):
    """sem o registro da conversa aqui: só a PAUSA fala (ultima = a hora do último trabalho anotado no status). None = nada a dizer."""
    import time
    if ultima and (agora or time.time()) - ultima > PAUSA:
        return {'C': 0, 'N': None, 'recarregar': True, 'sem_medida': True,
                'motivo': 'sem medida desta conversa aqui; parada há mais de 1 h: acordar relê tudo pelo preço cheio'}
    return None


def linha(m):
    if not m: return 'bateria: não achei a conversa (sem medida)'
    if m.get('sem_medida'): return 'bateria: %s → RECARREGAR agora, antes de começar (BATERIA.md)' % m['motivo']
    if m['N'] is None and not m['recarregar']: return 'bateria: leve (C %dk = o peso de trabalho) — seguir' % (m['C'] // 1000)
    return ('bateria: C %dk · ligada em P %dk · recarregar custa %dk · cada passo aqui custa %.1fk a mais (recarregar se paga em %s passos) · faltam ~%s · %s' %
            (m['C'] // 1000, m['P'] // 1000, m['R'] // 1000, m.get('E', 0) / 1000, m['N'], m.get('F') or '?',
             ('RECARREGAR no próximo intervalo (BATERIA.md): ' + m['motivo']) if m['recarregar'] else 'seguir'))


def agora(arq, faltam=None):
    """A MEDIDA DE AGORA, num lugar só (o status.py comeco/fim e a linha de comando): os passos que FALTAM = o que a sessão disse, ou a
    média das tarefas feitas nesta conversa (sem tarefa terminada ainda: nada — só a pausa fala)."""
    T = []; tam, ligou = leitura(arq, T)
    m = mede(tam, ligou, parada=pausa(arq), faltam=faltam or (sum(T) / len(T) if T else None))
    if m: m['tarefas'] = T
    return m


if __name__ == '__main__':
    a = conversa(); f = next((float(sys.argv[i + 1]) for i, x in enumerate(sys.argv[:-1]) if x == '--faltam'), None)
    m = agora(a, f) if a else None
    print(json.dumps(m) if '--json' in sys.argv else linha(m))
