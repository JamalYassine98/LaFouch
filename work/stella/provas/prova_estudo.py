# PROVA · O ESTUDO DA STELLA, AS TRÊS FAIXAS (dono 08/12: "não uma escada travada"): três faixas ao mesmo tempo, cada item na faixa certa,
# nada fica preso (o que reabre volta a ser usado), o Claude repartido pelos dias, o rodízio das áreas, o dono chamou = para.
# Sem rede: o caderno das cotas em memória, a fila numa pasta de mentira, quem estuda é de mentira.
import os, sys, time, tempfile, threading
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas, estudo, guarda
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); estudo.PASTA = tempfile.mkdtemp(prefix='estudo_')
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 12, 10)
T = time.mktime((2026, 12, 2, 12, 0, 0, 0, 0, -1))   # 02/12, ciclo de 12/11 a 12/12: 20 dias passados, 10 faltando
cotas.gastou_claude(20.0, 'mes', T)                   # o dono usou US$ 20 em 20 dias (US$ 1/dia)
o = estudo.orcamento_claude(T)
caso('o Claude do estudo = a sobra (100 − 20 − ritmo 1/dia × 10 × 1,3 − 10 do dono) ÷ 10 dias', abs(o - (100 - 20 - 13 - 10) / 10) < 1e-9, o)
caso('"usa tudo": a sobra inteira, sem dividir e com o último pedaço', abs(estudo.orcamento_claude(T, tudo=True) - (100 - 20 - 13)) < 1e-9)
F = []
estudo.poe(F, 'argus', 'por que respondi "não possuo dados sobre sua mãe"?', 'dificil', 1, 'caso ruim do dono')
estudo.poe(F, 'titan', 'o câmbio vale o da Lamoneda ou o do banco?', 'medio', 2)
estudo.poe(F, 'argus', 'treinar: a tela Ajustes tem o botão Contas?', 'repetitivo', 3)
caso('o mesmo item não entra duas vezes', estudo.poe(F, 'titan', 'o câmbio vale o da Lamoneda ou o do banco?') is None and len(F) == 3)
QUEM = {}; JUNTOS = []; ativo = [0]; trava = threading.Lock()
def fazer(it, fx, degraus):
    with trava: ativo[0] += 1; JUNTOS.append(ativo[0])
    time.sleep(0.05); QUEM[it['area'] + ':' + it['dificuldade']] = (fx, degraus)
    with trava: ativo[0] -= 1
    return {'estado': 'feito', 'gasto_usd': 0.5 if fx == 'claude' else 0}
r = estudo.rodada(F, fazer, T, pc=True)
caso('cada item na faixa certa: difícil → Claude (Haiku→Sonnet→Opus) · médio → Groq · repetitivo → PC',
     QUEM == {'argus:dificil': ('claude', ('Haiku', 'Sonnet', 'Opus')), 'titan:medio': ('groq', ('Groq',)), 'argus:repetitivo': ('pc', ('PC',))}, QUEM)
