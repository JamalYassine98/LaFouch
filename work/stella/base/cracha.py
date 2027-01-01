"""O CRACHÁ: cada robô prova quem é, e a nuvem só aceita quem prova. Nenhuma chave fica guardada.

    a máquina pede ao Google a prova de quem ela é → leva a prova à porta do projeto (stellaPasse) → volta com o crachá do robô

No PC, quem faz a prova é o gcloud do Windows, com o login do dono; na nuvem, a própria máquina. O crachá vale uma hora e se renova sozinho."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, subprocess, time, urllib.request

_GUARDADOS = {}   # (robô, projeto) → {id: o crachá, passe: o que o trouxe, ate: até quando vale}


def chama(metodo, url, corpo=None, robo=None, cab=None, cru=None, prazo=60):
    """uma chamada à nuvem → a resposta dela (JSON). robo = quem chama: vai com o crachá dele · corpo = o que se manda (vira JSON) ·
    cru = o que se manda como está (um som, uma foto), com o tipo em cab"""
    cab = {'Content-Type': 'application/json', **(cab or {})}
    if robo: cab['Authorization'] = 'Bearer ' + de(robo)
    dados = cru if cru is not None else json.dumps(corpo).encode() if corpo is not None else None
    with urllib.request.urlopen(urllib.request.Request(url, data=dados, headers=cab, method=metodo), timeout=prazo) as x: return json.loads(x.read() or b'{}')


def de(robo, projeto=None):
    """o crachá do robô para falar com `projeto`: o escritório (a conversa com o app), se não disser; a memória mora em casa.CASA_NUVEM"""
    projeto = projeto or casa.ESCRITORIO; c = _GUARDADOS.get((robo, projeto))
    if c and c['ate'] > time.time() + 120: return c['id']
    porta = casa.porta_passe(projeto)
    passe = chama('POST', porta, {'robo': robo, 'token': _prova_da_nuvem(porta) if casa.na_nuvem() else _prova_do_pc(porta)})['token']
    s = chama('POST', 'https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + casa.CHAVE_PUBLICA[projeto], {'token': passe, 'returnSecureToken': True})
    _GUARDADOS[(robo, projeto)] = {'id': s['idToken'], 'passe': passe, 'ate': time.time() + 3300}
    return s['idToken']


def passe(robo):
    """o crachá na forma que a escuta ao vivo aceita (central/presenca.mjs); renova junto com ele"""
    de(robo); return _GUARDADOS[(robo, casa.ESCRITORIO)]['passe']


def ao_vivo(lugar, valor=None, robo='argus', prazo=10):
    """O CANAL AO VIVO do escritório, com o crachá do robô: põe `valor` em `lugar` (o que o app escuta); sem valor, lê o que está lá"""
    return chama('GET' if valor is None else 'PUT', '%s/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), lugar, de(robo)), valor, prazo=prazo)


def ouve_ao_vivo(lugar, robo='argus', prazo=60):
    """DORME até `lugar` mudar no canal ao vivo, ou até o prazo, sem perguntar: quem avisa é a nuvem → True: mudou. (A primeira notícia é o que já estava lá)"""
    q = urllib.request.Request('%s/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), lugar, de(robo)), headers={'Accept': 'text/event-stream'}); ate, noticias = time.time() + prazo, 0
    try:
        with urllib.request.urlopen(q, timeout=prazo) as x:
            for l in x:
                noticias += l.strip() in (b'event: put', b'event: patch')
                if noticias > 1 or time.time() > ate: break      # (calada, ela dá um sinal de vida a cada meio minuto)
    except OSError: pass                           # (o prazo, ou a rede: quem chamou olha de novo)
    return noticias > 1


def _prova_do_pc(porta):
    """a prova do PC: o gcloud do Windows, pela conta casa.conta('pc'). O cmd.exe escreve na página de código dele (não UTF-8) e reclama da pasta
    do Ubuntu: roda a partir do C: e lê os bytes sem quebrar; a prova é a linha que começa com eyJ."""
    r = subprocess.run(['cmd.exe', '/c', 'gcloud', 'auth', 'print-identity-token', '--impersonate-service-account=' + casa.conta('pc'), '--audiences=' + porta, '--include-email'],
                       capture_output=True, timeout=120, cwd='C:\\' if os.name == 'nt' else '/mnt/c')   # o C: de quem chama: o plantão mora no Ubuntu; a escola roda no Python do Windows
    m = re.search(rb'eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+', r.stdout)
    if not m: raise RuntimeError('o gcloud do Windows não deu a prova: ' + (r.stderr or r.stdout).decode('cp850', 'replace').strip()[-200:])
    return m.group(0).decode()


def _prova_da_nuvem(porta):
    """a prova da nuvem: a que já veio pronta (STELLA_PROVA: a máquina do GitHub), ou a que o Google dá à própria máquina"""
    if os.environ.get('STELLA_PROVA'): return os.environ['STELLA_PROVA']
    url = 'http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=%s&format=full' % porta
    return urllib.request.urlopen(urllib.request.Request(url, headers={'Metadata-Flavor': 'Google'}), timeout=10).read().decode()
