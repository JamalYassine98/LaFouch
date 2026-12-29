# PROVA · CADA UM NO CÔMODO DELE (dono 28/12: até oito olhos, cada um com o ponteiro dele, no celular do dono; de 21 a 28/12 era um corpo só, o
# do Argus). A conferência ainda no navegador do olho. Sem navegador nem nuvem: o aparelho e a sala de mentira no lugar dos de verdade —
# confere o caminho único das mãos (pede), o canal da sessão do PC (olho.py → atende_pasta), a entrada e a saída de cada olho na sala, o
# estado que vai às câmeras do app e a zona de cada foto.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
import os, json, tempfile, threading, time
sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor')]
import aparelho, olho, aovivo
R = []
def ok(nome, cond, info=''): R.append(bool(cond)); print(('ok   ' if cond else 'FALHA') + ' ' + nome + ('' if cond else '  → %s' % (info,)))

FEITOS = []
def falso(quem, tela, e, log):   # o aparelho de mentira: vê uma tela, faz os gestos, conta
    e['tela'] = {'tela': 'inicio', 'textos': ['Início']}
    while not e['para'].is_set():
        while not e['pedidos'].empty():
            o, volta = e['pedidos'].get(); e['faz'] = aparelho._diz(o); FEITOS.append((quem, o)); time.sleep(0.05)
            volta.put('toquei em "%s": fiquei em inicio' % o.get('texto') if o.get('faz') == 'toca' else 'conferi %s' % o.get('tela')); e['faz'] = None
        e['para'].wait(0.05)
    aparelho._ESCRITORIO.pop(quem, None)
aparelho._escritorio = falso

import queue
A1 = casa.DO_ARGUS; O1, O2, O3 = casa.OLHOS_TODOS[1:4]   # a cadeira do próprio Argus (a 1ª câmera) e três das partes que a sessão dele reparte
ok('sem o corpo do Argus na sala, o gesto de um olho diz que falta o corpo (nunca abre outro aparelho)', aparelho.pede(O1, {'faz': 'toca', 'texto': 'Ajustes'}).startswith('sem o meu corpo') and not FEITOS)
ORDENS = []   # (quem mandou, a ordem) — o que chegaria ao celular
class Sala:   # a sala de mentira: o celular responde cada ordem na hora, no cômodo de quem a mandou
    def __init__(self, quem): self.sessao, self.codigo, self.n = quem, '123456', {}
    def vez(self): return 0
    def espera(self, v): return ''
    def manda(self, n, x): ORDENS.append((self.sessao, x)); self.n[n] = dict({'ok': True, 'tela': 'ajustes'}, **({'foto': 'salas/x/fotos/f.jpg'} if x.get('faz') == 'foto' else {}))
    def baixa(self, caminho): return b'\xff\xd8foto'
    def resposta(self, n): return self.n.get(n)
ENTROU = []
def entra(quem): ENTROU.append(quem); return Sala(quem)
para, C = threading.Event(), queue.Queue()
threading.Thread(target=aparelho.na_mesa, args=(Sala('ARGUS'), lambda t: None, para, 'ARGUS', C, entra), daemon=True).start()
while aparelho._SALA.get('ARGUS') is not C: time.sleep(0.02)   # (só a prova: espera o corpo sentar)
r = aparelho.pede(O1, {'faz': 'toca', 'texto': 'Ajustes'})
ok('o gesto de um OLHO vai ao cômodo DELE: ele entra na sala com o nome dele e a ordem sai com ele', r.startswith('toquei em "Ajustes"') and ENTROU == [O1] and ORDENS[-1] == (O1, {'faz': 'toca', 'nome': 'Ajustes'}) and O1 not in aparelho._ESCRITORIO, (r, ENTROU, ORDENS))
aparelho.pede(O1, {'faz': 'toca', 'texto': 'Voltar'})
ok('o mesmo olho não entra duas vezes (as mãos dele já estão na sala)', ENTROU == [O1])
ok('o gesto do próprio ARGUS (a conversa, o olho.py ARGUS) vai à cadeira dele, a 1ª câmera: o Argus não tem corpo fora das câmeras (29/12)', aparelho.pede('ARGUS', {'faz': 'toca', 'texto': 'Caixa'}).startswith('toquei') and ORDENS[-1] == (A1, {'faz': 'toca', 'nome': 'Caixa'}) and aparelho.fila('ARGUS') is aparelho._SALA[A1] and not [o for o in ORDENS if o[0] == 'ARGUS'])
aparelho.levanta(A1); time.sleep(0.2)
ok('a cadeira do Argus não se levanta: fica com ele enquanto a sala viver', aparelho._SALA.get(A1) is not None)
aparelho.levanta(O1)
while aparelho._SALA.get(O1) is not None or ORDENS[-1] != (O1, {'faz': 'fecha'}): time.sleep(0.02)   # (só a prova: espera a mão sair)
ok('o trabalho do olho acabou: as mãos dele saem e o cômodo dele fecha no celular (a ordem fecha)', ORDENS[-1] == (O1, {'faz': 'fecha'}))
r = aparelho.pede(O2, {'faz': 'confere', 'tela': 'Ajustes'}); aparelho._ESCRITORIO[O2]['tela'] = {'tela': 'inicio', 'textos': ['Início']}
ok('só a conferência abre o navegador do olho', r == 'conferi Ajustes' and FEITOS[-1][0] == O2 and O2 not in ENTROU, (r, FEITOS[-1]))
ok('o estado vai às câmeras do app no formato da regra ({OLHO: {faz}}), sem o Argus', aparelho.estado() == {O2: {'faz': 'em Início'}}, aparelho.estado())
ok('cada olho na porta dele (dois trabalhando não se derrubam)', len({aparelho._porta(q) for q in aparelho.QUEM} | {aparelho._porta(q, True) for q in aparelho.QUEM}) == 2 * len(aparelho.QUEM))

