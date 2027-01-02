# STELLA · o escudinho ao lado do relógio do Windows = a Stella no PC (aprovado pelo dono 05/12 10:53; antes, o escudo do Argus) (Fase A5, aprovada 02/12 00:59; em Python porque o Kaspersky
# barrou o jeito antigo — PowerShell escondido — como comportamento de vírus). Um programa Python comum (pythonw), sem PowerShell.
# O ESCUDINHO E O PLANTÃO SÃO A MESMA COISA (dono 03/12 19:50):
#   · abriu o escudinho = o plantão roda no Ubuntu, sem janela nenhuma; fechou (ou o escudinho morreu) = o plantão para junto
#     (o wsl.exe do plantão mora num "trabalho" do Windows que morre com o escudinho; fechar o wsl.exe encerra o plantão no Ubuntu);
#   · é o ÚNICO jeito de ligar o plantão: ao abrir, ele tira qualquer outro plantão (de terminal, de .bat) e liga o seu;
#   · nunca mente e SEM RELÓGIO (dono 21/12 18:59–19:35, "Prefiro o 2"): lê a SAÍDA do plantão — ele conta o estado quando muda (ESTADO …) e o
#     religar pedido pela Central (RELIGAR); o plantão saiu = a saída acaba → religa na hora; caiu 3 vezes sem chegar a esperar pedidos
#     → para e fica vermelho, "Argus — parado — <motivo>": quem religa é o dono. Sem batida, sem prazo de etapa, sem olhar de 5 em 5 s.
# A causa (03/12 19:38): um atualizar-argus.bat de 03/12 tinha ligado um 2º plantão numa janela minimizada do WSL (o pinguim);
# o dono fechou a janela, o plantão caiu, e o escudinho seguia dizendo "pausado" porque olhava a pausa antes da batida.
# O SÍMBOLO é a cruz na luz com os seis raios, um por robô, na ordem do relógio de seis (dono 05/12 10:36: 1 Semp embaixo à
# esquerda … 3 Elia no alto … 6 Argus na base); cada raio com a cor do estado do seu robô (verde esperando · amarelo trabalhando,
# sem internet ou pausado · vermelho travado ou parado · apagado = ainda não nasceu) e, quando alguém trava, o círculo também fica
# vermelho (opção C, 10:50); a cruz nunca muda de cor. Acende quem já nasceu para a conversa (casa.CONVERSAM) — o desenho já tem os seis.
# Um clique = Abrir a Central (dono 10:53). Menu: o estado da Stella · uma linha por robô · Abrir a Central · Pausar/Continuar ·
# Religar · Desligar a Stella. (Pausar por 1 hora, Conferir o app agora e Abrir a caixa moram na Central.)
#   pythonw stella.pyw           -> o escudinho (e o plantão com ele) — só a cópia oficial, a instalada; outra abre a oficial e sai
#   python  stella.pyw instalar  -> copia o escudinho para %LOCALAPPDATA%\Stella e põe o "liga junto com o Windows"
import os, sys, json, time, shutil, subprocess, threading
_aqui = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_aqui, os.path.dirname(_aqui)]   # a oficial leva as peças junto; no projeto a casa mora um andar acima
import saude as S, casa   # o mesmo juízo do plantão e a mesma casa (o instalar copia as duas)

CAIXA = casa.pc_central()          # a Central do PC (D:\LaFouch\Stella\central): o endereço vem da casa, um lugar só
PAUSA = os.path.join(CAIXA, 'pausa.json')
ESTADO = os.path.join(CAIXA, 'estado.json')
SEM_JANELA = 0x08000000            # CREATE_NO_WINDOW: o wsl.exe roda sem janela
NOME = 'stella.pyw'   # o escudinho é a Stella no PC (dono 05/12 13:56: era icone.pyw)
CASA = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Stella')
CASA_ANTIGA = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Argus')   # onde o escudinho morava até 05/12 (o instalar a aposenta)
PLANTAO = '[v]env/bin/python .*(plantao|central)/plantao[.]py$'   # o plantão no Ubuntu, com ou sem caminho inteiro ([v]: não acha o próprio pkill)


