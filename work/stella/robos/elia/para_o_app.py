#!/usr/bin/env python3
"""AS AULAS DA ELIA, PARA O APP. As aulas (aulas/<livro>.json) guardam só os ENDEREÇOS; o texto e a leitura do endereço são da fonte dela (cerebro/fonte/elia). Aqui os dois se juntam:

    cada aula → ◇ todo endereço dela existe (o trecho, o versículo de hoje, o que liga, os citados na explicação)? → <app>/www/elia/<livro>.json, com o texto de cada versículo, palavra por palavra
    ◇ um não existe? para, e não grava nada, de livro nenhum

O app só lê esse arquivo. O que é só da conversa dela (boa, ajuda, mais, cuidado, amanha, revisao) fica do lado da Stella. É o passo "Lê o trecho do dia" da página "Faz a aula do dia" do circuito.

    python3 work/stella/robos/elia/para_o_app.py <pasta do app>"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re
from fonte.elia import o_endereco, o_texto, os_livros

CREDITO = 'Texto: Bíblia Livre, © 2018 Diego Santos, Mario Sérgio e Marco Teles. Licença Creative Commons Atribuição 3.0 Brasil.'
CREDITO_ES = 'Os versículos: Reina-Valera de 1909, em espanhol, domínio público.'
SEGUE = re.compile(r'(?:,| e) (?:(\d+):)?(\d+)(?:-(\d+))?\b')      # "Romanos 3:9 e 3:23" · "Hebreus 10:4 e 10": o que vem depois é do mesmo livro


# ── ◇ TUDO EXISTE? ──────────────────────────────────────────────────────────────────────────────────

def existe(r, inteiro=False):
    """o endereço existe (e, inteiro=True, está escrito como no texto: 'Romanos 3:27-31')? Não: para"""
    e = (o_endereco.enderecos(r) or [{'porque': 'mal escrito', 'r': ''}])[0]
    if e['porque'] or inteiro and (e['r'] != r or not e['de']): raise SystemExit('%s: %s' % (r, e['porque'] or 'mal escrito'))


def confere(x):
    """todos os endereços citados nos textos de uma aula"""
    if isinstance(x, str): _confere_o_texto(x); return
    for y in x.values() if isinstance(x, dict) else x if isinstance(x, list) else (): confere(y)


def _confere_o_texto(x):
    for e in o_endereco.enderecos(x):
        if e['porque']: raise SystemExit('%s: %s' % (e['r'], e['porque']))
        i, j = e['onde']; m = re.search(r'\d+:\d+(?:-\d+)?', x[i:j]); cap, p = e['cap'], i + m.end() if m else j
        while s := SEGUE.match(x, p):
            cap = s[1] or (cap if e['de'] else s[2]); p = s.end()
            existe('%s %s' % (e['livro'], cap) + (':%s' % s[2] + ('-%s' % s[3] if s[3] else '') if e['de'] or s[1] else ''))


# ── O TEXTO ───────────────────────────────────────────────────────────────────────────────────────

def versos(r, lg='pt'):
    """'Romanos 3:27-31' → [('3:27', o texto), …], os mesmos versículos nas duas línguas"""
    V = o_texto.trecho(r)
    if not V or not V[0][1] or not V[-1][1]: raise SystemExit('%s: não existe' % r)
    T = dict(o_texto.trecho(r, lg)); return [(k.rsplit(' ', 1)[1], T[k]) for k, t in V if t]


def cartao(r, lg='pt'): existe(r, True); return o_texto.versiculo(r, lg)


# ── UM LIVRO ─────────────────────────────────────────────────────────────────────────────────────

def livro(d):
    """as aulas de um livro → o que o app lê"""
    aulas, vistos = [], set()
    for a in d['aulas']:
        confere(a); V = versos(a['trecho']); _confere_o_nome(a, V, vistos); vistos.add(a['id'])
        if not set(versos(a['hoje'])) <= set(V): raise SystemExit('%s: o versículo de hoje não está no trecho' % a['id'])
        aulas.append(_a_aula(a, V))
    return {'livro': d['livro'], 'capitulos': d['capitulos'], 'nvi': d['nvi'], 'credito': CREDITO, 'es': {'credito': CREDITO_ES}, 'aulas': aulas}


def _confere_o_nome(a, V, vistos):
    """o nome da aula é o começo do trecho: uma aula nova nunca muda o nome das outras (o que ele já fez e o caderno dele guardam esse nome)"""
    if a['id'] in vistos or not re.fullmatch(r'[a-z0-9]{2,6}-\d{1,3}-\d{1,3}', a['id']) or not a['id'].endswith('-' + V[0][0].replace(':', '-')):
        raise SystemExit('nome de aula repetido ou diferente do trecho: ' + a['id'])


def _a_aula(a, V):
    p = re.sub(r'^com as suas palavras: *', '', a['pergunta'], flags=re.I)      # quem diz isso é ela, antes de cada uma ("Agora me conte com as suas palavras: …")
    return {'id': a['id'], 'titulo': a['titulo'], 'trecho': a['trecho'], 'hoje': cartao(a['hoje']), 'versos': V, 'explica': a['explica'], 'palavras': a['palavras'],
            'pergunta': p[0].upper() + p[1:], 'liga': cartao(a['liga']),
            'es': {'hoje': cartao(a['hoje'], 'es'), 'versos': versos(a['trecho'], 'es'), 'liga': cartao(a['liga'], 'es')},
            **{k: a[k] for k in ('lembra', 'depois') if a.get(k)}}


# ── TODOS ────────────────────────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) != 2 or not os.path.isdir(os.path.join(sys.argv[1], 'www')): raise SystemExit('uso: para_o_app.py <pasta do app>')
    de, para, feito = casa.robo('elia', 'aulas'), os.path.join(sys.argv[1], 'www', 'elia'), []
    for f in sorted(os.listdir(de)):
        if f.endswith('.json'):
            with open(os.path.join(de, f), encoding='utf-8') as h: feito.append((f, livro(json.load(h))))
    lista = {d['livro']: [f[:-5], d['livro'], d['capitulos'], len(d['aulas']), d['aulas'][0]['id'].split('-')[0]] for f, d in feito}      # [o arquivo, o nome, os capítulos, as aulas, a sigla dos nomes das aulas]
    os.makedirs(para, exist_ok=True)      # tudo conferido: só agora grava
    _grava(os.path.join(para, 'livros.json'), [lista[l] for l in os_livros.livros() if l in lista])      # na ordem da Bíblia
    for f, d in feito:
        _grava(os.path.join(para, f), d)
        print('www/elia/%s: %d aulas, %d versículos, todos os endereços conferidos' % (f, len(d['aulas']), sum(len(a['versos']) for a in d['aulas'])))


def _grava(arq, d):
    with open(arq, 'w', encoding='utf-8') as h: h.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')


if __name__ == '__main__': main()