# a sessão do PC (outro processo) pelo canal: olho.py → atende_pasta → pede
d = tempfile.mkdtemp(); fim = threading.Event()
ok('sem a ponte atendendo, o olho.py diz que falta o aparelho (nunca finge)', 'não está atendendo' in olho.manda(O1, {'faz': 'olha'}, d))
threading.Thread(target=aparelho.atende_pasta, kwargs={'log': lambda t: None, 'pasta': d, 'para': fim}, daemon=True).start(); 
while not aparelho.ponte_viva(d): time.sleep(0.05)   # (só a prova: espera o canal abrir)

res = {}; del ORDENS[:]
def um(q): res[q] = olho.manda(q, {'faz': 'toca', 'texto': q}, d)
T = [threading.Thread(target=um, args=(q,)) for q in (O1, O2, O3)]; [t.start() for t in T]; [t.join() for t in T]
ok('a sessão do PC manda pelo canal e três olhos trabalham AO MESMO TEMPO, cada um no cômodo dele', res == {q: 'toquei em "%s": fiquei em ajustes' % q for q in (O1, O2, O3)}
   and sorted(ORDENS) == sorted((q, {'faz': 'toca', 'nome': q}) for q in (O1, O2, O3)), (res, ORDENS))
f = olho.manda(O1, {'faz': 'foto'}, d)
ok('a foto pelo canal volta como arquivo .jpg (para o balão) — a do cômodo de quem a pediu', isinstance(f, dict) and str(f.get('jpg', '')).endswith('.jpg') and open(f['jpg'], 'rb').read().startswith(b'\xff\xd8') and ORDENS[-1] == (O1, {'faz': 'foto'}), f)
os.remove(f['jpg'])
ok('olho desconhecido é recusado (os nomes antigos também)', 'desconhecido' in str(olho.manda('FULANO', {'faz': 'olha'}, d)) and 'desconhecido' in str(olho.manda('TRACO', {'faz': 'olha'}, d)))
ok('a pasta fica limpa (só o canal: nenhum pedido nem resposta sobrando)', not [f for f in os.listdir(d) if f != 'canal'], os.listdir(d))
para.set(); C.put(None)
while any(aparelho._SALA.get(q) is not None for q in ('ARGUS', A1, O1, O2, O3)): time.sleep(0.02)   # (só a prova: espera todos saírem)
ok('o corpo do Argus saiu: os olhos saem com ele e a entrada fecha', not aparelho._ENTRADA and aparelho.pede(O3, {'faz': 'toca', 'texto': 'x'}).startswith('sem o meu corpo'))
fim.set()
for e in list(aparelho._ESCRITORIO.values()): e['para'].set()

# a zona no lugar exato de cada foto (o print de 15/12 01:34)
from PIL import Image
import aparelhos
W = aparelhos.FAIXA[aparelhos.DONO][0]; a, b = tempfile.mktemp(suffix='.jpg'), tempfile.mktemp(suffix='.jpg')
Image.new('RGB', (400, 2000)).save(a); Image.new('RGB', (W * 3, 3000)).save(b)   # a foto de agora (mais comprida) e o retrato (3 px por px)
cx = [0, 600, W, 60]; za, zb = aovivo.zona(cx, a), aovivo.zona(cx, b)
ok('a zona na foto de agora é medida NELA (não no retrato)', abs(za['t'] - 100 * 600 * (400 / W) / 2000) < 0.01 and za['l'] == 0, za)
ok('e a do retrato, nele: as duas diferem quando as fotos diferem', abs(zb['t'] - 60.0) < 0.01 and za['t'] != zb['t'], (za, zb))
print('RESULTADO: %d/%d' % (sum(R), len(R)))
sys.exit(0 if all(R) else 1)
