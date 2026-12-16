# PROVA (dono 06/12 20:00, mesa 380280: "o Argus não aprendeu nada"): os casos de verdade daquela conversa viram trava.
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(R, 'central')); import vigia

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

H = [{'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Entrei. Estou olhando a tela.'},
     {'de': 'dono', 'texto': 'Não consigo ver a tela de vocês'},
     {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Feito: toquei em "Reunião mesa fechada": fui de inicio para reuniao.'},
     {'de': 'dono', 'texto': 'Traço você esta ai?'},
     {'de': 'claude', 'sessao': 'TRACO', 'texto': 'TRACO: achei a causa. Conserto pronto e enviado à Obra.'}]
# PARA QUEM: sem nome = de quem estava falando com o dono
ok('"Tudo bem faz o conserto" logo depois da TRACO NÃO é para o Argus', vigia.para_mim('Tudo bem faz o conserto', H) is False)
ok('"Não consigo ver a tela de vocês" logo depois do Argus é para ele', vigia.para_mim('Não consigo ver a tela de vocês', H[:1]) is True)
ok('com o nome dele é para ele, mesmo depois da TRACO', vigia.para_mim('Argus, abre Ajustes', H) is True)
ok('"Traço você esta ai?" não é para ele', vigia.para_mim('Traço você esta ai?', H[:3]) is False)
ok('começo da mesa, sem nome: é para ele', vigia.para_mim('Oi', []) is True)
H2 = H + [{'de': 'claude', 'sessao': 'TRACO', 'texto': 'TRACO: olhei o seu celular.'}]
ok('"Percebe que o Argus não tem tela?" depois da TRACO: é para a TRACO (menção não é chamado)', vigia.para_mim('Percebe que o Argus não tem tela?', H2) is False)
ok('"Devo te parabenizar traço, o argus está muito mais inteligente": é para a TRACO', vigia.para_mim('Devo te parabenizar traço, o argus esta muito mais inteligente', H2) is False)
ok('"Abre Ajustes, Argus": o nome no fim chama o Argus', vigia.para_mim('Abre Ajustes, Argus', H2) is True)
# AS MÃOS SÓ COM ORDEM
TELA = ['Reunião', 'Ajustes', 'Peças']
ok('sem ordem de tocar, nada de gesto ("Não consigo ver a tela de vocês")',
   vigia.toque_pedido('Não consigo ver a tela de vocês', {'faz': 'toca', 'texto': 'Reunião'}, TELA, H[:1]) is None)
ok('com ordem e o alvo na tela: toca ("Argus, abre Ajustes")',
   vigia.toque_pedido('Argus, abre Ajustes', {'faz': 'toca', 'texto': 'Ajustes'}, TELA, H) == {'faz': 'toca', 'texto': 'Ajustes'})
ok('nunca toca no texto de uma fala da conversa (a própria mensagem dele)',
   vigia.toque_pedido('Argus toca aí', {'faz': 'toca', 'texto': "Feito: não achei 'Reunião mesa fechada'"}, TELA, H) is None)
ok('o botão citado numa fala da conversa continua tocável (06/12 23:25: "Abrindo Ajustes" sem tocar)',
   vigia.toque_pedido('Argus, aperte o botão ajuste', {'faz': 'toca', 'texto': 'Ajustes'}, TELA, H + [{'de': 'claude', 'sessao': 'TRACO', 'texto': 'Pode falar com ele: "Argus, aperte Ajustes".'}]) == {'faz': 'toca', 'texto': 'Ajustes'})
ok('sem a tela dele, não toca às cegas', vigia.toque_pedido('Argus, abre Ajustes', {'faz': 'toca', 'texto': 'Ajustes'}, [], H) is None)
ok('trava barrou: ele diz que NÃO tocou e por quê (nunca "Abrindo X" com a mão parada)',
   vigia.nao_toquei('Argus, abre o Câmbio', {'faz': 'toca', 'texto': 'Câmbio'}, TELA).startswith('Não toquei') and 'Câmbio' in vigia.nao_toquei('Argus, abre o Câmbio', {'faz': 'toca', 'texto': 'Câmbio'}, TELA))
ok('o nome que ABRE a frase manda: "Oficina, … e sim o Argus" é para a Oficina (07/12 00:23)', vigia.para_mim('Oficina, você precisa se atualizar, já não é mais a laulinet que vai fazer isso, e sim o Argus', H) is False)
ok('sem ninguém no começo, o nome do fim chama ("…o que acha, Argus?")', vigia.para_mim('E isso aqui, o que acha, Argus?', H) is True)
ok('alvo que não está na tela: não toca', vigia.toque_pedido('Argus, abre o Câmbio', {'faz': 'toca', 'texto': 'Câmbio'}, TELA, H) is None)
# O QUE CHEGA AO DONO quando o cérebro quis mexer sem ordem (COFRE 07/12: a prova de raciocínio deu 10/12 porque a trava apagava a resposta certa)
ok('sem ordem, o toque que o cérebro quis sai calado e a resposta certa vai inteira (a conta "9")',
   vigia.fala_final('Argus, das 12 telas, 3 têm defeito. Quantas estão certas?', 'Estão certas 9, senhor.', {'faz': 'toca', 'texto': 'Ajustes'}, None, TELA) == 'Estão certas 9, senhor.')
ok('sem ordem, a descrição da tela vai inteira ("o que você vê?")',
   vigia.fala_final('Argus, o que você está vendo?', 'Estou na Reunião, senhor.', {'faz': 'toca', 'texto': 'Reunião'}, None, TELA) == 'Estou na Reunião, senhor.')
ok('a resposta que ANUNCIA um gesto que não vai acontecer continua trocada pelo "Não toquei"',
   vigia.fala_final('Argus, o que você vê?', 'Abrindo Ajustes, senhor.', {'faz': 'toca', 'texto': 'Ajustes'}, None, TELA).startswith('Não toquei'))
ok('o dono MANDOU mexer e não deu: ele diz que não tocou e por quê',
   vigia.fala_final('Argus, abre o Câmbio', 'Pronto.', {'faz': 'toca', 'texto': 'Câmbio'}, None, TELA).startswith('Não toquei, senhor: não achei'))
# A CONVERSA NÃO É A TELA
class S:
    def manda(s, n, o): pass
    def resposta(s, n): return {'tela': 'reuniao', 'coleta': {'pecas': [{'texto': 'Reunião', 'caixa': [0, 10]}, {'texto': 'Não consigo ver a tela de vocês', 'caixa': [0, 20]},
                                                                      {'texto': 'Fechar mesa', 'caixa': [0, 30]}]}}
tela, tx = vigia._tela(S(), 1, falas=H)
ok('a fala do dono não entra como texto da tela: %r' % tx, tx == ['Reunião', 'Fechar mesa'])
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); import pede_stella, inspect
src = inspect.getsource(pede_stella.conversa)
ok('o princípio (dono 09/12: "pense como uma pessoa lógica"): o que não leu não afirma — diz "não sei"; a conversa não é a tela', '"não sei"' in src and 'sem inventar motivo' in src and 'A conversa não é a tela' in src)
# A INTERNET PISCA E ELE FICA (20:05: 'The read operation timed out' derrubou o vigia)
import time as _t
class Sala:
    def __init__(s): s.n = 0; s.token = 'x'; s.falas = []
    def entra(s): pass
    def sala(s):
        s.n += 1
        if s.n == 2: raise TimeoutError('The read operation timed out')
        return {'estado': 'ligada' if s.n < 4 else 'parada'}
    def mensagens(s): return []
    def fala(s, t): s.falas.append(t)
