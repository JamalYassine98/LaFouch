# VOZ DO ARGUS — gerar e ENSINAR a ferramenta pelo ouvido (dono 03/12 23:02). Abre com VOZ.bat (duplo clique).
# Não precisa do Claude: escreve o pedido na caixa do plantão (o escudinho precisa estar ligado), espera e toca o resultado.
import os, sys, json, time, glob, shutil

CAIXA = r'D:\Argus\caixa'
SAIDA = r'D:\Argus\VOZES-GERADAS'
os.makedirs(SAIDA, exist_ok=True)


def pede(p):
    json.dump(p, open(os.path.join(CAIXA, 'pedidos', p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    res = os.path.join(CAIXA, 'resultados', p['id'], 'resultado.json'); t = time.time()
    print('  esperando o plantão', end='', flush=True)
    while not os.path.exists(res):
        time.sleep(5); print('.', end='', flush=True)
        if time.time() - t > 1200: print('\n  demorou mais de 20 min: confira se o escudinho está ligado.'); return None
    time.sleep(2); print(' pronto (%.1f min)' % ((time.time() - t) / 60))
    return json.load(open(res, encoding='utf-8'))


def gerar():
    frase = input('\n  Frase (em espanhol): ').strip()
    if not frase: return
    pid = 'voz-' + time.strftime('%Y%m%d-%H%M%S')
    r = pede({'id': pid, 'setor': 'voz', 'escolhe': {'frase': frase, 'lingua': 'es', 'voz': 'guardiao',
                                                     'velocidades': [0.85, 0.9, 0.95, 1.0, 1.05], 'ultima_longa': [False, True]}})
    if not r: return
    v = r.get('voz', {}); w = os.path.join(CAIXA, 'resultados', pid, 'ESCOLHIDA.wav')
    if not os.path.exists(w): print('  não gerou: veja', os.path.join(CAIXA, 'resultados', pid, 'rodada.log')); return
    dst = os.path.join(SAIDA, pid + '.wav'); shutil.copy(w, dst)
    json.dump({'frase': frase, 'arquivo': dst}, open(os.path.join(SAIDA, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    melhor = (v.get('versoes') or [{}])[0]
    print('\n  Escolhida:', v.get('escolhida'), '· naturalidade', melhor.get('natural'))
    print('  A régua diz:', 'PERFEITA (nenhum problema)' if not melhor.get('problemas') else '')
    for x in melhor.get('problemas', []): print('   -', x)
    print('  Arquivo:', dst); os.startfile(dst)


def ensinar():
    js = sorted(glob.glob(os.path.join(SAIDA, 'voz-*.json')))[-8:]
    if not js: print('  ainda não há vozes geradas.'); return
    for i, j in enumerate(js): print('  %d) %s' % (i + 1, json.load(open(j, encoding='utf-8'))['frase']))
    k = input('  Qual voz você ouviu? (número, Enter = a última): ').strip()
    d = json.load(open(js[int(k) - 1 if k else -1], encoding='utf-8'))
    os.startfile(d['arquivo'])
    f = input('  Ficou BOA ou RUIM? (b/r): ').strip().lower()[:1]
    fala = 'bom' if f == 'b' else 'ruim'
    pal = input('  Alguma palavra soa robótica? (escreva as palavras separadas por espaço, ou Enter = nenhuma): ').strip()
    motivo = input('  O que você ouviu, com as suas palavras (Enter = pular): ').strip()
    r = pede({'id': 'ensina-' + time.strftime('%Y%m%d-%H%M%S'), 'setor': 'voz',
              'ensina': {'arquivo': d['arquivo'], 'texto': d['frase'], 'lingua': 'es', 'fala': fala,
                         'palavras': {p: 'ruim' for p in pal.split()}, 'motivo': motivo}})
    if not r: return
    a = (r.get('voz') or {}).get('aprendeu')
    if not a: print('  não aprendeu:', (r.get('voz') or {}).get('falas')); return
    print('\n  A ferramenta aprendeu. O que ela usa agora para achar o robótico:')
    for n, e in a.get('escolha', {}).items(): print('   - %s: corte %s · acerta %d · alarmes falsos %d' % (n, e['corte'], e['acertos'], e['falsos_alarmes']))


while True:
    print('\n=== VOZ DO ARGUS ===\n  1) Gerar uma voz\n  2) Ensinar (ouvi e quero dizer se ficou boa)\n  3) Sair')
    o = input('  Escolha: ').strip()
    try:
        if o == '1': gerar()
        elif o == '2': ensinar()
        elif o == '3': break
    except Exception as e: print('  erro:', e)
