"""O ESCUDINHO, ao lado do relógio do Windows (plantao.windows · escudo · caiu · tres · vermelho · atualiza): liga o plantão, ouve a saída dele, e religa quando ele cai; na terceira queda seguida para, e quem
decide é o dono. Há uma cópia oficial só, e ela se troca sozinha, nunca por código quebrado nem no meio de um pedido. De mentira: o Windows e o Ubuntu do PC dele."""
from de_mentira import caso, fim, pasta
import importlib.machinery, importlib.util, io, json, os, shutil, time, types
import casa

T = pasta(); os.environ.update(LOCALAPPDATA=os.path.join(T, 'local'), APPDATA=os.path.join(T, 'roaming'))
DE = lambda nome: casa.stella(nome) if nome == 'casa.py' else casa.central(nome)
como = importlib.machinery.SourceFileLoader('escudinho', casa.central('stella.pyw')); I = importlib.util.module_from_spec(importlib.util.spec_from_loader('escudinho', como)); como.exec_module(I)
caso('os endereços dele são os da casa', I.CAIXA == casa.pc_central() and I.PAUSA.startswith(I.CAIXA) and I.ESTADO.startswith(I.CAIXA)); os.makedirs(I.CAIXA)


# ── LIGA, OUVE, RELIGA ──
class Processo:
    pid = 1
    def __init__(self, linhas=(), vivo=True): self.stdout, self.vivo, self.returncode = io.StringIO(''.join(l + '\n' for l in linhas)), vivo, None
    def poll(self): return None if self.vivo else 0
    def terminate(self): self.vivo = False
    def wait(self, *a): self.vivo = False; self.returncode = 1; return 1
LIGOU, VIU = [], []; I.wsl = lambda comando, **k: LIGOU.append((comando, k.get('stdout'))) or Processo(); I.Junto = lambda: types.SimpleNamespace(poe=lambda p: None)
I.threading = types.SimpleNamespace(Thread=lambda target, args=(), daemon=None: types.SimpleNamespace(start=lambda: None))      # (quem ouve a saída, aqui, é o caso: pl.ouve)
base = {'vivo': time.time(), 'etapa': 'esperando pedidos', 'desde': time.time(), 'online': True, 'atualizado': True, 'commit': 'abc', 'fazendo': None}
ESTADO = lambda **k: 'ESTADO ' + json.dumps(dict(base, **k)); TRABALHA = {'etapa': 'conferindo o app', 'fazendo': {'setor': 'app', 'pedido': 'x', 'desde': time.time() - 180}}
pl = I.Plantao(); pl.mudou = lambda: VIU.append(pl.estado()); caso('antes de ele dizer alguma coisa: ligando', pl.estado() == ('amarela', 'ligando…')); pl.liga(tirar_outros=True)
caso('ele liga o plantão, e a saída vem para ele e para o registro', 'central/plantao.py' in LIGOU[0][0] and 'tee -a' in LIGOU[0][0] and LIGOU[0][1] is not None, LIGOU); caso('o que já estava ligado de outro jeito sai antes', 'pkill -f' in LIGOU[0][0])
pl.proc.stdout = io.StringIO('uma linha qualquer\n' + ESTADO(**TRABALHA) + '\n' + ESTADO() + '\n'); pl.ouve(pl.proc); caso('a cada estado que o plantão diz, o ícone muda: amarelo trabalhando, verde esperando', [c for c, _ in VIU][:2] == ['amarela', 'verde'] and '3 min' in VIU[0][1], VIU); caso('a saída acabou: religa na hora', len(LIGOU) == 2)
pl.proc.stdout = io.StringIO('RELIGAR pedido pelo dono (Central)\n'); pl.ouve(pl.proc); caso('a Central mandou religar: religa, e diz que foi ele quem pediu', len(LIGOU) == 3 and 'pedido do dono' in pl.motivo, pl.motivo)
for _ in range(3): pl.ouve(pl.proc)
caso('caiu três vezes seguidas, sem chegar a esperar: para, fica vermelho, e diz ao dono que religue', len(LIGOU) == 5 and pl.estado()[0] == 'vermelha' and 'religue pelo menu' in pl.estado()[1], (len(LIGOU), pl.estado())); pl.religa('religado a pedido do dono (menu)'); caso('o menu religa, e a conta recomeça', len(LIGOU) == 6 and pl.quedas == 0)
velho, n = pl.proc, len(LIGOU); pl.proc = Processo(); pl.ouve(velho); caso('a saída do plantão que ele mesmo tirou não religa outra vez', len(LIGOU) == n); pl.para(); pl.ouve(pl.proc); caso('desligado pelo dono: não religa', len(LIGOU) == n); pl.fim = False