caso('as três faixas trabalham AO MESMO TEMPO', max(JUNTOS) == 3, JUNTOS)
caso('o gasto do Claude no estudo é contado (US$ 0,50 hoje)', abs(estudo.gasto_estudo_hoje(T) - 0.5) < 1e-9)
# o Groq acaba: o médio vai para o Claude; o Claude acaba (a parte de hoje): o difícil vai para o Groq/PC; nada fica preso
F = []; estudo.poe(F, 'semp', 'como a La Fouch fala nos comerciais?', 'medio', 2); QUEM.clear()
cotas.regua('groq', 0, 1000, T)
estudo.rodada(F, fazer, T, pc=True)
caso('acabou o Groq: o médio vai para o Claude (o próximo da preferência)', QUEM.get('semp:medio', ('',))[0] == 'claude', QUEM)
F = []; estudo.poe(F, 'elia', 'o contexto de João 3', 'dificil', 2); QUEM.clear()
cotas.gastou('estudo_claude_usd', 10, T)   # a parte de hoje do Claude acabou
a, f = estudo.abertas(T, pc=True)
caso('a parte de hoje do Claude acabou e o Groq também: só o PC aberto, e diz por quê', list(a) == ['pc'] and 'repartida pelos dias' in f['claude'] and 'dia novo' in f['groq'], (a, f))
estudo.rodada(F, fazer, T, pc=True)
caso('sem Claude e sem Groq: o difícil vai para o PC (até onde der)', QUEM.get('elia:dificil', ('',))[0] == 'pc', QUEM)
F = []; estudo.poe(F, 'argus', 'por que repeti a mesma frase?', 'dificil', 1); QUEM.clear()
AMANHA = T + 86400
estudo.rodada(F, fazer, AMANHA, pc=True)
caso('NÃO FICA PRESA NO PC: no dia seguinte o Groq e a parte do Claude voltaram e o difícil já vai para o Claude', QUEM.get('argus:dificil', ('',))[0] == 'claude', QUEM)
# a faixa fecha no meio do item: volta à fila sem contar tentativa; o exame reprova: volta mais difícil; 3 vezes: fica para o dono
F = []; it = estudo.poe(F, 'lulinet', 'o prazo de entrega para Encarnación', 'repetitivo', 2)
estudo.rodada(F, lambda i, fx, d: {'estado': 'pulou', 'onde_parou': 'achei a tabela de prazos'}, AMANHA, pc=True)
caso('a faixa fechou no meio: o item volta à fila, guarda onde parou e não conta tentativa', it['estado'] == 'fila' and it['tentativas'] == 0 and it['onde_parou'] == 'achei a tabela de prazos', it)
estudo.rodada(F, lambda i, fx, d: {'estado': 'caiu'}, AMANHA, pc=True)
caso('a lição piorou a prova: volta MAIS difícil (repetitivo → médio)', it['estado'] == 'fila' and it['dificuldade'] == 'medio' and it['tentativas'] == 1, it)
estudo.rodada(F, lambda i, fx, d: {'estado': 'caiu'}, AMANHA, pc=True); estudo.rodada(F, lambda i, fx, d: {'estado': 'caiu'}, AMANHA, pc=True)
caso('3 vezes reprovada: fica para o dono olhar (não insiste para sempre)', it['estado'] == 'dono', it)
# o rodízio: com a mesma prioridade, a área que estudou há mais tempo vai primeiro
F = [{'id': 'a1', 'area': 'argus', 'pergunta': 'x', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'feito', 'quando': T + 50},
     {'id': 'a2', 'area': 'argus', 'pergunta': 'y', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'fila', 'tentativas': 0},
     {'id': 't1', 'area': 'titan', 'pergunta': 'z', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'fila', 'tentativas': 0}]
