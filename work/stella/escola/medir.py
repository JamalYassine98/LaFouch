import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
"""A MEDIDA DA MEMÓRIA: de cada cinco frases de uma situação, uma fica guardada e nunca é ensinada; as outras entram numa memória de mentira, e as guardadas lhe são perguntadas.

    guarda uma frase em cinco → tira as que ela já viu → monta uma memória à parte → pergunta uma guardada → ◇ de onde veio a resposta? (dela · doutra situação · nenhuma) → dá a nota

É a página "MEDE O QUE A MEMÓRIA ACERTA" do circuito. Daqui também saem as situações (situacoes) e a separação (separa) de toda aula e de toda prova.

    python3 work/stella/escola/medir.py                                                      a medida
    python3 work/stella/escola/medir.py le [robo=elia] [aula=rm-3-27] "frase" "frase"…       a conferência da conversa (confere_conversa.py)"""
import collections, os, tempfile, zlib
import guarda, cadernos, atendimento, fichas
from indice_do_sentido import ficha_a_ficha as da_memoria
from intelecto import chave

GUARDA = 20      # a parte das frases de cada situação, em cem, que fica guardada para a prova


def situacoes(oficios=None):
    """as fichas da memória que a escola ensina: a fonte de todas as aulas e provas. oficios = só as destes ofícios"""
    return [x for x in da_memoria() if x['da_escola'] and (not oficios or x['oficio'] in oficios)]


def separa(lingua=None):
    """a separação da prova, a mesma para a medida e para o treino → ([(a situação, as frases de ensinar, as guardadas)], quantas guardadas não contam). lingua = None: todas"""
    S = []
    for x in situacoes():
        if not x['respostas'] or (lingua and x['lingua'] != lingua): continue
        fora = [j for j in x['jeitos'] if zlib.crc32(j.encode()) % 100 < GUARDA]
        if len(fora) == len(x['jeitos']): fora = fora[1:]
        S.append((x, [j for j in x['jeitos'] if j not in fora], fora))
    vistas = {(x.get('lingua'), chave(j)) for x, J, _ in S for j in J}      # a prova justa: a mesma frase, ensinada noutra situação, seria acerto de graça
    justa = [(x, J, [j for j in fora if (x.get('lingua'), chave(j)) not in vistas]) for x, J, fora in S]
    return justa, sum(len(fora) for *_, fora in S) - sum(len(fora) for *_, fora in justa)


def mede(log=print):
    """a medida inteira → {certo, errado, nao_respondeu: quantas}"""
    S, tirou = separa(); log('a prova justa: %d frases guardadas já vistas no treino não contam' % tirou)
    a_memoria_de_mentira(S); conta = collections.Counter(); por = collections.defaultdict(collections.Counter); erros = []
    for x, _, fora in S:
        nome = fichas.nome_da_situacao(_da_ficha(x)); robo = casa.quem_le(x['oficio'])
        for j in fora:
            r = atendimento.pronta(robo, j.replace('{robo}', robo), conta=False, quem='dono')
            k = 'nao_respondeu' if not r or not r.get('resposta') else 'certo' if r['licao'].get('assunto') == nome else 'errado'
            conta[k] += 1; por[x.get('categoria'), x.get('lingua')][k] += 1
            if k == 'errado' and len(erros) < 15: erros.append((j, nome, r['licao'].get('assunto')))
    diz_a_nota(conta, por, erros, log); return conta


def a_memoria_de_mentira(S):
    """as frases de ensinar entram, pela porta de sempre, numa memória numa pasta à parte: nada dela vai à nuvem"""
    cadernos.PASTA = tempfile.mkdtemp(prefix='intelecto_medir_'); guarda._VISTO.clear()
    atendimento.colhe([dict(_da_ficha(x), categoria=x.get('categoria'), grupo=x.get('grupo'), colhido={'jeitos': J, 'respostas': x['respostas']}) for x, J, _ in S])
    for f in os.listdir(cadernos.PASTA):
        if f.endswith('.por-mandar'): os.remove(os.path.join(cadernos.PASTA, f))
    guarda._VISTO.clear()


def _da_ficha(x): return {'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')}      # o que dá nome à ficha na memória


def diz_a_nota(conta, por, erros, log):
    """quanto deu certo, errado e sem resposta: no todo, nas quatorze categorias maiores, e oito dos erros"""
    parte = lambda c, k: 100 * c[k] / (sum(c.values()) or 1)
    log('O INTELECTO NO GABARITO: %d jeitos guardados · CERTO %.1f%% · ERRADO %.1f%% · NÃO RESPONDEU %.1f%%' % (sum(conta.values()) or 1, parte(conta, 'certo'), parte(conta, 'errado'), parte(conta, 'nao_respondeu')))
    for (categoria, lg), c in sorted(por.items(), key=lambda x: -sum(x[1].values()))[:14]:
        log('  %-28s %s  %5d  certo %4.0f%%  errado %4.0f%%  não %4.0f%%' % (categoria, lg, sum(c.values()), parte(c, 'certo'), parte(c, 'errado'), parte(c, 'nao_respondeu')))
    log('ERRADOS (amostra): ' + ' | '.join('"%s" → %s (era %s)' % (j, veio, era) for j, era, veio in erros[:8]))


if __name__ == '__main__':
    A = sys.argv[1:]; opcao = [x for x in A[1:] if x.startswith(('robo=', 'aula='))]
    if A[:1] == ['le']: import confere_conversa; confere_conversa.le([x for x in A[1:] if x not in opcao], **dict(x.split('=', 1) for x in opcao))
    else: mede()
