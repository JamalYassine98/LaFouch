"""NO WINDOWS: o que o Ubuntu do PC pede ao Windows, onde mora a placa de vídeo.

O plantão roda no Ubuntu; a voz, o gesto, os estudos e o servidor do Intelecto são programas do Windows. Aqui se escreve um caminho do jeito de lá, se
acha e se desliga um programa de lá, e se prepara o Python de uma ferramenta. Um lugar só: ninguém mais chama wslpath, powershell nem taskkill."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, subprocess, time

TORCH = ['torch==2.6.0', 'torchvision==0.21.0', 'torchaudio==2.6.0', '--extra-index-url', 'https://download.pytorch.org/whl/cu124']


def _diz(*comando, prazo=None): return subprocess.run(list(comando), capture_output=True, text=True, timeout=prazo).stdout


def e_de_la(programa):
    """este programa é do Windows, chamado do Ubuntu?"""
    return programa.endswith('.exe') and os.path.exists('/usr/bin/wslpath')


def caminho(x): return x if os.name == 'nt' else _diz('wslpath', '-w', x).strip() or x   # um caminho do Ubuntu, como o Windows o entende (já lá: é o mesmo)


def do_ubuntu(x): return _diz('wslpath', '-u', x).strip() or x         # e um do Windows, como o Ubuntu o entende


def pergunta(comando): return _diz('powershell.exe', '-NoProfile', '-Command', comando, prazo=30)


def _abertos(marca, o_que): return pergunta("Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*%s*' } | ForEach-Object { $_.%s }" % (marca.replace("'", "''"), o_que))


def processos(marca):
    """os programas abertos cujo comando tem esta marca → os números deles"""
    return [int(x) for x in _abertos(marca, 'ProcessId').split() if x.strip().isdigit()]


def comandos(marca): return _abertos(marca, 'CommandLine')             # e como cada um foi ligado


def desliga(pid):
    """o programa, e os que ele abriu"""
    subprocess.run(['taskkill.exe', '/PID', str(pid), '/T', '/F'], capture_output=True)


def sem_pressa(pid):
    """a vez dele fica abaixo da dos outros: quem usa o PC não o sente"""
    pergunta('$p = Get-Process -Id %d -ErrorAction SilentlyContinue; if ($p) { $p.PriorityClass = "BelowNormal" }' % pid)


NUCLEOS = ("$t = [Environment]::ProcessorCount; while ($null -ne ($l = [Console]::In.ReadLine())) { $p = $l.Trim().Split(' '); $q = [math]::Min($t, [int]$p[0]); "      # lê um pedido por linha, e o cumpre na hora
           "$m = ([int64][math]::Pow(2, $t) - 1) -bxor ([int64][math]::Pow(2, $t - $q) - 1); foreach ($n in $p[1].Split(',')) { try { (Get-Process -Id $n -ErrorAction Stop).ProcessorAffinity = [IntPtr]$m } catch {} } }")
_ABERTO = {}      # o powershell que fica à espera: abrir um a cada vez custava perto de um segundo


def nucleos(numeros, quantos=None):
    """EM QUANTOS NÚCLEOS estes programas trabalham, na hora e sem os desligar. None = em todos. Não espera: o pedido vai, e a conversa segue"""
    try:
        p = _ABERTO.get('p')
        if not p or p.poll() is not None: p = _ABERTO['p'] = subprocess.Popen(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', NUCLEOS], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, text=True)
        p.stdin.write('%d %s\n' % (2 * quantos if quantos else 999, ','.join(map(str, numeros)))); p.stdin.flush()      # cada núcleo atende duas linhas
    except OSError: _ABERTO.clear()


def venv(pasta, lista, log):
    """O PYTHON DE UMA FERRAMENTA, com a placa de vídeo, num venv só dela, sempre preparado do mesmo jeito: o Python 3.10, o pip, o torch com CUDA e a
    lista dela. O que já foi instalado fica anotado (pronto.txt): mudou a lista, instala de novo. → o endereço do python"""
    py = os.path.join(pasta, 'venv', 'Scripts', 'python.exe'); marca = os.path.join(pasta, 'venv', 'pronto.txt'); tudo = ' '.join(TORCH + lista)
    if os.path.exists(py) and os.path.exists(marca) and open(marca).read().split('\n', 1)[-1] == tudo: return py
    roda = lambda *a: subprocess.run(list(a), stdout=log, stderr=subprocess.STDOUT, check=True); pip = [py, '-m', 'pip', 'install', '--disable-pip-version-check']
    os.makedirs(pasta, exist_ok=True)
    if not os.path.exists(py): roda(casa.PC_PYTHON310, '-m', 'venv', caminho(os.path.join(pasta, 'venv')))
    for o_que in (['--upgrade', 'pip'], TORCH, lista): roda(*pip, *o_que)
    open(marca, 'w').write(time.strftime('%Y-%m-%d %H:%M:%S') + '\n' + tudo); return py
