# PROVA do BANCO DE FALAS (aprovado 10/12, work/esbocos/argus-fala): a etiqueta, a resposta que a leva e a gravação UMA vez.
#   python3 work/stella/provas/prova_banco_falas.py     (simulação: o estúdio e a nuvem são de mentira)
import sys, os, json, tempfile, pathlib
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(R / 'work/stella/central')); sys.path.insert(0, str(R / 'work/stella'))
import ponte_stella as PS
OK = []
def caso(n, v): OK.append(bool(v)); print(('ok   ' if v else 'FALHA'), n)
e = PS.etiqueta('argus', 'Bom dia, senhor.')
caso('a etiqueta tem 40 letras/números (o nome que a regra das vozes aceita)', e and len(e) == 40 and e.isalnum())
caso('a mesma frase = a mesma etiqueta (espaços e maiúsculas não contam)', e == PS.etiqueta('argus', '  bom dia,   SENHOR. '))
caso('outra frase = outra etiqueta', e != PS.etiqueta('argus', 'Boa tarde, senhor.'))
v = PS.VOZ_VERSAO['argus']; PS.VOZ_VERSAO['argus'] = v + 1
caso('versão nova da voz = etiqueta nova (o banco regrava sozinho)', e != PS.etiqueta('argus', 'Bom dia, senhor.')); PS.VOZ_VERSAO['argus'] = v
caso('quem ainda não tem voz não ganha etiqueta', PS.etiqueta('titan', 'Bom dia, senhor.') is None)
caso('frase comprida demais fica só no texto', PS.etiqueta('argus', 'a' * (PS.FALA_MAX + 1)) is None)
caso('resposta com bloco para copiar fica só no texto', PS.etiqueta('argus', 'Cole: ```x```') is None)
caso('português por padrão; espanhol pela escrita', PS.lingua_da('Bom dia, senhor.') == 'pt' and PS.lingua_da('¿Cómo está, señor?') == 'es')
ES = ['Preséntemela cuando quiera.', 'Hola, señor.', 'Le diré: buenos días, soy Argus, el fiscal de la casa, un gusto.', 'Hablaré de lo que reviso: pantallas, precios, código y sellos, solo con hechos que veo.', 'Buen día, señor.', 'Aquí estoy, con los ojos abiertos.', 'Entendido, señor.', 'Hablaremos en español.']
PT = ['Bom dia, senhor.', 'Sem problema, senhor.', 'Foi erro de escrita, e eu entendi o que o senhor quis dizer.', 'Sigo à disposição.', 'Estou no computador do senhor, de pé desde as nove e quarenta.', 'Sou o fiscal da colmeia: confiro o trabalho de todos antes de chegar à cliente.', 'Concordo, senhor.', 'Posso conversar sobre outros assuntos.']
errou = [f for f in ES if PS.lingua_da(f) != 'es'] + [f for f in PT if PS.lingua_da(f) != 'pt']
caso('a língua pelas palavras: as 8 frases de hoje em espanhol e 8 em português saem certas %s' % errou, not errou)
CX = tempfile.mkdtemp(); os.makedirs(CX + '/voz'); os.makedirs(CX + '/resultados')
PED, SUB, LOG = [], [], []
def caixa(cx, p, espera=0, passo=0):
    PED.append(p); d = os.path.join(cx, 'resultados', p['id']); os.makedirs(d, exist_ok=True); open(d + '/fala.wav', 'wb').write(b'RIFF')
    return {'estado': PS_ESTADO[0], 'segundos': 12.0}
PS_ESTADO = ['FALA PRONTA']
PS.caixa_local = caixa; PS.cracha = lambda robo, projeto=None: 'cracha'
PS._http = lambda m, u, corpo=None, tok=None, cab=None, cru=None: SUB.append((u, tok, cab, cru))
class Sub:   # o conversor de áudio de mentira: escreve o mp3
    @staticmethod
    def run(a, check=True): open(a[-1], 'wb').write(b'ID3')
