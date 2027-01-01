"""☗ O CORPO: UM GESTO, do pedido ao resultado. É o caminho único de todas as mãos: a ferramenta, a conversa, e a sessão da cabeça, que é outro processo (olho.py) e chega pelo canal.

    ◇ é para conferir telas? → O NAVEGADOR DO PC (confere_tela) · não: A ORDEM VAI AO CELULAR do dono (no_celular)
    → o que aconteceu, em palavras; o que o corpo viu (a tela, a foto), como veio

Não há corpo agora? Ele diz na hora, sem ficar esperando. É a página "O CORPO" do circuito."""
import os, queue, re

GESTOS = {'olha': None, 'vai': 'tela', 'toca': 'texto', 'foto': None, 'vem': None, 'sai': None, 've_dono': None, 'fecha': None}      # os do celular, e o alvo de cada um
MAX_PASSOS = 4
NAO_DEU = re.compile(r'^(parei|n[ãa]o conhe[çc]o|n[ãa]o entendi|n[ãa]o fui|n[ãa]o sa[íi]|o toque em|achei .* mas o toque falhou|fiz o caminho de .* mas a tela diz)|recus|n[ãa]o achei', re.I)


def pede(quem, gesto, log=None):
    """UM gesto com as mãos de quem → o que aconteceu. quem = 'ARGUS', ou a câmera de um olho"""
    import canal, confere_tela, no_celular
    if not canal.ATENDE and canal.atendem(): return canal.manda(quem, gesto)      # a ponte é outro processo: é nela que o corpo mora
    conferir = (gesto or {}).get('faz') == 'confere'; f = (confere_tela if conferir else no_celular).fila(quem, log)
    if f is None: return 'o aparelho de %s não abriu agora' % quem if conferir else 'sem o meu corpo agora: o app ainda não entrou na sala'
    volta = queue.Queue(); f.put((gesto, volta)); return volta.get()      # o corpo sempre responde: o que fez, o erro, ou que ele saiu


def deu(resultado):
    """◇ este passo deu? pelo que aconteceu. Uma ida, só quando chegou"""
    r = str(resultado or '').strip(); return bool(r) and not NAO_DEU.search(r) and not r.lower().startswith('fiz o caminho')


def executa(passos, faz_um):
    """VÁRIOS PASSOS, um de cada vez, cada um conferido: no primeiro que não deu, para, e diz onde → (o que dizer ao dono, deu tudo?, [(o passo, o que aconteceu)])"""
    passos, feitos = list(passos or []), []; contou = lambda F: '; '.join(str(r) for _, r in F)
    for g in passos[:MAX_PASSOS]:
        r = faz_um(g); feitos.append((g, r))
        if not deu(r): return 'Não consegui tudo, senhor: %s%s.' % (r, ' (antes: %s)' % contou(feitos[:-1]) if feitos[:-1] else ''), False, feitos
    if len(passos) > MAX_PASSOS: return 'Fiz os %d primeiros passos, senhor (mais que isso, peço de novo): %s.' % (MAX_PASSOS, contou(feitos)), False, feitos
    return 'Feito: %s.' % contou(feitos) if feitos else '', bool(feitos), feitos


def guarda_foto(r, arq):
    """a foto que o corpo tirou, posta num arquivo → o caminho; None = não veio foto"""
    if not (isinstance(r, dict) and isinstance(r.get('jpg'), bytes)): return None
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    with open(arq, 'wb') as f: f.write(r['jpg'])
    return arq
