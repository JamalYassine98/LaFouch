import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o selo: só existe quando a rodada COMPLETA passou (ou a INTELIGENTE, sobre um selo completo — parte 3, abaixo) (0 falhas e autoprova ok), e vale só para aquele commit do setor —
# o app: o commit do projeto (src/, www/, build.js) · o site: o commit do catalogo (o que sobe para lafouch.com).
# O publicar do app e do site confere o selo do mesmo commit. Sem selo, não publica. (Ligação no publicar: Parte 8, com o dono.)
import os, json, subprocess, time, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz(); D = os.path.join(A, 'selos')
CAT = os.environ.get('ARGUS_CATALOGO') or os.path.join(os.path.dirname(R), 'catalogo')   # o site mora ao lado do projeto (ou onde o PC disser)
REPO = {'app': (R, ['src', 'www', 'build.js']), 'site': (CAT, [])}   # o repositório de cada setor e o que não pode estar mexido fora do commit
def commit(setor='app'): return subprocess.run(['git', '-C', REPO[setor][0], 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
def sujo(setor='app'):
    r, p = REPO[setor]
    return bool(subprocess.run(['git', '-C', r, 'status', '--porcelain', '--'] + p, capture_output=True, text=True).stdout.strip())
# O SELO INTELIGENTE (conferência inteligente, PARTE 3 — aprovada 06/12 20:22, liberada pelo dono 08/12): a rodada "inteligente"
# confere SÓ as telas do pedido (motor/escolha.pelo_pedido), mas com a força inteira da completa nessas telas; o selo dela vale
# "sobre" o ÚLTIMO SELO COMPLETO (o mapa das telas é dele) — sem selo completo antes, ou com o mapa de outro commit, não há selo
# inteligente (a escolha manda a completa). O publicar confere igual: o commit do selo = o que sobe.
def _completo_arq(setor): return os.path.join(D, setor + '-completo.json')
def ultimo_completo(setor='app'):
    """o commit do último selo COMPLETO do setor (o chão do selo inteligente), ou None."""
    try: return json.load(open(_completo_arq(setor)))['commit']
    except Exception: return None
def grava(setor, resultado):
    os.makedirs(D, exist_ok=True); f = os.path.join(D, setor + '.json')
    intel = resultado.get('inteligente') is True
    base_ok = not intel or (resultado.get('sobre') and resultado.get('sobre') == ultimo_completo(setor))
    if resultado['falhas'] or not resultado['autoprova_ok'] or resultado.get('completa') is not True or not base_ok:
        if os.path.exists(f): os.remove(f)
        return None
    s = {'setor': setor, 'commit': commit(setor), 'data': time.strftime('%Y-%m-%d %H:%M'), 'resumo': resultado.get('resumo', ''),
         'tipo': 'inteligente' if intel else 'completo'}
    if intel: s.update(sobre=resultado['sobre'], telas=resultado.get('telas', []))
    json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1)
    if not intel: json.dump(s, open(_completo_arq(setor), 'w'), ensure_ascii=False, indent=1)   # o chão dos próximos selos inteligentes
    return s
def confere(setor):
    """(ok, motivo) — o publicar chama isto."""
    f = os.path.join(D, setor + '.json')
    if not os.path.exists(f): return False, 'sem selo do Argus (a rodada completa não passou)'
    s = json.load(open(f))
    if s['commit'] != commit(setor): return False, 'o selo é do commit %s, e o que vai subir é %s' % (s['commit'][:9], commit(setor)[:9])
    if sujo(setor): return False, 'há mudança fora do commit do selo (%s)' % ('src/, www/ ou build.js' if setor == 'app' else 'catalogo')
    if s.get('tipo') == 'inteligente': return True, 'selo INTELIGENTE do Argus ok (%s, %s; sobre o completo %s; telas: %s)' % (s['commit'][:9], s['data'], s['sobre'][:9], ', '.join(s.get('telas', [])))
    return True, 'selo do Argus ok (%s, %s)' % (s['commit'][:9], s['data'])
if __name__ == '__main__':
    ok, m = confere(sys.argv[1] if len(sys.argv) > 1 else 'app'); print(m); sys.exit(0 if ok else 1)
