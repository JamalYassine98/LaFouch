# PROVA · O ESTUDO DA STELLA, AS SESSÕES DE ESTUDO (dono 11/12: quem escolhe o motor é a ESCADA; a sessão de estudo nunca usa o Groq): o
# estudo só diz o USO, um item por vez, o Claude repartido pelos dias, o rodízio das áreas, o dono chamou = para.
# Sem rede: o caderno das cotas em memória, a fila numa pasta de mentira, quem estuda é de mentira.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, time, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella/cerebro', L + '/work/stella/memoria', L + '/work/stella/escola']; import cotas, estudo, guarda, escada, placar
placar.ARQ = os.path.join(tempfile.mkdtemp(), 'placar.jsonl')   # o placar da escola numa pasta de mentira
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
_livre = [True]; escada.plano_livre = lambda *a, **k: _livre[0]   # o plano da semana (de mentira): livre / cheio
caso('O ESTUDO SÓ PELO PLANO DA SEMANA (18/12): livre = aberto; cheio = fechado, e diz por quê', estudo.aberto() == (True, 'pelo plano da semana') and (_livre.__setitem__(0, False) or estudo.aberto() == (False, 'o plano da semana não está livre')), estudo.aberto())
_livre[0] = True
F = []
estudo.poe(F, 'argus', 'por que respondi "não possuo dados sobre sua mãe"?', 'dificil', 1, 'caso ruim do dono')
estudo.poe(F, 'titan', 'o câmbio vale o da Lamoneda ou o do banco?', 'medio', 2)
estudo.poe(F, 'argus', 'treinar: a tela Ajustes tem o botão Contas?', 'repetitivo', 3)
caso('o mesmo item não entra duas vezes', estudo.poe(F, 'titan', 'o câmbio vale o da Lamoneda ou o do banco?') is None and len(F) == 3)
QUEM = []
def fazer(it):
    QUEM.append((it['area'] + ':' + it['dificuldade'], estudo.uso(it))); return {'estado': 'feito'}
r = estudo.rodada(F, fazer, T); estudo.rodada(F, fazer, T); estudo.rodada(F, fazer, T)
caso('um item por rodada, o de maior prioridade primeiro', [q for q, _ in QUEM] == ['argus:dificil', 'titan:medio', 'argus:repetitivo'] and r['rodou'] == F[0]['id'], QUEM)
caso('o estudo só diz o USO à escada: o difícil = "estudo difícil", o resto = "estudo"', [u for _, u in QUEM] == ['estudo difícil', 'estudo', 'estudo'], QUEM)
caso('A SESSÃO DE ESTUDO NUNCA USA O GROQ nem o PC (a cota do Groq é a do cliente): os motores do uso são só o Claude',
     all(set(escada.USO[u]) <= {'Haiku', 'Sonnet', 'Opus'} for u in ('estudo', 'estudo difícil')) and escada.USO['estudo difícil'][0] == 'Sonnet', escada.USO)
caso('o estudo não tem mais faixas nem lista de motores (a escada é a única que escolhe)', not any(hasattr(estudo, n) for n in ('FAIXAS', 'PREFERE', 'DEGRAUS', 'abertas', 'pc_vivo')))
caso('a trava antiga saiu inteira (a sobra dos créditos do mês e o sim do dono): nem no estudo nem nas cotas', not any(hasattr(estudo, n) for n in ('orcamento_claude', 'gasto_estudo_hoje', 'SEM_SIM')) and not any(hasattr(cotas, n) for n in ('sobra_estudo', 'resposta_sobra', 'pendencias_do_dono')) and 'estudo_claude_usd' not in cotas.TABELA)
F = []; estudo.poe(F, 'elia', 'o contexto de João 3', 'dificil', 2); QUEM.clear()
_livre[0] = False   # o plano da semana encheu
pode, motivo = estudo.aberto()
r = estudo.rodada(F, fazer, T)
caso('o plano da semana encheu: não estuda, diz por quê e o item fica na fila (não vai ao Groq nem aos créditos)', not pode and 'plano da semana' in motivo and not QUEM and r['fechado'] == motivo and F[0]['estado'] == 'fila', (motivo, r))
AMANHA = T + 86400; _livre[0] = True   # o plano voltou
estudo.rodada(F, fazer, AMANHA)
caso('NADA FICA PRESO: o plano voltou e o item estuda', [q for q, _ in QUEM] == ['elia:dificil'], QUEM)
# o motor fecha no meio do item: volta à fila sem contar tentativa; o exame reprova: volta mais difícil; 3 vezes: fica para o dono
F = []; it = estudo.poe(F, 'lulinet', 'o prazo de entrega para Encarnación', 'repetitivo', 2)
estudo.rodada(F, lambda i: {'estado': 'pulou', 'onde_parou': 'achei a tabela de prazos'}, AMANHA)
caso('o motor fechou no meio: o item volta à fila, guarda onde parou e não conta tentativa', it['estado'] == 'fila' and it['tentativas'] == 0 and it['onde_parou'] == 'achei a tabela de prazos', it)
estudo.rodada(F, lambda i: {'estado': 'caiu'}, AMANHA)
caso('a lição piorou a prova: volta MAIS difícil (repetitivo → médio)', it['estado'] == 'fila' and it['dificuldade'] == 'medio' and it['tentativas'] == 1, it)
estudo.rodada(F, lambda i: {'estado': 'caiu'}, AMANHA); estudo.rodada(F, lambda i: {'estado': 'caiu'}, AMANHA)
caso('3 vezes reprovada: fica para o dono olhar (não insiste para sempre)', it['estado'] == 'dono', it)
# o rodízio: com a mesma prioridade, a área que estudou há mais tempo vai primeiro
F = [{'id': 'a1', 'area': 'argus', 'pergunta': 'x', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'feito', 'quando': T + 50},
     {'id': 'a2', 'area': 'argus', 'pergunta': 'y', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'fila', 'tentativas': 0},
     {'id': 't1', 'area': 'titan', 'pergunta': 'z', 'dificuldade': 'medio', 'prioridade': 2, 'estado': 'fila', 'tentativas': 0}]
