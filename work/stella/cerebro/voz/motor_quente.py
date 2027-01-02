"""O MOTOR QUENTE DA VOZ: um programa por ferramenta, ligado uma vez e mantido de pé, com os modelos já na memória. Quem o liga, usa e aposenta é o plantão.

    chega um pedido → ◇ há um motor de pé, com o código de agora? não: liga um (o de outro código sai antes) → o pedido vai à pasta dele, e o resultado volta dela
    → não ligou? roda uma vez só, sem ele: o pedido nunca se perde · ◇ passou do tempo? o motor travou: é desligado, e a fila anda
    ouve: uma gravação vira palavras, com os ouvidos que o motor já tem abertos
    confere: a cada volta do plantão, nenhum motor de outro código fica de pé; e, quando começa um estudo, o de agora também sai

O programa em si é motor_da_voz.py, que roda do outro lado, no Windows."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, subprocess, time
import no_windows
from voz import banco_da_voz, motor_codigo

LIGADOS = {}                    # o nome → o programa que ESTE plantão ligou
SAI, LIGA = 15, 90              # segundos: para sair a pedido · para ligar
DO_DESENHO = ('qwen', ('voz', 'qwen-tts'), ['qwen-tts', 'soundfile'])   # a voz nova, desenhada por uma descrição (Qwen3-TTS): o motor dela · a pasta · o que instalar


def python():
    """quem ouve e fala: o python das vozes, no Windows do PC; noutra máquina, o dela"""
    return casa.PC_VOZ_PYTHON if os.path.exists(casa.PC_VOZ_PYTHON) else sys.executable


def _hoje(): return motor_codigo.codigo(casa.cerebro('voz'))           # o código de hoje, em poucas letras: o motor diz o dele do mesmo jeito


def _de_pe(pasta):
    """o motor desta pasta, pelo sinal de vida que ele escreve, ou None"""
    try: v = json.load(open(os.path.join(pasta, 'vivo'))); return v if time.time() - v['em'] < 15 else None
    except (OSError, ValueError, KeyError): return None


def _desliga(pasta, v):
    if v.get('so') == 'nt': no_windows.desliga(v['pid'])
    else:
        try: os.kill(v['pid'], 9)
        except OSError: pass
    _esquece(pasta, 'vivo')


def _esquece(pasta, *nomes):
    for n in nomes:
        try: os.remove(os.path.join(pasta, n))
        except OSError: pass


def aposenta(pasta, log, dar_a_placa=False):
    """o motor de outro código sai: ele termina o que está fazendo, e sai; não saiu, é desligado. dar_a_placa = sai também o de hoje: um estudo começou,
    e a placa é dele (a próxima fala o liga de novo). → True: havia um para sair"""
    v, nome = _de_pe(pasta), os.path.basename(pasta)
    if not v or (v.get('codigo') == _hoje() and not dar_a_placa): return False
    json.dump({'por': 'plantão', 'codigo_de_hoje': _hoje(), 'em': time.time()}, open(os.path.join(pasta, 'para'), 'w')); t = time.time()
    while _de_pe(pasta) and time.time() - t < SAI + (900 if os.path.exists(os.path.join(pasta, 'fazendo')) else 0): time.sleep(1)
    v = _de_pe(pasta)
    if v: _desliga(pasta, v)
    _esquece(pasta, 'para'); log.write('motor %s (%s): %s\n' % (nome, 'deu a placa ao estudo' if dar_a_placa else 'de outro código', 'não saiu, e foi desligado' if v else 'saiu a pedido')); log.flush(); return True


def confere(CX, log, dar_a_placa=False):
    """nenhum motor de outro código fica de pé, segurando a memória e as pastas (dar_a_placa: nem o de hoje)"""
    raiz = os.path.join(CX, 'motores')
    for n in sorted(os.listdir(raiz)) if os.path.isdir(raiz) else []:
        if os.path.isdir(os.path.join(raiz, n)) and aposenta(os.path.join(raiz, n), log, dar_a_placa) and dar_a_placa: LIGADOS.pop(n, None)


def liga(CX, nome, py, no_jeito, log):
    """→ a pasta do motor, de pé e com o código de hoje; ou None: não ligou"""
    pasta = os.path.join(CX, 'motores', nome); hoje = _hoje(); pronto = lambda: (_de_pe(pasta) or {}).get('codigo') == hoje
    if pronto(): return pasta
    os.makedirs(pasta, exist_ok=True); aposenta(pasta, log); ele = LIGADOS.get(nome)
    if ele and ele.poll() is None:                  # o de antes está saindo: espera
        try: ele.wait(SAI)
        except subprocess.TimeoutExpired: ele.kill(); ele.wait(5)
    LIGADOS[nome] = subprocess.Popen([py, no_jeito(casa.cerebro('voz', 'motor_da_voz.py')), no_jeito(pasta), hoje], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)   # (o registro é dele)
    log.write('motor %s ligado (código %s)\n' % (nome, hoje)); log.flush(); t = time.time()
    while time.time() - t < LIGA and LIGADOS[nome].poll() is None:
        if pronto(): return pasta
        time.sleep(1)
    log.write('motor %s não ligou: caminho de uma vez só\n' % nome); return None


def ouve(CX, arq, log):
    """O QUE SE OUVE num vídeo, ou num som, que o dono mandou → as palavras; '' = ninguém fala nele"""
    import ffmpeg
    pid = 'ouve-' + os.path.splitext(os.path.basename(arq))[0]; base = os.path.join(CX, 'voz', pid); saida = os.path.join(CX, 'resultados', pid); os.makedirs(base, exist_ok=True); som = os.path.join(base, 'som.wav')
    subprocess.run([ffmpeg.ffmpeg(), '-loglevel', 'error', '-y', '-i', arq, '-vn', '-ac', '1', '-ar', '16000', som], capture_output=True, timeout=120)
    if not os.path.isfile(som) or os.path.getsize(som) < 8000: return ''      # um vídeo sem som, ou com menos de um quarto de segundo dele
    os.makedirs(saida, exist_ok=True); como = faz(CX, {'id': pid, 'setor': 'voz', 'ouve': ['som.wav']}, pid, saida, log)
    f = json.load(open(os.path.join(saida, 'resultado.json'), encoding='utf-8'))['falas'][0] if como == 0 else {'ok': False, 'problemas': [str(como)]}
    if not f['ok']: raise RuntimeError(' '.join(f['problemas']))
    return ' '.join(f['palavras'].split())


def faz(CX, p, pid, saida, log):
    """UM PEDIDO DE VOZ (os arquivos dele ficam em <caixa>/voz/<id>/) → como saiu (0 = bem), ou o motivo, se nem rodou"""
    base = os.path.join(CX, 'voz', pid); os.makedirs(base, exist_ok=True); pedido = os.path.join(base, 'pedido.json'); json.dump(p, open(pedido, 'w', encoding='utf-8'), ensure_ascii=False)
    nome, py = 'voz', python()
    if p.get('desenho'):
        nome, onde, lista = DO_DESENHO
        try: py = no_windows.venv(casa.pc_ferramenta(*onde), lista, log)
        except subprocess.CalledProcessError as e: return 'preparar o venv %s falhou (ver rodada.log): %s' % (nome, e)
    no_jeito = no_windows.caminho if no_windows.e_de_la(py) else str       # o python do Windows só entende o caminho de lá
    uma_vez_so = lambda: subprocess.run([py, no_jeito(casa.cerebro('voz', 'pedido_de_voz.py')), no_jeito(pedido), no_jeito(saida)], stdout=log, stderr=subprocess.STDOUT).returncode
    pasta = liga(CX, nome, py, no_jeito, log)
    if not pasta: return uma_vez_so()
    entra, sai = os.path.join(pasta, 'entra', pid + '.json'), os.path.join(pasta, 'sai', pid + '.json')
    json.dump({'pedido': no_jeito(pedido), 'saida': no_jeito(saida)}, open(entra, 'w', encoding='utf-8'))
    teto = banco_da_voz.teto(p['fala']) if p.get('fala') else 1500; t = time.time()
    while not os.path.exists(sai) and time.time() - t <= teto: time.sleep(1)
    if os.path.exists(sai): time.sleep(0.2); o = json.load(open(sai, encoding='utf-8')); os.remove(sai); log.write('motor: %s\n' % o); return 0 if o.get('ok') else 1
    if not p.get('fala'): return uma_vez_so()
    v = _de_pe(pasta)                                # a fala travada não segura a fila: passou do teto dela, o motor travou. Ele é desligado, e esta frase fica sem voz: a conversa já seguiu
    if v: _desliga(pasta, v)
    _esquece(pasta, os.path.join('entra', pid + '.json'), 'vivo', 'fazendo'); log.write('motor %s travado nesta fala (mais de %d s): desligado\n' % (nome, teto))
    return 'o motor de voz travou nesta fala (mais de %d s) e foi desligado' % teto
