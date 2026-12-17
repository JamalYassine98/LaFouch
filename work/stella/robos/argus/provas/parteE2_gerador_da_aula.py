# ARGUS · prova do GERADOR DA AULA na escola (dono 16/12 19:48: o contexto 01 e 02 eram corrigidos com o gabarito da aula 03 e davam 0 por construção).
# Cada aula usa o gerador DELA (tabela treina.SUPER, um lugar só); aula sem gerador próprio PÁRA antes de ligar a placa. Nenhum modelo roda:
# o ligar da placa (treina._maior_ligado) é trocado por um sinal — se a aula chega a ele, ela ia rodar com o gerador errado.
# Uso: python3 parteE2_gerador_da_aula.py [raiz do projeto]   (sem argumento: este projeto)
import sys, os, json, glob
RAIZ = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'work/stella/escola')); import treina, supergerar
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
class Ligou(Exception): pass
def _nao_liga(*a, **k): raise Ligou()
treina._maior_ligado = _nao_liga
import ao_vivo; ao_vivo.Aula = lambda *a, **k: None   # a prova não conta nada ao painel ao vivo
for nn in ('01', '02'):
    try: treina.aula('contexto', nn, log=lambda *a: None, super_n=5); ok('contexto %s super: pára sem gerador próprio' % nn, False, 'voltou sem parar')
    except Ligou: ok('contexto %s super: pára sem gerador próprio' % nn, False, 'ia ligar a placa com o gerador de outra aula')
    except SystemExit as e: ok('contexto %s super: pára sem gerador próprio' % nn, 'sem gerador' in str(e), str(e)[:140])
# a aula 03: o gerador dela fala o formulário dela
a3 = json.load(open(glob.glob(treina.casa.escola('intelecto', 'base', 'contexto', '03-*.json'))[0], encoding='utf-8'))
g = {k for q in supergerar.gerar_contexto(20, a3['livro'], [], semente=11, dificil=True) for k in q['gabarito']}
ok('contexto 03: o gabarito do gerador está no formulário da aula', g and g <= set(a3['formulario']['properties']), str(sorted(g)))
try: treina.aula('contexto', '03', log=lambda *a: None, super_n=3); ok('contexto 03 super chega à placa', False, 'voltou sem rodar')
except Ligou: ok('contexto 03 super chega à placa (o gerador dela existe)', True)
except SystemExit as e: ok('contexto 03 super chega à placa', False, str(e)[:140])
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