import tempfile; LG = []; SL = Sala()
vigia.vigia(SL, tempfile.mkdtemp(), LG.append, dorme=lambda x: None, maos=False, abertura=None)
ok('a internet pisca: ele anota e continua na mesa até ela parar', SL.n >= 4 and any('a internet falhou' in x for x in LG) and not any('parou com erro' in x for x in LG))
# OS OLHOS SÃO OS DELE (20:37): o vigia pergunta ao aparelho dele, pela fila das mãos
import queue, threading
Q = queue.Queue()
def aparelho_falso():
    o, volta = Q.get(); volta.put({'tela': 'inicio', 'textos': ['Início', 'Ajustes']} if o.get('faz') == 'olha' else 'x')
threading.Thread(target=aparelho_falso, daemon=True).start()
ok('o vigia lê a tela do aparelho DELE', vigia._olhos(Q) == ('inicio', ['Início', 'Ajustes']))
ok('com a tela dele, "Aperta a aba de ajustes" vira toque em Ajustes',
   vigia.toque_pedido('Aperta a aba de ajustes', {'faz': 'toca', 'texto': 'Ajustes'}, ['Início', 'Ajustes'], H) == {'faz': 'toca', 'texto': 'Ajustes'})
ok('a ficha vai sem os "Exemplos de fala" (ele repetia "selo dado. 12 telas")', 'selo dado' not in pede_stella._ficha() and 'Argus' in pede_stella._ficha())
# R1 DA RECEPÇÃO (dono 22:34) → B3 (dono 08/12: "consultar, não decorar"): o retrato do time (docs/STATUS.md) não vai mais enfiado na
# ficha; o Argus CONSULTA "mudou_hoje" quando precisa, e sem achar ele mesmo CHAMA o olho da sessão (dono 08/12: não pergunta se pode)
from fonte import ferramentas
f = pede_stella._ficha('o que a OBRA está fazendo?'); t = ferramentas.consulta({'onde': 'mudou_hoje'})
src = open(os.path.join(os.path.dirname(pede_stella.__file__), 'pede_stella.py'), encoding='utf-8').read()
ok('o time agora vem pela consulta "mudou_hoje" (quem faz o quê + o que foi enviado), não enfiado na ficha, e sem achar ele chama o olho (o "chama")',
   'O TIME AGORA' not in f and ('Quem está fazendo o quê agora' in t or 'Últimas mudanças' in t) and '"chama": {"sessao"' in src)   # quem faz o quê só aparece quando alguém marcou o começo
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
