# PROVA DA FRASE NA ESCOLA (24/12): a situação de conversa espera na folha, a limpeza tira o que a memória já tem, e ela só entra se for
# reconhecida em jeitos que ficaram fora do ensaio e não roubar a frase de uma ficha de hoje. Tudo de mentira.   python3 prova_frase.py
import os, sys, json, tempfile, re
import numpy as np
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
T = tempfile.mkdtemp(prefix='prova_frase_'); os.environ['STELLA_PC'] = T   # nunca a Central de verdade
sys.path[:0] = [L + '/work/stella', L + '/work/stella/escola', L + '/work/stella/memoria', L + '/work/stella/base', L + '/work/stella/cerebro']
import casa, aprende, estudo, placar, entrada, bibliotecaria as B
aprende.PASTA = estudo.PASTA = os.path.join(T, 'mem', 'aprendizado'); placar.ARQ = os.path.join(T, 'mem', 'placar.jsonl')
casos = []; ok = 0
def caso(nome, cond, det=''):
    global ok; ok += bool(cond); casos.append(('ok    ' if cond else 'FALHA ') + nome + ('' if cond else ' — %s' % (det,)))
class M:   # o leitor de mentira: um saco de palavras
    def encode(s, X, **k):
        E = np.zeros((len(X), 512), np.float32)
        for i, t in enumerate(X):
            for w in re.findall(r'\w{4,}', t.lower().replace('query', '')): E[i, sum(map(ord, w)) % 512] += 1
        return E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-9)
def sit(nome, assunto, J, R, **k): return dict({'oficio': 'todos', 'lingua': 'pt', 'para': 'todos', 'categoria': 'dia a dia', 'grupo': 'x', 'situacao': nome, 'assunto': assunto, 'jeitos': J, 'respostas': R}, **k)
chuva = sit('falar-da-chuva', 'a chuva', ['que chuva forte hoje', 'essa chuva molhou tudo', 'chuva demais na cidade', 'a chuva parou agora'], ['A chuva refresca.', 'Que chuva mesmo.', 'Cuidado na chuva.', 'Logo a chuva passa.'])
aprende._muda('licoes.jsonl', lambda _: []); aprende._muda('assuntos.jsonl', lambda _: []); estudo.muda(lambda _: []); estudo.junta_colhido([dict(chuva, area='todos', colhido={'jeitos': chuva['jeitos'], 'respostas': chuva['respostas']})])
def indice():
    tr = B._fichas('pt'); V = B.gavetas(M(), tr); return {'m': M(), 'gavetas': {'pt': V}, 'regua': {}}
B.ligado = indice
horta = sit('contar-da-horta', 'a horta de casa', ['minha horta cresceu muito', 'plantei tomate na horta', 'a horta precisa de adubo', 'colhi alface da horta', 'minha horta secou inteira', 'Que chuva forte hoje!'], ['Que horta bonita.', 'Horta pede paciência.', 'O adubo ajuda a horta.', 'Uma horta alegra a casa.', 'A chuva refresca.'])
velha = sit('chuva-de-novo', 'a chuva outra vez', ['que chuva forte, hoje', 'essa chuva molhou tudo', 'chuva demais na cidade', 'nova chuva'], ['A chuva refresca', 'x', 'y', 'z'])
caso('1 a colheita vai para a folha, uma vez só', estudo.poe_frases([horta, velha]) == 2 and estudo.poe_frases([horta]) == 0 and len(estudo.folha()) == 2)
antes = len(aprende.fichas()); saiu = estudo.limpa(); F = estudo.folha(); C = F[0]['novo']['colhido']
caso('2 a limpeza: a situação repetida sai inteira; da outra saem só o jeito e a resposta que a memória já tem', saiu == 1 and len(F) == 1 and len(C['jeitos']) == 5 and len(C['respostas']) == 4, (saiu, C))
caso('3 a memória não foi tocada pela folha', len(aprende.fichas()) == antes)
estudo.leu([F[0]['id']])
le = lambda j, D, robo, quem: max(D, key=lambda f: len(set(re.findall(r'\w{4,}', j)) & set(re.findall(r'\w{4,}', ' '.join(f['nomes'])))), default=None)
nao = lambda j, D, robo, quem: None
r = entrada.entrada(le=nao, log=lambda t: None); F = estudo.folha()
caso('4 ela não reconheceu: não entra, volta à folha com o que errou', r['frases']['entram'] == 0 and F and F[0]['novo']['errou'] and 'lido' not in F[0]['novo'] and len(aprende.fichas()) == antes, r)
estudo.leu([F[0]['id']]); r = entrada.entrada(le=le, log=lambda t: None)
f = next((x for x in aprende.fichas() if 'horta' in x['assunto']), {})
caso('5 reconheceu os jeitos que não tinha visto: entra inteira, com as respostas, e a folha esvazia', r['frases']['entram'] == 1 and len(f.get('nomes', [])) == 5 and sum(l.get('assunto') == f['assunto'] for l in aprende._le('licoes.jsonl')) == 4 and not estudo.folha(), (r, f))
ladra = sit('ladra', 'chuva', ['chuva forte chuva hoje que', 'molhou tudo essa chuva toda', 'cidade com chuva demais mesmo', 'agora parou essa chuva', 'que chuva forte hoje moço', 'chuva hoje forte de novo'], ['a a', 'b b', 'c c', 'd d'])
estudo.poe_frases([ladra]); estudo.leu([estudo.folha()[0]['id']])
rouba = lambda j, D, robo, quem: next((x for x in D if 'ladra' in x['assunto']), None) or next((x for x in D if 'falar-da-chuva' in x['assunto']), None)
r = entrada.entrada(le=rouba, log=lambda t: None)
caso('6 a nova que ROUBA a frase de uma ficha de hoje não entra', r['frases']['entram'] == 0 and 'era de' in str(estudo.folha()[0]['novo']['errou']), r)
estudo.muda(lambda _: []); arq = os.path.join(T, 'aula.json'); json.dump({'conversa': [horta]}, open(arq, 'w', encoding='utf-8')); _g, entrada.guarda_aula = entrada.guarda_aula, lambda n: '01-x'
r = estudo.entra({'id': 'a', 'area': 'stella', 'novo': {'tipo': 'aula', 'materia': 'x', 'nome': 'x', 'arquivo': arq, 'de': 'stella'}}); entrada.guarda_aula = _g; F = estudo.folha()
caso('7 a aula que passou: as situações de conversa dela vão para a folha, para a bibliotecária (24/12)', r['estado'] == 'feito' and len(F) == 1 and F[0]['novo']['tipo'] == 'frase' and F[0]['novo']['de'] == 'stella' and F[0]['para'] == 'todos', (r, F))
estudo.muda(lambda _: []); dela = sit('nota-boa-dela', 'a nota boa que ela tirou', ['parabéns pela nota alta', 'tirou nota alta parabéns', 'nota alta merece parabéns', 'nota alta outra vez', 'essa nota alta alegrou'], ['Obrigada, senhor.', 'Estudei muito.', 'Fico contente.', 'Quero mais uma.'], oficio='stella', para='dono')
estudo.poe_frases([dela]); estudo.leu([estudo.folha()[0]['id']]); leram = set(); r = entrada.entrada(le=lambda j, D, robo, quem: leram.add(robo) or le(j, D, robo, quem), log=lambda t: None)
caso('8 a situação da própria Stella é ela quem lê (era o Argus, que não vê a ficha dela: nenhuma passava)', r['frases']['entram'] == 1 and leram == {'stella'}, (r, leram))
print('\n'.join(casos)); print('prova_frase: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
