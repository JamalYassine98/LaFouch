"""OS DESENHOS-CHAVE dela levantando (dono 22/12): a fisica (fisica.Levantar) diz onde a cadeira e ela estao; aqui sai a base de cada pintura, no nosso quarto, na camera do video.
python3 chaves.py bases   grava desenhos/cenarios/chave-*.png"""
import sys; sys.argv, A_ = ['x'], sys.argv
import cv2, numpy as np, cadeira as c, fisica as fis
L = fis.Levantar(.27, .17); f32 = np.float32
def janela(R): return cv2.warpAffine(R.clip(0, 255).astype(np.uint8), f32([[1.5 / .836, 0, -499.7 * 1.5 / .836], [0, 1.5 / .8346, -299.9 * 1.5 / .8346]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def ela_na_cadeira(i, d, lapis=True):   # ela sentada vai junto com a cadeira: o mesmo desenho, levado o mesmo tanto
    T, oc = c.sala(d, lapis); q = c.leva(c.desenha('L', i), c.mapa); q = cv2.warpAffine(q, f32(c.onde_cadeira(d)), (c.W, c.H)); c.LUZ.R, c.LUZ.oc = T, oc * 0; P = c.PISA[i]; return c.LUZ.poe(q, c.m.plano(c.m.chao(*P)), P[1])
if __name__ == '__main__' and A_[1:] == ['bases']:
    D = c.D / 'cenarios'
    for n, R in (('chave-0-sentada', ela_na_cadeira(64, 0)), ('chave-1-base', ela_na_cadeira(64, L.em(1.2))), ('chave-sala-senta', c.sala(L.em(1.2), True)[0]), ('chave-sala-pe', c.sala(L.em(3.), True)[0]), ('chave-pe-costas', c.quadro(236))): cv2.imwrite(str(D / (n + '.png')), janela(R)); print(n)
