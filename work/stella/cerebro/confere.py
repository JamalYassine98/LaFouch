# A CONFERÊNCIA DA STELLA (dono 07/12, ponto 2: "pensar e conferir antes de responder") — UM lugar só para a regra fixa "o que ela afirma
# tem de estar na fonte": usada na conversa (robos/argus/motor/pede_stella.py) e na ata da reunião (ata.py).
import re, unicodedata

VAZIAS = set('a o e é de do da dos das que em no na nos nas um uma uns umas para pra por com sem se ao aos à às ele ela isso esse essa este esta '
             'não nao sim mais muito já ja eu você voce senhor tela está esta estão tem há foi ser são sao como mas ou'.split())


def palavras(t):
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r'[a-z0-9]+', t) if len(w) > 2 and w not in VAZIAS]


def tem_fonte(diz, fonte, minimo=0.6):
    """a frase 'diz' está apoiada no texto 'fonte'? (a maior parte das palavras dela aparece lá; os números podem ser novos — contas)"""
    base = set(palavras(fonte)); p = [w for w in palavras(diz) if not w.isdigit()]
    return bool(base) and (not p or sum(w in base for w in p) / len(p) >= minimo)