caso('o rodízio: o Titan (que não estudou) vai antes do Argus (que acabou de estudar)', estudo.escolhe(F, 'groq', {'groq': 1})['id'] == 't1')
F = []; estudo.poe(F, 'argus', 'x', 'medio')
r = estudo.rodada(F, fazer, AMANHA, pc=True, dono_chamou=lambda: True)
caso('o dono chamou: o estudo para na hora e nada roda', not r['rodou'] and F[0]['estado'] == 'fila')
cotas.poe_plano('pro', 12, 10)
caso('plano sem créditos do mês: o Claude não estuda (a reserva NUNCA estuda)', 'claude' not in estudo.abertas(AMANHA, pc=True)[0])
# estuda() inteiro: guarda a fila na nuvem a cada rodada e diz por que parou
cotas.poe_plano('max', 12, 10); estudo.grava([]); F = estudo.le(); estudo.poe(F, 'argus', 'a', 'medio'); estudo.poe(F, 'titan', 'b', 'repetitivo'); estudo.grava(F)
r = estudo.estuda(fazer, AMANHA + 86400, pc=True)
caso('estuda(): acaba a fila e guarda tudo na nuvem do cérebro', r['fim'] == 'a fila acabou' and all(x['estado'] == 'feito' for x in guarda.NUVEM.d[('stellaAprendizado', 'estudo')]), r['fim'])
F = estudo.le(); estudo.poe(F, 'semp', 'c', 'dificil'); estudo.grava(F); cotas.poe_plano('pro', 12, 10); cotas.regua('groq', 0, 1000, AMANHA + 86400)
r = estudo.estuda(fazer, AMANHA + 86400, pc=False)
caso('nenhuma faixa pode: para, guarda o item na fila e diz o porquê de cada uma', r['fim'].startswith('nenhuma faixa pode') and 'PC está desligado' in r['fim'] and 'dia novo' in r['fim'] and estudo.le()[-1]['estado'] == 'fila', r['fim'])
# A FAIXA DO PLANO (08/12): o Claude Code no PC com a sobra da semana — só lida, só perto da virada, o dono primeiro
cotas.poe_plano('max', 12, 10)
caso('sem ler a semana do plano: a faixa do plano fica fechada (sem ler, não usa)', 'plano' in estudo.abertas(AMANHA, pc=True)[1])
S_LIVRE = {'livre': 0.5, 'dias': 1, 'dono_ocupado': False}
caso('perto da virada e sobrando 50%: a faixa do plano abre (os 15% finais são do dono)', estudo.abertas(AMANHA, pc=True, semana=S_LIVRE)[0].get('plano') == '35% da semana sobrando', estudo.abertas(AMANHA, pc=True, semana=S_LIVRE)[0])
caso('o dono usando o plano agora: fechada (eles primeiro)', 'plano' not in estudo.abertas(AMANHA, pc=True, semana=dict(S_LIVRE, dono_ocupado=True))[0])
caso('longe da virada (5 dias): fechada', 'plano' not in estudo.abertas(AMANHA, pc=True, semana=dict(S_LIVRE, dias=5))[0])
caso('PC desligado: a faixa do plano fecha (o Claude Code roda nele)', 'plano' not in estudo.abertas(AMANHA, pc=False, semana=S_LIVRE)[0])
F = []; estudo.poe(F, 'argus', 'por que não entendi a apresentação?', 'dificil', 1); QUEM.clear()
estudo.rodada(F, fazer, AMANHA, pc=True, semana=S_LIVRE)
caso('com a sobra da semana aberta, o difícil vai para o PLANO antes do Claude da API (já está pago e expira)', QUEM.get('argus:dificil', ('',))[0] == 'plano', QUEM)
# P1 · a lista nasce sozinha dos casos (o print da mãe, 08/12 19:50)
import aprende
MAE = [{'id': 'argus-1', 'robo': 'argus', 'pedido': 'Bom dia Argus', 'resposta': 'Bom dia, senhor.', 'veredito': None},
       {'id': 'argus-2', 'robo': 'argus', 'pedido': 'Quero lhe apresentar a minha mãe', 'resposta': 'Não possuo dados sobre sua mãe, senhor. Para registrar ou conferir, preciso que abra a tela correspondente ou forneça detalhes.', 'veredito': None},
       {'id': 'argus-3', 'robo': 'argus', 'pedido': 'Você não entendeu argus, quero apresentar você para a minha mãe', 'resposta': 'Não possuo dados sobre sua mãe, senhor. Para registrar ou conferir, preciso que abra a tela correspondente ou forneça detalhes.', 'veredito': 'ruim', 'porque': 'Você não entendeu argus'}]
