# ARGUS · setor App · o emulador Android do GitHub (de graça: o repositório é público). Dispara o workflow argus-android, espera,
# busca o resultado no ramo argus-android-<tema> e compara com os retratos:
#   letra 1×  → comparador (app no Android × retrato), com a tolerância do Android (as letras do Android desenham ±2 px diferente)
#   1,15× e 1,3× → medidor de família (o texto cabe? quebra? corta?) com a letra de verdade do Android
#   e as barras do APK: a altura útil da tela no Android.
import os, sys, json, time, subprocess, glob, re
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import compara, familia, retrato, tempo, github
TOL_ANDROID = 2.0
from github import R, REPO, gh, sobe_versao, espera
def dispara(pasta='work/argus/retratos/app', ref='main'): return github.dispara('argus-android.yml', ref, pasta=pasta)
def busca(destino='/tmp/argus_android'):
    os.makedirs(destino, exist_ok=True)
    for tema in ('claro', 'escuro'):
        d = os.path.join(destino, tema); subprocess.run(['rm', '-rf', d])
        subprocess.run(['git', '-C', R, 'fetch', '-q', 'origin', 'argus-android-' + tema], capture_output=True)
        subprocess.run(['git', '-C', R, 'worktree', 'add', '-f', '--detach', d, 'FETCH_HEAD'], capture_output=True)
    return destino
def compara_tudo(destino, retratos_dir, gravar=False):
    """gravar=True: guarda nos retratos, como DEFEITOS CONHECIDOS (motor/conhecidos.py), o que esta rodada do Android acha hoje."""
    import conhecidos, retrato
    out = {'barras': [], 'comparador': [], 'medidor': [], 'regra_x_aprovado': [], 'tempo': [], 'tempo_aviso': [], 'faltou': []}
    for f in glob.glob(os.path.join(destino, '*', 'info-*.json')):
        i = json.load(open(f))
        if i.get('conectado') is False: out['faltou'].append('%s letra %s: o aparelho estava SEM INTERNET (o app mostra a faixa) — tudo desta rodada não vale' % (i['tema'], i['letra']))
    # a trava da internet de fora (01/12): se o app recebeu resposta de um endereço de fora (a La Moneda devolve cookie), os números da
    # rodada são os de verdade, não os da loja de teste — a rodada daquele tema não vale (antes passava escondido: ver roda.sh)
    for f in glob.glob(os.path.join(destino, '*', '*-logcat.txt')):
        fora = sorted(set(re.findall(r"CapacitorCookies: Setting cookie .*? at: 'https?://([^/']+)", open(f, errors='ignore').read())) - {'localhost'})
        if fora: out['faltou'].append('%s: o app recebeu resposta da internet de fora (%s) — os números não são os da loja de teste; a rodada deste tema não vale' % (os.path.basename(f).split('-')[0], ', '.join(fora)))
        out['barras'].append('%s letra %s: tela útil %s × %s (aparelho %s × %s, %s pontos/pixel)' % (i['tema'], i['letra'], *i['tela_css']))
    for pf in sorted(glob.glob(os.path.join(retratos_dir, '*.json'))):
        pl = json.load(open(pf)); novos = set()
        for tema in ('claro', 'escuro'):
            for letra in ('1.0', '1.15', '1.3'):
                f = os.path.join(destino, tema, '%s-%s-%s.json' % (pl['id'], tema, letra))
                if not os.path.exists(f): out['faltou'].append('%s · %s · letra %s' % (pl['tela'], tema, letra)); continue
                e = json.load(open(f))
                if e.get('passos_erro'): out['faltou'].append('%s · %s · letra %s: não conferido — %s' % (pl['tela'], tema, letra, e['passos_erro'][0])); continue
                if not isinstance(e.get('pecas'), list): out['faltou'].append('%s · %s · letra %s (erro: %s)' % (pl['tela'], tema, letra, str(e.get('pecas'))[:80])); continue
                if letra == '1.0': base = set(); igual = False
                if letra == '1.0' and tema in pl['temas']:
                    t0 = compara.TOL; compara.TOL = TOL_ANDROID; compara.BORDA_PONTOS = 1.0
                    try: D = compara.compara(compara.mesma_versao(pl['temas'][tema]['pecas'], pl.get('versao_app'), e.get('versao')), e['pecas'])
                    finally: compara.TOL = t0; compara.BORDA_PONTOS = 0.0
                    # no Android as letras do sistema desenham com outra largura: lá vale o que FALTA e o que SOBRA; tamanho e posição ficam como informação
                    ruins = [(a, b) for a, b, *_ in D if b.startswith(('falta', 'sobra', 'desenho', 'cor', 'fundo', 'borda'))]; igual = not ruins
                    out['comparador'] += ['%s (%s, Android): %s %s' % (pl['tela'], tema, a, b) for a, b in ruins]
                    out.setdefault('informacao', []).extend('%s (%s, Android): %s %s' % (pl['tela'], tema, a, b) for a, b, *_ in D if not b.startswith(('falta', 'sobra', 'desenho', 'cor', 'fundo', 'borda')))
                # a mesma regra do simulador (setor_app/porta.py): app igual ao retrato → o achado é do APROVADO; na letra maior, só o NOVO é falha
                for x in familia.mede_tela('%s · %s · letra %s (Android)' % (pl['tela'], tema, letra), e['familia']):
                    k = (x[0], x[2], x[3] if len(x) > 3 else ''); txt = '%s · %s %s %s' % (x[1], x[0], x[2], k[2])
                    if igual and letra == '1.0': base.add(k); out['regra_x_aprovado'].append(txt)
                    elif k in base: out['regra_x_aprovado'].append(txt)
                    elif gravar: novos.add(conhecidos.chave(tema, letra, *k))
                    elif conhecidos.tem(pl, 'android', tema, letra, *k): out.setdefault('conhecidos', []).append(conhecidos.CONHECIDO + txt)
                    else: out['medidor'].append(txt)
                T = e.get('tempo')   # os mesmos limites do simulador (motor/tempo.py), medidos no Android com a loja cheia
                if T:
                    # os milissegundos no Android são AVISO (01/12): o emulador do GitHub não é o celular do dono e não tem a versão publicada
                    # medida ao lado — a regra do tempo é comparar na mesma máquina (motor/tempo.py); laço e tela que não para continuam travando
                    if T['abrir_ms'] > tempo.ABRIR_MS: out['tempo_aviso'].append('%s (Android, loja cheia): abrir levou %d ms (o simulador trava acima de %d)' % (pl['tela'], T['abrir_ms'], tempo.ABRIR_MS))
                    if T.get('sozinha', 0) > tempo.SOZINHA_MAX and (gravar or conhecidos.tem(pl, 'android', tema, letra, 'muda sozinha')):
                        novos.add(conhecidos.chave(tema, letra, 'muda sozinha')) if gravar else out.setdefault('conhecidos', []).append('%s (Android): %sa tela muda sozinha sem parar' % (pl['tela'], conhecidos.CONHECIDO)); continue
                    if T.get('sozinha', 0) > tempo.SOZINHA_MAX:
                        out['tempo'].append('%s (Android, loja cheia): a tela muda sozinha sem parar (%d mudanças em 1 s, parada) — laço; tempos de toque não conferidos' % (pl['tela'], T['sozinha'])); continue
                    for n, ms in T['toques']:
                        if ms >= 15000: out['tempo'].append('%s (Android, loja cheia): toque em "%s": a tela não parou de mudar em 15 s' % (pl['tela'], n[:30]))
                        elif ms > tempo.TOQUE_MS: out['tempo_aviso'].append('%s (Android, loja cheia): toque em "%s" levou %d ms (o simulador trava acima de %d)' % (pl['tela'], n[:30], ms, tempo.TOQUE_MS))
        if gravar: pl.setdefault('conhecidos', {})['android'] = sorted(novos); retrato.salva(pl)
    return out
