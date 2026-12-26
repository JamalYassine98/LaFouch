# A FOTO DO OLHO CHEGA À CONVERSA (dono 26/12 02:27 "Pode fazer, aprovado": a foto do `olho.py foto` mora na gaveta das fotos dos olhos, e o
# envio só aceitava a pasta da sessão). Prova o que arquivo_da_fala deixa passar, sem nuvem e sem ffmpeg (os dois trocados aqui).
#   python3 work/stella/provas/prova_entrega_olho.py
import io, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import casa
sys.path[:0] = [casa.central(), casa.maos()]
import ponte_stella as P, aparelho, trabalho

T = tempfile.mkdtemp()
trabalho.SESSOES = os.path.join(T, 'sessoes'); aparelho.OLHOS_PEDIDOS = os.path.join(T, 'olhos')
P.subprocess.run = lambda a, **k: open(a[-1], 'wb').write(b'jpg')
P.urllib.request.urlopen = lambda *a, **k: io.BytesIO(b'')
P.cracha = lambda *a: 'sem-cracha'


def poe(*caminho):
    arq = os.path.join(T, *caminho); os.makedirs(os.path.dirname(arq), exist_ok=True); open(arq, 'wb').write(b'x'); return arq


CASOS = [('a foto do olho, na gaveta das fotos', poe('olhos', 'argus-1.jpg'), True),
         ('a imagem na pasta da sessão', poe('sessoes', 'argus', 'a.jpg'), True),
         ('um documento na gaveta das fotos', poe('olhos', 'a.txt'), False),
         ('uma imagem fora das duas', poe('fora', 'a.jpg'), False),
         ('o atalho da gaveta para fora', os.path.join(T, 'olhos', 'atalho.jpg'), False)]
os.symlink(poe('fora', 'b.jpg'), CASOS[-1][1])

certas = 0
for i, (nome, arq, passa) in enumerate(CASOS):
    fala, A = P.arquivo_da_fala('Aqui. ARQUIVO{%s}' % arq, 'p%d' % i, os.path.join(T, 'cx'), 'ffmpeg', lambda *a: None)
    certo = bool(A) == passa; certas += certo
    print('%s  %s' % ('ok ' if certo else 'ERRO', nome))
print('%d de %d' % (certas, len(CASOS))); sys.exit(0 if certas == len(CASOS) else 1)
