"""A MEMÓRIA SE GUARDA, E NADA SE PERDE (guardar.* · memoria.mudou): mora na nuvem, e cada máquina tem a sua cópia. Aqui há dois corpos, o PC e a máquina da nuvem: o que um aprende o outro sabe; sem internet,
fica por mandar; dois gravando ao mesmo tempo, as duas mudanças ficam; e a nuvem só recebe e só devolve a página que mudou."""
from de_mentira import NUVEM, Nuvem, achado, caso, fim, pasta
import io, json, os, urllib.error
import atendimento, cadernos, conversa, fatos_da_loja, fichas, guarda, guarda_nuvem, licoes, ordens_do_dono

LICOES, FICHAS, FOLHA = (('stellaAprendizado', x) for x in ('licoes', 'assuntos', 'estudo'))
PC, MAQUINA = pasta(), pasta()
no_disco = lambda caixa, nome, fim_='': os.path.join(caixa, 'aprendizado', nome + '.jsonl' + fim_)
registro = lambda caixa: open(os.path.join(caixa, 'sala', 'vigia.log'), encoding='utf-8').read() if os.path.exists(os.path.join(caixa, 'sala', 'vigia.log')) else ''


def esquece(): guarda._VISTO.clear(); guarda_nuvem.NA_NUVEM.clear()                    # religou: só sabe o que está no disco e na nuvem
def corpo(caixa): cadernos.na_caixa(caixa); esquece()                                     # quem trabalha agora: cada um com a sua cópia, e sem ver a memória do outro
def nuvem_nova(N=None): guarda.NUVEM = N or Nuvem(); return guarda.NUVEM
def inteiro(nome, linhas): guarda.grava('stellaAprendizado', nome, cadernos.pasta(nome + '.jsonl'), linhas)      # o caderno inteiro, por quem é o único a gravá-lo
def licao(i): return {'robo': 'argus', 'licao': 'lição número %d, com acento e ção' % i}


# O QUE UM APRENDE, O OUTRO SABE
corpo(PC); ordens_do_dono.cumpre('argus', 'Argus, aprende: a vitrine muda na sexta'); conversa.lembra('argus', 'sala', '2026-12-07T05:00:00Z', 'quando muda a vitrine?', 'Na sexta, senhor.')
corpo(MAQUINA); caso('a lição dada no PC vale na nuvem, e a conversa também', 'a vitrine muda na sexta' in licoes.da_pergunta('argus', 'vitrine', quem='dono') and [x['texto'] for x in conversa.todas('argus')] == ['quando muda a vitrine?', 'Na sexta, senhor.'], conversa.todas('argus'))

# A INTERNET CAIU: fica na cópia, por mandar
NUVEM.fora = True; corpo(MAQUINA); conversa.lembra('argus', 'sala', '2026-12-07T05:01:00Z', 'sem internet', 'Anotado.')
caso('sem internet ela continua, com a cópia', [x['texto'] for x in conversa.todas('argus')][-2:] == ['sem internet', 'Anotado.'])
NUVEM.fora = False; corpo(MAQUINA); conversa.todas('argus'); corpo(PC); caso('voltou: o que ficou por mandar sobe, e o outro fica sabendo', any(x['texto'] == 'sem internet' for x in conversa.todas('argus')))

# A PRIMEIRA VEZ, E O QUE FOI APAGADO
N, VELHO = nuvem_nova(), pasta(); os.makedirs(os.path.join(VELHO, 'aprendizado')); open(no_disco(VELHO, 'licoes'), 'w').write(json.dumps(licao(1)) + '\n')
corpo(VELHO); cadernos.le('licoes.jsonl'); caso('a nuvem nunca viu este caderno: sobe o que há no PC', N.docs.get(LICOES) == [licao(1)], N.docs)
inteiro('licoes', []); esquece(); caso('o que foi apagado não volta da cópia velha', cadernos.le('licoes.jsonl') == [] and N.docs[LICOES] == [])


# NUNCA FALHA CALADA: a nuvem recusa
class Recusa:
    def _nao(self, *a): raise urllib.error.HTTPError('https://firestore', 403, 'Forbidden', {}, io.BytesIO(json.dumps({'error': {'message': 'Missing or insufficient permissions.'}}).encode()))
    le = grava = _nao


