# PROVA · CONVERSA DE GRUPO na mesa (aprovada pelo dono 07/12 04:16; work/esbocos/conversa-grupo): quem a mensagem do dono acorda
# (tools/mesa.py para_quem / e_comigo). Casos reais da mesa de 07/12 (a OBRA e o PC falando no meio roubavam a conversa).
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

# o caso de hoje: chamou a TRACO, a OBRA e o PC falaram no meio, o dono segue sem nome → é a TRACO
h = M(('dono', 'Traço, tenho uma proposta'), ('TRACO', 'Pode dizer'), ('OBRA', 'OBRA renascida, na mesa.'), ('OFICINA', 'Stella religada'),
      ('dono', 'concorda comigo que estou falando com você?'))
caso('sem nome segue com quem o dono chamou (OBRA e OFICINA no meio não roubam)', acorda(h) == {'TRACO'})
caso('nome na frente chama só ela', acorda(M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('dono', 'Obra, veja o recado'))) == {'OBRA'})
caso('nome no MEIO não chama', acorda(M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('dono', 'se o app reinicia a mesa fecha?'))) == {'TRACO'})
caso('"todos" acorda todas', acorda(M(('dono', 'Todos, fênix'))) == set(mesa.SESSOES))
t = M(('dono', 'Todos, bom dia'), ('OBRA', 'bom dia'), ('COFRE', 'bom dia'), ('dono', 'e o vídeo?'))
caso('depois de "todos", sem nome → a última voz', acorda(t) == {'COFRE'})
caso('"Argus, exercício" não acorda nenhuma sessão', acorda(M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('dono', 'Argus, exercicio'))) == set())
a = M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('dono', 'Argus, exercicio'), ('ARGUS', 'começando'), ('dono', 'achou?'))
caso('depois de chamar o Argus, sem nome segue com o Argus (sessões dormem)', acorda(a) == set())
r = M(('dono', 'Traço, oi'), ('OBRA', 'v668 no Teste'), ('TRACO', 'oi'), ('dono', 'isso já está no celular?', {'sessao': 'OBRA', 'em': '2026-12-07T04:01:00'}))
caso('ARRASTOU o balão da OBRA → só a OBRA (mesmo com o fio na TRACO)', acorda(r) == {'OBRA'})
r2 = r + M(('OBRA', 'sim'))[:0] + [{'em': '2026-12-07T04:09:00', 'de': 'claude', 'sessao': 'OBRA', 'texto': 'sim'},
                                   {'em': '2026-12-07T04:10:00', 'de': 'dono', 'texto': 'ótimo, e o resto?'}]
caso('depois de responder arrastando, o fio passa a ser a OBRA', acorda(r2) == {'OBRA'})
caso('responde com sessão estranha é ignorado (cai no fio)', acorda(M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('dono', 'e?', {'sessao': 'X<script>'}))) == {'TRACO'})
Q = lambda ms: mesa.para_quem(ms[-1], lambda: ms)
# o caso de 08/12 18:34 (real): o dono conversava com a TRACO, fez uma pergunta de lado ao Argus, a TRACO voltou a responder a ele,
# e o "recomendo você testar…" sem nome foi atendido pelo Argus ("Argus não falei com você, falei com o traço") → é a TRACO
v = M(('dono', 'Excelente, percebeu uma coisa traço?'), ('TRACO', 'Percebi, senhor'), ('dono', 'Argus, a sessão traço esta ocupada agora?'),
      ('ARGUS', 'Sim, senhor'), ('TRACO', 'Entendi, senhor, e aceito o cargo'), ('dono', 'Recomendo você testar se o Argus usa o plano'))
caso('pergunta de lado ao Argus: a TRACO volta a falar → o dono segue com a TRACO (o Argus não responde)', acorda(v) == {'TRACO'} and Q(v) == {'TRACO'})
v2 = v[:4] + M(('dono', 'e quanto tempo leva?'))[-1:]; v2[-1]['em'] = '2026-12-07T04:30:00'
caso('pergunta de lado e ninguém mais falou: segue com o Argus', Q(v2) == {'ARGUS'})
v3 = v[:3] + [dict(v[4], em='2026-12-07T04:03:30')] + [dict(v[5], em='2026-12-07T04:31:00')]
caso('a TRACO falou ANTES de o Argus responder: o fio continua no Argus', Q(v3) == {'ARGUS'})
caso('mesa vazia, sem nome → ninguém', acorda(M(('dono', 'alguém aí?'))) == set())
Q = lambda ms: mesa.para_quem(ms[-1], lambda: ms)
caso('"Vem olha para o escritório do Argus" é menção, não chamado: segue com a TRACO (o Argus ficou quieto)', Q(M(('dono', 'Traço, olha'), ('TRACO', 'olhando'), ('dono', 'Vem olha para o escritório do Argus'))) == {'TRACO'})
caso('"Abre Ajustes, Argus": o nome no fim chama', Q(M(('dono', 'Traço, olha'), ('TRACO', 'ok'), ('dono', 'Abre Ajustes, Argus'))) == {'ARGUS'})
caso('"…minhas mensagens claude?" = a sessão que estava falando', Q(M(('dono', 'Traço, oi'), ('TRACO', 'oi'), ('ARGUS', 'Entrei'), ('dono', 'você recebe minhas mensagens claude?'))) == {'TRACO'})
caso('"Titan, …" é de um robô: nenhuma sessão e nem o Argus', Q(M(('dono', 'Titan, como vão as finanças?'))) == {'TITAN'})
caso('mesa sem ninguém falando ainda: o Argus atende (a recepção)', Q(M(('dono', 'Oi'))) == {'ARGUS'})
# 09/12 04:51 (dono: "Traço, eu falei com você e ele respondeu fora de ordem"): a TRACO falou COM o dono ("Senhor, …") depois da
# última mensagem dele; a mensagem sem nome que vem é com ela — não com o Argus, que ele tinha chamado antes
sys.path.insert(0, L + '/work/stella/central'); import quem as Q
h = M(('dono', 'Argus vou te explicar, quando disse sem energia é da minha casa'), ('ARGUS', 'Entendi, senhor.'),
      ('TRACO', 'Senhor, recebi. A v669 já foi publicada no Teste.'), ('TRACO', 'Senhor, o senhor tem razão sobre o Argus.'),
      ('dono', 'O Pc esta ligado, o nobreak está mantendo ele'))
caso('a sessão que FALOU COM o dono ("Senhor, …") recebe a mensagem sem nome que vem (não o Argus do fio antigo)', Q.para_quem(h[-1], lambda: h) == {'TRACO'} and acorda(h) == {'TRACO'})
h = M(('dono', 'Argus, olha a tela'), ('ARGUS', 'Olhando, senhor.'), ('TRACO', 'TRACO renascida, na mesa.'), ('dono', 'e agora?'))
caso('o aviso no meio (sem falar com o dono) continua sem roubar o fio', Q.para_quem(h[-1], lambda: h) == {'ARGUS'})
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
