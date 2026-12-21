# PROVA · B2 — VÁRIOS PASSOS NUM PEDIDO (dono 08/12; work/esbocos/cerebro-final). As mãos são de mentira (um app de 4 telas), o código
# confere cada passo; o "Feito" só sai quando tudo deu. LIGADO na conversa 09/12 (nota do cérebro 19/19 no PC): a parte de baixo prova o caminho inteiro.
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path[:0] = [os.path.join(R, 'central'), os.path.join(R)]
import vigia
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
t, tudo, F = vigia.executa([{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}], faz)
ok('dois passos (ir a Despesas e tocar Nova despesa): os dois feitos e conferidos → "Feito"', tudo and t.startswith('Feito') and len(F) == 2, t)
faz, E = mentira()
t, tudo, F = vigia.executa([{'faz': 'vai', 'tela': 'Câmbio'}, {'faz': 'toca', 'texto': 'Nova despesa'}, {'faz': 'toca', 'texto': 'Registrar troca'}], faz)
ok('o 2º passo não deu: PARA ali, não faz o 3º e diz onde parou (nunca "Feito")', not tudo and len(F) == 2 and 'Não consegui' in t and 'Feito' not in t and 'Nova despesa' in t, (t, F))
faz, E = mentira()
t, tudo, F = vigia.executa([{'faz': 'vai', 'tela': 'Estoque'}], faz)
ok('o caminho que ele não conhece: "Não consegui", não "Feito: não conheço…" (o defeito de antes)', not tudo and t.startswith('Não consegui') and 'Feito' not in t, t)
ok('o "vai" que andou mas não chegou não conta como feito', not vigia.deu('fiz o caminho de Despesas (Dinheiro → Despesas), mas a tela diz "Câmbio"') and not vigia.deu('parei: tocar em "X" não mudou a tela'))
ok('o toque que abriu uma janela (a tela não muda) conta como feito', vigia.deu('toquei em "Registrar troca": fiquei em fx'))
faz, E = mentira()
t, tudo, F = vigia.executa([{'faz': 'toca', 'texto': 'Dinheiro'}] * 6, faz)
ok('no máximo %d passos por pedido' % vigia.MAX_PASSOS, len(F) <= vigia.MAX_PASSOS, len(F))
ok('sem gestos: nada a dizer, nada feito', vigia.executa([], faz)[:2] == ('', False))
# LIGADO (09/12): o cérebro pede "acoes" → a conversa devolve a lista → o atende faz um por vez pelas mãos e conta o que deu
import tempfile, threading, queue
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); sys.path.insert(0, os.path.join(R, 'cerebro'))
import pede_stella as PS, escada
from fonte import ferramentas
_s = escada.soma
def conv(j, msg='Argus, abre Despesas e toca em Nova despesa'):
    escada.soma = lambda q, **k: {'resposta': j, 'degrau': 'Groq', 'caminho': ['groq'], 'gasto': {}}
    return PS.conversa(msg, 'Início', APP['Início'], [], lugar='reuniao')
