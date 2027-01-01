"""O SINAL DE VIDA HONESTO do plantão (Stella passo 5; prova: work/stella/provas/prova_plantao.py).
Um lugar só para o juízo da saúde: o plantão escreve, e o escudinho, a ponte e o app leem — todos com as mesmas regras.

Caso real (05/12): a internet de casa caiu, um `git fetch` sem prazo prendeu o plantão desde 04/12, o coração seguiu batendo
"vivo" e escondeu o travamento. Por isso a saúde tem três partes — vivo, online, atualizado.
SEM RELÓGIO (dono 21/12 19:35: "Prefiro o 2"): não há batida nem prazo de etapa. VIVO = o processo do plantão existe (quem o ligou — o
escudinho — sabe na hora quando ele sai; no próprio plantão, é ele mesmo); o que ele FAZ e DESDE QUANDO vai à Central, e quem decide
religar um trabalho que parece preso é o dono."""
import os, sys, json, time, signal, shutil, platform, subprocess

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


def etapa(nome, agora=None):
    """o que o plantão grava ao entrar numa etapa: o nome e desde quando (a Central mostra; sem prazo — dono 21/12 19:35)."""
    return {'etapa': nome, 'desde': agora or time.time()}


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


def quem_sou():
    """O CORPO DIZ QUEM É (dono 10/12, "um Argus só"): onde está (no PC ou na nuvem), a versão do código, desde quando está de pé e — o que denuncia o
    "atualizou mas usou o antigo" — que partes em uso são mais velhas que o arquivo do disco. Sem cérebro: responde na hora, sempre."""
    import casa
    try: versao = open(casa.stella('VERSAO')).read().strip()   # a imagem da nuvem traz a versão escrita (central/nuvem/sobe.sh)
    except OSError:
        try: versao = subprocess.run(['git', '-C', casa.stella(), 'rev-parse', '--short', casa.ref(casa.stella())], capture_output=True, text=True, timeout=10).stdout.strip()
        except Exception: versao = ''
    def velho(m):
        f = getattr(m, '__file__', None)
        try: return bool(f) and os.path.abspath(f).startswith(casa.stella() + os.sep) and os.path.getmtime(f) > casa.NASCEU + 1
        except OSError: return False
    velhos = sorted(n for n, m in list(sys.modules.items()) if velho(m))   # o plantão religa assim que ninguém estiver trabalhando nem conversando
    return ('Estou %s, senhor: versão %s, de pé desde %s. ' % ('na nuvem' if os.environ.get('STELLA_TRABALHO') else 'no PC (%s)' % platform.node(), versao or 'desconhecida', time.strftime('%d/%m %H:%M', time.localtime(casa.NASCEU)))
            + ('Em uso, mais velho que o arquivo do disco: %s — preciso nascer de novo para ficar inteiro.' % ', '.join(velhos[:12]) if velhos else 'Todo o meu código em uso é o do disco.'))


def saude(e, vivo=True):
    """o juízo, a partir do estado.json: {vivo, online, atualizado, situacao, motivo}. vivo = o processo do plantão existe (quem pergunta sabe:
    o escudinho pelo processo que ligou; o próprio plantão, sim). situacao: parado · esperando · trabalhando."""
    e = e or {}
    s = {'vivo': bool(vivo), 'online': e.get('online'), 'atualizado': e.get('atualizado'), 'commit': e.get('commit'),
         'etapa': e.get('etapa'), 'desde': e.get('desde'), 'situacao': None, 'motivo': None}
    if not vivo: s['situacao'] = 'parado'; s['motivo'] = 'o plantão saiu'
    elif e.get('etapa') in (None, 'esperando pedidos'): s['situacao'] = 'esperando'
    else: s['situacao'] = 'trabalhando'
    if not s['motivo'] and e.get('online') is False: s['motivo'] = e.get('motivo_rede') or 'sem internet'
    return s


