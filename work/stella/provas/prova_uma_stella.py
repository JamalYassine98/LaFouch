# PROVA · UMA STELLA SÓ (dono 07/12 04:56: "VOCÊ PRECISA certificar que é apenas uma única Stella, com os 6 robôs que a representam";
# 04:48: "ela mora na nuvem e fica mais forte com o PC; se o PC desligar ela enfraquece mas continua trabalhando").
# Confere, sem rede e sem mexer em nada, se a Stella do PC e a Stella da nuvem são o MESMO cérebro: o mesmo pensar (escada), as mesmas
# chaves de pensar, o mesmo caderno, as mesmas lições, a mesma memória, o mesmo saber do projeto, os mesmos 6 robôs, e se cada lugar
# continua atendido com o PC desligado. Cada FALHA é um ponto onde hoje existem "duas Stellas". Estudo: work/esbocos/stella-cerebro-nuvem.
import os, sys, re, importlib
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro', L + '/work/stella/central']
ok = 0; casos = []


def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' — ' + d if d and not c else ''))


def linhas(p, padrao):   # só as linhas que interessam de um arquivo do projeto
    return [l for l in open(os.path.join(L, p), encoding='utf-8') if re.search(padrao, l)]


def onde(mod, nuvem):   # onde o cérebro guarda, rodando no PC (casa) ou no corpo da nuvem (lugar.py, STELLA_TRABALHO)
    if nuvem: os.environ['STELLA_TRABALHO'] = '/tmp/stella-mesa'
    else: os.environ.pop('STELLA_TRABALHO', None)
    import casa, vigia; importlib.reload(casa)
    CX = os.environ.get('STELLA_TRABALHO') or casa.pc_central()   # a caixa que cada corpo passa ao vigia (lugar.py · ponte/plantão)
    m = vigia._aprende(CX) if mod == 'aprende' else vigia._memoria(CX)
    p = m.pasta() if mod == 'aprende' else m._arq('argus'); m.PASTA = None; return p


# 1 · o pensar
caso('o mesmo código pensa nos dois corpos (vigia.atende → pede_stella → escada)',
     bool(linhas('work/stella/central/lugar.py', r'corpo\.vigia\(')) and bool(linhas('work/stella/central/ponte_stella.py', r'vigia\.atende\(')))
# as chaves vêm do COFRE do teste (Secret Manager): o laço das chaves e o --set-secrets do trabalho (NUVEM 07/12)
env = ''.join(linhas('work/stella/central/nuvem/sobe.sh', r'set-env-vars|for PAR in')) if linhas('work/stella/central/nuvem/sobe.sh', r'--set-secrets') else ''
caso('a nuvem tem a chave do Groq (a escada grátis pensa com o PC desligado)', 'GROQ' in env,
     'o trabalho stella-mesa só recebe STELLA_RTDB: sem a chave a escada pula o Groq')
caso('a nuvem pode subir aos pagos com o sim do dono (Haiku → Sonnet → Opus)', 'ANTHROPIC' in env, 'sem a chave da Anthropic no trabalho da nuvem')
# 2 · o que ela sabe e lembra
fora = ''.join(linhas('work/stella/central/nuvem/sobe.sh', r'--exclude'))
leva = ''.join(linhas('work/stella/central/nuvem/sobe.sh', r'-cf - '))
caso('o caderno é o mesmo (está no projeto e vai na imagem da nuvem)', 'work/stella' in leva and 'caderno' not in fora)
# o saber do projeto: o STATUS, o mapa e os caminhos das telas (os .json dos retratos do app; as fotos dos retratos ficam fora)
caso('o saber do projeto (STATUS, mapa, caminhos das telas) chega à nuvem', all(x in leva for x in ('docs/STATUS.md', 'docs/APP-MAPA.md', 'retratos/app/*.json')),
     'a imagem leva só work/stella e work/kit, sem docs/ e sem os retratos')
# as lições e a memória moram na NUVEM (memoria/guarda.py): os dois corpos leem e escrevem o MESMO documento; o disco é só a cópia
casa_ap = ''.join(linhas('work/stella/memoria/licoes.py', r"guarda\.(le|grava)\('stellaAprendizado'"))
casa_me = ''.join(linhas('work/stella/memoria/conversa.py', r"guarda\.(le|grava)\('stellaMemoria'"))
regras = ''.join(linhas('firestore.stella.rules', r'match /stella(Aprendizado|Memoria)/'))   # a casa da Stella (08/12)
caso('as LIÇÕES e os casos moram num lugar só (a nuvem; o disco é a cópia)', bool(casa_ap))
caso('a MEMÓRIA das conversas mora num lugar só (a nuvem; o disco é a cópia)', bool(casa_me))
caso('a nuvem deixa o robô guardar o cérebro (regras stellaAprendizado e stellaMemoria)', 'stellaMemoria' in regras and 'stellaAprendizado' in regras,
     'falta a regra da stellaMemoria (e a stellaAprendizado ampliada) — NUVEM')
# 3 · os 6 robôs
import lugar
seis = ('semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus')   # o dono 07/12 05:07: Semp, Titan, Elia, Lulinet, Laulinet e Argus
rt = ''.join(linhas('database.teste.rules.json', r'matches'))
import casa
caso('UMA lista dos 6 robôs (casa.ROBOS), lida por todos; a regra da presença tem os mesmos', lugar.ROBOS is casa.ROBOS and set(casa.ROBOS) == set(seis) and all(r in rt for r in seis))
caso('UM de cada: o mesmo robô nunca trabalha em dois corpos ao mesmo tempo (o PC espera a nuvem sair, B8)',
     bool(linhas('work/stella/central/vigia.py', r'while nuvem\(\): dorme')) and bool(linhas('work/stella/central/lugar.py', r'def troca')))
# 4 · PC desligado = mais fraca, mas trabalhando
caso('a Reunião continua atendida com o PC desligado (B8)', bool(linhas('functions/index.js', r'stellaMesa')))
so = ''.join(linhas('functions/stellamesa.js', r"acao !== 'sala_entra'"))   # a função da nuvem que acorda a Stella quando o PC está fora
caso('o escritório continua atendido com o PC desligado', not so, "a função da nuvem só atende 'sala_entra' (functions/stellamesa.js): a conversa do escritório só tem a ponte do PC")
# 5 · a Stella só depende da casa dela (07/12 04:59: o Argus calou no PC ao buscar a regra em tools/, que não existe no PC nem na nuvem)
fora_da_casa = [f + ':' + l.strip()[:60] for d in ('central', 'cerebro', 'memoria') for f in os.listdir(os.path.join(L, 'work/stella', d)) if f.endswith('.py')
                for l in open(os.path.join(L, 'work/stella', d, f), encoding='utf-8') if re.search(r"raiz\(\), 'tools'|/tools'", l)]
caso('a Stella não depende de nada fora da casa dela (tools/ não existe no PC nem na nuvem)', not fora_da_casa, '; '.join(fora_da_casa))
os.environ.pop('STELLA_TRABALHO', None)
print('\n'.join(casos)); print('UMA STELLA: %d/%d' % (ok, len(casos)))
