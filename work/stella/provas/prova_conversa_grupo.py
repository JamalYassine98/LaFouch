# PROVA · CONVERSA DE GRUPO na mesa (aprovada pelo dono 07/12 04:16; work/esbocos/conversa-grupo): quem a mensagem do dono acorda
# (tools/mesa.py para_quem / e_comigo). Casos reais da mesa de 07/12 (outra voz falando no meio roubava a conversa).
import os, sys
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/tools'); import mesa
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
def M(*xs):
    out = []
    for i, x in enumerate(xs):
        quem, txt = x[0], x[1]; m = {'em': '2026-12-07T04:%02d:00' % i, 'texto': txt}
        if quem == 'dono': m['de'] = 'dono'
        else: m['de'] = 'claude'; m['sessao'] = quem
        if len(x) > 2: m['responde'] = x[2]
        out.append(m)
    return out
def acorda(ms):
    m = ms[-1]; return {s for s in mesa.SESSOES if mesa.e_comigo(m, s, lambda: ms)}

# desde 20/12 a sessão é uma só (o Claudinho); os olhos do Argus não têm nome nem conversam (28/12). As outras vozes da mesa são os robôs.
C = 'CLAUDINHO'
Q = lambda ms: mesa.para_quem(ms[-1], lambda: ms)
# chamou o Claudinho, o Argus e o Titan falaram no meio, o dono segue sem nome → é o Claudinho
h = M(('dono', 'Claudinho, tenho uma proposta'), (C, 'Pode dizer'), ('ARGUS', 'Entrei na sala.'), ('TITAN', 'Caixa fechado.'),
      ('dono', 'concorda comigo que estou falando com você?'))
caso('sem nome segue com quem o dono chamou (o Argus e o Titan no meio não roubam)', acorda(h) == {C})
h = M(('dono', 'Claudinho, oi'), (C, 'oi'), ('dono', 'Titan, veja o caixa'))
caso('nome na frente chama só ele', acorda(h) == set() and Q(h) == {'TITAN'})
caso('nome no MEIO não chama', acorda(M(('dono', 'Claudinho, oi'), (C, 'oi'), ('dono', 'se o argus reinicia a mesa fecha?'))) == {C})
caso('"todos" acorda a sessão', acorda(M(('dono', 'Todos, recarreguem a bateria'))) == set(mesa.SESSOES) == {C})
t = M(('dono', 'Todos, bom dia'), (C, 'bom dia'), ('ARGUS', 'Bom dia, senhor.'), ('dono', 'e o vídeo?'))
caso('depois de "todos" (a sessão é uma só), sem nome segue com ela', acorda(t) == {C})
caso('nenhum olho é chamado pelo nome: "olho1" e os nomes antigos não são de ninguém', not mesa.chamados('Olho1, confere a tela') and not mesa.chamados('Traço, oi') and not mesa.chamados('Oficina, liga a placa'))
caso('"Argus, exercício" não acorda a sessão', acorda(M(('dono', 'Claudinho, oi'), (C, 'oi'), ('dono', 'Argus, exercicio'))) == set())
a = M(('dono', 'Claudinho, oi'), (C, 'oi'), ('dono', 'Argus, exercicio'), ('ARGUS', 'começando'), ('dono', 'achou?'))
caso('depois de chamar o Argus, sem nome segue com o Argus (a sessão dorme)', acorda(a) == set() and Q(a) == {'ARGUS'})
r = M(('dono', 'Claudinho, oi'), ('TITAN', 'O caixa de hoje fechou.'), (C, 'oi'), ('dono', 'isso já está no app?', {'sessao': 'TITAN', 'em': '2026-12-07T04:01:00'}))
caso('ARRASTOU o balão do Titan → só o Titan (mesmo com o fio no Claudinho)', acorda(r) == set() and Q(r) == {'TITAN'})
r2 = r + [{'em': '2026-12-07T04:09:00', 'de': 'claude', 'sessao': 'TITAN', 'texto': 'sim'}, {'em': '2026-12-07T04:10:00', 'de': 'dono', 'texto': 'ótimo, e o resto?'}]
caso('depois de responder arrastando, o fio passa a ser o Titan', Q(r2) == {'TITAN'})
caso('responde com sessão estranha é ignorado (cai no fio)', acorda(M(('dono', 'Claudinho, oi'), (C, 'oi'), ('dono', 'e?', {'sessao': 'X<script>'}))) == {C})
# o caso de 08/12 18:34 (real): o dono conversava com a sessão, fez uma pergunta de lado ao Argus, a sessão voltou a responder a ele,
# e a frase seguinte, sem nome, foi atendida pelo Argus → é da sessão
v = M(('dono', 'Excelente, percebeu uma coisa claudinho?'), (C, 'Percebi, senhor'), ('dono', 'Argus, o claudinho esta ocupado agora?'),
      ('ARGUS', 'Sim, senhor'), (C, 'Entendi, senhor, e aceito o cargo'), ('dono', 'Recomendo você testar se o Argus usa o plano'))
