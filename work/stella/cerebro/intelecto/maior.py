import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO MAIOR, A FERRAMENTA (dono 16/12 19:15–19:20: "instalar o intelecto maior no lugar do intelecto menor… instala todo ele"; plano:
# work/esbocos/intelecto-maior-no-cerebro/PLANO.md, parte 1). O maior é um modelo que LÊ E INTERPRETA (o gerador pequeno) rodando na placa
# do PC pelo llama-server. O LIGAR E O USAR MORAM AQUI, UMA VEZ — o cérebro e a escola usam o MESMO servidor: quem chega e já acha um
# ligado na porta USA esse e não o desliga; quem não acha liga um e, ao sair, desliga o que ligou (a aula sozinha, como sempre foi).
# (Até 16/12 isto era o _gerador_ligado da escola, escola/treina.py: ligava e desligava um servidor a cada aula.)
import os, json, time, contextlib, subprocess, urllib.request, urllib.error

GERADOR = ('gemma-4-e4b', 'gemma-4-E4B_q4_0-it.gguf')   # o modelo: a pasta dele na escola do PC (candidatos\) e o arquivo (o oficial da Google, Apache 2.0)
PORTA = 8137


def placa():
    """a memória da placa em uso agora (MiB), ou '?'"""
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: return '?'


def _pede(porta, caminho, corpo=None, prazo=120):
    r = urllib.request.Request('http://127.0.0.1:%d%s' % (porta, caminho), data=json.dumps(corpo).encode() if corpo else None, headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=prazo).read())


def vivo(porta=PORTA, prazo=5):
    """há um maior ligado e pronto nesta porta?"""
    try: return _pede(porta, '/health', prazo=prazo).get('status') == 'ok'
    except Exception: return False


def usa(porta=PORTA):
    """anota(sistema, frase, forma, teto) → (o formulário preenchido, os segundos, os pedaços escritos, os tempos do servidor), no maior desta porta.
    A ESCRITA É TRAVADA NO FORMULÁRIO DESDE O 1º PEDAÇO (o texto montado pelo molde do próprio modelo + /completion com o formulário): não sobra
    lugar para ele raciocinar por escrito antes de anotar — a medida de 15/12 pelo chat veio vazia em 22 de 50 (ele gastava o limite pensando).
    Se esse caminho não existir nesta versão do programa, vai pelo chat e o que ele pensou fica anotado ('pensou')."""
    def anota(sistema, frase, forma, teto=120):
        t0 = time.time(); M = [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': frase}]; mais = {}
        try:
            r = _pede(porta, '/completion', {'prompt': _pede(porta, '/apply-template', {'messages': M})['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': teto, 'cache_prompt': True})
            txt, n = r.get('content') or '', r.get('tokens_predicted')
        except (urllib.error.URLError, KeyError, ValueError) as e:
            r = _pede(porta, '/v1/chat/completions', {'messages': M, 'temperature': 0, 'max_tokens': teto, 'cache_prompt': True, 'response_format': {'type': 'json_schema', 'schema': forma},
                                                      'chat_template_kwargs': {'enable_thinking': False}})
            m = r['choices'][0]['message']; txt, n = m.get('content') or '', (r.get('usage') or {}).get('completion_tokens'); mais = {'pelo_chat': '%s: %s' % (type(e).__name__, e)}
            if m.get('reasoning_content'): mais['pensou'] = str(m['reasoning_content'])[:3000]
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {'ilegivel': txt[:200]}
        return dict(f, **mais), round(time.time() - t0, 3), n, r.get('timings') or {}
    return anota


def liga(porta=PORTA, camadas=99):
    """LIGA o llama-server com o arquivo do modelo e devolve (o processo, o registro dele) sem esperar carregar (quem liga espera com vivo()).
    camadas = quantas camadas do modelo vão à PLACA (99 = todas; menos = o resto fica na memória e no processador, mais devagar; 0 = nada
    na placa). O programa é do Windows: chamado do Ubuntu do PC (o plantão), o caminho do modelo vai no jeito do Windows."""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto')
    modelo = os.path.join(pasta, GERADOR[1])
    if os.name != 'nt': modelo = subprocess.run(['wslpath', '-w', modelo], capture_output=True, text=True).stdout.strip() or modelo
    saida = open(os.path.join(pasta, 'llama-server.log'), 'w', encoding='utf-8')
    return subprocess.Popen([exe, '-m', modelo, '-ngl', str(camadas), '-c', '24576', '--host', '127.0.0.1', '--port', str(porta), '--no-webui', '--reasoning', 'off'],
                            stdout=saida, stderr=subprocess.STDOUT), saida


@contextlib.contextmanager
def ligado(log=print, porta=PORTA, camadas=99):
    """O MAIOR PARA UM TRABALHO (a aula, a medida): entrega o anota de usa(). Usa o servidor que já está ligado nesta porta e deixa como achou;
    sem ele, liga um (liga), espera carregar e, ao sair, desliga o que ligou. `camadas` só vale para quem liga: não muda um já ligado."""
    if vivo(porta):
        log('o maior já estava ligado na porta %d: uso o mesmo · a placa: %s MiB' % (porta, placa())); yield usa(porta); return
    antes = placa(); srv, saida = liga(porta, camadas)
    try:
        fim = time.time() + 240
        while not vivo(porta):   # o modelo carregando na placa
            if srv.poll() is not None or time.time() > fim: raise RuntimeError('o llama-server não ligou (ver %s)' % saida.name)
            time.sleep(2)
        log('o maior ligou · a placa: %s MiB antes → %s MiB com ele' % (antes, placa()))
        yield usa(porta)
    finally:
        srv.terminate()
        try: srv.wait(20)
        except Exception: srv.kill()
        saida.close()
