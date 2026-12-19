import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O JUIZ NA CONVERSA, CONFERIDO (18/12): faz ao Intelecto que ESTÁ de pé (o da conversa, porta 8137; não liga nem desliga nada) algumas frases
# pelo MESMO caminho da conversa (memoria/aprende._do_intelecto: o catálogo põe até 14 fichas na mesa, ela escolhe, o juiz dá a nota) e mostra
# o que ela leu, a nota do juiz e o tempo. Só lê: não grava caso, lição nem dúvida. Pedido "estuda" (matéria intelecto).
sys.path[:0] = [casa.memoria(), casa.cerebro()]; import time, aprende, intelecto
from intelecto import maior
j = maior.duvida_entregue(); print('o juiz no cérebro: %s' % (dict(regua=j['regua'], prova=j['prova'], em=j['em']) if j else 'NÃO HÁ'))
print('o maior de pé: vivo %s · entrega o estado: %s · camadas na placa: %s · a placa: %s MiB' % (maior.vivo(), maior.entrega_estado(), maior.camadas(), maior.placa()))
F = ['bom dia', 'Argus, tudo certo?', 'quanto vendemos hoje?', 'obrigado, era isso', 'você me reconhece?', 'tem aquele do cabelo que não pesa?', 'qual é a capital da França?',
     'me conta uma piada', 'buenos días', '¿cuánto vendimos hoy?', 'gracias, eso era todo', 'tá mas e o negócio lá de ontem', 'abre os ajustes', 'quem sou eu?', 'boa noite, até amanhã']
M = aprende._mapa_fichas(); T = []
for f in F:
    t = time.time(); r = aprende._do_intelecto(f, 'argus', 'dono', M); T.append(time.time() - t)
    print('%-38s → %-34s %.1f s · %s' % (f, (r.get('situacao') or r.get('assunto')) if r else ('SOBE' if r is False else 'não leu'), T[-1], intelecto.ultima()[:230]))
print('tempo por frase: do meio %.1f s · a mais lenta %.1f s' % (sorted(T)[len(T) // 2], max(T)))
