"""O MOTOR DA VOZ: o programa que fica de pé no PC, no Python das vozes, com os modelos na memória (cache). Cada pedido leva segundos, e não minutos. Quem o liga é o plantão.

    python motor_da_voz.py <pasta do motor> [código]
    pasta/entra/<id>.json {pedido, saida} → pedido_de_voz.roda → pasta/sai/<id>.json {ok} ou {erro}
    pasta/vivo {em, pid, codigo}: o sinal de vida · pasta/fazendo: o pedido em curso · pasta/para: o plantão pede que ele saia

Ele sai sozinho quando o código dele muda ou some, ou quando o plantão pede; nunca no meio de um pedido. O plantão liga outro com o código novo."""
import glob, json, os, sys, threading, time, traceback
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import motor_codigo, pedido_de_voz


def main(pasta, meu=None):
    """meu = o código com que foi ligado"""
    entra = os.path.join(pasta, 'entra'); os.makedirs(entra, exist_ok=True); os.makedirs(os.path.join(pasta, 'sai'), exist_ok=True)
    registro(pasta); meu = meu or motor_codigo.codigo(AQUI); print('motor ligado em %s (código %s)' % (pasta, meu), flush=True)
    para, fazendo = threading.Event(), threading.Event(); threading.Thread(target=sinal_de_vida, args=(pasta, meu, para, fazendo), daemon=True).start()
    while not para.is_set():
        fila = sorted(glob.glob(os.path.join(entra, '*.json')), key=os.path.getmtime)
        if not fila: time.sleep(1); continue
        fazendo.set()
        if deve_sair(pasta, meu): para.set(); break        # o pedido fica na fila: o motor novo o atende
        atende(pasta, fila[0]); fazendo.clear()
    despede(pasta); return 3


def registro(pasta):
    """o que ele escreve vai ao motor.log da pasta dele, aberto por ele mesmo: não depende de quem o ligou continuar vivo"""
    f = open(os.path.join(pasta, 'motor.log'), 'a', buffering=1, encoding='utf-8', errors='replace')
    for n in (1, 2):        # também o que as bibliotecas escrevem direto, por baixo do Python
        try: os.dup2(f.fileno(), n)
        except OSError: pass
    sys.stdout = sys.stderr = f


def deve_sair(pasta, meu): return os.path.exists(os.path.join(pasta, 'para')) or motor_codigo.codigo(AQUI) != meu


def sinal_de_vida(pasta, meu, para, fazendo):
    """bate também durante um pedido longo: o plantão nunca liga um segundo motor por engano"""
    while not para.is_set():
        if not fazendo.is_set() and deve_sair(pasta, meu): para.set(); break
        escreve(os.path.join(pasta, 'vivo'), {'em': time.time(), 'pid': os.getpid(), 'codigo': meu, 'so': os.name}); time.sleep(5)


def atende(pasta, j):
    """um pedido: deu erro, ele responde o erro e continua de pé"""
    nome, t = os.path.basename(j), time.time()
    try:
        o = json.load(open(j, encoding='utf-8')); os.remove(j)
        escreve(os.path.join(pasta, 'fazendo'), {'pedido': o['pedido'], 'desde': t})
        pedido_de_voz.roda(o['pedido'], o['saida']); r = {'ok': True}
    except Exception as e: traceback.print_exc(); r = {'erro': '%s: %s' % (type(e).__name__, e)}
    r['segundos'] = round(time.time() - t, 1); escreve(os.path.join(pasta, 'sai', nome), r); print('%s pronto em %.0f s' % (nome, r['segundos']), flush=True)
    try: os.remove(os.path.join(pasta, 'fazendo'))
    except FileNotFoundError: pass


def despede(pasta):
    """apaga o sinal de vida, se é o dele"""
    try:
        if json.load(open(os.path.join(pasta, 'vivo'), encoding='utf-8')).get('pid') == os.getpid(): os.remove(os.path.join(pasta, 'vivo'))
    except (OSError, ValueError): pass
    print('o motor saiu (código mudou, sumiu ou o plantão pediu)', flush=True)


def escreve(arq, dados): json.dump(dados, open(arq + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False); os.replace(arq + '.tmp', arq)


if __name__ == '__main__': sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
