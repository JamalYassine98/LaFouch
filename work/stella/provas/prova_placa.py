# PROVA da VEZ DA PLACA (dono 10/12 17:13; cerebro/placa.py): a voz tira o motor de pensar da placa antes de gerar; o pensar do PC
# espera a voz e, se não der, pula SEM adoecer.   python3 work/stella/provas/prova_placa.py   (simulação: o Ollama é de mentira)
import sys, os, json, time, tempfile, threading, pathlib, io
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(R / 'work/stella')); sys.path.insert(0, str(R / 'work/stella/cerebro'))
import placa, escada
OK = []
def caso(n, v): OK.append(bool(v)); print(('ok   ' if v else 'FALHA'), n)
T = tempfile.mkdtemp(); placa._arq = lambda: os.path.join(T, 'placa.json')
PED = []; CARREGADOS = [{'name': 'qwen3-vl:8b'}]
class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): pass
def abre(req, timeout=0):
    u = req if isinstance(req, str) else req.full_url; corpo = None if isinstance(req, str) or not req.data else json.loads(req.data)
    PED.append((u.split('11434')[1], corpo))
    if u.endswith('/api/ps'): return Resp(json.dumps({'models': list(CARREGADOS)}).encode())
    if corpo and corpo.get('keep_alive') == 0: CARREGADOS.clear()
    return Resp(b'{}')
placa.urllib.request.urlopen = abre
caso('sem anotação, a placa está livre', not placa.com_a_voz())
saiu = placa.voz_entra(180)
caso('a voz entra: fica anotado que a placa é dela', placa.com_a_voz())
caso('a voz entra: o motor de pensar carregado é mandado sair (keep_alive 0)', saiu == ['qwen3-vl:8b'] and ('/api/generate', {'model': 'qwen3-vl:8b', 'keep_alive': 0}) in PED and not CARREGADOS)
caso('nada carregado = nada a soltar', placa.solta_pensar() == [])
caso('o pensar espera, mas só até o prazo dele', placa.espera_a_voz(0.6, passo=0.1) is False)
threading.Timer(0.4, placa.voz_sai).start(); t = time.time()
caso('a voz saiu no meio da espera: o pensar segue na hora', placa.espera_a_voz(5, passo=0.1) is True and time.time() - t < 2)
json.dump({'quem': 'voz', 'desde': time.time() - 500, 'teto': 180}, open(placa._arq(), 'w'))
caso('voz que travou (passou do teto) não segura o pensar para sempre', not placa.com_a_voz())
def ollama_fora(req, timeout=0): raise OSError('desligado')
placa.urllib.request.urlopen = ollama_fora
caso('Ollama desligado: a voz entra do mesmo jeito', placa.voz_entra(180) == [] and placa.com_a_voz())
# a escada: com a placa na voz, o degrau do PC pula sem contar como falha (não adoece)
d = next(x for x in escada.cfg()['degraus'] if x['tipo'] == 'ollama'); CHAMOU = []
escada._post = lambda *a, **k: CHAMOU.append(a) or {'response': '{"resposta": "ok"}'}
escada._saude_grava = lambda nome, ate: None; escada._saude_le = lambda: {}; escada._SAUDE.clear()
try: escada._pergunta_degrau(d, 'oi', [], prazo=0.3); pulou = None
except escada.Pula as e: pulou = e
caso('placa com a voz: o PC não é chamado e diz por quê', pulou is not None and escada.PLACA_COM_A_VOZ in str(pulou) and not CHAMOU)
for _ in range(escada.FALHAS_SEGUIDAS + 2): escada._culpa(d['nome'], pulou)
caso('…e isso NÃO conta como falha (o degrau PC não adoece)', not escada._doente(d['nome']))
for _ in range(escada.FALHAS_SEGUIDAS): escada._culpa(d['nome'], escada.Pula('não respondeu'))
caso('falha de verdade continua contando', escada._doente(d['nome'])); escada._SAUDE.clear()
caso('com a voz na placa, o modelo não é aquecido por cima dela', escada.aquece_pc() is False and not CHAMOU)
placa.voz_sai(); r = escada._pergunta_degrau(d, 'oi', [], prazo=5)
caso('placa livre: o PC pensa como sempre', len(CHAMOU) == 1 and r[0] == '{"resposta": "ok"}')
print('PROVA %s %d/%d' % ('OK' if all(OK) else 'FALHOU', sum(OK), len(OK))); sys.exit(0 if all(OK) else 1)
