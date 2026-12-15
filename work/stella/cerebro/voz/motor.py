"""MOTOR QUENTE da voz (esboço voz-motor-quente, dono 04/12 02:23–02:26): um processo só, sempre ligado no PC, que roda a
MESMA porta.py dentro dele — os modelos (Qwen, Whisper, UTMOS) carregam uma vez e ficam na RAM (cache.py); cada pedido
leva segundos em vez de minutos. Um motor por venv (o Qwen e o do Intelecto têm venvs próprios), com este mesmo arquivo.
Uso:  python motor.py <pasta_do_motor> [codigo]
  pasta/entra/<id>.json = {"pedido": "...pedido.json", "saida": "...pasta"}  →  pasta/sai/<id>.json = {"ok": true} ou {"erro": "..."}
  pasta/vivo = {em, pid, codigo}: a última batida, o processo e o código que ele roda (o plantão só aceita o código de hoje);
  pasta/fazendo = o pedido em curso; pasta/para = o plantão pede que ele saia.
Sai SOZINHO, mesmo parado, quando o código dele muda ou some (motor_codigo.py) ou quando o plantão pede (pasta/para) —
nunca no meio de um pedido. O plantão liga de novo com o código novo."""
import os, sys, json, time, glob, traceback, threading
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import porta, motor_codigo   # porta: prepara o caminho das divisões e o HF_HOME do PC

def escreve(arq, dados):
    tmp = arq + '.tmp'; json.dump(dados, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, arq)

def registro(pasta):
    """O REGISTRO É DO PRÓPRIO MOTOR (10/12 19:34, dono: "a voz dele agora não sai"): quem liga o motor é o plantão, e o que o motor
    escrevia (os avisos, a barra de progresso do gerador) ia por um cano até o plantão. O plantão religa sozinho a cada código novo e o
    motor continua vivo — com o cano quebrado: no Windows, escrever nele dá "OSError: [Errno 22] Invalid argument", e desde as 17:26
    TODA fala falhava assim ("não gravou"). Agora o motor abre ele mesmo o motor.log da pasta dele e escreve lá: a saída não depende
    de quem o ligou continuar vivo."""
    f = open(os.path.join(pasta, 'motor.log'), 'a', buffering=1, encoding='utf-8', errors='replace')
    for n in (1, 2):   # também o que as bibliotecas escrevem direto, por baixo do Python
        try: os.dup2(f.fileno(), n)
        except OSError: pass
    sys.stdout = sys.stderr = f
    return f


def main(pasta, meu=None):
    entra, sai = os.path.join(pasta, 'entra'), os.path.join(pasta, 'sai')
    os.makedirs(entra, exist_ok=True); os.makedirs(sai, exist_ok=True)
    registro(pasta)
    meu = meu or motor_codigo.codigo(AQUI)   # o código com que foi ligado
    print('motor ligado em %s (código %s)' % (pasta, meu), flush=True)
    para, fazendo = threading.Event(), threading.Event()
    def deve_sair():
        return os.path.exists(os.path.join(pasta, 'para')) or motor_codigo.codigo(AQUI) != meu
    def bate():   # o coração bate também durante um pedido longo: o plantão nunca liga um segundo motor por engano
        while not para.is_set():
            if not fazendo.is_set() and deve_sair(): para.set(); break
            escreve(os.path.join(pasta, 'vivo'), {'em': time.time(), 'pid': os.getpid(), 'codigo': meu, 'so': os.name}); time.sleep(5)
    threading.Thread(target=bate, daemon=True).start()
    while not para.is_set():
        fila = sorted(glob.glob(os.path.join(entra, '*.json')), key=os.path.getmtime)
        if not fila: time.sleep(1); continue
        fazendo.set()
        if deve_sair(): para.set(); break   # o pedido fica na fila: o motor novo o atende
        j = fila[0]; nome = os.path.basename(j); t = time.time()
        try:
            o = json.load(open(j, encoding='utf-8')); os.remove(j)
            escreve(os.path.join(pasta, 'fazendo'), {'pedido': o['pedido'], 'desde': t})
            porta.roda(o['pedido'], o['saida']); r = {'ok': True}
        except Exception as e:
            traceback.print_exc(); r = {'erro': '%s: %s' % (type(e).__name__, e)}
        r['segundos'] = round(time.time() - t, 1); escreve(os.path.join(sai, nome), r)
        print('%s pronto em %.0f s' % (nome, r['segundos']), flush=True)
        try: os.remove(os.path.join(pasta, 'fazendo'))
        except FileNotFoundError: pass
        fazendo.clear()
    try:
        v = json.load(open(os.path.join(pasta, 'vivo'), encoding='utf-8'))
        if v.get('pid') == os.getpid(): os.remove(os.path.join(pasta, 'vivo'))   # só apaga a batida que é dele
    except (OSError, ValueError): pass
    print('o motor saiu (código mudou, sumiu ou o plantão pediu)', flush=True)
    return 3

if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
