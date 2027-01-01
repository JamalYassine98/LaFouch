"""AS LIÇÕES (atendimento.ordens · sabe.regras · casa_livros.lc · escola.carimbo): o dono ensina com dois-pontos, e vale na hora; os livros do projeto viram lições, uma vez só; cada uma diz de quem é e quem a
ensinou; e o uso só conta: nada sai da memória sozinho. Ela pergunta às lições antes de um motor de fora pensar."""
from de_mentira import caso, fim, memoria_nova, pasta
import os, time
import atendimento, cadernos, casos_da_conversa, fatos_da_loja, fichas, licoes, ordens_do_dono

manda = lambda frase, robo='argus': ordens_do_dono.cumpre(robo, frase)
da = lambda robo, frase: licoes.da_pergunta(robo, frase, quem='dono')
ao_motor = lambda robo, frase, **k: licoes.para_o_motor(robo, frase, quem='dono', **k)
L = lambda: cadernos.le('licoes.jsonl')
def poe(*linhas): cadernos.muda('licoes.jsonl', lambda X: X + [dict({'robo': 'lulinet', 'de': 'stella', 'estado': 'provada', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}, **x) for x in linhas])
def recusa(f):
    try: f(); return False
    except TypeError: return True


# O DONO ENSINA DIRETO
caso('“aprende: …” guarda, e ele diz que aprendeu', manda('Argus, aprende: a aba de inventário se chama Peças').startswith('Aprendi') and 'Peças' in da('argus', 'aperte o inventário'))
caso('e vai ao motor que for pensar', 'Peças' in ao_motor('argus', 'abre o inventario')); manda('Argus aprende: nunca diga que abriu sem ter aberto')
caso('“esquece: …” tira só aquela', manda('Argus, esquece: a aba de inventário se chama Peças').startswith('Esqueci') and 'Peças' not in da('argus', 'inventário') and 'nunca diga' in da('argus', 'qualquer coisa'))
caso('esquecer o que não existe: diz que não achou, e nada some', manda('Argus, esquece: zebra azul voadora').startswith('Não achei') and len(L()) == 1, L())
caso('sem os dois-pontos é conversa', [manda(f) for f in ('Argus, aperte Ajustes', 'Argus, aprova', 'esquece o trabalho por enquanto', 'Argus, é fato que 2 + 2 = 4?', 'o que mudou hoje?')] == [None] * 5)
caso('sem dizer de quem veio, ninguém grava: nada vira “do dono” de graça', recusa(lambda: licoes.ensina('argus', 'uma regra')) and recusa(lambda: licoes.ensina_resposta('argus', 'pergunta', 'Resposta.')) and recusa(lambda: fichas.ensina('frase', 'x')) and recusa(lambda: casos_da_conversa.guarda('argus', 'pedido', 'inicio', 'Resposta.')))

# DE QUEM É, E O ASSUNTO PRIMEIRO
poe({'robo': 'argus', 'texto': 'Quando não achar o botão, diga o nome que eu vejo.', 'estado': 'pendente'}); caso('a que espera o dono ainda não vale', 'Quando não achar' not in da('argus', 'botão câmbio'))
fichas.completa('entrega', 'lulinet', nomes=['frete', 'envio', 'prazo de entrega']); fichas.completa('formato de rosto', 'todos', nomes=['rosto redondo', 'tipo de rosto']); fichas.completa('Entrega', nomes=['correio'])
caso('a ficha do mesmo assunto não nasce duas vezes: os outros nomes se somam, e o que estava fica', len(fichas.todas()) == 2 and {'correio', 'frete'} <= set(fichas.todas()[0]['nomes']) and fichas.todas()[0]['oficio'] == 'lulinet', fichas.todas())
poe({'texto': 'Sem o prazo confirmado, diga que vai confirmar.', 'assunto': 'entrega'}, {'robo': 'todos', 'texto': 'Face arredondada fica bem com armação quadrada.', 'assunto': 'formato de rosto'}, {'texto': 'O correio antigo fechava cedo.', 'assunto': 'entrega', 'estado': 'aposentada'}, *({'texto': 'Lição %d sobre a vitrine.' % i, 'assunto': 'vitrine'} for i in range(40)))
t = da('lulinet', 'quanto custa o frete para Assunção?'); caso('a do assunto vem mesmo sem palavra igual, e as outras quarenta ficam de fora; a aposentada não volta', 'vai confirmar' in t and 'vitrine' not in t and 'correio antigo' not in t, t)
caso('o saber de todos serve a qualquer robô; o de um não vaza para outro', all('armação quadrada' in da(r, 'meu tipo de rosto') for r in ('lulinet', 'laulinet')) and 'vai confirmar' not in da('laulinet', 'e o frete?'))

# OS FATOS DA LOJA, num lugar só
caso('“fato: … = ainda não sei” fica escrito assim', 'ainda não sei' in manda('Argus, fato: prazo de entrega = ainda não sei') and fatos_da_loja.da_pergunta('e o frete?') == {'prazo de entrega': None}, fatos_da_loja.da_pergunta('e o frete?'))
caso('e vai ao motor com a ordem de não inventar', all(x in ao_motor('lulinet', 'qual o frete?') for x in ('ainda não sei', 'NÃO inventa')))
manda('fato: Prazo de Entrega = 3 dias úteis'); caso('ele diz o fato: troca-se num lugar só', fatos_da_loja.da_pergunta('frete') == {'prazo de entrega': '3 dias úteis'}, fatos_da_loja.da_pergunta('frete'))

