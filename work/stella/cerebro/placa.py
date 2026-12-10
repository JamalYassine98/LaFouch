# A VEZ DA PLACA (dono 10/12 17:13, "Sim"): a placa do PC tem 8 GB; o motor de voz quente + os programas do dono usam 4,2 GB e o motor
# de pensar do PC (Ollama, qwen3-vl:8b) quer 5,4 GB e fica 5 min na placa depois de cada resposta — juntos não cabem (medido 17:11,
# estudo-placa-disputa-1: sobrava 0,1 GB). Numa conversa um vem logo depois do outro: a voz chegava com a placa cheia (a fala de 148 s,
# a travada das 16:19, o degrau PC "doente" desde 15:41). A regra, num lugar só:
#   a VOZ vai gerar  → anota "a placa está com a voz" e manda o motor de pensar SAIR da placa (ele volta em ~5 s quando for pensar);
#   o PENSAR do PC   → se a placa está com a voz, espera ela terminar (até o prazo da pergunta); não deu = pula SEM contar como falha
#                      (o Groq, que não usa a placa, responde sem esperar).
# Quem chama: central/plantao.py (faz_voz: voz_entra / voz_sai) e cerebro/escada.py (o degrau do PC: espera_a_voz).
import os, json, time, urllib.request
import casa


def _arq(): return casa.pc_central('placa.json')


def com_a_voz(agora=None):
    """a placa está com a voz AGORA? (a anotação vale até o teto dela: uma voz que travou não segura o pensar para sempre)"""
    try: d = json.load(open(_arq(), encoding='utf-8'))
    except Exception: return False
    return (agora or time.time()) - d.get('desde', 0) < d.get('teto', 180)


def solta_pensar():
    """manda sair da placa todo modelo que o Ollama deste PC tem carregado (keep_alive 0). Volta os nomes; Ollama desligado = nada a soltar."""
    import escada
    saiu = []
    for d in escada.cfg()['degraus']:
        if d.get('tipo') != 'ollama': continue
        try:
            for m in json.load(urllib.request.urlopen(d['url'] + '/api/ps', timeout=5)).get('models', []):
                r = urllib.request.Request(d['url'] + '/api/generate', data=json.dumps({'model': m['name'], 'keep_alive': 0}).encode(), headers={'Content-Type': 'application/json'})
                urllib.request.urlopen(r, timeout=30).read(); saiu.append(m['name'])
        except Exception: pass
    return saiu


def voz_entra(teto=180):
    """a voz vai usar a placa: anota (com o teto deste pedido) e tira o motor de pensar de lá. Volta quem saiu."""
    try:
        a = _arq(); json.dump({'quem': 'voz', 'desde': time.time(), 'teto': teto}, open(a + '.tmp', 'w', encoding='utf-8')); os.replace(a + '.tmp', a)
    except Exception: pass
    return solta_pensar()


def voz_sai():
    try: os.remove(_arq())
    except Exception: pass


def espera_a_voz(prazo, passo=0.5):
    """o pensar do PC espera a voz sair da placa, até `prazo` segundos. True = a placa está livre."""
    t = time.time()
    while com_a_voz():
        if time.time() - t >= prazo: return False
        time.sleep(passo)
    return True
