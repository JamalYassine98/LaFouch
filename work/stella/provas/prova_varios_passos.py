# PROVA · B2 — VÁRIOS PASSOS NUM PEDIDO (dono 08/12; work/esbocos/cerebro-final). As mãos são de mentira (um app de 4 telas), o código
# confere cada passo; o "Feito" só sai quando tudo deu. Quem os cumpre na conversa é a ferramenta das mãos (prova_ferramentas).
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path[:0] = [os.path.join(R, 'central'), os.path.join(R)]
import casa, aparelho
ok_ = tot = 0
def ok(n, c, d=''):
    global ok_, tot
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, ('· %s' % d) if d and not c else '')
APP = {'Início': ['Vender', 'Peças', 'Dinheiro', 'Ajustes'], 'Dinheiro': ['Despesas', 'Câmbio'], 'Despesas': ['Nova despesa'], 'Câmbio': ['Registrar troca']}
def mentira():
    E = {'tela': 'Início'}
    def faz(a):   # o que o aparelho de verdade devolve (aparelho.faz/vai), num app de mentira
        if a.get('faz') == 'vai':
            t = a.get('tela')
            if t not in APP: return 'não conheço o caminho para "%s"' % t
            E['tela'] = t; return 'cheguei em %s: Dinheiro → %s' % (t, t)
        alvo = a.get('texto')
        if alvo in APP.get(E['tela'], []):
            antes = E['tela']; E['tela'] = alvo if alvo in APP else E['tela']
            return 'toquei em "%s": %s' % (alvo, ('fui de %s para %s' % (antes, E['tela'])) if E['tela'] != antes else 'fiquei em %s' % antes)
        return 'não achei "%s" na minha tela (%s)' % (alvo, E['tela'])
    return faz, E
faz, E = mentira()
t, tudo, F = aparelho.executa([{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}], faz)
ok('dois passos (ir a Despesas e tocar Nova despesa): os dois feitos e conferidos → "Feito"', tudo and t.startswith('Feito') and len(F) == 2, t)
faz, E = mentira()
t, tudo, F = aparelho.executa([{'faz': 'vai', 'tela': 'Câmbio'}, {'faz': 'toca', 'texto': 'Nova despesa'}, {'faz': 'toca', 'texto': 'Registrar troca'}], faz)
ok('o 2º passo não deu: PARA ali, não faz o 3º e diz onde parou (nunca "Feito")', not tudo and len(F) == 2 and 'Não consegui' in t and 'Feito' not in t and 'Nova despesa' in t, (t, F))
faz, E = mentira()
t, tudo, F = aparelho.executa([{'faz': 'vai', 'tela': 'Estoque'}], faz)
ok('o caminho que ele não conhece: "Não consegui", não "Feito: não conheço…" (o defeito de antes)', not tudo and t.startswith('Não consegui') and 'Feito' not in t, t)
ok('o "vai" que andou mas não chegou não conta como feito', not aparelho.deu('fiz o caminho de Despesas (Dinheiro → Despesas), mas a tela diz "Câmbio"') and not aparelho.deu('parei: tocar em "X" não mudou a tela'))
ok('o toque que abriu uma janela (a tela não muda) conta como feito', aparelho.deu('toquei em "Registrar troca": fiquei em fx'))
faz, E = mentira()
t, tudo, F = aparelho.executa([{'faz': 'toca', 'texto': 'Dinheiro'}] * 6, faz)
ok('no máximo %d passos por pedido' % aparelho.MAX_PASSOS, len(F) <= aparelho.MAX_PASSOS, len(F))
ok('sem gestos: nada a dizer, nada feito', aparelho.executa([], faz)[:2] == ('', False))
ok('"não fui à sua tela" não conta como feito', not aparelho.deu('não fui à sua tela: o senhor não tocou em "Pode"'))
# 14/12: tocar num NOME DE TELA que não está à vista = ir até ela (aparelho._e_tela, as duas mãos)
sys.path.insert(0, os.path.join(R, 'cerebro', 'maos')); import aparelho
ok('"Ajustes" é uma tela que o mapa conhece; "Salvar" não', aparelho._e_tela('Ajustes') and not aparelho._e_tela('Salvar'))
class SalaM:
    _n = 0; inicio = 0
    def __init__(s): s.R = {}; s.vistas = []
    def manda(s, n, o): s.vistas.append(o); s.R[n] = {'ok': False, 'erro': 'não achei'} if o.get('faz') == 'toca' and o.get('nome') == 'Ajustes' and len(s.vistas) == 1 else {'ok': True, 'tela': 'ajustes'}
    def resposta(s, n): return s.R.get(n)
    def vez(s): return 0
    def espera(s, v): return 'a prova não espera'   # (a resposta já está lá: manda a grava)
S_ = SalaM(); t_ = aparelho.no_comodo(S_, {'faz': 'toca', 'texto': 'Ajustes'})
ok('no cômodo: o toque em "Ajustes" fora da vista anda o caminho até a tela', t_.startswith('cheguei em') and len(S_.vistas) > 1, (t_, S_.vistas))
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