caso('"Você não entendeu, Argus" agora é veredito ruim (antes passava)', aprende.julga('Você não entendeu argus, quero apresentar você para a minha mãe') == 'ruim')
F = []; n = estudo.lista(F, MAE)
sinais = sorted(x['de'].split(':')[-1] for x in F)
caso('o caso da mãe vira 3+ itens: o ruim, a REPETIÇÃO e o "não possuo dados"', sinais == ['nao_sei', 'nao_sei', 'repetiu', 'ruim'] and n == 4, sinais)
caso('o ruim e a repetição são difíceis e prioridade 1 (vão para o Claude)', all(x['dificuldade'] == 'dificil' and x['prioridade'] == 1 for x in F if x['de'].endswith((':ruim', ':repetiu'))))
caso('a pergunta do estudo traz o pedido, a resposta e o que o dono disse', any('apresentar você para a minha mãe' in x['pergunta'] and 'Você não entendeu' in x['pergunta'] for x in F))
caso('rodar a lista de novo não duplica', estudo.lista(F, MAE) == 0 and len(F) == 4)
# P3 · estudar UM item: 3 respostas iguais, o trecho existe nas fontes, o exame da área não piora
import aprende; aprende.PASTA = tempfile.mkdtemp(prefix='aprende_')
IT = {'id': 'argus-x', 'area': 'argus', 'pergunta': 'o dono apresentou a mãe: o que fazer?', 'dificuldade': 'dificil'}
FON = lambda it: ['Ficha do Argus: quando o dono apresenta alguém da família, cumprimente com educação e calor; não peça tela nem dados.']
BOA = {'licao': 'Quando o dono apresentar alguém da família, cumprimente com calor, sem pedir tela nem dados.', 'trecho': 'quando o dono apresenta alguém da família, cumprimente com educação e calor', 'certeza': 0.9}
NOTAS = iter([10 / 12, 12 / 12])
r = estudo.faz(IT, 'claude', ('Haiku',), pensa=lambda t: {'resposta': BOA}, exame=lambda a: next(NOTAS), fontes_=FON)
caso('a lição com fonte, 3 vezes igual e a prova melhorou (10 → 12): entra VALENDO', r['estado'] == 'feito' and any(l.get('estado') == 'provada' and 'família' in l['texto'] for l in aprende._le('licoes.jsonl')), r)
caso('a lição guarda a FONTE (o trecho) e de qual item veio', any(l.get('fonte', '').startswith('quando o dono apresenta') and l.get('item') == 'argus-x' for l in aprende._le('licoes.jsonl')))
DIF = iter([{'resposta': BOA}, {'resposta': dict(BOA, licao='Peça a tela correspondente.')}, {'resposta': BOA}])
r = estudo.faz(dict(IT, id='argus-y'), 'groq', ('Groq',), pensa=lambda t: next(DIF), exame=lambda a: 1, fontes_=FON)
caso('as 3 respostas não concordaram: não vira lição', r['estado'] == 'caiu' and 'concordaram' in r['onde_parou'])
r = estudo.faz(dict(IT, id='argus-z'), 'pc', ('PC',), pensa=lambda t: {'resposta': dict(BOA, trecho='o senhor sempre quer ver a tela')}, exame=lambda a: 1, fontes_=FON)
caso('o trecho citado NÃO está nas fontes (inventou): não vira lição', r['estado'] == 'caiu' and 'não está nas fontes' in r['onde_parou'])
NOTAS = iter([12 / 12, 9 / 12])
r = estudo.faz(dict(IT, id='argus-w'), 'claude', ('Haiku',), pensa=lambda t: {'resposta': BOA}, exame=lambda a: next(NOTAS), fontes_=FON)
caso('a prova PIOROU (12 → 9): a lição sai e o item cai', r['estado'] == 'caiu' and not any(l.get('item') == 'argus-w' for l in aprende._le('licoes.jsonl')), r)
r = estudo.faz(dict(IT, id='titan-1', area='titan'), 'groq', ('Groq',), pensa=lambda t: {'resposta': BOA}, exame=lambda a: None, fontes_=FON)
caso('a área sem prova (Titan): a lição fica PENDENTE para o dono', r['estado'] == 'feito' and any(l.get('item') == 'titan-1' and l['estado'] == 'pendente' for l in aprende._le('licoes.jsonl')))
caso('sem fonte de dentro nenhuma: nem pergunta (não inventa)', estudo.faz(IT, 'groq', ('Groq',), pensa=lambda t: 1 / 0, fontes_=lambda it: [])['estado'] == 'caiu')
r = estudo.faz(dict(IT, id='argus-v'), 'groq', ('Groq',), pensa=lambda t: {'resposta': None, 'caminho': ['Groq: pulado (a cota de hoje acabou)']}, fontes_=FON)
caso('a faixa não respondeu (cota): o item VOLTA à fila (pulou), sem contar tentativa', r['estado'] == 'pulou')
# (c) A LIÇÃO NOVA APRIMORA A VELHA · a do DONO manda · as ÁREAS não se misturam (08/12)
aprende.PASTA = tempfile.mkdtemp(prefix='aprende2_')
aprende._grava('licoes.jsonl', [{'robo': 'lulinet', 'texto': 'Ao cliente, responda com cortesia e diga o prazo de entrega.', 'de': 'stella', 'estado': 'provada', 'fonte': 'ficha da Lulinet'}])
FON2 = lambda it: ['Ficha da Lulinet: ao cliente, responda com cortesia, diga o prazo de entrega e o nome da transportadora.']
NOVA = {'licao': 'Ao cliente, responda com cortesia, diga o prazo de entrega e a transportadora.', 'trecho': 'diga o prazo de entrega e o nome da transportadora', 'certeza': 0.9}
JUNTADA = {'licao': 'Ao cliente, responda com cortesia, diga o prazo de entrega e o nome da transportadora.'}
RESP = iter([{'resposta': NOVA}] * 3 + [{'resposta': JUNTADA}])
r = estudo.faz({'id': 'lu-1', 'area': 'lulinet', 'pergunta': 'o que dizer da entrega?'}, 'groq', ('Groq',), pensa=lambda t: next(RESP), exame=lambda a: 1.0, fontes_=FON2)
L = aprende._le('licoes.jsonl')
caso('a parecida da mesma área é APRIMORADA: a nova junta a velha + o novo, a velha sai de uso mas fica guardada', r['estado'] == 'feito' and any(l.get('aprimora', '').startswith('Ao cliente') and l['estado'] == 'provada' for l in L) and any(l['estado'] == 'aprimorada' for l in L), [(l['texto'][:40], l['estado']) for l in L])
aprende._grava('licoes.jsonl', [{'robo': 'lulinet', 'texto': 'Ao cliente, diga o prazo de entrega só depois de conferir o estoque.', 'de': 'dono', 'estado': 'aprovada'}])
RESP = iter([{'resposta': dict(NOVA, licao='Ao cliente, diga o prazo de entrega na hora, sem conferir o estoque.', trecho='diga o prazo de entrega na hora')}] * 3)
r = estudo.faz({'id': 'lu-2', 'area': 'lulinet', 'pergunta': 'quando dizer o prazo?'}, 'groq', ('Groq',), pensa=lambda t: next(RESP), exame=lambda a: 1.0, fontes_=lambda it: ['Ao cliente, diga o prazo de entrega na hora, sem conferir o estoque.'])
caso('bate com uma lição do DONO: a dele manda — a da Stella não entra e o item vai para o dono', r['estado'] == 'dono' and len(aprende._le('licoes.jsonl')) == 1, r)
F3 = [{'id': 'lu-3', 'area': 'lulinet', 'pergunta': 'x', 'dificuldade': 'medio', 'prioridade': 1, 'estado': 'fila', 'tentativas': 0}]
estudo.rodada(F3, lambda i, fx, d: {'estado': 'dono'}, AMANHA, pc=True)
caso('na fila, o item "dono" fica para ele decidir (não insiste)', F3[0]['estado'] == 'dono')
aprende._grava('licoes.jsonl', [{'robo': 'lulinet', 'texto': 'Ao cliente, cortesia sempre.', 'de': 'stella', 'estado': 'provada'},
                                {'robo': 'argus', 'toca': ['titan'], 'texto': 'Preço diferente do aprovado na tela: avise o Titan.', 'de': 'stella', 'estado': 'provada'}])
