# A MEDIDA DA VISÃO (até 29/12 11:41 chamada de "os olhos": olhos são os do Argus) (dono 29/12 08:05–08:09: "o próximo upgrade dela: olhos para ver o navegador, assim ela entende bem" · "quero tentar a opção 1" · "Aprovado" o arquivo dos olhos). Só MEDE, sem tocar no Intelecto da conversa:
# liga o MESMO modelo dela noutra porta, fora da placa, com o arquivo da visão (mmproj) junto; tira uma foto de uma página pelo navegador da pesquisa; mostra a foto e pergunta o que ele vê. Diz: ligou? entendeu? quanto tempo? quanto de placa?
import sys, os, time, json, base64, subprocess, urllib.request, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.central(), casa.kit()]
from intelecto import maior; from fonte import pesquisa
PORTA = maior.PORTA + 4; VISAO = 'mmproj-gemma-4-E4B-it-Q8_0.gguf'
JUNTO = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto'); os.makedirs(JUNTO, exist_ok=True); SAIDA = os.path.join(JUNTO, 'mede-visao.txt'); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
PAGINAS = (('compras', 'https://www.comprasparaguai.com.br/busca/?q=celular'), ('receita', 'https://www.tudogostoso.com.br/'))
PERGUNTAS = ('Esta é a foto de uma página aberta no navegador. De que site é, e o que aparece nela? Responda em português, em poucas linhas.', 'Liste os produtos (ou os itens) que você VÊ nesta foto, com o preço de cada um quando ele aparece. Só o que está na foto: o que não der para ler, diga que não deu.')

if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    fotos = []
    with sync_playwright() as pw:
        b, pg = pesquisa._abre(pw)
        for nome, u in PAGINAS:
            try: pg.goto(u, wait_until='domcontentloaded', timeout=20000); pg.wait_for_timeout(2500); arq = os.path.join(JUNTO, 'visao-%s.png' % nome); pg.screenshot(path=arq); fotos.append((nome, arq)); diz('foto de %s: %d bytes' % (u, os.path.getsize(arq)))
            except Exception as e: diz('não fotografei %s: %s' % (u, str(e)[:120]))
        b.close()
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', maior.GERADOR[0], materia='intelecto')
    win = lambda p: subprocess.run(['wslpath', '-w', p], capture_output=True, text=True).stdout.strip() or p
    antes = maior.placa(); reg = open(os.path.join(pasta, 'llama-server-%d.log' % PORTA), 'w', encoding='utf-8'); t0 = time.time()
    srv = subprocess.Popen([exe, '-m', win(os.path.join(pasta, maior.GERADOR[1])), '--mmproj', win(os.path.join(pasta, VISAO)), '-ngl', '0', '-c', '8192', '-np', '1', '--host', '127.0.0.1', '--port', str(PORTA), '--no-webui', '--reasoning', 'off'], stdout=reg, stderr=subprocess.STDOUT)
    try:
        while not maior.vivo(PORTA):
            if srv.poll() is not None or time.time() - t0 > 240: raise RuntimeError('o Intelecto com a visão NÃO LIGOU (ver llama-server-%d.log)' % PORTA)
            time.sleep(2)
        diz('LIGOU com a visão em %.0f s · a placa: %s MiB antes → %s MiB com ele (o modelo fora da placa; só a visão nela)' % (time.time() - t0, antes, maior.placa()))
        for nome, arq in fotos:
            img = 'data:image/png;base64,' + base64.b64encode(open(arq, 'rb').read()).decode()
            for p in PERGUNTAS:
                t = time.time()
                try:
                    q = urllib.request.Request('http://127.0.0.1:%d/v1/chat/completions' % PORTA, data=json.dumps({'messages': [{'role': 'user', 'content': [{'type': 'image_url', 'image_url': {'url': img}}, {'type': 'text', 'text': p}]}], 'max_tokens': 350, 'temperature': 0}).encode(), headers={'content-type': 'application/json'})
                    r = json.loads(urllib.request.urlopen(q, timeout=600).read()); u = r.get('usage') or {}
                    diz('\n=== %s · %s\n%s\n(%.0f s · leu %s pedaços, escreveu %s · a placa: %s MiB)' % (nome, p[:60], r['choices'][0]['message']['content'].strip(), time.time() - t, u.get('prompt_tokens'), u.get('completion_tokens'), maior.placa()))
                except Exception as e: diz('\n=== %s · ERRO: %s' % (nome, str(e)[:300]))
    except Exception as e: diz(str(e)[:300])
    finally:
        srv.terminate(); reg.close()
        try:
            import estuda
            for w in estuda._pids_windows('llama-server.exe*--port %d' % PORTA): subprocess.run(['taskkill.exe', '/PID', str(w), '/T', '/F'], capture_output=True)
        except Exception: pass
        time.sleep(3); diz('\ndesligado · a placa: %s MiB' % maior.placa())
