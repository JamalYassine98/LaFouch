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
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, ('· %s' % d) if d and not c else '')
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
P.clear(); ROTEIRO[:] = [{'resposta': 'Hoje: o chat único montável e a escada inteligente, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, o que mudou hoje?', 'Início', ['Início'], [])
ok('A PRÉ-CONSULTA (PC 08/12): "o que mudou hoje?" já chega com o que mudou, sem o modelo pedir', len(P) == 1 and 'O QUE ACHOU' in P[0] and 'mudou_hoje' in P[0] and any('pré-consulta mudou_hoje' in c for c in r['caminho']), (len(P), r['caminho']))
P.clear(); ROTEIRO[:] = [{'resposta': 'O mapa tem 57 telas, senhor.', 'certeza': 0.9}]
r = pede_stella.conversa('Argus, quantas telas aprovadas tem o mapa?', 'Início', ['Início'], [])
ok('"quantas telas tem o mapa?" já chega com a memória (o mapa)', len(P) == 1 and 'consulta' in P[0] and any('pré-consulta memoria' in c for c in r['caminho']), r['caminho'])
ok('a personalidade não leva as frases de exemplo compridas (o modelo pequeno as copiava)', 'Não consegui abrir o Android. Sem ele' not in pede_stella._ficha('x') and 'Conferido.' in pede_stella._ficha('x'))
# PC 09/12 causa-inventada: "por que o botão Salvar sumiu?" pré-consultava o "botao" e o histórico das versões virava causa inventada
ok('pergunta de CAUSA ("por que o botão Salvar sumiu?") não pré-consulta o botao', ferramentas.antecipa('Argus, por que o botão Salvar sumiu dos Ajustes?') == [])
ok('"para que serve o botão…" e "o que faz o botão…" continuam pré-consultando o botao', [c['onde'] for c in ferramentas.antecipa('Argus, para que serve o botão + redondo ao lado do título?')] == ['botao'] and [c['onde'] for c in ferramentas.antecipa('Argus, o que faz o botão Exportar?')] == ['botao'])
ok('uma ordem ("conserta o botão Salvar") não pré-consulta', ferramentas.antecipa('Argus, conserta o botão Salvar') == [])
ok('a RESPOSTA VIVA é uma consulta como as outras (limpeza 10/12: um mecanismo só): "onde_estou" diz o corpo e a versão, e o cérebro também pode consultá-la', 'onde_estou' in ferramentas.lista() and ferramentas.consulta({'onde': 'onde_estou', 'busca': ''}).startswith('Estou no PC') and ferramentas.viva('onde estou').startswith('Estou no PC') and ferramentas.viva('zebra azul') is None)
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
