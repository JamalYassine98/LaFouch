import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
"""SETOR GESTO do Argus (ESBOCO 03/12/2026, dono 10:56–11:31): dá aos robôs o gesto de uma pessoa de verdade.
Recebe o RETRATO do robô e um vídeo de REFERÊNCIA (o dono gravando o gesto) e devolve o robô fazendo o mesmo movimento,
com o rosto dele — pelo LivePortrait (aberto, grátis), na placa de vídeo do PC do dono (o "potenciador").
Roda com o python do próprio LivePortrait (casa.pc_ferramenta('gesto', 'LivePortrait'), venv dele). Uso: porta.py pedido.json saida/"""
import sys, os, json, subprocess, time, shutil, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
LP = os.environ.get('ARGUS_LIVEPORTRAIT') or casa.pc_ferramenta('gesto', 'LivePortrait')

def roda(pedido, saida):
    p = json.load(open(pedido, encoding='utf-8-sig')); base = os.path.dirname(os.path.abspath(pedido))
    ret, ref = os.path.join(base, p['retrato']), os.path.join(base, p['referencia'])
    os.makedirs(saida, exist_ok=True); t = time.time()
    cmd = [sys.executable, os.path.join(LP, 'inference.py'), '-s', ret, '-d', ref, '-o', saida]
    if p.get('sem_recorte_referencia'): cmd.append('--no_flag_crop_driving_video')
    else: cmd.append('--flag_crop_driving_video')   # a referência é um vídeo de celular: recorta o rosto do dono antes
    # o que se mexe (dono 03/12 11:59: em gesto grande o rosto deforma): 'pose' = só a cabeça · 'eyes' · 'lip' · 'exp' · 'all'
    if p.get('regiao'): cmd += ['--animation_region', p['regiao']]
    # força da expressão (dono 03/12 12:22: o sorriso sai mais raso que no Flow): 1,0 = igual à referência
    if p.get('expressao'): cmd += ['--driving_multiplier', str(p['expressao'])]
    rc = subprocess.run(cmd, cwd=LP).returncode
    vids = [v for v in glob.glob(os.path.join(saida, '*.mp4')) if '_concat' not in v and os.path.basename(v) != 'gesto.mp4']
    r = {'saiu': rc, 'minutos': round((time.time() - t) / 60, 1)}
    if rc == 0 and vids:
        # o DETALHE do retrato aprovado volta sozinho em todo pedido (dono 03/12 12:17): o vídeo final é o gesto.mp4
        sys.path.insert(0, AQUI); import detalhe
        r['quadros'] = detalhe.roda(ret, vids[0], os.path.join(saida, 'gesto.mp4'))
        r['videos'] = ['gesto.mp4']; r['estado'] = 'pronto'
    else: r['videos'] = []; r['estado'] = 'falhou'
    r['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(r, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return r

if __name__ == '__main__':
    print(json.dumps(roda(sys.argv[1], sys.argv[2]), ensure_ascii=False))