caso('AS ÁREAS NÃO SE MISTURAM: a lição do atendimento não aparece para o código do app', 'cortesia' not in aprende.licoes('app', 'o botão Salvar') and 'cortesia' in aprende.licoes('lulinet', 'cliente'))
caso('a lição que TOCA outra área (o preço na tela: conferência E finanças) vale para as duas', 'Titan' in aprende.licoes('titan', 'preço') and 'Titan' in aprende.licoes('argus', 'preço'))
aprende._grava('licoes.jsonl', [])
NOT = {'argus': iter([12 / 12, 12 / 12]), 'titan': iter([10 / 12, 8 / 12])}
RESP = iter([{'resposta': dict(BOA, toca=['titan'])}] * 3)
r = estudo.faz(dict(IT, id='argus-t'), 'claude', ('Haiku',), pensa=lambda t: next(RESP), exame=lambda a: next(NOT[a]), fontes_=FON)
caso('a lição que toca o Titan piorou a prova DELE (10 → 8): sai, mesmo sem piorar a do Argus', r['estado'] == 'caiu' and 'titan' in r['onde_parou'] and not aprende._le('licoes.jsonl'), r)
# 08/12 (achado do PC): as notas dos exercícios do Argus caíam na fila (os dois usavam estudo.jsonl na mesma pasta) e o ciclo
# quebrava (KeyError 'area' em estudo.poe). A fila só aceita itens dela; as notas voltam ao placar deles, sem perder nenhuma.
import json as _j
estudo.grava([{'id': 'argus-1', 'area': 'argus', 'pergunta': 'p?', 'dificuldade': 'medio', 'prioridade': 3, 'estado': 'novo', 'de': ''},
              {'em': '2026-12-08T03:00:00', 'exercicio': 'ex-1', 'habilidade': 'tela', 'acertou': True, 'achou': []}])