# ── OS SEIS, o resumo e o desenho ──
def diz(**k): pl.proc, pl.motivo, pl.ultimo = Processo(), '', dict(base, **k); return I.robos(pl)
R = diz(); caso('os seis, na ordem do símbolo; e o que não tem corpo no PC está apagado', [r[0] for r in R] == ['Semp', 'Titan', 'Elia', 'Lulinet', 'Laulinet', 'Argus'] and {r[1:] for r in R if r[0] not in ('Elia', 'Argus')} == {('apagado', 'ainda não nasceu')} and R[2][1] == 'verde' and R[5][1] == 'verde', R); caso('tudo em ordem', I.resumo(R) == 'Stella no PC · tudo em ordem')
caso('sem internet: amarelo, e diz', diz(online=False)[5][1] == 'amarela' and 'sem internet' in diz(online=False)[5][2]); I.S.grava(I.PAUSA, {'desde': time.time(), 'ate': None}); r = diz()[5][1:], I.rotulo_pausa(); os.remove(I.PAUSA); caso('pausado: amarelo, e o menu oferece continuar', r == (('amarela', 'pausado'), 'Continuar') and I.rotulo_pausa() == 'Pausar', r)
open(I.PAUSA, 'w').write('{estragado'); caso('a pausa que não se lê conta como pausado: nunca finge que está tudo bem', I.rotulo_pausa() == 'Continuar'); os.remove(I.PAUSA); pl.proc, pl.motivo = None, 'caiu'; caso('parado: o resumo diz quem', 'Argus' in I.resumo(I.robos(pl)) and I.robos(pl)[5][1] == 'vermelha', I.resumo(I.robos(pl)))
try: import PIL
except ImportError: PIL = None
if PIL:
    ponto = lambda cores, x, y: I.desenha(cores).convert('RGBA').getpixel((x, y))[:3]; mal, bem = ['apagado'] * 5 + ['vermelha'], ['apagado'] * 5 + ['verde']; circulo, raio, cruz = (32 + int(64 * 5.8 / 24), 32), (32, 32 + int(64 * 9.8 / 24)), (32, 32 - int(64 * 2 / 24))
    caso('alguém parado: o círculo fica vermelho; senão, na cor da luz', ponto(mal, *circulo)[0] > 200 > 120 > ponto(mal, *circulo)[1] and ponto(bem, *circulo) == I.LUZ[:3]); caso('o raio de baixo é o do Argus, e a cruz é sempre branca', ponto(bem, *raio)[1] > 150 > 120 > ponto(bem, *raio)[0] and ponto(bem, *cruz) == ponto(mal, *cruz) == (255, 255, 255))
exe = os.path.join(T, 'La Fouch.exe'); open(exe, 'w').close(); ABRIU = []; caso('um clique abre o app na Central; sem o app, ele diz que não achou', I.abrir_central([exe], ABRIU.append) and ABRIU == [[exe, '--abrir=central-stella']] and not I.abrir_central([exe + '.nao'], ABRIU.append), ABRIU)

# ── A CÓPIA OFICIAL, e como ela se troca ──
inicia = os.path.join(T, 'roaming', 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup'); os.makedirs(inicia); open(os.path.join(inicia, 'Argus.pyw'), 'w').close(); os.makedirs(I.CASA_ANTIGA); open(os.path.join(I.CASA_ANTIGA, 'icone.pyw'), 'w').close(); abriu = []
caso('a cópia de outra pasta não liga nada; e anota onde estava', not I.oficial() and I.recusa_se_copia(abriu.append) is True and not abriu and casa.central() in open(os.path.join(I.CASA, 'recusas.txt'), encoding='utf-8').read()); I.instalar()
caso('instalar: as três peças vão juntas, e ele liga com o Windows, um só', all(os.path.exists(os.path.join(I.CASA, n)) for n in I.PECAS) and os.listdir(inicia) == ['Stella.pyw'] and '"Stella", "stella.pyw"' in open(os.path.join(inicia, 'Stella.pyw'), encoding='utf-8').read(), os.listdir(inicia)); caso('a casa antiga vai inteira para dentro da nova: nada é apagado', not os.path.exists(I.CASA_ANTIGA) and os.path.exists(os.path.join(I.CASA, 'aposentado-Argus', 'icone.pyw')))
I.recusa_se_copia(abriu.append); caso('instalada, a cópia abre a oficial', abriu == [os.path.join(I.CASA, 'stella.pyw')]); I.__file__ = abriu[0]; caso('e a oficial não se recusa', I.oficial() and not I.recusa_se_copia(abriu.append) and len(abriu) == 1)
main = {n: open(DE(n), 'rb').read() for n in I.PECAS}; le = lambda D: I.novidades(lambda n: D.get(n)); caso('em dia: nada a trocar', le(main) == {}); main['saude.py'] += b'\n# de hoje\n'; caso('mudou no projeto: troca só a peça que mudou', list(le(main)) == ['saude.py'])
caso('código quebrado nunca entra; e, faltando uma peça, nenhuma entra', le(dict(main, **{'stella.pyw': b'def x(:\n'})) == {} and le(dict(main, **{'casa.py': None})) == {}); REABRIU = []; troca = lambda: I.atualiza_se_preciso(pl, lambda n: main.get(n), lambda: REABRIU.append(1))
pl.ultimo = dict(base, **TRABALHA); no_meio = troca(); pl.ultimo = dict(base); caso('no meio de um pedido, espera; esperando, troca e se reabre', not no_meio and troca() and REABRIU == [1] and open(os.path.join(I.CASA, 'saude.py'), 'rb').read() == main['saude.py'] and le(main) == {}, (no_meio, REABRIU)); fim()
