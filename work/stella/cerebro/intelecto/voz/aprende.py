"""A FERRAMENTA APRENDE COM O OUVIDO DO DONO (dono 03/12 23:02: "como posso gerar e ir ensinando a ferramenta?").
  ensina: o dono ouviu uma fala e diz "bom" ou "ruim" (e, se quiser, QUAL palavra e o motivo) → a fala entra no BANCO DE ERROS do PC
          (casa.pc_aprendizado_voz(): D:\\LaFouch\\Stella\\ferramentas\\voz\\aprendizado\\ — casos.json + audios\\) — fora do repositório, para a atualização do plantão nunca apagar.
  aprende: mede todas as falas do banco (o do repositório + o do PC) e escolhe, para cada número do robótico, o corte nos humanos
           (paraguaios) que MAIS CONCORDA com o ouvido do dono: as "ruim" marcadas, as "bom" limpas. Grava o resultado em
           D:\\LaFouch\\Stella\\ferramentas\\voz\\aprendizado\\limites_humanos_<lingua>.json — o Intelecto (confere.py) usa esse arquivo quando ele existe.
Pedidos: {"setor": "voz", "id": "...", "ensina": {"arquivo": "D:\\...\\ESCOLHIDA.wav", "texto": "...", "lingua": "es",
          "fala": "ruim", "palavras": {"esfuerzo": "ruim"}, "motivo": "soa robótico"}}   ·   {"setor": "voz", "id": "...", "aprende": {"lingua": "es"}}"""
import os, sys, json, time, shutil
import numpy as np
import lugares
casa = lugares.casa

NUMEROS = ['s_centro_hz', 'hnr', 'micro_melodia', 'jitter', 'shimmer', 'h1h2', 'inclinacao', 'agudos_lisura', 'sopro_tom', 'troca_max']
CORTES = [(1, 99), (2, 98), (3, 97), (5, 95)]
def _humanos():
    """a medição dos humanos mais nova (medidas-humanos-N)"""
    import glob
    g = sorted(glob.glob(os.path.join(lugares.CAIXA, 'resultados', 'medidas-humanos-*', 'resultado.json')), key=lambda f: int(f.split('medidas-humanos-')[1].split(os.sep)[0]))
    return g[-1]


def bancos():
    """os casos de todos os bancos: (pasta dos áudios, caso)"""
    out = []
    for b in (os.path.join(lugares.JULGA, 'erros'), lugares.BANCO_PC):
        j = os.path.join(b, 'casos.json') if b else None
        if j and os.path.exists(j):
            for c in json.load(open(j, encoding='utf-8'))['casos']: out.append((os.path.join(b, 'audios'), c))
    return out


