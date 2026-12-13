import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
"""SETOR GESTO do Argus (ESBOCO 03/12/2026, dono 10:56–11:31): dá aos robôs o gesto de uma pessoa de verdade.
Recebe o RETRATO do robô e um vídeo de REFERÊNCIA (o dono gravando o gesto) e devolve o robô fazendo o mesmo movimento,
com o rosto dele — pelo LivePortrait (aberto, grátis), na placa de vídeo do PC do dono (o "potenciador").
Roda com o python do próprio LivePortrait (casa.pc_ferramenta('gesto', 'LivePortrait'), venv dele). Uso: porta.py pedido.json saida/
LAÇO (ESBOCO 12/12, dono 23:39 "quando está calmo está literalmente parado"): com "laco": segundos no pedido, o movimento da
referência vira um vídeo daquele tamanho que COMEÇA e TERMINA no retrato aprovado — a referência vai e volta num tempo que sai e
chega devagar (cosseno), então o primeiro quadro e o último são o retrato e a emenda não salta. O tamanho do rosto não muda (a
escala fica a do retrato): o aro do Argus é rígido e o queixo continua encaixado na gola."""
import sys, os, json, subprocess, time, shutil, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
LP = os.environ.get('ARGUS_LIVEPORTRAIT') or casa.pc_ferramenta('gesto', 'LivePortrait')
ANCORA = 0.5   # no laço, o último meio segundo de cada ponta passa devagar ao retrato aprovado exato (o detalhe.py)


def laco(modelo, segundos, destino):
    """o modelo de movimento da referência (o .pkl do LivePortrait) refeito como laço de `segundos`: ida e volta pela
    referência num tempo cosseno (parte e chega parado no quadro 0 = o retrato), cada quadro interpolado entre os dois
    vizinhos (sem quadro repetido), a escala presa no quadro 0."""
    import pickle, numpy as np
    m = pickle.load(open(modelo, 'rb')); mov = m['motion']; k = len(mov) - 1
    fps = m.get('output_fps', 24); n = int(round(segundos * fps)); novo = []
    for i in range(n):
        tau = k * (1 - np.cos(2 * np.pi * i / (n - 1))) / 2          # 0 -> fim da referência -> 0
        a = int(tau); b = min(a + 1, k); f = tau - a
        q = {c: (1 - f) * mov[a][c] + f * mov[b][c] for c in mov[0]}
        U, _, Vt = np.linalg.svd(q['R'][0]); q['R'] = (U @ Vt)[None].astype(np.float32)   # o giro continua um giro
        q['scale'] = mov[0]['scale']
        novo.append(q)
    for c in ('c_eyes_lst', 'c_lip_lst'):
        if c in m: m[c] = [m[c][min(k, int(round(k * (1 - np.cos(2 * np.pi * i / (n - 1))) / 2)))] for i in range(n)]
    m.update(motion=novo, n_frames=n, output_fps=fps)
    pickle.dump(m, open(destino, 'wb'))
    return destino


def roda(pedido, saida):
    p = json.load(open(pedido, encoding='utf-8-sig')); base = os.path.dirname(os.path.abspath(pedido))
    ret, ref = os.path.join(base, p['retrato']), os.path.join(base, p['referencia'])
    os.makedirs(saida, exist_ok=True); t = time.time()

    def lp(driving, destino):
        cmd = [sys.executable, os.path.join(LP, 'inference.py'), '-s', ret, '-d', driving, '-o', destino]
        if p.get('sem_recorte_referencia'): cmd.append('--no_flag_crop_driving_video')
        else: cmd.append('--flag_crop_driving_video')   # a referência é um vídeo de celular: recorta o rosto do dono antes
        # o que se mexe (dono 03/12 11:59: em gesto grande o rosto deforma): 'pose' = só a cabeça · 'eyes' · 'lip' · 'exp' · 'all'
        if p.get('regiao'): cmd += ['--animation_region', p['regiao']]
        # força da expressão (dono 03/12 12:22: o sorriso sai mais raso que no Flow): 1,0 = igual à referência
        if p.get('expressao'): cmd += ['--driving_multiplier', str(p['expressao'])]
        return subprocess.run(cmd, cwd=LP).returncode

    if p.get('laco'):          # 1ª passada só para o LivePortrait medir a referência (o .pkl ao lado dela); a 2ª é o laço
        rc = lp(ref, os.path.join(saida, 'medida'))
        if rc == 0: rc = lp(laco(os.path.splitext(ref)[0] + '.pkl', float(p['laco']), os.path.join(base, 'laco.pkl')), saida)
    else: rc = lp(ref, saida)
    vids = [v for v in glob.glob(os.path.join(saida, '*.mp4')) if '_concat' not in v and os.path.basename(v) != 'gesto.mp4']
    r = {'saiu': rc, 'minutos': round((time.time() - t) / 60, 1)}
    if rc == 0 and vids:
        # o DETALHE do retrato aprovado volta sozinho em todo pedido (dono 03/12 12:17): o vídeo final é o gesto.mp4
        sys.path.insert(0, AQUI); import detalhe
        r['quadros'] = detalhe.roda(ret, vids[0], os.path.join(saida, 'gesto.mp4'), ANCORA if p.get('laco') else 0)
        r['videos'] = ['gesto.mp4']; r['estado'] = 'pronto'
    else: r['videos'] = []; r['estado'] = 'falhou'
    r['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(r, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return r

if __name__ == '__main__':
    print(json.dumps(roda(sys.argv[1], sys.argv[2]), ensure_ascii=False))
