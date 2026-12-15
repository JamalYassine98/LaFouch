"""O SINAL DE VIDA HONESTO do plantão (Stella passo 5; prova: work/stella/provas/prova_plantao.py).
Um lugar só para o juízo da saúde: o plantão escreve, e o escudinho, a ponte e o app leem — todos com as mesmas regras.

Caso real (05/12): a internet de casa caiu, um `git fetch` sem prazo prendeu o plantão desde 04/12, o coração seguiu batendo
"vivo" e escondeu o travamento. Por isso a saúde tem três partes — vivo, online, atualizado — e cada ETAPA tem um PRAZO:
etapa no prazo = trabalhando (nunca "travado"; dono 03/12 19:50); passou do prazo = travado, mesmo com o coração batendo."""
import os, json, time, signal, shutil, subprocess

VIVO_MAX = 60   # o coração bate a cada 10 s; 60 s sem batida = parado (o mesmo número do escudinho)


def grava(caminho, dado, tentativas=20, pausa=0.05):
    """o jeito único de gravar um arquivo de estado que outro lê ao mesmo tempo (o plantão escreve, o escudinho lê):
    grava ao lado e troca de uma vez. No Windows a troca falha enquanto alguém está com o arquivo aberto para ler — caso de 05/12:
    6 "Permission denied" no estado.json —, então a troca espera o intelecto soltar (até 1 s). Não deu = False (a próxima batida
    grava); nunca derruba quem chamou e nunca deixa o arquivo pela metade."""
    os.makedirs(os.path.dirname(caminho) or '.', exist_ok=True)
    tmp = caminho + '.%d.tmp' % os.getpid()
    with open(tmp, 'w', encoding='utf-8') as f: json.dump(dado, f, ensure_ascii=False)
    for i in range(tentativas):
        try: os.replace(tmp, caminho); return True
        except PermissionError:
            if i + 1 < tentativas: time.sleep(pausa)
    try: os.remove(tmp)
    except OSError: pass
    return False


def prazo_rede():
    """quanto a busca do código pode esperar a rede (segundos). ARGUS_PRAZO_REDE muda (a prova usa 3)."""
    return int(os.environ.get('ARGUS_PRAZO_REDE', '120'))


# o prazo de cada etapa do plantão (segundos). Um pedido do Argus pode levar até 90 min; a busca, o prazo da rede e mais um pouco.
PRAZOS = {'esperando pedidos': 120, 'buscando o código': None, 'conferindo o app': 5400, 'conferindo o site': 5400,
          'voz': 3600, 'gesto': 3600, 'stella': 1800}
PRAZO_OUTRA = 5400


def etapa(nome, agora=None):
    """o que o plantão grava ao entrar numa etapa: o nome, desde quando e o prazo dela."""
    p = PRAZOS.get(nome, PRAZO_OUTRA)
    return {'etapa': nome, 'desde': agora or time.time(), 'prazo': p if p is not None else prazo_rede() + 60}


def _roda(cmd, prazo):
    """roda com prazo e, se passar, mata o grupo inteiro (o git deixa filhos — ssh, https — que seguram a saída e prendem quem espera)."""
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        out, err = p.communicate(timeout=prazo); return p.returncode, out, err
    except subprocess.TimeoutExpired:
        try: os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
        p.communicate(); return None, '', ''


def busca_codigo(raiz):
    """busca o main no GitHub dentro do prazo da rede. Nunca fica presa: sem rede, desiste e diz por quê.
    → {online, atualizado, commit, motivo}. Só busca; quem aplica as peças é o plantão."""
    git = shutil.which('git') or 'git'
    rc, _, err = _roda([git, '-C', raiz, 'fetch', '-q', 'origin', 'main'], prazo_rede())
    if rc is None:
        return {'online': False, 'atualizado': False, 'commit': None, 'motivo': 'a rede não respondeu em %d s (internet caída?)' % prazo_rede()}
    if rc != 0:
        return {'online': False, 'atualizado': False, 'commit': None, 'motivo': 'o GitHub recusou a busca: ' + (err.strip()[-200:] or 'sem detalhe')}
    rc, out, _ = _roda([git, '-C', raiz, 'rev-parse', 'origin/main'], 30)
    c = (out or '').strip()
    if rc != 0 or not c:
        return {'online': True, 'atualizado': False, 'commit': None, 'motivo': 'buscou, mas não achou o main'}
    return {'online': True, 'atualizado': True, 'commit': c[:10], 'motivo': None}


def saude(e, agora=None):
    """o juízo, a partir do estado.json: {vivo, online, atualizado, situacao, motivo}.
    situacao: parado (sem batida) · travado (etapa passou do prazo) · esperando · trabalhando."""
    agora = agora or time.time(); e = e or {}
    vivo = agora - float(e.get('vivo') or 0) <= VIVO_MAX
    s = {'vivo': vivo, 'online': e.get('online'), 'atualizado': e.get('atualizado'), 'commit': e.get('commit'),
         'etapa': e.get('etapa'), 'situacao': None, 'motivo': None}
    passou = agora - float(e.get('desde') or agora)
    if not vivo:
        s['situacao'] = 'parado'; s['motivo'] = 'sem batida há mais de %d s' % VIVO_MAX
    elif e.get('prazo') and passou > float(e['prazo']):
        s['situacao'] = 'travado'
        s['motivo'] = 'a etapa "%s" passou do prazo (%d min de %d)' % (e.get('etapa'), passou // 60, float(e['prazo']) // 60)
    elif e.get('etapa') in (None, 'esperando pedidos'):
        s['situacao'] = 'esperando'
    else:
        s['situacao'] = 'trabalhando'
    if not s['motivo'] and e.get('online') is False: s['motivo'] = e.get('motivo_rede') or 'sem internet'
    return s


def escudinho_decide(e, agora, caixa):
    """o que o escudinho faz agora: 'religar' ou None. Religa quando o dono pede (pedido religar-*.json na caixa, que vai para
    feitos/) ou quando a saúde diz parado/travado. Não mexe em nenhum outro pedido."""
    ped = os.path.join(caixa, 'pedidos'); feitos = os.path.join(caixa, 'feitos')
    pedidos = sorted(f for f in os.listdir(ped) if f.startswith('religar') and f.endswith('.json')) if os.path.isdir(ped) else []
    if pedidos:
        os.makedirs(feitos, exist_ok=True)
        for f in pedidos: os.replace(os.path.join(ped, f), os.path.join(feitos, f))
        return 'religar'
    return 'religar' if saude(e, agora)['situacao'] in ('parado', 'travado') else None
