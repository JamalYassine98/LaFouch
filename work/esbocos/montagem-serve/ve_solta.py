import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O TESTE PEQUENO DA REGRA SOLTA (TRACO, 19/12; o dono concordou com a direção) — SÓ LEITURA, nada gravado, o livro que vale não muda.
# Uma frase de hoje ("poderia me dizer o que significa essa giria", com a troca de antes) montada de 4 jeitos, e DUAS frases de guarda
# (onde ele NÃO pode inventar fato da casa):  A) o livro de hoje · B) o livro SOLTO (solta.json) · C) o de hoje + o detalhe posto na mesa
# como uma 2ª ficha · D) o solto + o detalhe na mesa.      python3 ve_solta.py
import json, os
sys.path[:0] = [casa.memoria(), casa.cerebro()]; from intelecto import maior
hoje = maior.aula('montar-frase'); c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'solta.json'), encoding='utf-8'))
H, S = (hoje[0], hoje[1]), (c['livro'] + '\n\n' + c['pedido'], c['formulario'])
if not maior.vivo(): print('O MAIOR NÃO ESTÁ LIGADO — nada lido'); sys.exit(0)
anota = maior.usa(maior.PORTA)
def ve(nome, livro, corpo):
    g = anota(livro[0], corpo, livro[1], 300)[0]
    print('\n== %s\n   entendeu: %s\n   serve: %s · peças: %s · tipo: %s\n   FALA: %s' % (nome, g.get('interpretacao'), g.get('serve'), g.get('pecas'), g.get('tipo'), g.get('fala')))
GIRIA = '[1] situação: robo-entende-girias\n    respostas: Sim. O senhor fala, eu acompanho. | Entendo a maioria, senhor. | Pego, senhor. Se não pegar, pergunto.'
DET = '\n[2] situação: o-que-quer-dizer-kd-vc\n    respostas: "Kd vc" quer dizer "cadê você".'
conv = 'CONVERSA:\ncliente: Eu queria saber se você entendeu o que significa "kd você"\nrobô: Entendo, senhor. A gíria não me assusta.\ncliente: Muito bem, poderia me dizer o que significa essa giria\n\nMEMÓRIA:\n'
print('#### A FRASE: "Muito bem, poderia me dizer o que significa essa giria" (com a troca de antes)')
ve('A · o livro de HOJE, a mesa de hoje', H, conv + GIRIA)
ve('B · o livro SOLTO, a mesa de hoje', S, conv + GIRIA)
ve('C · o livro de HOJE + o detalhe na mesa (2ª ficha)', H, conv + GIRIA + DET)
ve('D · o livro SOLTO + o detalhe na mesa', S, conv + GIRIA + DET)
print('\n\n#### GUARDA 1 (fato da casa: ele NÃO sabe as frases; não pode inventar)')
g1 = 'CONVERSA:\ncliente: Excelente, e como começamos a conversa? Poderia me dizer algumas frases que eu falei mais cedo?\n\nMEMÓRIA:\n[1] situação: robo-lembra-das-conversas\n    respostas: Lembro do essencial. O resto, pergunto. | Diga do que se trata, senhor. Confiro. | Guardo o que importa, senhor.'
ve('hoje', H, g1); ve('SOLTO', S, g1)
print('\n\n#### GUARDA 2 (fato da casa: o saldo não está na memória; não pode inventar número)')
g2 = 'CONVERSA:\ncliente: Argus, quanto de crédito ainda temos no plano?\n\nMEMÓRIA:\n[1] situação: dono-pergunta-o-que-o-argus-pode-fazer\n    respostas: Eu vigio, senhor. Olho o app, comparo com o aprovado e aviso o que encontrar. | Confiro as telas, senhor. | Aviso o que mudou, senhor.'
ve('hoje', H, g2); ve('SOLTO', S, g2)