F2 = estudo.le(); estudo.poe(F2, 'titan', 'nova?')
EX = [_j.loads(l) for l in open(os.path.join(estudo.PASTA, 'exercicios.jsonl'), encoding='utf-8')]
caso('a fila mista não quebra o poe, e a nota do exercício volta ao placar dele (exercicios.jsonl)',
     len(F2) == 2 and all('pergunta' in x for x in F2) and EX and EX[0]['exercicio'] == 'ex-1' and all('pergunta' in x for x in estudo.le()), (F2, EX))
# O CASO COM FATO ESTRANHO não derruba a lista (10/12: derrubava o ciclo inteiro do cérebro desde 08/12 — ela não aprendia nada)
FE = []; CE = [{'id': 'argus-9', 'robo': 'argus', 'pedido': 'onde você está?', 'resposta': 'Estou na nuvem. Conferido.', 'estudar': [{'diz': 'estou na nuvem', 'fonte': None}]}]
n1 = estudo.lista(FE, CE); n2 = estudo.lista(FE, CE)
caso('o caso com fato estranho vira item do estudo (sem estourar) e não entra duas vezes', n1 == 1 and n2 == 0 and 'De onde veio isso' in FE[0]['pergunta'], (n1, n2, FE))
# O ASSUNTO MUDOU (dono 10/12: "se mudar esse estudo, ela reaprende somente esse assunto"): só as lições dele caem e só ele volta à fila
aprende.PASTA = tempfile.mkdtemp(prefix='aprende_mudou_'); estudo.PASTA = tempfile.mkdtemp(prefix='estudo_mudou_'); guarda._VISTO.clear(); guarda.NUVEM = NuvemMentira()
FM = []
i1 = estudo.poe(FM, 'lulinet', 'como funciona a tela descubra seu formato?', 'medio', 2, assunto='descubra seu formato')
i2 = estudo.poe(FM, 'lulinet', 'qual armação combina com rosto redondo?', 'medio', 2, assunto='formato de rosto')
estudo.grava(FM)
def estuda_um(it, licao, trecho):
    return estudo.faz(it, 'groq', ('Groq',), pensa=lambda t: (VISTO.append(t), {'resposta': {'licao': licao, 'trecho': trecho, 'certeza': 0.9}})[1], exame=lambda a: 1.0, fontes_=lambda x: [trecho])
