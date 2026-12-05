# ARGUS · o escudinho do plantão ao lado do relógio do Windows (Fase A5, aprovada 02/12 00:59; em Python porque o Kaspersky
# barrou o jeito antigo — PowerShell escondido — como comportamento de vírus). Um programa Python comum (pythonw), sem PowerShell.
# O ESCUDINHO E O PLANTÃO SÃO A MESMA COISA (dono 03/12 19:50):
#   · abriu o escudinho = o plantão roda no Ubuntu, sem janela nenhuma; fechou (ou o escudinho morreu) = o plantão para junto
#     (o wsl.exe do plantão mora num "trabalho" do Windows que morre com o escudinho; fechar o wsl.exe encerra o plantão no Ubuntu);
#   · é o ÚNICO jeito de ligar o plantão: ao abrir, ele tira qualquer outro plantão (de terminal, de .bat) e liga o seu;
#   · nunca mente: lê a batida do estado.json (o plantão bate a cada 10 s, mesmo no meio de um pedido). Parou → religa na hora;
#     não conseguiu → "Argus: parado — <motivo>", nunca "pausado".
# A causa (03/12 19:38): um atualizar-argus.bat de 03/12 tinha ligado um 2º plantão numa janela minimizada do WSL (o pinguim);
# o dono fechou a janela, o plantão caiu, e o escudinho seguia dizendo "pausado" porque olhava a pausa antes da batida.
# Menu: Pausar · Pausar por 1 hora · Continuar · Conferir o app agora · Abrir a caixa · Desligar o Argus.
#   pythonw icone.pyw            -> o escudinho (e o plantão com ele) — só a cópia oficial, a instalada; outra abre a oficial e sai
#   python  icone.pyw instalar   -> copia o escudinho para %LOCALAPPDATA%\Argus e põe o "liga junto com o Windows"
import os, sys, json, time, shutil, subprocess, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import saude as S   # o mesmo juízo do plantão (o instalar copia junto)

CAIXA = r'D:\Argus\caixa'          # no D: o C do dono é apertado e os relatórios têm fotos e vídeos
PAUSA = os.path.join(CAIXA, 'pausa.json')
ESTADO = os.path.join(CAIXA, 'estado.json')
SEM_JANELA = 0x08000000            # CREATE_NO_WINDOW: o wsl.exe roda sem janela
CASA = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Argus')
PLANTAO = '[v]env/bin/python .*(plantao|central)/plantao[.]py$'   # o plantão no Ubuntu, com ou sem caminho inteiro ([v]: não acha o próprio pkill)


def wsl(comando, **kw):
    """roda um comando no Ubuntu, sem janela. As chaves de IA (guardadas só neste PC) passam para o Ubuntu só neste processo
    (WSLENV aqui dentro), sem mudar nada no Windows."""
    env = dict(os.environ, WSLENV='GROQ_API_KEY/u:ANTHROPIC_API_KEY/u')
    return subprocess.Popen(['wsl.exe', '-d', 'Ubuntu', '--', 'bash', '-lc', comando], env=env, creationflags=SEM_JANELA, **kw)


class Junto:
    """um 'trabalho' do Windows que fecha com o escudinho: tudo o que estiver nele morre junto (KILL_ON_JOB_CLOSE)."""
    def __init__(self):
        import ctypes, ctypes.wintypes as W
        self.k = k = ctypes.windll.kernel32
        k.CreateJobObjectW.restype = W.HANDLE; k.OpenProcess.restype = W.HANDLE
        k.SetInformationJobObject.argtypes = [W.HANDLE, ctypes.c_int, ctypes.c_void_p, W.DWORD]
        k.AssignProcessToJobObject.argtypes = [W.HANDLE, W.HANDLE]
        self.h = k.CreateJobObjectW(None, None)

        class LIM(ctypes.Structure):   # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
            _fields_ = [('a', ctypes.c_int64 * 2), ('flags', W.DWORD), ('b', ctypes.c_size_t * 2), ('c', W.DWORD),
                        ('d', ctypes.c_size_t), ('e', W.DWORD), ('f', W.DWORD), ('io', ctypes.c_uint64 * 6), ('g', ctypes.c_size_t * 4)]
        lim = LIM(); lim.flags = 0x2000   # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        k.SetInformationJobObject(self.h, 9, ctypes.byref(lim), ctypes.sizeof(lim))

    def poe(self, proc):
        h = self.k.OpenProcess(0x1F0FFF, False, proc.pid)
        self.k.AssignProcessToJobObject(self.h, h); self.k.CloseHandle(h)