caso('o rodízio: o Titan (que não estudou) vai antes do Argus (que acabou de estudar)', estudo.escolhe(F)['id'] == 't1')
F = []; estudo.poe(F, 'argus', 'x', 'medio')
r = estudo.rodada(F, fazer, AMANHA, dono_chamou=lambda: True)
caso('o dono chamou: o estudo para na hora e nada roda', not r['rodou'] and F[0]['estado'] == 'fila')
_livre[0] = False; _bolso = escada.bolso; _pagou = []; escada.bolso = lambda *a, **k: (_pagou.append(1), 'mes')[1]; _r = escada.pensa('{}', uso='estudo'); escada.bolso = _bolso; _livre[0] = True
caso('na ESCADA o estudo paga só pelo plano: cheio, todo degrau é pulado e os créditos do mês nem são consultados (a reserva nunca)', _r['resposta'] is None and not _pagou and _r['caminho'] and all('o estudo só usa o plano da semana' in c for c in _r['caminho']), _r['caminho'])
# estuda() inteiro: guarda a fila na nuvem a cada rodada e diz por que parou
cotas.poe_plano('max', 12, 10); estudo.muda(lambda _: []); F = estudo.le(); estudo.poe(F, 'argus', 'a', 'medio'); estudo.poe(F, 'titan', 'b', 'repetitivo'); estudo.muda(lambda _: F)
r = estudo.estuda(fazer, AMANHA + 86400)
caso('estuda(): acaba a fila e guarda tudo na nuvem do cérebro', r['fim'] == 'a fila acabou' and all(x['estado'] == 'feito' for x in guarda.NUVEM.d[('stellaAprendizado', 'estudo')]), r['fim'])
F = estudo.le(); estudo.poe(F, 'semp', 'c', 'dificil'); estudo.muda(lambda _: F); _livre[0] = False
r = estudo.estuda(fazer, AMANHA + 86400); _livre[0] = True
caso('não pode estudar (o plano cheio): para, guarda o item na fila e diz o porquê', r['fim'].startswith('o estudo não pode agora') and 'plano da semana' in r['fim'] and estudo.le()[-1]['estado'] == 'fila', r['fim'])
cotas.poe_plano('max', 12, 10)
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
# F3 (dono 14/12 09:32): o MISTO vai ao estudo, com a pergunta do que faltou; sem veredito, não
_FM = []; estudo.lista(_FM, [{'id': 'm1', 'robo': 'argus', 'pedido': 'Argus, resume os avisos', 'resposta': 'Dois avisos, senhor.', 'veredito': 'misto', 'porque': 'obrigado, mas faltou o terceiro'},
                             {'id': 'm2', 'robo': 'argus', 'pedido': 'Argus, bom dia', 'resposta': 'Bom dia, senhor.'}])
caso('o misto vai ao estudo (o que faltou), o caso sem veredito não', [x.get('de') for x in _FM] == ['caso:m1:misto'] and 'o que faltou' in _FM[0]['pergunta'])
# P3 · estudar UM item: 3 respostas iguais, o trecho existe nas fontes, o exame da área não piora
def faz_e_entra(it, pensa=None, exame=None, fontes_=None, guarda=None):   # o caminho inteiro da REGRA (19/12): o Estuda acha (fica na folha) e o entra a põe na memória — a PROVA antes de entrar é da escola (prova_entrada.py)
    r = estudo.faz(it, pensa=pensa, fontes_=fontes_)
    return estudo.entra(dict(it, novo=dict(r['novo'], guarda=guarda))) if r['estado'] == 'folha' else r   # guarda = o que o PROFESSOR decidiu ao ler a folha (19/12: ninguém junta sozinho)