def letra_igual(pw, destino, retratos_dir):
    """A letra grande do simulador (motor/js/letra.js) × a do Android de verdade: o mesmo texto tem de ter o mesmo tamanho de letra
    (até 0,5 px). É a trava de que a imitação continua igual ao celular."""
    import retrato, sim
    out = []; nav = sim.navegador(pw)
    try:
        for pf in sorted(glob.glob(os.path.join(retratos_dir, '*.json'))):
            pl = json.load(open(pf)); tela = retrato.tela_de(pl)
            for letra in ('1.15', '1.3'):
                f = os.path.join(destino, 'escuro', '%s-escuro-%s.json' % (pl['id'], letra))
                if not os.path.exists(f): out.append('%s · letra %s: o Android não trouxe' % (pl['tela'], letra)); continue
                e = json.load(open(f))
                try: b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, letra=float(letra))
                except retrato.NaoAbre as x: out.append('%s · letra %s: não conferido — %s' % (pl['tela'], letra, x)); continue   # uma tela que não abre não derruba as outras
                s_ = pg.evaluate(retrato.COLETA); b.close()
                tam = lambda L: {p['texto']: float(p['letra'][0][:-2]) for p in L if p['tipo'] == 'texto' and p['texto'] and p['letra'][0].endswith('px')}
                a, s2 = tam(e['pecas']), tam(s_)
                out += ['%s · letra %s: "%s" Android %.1f px, simulador %.1f px' % (pl['tela'], letra, t[:30], a[t], s2[t]) for t in a if t in s2 and abs(a[t] - s2[t]) > 0.5]
    finally: nav.close()
    return out
if __name__ == '__main__':
    pasta = sys.argv[1] if len(sys.argv) > 1 else 'work/argus/retratos/app'
    ref, c = sobe_versao(); rid = dispara(pasta, ref); print('workflow', rid, 'versão', c[:9], flush=True); print('terminou:', espera(rid), flush=True)
    res = compara_tudo(busca(), os.path.join(R, pasta)); json.dump(res, open('/tmp/argus_android.json', 'w'), ensure_ascii=False, indent=1)
    for k, v in res.items(): print('%s: %d' % (k, len(v))); [print('   ', x) for x in v[:12]]
