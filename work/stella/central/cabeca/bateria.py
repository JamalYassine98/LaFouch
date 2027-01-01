"""▰ A BATERIA: quanto pesa uma conversa do Claude, e quando vale a pena recomeçar leve. A cada passo ela relê tudo: a conversa cresce, e cada resposta custa mais do
que a anterior.

    o registro da conversa (o .jsonl do Claude Code) → o peso de cada passo → ◇ recarregar sai mais barato? · ◇ parada há mais de 1 hora? → recarrega, e o porquê; ou segue

A conta (dono 08, 11 e 12/12), em "vezes o preço de entrada": ler coisa nova custa ESCREVER, e reler o que já leu, LER (medidos nos registros do PC)
    R = o que custa recarregar: o que esta conversa pagou para nascer e se ligar; a nova paga o mesmo
    E = quanto cada passo, daqui em diante, custa a mais aqui do que na nova
    N = R / E: em quantos passos recarregar se paga · F = os passos que ainda faltam → recarrega quando F ≥ N
Só olha para a frente: o que já foi gasto não volta. É a página "A BATERIA" do circuito: quem mede é a vaga da cabeça, quando chega uma fala nova (vagas.continua), e o
Claudinho, no começo e no fim de cada pedido (tools/status.py).

    python3 work/stella/central/cabeca/bateria.py [--faltam N] → a conta desta conversa"""
import datetime, glob, json, os, statistics, sys, time

LER, ESCREVER = 0.05, 2.0
PAUSA = 3600                    # s: depois disso o serviço esquece a conversa, e acordá-la relê tudo pelo preço cheio


def registro(pasta=None):
    """o da conversa que está rodando nesta máquina: o que foi escrito por último (None: não há)"""
    return max(glob.glob(os.path.join(pasta or os.path.expanduser('~/.claude/projects'), '*', '*.jsonl')), key=os.path.getmtime, default=None)


def _hora(x):
    try: return datetime.datetime.fromisoformat(str(x.get('timestamp')).replace('Z', '+00:00')).timestamp()
    except ValueError: return None


def le(arq):
    """O REGISTRO, numa leitura só → passos: o peso de cada um (o que entrou nele: o novo e o relido) · ligou: o passo em que ela se ligou (o primeiro "status.py
    comeco": até ali, só lia as regras) · tarefas: quantos passos levou cada uma (do "comeco" ao "fim") · falas: quantos passos gastou cada fala do dono · ultima:
    a hora da última coisa escrita nele"""
    R = {'passos': [], 'ligou': None, 'tarefas': [], 'falas': [], 'ultima': None}; comeco, contados = None, set()
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: x = json.loads(l)
        except ValueError: continue
        if not isinstance(x, dict): continue
        m = x['message'] if isinstance(x.get('message'), dict) else {}; c, usou, h = m.get('content'), m.get('usage'), _hora(x)
        partes = [k for k in c if isinstance(k, dict)] if isinstance(c, list) else []
        falou = x.get('type') == 'user' and (isinstance(c, str) or any(k.get('type') == 'text' for k in partes)); dela = not x.get('isSidechain') and not x.get('isMeta')
        if h is not None: R['ultima'] = h
        if usou: R['passos'].append(sum(usou.get(k, 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')))
        if falou and dela: R['falas'].append(0)
        elif usou and dela and R['falas'] and m.get('id') not in contados: contados.add(m.get('id')); R['falas'][-1] += 1      # a mesma resposta vem em várias linhas: conta uma vez
        feito = ' '.join(json.dumps(k.get('input', {})) for k in partes if k.get('type') == 'tool_use') if R['passos'] else ''; agora = len(R['passos']) - 1
        if 'status.py comeco' in feito: comeco = agora; R['ligou'] = agora if R['ligou'] is None else R['ligou']
        if 'status.py fim' in feito and comeco is not None: R['tarefas'].append(agora - comeco); comeco = None
    return R


def parada(L):
    """há quantos segundos a conversa está parada, agora: é esta pausa que acordar paga; a de antes da última fala já foi paga"""
    return max(0, time.time() - L['ultima']) if L['ultima'] else 0


def mede(passos, ligou=None, parada=0, faltam=None):
    """A BATERIA MEDE → {C: o peso de agora, P: o de quando se ligou, R, E, N, F, motivo: por que recarregar (None: segue)}; None: não há o que medir"""
    if not passos: return None
    nasceu = max((i for i in range(1, len(passos)) if passos[i] < passos[i - 1] * 0.5), default=0)      # a conversa foi resumida: caiu para menos da metade, e ali nasceu de novo
    p = ligou if ligou is not None and nasceu <= ligou < len(passos) else nasceu; C, P = passos[-1], passos[p]
    R = ESCREVER * passos[nasceu] + sum(LER * passos[i - 1] + ESCREVER * max(0, passos[i] - passos[i - 1]) for i in range(nasceu + 1, p + 1))
    E = LER * (C - P); N = R / E if E > 0 else None; F = round(faltam) if faltam else None
    compensa, dormiu = bool(F and N is not None and F >= N), parada > PAUSA and ESCREVER * C > R
    return {'C': C, 'P': P, 'R': round(R), 'E': round(E), 'N': None if N is None else round(N, 1), 'F': F,
            'motivo': 'os ~%d passos que faltam custam aqui %dk a mais; recarregar custa %dk' % (F, F * E // 1000, R // 1000) if compensa else 'parada há mais de 1 h: acordar custa mais que recarregar' if dormiu else None}


def da_cabeca(arq):
    """a conta de uma conversa da cabeça, para a fala que chegou: falta o que uma fala comum gasta (a do meio; a primeira não conta, que é o nascer)"""
    L = le(arq); return mede(L['passos'], None, parada(L), statistics.median(L['falas'][1:]) if L['falas'][1:] else None)


def do_claudinho(arq, faltam=None, ultimo=0):
    """a conta da conversa do Claudinho: falta o que ele disser, ou o que uma tarefa dele costuma levar. Sem o registro nesta máquina (ele trabalha na nuvem) não há
    peso a medir: só a pausa fala, pela hora do último trabalho dele"""
    L = le(arq) if arq else None; T = L['tarefas'] if L else []; m = mede(L['passos'], L['ligou'], parada(L), faltam or (sum(T) / len(T) if T else None)) if L else None
    return m or ({'motivo': 'sem medida desta conversa aqui, e parada há mais de 1 h: acordar relê tudo pelo preço cheio'} if ultimo and time.time() - ultimo > PAUSA else None)


def conta(m):
    """a bateria, numa linha"""
    if not m: return 'bateria: sem medida desta conversa aqui'
    fim = 'RECARREGAR no próximo intervalo (work/esbocos/BATERIA.md): ' + m['motivo'] if m['motivo'] else 'seguir'
    if 'C' not in m: return 'bateria: ' + fim
    return 'bateria: pesa %dk, e se ligou com %dk · recarregar custa %dk · cada passo aqui custa %.1fk a mais (recarregar se paga em %s passos; faltam ~%s) · %s' % (m['C'] // 1000, m['P'] // 1000, m['R'] // 1000, m['E'] / 1000, m['N'] or '—', m['F'] or '?', fim)


if __name__ == '__main__': print(conta(do_claudinho(registro(), next((float(b) for a, b in zip(sys.argv, sys.argv[1:]) if a == '--faltam'), None))))
