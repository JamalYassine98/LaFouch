"""Prova do SETOR VOZ (03/12): a régua precisa REPROVAR os defeitos que o dono ouviu e APROVAR o que ele aprovou.
Não carrega os ouvidos de IA (Whisper/fonemas): usa os sons que a régua ouviu de verdade no PC em 03/12."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, types
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(casa.ferramenta('voz')))
sys.modules.setdefault('sons', types.ModuleType('sons'))
import lugares; porta = lugares.regua()   # a régua mora em regua/confere.py (divisões 03/12)
ok = 0; tot = 0
def prova(nome, cond):
    global ok, tot; tot += 1; ok += bool(cond); print(('✓ ' if cond else '✗ ') + nome)
W = lambda L: [{'palavra': a, 'esperado': b, 'ouvido': c} for a, b, c in L]
A0 = W([('kõfeˈɾidu', 'k õ f e ɾ i d u', 'k o n f e ɾ i d u'), ('ˈtɛlas', 't ɛ l a s', 't ɛ l ɐ'), ('ˈzɛɾu', 'z ɛ ɾ u', 'z ɛ ɾ u')])
D1 = W([('kõfeˈɾidu', 'k õ f e ɾ i d u', 'k o n f e r i d'), ('ˈtɛlas', 't ɛ l a s', 't e l a s'), ('ˈzɛɾu', 'z ɛ ɾ u', 'z a r u')])
prova('sotaque aprovado (A0) passa nas marcas', porta.marcas(A0) == [])
m = porta.marcas(D1)
prova('sotaque recusado (v2) cai: "u" do fim sumiu', any('sumiu' in x for x in m))
prova('sotaque recusado (v2) cai: "é" aberto fechou', any('fechou' in x for x in m))
prova('sotaque recusado (v2) cai: "r" leve ficou forte', any('forte' in x for x in m))
prova('Whisper junta palavras e escreve algarismos: texto ainda passa',
      porta.texto_ok('Conferido. Selo dado. Doze telas, zero diferenças.', 'Conferido, seludado, 12 telas, 0 diferenças.') >= porta.NOTA_TEXTO)
prova('texto trocado não passa', porta.texto_ok('Conferido. Selo dado.', 'Falha encontrada no caixa.') < porta.NOTA_TEXTO)
sys.modules['sons'].medir = lambda a, e, l, t=None: ('Conferido, selo dado, 12 telas, 0 diferenças.', [])
P = os.path.join(casa.ferramenta('voz'), 'provas'); T = 'Conferido. Selo dado. Doze telas, zero diferenças.'
r = porta.confere({'arquivo': os.path.join(P, 'ruim-pausas-longas.wav'), 'texto': T, 'esperado': ''}, P)
prova('pausas de 560–690 ms (v1) reprovadas', any('pausa de' in x for x in r['problemas']))
r = porta.confere({'arquivo': os.path.join(P, 'bom-v4-santa.wav'), 'texto': T, 'esperado': ''}, P)
prova('ritmo da v4 dentro do nativo', r['ok'])
print('%d/%d' % (ok, tot)); sys.exit(0 if ok == tot else 1)
