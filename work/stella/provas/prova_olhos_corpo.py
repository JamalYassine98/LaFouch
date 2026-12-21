# PROVA · UM CORPO SÓ (dono 21/12 18:41: o do celular; antes, 15/12, um aparelho por olho). A conferência ainda no navegador do olho. Sem navegador: o aparelho de mentira no
# lugar do de verdade (a linha de trabalho _escritorio) — confere o caminho único das mãos (pede), a pasta de pedidos da sessão do PC
# (olho.py → atende_pasta), o estado que vai às câmeras do app, as mãos da conversa só com o dono olhando, e a zona de cada foto.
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
ok('sem o corpo na sala, o gesto diz que falta o corpo (nunca abre outro aparelho)', aparelho.pede('OBRA', {'faz': 'toca', 'texto': 'Ajustes'}).startswith('sem o meu corpo') and not FEITOS)
C = queue.Queue(); aparelho._SALA['ARGUS'] = C
def corpo():   # o corpo de mentira: a mão do vigia (na_mesa) responde cada gesto
    while True:
        x = C.get()
        if x is None: break
        o, volta = x; FEITOS.append(('CORPO', o)); volta.put({'jpg': b'\xff\xd8foto'} if o.get('faz') == 'foto' else 'toquei em "%s": fiquei em ajustes' % o.get('texto'))
threading.Thread(target=corpo, daemon=True).start()
r = aparelho.pede('OBRA', {'faz': 'toca', 'texto': 'Ajustes'})
ok('o gesto de um OLHO vai ao corpo do Argus (um corpo só)', r.startswith('toquei em "Ajustes"') and FEITOS[-1][0] == 'CORPO' and 'OBRA' not in aparelho._ESCRITORIO, r)
ok('a conversa pega as mãos do corpo', aparelho.fila('ARGUS') is C)
r = aparelho.pede('RETRATOS', {'faz': 'confere', 'tela': 'Ajustes'}); aparelho._ESCRITORIO['RETRATOS']['tela'] = {'tela': 'inicio', 'textos': ['Início']}
ok('só a conferência abre o navegador do olho', r == 'conferi Ajustes' and FEITOS[-1][0] == 'RETRATOS', (r, FEITOS[-1]))
ok('o estado vai às câmeras do app no formato da regra ({OLHO: {faz}}), sem o Argus', aparelho.estado() == {'RETRATOS': {'faz': 'em Início'}}, aparelho.estado())
ok('cada olho na porta dele (dois trabalhando não se derrubam)', len({aparelho._porta(q) for q in aparelho.QUEM} | {aparelho._porta(q, True) for q in aparelho.QUEM}) == 2 * len(aparelho.QUEM))

# a sessão do PC (outro processo) pela pasta: olho.py → atende_pasta → pede
d = tempfile.mkdtemp(); para = threading.Event()
ok('sem a ponte atendendo, o olho.py diz que falta o aparelho (nunca finge)', 'não está atendendo' in olho.manda('OBRA', {'faz': 'olha'}, d))
threading.Thread(target=aparelho.atende_pasta, kwargs={'log': lambda t: None, 'pasta': d, 'para': para}, daemon=True).start(); 
while not aparelho.ponte_viva(d): time.sleep(0.05)   # (só a prova: espera o canal abrir)

res = {}
def um(q): res[q] = olho.manda(q, {'faz': 'toca', 'texto': q}, d)
T = [threading.Thread(target=um, args=(q,)) for q in ('OBRA', 'VITRINE', 'TRACO')]; [t.start() for t in T]; [t.join() for t in T]
ok('a sessão do PC manda pelo canal e os gestos dos olhos vão todos ao MESMO corpo', res == {q: 'toquei em "%s": fiquei em ajustes' % q for q in ('OBRA', 'VITRINE', 'TRACO')}, res)
f = olho.manda('ARGUS', {'faz': 'foto'}, d)
ok('a foto pelo canal volta como arquivo .jpg (para o balão)', isinstance(f, dict) and str(f.get('jpg', '')).endswith('.jpg') and open(f['jpg'], 'rb').read().startswith(b'\xff\xd8'), f)
os.remove(f['jpg'])
ok('olho desconhecido é recusado', 'desconhecido' in str(olho.manda('FULANO', {'faz': 'olha'}, d)))
ok('a pasta fica limpa (só o canal: nenhum pedido nem resposta sobrando)', not [f for f in os.listdir(d) if f != 'canal'], os.listdir(d))
C.put(None); para.set()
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
