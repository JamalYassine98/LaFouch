"""A ESCADA ESCOLHE O MOTOR, sobe sem recomeçar, e aprende onde começar (motores.escada · motores.rota · motores.desce · motores.amostra · motores.placar). O Groq e o Claude são de mentira, e o gasto também.
08/12: o menor gasto para os mesmos resultados · 13/12: ela aprende também para baixo."""
from de_mentira import caso, fim, memoria_nova
import json, os, threading
import cotas, escada, livro_das_cotas
from escada import groq_e_claude, motores, o_que_deu_certo as placar_dela, peso, rota, saude_dos_motores, uma_pergunta

cotas.usar(livro_das_cotas.LivroNaMemoria()); cotas.poe_plano('max', 1, 10); os.environ.update(GROQ_API_KEY='mentira', ANTHROPIC_API_KEY='mentira')
NUNCA, SEMPRE = (lambda: 1.0), (lambda: 0.0)                 # a sorte da conferência por amostra
groq_e_claude.SORTE = NUNCA
CHAMOU, LEU, DIZ = [], [], {}


def motor(d, texto, imagens=(), prazo=None, bolso=None, de_novo=False):
    CHAMOU.append(d['nome']); LEU.append(texto); disse = DIZ[d['nome']]
    if isinstance(disse, Exception): raise disse
    return json.dumps(disse), (rota.pedacos(texto), 50) if d.get('usd_mtok') else None


uma_pergunta.pergunta = motor
mesma, serve = (lambda a, b: a.get('resposta') == b.get('resposta')), (lambda r: isinstance(r.get('consulta'), dict) or float(r.get('certeza', 1)) >= 0.7)


def pergunta(peso_, **disse):
    DIZ.clear(); DIZ.update(disse); CHAMOU.clear(); LEU.clear(); saude_dos_motores.AQUI.clear(); return escada.conversa('pergunta', aceita=serve, compara=mesma, peso=peso_)


def menor(texto='x' * 8000, p='normal', tipo=None): return rota.de_menor_gasto(texto, p, tipo)[0]
def espera_a_amostra(): [t.join(5) for t in threading.enumerate() if t is not threading.current_thread() and t.daemon]


# O PESO, pelas palavras, antes de gastar
caso('o peso: simples · pesado · muito · normal', [peso.da_pergunta(t) for t in ('Argus, falta muito?', 'Argus, por que o Salvar some na tela Ajustes?', 'Argus, escreve a função em python', 'Argus, o que faz o botão +?')] == ['simples', 'pesado', 'muito', 'normal'])

# O GROQ BASTA: uma chamada, e nada se gasta
r = pergunta('simples', Groq={'resposta': 'Falta pouco, senhor.', 'certeza': 0.9}, Haiku={'resposta': 'x'})
caso('simples, e o Groq resolve: uma chamada só, e a conta é zero', CHAMOU == ['Groq'] and r['degrau'] == 'Groq' and r['gasto']['usd'] == 0, (CHAMOU, r))
r = pergunta('normal', Groq={'consulta': {'onde': 'memoria', 'busca': 'chat único'}}, Haiku={'resposta': 'x', 'certeza': 0.9})
caso('ele pediu um fato: o código o procura, e o Claude não é pago por isso', r['resposta'].get('consulta') and CHAMOU == ['Groq'], (r, CHAMOU))

# A ROTA DE MENOR GASTO
caso('normal e pesado começam no Haiku, o mais barato que ainda resolve; muito, direto no Opus', [menor(p=p) for p in ('normal', 'pesado', 'muito')] == ['Haiku', 'Haiku', 'Opus'], [rota.de_menor_gasto('x' * 8000, p) for p in ('normal', 'pesado', 'muito')])
caso('o que se espera gastar sai do tamanho do texto', rota.de_menor_gasto('x' * 16000)[1]['Haiku'] > rota.de_menor_gasto('x' * 8000)[1]['Haiku'] > 0)

# SOBE SEM RECOMEÇAR: cada um recebe o que os de baixo disseram
r = pergunta('pesado', Groq={'resposta': 'A', 'certeza': 0.5, 'fatos': ['um fato comprido']}, Haiku={'resposta': 'Talvez C, senhor.', 'certeza': 0.4}, Sonnet={'resposta': 'C, senhor.', 'certeza': 0.9}, Opus={'resposta': 'x'})
caso('o Groq e o Haiku sem certeza, o Sonnet resolve, e o Opus não é chamado', r['degrau'] == 'Sonnet' and CHAMOU == ['Groq', 'Haiku', 'Sonnet'], (r.get('degrau'), CHAMOU))
rascunhos = [t.split('RASCUNHOS DOS COLEGAS')[-1] for t in LEU]
caso('o Haiku lê o rascunho do Groq, só com o que decide', '- Groq:' in rascunhos[1] and 'um fato comprido' not in rascunhos[1], rascunhos[1])
caso('e o Sonnet, o do Haiku', 'Haiku (sem certeza' in rascunhos[2] and 'Talvez C' in rascunhos[2], rascunhos[2])
caso('a conta soma os dois', r['gasto']['usd'] > 0 and r['gasto']['pedacos'] > 0, r['gasto'])
r = pergunta('normal', Groq=motores.Pula('o Groq pediu 12 s de pausa'), Haiku={'resposta': 'ok, senhor.', 'certeza': 0.9})
caso('o Groq fora: o Claude responde', r['degrau'] == 'Haiku' and CHAMOU == ['Groq', 'Haiku'], (r.get('degrau'), CHAMOU))

