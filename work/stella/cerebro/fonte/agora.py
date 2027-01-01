"""O QUE ACONTECE AGORA: onde ela está, onde o dono está, o que o PC faz, o que mudou hoje. É uma caixa da página "A FONTE · procurar" do circuito.

Cada pedaço de andamento é uma frase que se lê sozinha, separada por " | ": é assim que o Intelecto lê o que a casa sabe (bibliotecaria.sabe). O que não deu para ver, ela diz: não
conseguir ver é diferente de não haver."""
import json, os, re, subprocess, sys, time, zoneinfo
import casa

STATUS = os.path.join(casa.raiz(), 'docs', 'STATUS.md')      # quem o monta é o tools/status.py
VIRA = {'pronto': 'deu certo', 'erro': 'parou com erro', 'parado': 'foi parado'}


def onde_estou(busca, robo):
    import saude; return saude.quem_sou()


def ir_para_a_nuvem(busca, robo, quem=None):
    """o PC sai da conversa pelos minutos que o dono disse, ou quinze, e a nuvem atende"""
    if not quem: return ''
    if casa.na_nuvem(): return 'já estou na nuvem, senhor. O PC volta sozinho quando o prazo dele acabar.'
    import ponte_stella; m = re.search(r'(\d{1,3})\s*min', busca); ate = ponte_stella.sai_da_conversa(casa.pc_central(), int(m.group(1)) if m else 15)
    return ('saindo da conversa, senhor: até as %s quem atende é a nuvem (a primeira resposta demora um pouco, ela precisa acordar). '
            'Volto sozinho nessa hora.' % time.strftime('%H:%M', time.localtime(ate)))


# ── onde o dono está ──────────────────────────────────────────────────────────────────────────────

def o_lugar_dele():
    """ONDE ELE ESTÁ: a cidade e o país do fuso que o celular dele diz em cada conversa (casa.fuso). Nenhum outro canto da casa escreve a cidade dele: viajou, muda sozinho. O país, e o centro
    da cidade no mapa, vêm da tabela dos fusos da própria máquina → {diz: "a cidade, o país", fuso, lat, lon}, só o que se sabe; {} = ele ainda não falou"""
    import conversa; z = casa.fuso() or conversa.fuso()
    if '/' not in z: return {}
    cidade = z.split('/')[-1].replace('_', ' '); l = next((l for l in _dos_fusos('zone.tab') if l[2] == z), None)
    if not l: return {'diz': cidade, 'fuso': z}
    graus = lambda t, n: (-1 if t[0] == '-' else 1) * round(int(t[1:n + 1]) + int(t[n + 1:n + 3]) / 60, 3); a, o = re.match(r'([+-]\d+)([+-]\d+)', l[1]).groups()
    return {'diz': ', '.join(x for x in (cidade, dict(_dos_fusos('iso3166.tab')).get(l[0])) if x), 'fuso': z, 'lat': graus(a, 2), 'lon': graus(o, 3)}


def _dos_fusos(nome):
    """as linhas de uma tabela dos fusos desta máquina; [] = ela não a tem"""
    for p in zoneinfo.TZPATH:
        try: return [l.split('\t') for l in open(os.path.join(p, nome), encoding='utf-8').read().splitlines() if l and l[0] != '#']
        except OSError: pass
    return []


# ── o que não deu para ver ────────────────────────────────────────────────────────────────────────

def _olha(*partes):
    """cada parte (o que é, quem a vê) → (o que se viu, na ordem; o que não se conseguiu ver, em palavras). Não viu nenhuma: levanta, e a lista diz que a ferramenta falhou"""
    viu, cego = [], []
    for o_que, ve in partes:
        try: viu.append(ve())
        except Exception as e: cego.append('não consegui ver %s agora (%s)' % (o_que, casa.numa_linha(e, 90)))
    if not viu: raise RuntimeError('; '.join(cego))
    return viu, cego


# ── o que mudou hoje ──────────────────────────────────────────────────────────────────────────────

def mudou_hoje(busca, robo):
    """o que o Claudinho faz, e o que foi enviado hoje"""
    viu, cego = _olha(('o status', status), ('o que foi enviado hoje', _enviado_hoje)); return '\n'.join(x for x in viu + cego if x)


def _enviado_hoje():
    g = subprocess.run(['git', '-C', casa.raiz(), 'log', casa.ref(casa.raiz()), '--since=midnight', '--format=%h %s', '-n', '12'], capture_output=True, text=True, timeout=10, check=True).stdout.strip()
    return 'O que foi enviado hoje:\n' + '\n'.join('- ' + l[:160] for l in g.splitlines()) if g else 'Hoje ainda não foi enviado nada.'


