"""O QUE A CASA JÁ SABE: as decisões do dono e os livros, as gírias, e o que já deu certo ou errado das outras vezes. É uma caixa da página "A FONTE · procurar" do circuito."""
import re

GIRIAS = 12                      # quantas ela traz de uma vez


def memoria(busca, robo):
    import indice
    return '\n'.join('- %s:%s — %s%s' % (x['arq'], x['linha'], re.sub(r'\s+', ' ', x['texto'])[:330], ' (%s)' % x['aviso'] if x.get('aviso') else '') for x in indice.busca(busca or '', n=4))


def girias(busca, robo):
    """as gírias e as abreviações que a casa conhece: primeiro as que estão na frase, depois outras"""
    import intelecto
    D = intelecto.girias(intelecto.lingua(busca) or 'pt'); ditas = [w for w in dict.fromkeys(re.findall(r'[^\W\d_]+', (busca or '').lower())) if w in D]
    return ' | '.join('%s = %s' % (w, D[w]) for w in (ditas + [w for w in D if w not in ditas])[:max(GIRIAS, len(ditas))])


def casos(busca, robo):
    import aprende; return aprende.para_o_cerebro(robo, busca or '', quem='dono')      # (as ferramentas são do dono: sem o carimbo dele ninguém chega aqui)
