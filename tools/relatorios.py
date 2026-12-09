#!/usr/bin/env python3
"""Sessões: traz os relatórios de erro e a lista de envios do projeto de TESTE (28/11/2026, Fase 3).

  python3 tools/relatorios.py [dias]     → roda o workflow ler-teste.yml, espera e baixa em work/relatorios/<data-hora>/
  python3 tools/relatorios.py pacote <arquivo | ->   → LÊ um pacote do gravador de bordo (src/nucleo/relatorio.js), legível:
        o aparelho, os ERROS com a pilha, as travadas, a rede, a sincronização e o caminho (telas e toques), com a hora de cada um.
        Aceita o pacote puro ({aparelho, agora, anel}), a resposta da ordem 'diagnostico' da mesa ({diagnostico: "<pacote>"}), um
        relatório da nuvem de teste ({registro: "<pacote>"}) ou uma lista deles. (A ordem: work/stella/robos/argus/setor_app/ao_vivo.py
        <código> --sessao <SESSÃO> com {"faz":"diagnostico"} — o pacote do CÔMODO da sessão, guardado aqui e lido na hora.)
Nada fica no repositório (work/relatorios/ está no .gitignore). Só lê o projeto lafouch-teste.
"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import io, json, os, subprocess, sys, time, zipfile

REPO = 'JamalYassine98/LaFouch'
RAIZ = casa.raiz()


def gh(*a):
    """Só a API REST do GitHub (gh api): funciona nas sessões, que não têm o GraphQL."""
    return subprocess.run(['gh', 'api', *a], check=True, capture_output=True).stdout


def rodadas():
    return json.loads(gh('repos/%s/actions/workflows/ler-teste.yml/runs?per_page=1' % REPO))['workflow_runs']


def principal(dias):
    antes = [r['id'] for r in rodadas()]
    gh('-X', 'POST', 'repos/%s/actions/workflows/ler-teste.yml/dispatches' % REPO, '-f', 'ref=main', '-f', 'inputs[dias]=%s' % dias)
    r = None
    for _ in range(120):
        time.sleep(5)
        lista = rodadas()
        if lista and lista[0]['id'] not in antes:
            r = lista[0]
            if r['status'] == 'completed': break
    if not r or r['status'] != 'completed': raise SystemExit('a rodada não terminou em 10 min')
    if r['conclusion'] != 'success': raise SystemExit('a leitura falhou: ' + r['html_url'])
    art = [x for x in json.loads(gh('repos/%s/actions/runs/%s/artifacts' % (REPO, r['id'])))['artifacts'] if x['name'] == 'leitura-teste'][0]
    pasta = os.path.join(RAIZ, 'work', 'relatorios', time.strftime('%Y%m%d-%H%M'))
    os.makedirs(pasta, exist_ok=True)
    zipfile.ZipFile(io.BytesIO(gh('repos/%s/actions/artifacts/%s/zip' % (REPO, art['id'])))).extractall(pasta)
    print(open(os.path.join(pasta, 'RESUMO.md'), encoding='utf-8').read())
    print('guardado em', os.path.relpath(pasta, RAIZ))


# ── O PACOTE do gravador de bordo (o mesmo texto no erro grave e na ordem 'diagnostico') ──
def _pacote(x):
    """o pacote ({aparelho, agora, anel}) de qualquer um dos jeitos em que ele chega (texto, resposta da mesa, relatório)."""
    if isinstance(x, str): x = json.loads(x)
    if isinstance(x, dict) and 'anel' not in x:
        x = x.get('diagnostico') or x.get('registro') or {}
        if isinstance(x, str): x = json.loads(x) if x else {}
    return x


def _hora(t, agora): s = max(0, int((agora - t) / 1000)); return '-%02d:%02d' % (s // 60, s % 60)


def le_pacote(x):
    """o pacote, legível para as sessões: do mais importante (erros) ao contexto (o caminho)."""
    p = _pacote(x); ap, agora, anel = p.get('aparelho', {}), p.get('agora', 0), p.get('anel', [])
    h = lambda o: _hora(o.get('t', agora), agora)
    de = lambda k: [o for o in anel if o.get('k') in k]
    L = ['APARELHO · v%s · %s%s · tela %s · memória %s GB · internet %s · bateria %s · %d registros (%s atrás até agora)' % (
        ap.get('v', '?'), ap.get('canal', '?'), (' · cômodo ' + ap['comodo']) if ap.get('comodo') else ' · a casa', ap.get('tela', '?'), ap.get('mem', '?'),
        ap.get('net', '?'), ap.get('bat', '?'), len(anel), h(anel[0]).lstrip('-') if anel else '0')]
    er = de(('erro', 'console'))
    L.append('\nERROS (%d)' % len(er))
    for o in er:
        L.append('  %s %s %s' % (h(o), 'console ·' if o['k'] == 'console' else '', o.get('m', '')))
        L += ['        ' + l.strip() for l in (o.get('p') or '').split('\n')[1:9] if l.strip()] or (['        ' + o['p']] if o.get('p') else [])
    tr = de(('trava',)); q = [o['n'] for o in de(('qps',))]
    L.append('\nTRAVADAS (%d · a maior %s ms)%s' % (len(tr), max([o.get('ms', 0) for o in tr] or [0]), (' · quadros/s: mín %d, média %d' % (min(q), sum(q) / len(q))) if q else ''))
    L += ['  %s %5d ms  %s' % (h(o), o.get('ms', 0), o.get('o', '')) for o in sorted(tr, key=lambda o: -o.get('ms', 0))[:12]]
    rd = de(('rede',)); ruins = [o for o in rd if not (isinstance(o.get('r'), int) and o['r'] < 400)]
    L.append('\nREDE (%d pedidos · %d sem sucesso)' % (len(rd), len(ruins)))
    L += ['  %s %-6s %-8s %5s ms  %s' % (h(o), o.get('m', ''), o.get('r', ''), o.get('ms', ''), o.get('u', '')) for o in (ruins + [o for o in rd if o not in ruins][-8:])]
    sy = de(('sync',))
    L.append('\nSINCRONIZAÇÃO (%d ciclos)' % len(sy))
    L += ['  %s %-6s desceu %s · subiu %s · na fila %s%s' % (h(o), o.get('e', ''), o.get('d', 0), o.get('s', 0), o.get('f', 0), (' · ' + o['m']) if o.get('m') else '') for o in sy[-10:]]
    ca = de(('tela', 'toque'))
    L.append('\nO CAMINHO (%d · telas e QUAL botão)' % len(ca))
    L += ['  %s %s' % (h(o), ('tela  ' + o.get('v', '')) if o['k'] == 'tela' else ('toque ' + o.get('a', ''))) for o in ca[-30:]]
    return '\n'.join(L)


def guarda_pacote(x, nome):
    """guarda o pacote em work/relatorios/diagnostico-<nome>-<hora>.json (fora do repositório) e devolve o caminho."""
    pasta = os.path.join(RAIZ, 'work', 'relatorios'); os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, 'diagnostico-%s-%s.json' % (nome, time.strftime('%Y%m%d-%H%M%S')))
    json.dump(_pacote(x), open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return arq


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'pacote':
        d = json.load(sys.stdin if sys.argv[2] == '-' else open(sys.argv[2], encoding='utf-8'))
        print('\n\n'.join(le_pacote(x) for x in (d if isinstance(d, list) else [d])))
    else: principal(sys.argv[1] if len(sys.argv) > 1 else '2')