def wsl(comando, **kw):
    """roda um comando no Ubuntu, sem janela. As chaves de IA (guardadas só neste PC) passam para o Ubuntu só neste processo
    (WSLENV aqui dentro), sem mudar nada no Windows."""
    env = dict(os.environ, WSLENV='GROQ_API_KEY/u:ANTHROPIC_API_KEY/u:ANTHROPIC_RESERVA_API_KEY/u')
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
    """o plantão do escudinho: liga, ouve a saída dele e religa quando ela acaba. O escudinho só tem este jeito de ligar."""
    def __init__(self):
        self.junto, self.proc, self.motivo, self.quedas, self.fim = Junto(), None, '', 0, False
        self.ultimo, self.mudou = {}, (lambda: None)   # o último estado que o plantão contou · quem redesenha o ícone (icone() liga)
        os.makedirs(CASA, exist_ok=True); self.erro = os.path.join(CASA, 'plantao-erro.txt')

    def liga(self, tirar_outros=False):
        # tirar_outros: ao abrir o escudinho sai qualquer plantão ligado de outro jeito (a trava do plantão deixaria só um, o errado)
        antes = 'pkill -f "%s"; sleep 1; ' % PLANTAO if tirar_outros else ''
        # a saída do plantão vai ao registro de sempre (tee) E a este escudinho (o cano): é por ela que ele sabe o estado, sem olhar de tempo em tempo
        with open(self.erro, 'w') as err:
            self.proc = wsl(antes + 'cd ~/lafouch && exec > >(tee -a ~/.argus/plantao.log) 2>&1 && exec ~/.argus/venv/bin/python -u work/stella/central/plantao.py',
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err, text=True, encoding='utf-8', errors='replace')
        self.junto.poe(self.proc)
        threading.Thread(target=self.ouve, args=(self.proc,), daemon=True).start()

    def ouve(self, proc):
        """a saída do plantão, linha a linha: ESTADO = o ícone muda; RELIGAR = o dono pediu pela Central. Acabou = o plantão saiu."""
        for l in proc.stdout:
            if l.startswith('ESTADO '):
                try: self.ultimo = json.loads(l[7:])
                except ValueError: continue
                if self.ultimo.get('etapa') == 'esperando pedidos': self.quedas = 0; self.motivo = ''   # chegou a esperar: está de pé
                self.mudou()
            elif l.startswith('RELIGAR'): self.religa('religado a pedido do dono'); return
        if proc is self.proc: self.saiu()

    def saiu(self):
        """o plantão saiu: religa na hora; caiu 3 vezes seguidas sem chegar a esperar pedidos = para (vermelho) e o dono decide."""
        if self.fim: return
        try: self.proc.wait()   # a saída acabou: o processo está saindo — espera ele sair de vez (o código de saída vem junto)
        except Exception: pass
        try: txt = open(self.erro, encoding='utf-8', errors='replace').read().replace('\0', '').strip().splitlines()
        except Exception: txt = []
        self.motivo = (txt[-1] if txt else 'o Ubuntu fechou o plantão') + (' (código %s)' % self.proc.returncode if self.proc and self.proc.poll() is not None else '')
        self.quedas += 1
        if self.quedas >= 3: self.motivo = 'caiu %d vezes seguidas: %s — religue pelo menu' % (self.quedas, self.motivo); self.mudou(); return
        self.mudou(); self.liga()

    def religa(self, motivo=''):
        """o dono pediu (o menu ou a Central): tira o plantão de agora e liga outro."""
        self.motivo, self.quedas, velho = motivo, 0, self.proc
        self.proc = None   # a saída do velho que acabar não religa de novo
        if velho and velho.poll() is None:
            velho.terminate()
            try: velho.wait(10)
            except Exception: pass
        self.liga(tirar_outros=True); self.mudou()

    def para(self):
        self.fim = True   # desligado pelo dono: não religa
        if self.proc and self.proc.poll() is None: self.proc.terminate()

    def batida(self):
        if self.ultimo: return self.ultimo
        try:
            with open(ESTADO, encoding='utf-8-sig') as f: return json.load(f)
        except Exception: return {}

    def vivo(self):
        return self.proc is not None and self.proc.poll() is None

    def estado(self, robo='argus'):
        """(cor, frase) de um robô: todos moram no plantão, e vivem e caem com ele; o que cada um faz agora é ele quem conta (plantao.o_que_cada_um_faz), e os pedidos da caixa são do
        Argus. Primeiro se o plantão está vivo (o processo), depois o que faz — e desde quando — e a pausa.
        verde esperando · amarela trabalhando, sem internet, pausado ou ligando · vermelha parado (juízo do saude.py)."""
        e = self.batida(); s = S.saude(e, self.vivo())
        if not s['vivo']:
            return ('vermelha', 'parado — ' + self.motivo) if self.motivo else ('amarela', 'ligando…')
        if not self.ultimo: return 'amarela', 'ligando…'
        rede = ' · sem internet' if s['online'] is False else ' · com o código de antes: o novo não tem o selo' if s['atualizado'] is False else ''
        p = pausa()
        if e.get('fazendo') and robo == 'argus':
            f = e['fazendo']; m = int((time.time() - float(f.get('desde', time.time()))) / 60)
            return 'amarela', 'fazendo %s %s (%d min)' % (f.get('setor'), f.get('pedido', ''), m) + rede
        if p.get('so_conferir'): return 'amarela', 'de plantão (conferências pausadas; voz e gestos seguem)' + rede
        if pausa_ativa(p): return 'amarela', 'pausado' + rede
        faz = (e.get('robos') or {}).get(robo)
        if faz: return 'amarela', faz + rede
        return ('amarela' if rede else 'verde'), ('de plantão, esperando pedidos' if robo == 'argus' else 'esperando uma fala') + rede


