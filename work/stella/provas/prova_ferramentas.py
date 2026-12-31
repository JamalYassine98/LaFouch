# PROVA · B3 — AS FERRAMENTAS NA CONVERSA (dono 08/12: "vamos começar"; work/esbocos/cerebro-final). O robô pede uma consulta, o código
# consulta (só leitura) e pergunta de novo com o que achou; no máximo 2; além disso, "não achei" (nunca inventa). O cérebro é de mentira;
# as ferramentas são as DE VERDADE, no projeto de agora.
import os, sys, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
for p in ('cerebro', os.path.join('robos', 'argus', 'motor')): sys.path.insert(0, os.path.join(R, p))
import escada, pede_stella
from fonte import ferramentas
ok_ = tot = 0
def ok(n, c, d=''):
    global ok_, tot
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, ('· %s' % (d,)) if d and not c else '')
# as ferramentas de verdade
t = ferramentas.consulta({'onde': 'memoria', 'busca': 'chat único aprovado'})
ok('memoria: acha a decisão do dono no mapa (o chat único, 08/12)', 'APP-MAPA' in t and '08/12' in t, t[:200])
ok('mudou_hoje: quem faz o quê agora e as últimas mudanças (o que houver no status)', any(x in ferramentas.consulta({'onde': 'mudou_hoje'}) for x in ('Quem está fazendo o quê agora', 'Últimas mudanças')))
ok('tela: os botões da tela aprovada (Câmbio → Registrar troca)', 'Registrar troca' in ferramentas.consulta({'onde': 'tela', 'busca': 'câmbio'}))
ok('botao: o que o Salvar faz (APP-BOTOES)', 'APP-BOTOES' in ferramentas.consulta({'onde': 'botao', 'busca': 'salvar'}))
b = ferramentas.consulta({'onde': 'botao', 'busca': '+ redondo ao lado do título Início'})   # PC 08/12 consulta-botao: a frase inteira nunca casava
ok('botao: o "+ redondo ao lado do título" acha a REGRA da família (conhecimento 03-botoes), pelas palavras', '03-botoes' in b.splitlines()[0] and 'adiciona' in b, b[:200])
ok('o que não existe: "não achei" (nunca erro, nunca inventa)', 'não achei' in ferramentas.consulta({'onde': 'memoria', 'busca': 'zzqqxx'}) and 'não existe' in ferramentas.consulta({'onde': 'cofre'}))
ok('cada consulta devolve pouco (a pergunta continua curta)', len(ferramentas.consulta({'onde': 'mudou_hoje'})) <= ferramentas.TAM)
ok('as ferramentas só LEEM (nenhuma escreve, apaga ou toca)', not any(w in open(ferramentas.__file__, encoding='utf-8').read() for w in ('.write(', 'os.remove', 'guarda.grava', 'shutil.')))
# o laço, com um cérebro de mentira
P = []; ROTEIRO = []
def soma_mentira(q, aceita=None, prazo=None, compara=None, **k):
    P.append(q); j = ROTEIRO.pop(0)
    return {'resposta': j if (aceita is None or aceita(j)) else None, 'degrau': 'Groq', 'caminho': ['mentira'], 'ultima': (j, 'Groq')}
escada.soma = soma_mentira
ROTEIRO[:] = [{'consulta': {'onde': 'memoria', 'busca': 'chat único aprovado'}},
              {'resposta': 'O chat único foi aprovado em 08/12, senhor.', 'certeza': 0.9, 'fatos': [{'diz': 'chat único aprovado 08/12', 'fonte': 'consulta'}]}]
