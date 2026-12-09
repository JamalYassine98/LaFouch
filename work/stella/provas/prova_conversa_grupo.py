# PROVA · CONVERSA DE GRUPO na mesa (aprovada pelo dono 07/12 04:16; work/esbocos/conversa-grupo): quem a mensagem do dono acorda
# (tools/mesa.py para_quem / e_comigo). Casos reais da mesa de 07/12 (a APP e o PC falando no meio roubavam a conversa).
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

# o caso de hoje: chamou a ESBOCO, a APP e o PC falaram no meio, o dono segue sem nome → é a ESBOCO
h = M(('dono', 'Esboço, tenho uma proposta'), ('ESBOCO', 'Pode dizer'), ('APP', 'APP renascida, na mesa.'), ('PC', 'Stella religada'),
      ('dono', 'concorda comigo que estou falando com você?'))
caso('sem nome segue com quem o dono chamou (APP e PC no meio não roubam)', acorda(h) == {'ESBOCO'})
caso('nome na frente chama só ela', acorda(M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('dono', 'App, veja o recado'))) == {'APP'})
caso('nome no MEIO não chama', acorda(M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('dono', 'se o app reinicia a mesa fecha?'))) == {'ESBOCO'})
caso('"todos" acorda todas', acorda(M(('dono', 'Todos, fênix'))) == set(mesa.SESSOES))
t = M(('dono', 'Todos, bom dia'), ('APP', 'bom dia'), ('NUVEM', 'bom dia'), ('dono', 'e o vídeo?'))
caso('depois de "todos", sem nome → a última voz', acorda(t) == {'NUVEM'})
caso('"Argus, exercício" não acorda nenhuma sessão', acorda(M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('dono', 'Argus, exercicio'))) == set())
a = M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('dono', 'Argus, exercicio'), ('ARGUS', 'começando'), ('dono', 'achou?'))
caso('depois de chamar o Argus, sem nome segue com o Argus (sessões dormem)', acorda(a) == set())
r = M(('dono', 'Esboço, oi'), ('APP', 'v668 no Teste'), ('ESBOCO', 'oi'), ('dono', 'isso já está no celular?', {'sessao': 'APP', 'em': '2026-12-07T04:01:00'}))
caso('ARRASTOU o balão da APP → só a APP (mesmo com o fio na ESBOCO)', acorda(r) == {'APP'})
r2 = r + M(('APP', 'sim'))[:0] + [{'em': '2026-12-07T04:09:00', 'de': 'claude', 'sessao': 'APP', 'texto': 'sim'},
                                   {'em': '2026-12-07T04:10:00', 'de': 'dono', 'texto': 'ótimo, e o resto?'}]
caso('depois de responder arrastando, o fio passa a ser a APP', acorda(r2) == {'APP'})
caso('responde com sessão estranha é ignorado (cai no fio)', acorda(M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('dono', 'e?', {'sessao': 'X<script>'}))) == {'ESBOCO'})
Q = lambda ms: mesa.para_quem(ms[-1], lambda: ms)
# o caso de 08/12 18:34 (real): o dono conversava com a ESBOCO, fez uma pergunta de lado ao Argus, a ESBOCO voltou a responder a ele,
# e o "recomendo você testar…" sem nome foi atendido pelo Argus ("Argus não falei com você, falei com o esboço") → é a ESBOCO
v = M(('dono', 'Excelente, percebeu uma coisa esboço?'), ('ESBOCO', 'Percebi, senhor'), ('dono', 'Argus, a sessão esboço esta ocupada agora?'),
      ('ARGUS', 'Sim, senhor'), ('ESBOCO', 'Entendi, senhor, e aceito o cargo'), ('dono', 'Recomendo você testar se o Argus usa o plano'))
caso('pergunta de lado ao Argus: a ESBOCO volta a falar → o dono segue com a ESBOCO (o Argus não responde)', acorda(v) == {'ESBOCO'} and Q(v) == {'ESBOCO'})
v2 = v[:4] + M(('dono', 'e quanto tempo leva?'))[-1:]; v2[-1]['em'] = '2026-12-07T04:30:00'
caso('pergunta de lado e ninguém mais falou: segue com o Argus', Q(v2) == {'ARGUS'})
v3 = v[:3] + [dict(v[4], em='2026-12-07T04:03:30')] + [dict(v[5], em='2026-12-07T04:31:00')]
caso('a ESBOCO falou ANTES de o Argus responder: o fio continua no Argus', Q(v3) == {'ARGUS'})
caso('mesa vazia, sem nome → ninguém', acorda(M(('dono', 'alguém aí?'))) == set())
Q = lambda ms: mesa.para_quem(ms[-1], lambda: ms)
caso('"Vem olha para o escritório do Argus" é menção, não chamado: segue com a ESBOCO (o Argus ficou quieto)', Q(M(('dono', 'Esboço, olha'), ('ESBOCO', 'olhando'), ('dono', 'Vem olha para o escritório do Argus'))) == {'ESBOCO'})
caso('"Abre Ajustes, Argus": o nome no fim chama', Q(M(('dono', 'Esboço, olha'), ('ESBOCO', 'ok'), ('dono', 'Abre Ajustes, Argus'))) == {'ARGUS'})
caso('"…minhas mensagens claude?" = a sessão que estava falando', Q(M(('dono', 'Esboço, oi'), ('ESBOCO', 'oi'), ('ARGUS', 'Entrei'), ('dono', 'você recebe minhas mensagens claude?'))) == {'ESBOCO'})
caso('"Titan, …" é de um robô: nenhuma sessão e nem o Argus', Q(M(('dono', 'Titan, como vão as finanças?'))) == {'TITAN'})
caso('mesa sem ninguém falando ainda: o Argus atende (a recepção)', Q(M(('dono', 'Oi'))) == {'ARGUS'})
# 09/12 04:51 (dono: "Esboço, eu falei com você e ele respondeu fora de ordem"): a ESBOCO falou COM o dono ("Senhor, …") depois da
# última mensagem dele; a mensagem sem nome que vem é com ela — não com o Argus, que ele tinha chamado antes
sys.path.insert(0, L + '/work/stella/central'); import quem as Q
h = M(('dono', 'Argus vou te explicar, quando disse sem energia é da minha casa'), ('ARGUS', 'Entendi, senhor.'),
      ('ESBOCO', 'Senhor, recebi. A v669 já foi publicada no Teste.'), ('ESBOCO', 'Senhor, o senhor tem razão sobre o Argus.'),
      ('dono', 'O Pc esta ligado, o nobreak está mantendo ele'))
caso('a sessão que FALOU COM o dono ("Senhor, …") recebe a mensagem sem nome que vem (não o Argus do fio antigo)', Q.para_quem(h[-1], lambda: h) == {'ESBOCO'} and acorda(h) == {'ESBOCO'})
h = M(('dono', 'Argus, olha a tela'), ('ARGUS', 'Olhando, senhor.'), ('ESBOCO', 'ESBOCO renascida, na mesa.'), ('dono', 'e agora?'))
caso('o aviso no meio (sem falar com o dono) continua sem roubar o fio', Q.para_quem(h[-1], lambda: h) == {'ARGUS'})
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