caso('pergunta de lado ao Argus: a sessão volta a falar → o dono segue com ela (o Argus não responde)', acorda(v) == {C} and Q(v) == {C})
v2 = v[:4] + M(('dono', 'e quanto tempo leva?'))[-1:]; v2[-1]['em'] = '2026-12-07T04:30:00'
caso('pergunta de lado e ninguém mais falou: segue com o Argus', Q(v2) == {'ARGUS'})
v3 = v[:3] + [dict(v[4], em='2026-12-07T04:03:30')] + [dict(v[5], em='2026-12-07T04:31:00')]
caso('a sessão falou ANTES de o Argus responder: o fio continua no Argus', Q(v3) == {'ARGUS'})
caso('mesa vazia, sem nome → nenhuma sessão', acorda(M(('dono', 'alguém aí?'))) == set())
caso('"Vem olha para o escritório do Argus" é menção, não chamado: segue com a sessão (o Argus ficou quieto)', Q(M(('dono', 'Claudinho, olha'), (C, 'olhando'), ('dono', 'Vem olha para o escritório do Argus'))) == {C})
caso('"Abre Ajustes, Argus": o nome no fim chama', Q(M(('dono', 'Claudinho, olha'), (C, 'ok'), ('dono', 'Abre Ajustes, Argus'))) == {'ARGUS'})
caso('"…minhas mensagens claude?" = a sessão que estava falando', Q(M(('dono', 'Claudinho, oi'), (C, 'oi'), ('ARGUS', 'Entrei'), ('dono', 'você recebe minhas mensagens claude?'))) == {C})
caso('"Titan, …" é de um robô: nem a sessão nem o Argus', Q(M(('dono', 'Titan, como vão as finanças?'))) == {'TITAN'})
caso('mesa sem ninguém falando ainda: o Argus atende (a recepção)', Q(M(('dono', 'Oi'))) == {'ARGUS'})
# 09/12 04:51 (real): a sessão falou COM o dono ("Senhor, …") depois da última mensagem dele; a mensagem sem nome que vem é com ela —
# não com o Argus, que ele tinha chamado antes
sys.path.insert(0, L + '/work/stella/central'); import quem as Q
h = M(('dono', 'Argus vou te explicar, quando disse sem energia é da minha casa'), ('ARGUS', 'Entendi, senhor.'),
      (C, 'Senhor, recebi. A v669 já foi publicada no Teste.'), (C, 'Senhor, o senhor tem razão sobre o Argus.'),
      ('dono', 'O Pc esta ligado, o nobreak está mantendo ele'))
caso('a sessão que FALOU COM o dono ("Senhor, …") recebe a mensagem sem nome que vem (não o Argus do fio antigo)', Q.para_quem(h[-1], lambda: h) == {C} and acorda(h) == {C})
h = M(('dono', 'Argus, olha a tela'), ('ARGUS', 'Olhando, senhor.'), (C, 'Claudinho de bateria nova, na mesa.'), ('dono', 'e agora?'))
caso('o aviso no meio (sem falar com o dono) continua sem roubar o fio', Q.para_quem(h[-1], lambda: h) == {'ARGUS'})
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