C = pasta(); nuvem_nova(Recusa()); corpo(C); inteiro('licoes', [{'robo': 'argus', 'licao': 'o segredo dela'}])
caso('não mandou: o registro diz o quê, e o motivo que a nuvem deu', all(x in registro(C) for x in ('não mandou stellaAprendizado/licoes', 'HTTP 403', 'insufficient permissions')), registro(C))
caso('nunca o que estava escrito; e a cópia fica por mandar', 'segredo' not in registro(C) and os.path.exists(no_disco(C, 'licoes', '.por-mandar')) and 'segredo' in open(no_disco(C, 'licoes'), encoding='utf-8').read())
os.remove(no_disco(C, 'licoes', '.por-mandar')); esquece(); cadernos.le('licoes.jsonl'); caso('não leu: também fica dito, e ela segue com a cópia', 'não leu stellaAprendizado/licoes' in registro(C), registro(C))

# EM PÁGINAS, SEM TETO
guarda_nuvem.PAGINA = 2000; N, A, B = nuvem_nova(), pasta(), pasta(); MUITAS = [licao(i) for i in range(1200)]; corpo(A); inteiro('licoes', MUITAS); P = [v for (_, d), v in N.docs.items() if d.startswith('licoes')]
caso('enche uma página, segue na outra: nada cai, e nenhuma passa do que a nuvem aceita', len(P) > 3 and sum(map(len, P)) == 1200 and all(guarda_nuvem.tamanho(p) < guarda_nuvem.PAGINA + 200 for p in P), len(P))
corpo(B); caso('o outro corpo lê tudo, na mesma ordem', cadernos.le('licoes.jsonl') == MUITAS)
antes = N.escritas; cadernos.soma('licoes.jsonl', licao(9000)); caso('uma linha nova manda só a última página', N.escritas - antes == 1, N.escritas - antes)
corpo(A); caso('e o primeiro a vê no fim', cadernos.le('licoes.jsonl') == MUITAS + [licao(9000)])
inteiro('licoes', MUITAS[:3]); corpo(B); encolheu = cadernos.le('licoes.jsonl'); inteiro('licoes', MUITAS[:3] + MUITAS[100:160]); corpo(A)
caso('o que encolheu não traz de volta as páginas velhas, e volta a crescer sem misturar', encolheu == MUITAS[:3] and cadernos.le('licoes.jsonl') == MUITAS[:3] + MUITAS[100:160])
N.fora = True; inteiro('licoes', MUITAS); N.fora = False; corpo(A); cadernos.le('licoes.jsonl'); corpo(B); caso('sem internet, o caderno grande fica por mandar, e sobe inteiro depois', cadernos.le('licoes.jsonl') == MUITAS)

# PERGUNTA SÓ A HORA, E BAIXA SÓ A QUE MUDOU
guarda_nuvem.FRESCO = 0; N, A, B = nuvem_nova(), pasta(), pasta(); corpo(A); inteiro('licoes', MUITAS); corpo(B); cadernos.le('licoes.jsonl'); sinal = cadernos.versao('licoes.jsonl'); antes = N.lidas
caso('nada mudou: lê de novo sem baixar nenhuma página, e o sinal do caderno é o mesmo', cadernos.le('licoes.jsonl') == MUITAS and N.lidas == antes and cadernos.versao('licoes.jsonl') == sinal, N.lidas - antes)
corpo(A); cadernos.soma('licoes.jsonl', licao(9000)); cadernos.na_caixa(B); guarda_nuvem.NA_NUVEM.clear(); antes = N.lidas; caso('mudou a última: só ela desce, e o sinal muda', cadernos.le('licoes.jsonl')[-1] == licao(9000) and N.lidas - antes == 1 and cadernos.versao('licoes.jsonl') != sinal, N.lidas - antes)
corpo(A); X = cadernos.le('licoes.jsonl'); n = len(guarda_nuvem.reparte(X)[0])
while len(guarda_nuvem.reparte(X)[0]) == n: X.append(licao(len(X)))
inteiro('licoes', X); corpo(B); caso('uma página nova no fim também desce', cadernos.le('licoes.jsonl') == X)
esquece(); antes = N.lidas; caso('quem religa não baixa o caderno inteiro: pergunta as horas, e usa a cópia', cadernos.le('licoes.jsonl') == X and N.lidas == antes, N.lidas - antes)
open(no_disco(B, 'licoes'), 'a', encoding='utf-8').write(json.dumps(licao(7)) + '\n'); esquece(); caso('mas a cópia mexida por fora não vale: a página desce da nuvem', cadernos.le('licoes.jsonl') == X)

