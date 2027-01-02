"""O ARQUIVO QUE VAI NA CONVERSA (saida.arquivo · saida.nuvem): a fala diz ARQUIVO{o caminho}, a marca sai dela, e ele sobe à nuvem. Só entra o que está na pasta da sessão que o fez, ou a foto que um olho tirou;
e nunca um programa. De mentira: a nuvem. Quem converte é o ffmpeg de verdade, se ele está nesta máquina."""
from de_mentira import caso, fim, nuvem_do_app, pasta
import json, os, subprocess, zlib, struct
import canal, resposta_da_cabeca as resposta, saida

APP, CX, LOG, T = nuvem_do_app(), pasta(), [], pasta(); resposta.SESSOES, canal.PASTA = os.path.join(T, 'sessoes'), os.path.join(T, 'olhos')
CONVERTEU = []; de_verdade = saida._converte; saida._converte = lambda arq, pronto, tipo, teto, ff: CONVERTEU.append(tipo) or open(pronto, 'wb').write(b'x' * 10); saida._duracao = lambda *a: 65
def poe(*caminho): f = os.path.join(T, *caminho); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(b'x'); return f
N = [0]
def manda(caminho, fala='Aqui está o que pediu. ARQUIVO{%s}'):
    """→ (a fala, o arquivo como o app o recebe, o nome do pedido)"""
    N[0] += 1; LOG.clear(); return (*saida.arquivo(fala % caminho, 'p%d' % N[0], CX, LOG.append), 'p%d' % N[0])


caso('a fala sem arquivo vai como está', saida.arquivo('Nada a mandar, senhor.', 'p0', CX) == ('Nada a mandar, senhor.', None))
foto = poe('olhos', 'argus-1.jpg'); fala, A, pid = manda(foto)
caso('a foto que um olho tirou vai, e a marca sai da fala', fala == 'Aqui está o que pediu.' and A == {'cam': 'stellaFotos/r-%s.jpg' % pid, 'tipo': 'imagem', 'nome': 'argus-1.jpg', 'tam': 10, 'seg': 0}, (fala, A))
caso('ele sobe ao lugar das fotos da conversa, com o tipo dele', APP.subiu[-1][1].endswith('name=stellaFotos/r-%s.jpg' % pid) and APP.subiu[-1][2] == {'Content-Type': 'image/jpeg'} and APP.subiu[-1][3] == b'x' * 10, APP.subiu[-1:])
n = len(APP.subiu); saida.arquivo('ARQUIVO{%s}' % foto, pid, CX); caso('o mesmo pedido, de novo: o que já subiu não sobe outra vez', len(APP.subiu) == n)
caso('só o arquivo, sem palavras: ele diz que está ali', manda(foto, 'ARQUIVO{%s}')[0] == 'Aqui está, senhor.')
for o_que, caminho, tipo in (('o desenho', 'a.png', 'imagem'), ('o vídeo', 'v.mov', 'video'), ('a planilha', 'conta.xlsx', 'doc')): f = poe('sessoes', 'argus', caminho); _, A, _ = manda(f); caso('%s na pasta da sessão vai' % o_que, A and A['tipo'] == tipo and (A['seg'] == 65) == (tipo == 'video'), (A, LOG))
os.makedirs(os.path.join(T, 'sessoes', 'conversas')); json.dump({'lugar': 'stella'}, open(os.path.join(T, 'sessoes', 'conversas', 'p%d.json' % (N[0] + 1)), 'w')); poe('sessoes', 'stella', 'dela.pdf'); _, A, _ = manda('dela.pdf'); caso('e pelo nome só, na vaga em que o pedido foi feito', A and A['nome'] == 'dela.pdf', (A, LOG))
atalho = os.path.join(T, 'olhos', 'atalho.jpg'); os.symlink(poe('fora', 'b.jpg'), atalho)
for o_que, caminho in (('um documento na gaveta das fotos', poe('olhos', 'a.txt')), ('uma imagem de outro lugar', poe('fora', 'a.jpg')), ('um atalho que leva para fora', atalho), ('um programa', poe('sessoes', 'argus', 'x.py')), ('o que não existe', os.path.join(T, 'olhos', 'nada.jpg')), ('o caminho que sobe de pasta', '../conversas/p1.json')):
    n = len(APP.subiu); fala, A, _ = manda(caminho); caso('%s não vai, e ele diz que não conseguiu' % o_que, A is None and fala.endswith('(Não consegui mandar o arquivo, senhor.)') and 'ARQUIVO' not in fala and len(APP.subiu) == n, (fala, A))
saida._converte = lambda arq, pronto, tipo, teto, ff: open(pronto, 'wb').write(b'x' * (teto + 1)); fala, A, _ = manda(foto); caso('grande demais para a conversa: não sobe', A is None and any('tamanho' in x for x in LOG), LOG)

# COM O FFMPEG DE VERDADE: a foto vira um JPEG de até 1.600 px
import ffmpeg; ff = ffmpeg.ffmpeg()
def png(l, a): bloco = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d)); return b'\x89PNG\r\n\x1a\n' + bloco(b'IHDR', struct.pack('>IIBBBBB', l, a, 8, 2, 0, 0, 0)) + bloco(b'IDAT', zlib.compress(b''.join(b'\0' + b'\x80\x40\x20' * l for _ in range(a)))) + bloco(b'IEND', b'')
def ha(): 
    try: return subprocess.run([ff, '-version'], capture_output=True).returncode == 0
    except OSError: return False
if ha():
    saida._converte = de_verdade; grande = poe('sessoes', 'argus', 'grande.png'); open(grande, 'wb').write(png(2400, 1200)); _, A, pid = manda(grande); dados = APP.subiu[-1][3]; medida = subprocess.run([ff, '-i', os.path.join(CX, 'fotos-chat', 'r-%s.jpg' % pid)], capture_output=True, text=True).stderr
    caso('a foto grande vira um JPEG de 1.600 px', A and dados[:3] == b'\xff\xd8\xff' and '1600x800' in medida, (A, LOG))
fim()