def status(ultimas=6):
    """quem está fazendo o quê, e as últimas mudanças (docs/STATUS.md)"""
    t = open(STATUS, encoding='utf-8').read()
    fazem = ['- %s: %s' % tuple(c.strip() for c in l.strip('|').split('|')[:2]) for l in _secao(t, 'Em andamento').splitlines() if l.startswith('| ') and not l.startswith(('| Sessão', '|---'))]
    mudou = [l.strip()[:220] for l in _secao(t, 'Últimas mudanças').splitlines() if l.startswith('- ')][:ultimas]
    return ('Quem está fazendo o quê agora:\n' + '\n'.join(fazem) if fazem else '') + ('\nÚltimas mudanças:\n' + '\n'.join(mudou) if mudou else '')


def _secao(t, titulo):
    m = re.search(r'(?m)^## +%s.*$((?:\n(?!## ).*)*)' % re.escape(titulo), t); return m.group(1) if m else ''


# ── o que o PC faz ──────────────────────────────────────────────────────────────────────────────

def andamento(busca, robo):
    """o que o PC roda agora, e como acabou o que rodou por último: os pedidos, os olhos, o estudo, e o que ela fez no tempo livre. Só no PC, de dentro da ponte: fora dela não há como ver"""
    if casa.na_nuvem(): raise RuntimeError('agora eu atendo da nuvem, e o que o PC faz só se vê do PC')
    if 'caminho_da_cabeca' not in sys.modules: raise RuntimeError('o que o PC roda só se vê de dentro da ponte dele; daqui, é com: python3 tools/status.py pc <id>')
    viu, cego = _olha(('os pedidos que a cabeça trabalha', _a_cabeca), ('o estudo da folha', _a_folha), ('como acabaram os últimos pedidos', _os_ultimos), ('o tempo livre da Stella', _o_tempo_livre))
    agora, antes = ([x for v in viu for x in v[k]] for k in (0, 1))
    return ' | '.join((agora or ([] if cego else ['agora não há nenhum trabalho rodando no PC'])) + cego + antes)


# cada um → ([o que corre agora], [o que já acabou])

def _a_cabeca():
    """os pedidos que a cabeça trabalha agora, com o passo de cada um, e os olhos"""
    import vagas, pedido_a_cabeca, registro_da_cabeca; L = []
    for v in list(vagas.RODANDO.values()):
        for p in v.espera():
            L.append('agora %s trabalha no pedido "%s", desde %s; o passo: %s' % (casa.o_a(pedido_a_cabeca.de_quem(p)), casa.numa_linha(pedido_a_cabeca.o_que_pede(p), 140), time.strftime('%H:%M', time.localtime(v.comecou)), registro_da_cabeca.passo(p['id'], p['papel'])))
        for o, faz in registro_da_cabeca.os_olhos(v).items(): L.append('agora %s trabalha: %s' % (casa.o_a(o), casa.numa_linha(faz, 100)))
    return L, []


def _os_ultimos():
    """como acabaram os cinco últimos pedidos (trabalho.log, na caixa); dos três mais novos, o que contaram ao dono. O que ele conversa com a Elia é só deles"""
    import resposta_da_cabeca; L, vistos = [], set()
    try: registro = open(casa.pc_central('trabalho.log'), encoding='utf-8', errors='ignore').read().splitlines()[-200:]
    except FileNotFoundError: return [], []      # a cabeça ainda não trabalhou nesta máquina
    for l in reversed(registro):
        m = re.match(r'(\d\d/\d\d) (\d\d:\d\d):\d\d trabalho (\S+) → (\w+)', l)
        if not m or m.group(3) in vistos or m.group(4) == 'rodando': continue
        vistos.add(m.group(3)); de = m.group(3).split('-')[0]; contou = ''
        if len(L) < 3 and de not in casa.SO_DO_DONO:
            try: contou = casa.numa_linha(resposta_da_cabeca.para_o_dono((resposta_da_cabeca.le(casa.raiz(), {'id': m.group(3), 'papel': de.upper()}) or {}).get('resumo')), 200)
            except Exception: pass
        L.append('%s (às %s) %s%s' % ('o último pedido terminado' if not L else 'o pedido antes dele' if len(L) == 1 else 'um pedido de antes', m.group(2), VIRA.get(m.group(4), m.group(4)), ': ' + contou if contou else ''))
        if len(L) >= 5: break
    return [], L


def _a_folha():
    import estudo_da_folha; e = estudo_da_folha.estado(casa.pc_central()); hora = str(e.get('em'))[11:16]
    if e.get('estado') == 'estudando': return ['agora a Stella estuda a folha, desde %s' % hora], []
    return [], ['o último estudo da Stella terminou às %s: %s' % (hora, json.loads(e['resumo']).get('conta') or 'nada para estudar')] if e.get('resumo') else []


def _o_tempo_livre():
    """a prova que ela faz, e o que ela quis fazer no tempo livre"""
    import vontade; a = vontade.agora(); return ['a Stella diz: "%s"' % a] if a else [], vontade.conta(casa.pc_central())