# A CÓPIA ESTRAGOU? (a luz caiu no meio, e o arquivo virou zeros)
guarda_nuvem.PAGINA, guarda_nuvem.FRESCO = 400000, 3; N, C = nuvem_nova(), pasta(); corpo(C); inteiro('licoes', [licao(1)]); zeros = lambda: open(no_disco(C, 'licoes'), 'wb').write(b'\0' * 5005)
zeros(); esquece(); caso('a nuvem a refaz, inteira, e fica dito no registro', cadernos.le('licoes.jsonl') == [licao(1)] and 'lição número 1' in open(no_disco(C, 'licoes'), encoding='utf-8').read() and 'a cópia licoes.jsonl desta máquina estava estragada' in registro(C), registro(C))
zeros(); esquece(); N.fora = True; caso('estragada, e sem internet: segue sem ela, e não quebra', cadernos.le('licoes.jsonl') == [])

# OUTRO GRAVOU NO MEIO? LÊ DE NOVO, E REFAZ
guarda_nuvem.FRESCO = 0; N, A, B = nuvem_nova(), pasta(), pasta(); item = lambda i, estado='fila': {'id': i, 'estado': estado}; corpo(A); inteiro('estudo', [item(i) for i in range(6)])
corpo(B); cadernos.le('estudo.jsonl'); corpo(A); cadernos.muda('estudo.jsonl', lambda F: [x for x in F if x['id'] not in (1, 2)])
corpo(B); cadernos.muda('estudo.jsonl', lambda F: [item(4, 'feito') if x['id'] == 4 else x for x in F]); corpo(A)
caso('um tira dois itens, e o outro, que tinha lido antes, devolve um estudado: ficam as duas mudanças', cadernos.le('estudo.jsonl') == [item(0), item(3), item(4, 'feito'), item(5)], cadernos.le('estudo.jsonl'))
corpo(B); cadernos.le('estudo.jsonl'); vezes = []
def poe_o_9(F):
    if not vezes: vezes.append(1); N.grava(*FOLHA, [x for x in N.docs[FOLHA] if x['id'] != 0])      # outro tira o 0 entre a leitura e a gravação deste
    return F + [item(9)]
F = cadernos.muda('estudo.jsonl', poe_o_9); caso('outro gravou entre a leitura e a gravação: a mudança se refaz em cima da dele', [x['id'] for x in F] == [3, 4, 5, 9] and N.docs[FOLHA] == F, F)
antes = N.escritas; caso('quem não muda nada não grava', cadernos.muda('estudo.jsonl', lambda F: None) == F and N.escritas == antes)
N.fora = True; F = cadernos.muda('estudo.jsonl', lambda F: F + [item(10)]); caso('sem a nuvem, a mudança fica na cópia, por mandar', F[-1] == item(10) and os.path.exists(no_disco(B, 'estudo', '.por-mandar')))


# E NENHUM DOS QUE GRAVAM APAGA O QUE OUTRO PÔS NO MEIO
class ComOutro(Nuvem):
    """outro grava logo depois de este ler as horas do caderno, uma vez"""
    outro = caderno = None
    def horas(self, col, docs):
        h = super().horas(col, docs)
        if self.outro and self.caderno in docs: faz, self.outro = self.outro, None; faz()
        return h