import aprende; aprende.PASTA = os.path.join(tempfile.mkdtemp(prefix='aprende_'), 'aprendizado')
IT = {'id': 'argus-x', 'area': 'argus', 'pergunta': 'o dono apresentou a mãe: o que fazer?', 'dificuldade': 'dificil'}
FON = lambda it: ['Ficha do Argus: quando o dono apresenta alguém da família, cumprimente com educação e calor; não peça tela nem dados.']
BOA = {'licao': 'Quando o dono apresentar alguém da família, cumprimente com calor, sem pedir tela nem dados.', 'trecho': 'quando o dono apresenta alguém da família, cumprimente com educação e calor', 'certeza': 0.9}
NOTAS = iter([10 / 12, 12 / 12])
_r = estudo.faz(IT, pensa=lambda t: {'resposta': BOA}, fontes_=FON)
caso('A FOLHA (19/12): a regra que o Estuda acha NÃO entra na memória — volta "folha" com o novo (regra, o carimbo stella, o texto, a fonte)', _r['estado'] == 'folha' and _r['novo']['tipo'] == 'regra' and _r['novo']['de'] == 'stella' and 'família' in _r['novo']['texto'] and _r['novo']['fonte'].startswith('quando o dono apresenta') and not aprende._le('licoes.jsonl'), _r)
_FF = [dict(IT, prioridade=1, estado='fila', tentativas=0, assunto='a mãe')]; estudo.rodada(_FF, lambda it: estudo.faz(it, pensa=lambda t: {'resposta': BOA}, fontes_=FON), AMANHA)
caso('A FOLHA: na fila o item fica em "folha" com o novo, a folha() o mostra e o Estuda não o pega de novo', _FF[0]['estado'] == 'folha' and estudo.folha(_FF) == _FF and estudo.escolhe(_FF) is None and not aprende._le('licoes.jsonl'), _FF)
estudo.muda(lambda _: _FF); _m = estudo.mudou('a mãe', 'mudou'); _FF = estudo.le()
caso('A FOLHA: o assunto mudou — o que esperava na folha volta à fila sem o novo', [x['id'] for x in _m['voltam']] == ['argus-x'] and _FF[0]['estado'] == 'fila' and 'novo' not in _FF[0] and not estudo.folha(_FF), _FF)
estudo.muda(lambda _: [])
r = faz_e_entra(IT, pensa=lambda t: {'resposta': BOA}, exame=lambda a: next(NOTAS), fontes_=FON)
caso('a lição com fonte e 3 vezes igual: pelo entra, fica VALENDO (a prova antes de entrar é da escola: prova_entrada)', r['estado'] == 'feito' and any(l.get('estado') == 'provada' and 'família' in l['texto'] for l in aprende._le('licoes.jsonl')), r)
caso('a lição guarda a FONTE (o trecho) e de qual item veio', any(l.get('fonte', '').startswith('quando o dono apresenta') and l.get('item') == 'argus-x' for l in aprende._le('licoes.jsonl')))
DIF = iter([{'resposta': BOA}, {'resposta': dict(BOA, licao='Peça a tela correspondente.')}, {'resposta': BOA}])
r = faz_e_entra(dict(IT, id='argus-y'), pensa=lambda t: next(DIF), exame=lambda a: 1, fontes_=FON)
caso('as 3 respostas não disseram a mesma coisa: não vira lição', r['estado'] == 'caiu' and 'mesma coisa' in r['onde_parou'])
# O MOLDE 1b (dono 12/12 05:32 "Sim"): as 3 dizem A MESMA COISA com palavras diferentes — concordam (antes: só letra por letra, e 108 de 109 caíam)
OUT = iter([{'resposta': BOA}, {'resposta': dict(BOA, licao='Quando o dono apresentar alguém da família: cumprimente com calor; não peça tela nem dados.')},
            {'resposta': dict(BOA, licao='Cumprimente com calor quando o dono apresentar alguém da família, sem pedir dados nem tela.')},
            {'resposta': {'licao': BOA['licao']}}])   # (a 4ª: juntar com a lição parecida que já existe)
