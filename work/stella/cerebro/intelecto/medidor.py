"""O MEDIDOR DO INTELECTO: o que só o PC pode dizer. Liga o modelo de cada jeito, faz a todos as mesmas perguntas, e escreve, de cada um: quanto ele ocupa da placa, em quantos segundos lê, quantas leituras se
perdem quando chegam três juntas, e o que ele enxerga numa foto.

    pede-se como um estudo (central/estuda), e o dono sabe: enquanto ele mede, uns 5 minutos, a conversa fica sem o Intelecto, e o plantão não o liga no meio. Acabou: o plantão liga o de sempre
    as páginas são inventadas, e cada pergunta tem uma resposta certa; a foto é um retrato aprovado do app, de que se sabe o que está escrito

Só mede: nada é guardado, e nada muda. É da caixa UM MODELO SÓ, NA PLACA DO PC da página "O INTELECTO · ele ouve" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, random, threading, time
from unittest import mock
from intelecto import curtos, livros, modelo

LIVROS = ('situacao', 'tempo-livre', 'montar-frase')                            # três dos grandes: juntos, e cada um com a sua página, passam dos 24.576 pedaços que cabiam antes
PERGUNTA = {'type': 'object', 'required': ['linha'], 'additionalProperties': False, 'properties': {'linha': {'type': 'integer'}}}
CORES, DIAS, QUEM = ('azul', 'verde', 'preta', 'vinho', 'dourada', 'cinza'), ('segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado'), ('a Marta', 'o Caio', 'a Rita', 'o Davi')      # inventados
FOTO = casa.robo('argus', 'retratos', 'app', 'app-ajustes_escuro.jpg')


def jeitos():
    """→ [(o nome, como se liga, lê à moda antiga?)]"""
    hoje = modelo.jeito(); J = [('COMO ERA ANTES DE 01/01', ['-ngl', '99', '-c', '24576', '--no-webui', '--reasoning', 'off'], True), ('O DE HOJE', hoje, False)]
    if '--mmproj' not in hoje: print('OS OLHOS não estão na pasta do modelo (%s): meço sem eles' % modelo.VISAO); return J
    i = hoje.index('--mmproj')
    return J + [('o de hoje, SEM OS OLHOS', hoje[:i] + hoje[i + 2:], False), ('o de hoje, com os olhos NO PROCESSADOR', hoje + ['--no-mmproj-offload'], False),
                ('o de hoje, com o que já leu guardado EM METADE DO ESPAÇO', hoje + ['-ctk', 'q8_0', '-ctv', 'q8_0'], False)]


def mede(como, antigo):
    """liga deste jeito, pergunta, e desliga → o que deu. À moda antiga, o livro e a página vão sempre juntos, sem o livro ser aberto antes"""
    modelo.desliga(); curtos._olha.cache_clear(); sem_ele = int(modelo.placa())
    with mock.patch.object(modelo, '_abre', (lambda *_: None) if antigo else modelo._abre), modelo.ligado(lambda *_: None, como=como) as anota:
        r = {'por ler': le(anota, 0, 1), 'já lido': le(anota, 0, 2)}; t = time.time(); J = [None] * 3
        T = [threading.Thread(target=lambda i=i: J.__setitem__(i, le(anota, i, 3 + i))) for i in range(3)]; [x.start() for x in T]; [x.join() for x in T]
        r.update(juntas=J, relogio=round(time.time() - t, 1), volta=le(anota, 0, 6))
        if '--mmproj' in como:
            L = linhas_da_foto(); r.update(pedacos=[ve(a, b, onde) for a, b, onde in L[:4]], inteira=ve(*L[2][:2]))
            x = threading.Thread(target=ve, args=L[3][:2]); x.start(); r['ao lado'] = le(anota, 0, 7); x.join()
        r['placa'] = int(modelo.placa()) - sem_ele
    return r


def tenta(f):
    """o que deu, e em quantos segundos: o erro também é uma resposta"""
    t = time.time()
    try: r = f()
    except Exception as e: r = {'certo': False, 'erro': '%s %s' % (type(e).__name__, getattr(e, 'read', lambda: str(e).encode())().decode('utf-8', 'replace')[:160])}
    return dict(r, s=round(time.time() - t, 1))


# ── LER ─────────────────────────────────────────────────────────────────────────────────────────

def pagina(k):
    """setenta pedidos de mentira, todos diferentes, e a pergunta: em que linha está este? → (a página, a linha certa)"""
    r = random.Random(k); P = r.sample([(c, d, q) for c in CORES for d in DIAS for q in QUEM], 70); n = r.randrange(70)
    return '\n'.join('%d. Um pedido inventado, só para medir: a armação é %s, as lentes são as comuns, o ajuste já foi combinado, fica pronto na %s, e quem atendeu na loja, do começo ao fim, foi %s.' % (i, *p) for i, p in enumerate(P, 1)
                     ) + '\n\nSÓ ISTO: em que linha está o pedido da armação %s, que fica pronto na %s, e que %s atendeu? Escreva o número da linha.' % P[n], n + 1


def le(anota, livro, k):
    def f(): p, certa = pagina(k); r, _, _, t = anota(livros.aula(LIVROS[livro])[0], p, PERGUNTA, 20); return {'certo': r.get('linha') == certa, 'leu': t.get('prompt_n')}
    return tenta(f)


# ── VER ─────────────────────────────────────────────────────────────────────────────────────────

def linhas_da_foto():
    """o que o retrato diz que há em cada linha da tela → [(o que está à esquerda, o que está à direita dele, onde)]"""
    T = [(p['texto'], p['caixa']) for p in json.load(open(FOTO.replace('_escuro.jpg', '.json'), encoding='utf-8'))['temas']['escuro']['pecas'] if p['tipo'] == 'texto' and len(p['texto']) > 6]
    return [(a, b, (x, y, u + m - x, h)) for a, (x, y, l, h) in T for b, (u, v, m, n) in T if u > x and abs(y + h / 2 - v - n / 2) < 2 and y < 800]


def ve(a, b, onde=None):
    def f(): r = curtos.olha(FOTO, 'o que está escrito à direita de “%s”?' % a, onde=onde, tela=407); return {'certo': casa.sem_acento(b).lower() in casa.sem_acento('%s %s' % (r.get('vejo'), r.get('resposta'))).lower(), 'viu': r.get('resposta')}
    return tenta(f)


# ── CONTAR ──────────────────────────────────────────────────────────────────────────────────────

def conta(nome, r):
    """o que deu, em palavras"""
    um = lambda x: '%.1f s%s' % (x['s'], ' (PERDIDA: %s)' % x['erro'] if x.get('erro') else ' (leu %s pedaços)' % x['leu'] if 'leu' in x else ''); R = [r['por ler'], r['já lido'], *r['juntas'], r['volta'], *([r['ao lado']] if 'ao lado' in r else [])]
    print('\n%s\n  ocupa %d MiB da placa\n  uma página, com o livro por ler: %s · com o livro já lido: %s · depois de ele ler outros livros: %s' % (nome, r['placa'], um(r['por ler']), um(r['já lido']), um(r['volta'])))
    print('  três leituras grandes juntas: %.1f s · perdidas: %s\n  respostas certas: %d de %d' % (r['relogio'], ' · '.join(x['erro'] for x in r['juntas'] if x.get('erro')) or 'nenhuma', sum(x['certo'] for x in R), len(R)))
    if 'pedacos' in r: P = r['pedacos']; print('  um pedaço da tela: %.1f s cada um, certos %d de %d · a tela inteira: %.1f s, %s (%s)\n  a mesma leitura, com ele olhando uma foto ao lado: %s' % (sum(x['s'] for x in P) / len(P), sum(x['certo'] for x in P), len(P),
                            r['inteira']['s'], 'certo' if r['inteira']['certo'] else 'errado', r['inteira'].get('viu') or r['inteira'].get('erro'), um(r['ao lado'])))
    sys.stdout.flush()


if __name__ == '__main__':
    if not os.environ.get('ESTUDO_ID'): sys.exit('só como um estudo: fora dele o plantão liga o Intelecto de novo no meio, e a conta sai errada')
    print('A PLACA agora: %s MiB' % modelo.placa())
    for nome, como, antigo in jeitos(): r = tenta(lambda: mede(como, antigo)); conta(nome, r) if 'placa' in r else print('\n%s\n  não deu: %s' % (nome, r['erro']), flush=True)
