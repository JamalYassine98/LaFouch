#!/usr/bin/env python3
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# AS AULAS DA ELIA, PARA O APP (25/12/2026, work/esbocos/elia/PLANO.md parte 6): aulas/<livro>.json guarda só os ENDEREÇOS; o texto e a leitura do endereço são da
# fonte dela, uma só (cerebro/fonte/biblia.py). Aqui os dois se juntam: confere que todo endereço existe — o trecho, o versículo de hoje, o que liga, os citados na
# explicação — e grava <app>/www/elia/<livro>.json com o texto de cada versículo, palavra por palavra. O app só lê esse arquivo. Endereço que não existe = para, e
# não grava nada. O que é só da conversa dela (boa, ajuda, mais, cuidado, amanha, revisao) fica do lado da Stella: não vai ao app.
#   python3 work/stella/robos/elia/para_o_app.py <pasta do app>
import json, os, re
sys.path.insert(0, casa.cerebro('fonte')); import biblia

CREDITO = 'Texto: Bíblia Livre, © 2018 Diego Santos, Mario Sérgio e Marco Teles. Licença Creative Commons Atribuição 3.0 Brasil.'
CREDITO_ES = 'Os versículos: Reina-Valera de 1909, em espanhol, domínio público.'
SEGUE = re.compile(r'(?:,| e) (?:(\d+):)?(\d+)(?:-(\d+))?\b')   # "Romanos 3:9 e 3:23" · "Hebreus 10:4 e 10": o que vem depois é do mesmo livro


def existe(r, inteiro=False):
    """o endereço existe (e, inteiro=True, está escrito como no texto: 'Romanos 3:27-31') → o que biblia.enderecos diz dele"""
    e = (biblia.enderecos(r) or [{'porque': 'mal escrito', 'r': ''}])[0]
    if e['porque'] or inteiro and (e['r'] != r or not e['de']): raise SystemExit('%s: %s' % (r, e['porque'] or 'mal escrito'))
    return e


def confere(x):   # todos os endereços citados num texto da aula
    if isinstance(x, str):
        for e in biblia.enderecos(x):
            if e['porque']: raise SystemExit('%s: %s' % (e['r'], e['porque']))
            i, j = e['onde']; m = re.search(r'\d+:\d+(?:-\d+)?', x[i:j]); cap, p = e['cap'], i + m.end() if m else j
            while s := SEGUE.match(x, p):
                cap = s[1] or (cap if e['de'] else s[2]); p = s.end()
                existe('%s %s' % (e['livro'], cap) + (':%s' % s[2] + ('-%s' % s[3] if s[3] else '') if e['de'] or s[1] else ''))
    else:
        for y in x.values() if isinstance(x, dict) else x if isinstance(x, list) else (): confere(y)


def versos(r, lg='pt'):   # 'Romanos 3:27-31' → [('3:27', o texto), …], os mesmos versículos nas duas línguas
    V = biblia._trecho(r)
    if not V or not V[0][1] or not V[-1][1]: raise SystemExit('%s: não existe' % r)
    T = dict(biblia._trecho(r, lg)); return [(k.rsplit(' ', 1)[1], T[k]) for k, t in V if t]


def cartao(r, lg='pt'): existe(r, True); return biblia.versiculo(r, lg)


def livro(d):
    aulas, vistos = [], set()
    for a in d['aulas']:
        confere(a); V = versos(a['trecho'])
        # o nome da aula é o começo do trecho: uma aula nova nunca muda o nome das outras (o que ele já fez e o caderno dele guardam esse nome)
        if a['id'] in vistos or not re.fullmatch(r'[a-z0-9]{2,6}-\d{1,3}-\d{1,3}', a['id']) or not a['id'].endswith('-' + V[0][0].replace(':', '-')):
            raise SystemExit('nome de aula repetido ou diferente do trecho: ' + a['id'])
        if not set(versos(a['hoje'])) <= set(V): raise SystemExit('%s: o versículo de hoje não está no trecho' % a['id'])
        vistos.add(a['id'])
        # a pergunta sem o "Com as suas palavras": quem diz isso é ela, antes de cada uma ("Agora me conte com as suas palavras: …")
        p = re.sub(r'^com as suas palavras: *', '', a['pergunta'], flags=re.I)
        x = {'id': a['id'], 'titulo': a['titulo'], 'trecho': a['trecho'], 'hoje': cartao(a['hoje']), 'versos': V, 'explica': a['explica'], 'palavras': a['palavras'],
             'pergunta': p[0].upper() + p[1:], 'liga': cartao(a['liga']),
             'es': {'hoje': cartao(a['hoje'], 'es'), 'versos': versos(a['trecho'], 'es'), 'liga': cartao(a['liga'], 'es')}}   # os versículos na Reina-Valera de 1909: ele pediu a Bíblia em espanhol (S.elia.biblia)
        x.update({k: a[k] for k in ('lembra', 'depois') if a.get(k)})
        aulas.append(x)
    return {'livro': d['livro'], 'capitulos': d['capitulos'], 'nvi': d['nvi'], 'credito': CREDITO, 'es': {'credito': CREDITO_ES}, 'aulas': aulas}


def main():
    if len(sys.argv) != 2 or not os.path.isdir(os.path.join(sys.argv[1], 'www')): raise SystemExit('uso: para_o_app.py <pasta do app>')
    de, para, feito = casa.robo('elia', 'aulas'), os.path.join(sys.argv[1], 'www', 'elia'), []
    for f in sorted(os.listdir(de)):
        if f.endswith('.json'):
            with open(os.path.join(de, f), encoding='utf-8') as h: feito.append((f, livro(json.load(h))))
    lista = {d['livro']: [f[:-5], d['livro'], d['capitulos'], len(d['aulas']), d['aulas'][0]['id'].split('-')[0]] for f, d in feito}   # os 66, na ordem da Bíblia: [o arquivo, o nome, os capítulos, as aulas, a sigla dos nomes das aulas]
    os.makedirs(para, exist_ok=True)   # tudo conferido: só agora grava
    with open(os.path.join(para, 'livros.json'), 'w', encoding='utf-8') as h: h.write(json.dumps([lista[l] for l in biblia._livro() if l in lista], ensure_ascii=False, separators=(',', ':')) + '\n')
    for f, d in feito:
        with open(os.path.join(para, f), 'w', encoding='utf-8') as h: h.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
        print('www/elia/%s: %d aulas, %d versículos, todos os endereços conferidos' % (f, len(d['aulas']), sum(len(a['versos']) for a in d['aulas'])))


if __name__ == '__main__': main()
