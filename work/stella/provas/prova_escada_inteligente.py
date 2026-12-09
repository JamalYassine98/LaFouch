# PROVA · A ESCADA INTELIGENTE (08/12, work/esbocos/escada-inteligente; dono: "ele decide exatamente o que precisa"; "aproveita os
# níveis anteriores como suporte"; "rotas de maior eficiência — o menor gasto para os mesmos resultados"). Tudo de mentira, sem gastar.
import os, sys, tempfile, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas, escada, guarda
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); escada._ARQ_ROT = tempfile.mkdtemp(); guarda._VISTO.clear()
_T = tempfile.mkdtemp(); escada._saude_arq = lambda: os.path.join(_T, 'saude.jsonl')
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 1, 10)
os.environ['GROQ_API_KEY'] = 'mentira'; os.environ['ANTHROPIC_API_KEY'] = 'mentira'
escada.SORTE = lambda: 1.0   # sem a amostra da auditoria (o teste fica certo)
CH, PERG = [], []
RESP = {}
def falso(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome']); PERG.append(texto)
    j = RESP[d['nome']]; j = j(texto) if callable(j) else j
    return json.dumps(j), ((escada.pedacos(texto), 50) if d.get('usd_mtok') else None)
escada._pergunta_degrau = falso
mesma = lambda a, b: a.get('resposta') == b.get('resposta')
serve = lambda j: isinstance(j.get('consulta'), dict) or float(j.get('certeza', 1)) >= 0.7
def roda(**r):
    RESP.clear(); RESP.update(r); CH.clear(); PERG.clear(); escada._SAUDE.clear()
# 1 · a triagem dá o peso (grátis, pelo código)
P = [escada.peso(m) for m in ('Argus, falta muito?', 'Argus, por que o Salvar some na tela Ajustes?', 'Argus, escreve a função em python', 'Argus, o que faz o botão +?')]
caso('o peso: simples · pesado · muito · normal', P == ['simples', 'pesado', 'muito', 'normal'], P)
# 2 · simples e o par concorda → o Claude não entra (R$ 0)
roda(Groq={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9}, PC={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9}, Haiku={'resposta': 'x'})
r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='simples')
caso('simples + o par concorda: o Claude nem é chamado e a conta é zero', not any(n in CH for n in ('Haiku', 'Sonnet', 'Opus')) and r['gasto']['usd'] == 0, (CH, r.get('gasto')))
# 2b · a conversa do dono (dono 09/12 08:32: "quero que o Argus pense no degrau Haiku"): com créditos, o Claude decide mesmo com o par de acordo
roda(Groq={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9}, PC={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9}, Haiku={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9})
r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='simples', claude_decide=True)
caso('claude_decide: o Haiku decide com o Groq e o PC de rascunho (o par concordou e mesmo assim o Claude pensa)', r['degrau'] == 'Haiku' and CH.count('Haiku') == 1 and 'RASCUNHOS DOS COLEGAS' in PERG[CH.index('Haiku')], (r.get('degrau'), CH))
# 3 · a consulta pedida pelos de baixo nunca vai ao Claude
roda(Groq={'consulta': {'onde': 'memoria', 'busca': 'chat único'}}, PC={'resposta': 'Não sei, senhor.', 'certeza': 0.4}, Haiku={'resposta': 'x', 'certeza': 0.9})
r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='normal')
caso('a consulta é pedida no Groq/PC e o Claude não paga por ela', r['resposta'].get('consulta') and 'Haiku' not in CH, (r, CH))
# 4 · a rota de menor gasto: normal/pesado começam no Haiku (o mais barato que ainda resolve); muito pesado vai direto ao Opus
for pe, esperado in (('normal', 'Haiku'), ('pesado', 'Haiku'), ('muito', 'Opus')):
    comeca, Cx = escada.rota('x' * 8000, peso_=pe)
    caso('a rota de "%s" começa no %s (o menor gasto esperado com chance ≥ o piso)' % (pe, esperado), comeca == esperado, (comeca, Cx))