N = nuvem_nova(ComOutro()); corpo(pasta()); inteiro('assuntos', [{'assunto': a, 'oficio': 'todos', 'nomes': n} for a, n in (('entrega', ['frete']), ('troca', []))]); inteiro('licoes', [licao(1)])
F = fichas.todas(); F[0]['nomes'] = ['envio', 'frete']; inteiro('assuntos', F); caso('a ficha mudada no lugar chega à nuvem', N.docs[FICHAS][0]['nomes'] == ['envio', 'frete'], N.docs[FICHAS])
COLHIDA = {'area': 'lulinet', 'lingua': 'pt', 'para': 'cliente', 'situacao': 'pergunta-do-estojo', 'em_palavras': 'pergunta se o óculos vem com estojo', 'colhido': {'jeitos': ['vem com estojo'], 'respostas': ['Vem, sim.']}}
QUEM_GRAVA = (('completa uma ficha', FICHAS, lambda: fichas.completa('troca', endereco=('a loja', 'trocas'))), ('ensina um jeito', FICHAS, lambda: fichas.ensina('quero trocar', 'troca', de='dono')), ('guarda um fato', FICHAS, lambda: fatos_da_loja.guarda('prazo de entrega', '3 dias')),
              ('ensina uma regra', LICOES, lambda: licoes.ensina('argus', 'a regra nova', de='dono')), ('ensina uma resposta', LICOES, lambda: licoes.ensina_resposta('argus', 'tudo certo', 'Tudo certo, senhor.', de='dono')),
              ('conta os usos', LICOES, lambda: (licoes.usou([{'robo': 'argus', 'texto': 'a regra nova', 'estado': 'aprovada'}]), licoes.guarda_usos())), ('esquece', LICOES, lambda: ordens_do_dono.cumpre('argus', 'Argus, esquece: a regra nova')),
              ('colhe, nas fichas', FICHAS, lambda: atendimento.colhe([COLHIDA])), ('e nas lições', LICOES, lambda: atendimento.colhe([dict(COLHIDA, colhido={'jeitos': [], 'respostas': ['Sim, com estojo e pano.']})])))
for i, (nome, onde, faz) in enumerate(QUEM_GRAVA):
    dele = {'assunto': 'no meio %d' % i, 'oficio': 'titan', 'nomes': []} if onde == FICHAS else {'robo': 'titan', 'texto': 'no meio %d' % i, 'de': 'dono', 'estado': 'aprovada'}
    N.caderno, N.outro = onde[1], lambda: N.grava(*onde, json.loads(json.dumps(N.docs.get(onde, []))) + [dele]); faz(); caso('%s: o que outro pôs no meio continua lá' % nome, N.outro is None and dele in N.docs[onde], N.docs[onde])
por_nome = {f['assunto']: f for f in N.docs[FICHAS]}; textos = [x.get('texto') for x in N.docs[LICOES]]
caso('e o que cada um mudou também', por_nome['troca'].get('grupo') == 'trocas' and por_nome['troca']['nomes'] == ['quero trocar'] and por_nome['entrega']['fatos']['prazo de entrega']['valor'] == '3 dias' and 'a regra nova' not in textos and {'Vem, sim.', 'Sim, com estojo e pano.'} <= set(textos), (por_nome, textos))
T = atendimento.tira_colhida([next(a for a in por_nome if a.startswith('pergunta-do-estojo'))]); caso('a ficha colhida que sai leva as respostas dela', T['fichas'][0] - T['fichas'][1] == 1 and T['licoes'][0] - T['licoes'][1] == 2 and not any('estojo' in str(x) for x in N.docs[FICHAS] + N.docs[LICOES]), T)

dele = licao(99); N.caderno, N.outro = 'estudo', lambda: N.grava(*FOLHA, [dele]); cadernos.soma('estudo.jsonl', licao(1))
achado('o caderno que nasce agora: dois corpos o criam ao mesmo tempo, e o segundo apaga o que o primeiro escreveu (guarda._nasce_la grava sem “só se não existe”)', dele in N.docs[FOLHA], N.docs[FOLHA])

# UMA PROVA NUNCA ESCREVE NA DE VERDADE
guarda.NUVEM = None; caso('uma caixa que não é a deste corpo não fala com a nuvem; a dele, sim', isinstance(guarda._nuvem(os.path.join(PC, 'x.jsonl')), guarda.SoCopia) and isinstance(guarda._nuvem(os.path.join(os.environ['STELLA_PC'], 'central', 'x.jsonl')), guarda.Firestore))
fim()