def ensina(d):
    os.makedirs(os.path.join(lugares.BANCO_PC, 'audios'), exist_ok=True)
    j = os.path.join(lugares.BANCO_PC, 'casos.json')
    C = json.load(open(j, encoding='utf-8')) if os.path.exists(j) else {'sobre': 'banco de erros do PC (o ouvido do dono, aprende.py)', 'casos': []}
    nome = time.strftime('%Y%m%d-%H%M%S-') + os.path.basename(d['arquivo'])
    shutil.copy(d['arquivo'], os.path.join(lugares.BANCO_PC, 'audios', nome))
    C['casos'].append({'arquivo': nome, 'texto': d['texto'], 'lingua': d.get('lingua', 'es'), 'fala': d['fala'], 'palavras': d.get('palavras', {}),
                       'dono': d.get('motivo', ''), 'quando': time.strftime('%d/%m %H:%M')})
    json.dump(C, open(j, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try:   # G3 (dono 14/12: "uma lição da ESCOLA ensina toda a stella"; MAPA 5 · ENSINA: a voz no MESMO placar): o veredito do dono sobre a fala
        sys.path.insert(0, casa.escola()); import placar   # vai também ao placar único da escola (a nota que a escola lê), além do banco
        placar.anota('voz', d.get('robo') or 'stella', {'fala': d['fala'], 'lingua': d.get('lingua', 'es'), 'arquivo': nome,
                                                        'ruins': sorted(p for p, x in (d.get('palavras') or {}).items() if x == 'ruim')[:20]})
    except Exception: pass   # sem o placar: o banco já guardou (o ouvido aprende igual)
    return nome


def medidas_do_banco(lingua):
    import medidas
    os.makedirs(lugares.BANCO_PC, exist_ok=True); cache_f = os.path.join(lugares.BANCO_PC, 'medidas_cache.json'); cache = json.load(open(cache_f, encoding='utf-8')) if os.path.exists(cache_f) else {}
    out = []
    for pasta, c in bancos():
        if c.get('lingua', 'es') != lingua: continue
        f = os.path.join(pasta, c['arquivo']); k = 'v2|%s|%d' % (f, os.path.getsize(f))   # v2 = com o s_centro_hz (muda a versão quando medidas.py mudar)
        if k not in cache: cache[k] = medidas.mede(f, c['texto'], lingua)['palavras']
        out.append((c, cache[k]))
    json.dump(cache, open(cache_f, 'w', encoding='utf-8'), ensure_ascii=False)
    return out


def aprende(lingua='es'):
    H = json.load(open(_humanos(), encoding='utf-8'))['voz']['medidas']
    hw = [w for m in H for w in m['palavras']]
    casos = medidas_do_banco(lingua)
    LIM = {'fonte': 'humanos: %d palavras de paraguaios; cortes escolhidos pelo banco de erros (%d falas julgadas pelo dono)' % (len(hw), len(casos)), 'escolha': {}}
    for k in NUMEROS:
        v = np.array([w[k] for w in hw if isinstance(w.get(k), (int, float))])
        if len(v) < 100: continue
        melhor = None
        for lo, hi in CORTES:
            a, b = float(np.percentile(v, lo)), float(np.percentile(v, hi)); acerto = 0; erro = 0
            for c, ws in casos:
                fora = {w['palavra'] for w in ws if isinstance(w.get(k), (int, float)) and not a <= w[k] <= b}
                ruins = {p for p, x in (c.get('palavras') or {}).items() if x == 'ruim'}
                if c['fala'] == 'ruim' or ruins:
                    acerto += bool(fora & ruins) if ruins else bool(fora)
                limpas = fora - ruins
                if c['fala'] == 'bom' and limpas: erro += 1
            nota = acerto - 2 * erro   # marcar uma fala boa (falso alarme) pesa o dobro: o Intelecto não pode reprovar o que o dono aprovou
            if melhor is None or nota > melhor[0]: melhor = (nota, lo, hi, a, b, acerto, erro)
        if melhor and melhor[0] > 0:   # só entra o número que ACERTA mais do que erra
            LIM[k] = [round(melhor[3], 3), round(melhor[4], 3)]
            LIM['escolha'][k] = {'corte': 'p%d–p%d' % (melhor[1], melhor[2]), 'acertos': melhor[5], 'falsos_alarmes': melhor[6]}
    json.dump(LIM, open(os.path.join(lugares.BANCO_PC, 'limites_humanos_%s.json' % lingua), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try:   # o OUVIDO que aprende o que ouvir (ouvido.py): treina com o mesmo banco; dorme até ter exemplos
        import aprendido; LIM['aprendido'] = aprendido.treina(lingua)
    except Exception as e: LIM['aprendido'] = {'ativo': False, 'motivo': 'não treinou: %s: %s' % (type(e).__name__, str(e)[:120])}
    return LIM


def roda(pedido, saida, base='.'):
    os.makedirs(saida, exist_ok=True); t = time.time(); res = {'setor': 'voz', 'falas': []}
    try:
        if pedido.get('ensina'): res['ensinou'] = ensina(pedido['ensina'])
        res['aprendeu'] = aprende((pedido.get('ensina') or pedido.get('aprende') or {}).get('lingua', 'es'))
        res['falas'].append({'arquivo': 'banco', 'ok': True, 'problemas': []})
    except Exception as e:
        res['falas'].append({'arquivo': 'banco', 'ok': False, 'problemas': ['não aprendeu: %s: %s' % (type(e).__name__, str(e)[:200])]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