def pausa():
    """a pausa da caixa: {} sem pausa; {'?': 1} se o arquivo não se lê (conta como pausado — nunca finge que está tudo bem)."""
    try:
        with open(PAUSA, encoding='utf-8-sig') as f: return json.load(f)
    except FileNotFoundError: return {}
    except Exception: return {'?': 1}


def pausa_ativa(p): return bool(p) and not (p.get('ate') and p['ate'] < time.time())


OS_SEIS = casa.ROBOS[1:] + casa.ROBOS[:1]      # na ordem do relógio de seis (o raio n do símbolo): o Argus é a base
COR = {'verde': (63, 185, 80, 255), 'amarela': (210, 153, 34, 255), 'vermelha': (248, 81, 73, 255), 'apagado': (74, 80, 88, 255)}
LUZ = (233, 217, 166, 255)
MENU = ('Abrir a Central', 'Pausar', 'Religar', 'Desligar a Stella')


def robos(pl):
    """[(nome, cor, frase)] dos seis, na ordem do símbolo. O que ainda não conversa fica apagado"""
    return [(k.capitalize(),) + (pl.estado(k) if k in casa.CONVERSAM else ('apagado', 'ainda não nasceu')) for k in OS_SEIS]


def resumo(rs):
    """a primeira linha do menu e o texto ao passar o mouse: quem travou primeiro; senão quem pede atenção; senão tudo em ordem."""
    verm = ['%s %s' % (n, f.split(' — ')[0]) for n, c, f in rs if c == 'vermelha']
    if verm: return 'Stella no PC · ' + verm[-1]      # (quando o plantão cai, caem todos: o Argus diz por eles)
    amar = [(n, f) for n, c, f in rs if c == 'amarela']
    return 'Stella no PC · %s %s' % amar[-1] if amar else 'Stella no PC · tudo em ordem'


def rotulo_pausa(): return 'Continuar' if pausa_ativa(pausa()) else MENU[1]