VISTO = []
estuda_um(i1, 'No descubra seu formato o cliente responde três perguntas e vê as armações do rosto dele.', 'o cliente responde três perguntas')
estuda_um(i2, 'Rosto redondo pede armação quadrada ou retangular, que alonga.', 'rosto redondo pede armação quadrada')
for x in FM: x['estado'] = 'feito'
estudo.grava(FM); guarda._VISTO.clear()
aprende.comando('argus', 'Argus, aprende: no descubra seu formato nunca peça foto do cliente')
Ld = aprende._le('licoes.jsonl'); Ld[-1]['assunto'] = 'descubra seu formato'; aprende._grava('licoes.jsonl', Ld)
caso('a lição estudada herda o assunto do item', sorted(l.get('assunto') for l in aprende._le('licoes.jsonl') if l.get('de') == 'stella') == ['descubra seu formato', 'formato de rosto'])
caso('"o que mudou hoje?" continua conversa (não é a ordem)', aprende.comando('argus', 'Argus, o que mudou hoje?') is None and aprende.comando('argus', 'mudou algo hoje?') is None)
r = aprende.comando('argus', 'Argus, mudou: o descubra seu formato virou o provador virtual')
Lm = aprende._le('licoes.jsonl'); Fm = estudo.le()
caso('"mudou: …" aposenta SÓ as lições desse assunto (guardadas, fora de uso)', [l['estado'] for l in Lm if l.get('de') == 'stella' and l['assunto'] == 'descubra seu formato'] == ['aposentada'] and 'três perguntas' not in aprende.licoes('lulinet', 'descubra seu formato'), Lm)
caso('o conhecimento que não mudou (formato de rosto) continua valendo', 'rosto redondo' in aprende.licoes('lulinet', 'rosto redondo').lower() and [x['estado'] for x in Fm if x['assunto'] == 'formato de rosto'] == ['feito'])
caso('só o item desse assunto volta à fila, levando o que mudou', [(x['estado'], 'provador virtual' in x.get('mudou', '')) for x in Fm if x['assunto'] == 'descubra seu formato'] == [('fila', True)], Fm)
caso('a lição que o DONO ensinou não cai sozinha, e ele é avisado', any(l.get('de') == 'dono' and l['estado'] == 'aprovada' for l in Lm) and 'nunca peça foto' in r and 'Aposentei 1' in r, r)
VISTO.clear(); it = next(x for x in Fm if x['assunto'] == 'descubra seu formato')
estuda_um(it, 'No provador virtual o cliente experimenta a armação pela câmera.', 'o cliente experimenta a armação pela câmera')
Ln = aprende._le('licoes.jsonl')
caso('ao reestudar, a pergunta leva o que mudou e a lição nova entra sem se juntar com a aposentada', 'MUDOU' in VISTO[0] and 'provador virtual' in VISTO[0] and any(l['estado'] == 'provada' and 'câmera' in l['texto'] and not l.get('aprimora') for l in Ln) and sum(l['estado'] == 'aposentada' for l in Ln) == 1, Ln)
caso('assunto que ela nunca estudou: diz que não tem, e lista os que tem', 'Não tenho nada estudado' in aprende.comando('argus', 'mudou: a política de troca') and 'formato de rosto' in aprende.comando('argus', 'mudou: a política de troca'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'robos', 'argus', 'estudo')); import exercicio as _ex
caso('o exercício do Argus escreve no placar DELE, nunca no nome da fila do estudo', _ex.ARQ == 'exercicios.jsonl' and _ex.ARQ != os.path.basename(estudo._arq()))
# A BUSCA DO ESTUDO (10/12: a regra existia nos conhecimentos e vinha em 6º de 6 — o estudo procurava pelo MOLDE da pergunta)
_it = {'area': 'argus', 'pergunta': 'Não soube responder "Quero lhe apresentar a minha mãe". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?'}
caso('o estudo procura pela FRASE do caso (o campo busca, ou o que está entre aspas), não pelo molde', estudo.do_que_fala(_it) == 'Quero lhe apresentar a minha mãe' and estudo.do_que_fala(dict(_it, busca='a frase do caso')) == 'a frase do caso')
_F = estudo.fontes(_it)
caso('a regra do SABER vem primeiro ("com pessoas: educado e caloroso")', bool(_F) and 'conhecimentos/01-jeito-de-pensar.md' in _F[0] and 'educado e caloroso' in _F[0])
caso('a história do projeto continua entre as fontes, sem trecho repetido', any('conhecimentos/' not in f.split(']')[0] for f in _F) and len({f.split('] ', 1)[-1] for f in _F}) == len(_F))
_fila = []; estudo.lista(_fila, [{'id': 'c1', 'robo': 'argus', 'pedido': 'Argus, qual o prazo?', 'resposta': 'Não sei, senhor.'}])
caso('o item novo já nasce com o que procurar (a frase do caso)', bool(_fila) and _fila[0].get('busca') == 'Argus, qual o prazo?')
print('\n'.join(casos)); print('prova_estudo: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