r = pede_stella.conversa('Argus, quando o chat único foi aprovado?', 'Início', ['Início'], [])
ok('pediu a consulta → o código consultou e perguntou de novo COM o que achou', len(P) == 2 and 'O QUE ACHOU' in P[1] and 'APP-MAPA' in P[1] and '08/12' in (r['texto'] or ''), r)
ok('o fato tirado da consulta não vira "estranho" (a fonte "consulta" vale)', r['estranhos'] == [], r['estranhos'])
ok('o caminho mostra o que foi consultado', any('consultou memoria' in c for c in r['caminho']), r['caminho'])
P.clear(); ROTEIRO[:] = [{'consulta': {'onde': 'memoria', 'busca': 'a'}}, {'consulta': {'onde': 'memoria', 'busca': 'b'}}, {'consulta': {'onde': 'memoria', 'busca': 'c'}}]
r = pede_stella.conversa('Argus, me fala disso', 'Início', ['Início'], [])   # sem pré-consulta: o limite das consultas pedidas pelo modelo
ok('no máximo 2 consultas; a 3ª vira "não achei" (nunca inventa)', len(P) == 3 and 'sem mais consultas' in P[2] and 'Não achei' in (r['texto'] or ''), (len(P), r['texto']))
P.clear(); ROTEIRO[:] = [{'resposta': 'Muito prazer, senhora.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, esta é a minha mãe', 'Início', ['Início'], [])
ok('quando não precisa, não consulta (uma pergunta só)', len(P) == 1 and 'prazer' in r['texto'], (len(P), r))
ok('a pergunta ensina a consultar e lista as ferramentas', 'CONSULTAR, NÃO INVENTAR' in P[0] and '"mudou_hoje"' in P[0] and '"memoria"' in P[0])
ok('a ficha ficou curta (o caderno ≤ 1500, o time saiu)', 'O TIME AGORA' not in P[0])
# G1 (dono 14/12 07:44): saiu a PRÉ-CONSULTA por palavras ("tela" levava à memória e o Groq afirmava "sem desvios" sem conferir): o
# cérebro escolhe a consulta pela lista; o que o INTELECTO entendeu da frase inteira vai junto; as consultas usadas voltam (vão ao caso)
sys.path.insert(0, os.path.join(R, 'memoria')); import aprende as _A; _lida = _A.lida
P.clear(); ROTEIRO[:] = [{'consulta': {'onde': 'confere_tela', 'busca': 'Ajustes'}}, {'resposta': 'Conferi, senhor.', 'certeza': 0.9}]
_A.lida = lambda f, robo, quem='dono': {'assunto': 'olhar-uma-tela (argus · português · para dono)', 'situacao': 'olhar-uma-tela', 'categoria': 'trabalho'}
pede_stella.ferramentas = ferramentas; _cf = ferramentas.FERRAMENTAS['confere_tela']; ferramentas.FERRAMENTAS['confere_tela'] = (_cf[0], lambda b, robo='argus': 'Ajustes: 6 diferenças')
r = pede_stella.conversa('Argus, confere a tela de ajustes', 'Início', ['Início'], [])
ferramentas.FERRAMENTAS['confere_tela'] = _cf
ok('"confere a tela": nenhuma pré-consulta por palavras; o intelecto diz o que a frase pede e o cérebro escolhe a ferramenta', 'O QUE A FRASE PEDE' in P[0] and 'olhar uma tela' in P[0] and 'O QUE ACHOU' not in P[0] and not any('pré-consulta' in c for c in r['caminho']), (P[0][-400:], r['caminho']))
ok('…e a resposta diz as consultas que usou (o caso as guarda: resposta de consulta não vira pronta)', r.get('consultas') == ['confere_tela'], r.get('consultas'))
# G1 (dono 14/12 07:55, na mesa: "Conferindo a tela Ajustes, senhor." sem conferir): no pedido de TRABALHO, só falar não serve — sobe
P.clear(); ROTEIRO[:] = [{'resposta': 'Conferindo a tela Ajustes, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, dá uma olhada na tela de ajustes', 'Início', ['Início'], [])
ok('pedido de trabalho respondido só com texto: NÃO serve (a escada sobe; a mentira aqui não aceita)', len(P) == 1 and 'PEDIDO DE TRABALHO' in P[0] and r['degrau'] == 'Groq' and r.get('consultas') == [], (len(P), r.get('texto')))
_A.lida = lambda f, robo, quem='dono': {'assunto': 'olhar-uma-tela (argus · português · para dono)', 'situacao': 'olhar-uma-tela', 'categoria': 'trabalho', 'resolve': {'ferramenta': 'confere_tela', 'em': '2026-12-14'}}
P.clear(); ROTEIRO[:] = [{'consulta': {'onde': 'confere_tela', 'busca': 'Ajustes'}}, {'resposta': 'Conferi, senhor.', 'certeza': 0.9}]
_cf = ferramentas.FERRAMENTAS['confere_tela']; ferramentas.FERRAMENTAS['confere_tela'] = (_cf[0], lambda b, robo='argus': 'Ajustes: 6 diferenças')
r = pede_stella.conversa('Argus, confere a tela de ajustes', 'Início', ['Início'], [])
ferramentas.FERRAMENTAS['confere_tela'] = _cf
ok('a memória sabe o JEITO que resolveu (o veredito do dono): o CÓDIGO faz a consulta direto, sem motor; a resposta leva a gaveta (vai ao caso)', not P and r['degrau'] == 'Ferramenta' and 'Ajustes: 6 diferenças' in r['texto'] and r.get('gaveta', '').startswith('olhar-uma-tela'), (len(P), r.get('texto'), r.get('gaveta')))
_A.lida = lambda f, robo, quem='dono': {'assunto': 'dono-diz-bom-dia', 'situacao': 'dono-diz-bom-dia', 'categoria': 'cumprimento'}
P.clear(); ROTEIRO[:] = [{'resposta': 'Bom dia, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, bom dia', 'Início', ['Início'], [])
ok('conversa (não é trabalho): falar serve', r['texto'] == 'Bom dia, senhor.' and 'PEDIDO DE TRABALHO' not in P[0], r['texto'])
_A.lida = _lida
P.clear(); ROTEIRO[:] = [{'resposta': 'Hoje: o chat único, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, o que mudou hoje?', 'Início', ['Início'], [])
ok('sem o intelecto (a nuvem): nada é antecipado — a pergunta vai com a lista das ferramentas', len(P) == 1 and 'O QUE ACHOU' not in P[0] and '"mudou_hoje"' in P[0], (len(P), r['caminho']))
ok('a personalidade não leva as frases de exemplo compridas (o modelo pequeno as copiava)', 'Não consegui abrir o Android. Sem ele' not in pede_stella._ficha('x') and 'Conferido.' in pede_stella._ficha('x'))
ok('a RESPOSTA VIVA é uma consulta como as outras (limpeza 10/12: um mecanismo só): "onde_estou" diz o corpo e a versão, e o cérebro também pode consultá-la', 'onde_estou' in ferramentas.lista() and ferramentas.consulta({'onde': 'onde_estou', 'busca': ''}).startswith('Estou no PC') and ferramentas.viva('onde estou').startswith('Estou no PC') and ferramentas.viva('zebra azul') is None)
# A DÚVIDA DO INTELECTO NA MESMA CHAMADA (dono 15/12 00:24): o intelecto hesitou entre duas fichas → a pergunta à escada leva as duas;
# quem ENSINA é a escada que diz (escada.quem_ensina, 18/12): o Claude sempre; o Groq quando CONCORDA com o que o intelecto pensou (a 1ª);
# o Groq que discorda não ensina (a dúvida segue para o Estuda)
import tempfile, guarda
class _Nuvem:
    def le(self, *a, **k): return None
    def grava(self, *a, **k): return False
guarda.NUVEM = _Nuvem(); _A.PASTA = os.path.join(tempfile.mkdtemp(prefix='duvida_'), 'aprendizado')
_A._muda('assuntos.jsonl', lambda _: [{'assunto': 'avisar-por-escrito', 'oficio': 'argus', 'nomes': ['me avisa por escrito'], 'fatos': {}},
                             {'assunto': 'avisar-com-voz', 'oficio': 'argus', 'nomes': ['me avisa falando'], 'fatos': {}}])
_A.lida = lambda f, robo, quem='dono': None; _hes = _A.hesitou; _A.hesitou = lambda robo, quem='dono': ['avisar-por-escrito', 'avisar-com-voz']
def _soma(degrau): return lambda q, aceita=None, prazo=None, compara=None, **k: (P.append(q), {'resposta': ROTEIRO.pop(0), 'degrau': degrau, 'caminho': ['mentira']})[1]
P.clear(); ROTEIRO[:] = [{'resposta': 'Certo, senhor: só por escrito.', 'certeza': 0.9, 'qual': 2}]; escada.soma = _soma('Groq')
r = pede_stella.conversa('Argus, prefiro ler, manda em texto', 'Início', ['Início'], [])
ok('a pergunta leva a dúvida do intelecto (as duas situações) e pede "qual"', 'O SEU INTELECTO FICOU EM DÚVIDA' in P[0] and '1) avisar-por-escrito' in P[0] and '2) avisar-com-voz' in P[0], P[0][-400:])
ok('o Groq DISCORDOU do que o intelecto pensou: não ensina — a dúvida segue para o Estuda', r['hesitou'] == ['avisar-por-escrito', 'avisar-com-voz'] and not any('prefiro ler, manda em texto' in (f.get('nomes') or []) + (f.get('nao_e') or []) for f in _A.fichas()) and any('segue para o Estuda' in c for c in r['caminho']), (r.get('hesitou'), r['caminho']))
P.clear(); ROTEIRO[:] = [{'resposta': 'Certo, senhor.', 'certeza': 0.9, 'qual': 1}]; escada.soma = _soma('Groq')
r = pede_stella.conversa('Argus, escreve em vez de falar', 'Início', ['Início'], [])
ok('o Groq CONCORDOU com o que o intelecto pensou: ensina na hora, sem o Claude (a escada decide: quem_ensina)', 'escreve em vez de falar' in _A._ficha(_A.fichas(), 'avisar-por-escrito')['nomes'] and r['hesitou'] is None and r['gaveta'] == 'avisar-por-escrito' and any('o mesmo que ele pensou' in c for c in r['caminho']), r['caminho'])
ok('a regra mora na escada: o Claude sempre; o Groq só quando concorda', escada.quem_ensina('Haiku', 2) and escada.quem_ensina('Groq', 1) and not escada.quem_ensina('Groq', 2) and not escada.quem_ensina('Groq', 0))
P.clear(); ROTEIRO[:] = [{'resposta': 'Certo, senhor: só por escrito.', 'certeza': 0.9, 'qual': 1}]; escada.soma = _soma('Haiku')
r = pede_stella.conversa('Argus, prefiro ler, manda em texto', 'Início', ['Início'], [])
_F = _A.fichas()
ok('o Claude respondeu "qual": a aula entra NA HORA (jeito da certa, "não é" da outra) e o caso leva a gaveta', 'prefiro ler, manda em texto' in _A._ficha(_F, 'avisar-por-escrito')['nomes'] and 'prefiro ler, manda em texto' in _A._ficha(_F, 'avisar-com-voz').get('nao_e', []) and r['gaveta'] == 'avisar-por-escrito' and r['hesitou'] is None and any('na hora' in c for c in r['caminho']), (r.get('gaveta'), r['caminho'][-2:]))
# "É ESTA OU NENHUMA?" (dono 18/12: a criança pergunta ao adulto também quando só pensou em uma; e o "não" do adulto também ensina)
_A.hesitou = lambda robo, quem='dono': ['avisar-com-voz']
P.clear(); ROTEIRO[:] = [{'resposta': 'Anotado, senhor.', 'certeza': 0.9, 'qual': 0}]; escada.soma = _soma('Haiku')
r = pede_stella.conversa('Argus, guarda isso pra depois', 'Início', ['Início'], [])
ok('a dúvida de UMA ficha vai a quem pensa ("1) …", 0 = nenhuma) e o "não é" do Claude vira aula na hora', 'O SEU INTELECTO FICOU EM DÚVIDA' in P[0] and '1) avisar-com-voz' in P[0] and '2)' not in P[0].split('O SEU INTELECTO')[1]
   and 'guarda isso pra depois' in _A._ficha(_A.fichas(), 'avisar-com-voz').get('nao_e', []) and r['hesitou'] is None and any('não é nenhuma' in c for c in r['caminho']), (P[0][-300:], r['caminho']))
P.clear(); ROTEIRO[:] = [{'resposta': 'Falo sim, senhor.', 'certeza': 0.9, 'qual': 1}]; escada.soma = _soma('Haiku')
r = pede_stella.conversa('Argus, me conta em voz alta', 'Início', ['Início'], [])
ok('"é esta": a frase vira mais um jeito de dizer a ficha em que ele pensou', 'me conta em voz alta' in _A._ficha(_A.fichas(), 'avisar-com-voz')['nomes'] and r['gaveta'] == 'avisar-com-voz' and r['hesitou'] is None, r['caminho'])
_A.lida, _A.hesitou, escada.soma = _lida, _hes, soma_mentira
# JUNTAR O ARGUS, parte 1 (dono 15/12 01:07–01:14): A ESCADA SEGUE A MEMÓRIA — a situação diz o que a resolve: a ferramenta (o código, sem
# motor), a sessão do Argus (o chama de sempre) ou a conversa (o motor); a dúvida entre situações que SÓ a sessão faz vai à sessão (15/12)
_A._muda('assuntos.jsonl', lambda _: _A.fichas() + [
    {'assunto': 'publicar-no-teste', 'oficio': 'argus', 'nomes': [], 'categoria': 'trabalho', 'fatos': {}, 'resolve': {'por': 'sessao', 'de': 'professor'}},
    {'assunto': 'consertar-o-app', 'oficio': 'argus', 'nomes': [], 'categoria': 'trabalho', 'fatos': {}, 'resolve': {'por': 'sessao', 'de': 'professor'}},
    {'assunto': 'conferir-so-uma-tela', 'oficio': 'argus', 'nomes': [], 'categoria': 'trabalho', 'fatos': {}, 'resolve': {'por': 'ferramenta', 'ferramenta': 'confere_tela', 'de': 'professor'}},
    {'assunto': 'avisar-por-escrito', 'oficio': 'argus', 'nomes': ['me avisa por escrito'], 'categoria': 'trabalho', 'fatos': {}, 'resolve': {'por': 'conversa', 'de': 'professor'}}])
_le = lambda nome: (lambda f, robo, quem='dono': _A._ficha(_A.fichas(), nome))
_cf = ferramentas.FERRAMENTAS['confere_tela']
P.clear(); ROTEIRO[:] = []; _A.lida = _le('publicar-no-teste')
r = pede_stella.conversa('Argus, sobe a tela de vendas pro Teste', 'Início', ['Início'], [])
ok('a memória diz SESSÃO: vai ao Argus de verdade (o chama ARGUS), sem nenhum motor adivinhar', not P and r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'Argus, sobe a tela de vendas pro Teste'} and r['texto'] == pede_stella.SESSAO_RECEBE and r['degrau'] == 'Escada', (len(P), r.get('chama'), r['caminho'][-2:]))
_A.lida = _le('conferir-so-uma-tela'); ferramentas.FERRAMENTAS['confere_tela'] = (_cf[0], lambda b, robo='argus': 'a tela "Ajustes": IGUAL, nenhuma diferença.')
r = pede_stella.conversa('Argus, confere a tela de ajustes', 'Início', ['Início'], [])
ok('a memória diz FERRAMENTA: o código faz (sem motor) e a resposta conta o resultado', not P and r['texto'].startswith('Feito, senhor: a tela "Ajustes"') and r['degrau'] == 'Ferramenta' and r['consultas'] == ['confere_tela'] and not r['chama'], (r['texto'], len(P)))
ferramentas.FERRAMENTAS['confere_tela'] = (_cf[0], lambda b, robo='argus': '')
r = pede_stella.conversa('Argus, confere a tela da lua', 'Início', ['Início'], [])
ok('a ferramenta não achou o que fazer (a tela sem retrato): vai à sessão, nunca inventa', not P and (r['chama'] or {}).get('sessao') == 'ARGUS', r['caminho'][-3:])
ferramentas.FERRAMENTAS['confere_tela'] = _cf
P.clear(); ROTEIRO[:] = [{'resposta': 'Combinado, senhor: só por escrito.', 'certeza': 0.9}]; _A.lida = _le('avisar-por-escrito')
r = pede_stella.conversa('Argus, me avisa por escrito', 'Início', ['Início'], [])
ok('a memória diz CONVERSA: o motor responde falando (o trabalho marcado como conversa não exige ação)', len(P) == 1 and r['texto'].startswith('Combinado') and 'PEDIDO DE TRABALHO' not in P[0], (len(P), r['texto']))
P.clear(); _A.lida = lambda f, robo, quem='dono': None; _A.hesitou = lambda robo, quem='dono': ['publicar-no-teste', 'conferir-so-uma-tela']
ROTEIRO[:] = [{'resposta': 'Tocando, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, sobe só a tela de vendas', 'Início', ['Início'], [])
ok('a dúvida entre a sessão e uma ferramenta (15/12, "Toca na aba ajustes" ia à sessão): segue para a conversa, o cérebro escolhe', len(P) == 1 and not r['chama'], (len(P), r['caminho'][-2:]))
P.clear(); _A.hesitou = lambda robo, quem='dono': ['publicar-no-teste', 'consertar-o-app']
r = pede_stella.conversa('Argus, sobe só a tela de vendas', 'Início', ['Início'], [])
ok('a dúvida entre situações que só a sessão faz: a sessão decide', not P and (r['chama'] or {}).get('sessao') == 'ARGUS' and r['hesitou'] == ['publicar-no-teste', 'consertar-o-app'], r['caminho'][-2:])
# AS MÃOS SÃO FERRAMENTA (15/12 02:56): "Retratos, toque em atualização" — o código acha o alvo e as mãos do aparelho DAQUELE olho tocam, sem motor
import types
TELA = {'v': ['Início', 'Vender', 'Peças', 'Dinheiro', 'Ajustes']}; GESTOS = []
def _pede(quem, g, log=None, prazo=240):
    if g.get('faz') == 'olha': return {'tela': 'x', 'textos': TELA['v']}
    GESTOS.append((quem, g))
    if g.get('texto') == 'Ajustes': TELA['v'] = ['Ajustes', 'Instagram não ligado', 'Atualização 5.86.22', 'Início', 'Ajustes']
    return 'toquei em "%s": fiquei em ajustes' % g.get('texto') if g['faz'] == 'toca' else 'cheguei em %s: ok' % g.get('tela')
sys.modules['aparelho'] = types.SimpleNamespace(pede=_pede)
_A._muda('assuntos.jsonl', lambda _: _A.fichas() + [{'assunto': 'tocar-um-botao', 'oficio': 'argus', 'nomes': [], 'categoria': 'trabalho', 'fatos': {}, 'resolve': {'por': 'ferramenta', 'ferramenta': 'maos', 'de': 'professor'}}])
P.clear(); _A.lida = _le('tocar-um-botao'); _A.hesitou = lambda robo, quem='dono': None
r = pede_stella.conversa('Retratos, aperta ajustes e depois em atualização', 'Início', ['Início'], [], maos_de='RETRATOS')
ok('as mãos são ferramenta: dois toques em ordem, no aparelho do olho chamado, SEM motor', not P and r['degrau'] == 'Ferramenta' and GESTOS == [('RETRATOS', {'faz': 'toca', 'texto': 'Ajustes'}), ('RETRATOS', {'faz': 'toca', 'texto': 'Atualização 5.86.22'})], (len(P), GESTOS, r['caminho'][-2:]))
GESTOS.clear(); ROTEIRO[:] = [{'consulta': {'onde': 'maos', 'busca': 'toque em atualização'}}, {'resposta': 'Toquei em Atualização, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('toque nele', 'Ajustes', ['Atualização'], [], maos_de='RETRATOS')
ok('"toque nele": o código não acha o alvo; quem pensa sabe o que é "ele" e usa a MESMA ferramenta das mãos (nunca a sessão)', len(P) == 2 and [g for g in GESTOS if g[1]['faz'] == 'toca'] and not r['chama'], (len(P), GESTOS, r['caminho'][-2:]))
P.clear(); GESTOS.clear(); ROTEIRO[:] = [{'resposta': 'Não toquei, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, toca em atualização', 'Início', ['Início'], [], maos_de=None)
ok('sem as mãos do aparelho (o cômodo da mesa): a ferramenta não age, e quem pensa responde', len(P) == 1 and not GESTOS, (len(P), GESTOS))
del sys.modules['aparelho']
_A.lida, _A.hesitou = _lida, _hes
# FERRAMENTA NOVA, ELA JÁ SE ADAPTA (dono 24/12 16:40): a que entra na lista sem dizer o que não faz, sem as falas que a pedem e as parecidas que não, não passa daqui
_EN = ferramentas.ensino(); _MAOS = [n for n in ferramentas.FERRAMENTAS if not ferramentas.da_sessao(n)]
ok('cada ferramenta tem o seu ensino, e não há ensino de ferramenta que não existe', set(_EN) == set(ferramentas.FERRAMENTAS) and all(e.get('nao') and e.get('fez') and e.get('acao') in ('olha', 'mexe', 'para', 'cria') and e.get('usa') and e.get('nao_usa') for e in _EN.values()), set(_EN) ^ set(ferramentas.FERRAMENTAS))
ok('as que rodam na conversa têm pelo menos 3 falas que pedem e 3 parecidas que não', not [n for n in _MAOS if len(_EN[n]['usa']) < 3 or len(_EN[n]['nao_usa']) < 3])
ok('o certo de cada fala parecida é "falar", "subir" ou uma ferramenta da lista', not [c for e in _EN.values() for _, c in e['nao_usa'] if c not in ('falar', 'subir') and c not in ferramentas.FERRAMENTAS])
import casa; sys.path.insert(0, casa.escola()); import supergerar; from intelecto import maior
_FALAS = [f for e in _EN.values() for f in e['usa'] + [x[0] for x in e['nao_usa']]] + [f for x in supergerar.AINDA_NAO_EXISTEM.values() for f in x[2] + [y[0] for y in x[3]]]
ok('nenhuma fala da prova está no livro da aula (nunca ensinar o gabarito)', not [f for f in _FALAS if f.lower() in maior.aula('situacao')[0].lower()], [f for f in _FALAS if f.lower() in maior.aula('situacao')[0].lower()])
# A CONSEQUÊNCIA DO QUE ELE DISSE NA LEITURA (ferramentas.conclui, 26/12): um lugar só, para a conversa e para a prova da escola
K = lambda **k: ferramentas.conclui(dict({'ele': 'mandou', 'que_acao': 'mexer', 'o_que_fazer': 'maos'}, **k))['o_que_fazer']
ok('mandou mexer: as mãos vão', K() == 'maos' and K(o_que_fazer='confere_tela') == 'confere_tela')
ok('só quer saber ("o que acontece quando eu aperto Vender?"): nada é apertado, sobe', K(ele='perguntou', que_acao='olhar') == ferramentas.OUTRA and K(ele='perguntou', que_acao='olhar', o_que_fazer='botao') == 'botao')
ok('mandou guardar ou criar: procurar e tocar não cumprem, sobe', K(o_que_fazer='memoria') == ferramentas.OUTRA and K(que_acao='criar') == ferramentas.OUTRA)
ok('mandou parar: para, com qualquer palavra; só quer saber por que parou: não', all(K(que_acao=a, o_que_fazer='parar_trabalho') == 'parar_trabalho' for a in ('mexer', 'criar', 'entregar')) and K(ele='perguntou', que_acao='olhar', o_que_fazer='parar_trabalho') == ferramentas.OUTRA and K(ele='comentou', o_que_fazer='parar_trabalho') == ferramentas.CONVERSAR)
import types, intelecto; _RODA = [('argus', 'conserta as câmeras'), ('stella', 'quanto falta?')]; _T = types.ModuleType('trabalho'); _T.para_tudo = lambda de=(): ([x for x in _RODA if not de or x[0] in de], [x for x in _RODA if de and x[0] not in de]); _Tv = sys.modules.get('trabalho'); sys.modules['trabalho'] = _T
def _para(quem_, robo, **k): maior._nova('para').update({} if quem_ is None else {'para': quem_}); return ferramentas.consulta(dict({'onde': 'parar_trabalho', 'busca': 'para', 'quem': 'ARGUS'}, **k), robo)
ok('"pare": para quem ele chamou, e conta o que era e o que segue; ninguém em especial = todos; a sós com um, ele', 'parei o Argus ("conserta as câmeras")' in _para(('Argus',), 'argus') and 'continua a Stella' in _para(('Argus',), 'argus') and 'continua' not in _para((), 'stella') and _para(None, 'elia').startswith('não havia nada rodando. Quem trabalha agora é o Argus') and 'não achei' in _para((), 'argus', quem=None))
if _Tv: sys.modules['trabalho'] = _Tv
else: del sys.modules['trabalho']
ok('disse sim ao que ela propôs ("concordo, vamos fazer"): conversar não basta, sobe a quem faz', K(ele='respondeu', que_acao='entregar', o_que_fazer='conversar') == ferramentas.OUTRA and K(ele='respondeu', que_acao='nenhuma', o_que_fazer='conversar') == ferramentas.CONVERSAR and K(ele='perguntou', que_acao='olhar', o_que_fazer='conversar') == ferramentas.CONVERSAR)
ok('a linha que ele copiou não é da ferramenta que ele escreveu: não é ela ("pode ser" não para o trabalho de ninguém)', K(a_linha='pode-seguir', o_que_fazer='parar_trabalho') == ferramentas.OUTRA and K(a_linha='robo-entende-sarcasmo', o_que_fazer='memoria', ele='perguntou', que_acao='olhar') == ferramentas.CONVERSAR and K(a_linha='maos') == 'maos' and K(a_linha='foto-da-tela') == 'maos')
# A RESPOSTA VOLTA A QUEM PERGUNTOU (26/12 15:26: o fio da conversa cortado por uma frase pronta)
V = lambda pensada, **k: ferramentas.conclui(dict({'ele': 'comentou', 'que_acao': 'nenhuma', 'o_que_fazer': 'conversar', 'continua': 'continua'}, **k), pensada)
ok('quem pensa perguntou, e ele responde ou continua o assunto: volta a ela; assunto novo, ou a memória tinha falado: não', all(V(p, **k)['o_que_fazer'] == ferramentas.OUTRA for p, k in (('Junto as duas?', {}), ('Juntei as duas.', {'ele': 'respondeu'}))) and all(V(p, **k)['o_que_fazer'] == ferramentas.CONVERSAR for p, k in (('Junto as duas?', {'continua': 'novo'}), ('Juntei as duas.', {}), ('', {'ele': 'respondeu'}))))
import aprende, bibliotecaria, intelecto as _i; _g = (aprende._do_intelecto, aprende._mapa_fichas, _i.para_quem, _i.anotou); aprende._do_intelecto = lambda *a, **k: None; aprende._mapa_fichas = lambda: {}; _M = casa.mesa('dono')
def _mesa(f, volta, *para): _i.para_quem = lambda: para or tuple(x.capitalize() for x in _M); _i.anotou = lambda x: {'volta': 1} if volta else {}; return aprende.pela_mesa(f, 'stella', _M, quem='dono')[0]
ok('"sim" a quem perguntou não é para a mesa inteira; quem ele chama pelo nome entra', _mesa('sim', True) == ('stella',) and _mesa('Argus, e você?', True, 'Argus') == ('argus',) and _mesa('a lista vem primeiro', True, 'Argus') == ('stella',) and len(_mesa('bom dia a todos', False)) == 3)
aprende._do_intelecto, aprende._mapa_fichas, _i.para_quem, _i.anotou = _g
_g = (bibliotecaria.parecida, aprende.resolve_de, ferramentas.viva); _F = {'assunto': 'x', 'situacao': 'quem-e-o-dono', 'nomes': []}; _perto = [False]; bibliotecaria.parecida = lambda *a: _perto[0]; _faz = [('conversa', None)]; aprende.resolve_de = lambda *a, **k: _faz[0]; ferramentas.viva = lambda *a: 'o Argus confere a tela'
_m = [bibliotecaria.para_montar('lembra do que você me pediu?', _F, ['Sei, senhor.'], 'argus')]; _faz[0] = ('ferramenta', 'andamento'); _m.append(bibliotecaria.para_montar('e o Argus?', _F, ['Sei, senhor.'], 'argus')); _perto[0] = True; _m.append(bibliotecaria.para_montar('e o Argus?', _F, ['Sei, senhor.'], 'argus')); _F['resolve'] = {'por': 'fio'}; _m.append(bibliotecaria.para_montar('e o Argus?', _F, ['Sei, senhor.'], 'argus'))
ok('a frase pronta de outra pergunta (ou que só promete) não vai à mesa: sobe, ou fala o que a ferramenta trouxe', _m[0] is None and all(x[1] == ['o Argus confere a tela'] and x[2] == [] for x in (_m[1], _m[3])) and _m[2][1] == ['Sei, senhor.'], _m)
bibliotecaria.parecida, aprende.resolve_de, ferramentas.viva = _g
ok('só comentou, ou deu uma ideia: nada roda, é conversa', K(ele='comentou') == ferramentas.CONVERSAR and K(ele='deu uma ideia', o_que_fazer='botao') == ferramentas.CONVERSAR)
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