r = conv({'resposta': 'Abrindo Despesas e tocando em Nova despesa.', 'certeza': 0.9, 'acoes': [{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}, {'faz': 'apaga', 'x': 1}]})
ok('a conversa devolve os passos válidos em ordem (o gesto fora do vocabulário sai)', r['acoes'] == [{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}] and r['acao'] is None, r)
r = conv({'resposta': 'Abrindo Despesas.', 'certeza': 0.9, 'acoes': [{'faz': 'vai', 'tela': 'Despesas'}]})
ok('um passo só na lista = o "acao" de sempre', r['acao'] == {'faz': 'vai', 'tela': 'Despesas'} and r['acoes'] is None, r)
ok('a pergunta ensina o "acoes" (até 4, em ordem)', '"acoes"' in open(PS.__file__, encoding='utf-8').read())
# 14/12 (o print do dono 15:14): "vem a minha tela" — o {"faz": "vem"} que o pedido ensina era jogado fora (só toca e vai passavam)
r = conv({'resposta': 'Peço a vez, senhor.', 'certeza': 0.9, 'acao': {'faz': 'vem', 'x': 1}}, 'Argus, vem a minha tela')
ok('o "vem" do cérebro chega às mãos (limpo: só o gesto)', r['acao'] == {'faz': 'vem'}, r)
r = conv({'resposta': 'Indo.', 'certeza': 0.9, 'acoes': [{'faz': 'vem'}, {'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'sai'}]}, 'Argus, vem a minha tela e abre Despesas')
ok('vem → vai → sai: os três passos passam, em ordem', r['acoes'] == [{'faz': 'vem'}, {'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'sai'}], r)
ok('as mãos esperam o "Pode" do dono sem prazo (21/12: por lógica — a mão sempre responde)', not hasattr(vigia, 'maos_espera'))
ok('"não fui à sua tela" não conta como feito', not vigia.deu('não fui à sua tela: o senhor não tocou em "Pode"'))
PQ = []; escada.soma = lambda q, **k: (PQ.append(q), {'resposta': {'resposta': 'Precisa do app novo, senhor.', 'certeza': 0.9}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}})[1]
PS.conversa('Argus, consegue ver a minha tela?', 'Início', APP['Início'], [], lugar='chat', foto_de='sem_tela:precisa do app novo')
ok('a tela do dono que não veio: o cérebro sabe o motivo ("precisa do app novo") e não descreve tela nenhuma', PQ and 'precisa do app novo' in PQ[-1] and 'NÃO VEIO' in PQ[-1])
escada.soma = _s
def mesa(texto, acoes):
    faz_, E = mentira(); PED = queue.Queue(); FALAS = []
    def maos():
        while True:
            g, volta = PED.get()
            if g is None: return
            volta.put(faz_(g))
    th = threading.Thread(target=maos, daemon=True); th.start()
    _vai = vigia.toque_pedido
    rp = vigia.atende(texto, '2026-12-09T02:00:00', [], FALAS.append, tempfile.mkdtemp(), lambda t: None, lugar='reuniao', pedidos=PED,
                      tela=lambda: ('Início', APP['Início']), pensa=lambda *a: {'texto': 'Abrindo, senhor.', 'acoes': acoes, 'degrau': 'Groq', 'caminho': []}, quem='dono')
    PED.put((None, None)); return rp, FALAS, E
rp, FALAS, E = mesa('Argus, abre Despesas e toca em Nova despesa', [{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}])
ok('na mesa: os dois passos feitos pelas mãos, um por vez, e o "Feito" só no fim', E['tela'] == 'Despesas' and FALAS[-1].startswith('Feito') and len(rp.get('passos') or []) == 2, (FALAS, E))
rp, FALAS, E = mesa('Argus, abre Câmbio e toca em Nova despesa', [{'faz': 'vai', 'tela': 'Câmbio'}, {'faz': 'toca', 'texto': 'Nova despesa'}])
ok('na mesa: o 2º passo não deu → "Não consegui", diz onde parou (nunca "Feito")', FALAS[-1].startswith('Não consegui') and 'Feito' not in FALAS[-1], FALAS)
rp, FALAS, E = mesa('Argus, o que tem em Despesas?', [{'faz': 'vai', 'tela': 'Despesas'}, {'faz': 'toca', 'texto': 'Nova despesa'}])
ok('sem ORDEM do dono (só uma pergunta): nenhum passo é feito', E['tela'] == 'Início' and not rp.get('passos'), (FALAS, E))
# 14/12 (o mesmo print, 15:15): UM gesto que não deu dizia "Feito: não achei…" — o "Feito" só quando deu, como nos vários passos
def um_gesto(volta_txt, texto='Argus, toca em Ajustes'):
    PED = queue.Queue(); FALAS = []
    def maos():
        g, volta = PED.get(); volta.put(volta_txt)
    threading.Thread(target=maos, daemon=True).start()
    vigia.atende(texto, '2026-12-14T15:15:00', [], FALAS.append, tempfile.mkdtemp(), lambda t: None, lugar='reuniao', pedidos=PED,
                 tela=lambda: ('Início', APP['Início']), pensa=lambda *a: {'texto': 'Tocando em Ajustes.', 'acao': {'faz': 'toca', 'texto': 'Ajustes'}, 'degrau': 'Groq', 'caminho': []}, quem='dono')
    return FALAS
F_ = um_gesto('não achei "Ajustes" (inicio)')
ok('um gesto que não deu: "Não deu", nunca "Feito: não achei"', F_[-1].startswith('Não deu') and 'Feito' not in F_[-1], F_)
F_ = um_gesto('toquei em "Ajustes": fui de inicio para ajustes')
ok('um gesto que deu: "Feito"', F_[-1].startswith('Feito'), F_)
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
