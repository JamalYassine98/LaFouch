# PROVA · O LIVRO DAS COTAS: sem nuvem e sem motor nenhum (o livro em memória, um tempo de mentira)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import calendar, os, re, tempfile, time
os.environ['HOME'] = tempfile.mkdtemp()                     # nenhum plano nesta máquina: o Claude só pelas contas
for k in ('CLAUDE_CODE_OAUTH_TOKEN', 'GROQ_API_KEY'): os.environ.pop(k, None)
os.environ.update(ANTHROPIC_API_KEY='de-mentira', ANTHROPIC_RESERVA_API_KEY='de-mentira')
import cotas, escada, livro_das_cotas
from escada import quem_paga
ruins = []
def caso(nome, ok, extra=''): print(('ok     ' if ok else 'FALHOU ') + nome + ('' if ok else ' · %s' % (extra,))); ok or ruins.append(nome)
T = calendar.timegm((2026, 12, 6, 12, 0, 0)); DIA = 86400


class Conta(livro_das_cotas.LivroNaMemoria):
    """o livro em memória, que conta quantas vezes a Central recebeu"""
    def __init__(self): super().__init__(); self.vezes = 0
    def poe_pendencia(self, id_, aviso): super().poe_pendencia(id_, aviso); self.vezes += 1


def novo(plano=('max', 15, 10)): L = Conta(); cotas.usar(L); plano and cotas.poe_plano(*plano); return L


# o aviso vai uma vez só (01/01)
L = novo(); cotas.gastou('testlab_fisico_min', 25, T); [cotas.gastou('testlab_fisico_min', .5, T) for _ in range(4)]
caso('passou de 80%, e gastou mais quatro vezes: um aviso', L.vezes == 1 and not L.pend['cota-testlab_fisico_min']['grave'], L.vezes)
cotas.gastou('testlab_fisico_min', 4, T); cotas.gastou('testlab_fisico_min', 1, T); caso('acabou: o aviso novo fica no lugar do velho', L.vezes == 2 and L.pend['cota-testlab_fisico_min']['grave'])
caso('e vale até a página acabar', L.pend['cota-testlab_fisico_min']['ate'] == calendar.timegm((2026, 12, 7, 0, 0, 0)) * 1000); caso('no dia seguinte, cabe de novo', cotas.pode('testlab_fisico_min', 25, T + DIA))
regras = open(os.path.join(casa.raiz(), 'firestore.teste.rules'), encoding='utf-8').read(); aceita = set(re.findall(r"'(\w+)'", re.search(r"match /stellaPendencias/.*?hasOnly\(\[(.*?)\]\)", regras, re.S).group(1)))
caso('a nuvem aceita todo campo que o aviso leva', all(set(a) <= aceita for a in L.pend.values()), {k for a in L.pend.values() for k in a} - aceita)
caso('e deixa anotar que já se avisou', all("'%s_aviso'" % c in regras for c in cotas.TABELA))
L = novo(); cotas.tem('imagens_gb', .45, T); a = L.vezes; cotas.tem('imagens_gb', .1, T); some = L.pend['cota-imagens_gb']['ate'] <= time.time() * 1000; cotas.tem('imagens_gb', .45, T); caso('o tamanho baixou: o aviso some; subiu de novo: avisa de novo', a == 1 and some and L.vezes == 3)
# as contas
L = novo(); caso('o ciclo começa no dia em que o plano renova', cotas.periodo('claude_mes_usd', T) == 'ciclo-2026-11-15'); cotas.poe_plano('max', 31, 10); caso('dia 31 em fevereiro é o último', cotas.periodo('claude_mes_usd', calendar.timegm((2027, 3, 1, 12, 0, 0))) == 'ciclo-2027-02-28')
L = novo(); cotas.gastou_claude(100., 'mes', T); caso('chegou ao fim: fecha', not cotas.pode('claude_mes_usd', 0, T));
L = novo(); cotas.gastou_claude(60., 'mes', T); cotas.sem_credito('mes', T); caso('o serviço recusou em 60: fecha', not cotas.pode('claude_mes_usd', 0, T)); cotas.poe_plano('ultra', 15, 10); caso('mudou de plano: reabre', cotas.pode('claude_mes_usd', 100, T))
L = novo(); cotas.regua('groq', 0, 1000, T); caso('o Groq disse zero: fecha até amanhã', not cotas.pode('groq', 0, T) and cotas.pode('groq', 0, T + DIA))
# a reserva fica fechada
L = novo(); cotas.gastou_claude(100., 'mes'); caso('créditos no fim: a reserva não paga', quem_paga.bolso() is None and not cotas.pode('claude_reserva_usd')); caso('e as regras não deixam ninguém aumentar uma conta', '_mais' not in regras and 'claude_reserva_usd_ate' not in regras)
# o Titan
L = novo(); cotas.gastou_claude(4., 'mes', T); cotas.semanal(T); cotas.semanal(T + 3600); caso('pede a conferência uma vez por semana', sum(k.startswith('titan-confere') for k in L.pend) == 1); caso('bate com folga', cotas.confere_real(4.2, T) < .1); cotas.confere_real(12., T); caso('não bate: aviso urgente', any(k.startswith('titan-diferenca') and v['grave'] for k, v in L.pend.items()))
cotas.semanal(calendar.timegm((2027, 11, 25, 12, 0, 0))); caso('a chave que vence em 8 dias é avisada', any('chave-2027-12-03-vence' in k for k in L.pend)); caso('a que vence em 20, ainda não', not any('chave-2027-12-15' in k for k in L.pend))
# ninguém de pé, e sem o livro
L = novo(('sem', 1, 0)); caso('nenhum motor de pé: um aviso', [escada.alguem_pode() for _ in range(3)] == [False] * 3 and L.vezes == 1 and 'motores-fora' in L.pend, L.vezes)
L.fora = True; caso('sem o livro, o que se paga fecha, e o Groq segue', not cotas.pode('claude_mes_usd') and cotas.pode('groq')); cotas.gastou('groq', 1)
def sem_cracha(projeto): raise RuntimeError('o gcloud não deu a prova')
cotas.usar(livro_das_cotas.LivroNaNuvem(sem_cracha)); caso('sem o crachá é o mesmo que sem o livro: não estoura', cotas.pode('groq') and not cotas.pode('claude_mes_usd'))
print('prova_cotas: %s' % ('tudo ok' if not ruins else '%d FALHOU' % len(ruins))); sys.exit(1 if ruins else 0)