r = faz_e_entra(dict(IT, id='argus-z'), pensa=lambda t: next(OUT), exame=lambda a: 1, fontes_=FON)
caso('as 3 dizem a mesma coisa com outras palavras: concordam (o molde 1b)', 'mesma coisa' not in (r.get('onde_parou') or ''), r)
r = faz_e_entra(dict(IT, id='argus-z'), pensa=lambda t: {'resposta': dict(BOA, trecho='o senhor sempre quer ver a tela')}, exame=lambda a: 1, fontes_=FON)
caso('o trecho citado NÃO está nas fontes (inventou): não vira lição', r['estado'] == 'caiu' and 'não está nas fontes' in r['onde_parou'])
caso('sem fonte de dentro nenhuma: nem pergunta (não inventa)', estudo.faz(IT, pensa=lambda t: 1 / 0, fontes_=lambda it: [])['estado'] == 'caiu')
r = estudo.faz(dict(IT, id='argus-v'), pensa=lambda t: {'resposta': None, 'caminho': ['Groq: pulado (a cota de hoje acabou)']}, fontes_=FON)
caso('o motor não respondeu (cota): o item VOLTA à fila (pulou), sem contar tentativa', r['estado'] == 'pulou')
# (c) A LIÇÃO NOVA APRIMORA A VELHA · a do DONO manda · as ÁREAS não se misturam (08/12)
aprende.PASTA = os.path.join(tempfile.mkdtemp(prefix='aprende2_'), 'aprendizado')
aprende._muda('licoes.jsonl', lambda _: [{'robo': 'lulinet', 'texto': 'Ao cliente, responda com cortesia e diga o prazo de entrega.', 'de': 'stella', 'estado': 'provada', 'fonte': 'ficha da Lulinet'}])
FON2 = lambda it: ['Ficha da Lulinet: ao cliente, responda com cortesia, diga o prazo de entrega e o nome da transportadora.']
NOVA = {'licao': 'Ao cliente, responda com cortesia, diga o prazo de entrega e a transportadora.', 'trecho': 'diga o prazo de entrega e o nome da transportadora', 'certeza': 0.9}
JUNTADA = {'licao': 'Ao cliente, responda com cortesia, diga o prazo de entrega e o nome da transportadora.'}
RESP = iter([{'resposta': NOVA}] * 3)
r = faz_e_entra({'id': 'lu-1', 'area': 'lulinet', 'pergunta': 'o que dizer da entrega?'}, pensa=lambda t: next(RESP), exame=lambda a: 1.0, fontes_=FON2, guarda={'regra': 3, 'texto': JUNTADA['licao']})
L = aprende._le('licoes.jsonl')
caso('a parecida da mesma área é APRIMORADA: o professor escreve a regra única (a velha + o novo) e ela SUBSTITUI a velha (apagada: 19/12)', r['estado'] == 'feito' and any(l.get('aprimora', '').startswith('Ao cliente') and l['estado'] == 'provada' for l in L) and len(L) == 1, [(l['texto'][:40], l['estado']) for l in L])
aprende._muda('licoes.jsonl', lambda _: [{'robo': 'lulinet', 'texto': 'Ao cliente, diga o prazo de entrega só depois de conferir o estoque.', 'de': 'dono', 'estado': 'aprovada'}])
RESP = iter([{'resposta': dict(NOVA, licao='Ao cliente, diga o prazo de entrega na hora, sem conferir o estoque.', trecho='diga o prazo de entrega na hora')}] * 3)
r = faz_e_entra({'id': 'lu-2', 'area': 'lulinet', 'pergunta': 'quando dizer o prazo?'}, pensa=lambda t: next(RESP), exame=lambda a: 1.0, fontes_=lambda it: ['Ao cliente, diga o prazo de entrega na hora, sem conferir o estoque.'], guarda={'regra': 3, 'texto': 'Ao cliente, diga o prazo.'})
caso('bate com uma lição do DONO: a dele manda — a da Stella não entra e o item vai para o dono', r['estado'] == 'dono' and len(aprende._le('licoes.jsonl')) == 1, r)
F3 = [{'id': 'lu-3', 'area': 'lulinet', 'pergunta': 'x', 'dificuldade': 'medio', 'prioridade': 1, 'estado': 'fila', 'tentativas': 0}]
estudo.rodada(F3, lambda i: {'estado': 'dono'}, AMANHA)
caso('na fila, o item "dono" fica para ele decidir (não insiste)', F3[0]['estado'] == 'dono')
aprende._muda('licoes.jsonl', lambda _: [{'robo': 'lulinet', 'texto': 'Ao cliente, cortesia sempre.', 'de': 'stella', 'estado': 'provada'},
                                {'robo': 'argus', 'toca': ['titan'], 'texto': 'Preço diferente do aprovado na tela: avise o Titan.', 'de': 'stella', 'estado': 'provada'}])
caso('AS ÁREAS NÃO SE MISTURAM: a lição do atendimento não aparece para o código do app', 'cortesia' not in aprende.licoes('app', 'o botão Salvar', quem='dono') and 'cortesia' in aprende.licoes('lulinet', 'cliente', quem='dono'))
caso('a lição que TOCA outra área (o preço na tela: conferência E finanças) vale para as duas', 'Titan' in aprende.licoes('titan', 'preço', quem='dono') and 'Titan' in aprende.licoes('argus', 'preço', quem='dono'))
aprende._muda('licoes.jsonl', lambda _: [])
# 08/12 (achado do PC): as notas dos exercícios do Argus caíam na fila (os dois usavam estudo.jsonl na mesma pasta) e o ciclo
# quebrava (KeyError 'area' em estudo.poe). A fila só aceita itens dela; as notas voltam ao placar deles, sem perder nenhuma.
import json as _j
estudo.muda(lambda _: [{'id': 'argus-1', 'area': 'argus', 'pergunta': 'p?', 'dificuldade': 'medio', 'prioridade': 3, 'estado': 'novo', 'de': ''},
              {'em': '2026-12-08T03:00:00', 'exercicio': 'ex-1', 'habilidade': 'tela', 'acertou': True, 'achou': []}])
