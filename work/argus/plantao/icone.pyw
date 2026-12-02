# ARGUS · o ícone do plantão ao lado do relógio do Windows (Fase A5, aprovada 02/12 00:59; refeito 02/12 em Python porque o
# Kaspersky barrou o jeito antigo — PowerShell escondido, sem a trava de scripts, ligado pela inicialização — como comportamento
# de vírus). Aqui: um programa Python comum (pythonw), sem PowerShell, sem mudar variável do Windows, sem desligar trava nenhuma.
# Dá ao dono: Pausar · Pausar por 1 hora · Continuar · Conferir o app agora · Abrir a caixa · Desligar o Argus.
# Pausar só escreve a pausa na caixa: o olho termina o item que está fazendo e para; Continuar retoma de onde parou.
#   pythonw icone.pyw            -> o ícone (e liga o Argus no Ubuntu)
#   python  icone.pyw instalar   -> copia o ícone para %LOCALAPPDATA%\Argus e põe o "liga junto com o Windows"
import os, sys, json, time, shutil, subprocess

CAIXA = r'D:\Argus\caixa'          # no D: o C do dono é apertado e os relatórios têm fotos e vídeos
PAUSA = os.path.join(CAIXA, 'pausa.json')
ESTADO = os.path.join(CAIXA, 'estado.json')
SEM_JANELA = 0x08000000            # CREATE_NO_WINDOW: o wsl.exe roda sem abrir janela preta
CASA = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Argus')


def wsl(comando):
    """roda um comando no Ubuntu. As chaves de IA (guardadas só neste PC) passam para o Ubuntu só neste processo
    (WSLENV aqui dentro), sem mudar nada no Windows."""
    env = dict(os.environ, WSLENV='GROQ_API_KEY/u:ANTHROPIC_API_KEY/u')
    return subprocess.Popen(['wsl.exe', '-d', 'Ubuntu', '--', 'bash', '-lc', comando], env=env, creationflags=SEM_JANELA)


def liga_argus():
    # o laço do plantão no Ubuntu, preso a este wsl.exe (assim o Windows não desliga o Ubuntu com ele trabalhando).
    # Se já houver um rodando, o próprio plantão vê a trava dele e sai (plantao.py); aqui não se procura processo nenhum
    # (procurar pelo nome achava o próprio comando e o Argus nunca ligava — 02/12)
    wsl('cd ~/lafouch && exec ~/.argus/venv/bin/python work/argus/plantao/plantao.py >> ~/.argus/plantao.log 2>&1')


def estado_texto():
    if os.path.exists(PAUSA): return 'Argus: pausado'
    try:
        with open(ESTADO, encoding='utf-8-sig') as f: e = json.load(f)
    except Exception: return 'Argus: ligando…'
    if e.get('fazendo'): return 'Argus: conferindo %s (%s)' % (e['fazendo'].get('setor'), e['fazendo'].get('modo'))
    if time.time() - float(e.get('vivo', 0)) > 120: return 'Argus: parado (sem sinal)'
    return 'Argus: de plantão, esperando pedidos'


def escreve(caminho, dado):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho + '.tmp', 'w', encoding='utf-8') as f: json.dump(dado, f, ensure_ascii=False)
    os.replace(caminho + '.tmp', caminho)


def instalar():
    """copia o ícone para a pasta do Argus e põe um arquivo .pyw na pasta Inicializar do Windows (o Windows abre .pyw com o
    pythonw): sem atalho feito por script, sem tarefa agendada, sem PowerShell."""
    os.makedirs(CASA, exist_ok=True)
    shutil.copy2(os.path.abspath(__file__), os.path.join(CASA, 'icone.pyw'))
    ini = os.path.join(os.environ['APPDATA'], r'Microsoft\Windows\Start Menu\Programs\Startup')
    velho = os.path.join(ini, 'Argus.lnk')                     # o atalho do instalador antigo, se tiver ficado
    if os.path.exists(velho): os.remove(velho)
    with open(os.path.join(ini, 'Argus.pyw'), 'w', encoding='utf-8') as f:
        f.write('# Liga o ícone do Argus de plantão junto com o Windows (instalado pelo instalar-argus.bat).\n'
                'import runpy, os\nrunpy.run_path(os.path.join(os.environ["LOCALAPPDATA"], "Argus", "icone.pyw"), run_name="__main__")\n')
    print('  Ícone instalado e posto para ligar junto com o Windows.')


def um_so():
    """um ícone só: se já há um aberto (trava com nome no Windows), este sai sem fazer nada."""
    import ctypes
    k = ctypes.windll.kernel32
    um_so.trava = k.CreateMutexW(None, False, 'Local\\ArgusPlantaoIcone')
    return k.GetLastError() != 183        # 183 = já existe


def icone():
    if not um_so(): return
    import pystray
    from PIL import Image, ImageDraw
    os.makedirs(os.path.join(CAIXA, 'pedidos'), exist_ok=True)
    # um escudo simples desenhado aqui (sem baixar nada)
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.polygon([(32, 4), (58, 14), (54, 40), (32, 60), (10, 40), (6, 14)], fill=(64, 120, 200, 255), outline=(255, 255, 255, 255))
    d.ellipse((24, 24, 40, 40), fill=(255, 255, 255, 255)); d.ellipse((29, 29, 35, 35), fill=(20, 40, 80, 255))

    def pausar(_i=None, _m=None): escreve(PAUSA, {'desde': int(time.time()), 'ate': None})
    def pausar_1h(_i=None, _m=None): t = int(time.time()); escreve(PAUSA, {'desde': t, 'ate': t + 3600})
    def continuar(_i=None, _m=None):
        if os.path.exists(PAUSA): os.remove(PAUSA)
        liga_argus()
    def conferir(i, _m=None):
        # resposta NA HORA (dono 02/12: sem ela, clicou duas vezes). Quem garante que um pedido igual não roda duas vezes é
        # o plantão (plantao.uma); aqui só se escolhe a frase, olhando o que o Argus já faz e o que já espera na fila.
        try:
            with open(ESTADO, encoding='utf-8-sig') as f: faz = (json.load(f).get('fazendo') or {})
        except Exception: faz = {}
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
    def desligar(i, _m=None): wsl('pkill -f "venv/bin/python work/argus/plantao/plantao.py$"'); i.stop()

    menu = pystray.Menu(
        pystray.MenuItem(lambda _i: estado_texto(), None, enabled=False),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Pausar', pausar), pystray.MenuItem('Pausar por 1 hora', pausar_1h), pystray.MenuItem('Continuar', continuar),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Conferir o app agora (rápida)', conferir), pystray.MenuItem('Abrir a caixa (pedidos e resultados)', abrir),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem('Desligar o Argus', desligar))
    ic = pystray.Icon('Argus', img, 'Argus', menu)

    def vigia(i):
        i.visible = True
        while True:
            t = estado_texto(); i.title = t[:63]; i.update_menu(); time.sleep(5)
    liga_argus()
    import threading
    ic.run(setup=lambda i: threading.Thread(target=vigia, args=(i,), daemon=True).start())


if __name__ == '__main__':
    instalar() if sys.argv[1:] == ['instalar'] else icone()
