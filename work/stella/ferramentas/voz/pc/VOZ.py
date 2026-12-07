import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# VOZ DO ARGUS — gerar e ENSINAR a ferramenta pelo ouvido (dono 03/12 23:02). Abre com VOZ.bat (duplo clique).
# Gera pelo caminho que o dono aprovou (03/12 23:31–23:52): o Qwen3-TTS fala clonando a voz do Argus (robos/argus/voz/argus.wav — a voz é do robô, dono 07/12),
# em várias tomadas; a RÉGUA mede todas e fica a que tem menos problemas e soa mais humana. Ninguém corrige à mão.
# Não precisa do Claude: escreve os pedidos na caixa do plantão (o escudinho precisa estar ligado), espera e toca o resultado.
import os, sys, json, time, glob, shutil, subprocess

CAIXA = casa.pc_central()                       # a Central do PC (D:\Stella\central)
SAIDA = casa.pc_robo('argus', 'vozes')          # as vozes geradas do Argus moram na pasta dele (D:\Stella\robos\argus\vozes)
VOZ_ARGUS = os.path.join(CAIXA, 'voz', 'qwen-argus-1', 'argus.wav')          # a voz decidida pelo dono (03/12 23:31)
TEXTO_ARGUS = '¿Podés leer la frase acá frente a mí, sin esfuerzo?'            # o que se ouve nesse áudio
TOMADAS = 8
os.makedirs(SAIDA, exist_ok=True)


def pede(p, avisa='  esperando o plantão'):
    json.dump(p, open(os.path.join(CAIXA, 'pedidos', p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    res = os.path.join(CAIXA, 'resultados', p['id'], 'resultado.json'); t = time.time()
    print(avisa, end='', flush=True)
    while not os.path.exists(res):
        time.sleep(5); print('.', end='', flush=True)
        if time.time() - t > 1500: print('\n  demorou mais de 25 min: confira se o escudinho está ligado.'); return None
    time.sleep(2); print(' pronto (%.1f min)' % ((time.time() - t) / 60))
    return json.load(open(res, encoding='utf-8'))


def acabamento(arq):
    """o mesmo acabamento da ferramenta (geracao/prosodia.py): −19 LUFS, pico 0,5, sem o 'auto level' do limitador"""
    try:
        import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return
    tmp = arq[:-4] + '_ac.wav'; ganho = 0.0
    for _ in range(4):
        f = 'acompressor=threshold=-24dB:ratio=3:attack=5:release=80,volume=%.2fdB,alimiter=limit=0.50:level=0' % ganho
        if subprocess.run([ff, '-loglevel', 'error', '-y', '-i', arq, '-af', f, tmp]).returncode: return
        m = subprocess.run([ff, '-i', tmp, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True).stderr.decode('utf-8', 'replace')
        L = float(m.rsplit('I:', 1)[1].split('LUFS')[0])
        if abs(L + 19) < 0.3: break
        ganho += -19 - L
    os.replace(tmp, arq)


def gerar():
    frase = input('\n  Frase (em espanhol): ').strip()
    if not frase: return
    pid = 'voz-' + time.strftime('%Y%m%d-%H%M%S')
    os.makedirs(os.path.join(CAIXA, 'voz', pid), exist_ok=True); shutil.copy(VOZ_ARGUS, os.path.join(CAIXA, 'voz', pid, 'argus.wav'))
    g = pede({'id': pid, 'setor': 'voz', 'desenho': {'frase': frase, 'lingua': 'Spanish', 'voz_fixa': {'audio': 'argus.wav', 'texto': TEXTO_ARGUS},
                                                     'tomadas': TOMADAS, 'semente': int(time.time()) % 1000}}, '  1/2 o Qwen gravando %d tomadas' % TOMADAS)
    if not g: return
    tom = [f['arquivo'] for f in (g.get('voz') or {}).get('falas', []) if f.get('ok')]
    if not tom: print('  não gerou: veja', os.path.join(CAIXA, 'resultados', pid, 'rodada.log')); return
    rid = pid + '-regua'; os.makedirs(os.path.join(CAIXA, 'voz', rid), exist_ok=True)
    for a in tom: shutil.copy(os.path.join(CAIXA, 'resultados', pid, a), os.path.join(CAIXA, 'voz', rid, a))
    r = pede({'id': rid, 'setor': 'voz', 'audios': [{'arquivo': a, 'texto': frase, 'lingua': 'es', 'voz': 'argus'} for a in tom]}, '  2/2 a régua ouvindo as tomadas')
    if not r: return
    fs = [f for f in (r.get('voz') or {}).get('falas', [])]
    for f in fs: f['p'] = [x for x in f.get('problemas', []) if not x.startswith('acabamento')]   # o volume a ferramenta acerta depois
    fs.sort(key=lambda f: (len(f['p']), -(f.get('natural') or 0)))
    m = fs[0]; dst = os.path.join(SAIDA, pid + '.wav'); shutil.copy(os.path.join(CAIXA, 'resultados', pid, m['arquivo']), dst); acabamento(dst)
    json.dump({'frase': frase, 'arquivo': dst}, open(os.path.join(SAIDA, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('\n  Escolhida: %s · naturalidade %s · semelhança %s' % (m['arquivo'], m.get('natural'), m.get('semelhanca')))
    print('  A régua diz:', 'PERFEITA (nenhum problema)' if not m['p'] else '')
    for x in m['p']: print('   -', x)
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
    pal = input('  Alguma palavra soa robótica? (as palavras separadas por espaço, ou Enter = nenhuma): ').strip()
    motivo = input('  O que você ouviu, com as suas palavras (Enter = pular): ').strip()
    r = pede({'id': 'ensina-' + time.strftime('%Y%m%d-%H%M%S'), 'setor': 'voz',
              'ensina': {'arquivo': d['arquivo'], 'texto': d['frase'], 'lingua': 'es', 'fala': fala,
                         'palavras': {p: 'ruim' for p in pal.split()}, 'motivo': motivo}})
    if not r: return
    a = (r.get('voz') or {}).get('aprendeu')
    if not a: print('  não aprendeu:', (r.get('voz') or {}).get('falas')); return
    print('\n  A ferramenta aprendeu. O que ela usa agora para achar o robótico:')
    for n, e in a.get('escolha', {}).items(): print('   - %s: corte %s · acerta %d · alarmes falsos %d' % (n, e['corte'], e['acertos'], e['falsos_alarmes']))
    o = a.get('ouvido') or {}
    print('  O ouvido que aprende com o senhor: %s (palavras ruins %s · boas %s)' % ('LIGADO' if o.get('ativo') else (o.get('motivo') or 'dormindo'), o.get('palavras_ruins', '?'), o.get('palavras_boas', '?')))


while True:
    print('\n=== VOZ DO ARGUS ===\n  1) Gerar uma voz\n  2) Ensinar (ouvi e quero dizer se ficou boa)\n  3) Sair')
    o = input('  Escolha: ').strip()
    try:
        if o == '1': gerar()
        elif o == '2': ensinar()
        elif o == '3': break
    except Exception as e: print('  erro:', e)