F2 = estudo.le(); estudo.poe(F2, 'titan', 'nova?')
EX = placar.linhas('exercicio')
caso('a fila mista não quebra o poe, e a nota do exercício volta ao placar da escola (de "exercicio")',
     len(F2) == 2 and all('pergunta' in x for x in F2) and EX and EX[0]['exercicio'] == 'ex-1' and all('pergunta' in x for x in estudo.le()), (F2, EX))
# O CASO COM FATO ESTRANHO não derruba a lista (10/12: derrubava o ciclo inteiro do cérebro desde 08/12 — ela não aprendia nada)
FE = []; CE = [{'id': 'argus-9', 'robo': 'argus', 'pedido': 'onde você está?', 'resposta': 'Estou na nuvem. Conferido.', 'estudar': [{'diz': 'estou na nuvem', 'fonte': None}]}]
n1 = estudo.lista(FE, CE); n2 = estudo.lista(FE, CE)
caso('o caso com fato estranho vira item do estudo (sem estourar) e não entra duas vezes', n1 == 1 and n2 == 0 and 'De onde veio isso' in FE[0]['pergunta'], (n1, n2, FE))
# O ASSUNTO MUDOU (dono 10/12: "se mudar esse estudo, ela reaprende somente esse assunto"): só as lições dele caem e só ele volta à fila
aprende.PASTA = os.path.join(tempfile.mkdtemp(prefix='aprende_mudou_'), 'aprendizado'); estudo.PASTA = tempfile.mkdtemp(prefix='estudo_mudou_'); guarda._VISTO.clear(); guarda.NUVEM = NuvemMentira()
FM = []
i1 = estudo.poe(FM, 'lulinet', 'como funciona a tela descubra seu formato?', 'medio', 2, assunto='descubra seu formato')
i2 = estudo.poe(FM, 'lulinet', 'qual armação combina com rosto redondo?', 'medio', 2, assunto='formato de rosto')
estudo.muda(lambda _: FM)
def estuda_um(it, licao, trecho):
    return faz_e_entra(it, pensa=lambda t: (VISTO.append(t), {'resposta': {'licao': licao, 'trecho': trecho, 'certeza': 0.9}})[1], exame=lambda a: 1.0, fontes_=lambda x: [trecho])