PS.subprocess = Sub
caso('a resposta vira frases (número com ponto e pergunta em espanhol ficam inteiros)', PS.frases('Buen día, señor. Abro a las 9.40. ¿En qué le ayudo?') == ['Buen día, señor.', 'Abro a las 9.40.', '¿En qué le ayudo?'])
E = PS.etiquetas('argus', 'Bom dia, senhor. Em que ajudo?')
caso('uma etiqueta por frase, na ordem', E == [e, PS.etiqueta('argus', 'Em que ajudo?')])
caso('uma frase sem voz (bloco para copiar) = a resposta inteira fica só no texto', PS.etiquetas('argus', 'Bom dia, senhor. Cole: ```x```') is None)
caso('frases demais = só no texto', PS.etiquetas('argus', ' '.join(['Sim.'] * (PS.FRASES_MAX + 1))) is None)
RE = 'Buenos días, señor. Es un gusto conocer a su amiga; la saludo con respeto. Quedo atento por si necesita algo de mí.'
caso('a língua é a da RESPOSTA inteira: as 3 frases de 17:23 saem todas em espanhol', PS.etiquetas('argus', RE) == [PS.etiqueta('argus', f, 'es') for f in PS.frases(RE)])
caso('a mesma escrita em outra língua = outra fala', PS.etiqueta('argus', 'No.', 'es') != PS.etiqueta('argus', 'No.', 'pt'))
t = PS.banco_fala(CX, 'argus', json.dumps({'texto': RE, 'falas': PS.etiquetas('argus', RE)}), 'ffmpeg', LOG.append); t and t.join(10)
caso('…e o estúdio recebe as 3 em espanhol', [p['fala']['lingua'] for p in PED] == ['es', 'es', 'es']); PED.clear(); SUB.clear(); os.remove(CX + '/voz/banco-falas.json')
res = json.dumps({'texto': 'Bom dia, senhor. Em que ajudo?', 'falas': E})
t = PS.banco_fala(CX, 'argus', res, 'ffmpeg', LOG.append); t and t.join(10)
caso('resposta nova de 2 frases: 2 pedidos ao estúdio, na ordem da fala', [p['fala']['frase'] for p in PED] == ['Bom dia, senhor.', 'Em que ajudo?'] and PED[0]['fala']['lingua'] == 'pt' and PED[0]['fala']['robo'] == 'argus')
caso('cada som vai ao lugar das vozes, com a etiqueta no nome e o crachá do robô', len(SUB) == 2 and ('stellaVozes%2Fargus%2F' + e + '.mp3') in SUB[0][0] and SUB[0][1] == 'cracha' and SUB[0][2] == {'Content-Type': 'audio/mpeg'})
caso('o banco anota cada frase (frase, versão, quando)', PS.banco_le(CX).get(e, {}).get('frase') == 'Bom dia, senhor.' and PS.banco_le(CX)[e]['versao'] == v and len(PS.banco_le(CX)) == 2)
caso('a mesma resposta de novo: nada é gravado outra vez', PS.banco_fala(CX, 'argus', res, 'ffmpeg', LOG.append) is None and len(PED) == 2)
r2 = 'Bom dia, senhor. Estou de pé.'; t = PS.banco_fala(CX, 'argus', json.dumps({'texto': r2, 'falas': PS.etiquetas('argus', r2)}), 'ffmpeg', LOG.append); t and t.join(10)
caso('outra resposta com uma frase já gravada: só a frase NOVA vai ao estúdio', [p['fala']['frase'] for p in PED] == ['Bom dia, senhor.', 'Em que ajudo?', 'Estou de pé.'])
r3 = 'Sim. Sim.'; t = PS.banco_fala(CX, 'argus', json.dumps({'texto': r3, 'falas': PS.etiquetas('argus', r3)}), 'ffmpeg', LOG.append); t and t.join(10)
caso('frase repetida dentro da mesma resposta: gravada uma vez', len(PED) == 4)
caso('resposta sem etiquetas: nada a gravar', PS.banco_fala(CX, 'argus', json.dumps({'texto': 'x'}), 'ffmpeg', LOG.append) is None)
PS_ESTADO[0] = 'SEM FALA BOA'; n = len(SUB); r4 = 'Boa tarde, senhor.'; e2 = PS.etiqueta('argus', r4)
t = PS.banco_fala(CX, 'argus', json.dumps({'texto': r4, 'falas': [e2]}), 'ffmpeg', LOG.append); t and t.join(10)
caso('o estúdio não conseguiu: nada sobe, nada é anotado, a conversa segue (fica no registro)', len(SUB) == n and e2 not in PS.banco_le(CX) and any('segue' in x for x in LOG))
caso('e pode tentar de novo depois', e2 not in PS._GRAVANDO)
print('PROVA %s %d/%d' % ('OK' if all(OK) else 'FALHOU', sum(OK), len(OK))); sys.exit(0 if all(OK) else 1)