class Plantao:
    """o plantão do escudinho: liga, vigia pela batida, religa. O escudinho só tem este jeito de ligar."""
    def __init__(self):
        self.junto, self.proc, self.motivo, self.quedas, self.desde, self.fim = Junto(), None, '', [], 0, False
        os.makedirs(CASA, exist_ok=True); self.erro = os.path.join(CASA, 'plantao-erro.txt')

    def liga(self, tirar_outros=False):
        # tirar_outros: ao abrir o escudinho sai qualquer plantão ligado de outro jeito (a trava do plantão deixaria só um, o errado)
        antes = 'pkill -f "%s"; sleep 1; ' % PLANTAO if tirar_outros else ''
        with open(self.erro, 'w') as err:
            self.proc = wsl(antes + 'cd ~/lafouch && exec ~/.argus/venv/bin/python work/stella/central/plantao.py >> ~/.argus/plantao.log 2>&1',
                            stdin=subprocess.DEVNULL, stdout=err, stderr=err)
        self.junto.poe(self.proc); self.desde = time.time()

    def para(self):
        self.fim = True   # desligado pelo dono: a vigia não religa
        if self.proc and self.proc.poll() is None: self.proc.terminate()

    def batida(self):
        try:
            with open(ESTADO, encoding='utf-8-sig') as f: return json.load(f)
        except Exception: return {}

    def vivo(self):
        return S.saude(self.batida())['vivo']

    def vigia(self):
        """a cada 5 s: o plantão saiu, parou de bater, TRAVOU (etapa passou do prazo, mesmo com o coração batendo) ou o dono pediu
        "religar" (pedido religar-*.json na caixa) → religa na hora. O juízo é o do saude.py, o mesmo do plantão e do app.
        Três quedas em 2 min → espera 1 min entre as tentativas (o Ubuntu com defeito não fica religando sem parar)."""
        if self.fim: return
        saiu = self.proc is None or self.proc.poll() is not None
        if not saiu:
            if time.time() - self.desde <= S.VIVO_MAX: return   # recém-ligado: a primeira batida ainda está chegando
            if S.escudinho_decide(self.batida(), time.time(), CAIXA) != 'religar': self.motivo = ''; return
            self.motivo = S.saude(self.batida())['motivo'] or 'religado a pedido do dono'
            self.proc.terminate(); self.proc.wait(10)
        else:
            try: txt = open(self.erro, encoding='utf-8', errors='replace').read().replace('\0', '').strip().splitlines()
            except Exception: txt = []
            self.motivo = (txt[-1] if txt else 'o Ubuntu fechou o plantão') + (' (código %s)' % self.proc.returncode if self.proc else '')
        agora = time.time(); self.quedas = [t for t in self.quedas if agora - t < 120] + [agora]
        if len(self.quedas) > 3 and agora - self.quedas[-2] < 60: self.quedas.pop(); return   # espera a vez
        self.liga(tirar_outros=not saiu)   # travado: tira também o plantão preso no Ubuntu (senão a trava dele barra o novo)

    def texto(self):
        """o que o escudinho diz: primeiro se o plantão está vivo (a batida), depois a pausa, depois o que ele faz."""
        e = self.batida(); s = S.saude(e); p = {}
        if not s['vivo']:
            return 'Argus: parado — ' + self.motivo if self.motivo else 'Argus: ligando…'
        if s['situacao'] == 'travado': return 'Argus: travado — ' + s['motivo']
        rede = ' · sem internet' if s['online'] is False else ''
        try:
            with open(PAUSA, encoding='utf-8-sig') as f: p = json.load(f)
        except FileNotFoundError: pass
        except Exception: p = {'?': 1}
        if e.get('fazendo'):
            f = e['fazendo']; m = int((time.time() - float(f.get('desde', time.time()))) / 60)
            return 'Argus: fazendo %s %s (%d min)' % (f.get('setor'), f.get('pedido', ''), m) + rede
        if p.get('so_conferir'): return 'Argus: de plantão (conferências pausadas; voz e gestos seguem)' + rede
        if p and not (p.get('ate') and p['ate'] < time.time()): return 'Argus: pausado' + rede
        return 'Argus: de plantão, esperando pedidos' + rede