VISTO = []
estuda_um(i1, 'No descubra seu formato o cliente responde três perguntas e vê as armações do rosto dele.', 'o cliente responde três perguntas')
estuda_um(i2, 'Rosto redondo pede armação quadrada ou retangular, que alonga.', 'rosto redondo pede armação quadrada')
for x in FM: x['estado'] = 'feito'
estudo.muda(lambda _: FM); guarda._VISTO.clear()
aprende.comando('argus', 'Argus, aprende: no descubra seu formato nunca peça foto do cliente')
Ld = aprende._le('licoes.jsonl'); Ld[-1]['assunto'] = 'descubra seu formato'; aprende._muda('licoes.jsonl', lambda _: Ld)
caso('a lição estudada herda o assunto do item', sorted(l.get('assunto') for l in aprende._le('licoes.jsonl') if l.get('de') == 'stella') == ['descubra seu formato', 'formato de rosto'])
caso('"o que mudou hoje?" continua conversa (não é a ordem)', aprende.comando('argus', 'Argus, o que mudou hoje?') is None and aprende.comando('argus', 'mudou algo hoje?') is None)
r = aprende.comando('argus', 'Argus, mudou: o descubra seu formato virou o provador virtual')
Lm = aprende._le('licoes.jsonl'); Fm = estudo.le()
caso('"mudou: …" aposenta SÓ as lições desse assunto (guardadas, fora de uso)', [l['estado'] for l in Lm if l.get('de') == 'stella' and l['assunto'] == 'descubra seu formato'] == ['aposentada'] and 'três perguntas' not in aprende.licoes('lulinet', 'descubra seu formato', quem='dono'), Lm)
caso('o conhecimento que não mudou (formato de rosto) continua valendo', 'rosto redondo' in aprende.licoes('lulinet', 'rosto redondo', quem='dono').lower() and [x['estado'] for x in Fm if x['assunto'] == 'formato de rosto'] == ['feito'])
caso('só o item desse assunto volta à fila, levando o que mudou', [(x['estado'], 'provador virtual' in x.get('mudou', '')) for x in Fm if x['assunto'] == 'descubra seu formato'] == [('fila', True)], Fm)
caso('a lição que o DONO ensinou não cai sozinha, e ele é avisado', any(l.get('de') == 'dono' and l['estado'] == 'aprovada' for l in Lm) and 'nunca peça foto' in r and 'Aposentei 1' in r, r)
VISTO.clear(); it = next(x for x in Fm if x['assunto'] == 'descubra seu formato')
estuda_um(it, 'No provador virtual o cliente experimenta a armação pela câmera.', 'o cliente experimenta a armação pela câmera')
Ln = aprende._le('licoes.jsonl')
caso('ao reestudar, a pergunta leva o que mudou e a lição nova entra sem se juntar com a aposentada', 'MUDOU' in VISTO[0] and 'provador virtual' in VISTO[0] and any(l['estado'] == 'provada' and 'câmera' in l['texto'] and not l.get('aprimora') for l in Ln) and sum(l['estado'] == 'aposentada' for l in Ln) == 1, Ln)
caso('assunto que ela nunca estudou: diz que não tem, e lista os que tem', 'Não tenho nada estudado' in aprende.comando('argus', 'mudou: a política de troca') and 'formato de rosto' in aprende.comando('argus', 'mudou: a política de troca'))
import exercicio as _ex; _antes = len(estudo.le())
_ex.placar(tempfile.mkdtemp(), {'id': 'ex-prova', 'habilidade': 'ler tela'}, True, [])
caso('o exercício do Argus anota no PLACAR DA ESCOLA (de "exercicio"), nunca na fila do estudo', any(x.get('exercicio') == 'ex-prova' for x in placar.linhas('exercicio')) and len(estudo.le()) == _antes)
# A BUSCA DO ESTUDO (10/12: a regra existia nos conhecimentos e vinha em 6º de 6 — o estudo procurava pelo MOLDE da pergunta)
_it = {'area': 'argus', 'pergunta': 'Não soube responder "Quero lhe apresentar a minha mãe". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?'}
caso('o estudo procura pela FRASE do caso (o campo busca, ou o que está entre aspas), não pelo molde', estudo.do_que_fala(_it) == 'Quero lhe apresentar a minha mãe' and estudo.do_que_fala(dict(_it, busca='a frase do caso')) == 'a frase do caso')
_F = estudo.fontes(_it)
caso('a regra do SABER vem primeiro ("com pessoas: educado e caloroso")', bool(_F) and 'conhecimentos/01-jeito-de-pensar.md' in _F[0] and 'educado e caloroso' in _F[0])
caso('a história do projeto continua entre as fontes, sem trecho repetido', any('conhecimentos/' not in f.split(']')[0] for f in _F) and len({f.split('] ', 1)[-1] for f in _F}) == len(_F))
_fila = []; estudo.lista(_fila, [{'id': 'c1', 'robo': 'argus', 'pedido': 'Argus, qual o prazo?', 'resposta': 'Não sei, senhor.'}])
caso('o item novo já nasce com o que procurar (a frase do caso)', bool(_fila) and _fila[0].get('busca') == 'Argus, qual o prazo?')
# O MOLDE 1c–1d (dono 12/12 05:32 "Sim") + A COLHEITA NA MEMÓRIA (12/12): o item 'frase' → a situação vira FICHA e as respostas lições COLHIDAS,
# a trava do fato tira o número e o que afirma; a colhida só vale como resposta pronta; o que a memória não decide vai ao Estuda
aprende.PASTA = os.path.join(tempfile.mkdtemp(prefix='aprende_frase_'), 'aprendizado'); estudo.PASTA = tempfile.mkdtemp(prefix='estudo_frase_'); guarda._VISTO.clear(); guarda.NUVEM = NuvemMentira()
_fr = estudo.poe([], 'todos', 'cumprimentar de manhã', tipo='frase', assunto='bom dia'); _fr['lingua'] = 'es'; _fr['para'] = 'dono'; _fr['situacao'] = 'bom-dia'
_J = {'jeitos': ['buenos días', 'buen día {robo}'], 'respostas': ['Buenos días, señor.', 'Buen día, señor, a sus órdenes.', 'Son las 8, señor.', 'El pedido ya salió, señor.']}
_rf = estudo.faz(_fr, pensa=lambda t: {'resposta': _J})
caso('A FOLHA: a FRASE estudada não entra na memória — espera na folha com os jeitos e as respostas (o carimbo stella)', _rf['estado'] == 'folha' and _rf['novo']['tipo'] == 'frase' and _rf['novo']['de'] == 'stella' and _rf['novo']['colhido']['respostas'] and not aprende.fichas(), _rf)
r = faz_e_entra(_fr, pensa=lambda t: {'resposta': _J})
_A = [a for a in aprende.fichas() if a.get('de') == 'colheita']; _L = [l for l in aprende._le('licoes.jsonl') if l.get('de') == 'colheita']
caso('o item frase vira uma FICHA na memória, com os jeitos como nomes (sem o "{robo}") e as etiquetas', r['estado'] == 'feito' and len(_A) == 1 and set(_A[0]['nomes']) == {'buenos días', 'buen día'} and _A[0]['lingua'] == 'es' and _A[0]['para'] == 'dono', (r, _A))
caso('a trava do fato (em espanhol também) tira o número e o que afirma; fica a cortesia, como lição COLHIDA', sorted(l['resposta'] for l in _L) == ['Buen día, señor, a sus órdenes.', 'Buenos días, señor.'] and all(l['estado'] == 'colhida' for l in _L), _L)
caso('a colhida não vai ao texto do motor nem conta como lição valendo', 'Buenos' not in aprende.para_o_cerebro('argus', 'buenos días', conta=False, quem='dono') and not any(l.get('de') == 'colheita' for l in aprende._valendo('argus')))
caso('mas responde como resposta pronta (a de todos, com as palavras dela)', (aprende.pronta('argus', 'buenos días', conta=False, quem='dono') or {}).get('resposta') in ('Buenos días, señor.', 'Buen día, señor, a sus órdenes.'))
estudo.junta_colhido([dict(_fr, colhido={'jeitos': ['buen día', 'buenas'], 'respostas': ['Buenos días, señor.']})])
_A = [a for a in aprende.fichas() if a.get('de') == 'colheita']
caso('a mesma situação colhida de novo SOMA o que é novo, sem repetir', len(_A) == 1 and set(_A[0]['nomes']) == {'buenos días', 'buen día', 'buenas'} and len([l for l in aprende._le('licoes.jsonl') if l.get('de') == 'colheita']) == 2, _A)
_P = tempfile.mkdtemp(prefix='juntado_'); os.makedirs(os.path.join(_P, 'todos')); os.makedirs(os.path.join(_P, 'estudo')); os.makedirs(os.path.join(_P, 'lulinet'))
_lin = lambda **k: _j.dumps(dict({'categoria': 'datas', 'lingua': 'pt', 'para': 'dono', 'respostas': ['Feliz Natal, senhor.']}, **k), ensure_ascii=False) + '\n'
open(os.path.join(_P, 'todos', 'datas.jsonl'), 'w', encoding='utf-8').write(_lin(oficio='todos', situacao='feliz-natal', jeitos=['feliz natal']) + _lin(oficio='todos', situacao='ano-novo', jeitos=['feliz ano novo', 'boas festas'], respostas=['Feliz ano novo, senhor.'])
    + _lin(oficio='todos', situacao='feliz-festas', jeitos=['feliz natal e ano novo', 'boas festas'], respostas=['Boas festas, senhor.']) + _lin(oficio='todos', situacao='sem-nome', categoria='sem-etiqueta', jeitos=['xyz']) + _lin(oficio='todos', situacao='ver-isso', jeitos=['abc'], ao_dono=True))