# ELA APRENDE, com as subidas
for _ in range(12): placar_dela.bastou('causa', 'Haiku', False); placar_dela.bastou('conta', 'Haiku', True)
caso('o Haiku subiu 12 vezes neste tipo: ele passa a começar no Sonnet', menor(p='pesado', tipo='causa') == 'Sonnet')
caso('resolveu 12 vezes neste outro: continua no Haiku', menor(p='pesado', tipo='conta') == 'Haiku')
caso('as subidas dele não contam como erro do Groq', not placar_dela.costuma_errar('causa'))

# E COM A AMOSTRA: o de cima confere o que o Haiku disse com certeza
groq_e_claude.SORTE = SEMPRE
for _ in range(12):
    r = pergunta('pesado', Groq={'resposta': 'A', 'certeza': 0.5}, Haiku={'resposta': 'Errado, senhor.', 'certeza': 0.95}, Sonnet={'resposta': 'Certo, senhor.', 'certeza': 0.95}, Opus={'resposta': 'x'}); espera_a_amostra()
caso('ele responde na hora, e o Sonnet confere ao lado', r['degrau'] == 'Haiku' and any('confere esta resposta do Haiku' in c for c in r['caminho']), r['caminho'])
caso('errou 12 vezes com certeza: a chance dele cai abaixo do piso, e o tipo começa no Sonnet', placar_dela.chance('Haiku', 'pesado', 'outro') < rota.PISO and menor(p='pesado', tipo='outro') == 'Sonnet', placar_dela.chance('Haiku', 'pesado', 'outro'))
groq_e_claude.SORTE = NUNCA

# O MOTOR DE UM TRABALHO, da cabeça ou de um olho
motor_do = lambda *T: [escada.modelo_sessao(t)[0] for t in T]; memoria_nova()
M = motor_do('conta quantas telas tem o mapa', 'compara o retrato da tela Início com a foto', 'implementa o item 141 em src/', 'por que a prova caiu?')
caso('contar: haiku · comparar: sonnet · implementar: opus · investigar a causa: sonnet', M == ['haiku', 'sonnet', 'opus', 'sonnet'], M)
M = motor_do('Implemente o item 141', 'Leia docs/APP-MAPA.md e responda quantas telas', 'Corrija o botão', 'Liste os recados')
caso('no imperativo também', M == ['opus', 'haiku', 'opus', 'haiku'], M)

# ELA APRENDE PARA BAIXO (13/12)
frase = next(t for t in ('por que o botão %d sumiu dos Ajustes?' % i for i in range(99)) if not rota.desce_agora(t)); antes = escada.decide(frase)[0]
for _ in range(12): placar_dela.bastou(placar_dela.tipo_dificil('pesado'), 'Groq', True)
depois = escada.decide(frase)[0]; memoria_nova()
for _ in range(12): placar_dela.bastou(placar_dela.tipo_dificil('pesado'), 'Groq', False)
caso('a pesada vai direto ao Claude; o Groq deu conta 12 vezes, e ela começa nele; falhou 12, e volta', (antes, depois, escada.decide(frase)[0]) == ('claude', 'conversa', 'claude'), (antes, depois))
memoria_nova(); trabalho = next(t for t in ('compara o retrato %d da tela Início com a foto de hoje e diz o que mudou' % i for i in range(99)) if not rota.desce_agora(t)); p = escada.modelo_sessao(trabalho, 'OLHO2')[1]
for _ in range(10): escada.anota_olho('OLHO2', p, 'haiku', True)
firme = escada.modelo_sessao(trabalho, 'OLHO2')[0]
for _ in range(3): escada.anota_olho('OLHO2', p, 'haiku', False)
caso('o olho: o Haiku deu conta 10 de 10, e o trabalho começa nele; caiu para 10 de 13, e volta ao Sonnet', (firme, escada.modelo_sessao(trabalho, 'OLHO2')[0]) == ('haiku', 'sonnet'), firme)
memoria_nova(); da_vez = next(t for t in ('x' * 4000 + str(i) for i in range(1000)) if rota.desce_agora(t))
caso('uma frase em cada dez tenta o degrau de baixo, e a mesma frase decide sempre igual', menor(da_vez, 'muito') == menor(da_vez, 'muito') == 'Sonnet' and 80 <= sum(rota.desce_agora('f%d' % i) for i in range(1000)) <= 120, menor(da_vez, 'muito'))
fim()