# A CÓPIA OFICIAL é uma só (Stella passo 5, dono 05/12 09:28): a instalada em %LOCALAPPDATA%\Argus. Qualquer outra (backup,
# pasta velha, .bat antigo) não liga o plantão: abre a oficial, sai e anota onde estava (assim achamos as cópias escondidas — o
# caso de 05/12: um icone.pyw de D:\Argus\backup-… ligado sem ninguém saber). A oficial se atualiza sozinha pelo que o
# plantão trouxe do GitHub (work/stella/central no Ubuntu): nunca código quebrado, nunca no meio de um pedido.
PECAS = ('icone.pyw', 'saude.py')   # andam juntas: o escudinho usa o juízo do saude.py


def oficial():
    return os.path.normcase(os.path.abspath(__file__)) == os.path.normcase(os.path.join(CASA, 'icone.pyw'))


def recusa_se_copia(abre=None):
    """True = esta não é a cópia oficial: abriu a oficial (se instalada), anotou onde esta estava e quem chamou deve sair."""
    if oficial(): return False
    of = os.path.join(CASA, 'icone.pyw')
    os.makedirs(CASA, exist_ok=True)
    with open(os.path.join(CASA, 'recusas.txt'), 'a', encoding='utf-8') as f:
        f.write('%s  recusada: %s\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), os.path.abspath(__file__)))
    if os.path.exists(of): (abre or (lambda c: subprocess.Popen([sys.executable, c], creationflags=SEM_JANELA)))(of)
    return True


def le_repo(nome):
    """a peça como o plantão a trouxe do GitHub (o repositório do Ubuntu). Sem resposta = None."""
    try:
        r = subprocess.run(['wsl.exe', '-d', 'Ubuntu', '--', 'bash', '-lc', 'cat ~/lafouch/work/stella/central/' + nome],
                           capture_output=True, timeout=30, creationflags=SEM_JANELA)
        return r.stdout if r.returncode == 0 and r.stdout else None
    except Exception: return None


def novidades(ler=le_repo):
    """{peça: conteúdo novo} do que mudou no repositório. As peças andam juntas: faltou uma ou uma não compila = nada."""
    novos = {}
    for n in PECAS:
        b = ler(n)
        if not b: return {}
        try: compile(b, n, 'exec')
        except SyntaxError: return {}
        try:
            with open(os.path.join(CASA, n), 'rb') as f: atual = f.read()
        except OSError: atual = None
        if b != atual: novos[n] = b
    return novos


def atualiza_se_preciso(pl, ler=le_repo, relanca=None):
    """a oficial se troca pelo que o plantão trouxe e se reabre. Só com o plantão esperando (nunca corta um pedido). True = trocou."""
    if not oficial() or pl.batida().get('fazendo'): return False
    novos = novidades(ler)
    if not novos: return False
    for n, b in novos.items():
        with open(os.path.join(CASA, n + '.tmp'), 'wb') as f: f.write(b)
        os.replace(os.path.join(CASA, n + '.tmp'), os.path.join(CASA, n))
    (relanca or reabre)()
    return True


def reabre():
    """abre a oficial nova, que espera esta sair (a trava de um escudinho só) antes de ligar o plantão."""
    subprocess.Popen([sys.executable, os.path.join(CASA, 'icone.pyw'), '--depois', str(os.getpid())], creationflags=SEM_JANELA)


def espera_sair(pid, limite=60):
    """o escudinho novo espera o velho fechar (até 60 s), para a trava de um escudinho só ficar livre."""
    import ctypes
    k = ctypes.windll.kernel32; h = k.OpenProcess(0x00100000, False, int(pid))   # SYNCHRONIZE
    if h: k.WaitForSingleObject(h, limite * 1000); k.CloseHandle(h)


def escreve(caminho, dado):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho + '.tmp', 'w', encoding='utf-8') as f: json.dump(dado, f, ensure_ascii=False)
    os.replace(caminho + '.tmp', caminho)


def instalar():
    """copia o escudinho para a pasta do Argus e põe um arquivo .pyw na pasta Inicializar do Windows (o Windows abre .pyw com o
    pythonw): sem atalho feito por script, sem tarefa agendada, sem PowerShell."""
    os.makedirs(CASA, exist_ok=True)
    shutil.copy2(os.path.abspath(__file__), os.path.join(CASA, 'icone.pyw'))
    shutil.copy2(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'saude.py'), os.path.join(CASA, 'saude.py'))   # o juízo da saúde vai junto
    ini = os.path.join(os.environ['APPDATA'], r'Microsoft\Windows\Start Menu\Programs\Startup')
    velho = os.path.join(ini, 'Argus.lnk')                     # o atalho do instalador antigo, se tiver ficado
    if os.path.exists(velho): os.remove(velho)
    with open(os.path.join(ini, 'Argus.pyw'), 'w', encoding='utf-8') as f:
        f.write('# Liga o ícone do Argus de plantão junto com o Windows (instalado pelo instalar-argus.bat).\n'
                'import runpy, os\nrunpy.run_path(os.path.join(os.environ["LOCALAPPDATA"], "Argus", "icone.pyw"), run_name="__main__")\n')
    print('  Ícone instalado e posto para ligar junto com o Windows.')


