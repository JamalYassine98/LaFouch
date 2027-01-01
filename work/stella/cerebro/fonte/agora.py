"""O QUE ACONTECE AGORA: onde ela está, o que o PC faz, o que mudou hoje. É uma caixa da página "A FONTE · procurar" do circuito.

Cada pedaço de andamento é uma frase que se lê sozinha, separada por " | ": é assim que o Intelecto lê o que a casa sabe (bibliotecaria.sabe)."""
import json, os, re, subprocess, sys, time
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


# ── o que mudou hoje ──────────────────────────────────────────────────────────────────────────────

def mudou_hoje(busca, robo):
    """o que o Claudinho faz, e o que foi enviado hoje"""
    try: g = subprocess.run(['git', '-C', casa.raiz(), 'log', casa.ref(casa.raiz()), '--since=midnight', '--format=%h %s', '-n', '12'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: g = ''
    return (status() + ('\nO que foi enviado hoje:\n' + '\n'.join('- ' + l[:160] for l in g.splitlines()) if g else '')).strip()


def status(ultimas=6):
    """quem está fazendo o quê, e as últimas mudanças (docs/STATUS.md)"""
    try: t = open(STATUS, encoding='utf-8').read()
    except OSError: return ''
    fazem = ['- %s: %s' % tuple(c.strip() for c in l.strip('|').split('|')[:2]) for l in _secao(t, 'Em andamento').splitlines() if l.startswith('| ') and not l.startswith(('| Sessão', '|---'))]
    mudou = [l.strip()[:220] for l in _secao(t, 'Últimas mudanças').splitlines() if l.startswith('- ')][:ultimas]
    return ('Quem está fazendo o quê agora:\n' + '\n'.join(fazem) if fazem else '') + ('\nÚltimas mudanças:\n' + '\n'.join(mudou) if mudou else '')


def _secao(t, titulo):
    m = re.search(r'(?m)^## +%s.*$((?:\n(?!## ).*)*)' % re.escape(titulo), t); return m.group(1) if m else ''


# ── o que o PC faz ──────────────────────────────────────────────────────────────────────────────

def andamento(busca, robo):
    """o que o PC roda agora, e como acabou o que rodou por último: os pedidos, os olhos, o estudo, e o que ela fez no tempo livre. Só no PC: fora dele não há o que ler"""
    if 'caminho_da_cabeca' not in sys.modules or casa.na_nuvem(): return None
    agora, antes = _a_cabeca(), _os_ultimos()
    try: estuda_, acabou = _a_folha(); agora += estuda_; antes = acabou + antes
    except Exception: pass
    try:
        import vontade; a = vontade.agora()
        if a: agora.append('a Stella diz: "%s"' % a)      # a prova que ela faz
        antes += vontade.conta(casa.pc_central())           # o que ela quis fazer no tempo livre
    except Exception: pass
    return ' | '.join((agora or ['agora não há nenhum trabalho rodando no PC']) + antes)


def _numa_linha(t, n): return ' '.join(str(t or '').split())[:n]


def _a_cabeca():
    """os pedidos que a cabeça trabalha agora, com o passo de cada um, e os olhos"""
    import vagas, pedido_a_cabeca, registro_da_cabeca; L = []
    for v in list(vagas.RODANDO.values()):
        for p in v.espera():
            L.append('agora %s trabalha no pedido "%s", desde %s; o passo: %s' % (casa.o_a(pedido_a_cabeca.de_quem(p)), _numa_linha(pedido_a_cabeca.o_que_pede(p), 140), time.strftime('%H:%M', time.localtime(v.comecou)), registro_da_cabeca.passo(p['id'], p['papel'])))
        for o, faz in registro_da_cabeca.os_olhos(v).items(): L.append('agora %s trabalha: %s' % (casa.o_a(o), _numa_linha(faz, 100)))
    return L


def _os_ultimos():
    """como acabaram os cinco últimos pedidos (trabalho.log, na caixa); dos três mais novos, o que contaram ao dono. O que ele conversa com a Elia é só deles"""
    import resposta_da_cabeca; L, vistos = [], set()
    try: registro = open(casa.pc_central('trabalho.log'), encoding='utf-8', errors='ignore').read().splitlines()[-200:]
    except OSError: return L
    for l in reversed(registro):
        m = re.match(r'(\d\d/\d\d) (\d\d:\d\d):\d\d trabalho (\S+) → (\w+)', l)
        if not m or m.group(3) in vistos or m.group(4) == 'rodando': continue
        vistos.add(m.group(3)); de = m.group(3).split('-')[0]; contou = ''
        if len(L) < 3 and de not in casa.SO_DO_DONO:
            try: contou = _numa_linha(resposta_da_cabeca.para_o_dono((resposta_da_cabeca.le(casa.raiz(), {'id': m.group(3), 'papel': de.upper()}) or {}).get('resumo')), 200)
            except Exception: pass
        L.append('%s (às %s) %s%s' % ('o último pedido terminado' if not L else 'o pedido antes dele' if len(L) == 1 else 'um pedido de antes', m.group(2), VIRA.get(m.group(4), m.group(4)), ': ' + contou if contou else ''))
        if len(L) >= 5: break
    return L


def _a_folha():
    """→ (o estudo que corre, o que acabou)"""
    import estuda; e = estuda.folha(casa.pc_central()); hora = str(e.get('em'))[11:16]
    if e.get('estado') == 'estudando': return ['agora a Stella estuda a folha, desde %s' % hora], []
    return [], ['o último estudo da Stella terminou às %s: %s' % (hora, json.loads(e['resumo']).get('conta') or 'nada para estudar')] if e.get('resumo') else []
