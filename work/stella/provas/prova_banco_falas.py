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
res = json.dumps({'texto': 'Bom dia, senhor.', 'fala': e})
t = PS.banco_fala(CX, 'argus', res, 'ffmpeg', LOG.append); t and t.join(10)
caso('frase nova: UM pedido ao estúdio, em português, com a voz do Argus', len(PED) == 1 and PED[0]['fala'] == {'frase': 'Bom dia, senhor.', 'lingua': 'pt', 'robo': 'argus', 'tentativas': 3, 'semente': 1})
caso('o som vai ao lugar das vozes, com a etiqueta no nome e o crachá do robô', len(SUB) == 1 and ('stellaVozes%2Fargus%2F' + e + '.mp3') in SUB[0][0] and SUB[0][1] == 'cracha' and SUB[0][2] == {'Content-Type': 'audio/mpeg'})
caso('o banco anota a fala (frase, versão, quando)', PS.banco_le(CX).get(e, {}).get('frase') == 'Bom dia, senhor.' and PS.banco_le(CX)[e]['versao'] == v)
caso('a mesma frase de novo: nada é gravado outra vez', PS.banco_fala(CX, 'argus', res, 'ffmpeg', LOG.append) is None and len(PED) == 1)
caso('resposta sem etiqueta: nada a gravar', PS.banco_fala(CX, 'argus', json.dumps({'texto': 'x'}), 'ffmpeg', LOG.append) is None)
PS_ESTADO[0] = 'SEM FALA BOA'; e2 = PS.etiqueta('argus', 'Boa tarde, senhor.')
t = PS.banco_fala(CX, 'argus', json.dumps({'texto': 'Boa tarde, senhor.', 'fala': e2}), 'ffmpeg', LOG.append); t and t.join(10)
caso('o estúdio não conseguiu: nada sobe, nada é anotado, a conversa segue (fica no registro)', len(SUB) == 1 and e2 not in PS.banco_le(CX) and any('segue' in x for x in LOG))
caso('e pode tentar de novo depois', e2 not in PS._GRAVANDO)
print('PROVA %s %d/%d' % ('OK' if all(OK) else 'FALHOU', sum(OK), len(OK))); sys.exit(0 if all(OK) else 1)