def um_so():
    """um escudinho só: se já há um aberto (trava com nome no Windows), este sai sem fazer nada."""
    import ctypes
    k = ctypes.windll.kernel32
    um_so.trava = k.CreateMutexW(None, False, 'Local\\ArgusPlantaoIcone')
    return k.GetLastError() != 183        # 183 = já existe


def icone():
    if recusa_se_copia(): return   # cópia que não é a oficial: abriu a oficial e sai
    if '--depois' in sys.argv: espera_sair(sys.argv[sys.argv.index('--depois') + 1])
    if not um_so(): return
    import pystray
    from PIL import Image, ImageDraw
    os.makedirs(os.path.join(CAIXA, 'pedidos'), exist_ok=True)
    pl = Plantao(); pl.liga(tirar_outros=True)
    # um escudo simples desenhado aqui (sem baixar nada)
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.polygon([(32, 4), (58, 14), (54, 40), (32, 60), (10, 40), (6, 14)], fill=(64, 120, 200, 255), outline=(255, 255, 255, 255))
    d.ellipse((24, 24, 40, 40), fill=(255, 255, 255, 255)); d.ellipse((29, 29, 35, 35), fill=(20, 40, 80, 255))

    def pausar(_i=None, _m=None): escreve(PAUSA, {'desde': int(time.time()), 'ate': None})
    def pausar_1h(_i=None, _m=None): t = int(time.time()); escreve(PAUSA, {'desde': t, 'ate': t + 3600})
    def continuar(_i=None, _m=None):
        if os.path.exists(PAUSA): os.remove(PAUSA)
    def conferir(i, _m=None):
        # resposta NA HORA (dono 02/12: sem ela, clicou duas vezes). Quem garante que um pedido igual não roda duas vezes é
        # o plantão (plantao.uma); aqui só se escolhe a frase, olhando o que o Argus já faz e o que já espera na fila.
        faz = pl.batida().get('fazendo') or {}
        espera = []
        for n in os.listdir(os.path.join(CAIXA, 'pedidos')):
            try:
                with open(os.path.join(CAIXA, 'pedidos', n), encoding='utf-8-sig') as f: espera.append(json.load(f).get('setor', 'app'))
            except Exception: pass
        if faz.get('setor') == 'app' or 'app' in espera:
            i.notify('Já está conferindo o app. O resultado aparece na caixa quando terminar.', 'Argus'); return
        pid = 'dono-' + time.strftime('%Y%m%d-%H%M%S')
        escreve(os.path.join(CAIXA, 'pedidos', pid + '.json'), {'id': pid, 'setor': 'app', 'modo': 'rapida', 'pedido_por': 'dono (ícone)'})
        i.notify('Pedido recebido. O Argus começa a conferir o app em alguns segundos.', 'Argus')
    def abrir(_i=None, _m=None): os.startfile(CAIXA)
    def desligar(i, _m=None): pl.para(); i.stop()   # o escudinho fecha e o plantão para junto (o trabalho do Windows fecha com ele)

    menu = pystray.Menu(
        pystray.MenuItem(lambda _i: pl.texto(), None, enabled=False),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Pausar', pausar), pystray.MenuItem('Pausar por 1 hora', pausar_1h), pystray.MenuItem('Continuar', continuar),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Conferir o app agora (rápida)', conferir), pystray.MenuItem('Abrir a caixa (pedidos e resultados)', abrir),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Desligar o Argus', desligar))
    ic = pystray.Icon('Argus', img, 'Argus', menu)

    def vigia(i):
        i.visible = True; olhou = 0
        while True:
            try: pl.vigia(); t = pl.texto(); i.title = t[:127]; i.update_menu()
            except Exception: pass
            if time.time() - olhou > 300:   # a cada 5 min: há escudinho novo? (troca e se reabre; o plantão religa com ele)
                olhou = time.time()
                try:
                    if atualiza_se_preciso(pl): pl.para(); i.stop(); return
                except Exception: pass
            time.sleep(5)
    ic.run(setup=lambda i: threading.Thread(target=vigia, args=(i,), daemon=True).start())


if __name__ == '__main__':
    instalar() if sys.argv[1:] == ['instalar'] else icone()
