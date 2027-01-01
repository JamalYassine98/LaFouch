"""MONTAR COM FRASES PRONTAS: a reserva, quando ninguém tem a vontade para responder (a Lulinet com o cliente, ou o Intelecto que não deu conta de pensar). A memória entrega a situação e as
respostas dela, e ele escreve a fala com isso, pelo livro "montar frase".

    ◇ as palavras servem? não: a fala SOBE · ◇ a fala promete o que não rodou? sobe também: aqui nada é feito, só se fala (dono 21/12)"""
import functools
from . import escrever, livros, modelo, o_que_leu, ouvir
from .porta import lingua

PECAS = 3                       # quantas respostas da situação vão à mesa


@functools.lru_cache(maxsize=256)
def _monta(frase, situacao, pecas, mais, ficha, fio, porta, quem, entendeu):
    livro, forma = livros.aula('montar-frase')
    pagina = ouvir.na_mesa(ficha) + ouvir.a_conversa(frase, fio, quem) + ('\n\nO QUE VOCÊ ENTENDEU DA ÚLTIMA FALA (na leitura): %s' % entendeu if entendeu else '') + '\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (situacao, ' | '.join(pecas))
    pagina += ''.join('\n[%d] situação: saber-da-memoria-sobre-%s\n    respostas: %s' % (i + 2, n, ' | '.join(P)) for i, (n, P) in enumerate(mais))
    lg = {'es': 'espanhol', 'pt': 'português'}.get(lingua(frase, fio))
    if lg: pagina += '\n\nLÍNGUA DA PESSOA: %s — a fala inteira sai em %s.' % (lg, lg)
    g, seg, _, _ = modelo.usa(porta, prazo=modelo.da_conversa())(livro, pagina, forma, 1100, ve=escrever.ao_escrever('Memória', r'"serve"\s*:\s*"não"'))
    o_que_leu.guarda('montar', frase, g, {'situacao': situacao, 'pecas': list(pecas), 'saber': [[n, list(P)] for n, P in mais]}, ficha, quem, fio); return g, seg


def monta(frase, situacao, respostas, mais=(), quem_responde='', porta=modelo.PORTA, fio=(), *, quem):
    """→ (a fala, 'resposta' ou 'pergunta') · False: SOBE, nada na mesa responde · None: o Intelecto não está ligado, ou não respondeu a tempo. mais = [(a ferramenta, [o que ela trouxe])]"""
    pecas = tuple(str(r).strip() for r in respostas if str(r).strip())[:PECAS]
    if not pecas or not modelo.vivo(porta, prazo=2): return None
    try: g, seg = _monta(frase or '', situacao, pecas, tuple((str(n), tuple(str(p) for p in P)) for n, P in mais), str(quem_responde or ''), tuple(tuple(x) for x in fio), porta, quem, ouvir.entendeu(frase))
    except Exception as e: ouvir.conta_a_montagem(' · não montou (%s: %s)' % (type(e).__name__, str(e)[:80])); return None
    fala, promete = str(g.get('fala') or '').strip(), str(g.get('promete') or '').strip()
    if g.get('serve') == 'não' or g.get('tipo') == 'subir' or not fala: ouvir.conta_a_montagem(' · montar: SUBIR em %.1f s ("%s")' % (seg, str(g.get('interpretacao', g))[:80])); return False
    if promete and promete.lower() != 'nada': ouvir.conta_a_montagem(' · montar: a fala prometia "%s" sem nada rodar — SUBIR em %.1f s' % (promete[:60], seg)); return False
    tipo = 'pergunta' if '?' in fala else 'resposta'
    ouvir.conta_a_montagem(' · montou (%s%s%s) em %.1f s' % (tipo, ', com a ficha de quem responde' if quem_responde else '', ', com o que veio de %s' % ', '.join(n for n, _ in mais) if mais else '', seg)); return fala, tipo