# QUANTO CADA UMA É USADA: só conta
usos = lambda parte: next((l.get('usos', 0) for l in L() if parte in l['texto']), None); muda, vezes = cadernos.muda, []
cadernos.muda = lambda nome, m: (vezes.append(nome) if nome == 'licoes.jsonl' else None, muda(nome, m))[1]; licoes.guarda_usos(); vezes.clear(); antes = usos('vai confirmar')
for _ in range(5): ao_motor('lulinet', 'quanto é o frete?')
caso('cinco respostas não gravam nada: a conta fica juntando', not vezes and usos('vai confirmar') == antes)
ao_motor('lulinet', 'e o frete?', conta=False); licoes.guarda_usos(); caso('e vai ao caderno numa gravação só; o estudo lendo as fontes não conta', vezes == ['licoes.jsonl'] and usos('vai confirmar') == antes + 5 and usos('Lição 3 sobre') == 0, (vezes, usos('vai confirmar')))
licoes.JUNTA = 3; vezes.clear(); [ao_motor('laulinet', 'meu tipo de rosto') for _ in range(3)]; cheio = licoes.usos_cheios(); licoes.guarda_usos()
caso('ao encher, só diz que é hora: quem grava é quem atendeu, depois da resposta', cheio and vezes == ['licoes.jsonl'] and not licoes.usos_cheios()); licoes.JUNTA = 20; cadernos.muda = muda
cadernos.muda('licoes.jsonl', lambda X: [dict(l, em='2026-09-01T10:00:00') if 'vitrine' in l['texto'] or l.get('de') == 'dono' else l for l in X]); n = len(L())
caso('as paradas: só as que ela estudou, e ninguém usou em sessenta dias; a do dono, nunca', len(licoes.paradas()) == 40 and all('vitrine' in l['texto'] for l in licoes.paradas()), licoes.paradas()[:2])
t = manda('Argus, lições paradas'); caso('ele as lista, e não tira nenhuma', '40 lição' in t and 'Não tirei nenhuma' in t and len(L()) == n and 'vitrine' in da('lulinet', 'a vitrine'), t)

# OS LIVROS DO PROJETO
memoria_nova(); LIVROS = pasta(); escreve = lambda nome, *linhas: open(os.path.join(LIVROS, nome), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
escreve('01-gente.md', '# O JEITO COM GENTE (de todos)', '_Ofício: todos — livro._', '', '- Com uma visita na loja: educado e caloroso, sem pedir dados.  _(fonte: regra 4)_', '- Quem reclama quer ser ouvido antes de ser corrigido.  _(fonte: professor)_'); escreve('02-caminhos.md', '# OS CAMINHOS', '', '- O caminho da tela de Despesas é pelo menu.  _(fonte: código)_')
r = licoes.le_livros(LIVROS); caso('o que tem ofício é livro: cada linha vira lição dele, com a fonte; o que não tem é só consulta', r == {'novas': 2, 'sairam': 0, 'livros': 1} and all((l['de'], l['robo'], l['assunto'], l['estado']) == ('livro', 'todos', 'o jeito com gente', 'aprovada') for l in L()) and 'regra 4' in L()[0]['fonte'], (r, L()))
caso('ler de novo não repete', licoes.le_livros(LIVROS)['novas'] == 0 and len(L()) == 2)
caso('chega sozinha a qualquer robô quando tem a ver, e não entra quando não tem', all('educado e caloroso' in ao_motor(r, 'chegou uma visita na loja') for r in ('lulinet', 'argus')) and 'educado' not in ao_motor('argus', 'abre a tela de despesas'))
ordens_do_dono.cumpre('todos', 'esquece: quem reclama quer ser ouvido'); licoes.le_livros(LIVROS); caso('a que ele mandou esquecer não volta na leitura seguinte', not any('reclama' in l['texto'] for l in L()), L())
escreve('01-gente.md', '# O JEITO COM GENTE (de todos)', '_Ofício: todos — livro._', '', '- Com uma visita: educado, caloroso e breve.  _(fonte: regra 4)_'); r = licoes.le_livros(LIVROS)
caso('a linha mudou no livro: entra a nova, e a velha sai', (r['novas'], r['sairam']) == (1, 1) and [l['texto'] for l in L()] == ['Com uma visita: educado, caloroso e breve.'], (r, L()))
licoes.ensina('argus', 'Quando o dono apresenta uma visita, cumprimente e diga quem você é.', de='professor', assunto='visita', fonte='um caso'); licoes.ensina('argus', 'Quando o dono apresenta uma visita, cumprimente e diga quem você é.', de='professor')
caso('o professor ensina pelo mesmo caminho: vale já, e de novo troca, não duplica', [(l['de'], l['estado']) for l in L() if 'apresenta' in l['texto']] == [('professor', 'aprovada')] and 'cumprimente' in ao_motor('argus', 'esta é a visita que eu disse'), L())
caso('e o dono a tira como qualquer outra', manda('Argus, esquece: quando o dono apresenta uma visita').startswith('Esqueci'))
fim()
