"""O SINAL DE VIDA HONESTO do plantão (Stella passo 5; prova: work/stella/provas/prova_plantao.py).
Um lugar só para o juízo da saúde: o plantão escreve, e o escudinho, a ponte e o app leem — todos com as mesmas regras.

Caso real (05/12): a internet de casa caiu, um `git fetch` sem prazo prendeu o plantão desde 04/12, o coração seguiu batendo
"vivo" e escondeu o travamento. Por isso a saúde tem três partes — vivo, online, atualizado.
SEM RELÓGIO (dono 21/12 19:35: "Prefiro o 2"): não há batida nem prazo de etapa. VIVO = o processo do plantão existe (quem o ligou — o
escudinho — sabe na hora quando ele sai; no próprio plantão, é ele mesmo); o que ele FAZ e DESDE QUANDO vai à Central, e quem decide
religar um trabalho que parece preso é o dono."""
import os, sys, json, time, socket, platform, subprocess, threading

def grava(caminho, dado, tentativas=20, pausa=0.05):
    """o jeito único de gravar um arquivo de estado que outro lê ao mesmo tempo (o plantão escreve, o escudinho lê):
    grava ao lado e troca de uma vez. No Windows a troca falha enquanto alguém está com o arquivo aberto para ler — caso de 05/12:
    6 "Permission denied" no estado.json —, então a troca espera quem lê soltar (até 1 s). Não deu = False (a próxima batida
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


_NO_REGISTRO, _QUANTAS = threading.Lock(), {}      # uma linha de cada vez · o registro → quantas linhas tem

def anota(registro, texto, guarda=0):
    """UMA LINHA NO REGISTRO, com o dia e a hora. Ela entra no fim, e o que já está lá não é reescrito: duas coisas no mesmo segundo são duas linhas.
    guarda = quantas bastam: passou do dobro, as mais velhas saem (0 = ficam todas). Falhar aqui nunca para quem chamou"""
    try:
        with _NO_REGISTRO:
            if guarda and registro not in _QUANTAS: _QUANTAS[registro] = len(open(registro, encoding='utf-8', errors='replace').readlines()) if os.path.exists(registro) else 0
            with open(registro, 'a', encoding='utf-8') as f: f.write(time.strftime('%d/%m %H:%M:%S ') + str(texto) + '\n')
            if not guarda: return
            _QUANTAS[registro] += str(texto).count('\n') + 1
            if _QUANTAS[registro] <= 2 * guarda: return
            ficam = open(registro, encoding='utf-8', errors='replace').readlines()[-guarda:]
            with open(registro + '.novo', 'w', encoding='utf-8') as f: f.writelines(ficam)
            os.replace(registro + '.novo', registro); _QUANTAS[registro] = len(ficam)
    except OSError: pass


_DITOS = {}      # a parte → o último erro que se disse dela

def parte(o_que, faz, avisa=print):
    """CADA PARTE POR SI: a que falha diz por quê, e não para as outras. O mesmo erro se diz uma vez só, até dar certo ou ser outro → deu certo?"""
    try: faz()
    except (Exception, SystemExit) as e:
        erro = '%s: %s' % (type(e).__name__, str(e)[:300])
        if _DITOS.get(o_que) != erro: _DITOS[o_que] = erro; avisa('%s (segue): %s' % (o_que, erro))
        return False
    _DITOS.pop(o_que, None); return True


# ── O PLANTÃO ESCREVE: o que faz, e desde quando ────────────────────────────────────────────────────────────

_CONTA = {'etapa': 'esperando pedidos', 'desde': time.time(), 'fazendo': None}   # o que ele conta de si, sempre inteiro
_TRAVA, _DITO = threading.Lock(), ['']


def conta(CX, pausado=False, **mudou):
    """O PLANTÃO DIZ O QUE MUDOU: vai ao estado.json da caixa; e, se mudou mesmo, a uma linha na saída dele, que o escudinho lê na hora (o ícone muda
    quando o estado muda). etapa = em que está (e desde quando) · fazendo = o pedido, ou None · online, atualizado, commit, motivo_rede = por que não está em dia, na última
    busca do código · maior = a última novidade do Intelecto · robos = o que cada robô faz agora (a luz dele no escudinho)"""
    with _TRAVA:
        if mudou.get('etapa', _CONTA['etapa']) != _CONTA['etapa']: mudou['desde'] = time.time()
        _CONTA.update(mudou); e = {'vivo': time.time(), 'pc': socket.gethostname(), 'pausado': pausado, **_CONTA}
        grava(os.path.join(CX, 'estado.json'), e); dito = json.dumps({k: v for k, v in e.items() if k != 'vivo'}, ensure_ascii=False, sort_keys=True)
        if dito == _DITO[0]: return
        _DITO[0] = dito
    print('ESTADO ' + json.dumps(e, ensure_ascii=False), flush=True)


def contou(): return dict(_CONTA)     # o que o plantão faz agora, para quem mora com ele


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
    return ('Estou %s, senhor: versão %s, de pé desde %s. ' % ('na nuvem' if casa.na_nuvem() else 'no PC (%s)' % platform.node(), versao or 'desconhecida', time.strftime('%d/%m %H:%M', time.localtime(casa.NASCEU)))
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
    elif not s['motivo'] and e.get('atualizado') is False: s['motivo'] = e.get('motivo_rede')      # (com internet, mas o código que chegou não tem o selo do Argus)
    return s
