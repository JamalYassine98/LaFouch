"""MOTOR QUENTE da voz (esboço voz-motor-quente, dono 04/12 02:23–02:26): um processo só, sempre ligado no PC, que roda a
MESMA porta.py dentro dele — os modelos (Qwen, Whisper, UTMOS) carregam uma vez e ficam na RAM (cache.py); cada pedido
leva segundos em vez de minutos. Um motor por venv (o Qwen e o da régua têm venvs próprios), com este mesmo arquivo.
Uso:  python motor.py <pasta_do_motor>
  pasta/entra/<id>.json = {"pedido": "...pedido.json", "saida": "...pasta"}  →  pasta/sai/<id>.json = {"ok": true} ou {"erro": "..."}
  pasta/vivo = hora da última volta (o plantão sabe que o motor está ligado); pasta/fazendo = o pedido em curso.
O código mudou (atualização do plantão)? o motor sai sozinho ANTES do próximo pedido e o plantão o liga de novo com o novo."""
import os, sys, json, time, glob, traceback, threading
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import porta   # prepara o caminho das divisões e o HF_HOME do PC

def versao():
    return max(os.path.getmtime(f) for f in glob.glob(os.path.join(AQUI, '**', '*.py'), recursive=True))

def escreve(arq, dados):
    tmp = arq + '.tmp'; json.dump(dados, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, arq)

def main(pasta):
    entra, sai = os.path.join(pasta, 'entra'), os.path.join(pasta, 'sai')
    os.makedirs(entra, exist_ok=True); os.makedirs(sai, exist_ok=True); v0 = versao()
    print('motor ligado em %s' % pasta, flush=True)
    para = threading.Event()
    def bate():   # o coração bate também durante um pedido longo: o plantão nunca liga um segundo motor por engano
        while not para.is_set(): escreve(os.path.join(pasta, 'vivo'), {'em': time.time(), 'pid': os.getpid()}); time.sleep(5)
    threading.Thread(target=bate, daemon=True).start()
    while True:
        fila = sorted(glob.glob(os.path.join(entra, '*.json')), key=os.path.getmtime)
        if not fila: time.sleep(1); continue
        if versao() != v0:
            para.set(); time.sleep(0.5); os.remove(os.path.join(pasta, 'vivo'))
            print('código novo: o motor sai para religar', flush=True); return 3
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

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
