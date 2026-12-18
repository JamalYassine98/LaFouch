import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O JUIZ, PARTE DO INTELECTO (dono 17/12 21:47: "vamos com esse juiz, tira o lora" · 18/12: "esse juiz é parte do intelecto" · "eu sinto que o B
# é melhor" · 15:5x: "a dúvida e a certeza vão para dentro do juiz, o juiz é parte do intelecto"). O juiz é UMA camada pequena em cima do que o
# Intelecto maior pensa POR DENTRO: depois de ela escolher a ficha, ele olha o estado de dentro dela (maior.estado: o que o programa entrega
# da última palavra da resposta) e a CERTEZA com que ela escreveu o número (maior.forca) e dá UMA nota, de 0 a 1: "esta escolha está certa?".
# Nota abaixo da régua = DÚVIDA (maior.gaveta: a ficha não é usada, a frase sobe para quem pensa e a pergunta vai ao Estuda). É a única
# dúvida dela: até 18/12 a dúvida era a certeza sozinha abaixo de 0,5 (maior.DUVIDA, que saiu) — na prova guardada das 300 ela pegava 17 das
# 28 fichas forçadas e derrubava 4 certas; o juiz, 21 e 1 (work/esbocos/juiz-por-dentro/ESBOCO.md).
# AQUI É O USO: ler o que a escola entregou e dar a nota — contas simples, sem o torch (a conversa não o carrega para isto). Quem ENSINA o
# juiz é a escola (escola/juiz.py), com as lições; o que ele aprendeu mora no CÉREBRO do PC (casa.pc_cerebro('maior', 'juiz.json'): os pesos,
# a escala, a régua e de que Intelecto ele é). Sem o arquivo (a nuvem, o PC antes da 1ª entrega) ele não julga: nota() devolve None e a
# escolha dela vale como veio.
import os, json, math
_J = {}


def arquivo(): return os.environ.get('STELLA_CEREBRO_JUIZ') or casa.pc_cerebro('maior', 'juiz.json')


def entrada(estado, certeza):
    """O QUE O JUIZ OLHA, num lugar só (a escola ensina com isto e a conversa pergunta com isto): o estado de dentro dela + a certeza do número.
    None = falta um dos dois (a resposta veio sem as forças ou sem o estado): não há o que julgar."""
    if not estado or certeza is None: return None
    return [float(v) for v in estado] + [float(certeza)]


def entrega(pesos, vies, media, desvio, regua, **de_onde):
    """A ESCOLA ENTREGA O JUIZ AO CÉREBRO (escola/juiz.py, só o que passou na trava): os pesos e o viés da camada, a escala da entrada (a média e
    o desvio de cada número), a régua e de_onde (o Intelecto de que ele é, as notas da prova guardada, quando). Só a última versão vale: a nova
    é gravada ao lado e troca a anterior de uma vez. → o endereço."""
    a = arquivo(); os.makedirs(os.path.dirname(a), exist_ok=True); t = a + '.novo'
    json.dump(dict(de_onde, pesos=[float(v) for v in pesos], vies=float(vies), media=[float(v) for v in media], desvio=[float(v) for v in desvio], regua=float(regua)), open(t, 'w', encoding='utf-8'))
    os.replace(t, a); return a


def entregue():
    """o juiz que está no cérebro (relido só se o arquivo mudou), ou None: não há"""
    a = arquivo()
    try: mk = os.path.getmtime(a)
    except OSError: _J.clear(); return None
    if _J.get('marca') != mk:
        try: _J.update(marca=mk, juiz=json.load(open(a, encoding='utf-8')))
        except (OSError, ValueError): _J.clear(); return None
    return _J['juiz']


def nota(estado, certeza):
    """A NOTA DO JUIZ para a escolha dela → (a nota de 0 a 1, a régua: abaixo dela é dúvida) · None = ele não julga (não há juiz no cérebro,
    falta o estado ou a certeza, ou o estado não é do tamanho do Intelecto que ele estudou)."""
    j = entregue(); x = entrada(estado, certeza)
    if not j or not x or len(x) != len(j['pesos']): return None
    z = j['vies'] + sum(p * (v - m) / d for p, v, m, d in zip(j['pesos'], x, j['media'], j['desvio']))
    return 1 / (1 + math.exp(-max(-60.0, min(60.0, z)))), j['regua']