comeca, Cx = escada.rota('x' * 8000, peso_='normal')
caso('o gasto esperado sai dos pedaços contados ANTES (mais texto = mais caro)', escada.rota('x' * 16000)[1]['Haiku'] > Cx['Haiku'] > 0, Cx)
# 5 · subir sem recomeçar: o Sonnet recebe o que o Haiku disse
roda(Groq={'resposta': 'A', 'certeza': 0.5}, PC={'resposta': 'B', 'certeza': 0.5}, Haiku={'resposta': 'Talvez C, senhor.', 'certeza': 0.4}, Sonnet={'resposta': 'C, senhor.', 'certeza': 0.9}, Opus={'resposta': 'x'})
r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='pesado')
caso('discordaram → Haiku sem certeza → Sonnet resolve (o Opus não é chamado)', r['degrau'] == 'Sonnet' and 'Opus' not in CH and CH.index('Haiku') < CH.index('Sonnet'), (r.get('degrau'), CH))
caso('o Sonnet recebeu o rascunho do Haiku para conferir (não recomeça do zero)', 'Haiku (sem certeza' in PERG[CH.index('Sonnet')] and 'Talvez C' in PERG[CH.index('Sonnet')])
caso('os rascunhos sobem RESUMIDOS (sem os "fatos" inteiros)', '"fatos"' not in PERG[CH.index('Haiku')].split('RASCUNHOS DOS COLEGAS')[-1])
caso('a conta da pergunta soma o Haiku e o Sonnet (US$ e pedaços)', r['gasto']['usd'] > 0 and r['gasto']['pedacos'] > 0, r.get('gasto'))
# 6 · a rota aprende: o tipo em que o Haiku sempre sobe passa a começar no Sonnet; o tipo em que ele resolve fica no Haiku
for _ in range(12): escada._anota_subida('causa', 'Haiku', True)
caso('o Haiku subiu 12 vezes no tipo "causa": a rota começa no Sonnet', escada.rota('x' * 8000, peso_='pesado', tipo='causa')[0] == 'Sonnet', escada.rota('x' * 8000, peso_='pesado', tipo='causa'))
for _ in range(12): escada._anota_subida('conta', 'Haiku', False)
caso('o Haiku resolveu 12 vezes no tipo "conta": a rota fica no Haiku', escada.rota('x' * 8000, peso_='pesado', tipo='conta')[0] == 'Haiku')
caso('as subidas não sujam o placar da auditoria do par', escada.placar('causa') is None and escada.placar('conta') is None, escada.placar())
# 7 · a regra do trio continua: caiu o Groq → PC + Claude
def sem_groq(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome'])
    if d['tipo'] == 'openai': raise escada.Pula('o Groq pediu 12 s de pausa')
    return json.dumps({'resposta': 'ok, senhor.', 'certeza': 0.9}), ((10, 10) if d.get('usd_mtok') else None)
escada._pergunta_degrau = sem_groq; CH.clear(); escada._SAUDE.clear()
r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='normal')
caso('o trio: caiu o Groq → o PC + o Claude (o Haiku confere)', r['degrau'] == 'Haiku' and 'PC' in CH, (r.get('degrau'), CH))
# 8 · o Haiku também erra: a amostra do Sonnet confere; errou com certeza = falha na chance dele → o tipo passa a começar no Sonnet
import threading, time
roda(Groq={'resposta': 'A', 'certeza': 0.5}, PC={'resposta': 'B', 'certeza': 0.5}, Haiku={'resposta': 'Errado, senhor.', 'certeza': 0.95}, Sonnet={'resposta': 'Certo, senhor.', 'certeza': 0.95}, Opus={'resposta': 'x'})
escada._pergunta_degrau = falso; escada.SORTE = lambda: 0.0   # a amostra sempre sorteia
for _ in range(12):
    r = escada.soma('pergunta', aceita=serve, compara=mesma, peso='pesado')
    for t in threading.enumerate():
        if t is not threading.current_thread() and t.daemon: t.join(5)
caso('o Haiku respondeu com certeza e o Sonnet conferiu em segundo plano', r['degrau'] == 'Haiku' and any('confere esta resposta do Haiku' in c for c in r['caminho']), r.get('caminho'))
R2 = escada.rota('x' * 8000, peso_='pesado', tipo='outro')
caso('o Haiku errou 12 vezes COM certeza: o tipo cai abaixo do piso e começa no Sonnet', R2[0] == 'Sonnet' and escada.chance('Haiku', 'pesado', 'outro') < escada.PISO, (R2, escada.chance('Haiku', 'pesado', 'outro')))
escada.SORTE = lambda: 1.0
# 9 · as sessões (o claude -p do olho no PC) escolhem o modelo pelo mesmo peso
M = [escada.modelo_sessao(t)[0] for t in ('conta quantas telas tem o mapa', 'compara o retrato da tela Início com a foto', 'implementa o item 141 em src/', 'por que a prova caiu?')]
caso('a sessão: contar = haiku · comparar = sonnet · implementar = opus · investigar a causa = sonnet', M == ['haiku', 'sonnet', 'opus', 'sonnet'], M)
M2 = [escada.modelo_sessao(t)[0] for t in ('Implemente o item 141', 'Leia docs/APP-MAPA.md e responda quantas telas', 'Corrija o botão', 'Liste os recados')]
caso('o imperativo também (achado do PC): Implemente = opus · Leia = haiku · Corrija = opus · Liste = haiku', M2 == ['opus', 'haiku', 'opus', 'haiku'], M2)
M3 = [escada.modelo_sessao(t)[0] for t in ('Responda o dono na mesa (NUNCA a escreva na conversa)', 'Ache o fato e NÃO mude nada no projeto', 'Conserte o botão, sem mudar o resto')]
caso('a proibição não é o pedido (PC 09/12): "NUNCA a escreva" e "NÃO mude nada" não sobem ao opus · "Conserte…, sem mudar" = opus', M3[0] != 'opus' and M3[1] != 'opus' and M3[2] == 'opus', M3)
# 10 · o ARGUS decide o modelo de cada sessão (dono 09/12 08:58): a escada avalia o pedido; sem cérebro, a lista de palavras de reserva
roda(Groq={'modelo': 'sonnet', 'certeza': 0.9}, PC={'modelo': 'sonnet', 'certeza': 0.9}, Haiku={'modelo': 'opus', 'certeza': 0.9})
MA = escada.modelo_argus('Ache a causa de a mesa recusar as sessões; NÃO mude nada')
def _caiu(*a, **k): raise RuntimeError('fora do ar')
MB = escada.modelo_argus('Implemente o item 141', soma_=_caiu)
caso('o Argus escolhe o modelo pela escada (Groq+PC concordaram: sonnet) e, sem cérebro, vale a lista de palavras (implementar = opus)',
     MA == ('sonnet', 'argus:Groq+PC') and MB == ('opus', 'regra'), (MA, MB))
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