open(os.path.join(_P, 'lulinet', 'trabalho.jsonl'), 'w', encoding='utf-8').write(_lin(oficio='lulinet', situacao='cliente-feliz-natal', lingua='es', para='cliente', assunto='desea feliz navidad', jeitos=['feliz navidad', 'feliz ano novo'], respostas=['¡Feliz Navidad! ¿En qué le ayudo?']))
open(os.path.join(_P, 'estudo', 'argus.jsonl'), 'w', encoding='utf-8').write('{"id": "x", "veredito": "fonte"}\n')
_r = estudo.junta_colheita(_P); _f = estudo.le()
caso('a colheita juntada entra na memória (os vereditos do estudo não): 4 fichas, uma lição por resposta', _r['fichas'] == 4 and _r['licoes'] == 4, _r)
caso('o jeito em duas situações do mesmo ofício, língua e para quem ("boas festas") não vira nome: vai ao Estuda como dúvida', not any('boas festas' in a['nomes'] for a in aprende.fichas()) and any(x.get('estado') == 'duvida' and x.get('jeito') == 'boas festas' for x in _f), [x.get('pergunta') for x in _f])
caso('a situação sem etiqueta vai ao Estuda como dúvida; a marcada para o dono, como "dono" — nenhuma entra na memória', any(x.get('estado') == 'duvida' and 'sem-nome' in x['pergunta'] for x in _f) and any(x.get('estado') == 'dono' and 'ver-isso' in x['pergunta'] for x in _f) and not any('sem-nome' in a['assunto'] or 'ver-isso' in a['assunto'] for a in aprende.fichas()))
caso('o Argus acha a de todos; o jeito em outra língua ("feliz ano novo" na ficha em espanhol da Luna) não é dúvida da portuguesa', (aprende.pronta('argus', 'feliz natal', conta=False, quem='dono') or {}).get('resposta') == 'Feliz Natal, senhor.' and 'feliz ano novo' in next(a for a in aprende.fichas() if a['assunto'].startswith('ano-novo'))['nomes'])
caso('a ficha guarda O ASSUNTO EM PALAVRAS da colheita (o que a escola mostra ao Intelecto); o nome dela continua o nome', (lambda f: f.get('em_palavras') == 'desea feliz navidad' and f['assunto'].startswith('cliente-feliz-natal ('))(next(a for a in aprende.fichas() if a.get('situacao') == 'cliente-feliz-natal')) and not next(a for a in aprende.fichas() if a.get('situacao') == 'feliz-natal').get('em_palavras'))
caso('para o cliente (o site, a visita), só o que é para o cliente', (aprende.pronta('lulinet', '¡Feliz Navidad!', conta=False, quem='cliente') or {}).get('resposta') == '¡Feliz Navidad! ¿En qué le ayudo?' and aprende.pronta('lulinet', 'feliz natal', conta=False, quem='cliente') is None)
_P2 = tempfile.mkdtemp(prefix='juntado_marca_'); os.makedirs(os.path.join(_P2, 'argus'))
open(os.path.join(_P2, 'argus', 'trabalho.jsonl'), 'w', encoding='utf-8').write(_lin(oficio='argus', situacao='publicar-no-teste-p1', categoria='trabalho', jeitos=['sobe pro teste p1'], respostas=['Subindo, senhor.'], resolve={'por': 'sessao', 'de': 'professor'}))
estudo.junta_colheita(_P2)
caso('a junção leva a marca "o que resolve" da colheita à ficha (15/12: a lista de campos a deixava de fora)', aprende.resolve_de(next(a for a in aprende.fichas() if a['assunto'].startswith('publicar-no-teste-p1'))) == ('sessao', None))
caso('as dúvidas e as marcadas ficam fora da roda do estudo', estudo.escolhe(_f) is None or estudo.escolhe(_f).get('de') != 'colheita')
# A DÚVIDA DO INTELECTO VIRA AULA (dono 14/12 23:56–15/12 00:01): o caso com a dúvida (as duas fichas) → o item "é a X ou a Y?" →
# a escada responde 3 vezes → a frase vira jeito da certa e "não é" da outra (aprende.ensina_gaveta, o mesmo caminho do veredito do dono)
_X, _Y = next(a['assunto'] for a in aprende.fichas() if a['assunto'].startswith('feliz-natal')), next(a['assunto'] for a in aprende.fichas() if a['assunto'].startswith('ano-novo'))
_FD = []; estudo.lista(_FD, [{'id': 'h1', 'robo': 'argus', 'pedido': 'Argus, natalzinho chegando', 'resposta': 'Que bom, senhor.', 'hesitou': [_X, _Y]}])
_it = next((x for x in _FD if x.get('de') == 'caso:h1:hesitou'), None)
caso('a dúvida do intelecto (o caso com as duas fichas) vira o item "é a X ou a Y?" do Estuda', bool(_it) and _it['tipo'] == 'frase' and _it['jeito'] == 'natalzinho chegando' and _it['fichas'] == [_X, _Y] and _it['estado'] == 'fila', _FD)
_conta = aprende.aulas_pendentes()
caso('as 3 respostas discordam: o dono decide', estudo.faz(_it, pensa=(lambda R: lambda t: next(R))(iter([{'certa': 1}, {'certa': 2}, {'certa': 1}])))['estado'] == 'dono')
_rg = estudo.faz(_it, pensa=lambda t: {'certa': 1, 'porque': 'fala do Natal, não do ano novo'})
caso('A FOLHA: a DÚVIDA respondida não vira aula na hora — espera na folha com a frase, a certa e as que não são', _rg['estado'] == 'folha' and _rg['novo']['tipo'] == 'gaveta' and _rg['novo']['jeito'] == _it['jeito'] and bool(_rg['novo']['certa']) and bool(_rg['novo']['nao']), _rg)
_r = faz_e_entra(_it, pensa=lambda t: {'certa': 1, 'porque': 'fala do Natal, não do ano novo'})
_A = aprende.fichas(); _fx, _fy = aprende._ficha(_A, _X), aprende._ficha(_A, _Y)
caso('as 3 concordam: a frase vira jeito da certa e "não é" da outra — a aula volta ao intelecto', _r['estado'] == 'feito' and 'natalzinho chegando' in _fx['nomes'] and 'natalzinho chegando' in (_fy.get('nao_e') or []), _r)
caso('as aulas da conversa contam (o motivo do estudo do Intelecto) e zeram quando ele estuda', aprende.aulas_pendentes() == _conta + 2 and (aprende.aulas_estudadas() or aprende.aulas_pendentes() == 0))
# "É ESTA OU NENHUMA?" (dono 18/12): a dúvida de UMA ficha também vira item; o "nenhuma" (0) ensina o "parece mas não é"
_FD = []; estudo.lista(_FD, [{'id': 'h2', 'robo': 'argus', 'pedido': 'Argus, que calor hoje', 'resposta': 'Pois é, senhor.', 'hesitou': [_X]}])
_it = next((x for x in _FD if x.get('de') == 'caso:h2:hesitou'), None)
caso('a dúvida de UMA ficha vira o item "é ela ou nenhuma?" do Estuda', bool(_it) and _it['fichas'] == [_X] and _it['jeito'] == 'que calor hoje' and 'nenhuma' in _it['pergunta'], _FD)
_r = faz_e_entra(_it, pensa=lambda t: {'certa': 0, 'porque': 'fala do tempo, não do Natal'})
caso('as 3 dizem "nenhuma": a frase vira "parece mas não é" da ficha da dúvida', _r['estado'] == 'feito' and 'que calor hoje' in (aprende._ficha(aprende.fichas(), _X).get('nao_e') or []) and 'que calor hoje' not in aprende._ficha(aprende.fichas(), _X)['nomes'], _r)
print('\n'.join(casos)); print('prova_estudo: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