def desenha(cores, px=64):
    """o símbolo da Stella (a cruz na luz, como no Início): os seis raios com as cores dos robôs; o círculo vermelho se alguém
    travou (opção C), senão na cor da luz; a cruz sempre branca. Desenhado aqui, sem baixar nada."""
    import math
    from PIL import Image, ImageDraw
    G = 4                                       # desenhado 4× maior e reduzido: bordas lisas, como o SVG do Início
    k = px * G / 24; img = Image.new('RGBA', (px * G, px * G), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    def traco(x1, y1, x2, y2, cor, w):
        w = max(1, round(w * k)); d.line([(x1 * k, y1 * k), (x2 * k, y2 * k)], fill=cor, width=w)
        for x, y in ((x1, y1), (x2, y2)): d.ellipse([x * k - w / 2, y * k - w / 2, x * k + w / 2, y * k + w / 2], fill=cor)
    def ponta(n, r1, r2, desvio=0):
        a = math.radians(((n - 2 + desvio) * 60) - 90); return 12 + r1 * math.cos(a), 12 + r1 * math.sin(a), 12 + r2 * math.cos(a), 12 + r2 * math.sin(a)
    for n in range(6): traco(*ponta(n, 8.6, 10.4, .5), LUZ[:3] + (140,), 1.2)    # os raios curtos da luz, entre os seis
    for n, c in enumerate(cores): traco(*ponta(n, 7.8, 11.8), COR[c], 3.2)       # o raio de cada robô
    circ = COR['vermelha'] if 'vermelha' in cores else LUZ
    r = 5.8 + 1.1   # o traço do círculo centrado no raio 5,8 (como o stroke do SVG aprovado)
    d.ellipse([(12 - r) * k, (12 - r) * k, (12 + r) * k, (12 + r) * k], outline=circ, width=max(1, round(2.2 * k)))
    traco(12, 8.7, 12, 15.3, (255, 255, 255, 255), 1.5); traco(9.7, 11, 14.3, 11, (255, 255, 255, 255), 1.5)   # a cruz
    return img.resize((px, px), Image.BOX)


def acha_app(apps=None):
    """o app La Fouch deste PC (o instalador do Windows põe por usuário em %LOCALAPPDATA%\\Programs)."""
    la, pf = os.environ.get('LOCALAPPDATA', ''), os.environ.get('ProgramFiles', '')
    for c in apps or [os.path.join(la, 'Programs', 'La Fouch', 'La Fouch.exe'), os.path.join(la, 'Programs', 'la-fouch', 'La Fouch.exe'),
                      os.path.join(pf, 'La Fouch', 'La Fouch.exe')]:
        if os.path.exists(c): return c
    return None


def abrir_central(apps=None, abre=None):
    """um clique: abre o app do PC na Central Stella (aberto = vem para a frente; o app ir direto à Central é da OBRA). False = não achou."""
    exe = acha_app(apps)
    if not exe: return False
    (abre or (lambda c: subprocess.Popen(c, creationflags=SEM_JANELA)))([exe, '--abrir=central-stella'])
    return True


# A CÓPIA OFICIAL é uma só (Stella passo 5, dono 05/12 09:28): a instalada em %LOCALAPPDATA%\Stella. Qualquer outra (backup,
# pasta velha, .bat antigo) não liga o plantão: abre a oficial, sai e anota onde estava (assim achamos as cópias escondidas — o
# caso de 05/12: um escudinho de D:\Argus\backup-… ligado sem ninguém saber). A oficial se atualiza sozinha pelo que o  [endereço de antes da casa]
# plantão trouxe do GitHub (work/stella/central no Ubuntu): nunca código quebrado, nunca no meio de um pedido.
PECAS = (NOME, 'saude.py', 'casa.py')   # andam juntas: o escudinho usa o juízo do saude.py e os endereços da casa
DE_ONDE = {'casa.py': 'work/stella/casa.py'}    # onde cada peça mora no repositório (as outras: work/stella/central/)


def oficial():
    return os.path.normcase(os.path.abspath(__file__)) == os.path.normcase(os.path.join(CASA, NOME))


def recusa_se_copia(abre=None):
    """True = esta não é a cópia oficial: abriu a oficial (se instalada), anotou onde esta estava e quem chamou deve sair."""
    if oficial(): return False
    of = os.path.join(CASA, NOME)
    os.makedirs(CASA, exist_ok=True)
    with open(os.path.join(CASA, 'recusas.txt'), 'a', encoding='utf-8') as f:
        f.write('%s  recusada: %s\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), os.path.abspath(__file__)))
    if os.path.exists(of): (abre or (lambda c: subprocess.Popen([sys.executable, c], creationflags=SEM_JANELA)))(of)
    return True


def le_repo(nome):
    """a peça como o plantão a trouxe do GitHub (o repositório do Ubuntu). Sem resposta = None."""
    try:
        r = subprocess.run(['wsl.exe', '-d', 'Ubuntu', '--', 'bash', '-lc', 'cat ~/lafouch/' + DE_ONDE.get(nome, 'work/stella/central/' + nome)],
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
    subprocess.Popen([sys.executable, os.path.join(CASA, NOME), '--depois', str(os.getpid())], creationflags=SEM_JANELA)


def espera_sair(pid):
    """o escudinho novo espera o velho fechar — sem prazo: o Windows avisa quando ele sai —, para a trava de um escudinho só ficar livre."""
    import ctypes
    k = ctypes.windll.kernel32; h = k.OpenProcess(0x00100000, False, int(pid))   # SYNCHRONIZE
    if h: k.WaitForSingleObject(h, 0xFFFFFFFF); k.CloseHandle(h)   # INFINITE




def instalar():
    """copia o escudinho para a pasta da Stella e põe um arquivo .pyw na pasta Inicializar do Windows (o Windows abre .pyw com o
    pythonw): sem atalho feito por script, sem tarefa agendada, sem PowerShell."""
    os.makedirs(CASA, exist_ok=True)
    shutil.copy2(os.path.abspath(__file__), os.path.join(CASA, NOME))
    aqui = os.path.dirname(os.path.abspath(__file__))
    shutil.copy2(os.path.join(aqui, 'saude.py'), os.path.join(CASA, 'saude.py'))   # o juízo da saúde vai junto
    shutil.copy2(os.path.join(os.path.dirname(aqui), 'casa.py'), os.path.join(CASA, 'casa.py'))   # e a casa (os endereços do PC)
    ini = os.path.join(os.environ['APPDATA'], 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
    for velho in ('Argus.lnk', 'Argus.pyw'):                   # o "liga junto" dos nomes antigos sai: um escudinho só
        if os.path.exists(os.path.join(ini, velho)): os.remove(os.path.join(ini, velho))
    if os.path.isdir(CASA_ANTIGA):                             # a casa antiga do escudinho (%LOCALAPPDATA%\Argus) não abre mais nada:
        destino = os.path.join(CASA, 'aposentado-Argus')       # vai inteira para dentro da nova (mover, nunca apagar)
        if not os.path.exists(destino): shutil.move(CASA_ANTIGA, destino)
    with open(os.path.join(ini, 'Stella.pyw'), 'w', encoding='utf-8') as f:
        f.write('# Liga a Stella (o escudinho ao lado do relógio) junto com o Windows (instalado por stella.pyw instalar).\n'
                'import runpy, os\nrunpy.run_path(os.path.join(os.environ["LOCALAPPDATA"], "Stella", "stella.pyw"), run_name="__main__")\n')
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
    os.makedirs(os.path.join(CAIXA, 'pedidos'), exist_ok=True)
    pl = Plantao()

    def central(i, _m=None):
        if not abrir_central(): i.notify('Não achei o app La Fouch neste PC.', 'Stella')
    def pausa_troca(_i=None, _m=None):
        if pausa_ativa(pausa()):
            if os.path.exists(PAUSA): os.remove(PAUSA)
        else: S.grava(PAUSA, {'desde': int(time.time()), 'ate': None})
        pl.mudou()
    def religa(i, _m=None): pl.religa('religado a pedido do dono (menu)'); i.notify('Religando a Stella…', 'Stella')
    def desligar(i, _m=None): pl.para(); i.stop()   # o escudinho fecha e o plantão para junto (o trabalho do Windows fecha com ele)
    def linha(n): return lambda _i: '%s — %s' % robos(pl)[n][::2]

    menu = pystray.Menu(
        pystray.MenuItem(lambda _i: resumo(robos(pl)), None, enabled=False),
        pystray.Menu.SEPARATOR,
        *[pystray.MenuItem(linha(n), None, enabled=False) for n in range(len(OS_SEIS))],
        pystray.Menu.SEPARATOR,
        pystray.MenuItem(MENU[0], central, default=True),   # default = o clique no escudinho (Windows: um clique)
        pystray.MenuItem(lambda _i: rotulo_pausa(), pausa_troca),
        pystray.MenuItem(MENU[2], religa),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem(MENU[3], desligar))
    ic = pystray.Icon('Stella', desenha([c for _, c, _ in robos(pl)]), 'Stella', menu)

    def redesenha():   # o plantão contou algo (ou caiu, ou o dono mexeu): o ícone e o menu mudam agora — sem olhar de 5 em 5 s
        try:
            rs = robos(pl); cores = [r[1] for r in rs]
            if cores != redesenha.antes: ic.icon = desenha(cores); redesenha.antes = cores
            ic.title = resumo(rs)[:127]; ic.update_menu()
        except Exception: pass
        c = (pl.ultimo or {}).get('commit')   # o plantão trouxe código novo e está esperando: o escudinho também se troca (sem olhar de 5 em 5 min)
        if c and c != redesenha.commit and (pl.ultimo or {}).get('etapa') == 'esperando pedidos':
            redesenha.commit = c
            try:
                if atualiza_se_preciso(pl): pl.para(); ic.stop()
            except Exception: pass
    redesenha.antes, redesenha.commit = None, None
    pl.mudou = redesenha
    ic.run(setup=lambda i: (setattr(i, 'visible', True), pl.liga(tirar_outros=True), redesenha()))


if __name__ == '__main__':
    instalar() if sys.argv[1:] == ['instalar'] else icone()
