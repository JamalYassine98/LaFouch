"""Prova do SETOR VOZ (03/12): o Intelecto precisa REPROVAR os defeitos que o dono ouviu e APROVAR o que ele aprovou.
Não carrega os ouvidos de IA (Whisper/fonemas): usa os sons que o Intelecto ouviu de verdade no PC em 03/12."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, types
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(casa.cerebro('voz')))
sys.modules.setdefault('sons', types.ModuleType('sons'))
import lugares; porta = lugares.julga()   # o julgar COMO SOOU mora em cerebro/intelecto/voz/confere.py (os nomes do circuito, 14/12)
import dito   # conferir O QUE FOI DITO (as marcas, a nota do texto) é da Voz: cerebro/voz/conferencia/dito.py (dono 16/12)
ok = 0; tot = 0
def prova(nome, cond):
    global ok, tot; tot += 1; ok += bool(cond); print(('✓ ' if cond else '✗ ') + nome)
W = lambda L: [{'palavra': a, 'esperado': b, 'ouvido': c} for a, b, c in L]
A0 = W([('kõfeˈɾidu', 'k õ f e ɾ i d u', 'k o n f e ɾ i d u'), ('ˈtɛlas', 't ɛ l a s', 't ɛ l ɐ'), ('ˈzɛɾu', 'z ɛ ɾ u', 'z ɛ ɾ u')])
D1 = W([('kõfeˈɾidu', 'k õ f e ɾ i d u', 'k o n f e r i d'), ('ˈtɛlas', 't ɛ l a s', 't e l a s'), ('ˈzɛɾu', 'z ɛ ɾ u', 'z a r u')])
prova('sotaque aprovado (A0) passa nas marcas', dito.marcas(A0) == [])
m = dito.marcas(D1)
prova('sotaque recusado (v2) cai: "u" do fim sumiu', any('sumiu' in x for x in m))
prova('sotaque recusado (v2) cai: "é" aberto fechou', any('fechou' in x for x in m))
prova('sotaque recusado (v2) cai: "r" leve ficou forte', any('forte' in x for x in m))
prova('Whisper junta palavras e escreve algarismos: texto ainda passa',
      dito.texto_ok('Conferido. Selo dado. Doze telas, zero diferenças.', 'Conferido, seludado, 12 telas, 0 diferenças.') >= dito.NOTA_TEXTO)
prova('texto trocado não passa', dito.texto_ok('Conferido. Selo dado.', 'Falha encontrada no caixa.') < dito.NOTA_TEXTO)
prova('número em algarismo vale o mesmo que por extenso, nas duas línguas (25/12)', dito.texto_ok('É uma mesa para quatro ou três?', 'É uma mesa para 4 ou 3?') == 1 and dito.texto_ok('Son veintitrés cajas.', 'Son 23 cajas.') == 1
      and dito.texto_ok('Custa vinte e cinco mil.', 'Custa 25.000.') == 1 and dito.texto_ok('Três pessoas caminham ao longo da costa.', '3 pessoas comendo a onda costa.') < dito.NOTA_TEXTO)
sys.path[:0] = [casa.escola('voz'), casa.cerebro()]; import ouvir_gente
prova('a prova de ouvir só pede frase da língua (25/12: pedia "Will You Be There?" em espanhol)', not ouvir_gente.da_lingua('Will You Be There?', 'es') and not ouvir_gente.da_lingua('Su álbum debut es "To Life!', 'es') and ouvir_gente.da_lingua('de sus cosas, ¿ eh?', 'es') and ouvir_gente.da_lingua('Onde estão as chaves?', 'pt'))
dito.medir = lambda a, e, l, t=None: ('Conferido, selo dado, 12 telas, 0 diferenças.', [])
P = os.path.join(casa.cerebro('voz'), 'provas'); T = 'Conferido. Selo dado. Doze telas, zero diferenças.'
r = porta.confere({'arquivo': os.path.join(P, 'ruim-pausas-longas.wav'), 'texto': T, 'esperado': ''}, P)
prova('pausas de 560–690 ms (v1) reprovadas', any('pausa de' in x for x in r['problemas']))
r = porta.confere({'arquivo': os.path.join(P, 'bom-v4-santa.wav'), 'texto': T, 'esperado': ''}, P)
prova('ritmo da v4 dentro do nativo', r['ok'])
# O ESTÚDIO (10/12): a SOBRA depois da última palavra é cortada; o que é fala fica (sem carregar gerador nem ouvidos)
import numpy as np, tempfile
sys.path.insert(0, os.path.join(casa.cerebro('voz'), 'geracao')); import estudio
sr = 24000; t = np.arange(int(sr * 5.0)) / sr
voz = lambda a, b: np.where((t >= a) & (t < b), 0.4 * np.sin(2 * np.pi * 150 * t), 0.0)
# "…a-ho-ra" 1,9–2,3 s com o silêncio curto de uma consoante (30 ms) no meio, pausa de 0,3 s, e 2,4 s de barulho (a sobra)
y = voz(0, 2.10) + voz(2.13, 2.30) + np.where(t >= 2.6, 0.25 * np.random.RandomState(1).randn(len(t)), 0.0)
ts = [('Quiere', 0.0, 0.3), ('que', 0.3, 0.5), ('revise', 0.5, 1.0), ('el', 1.0, 1.3), ('inventario', 1.3, 1.9), ('ahora', 1.9, 2.05), ('mmm', 2.7, 3.5), ('eh', 3.6, 4.8)]
prova('a última palavra do TEXTO começa em 1,9 s (as "palavras" da sobra não contam)', estudio.ultima_palavra('¿Quiere que revise el inventario ahora?', ts) == 1.9)
c = estudio.fim_da_fala(y, sr, 1.9)
prova('a fala acaba na PAUSA de verdade (2,3–2,45 s), antes do barulho', 2.3 <= c <= 2.45)
prova('o silêncio curto de uma consoante DENTRO da última palavra não corta a palavra ("cuaren|ta", dono 10/12 14:17) — mesmo com o ouvido dando o fim dela cedo (2,05 s)', c >= 2.3)
prova('frase sem sobra não é cortada', abs(estudio.fim_da_fala(y[:int(sr * 2.3)], sr, 1.9) - 2.3) < 0.01)
prova('barulho colado na fala, sem pausa: não corta no escuro', estudio.fim_da_fala(voz(0, 2.3) + np.where(t >= 2.3, 0.25 * np.random.RandomState(2).randn(len(t)), 0.0), sr, 1.9) == 5.0)
import soundfile as sf
arq = os.path.join(tempfile.mkdtemp(), 'x.wav'); sf.write(arq, y.astype('float32'), sr)
cortou = estudio.corta_sobra(arq, '¿Quiere que revise el inventario ahora?', ts); y2, _ = sf.read(arq)
prova('o arquivo fica só com a fala: cortou ~2,6 s e o fim se apaga', 2.5 <= cortou <= 2.7 and 2.3 <= len(y2) / sr <= 2.45 and abs(y2[-1]) < 1e-3)
prova('sem as horas do ouvido, não corta nada (nunca corta no escuro)', estudio.corta_sobra(arq, 'x', []) == 0.0)
print('%d/%d' % (ok, tot)); sys.exit(0 if ok == tot else 1)
