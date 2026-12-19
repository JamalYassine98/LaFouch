# O QUE SAIU DE cerebro/intelecto/maior.py EM 19/12 (dono: "as capacidades do juiz têm que estar no intelecto mesmo, não trate ele como duas
# entidades, é apenas intelecto, junta sem medo"): a nota treinada à parte (a camada que a escola ensinava e que mandava na escolha dele).
# Guardado como estava; não é usado por nada. A escola dela: escola-duvida.py, nesta pasta.

# ── A DÚVIDA DELE: O INTELECTO É UM SÓ (dono 19/12: "o juiz e o intelecto são um só… A certeza, dúvida e julgamento provêm do intelecto" · a
# consciência: "a capacidade de duvidar do próprio fundamento, verificar os fatos primeiro antes do próprio achismo"). O que era uma peça à parte
# (cerebro/intelecto/juiz.py, 18/12: "o juiz") mora AQUI, com o nome do que é — a dúvida do próprio Intelecto: depois de escolher a ficha, ele
# olha o que pensou POR DENTRO (o estado de dentro na última palavra da resposta: le_estado) e a CERTEZA com que escreveu o número (forca) e
# tira UMA nota, de 0 a 1: "os fatos sustentam o que eu acho?". Abaixo da régua é DÚVIDA (gaveta: a ficha não é usada, a frase sobe). Contas
# simples, sem o torch. Quem o ENSINA a duvidar é a escola (escola/duvida.py); o que ele aprendeu mora no CÉREBRO do PC. O ARQUIVO de lá ainda se
# chama juiz.json (o que a escola entregou em 18/12): trocar o nome dele é mexer no PC do dono — só com a palavra dele. Sem o arquivo (a nuvem,
# o PC antes da 1ª entrega) não há nota: a escolha vale como veio.
import math
_DUVIDA = {}
LEITURAS = 'leituras.jsonl'   # ao lado dele, no cérebro do PC: o que ele pensou em cada leitura da conversa (duvida_lembra, abaixo)


def duvida_arquivo(): return os.environ.get('STELLA_CEREBRO_DUVIDA') or casa.pc_cerebro('maior', 'juiz.json')


def duvida_entrada(estado, certeza):
    """O QUE A DÚVIDA OLHA, num lugar só (a escola ensina com isto e a conversa pergunta com isto): o estado de dentro dela + a certeza do número.
    None = falta um dos dois (a resposta veio sem as forças ou sem o estado): não há o que julgar."""
    if not estado or certeza is None: return None
    return [float(v) for v in estado] + [float(certeza)]


def duvida_entrega(pesos, vies, media, desvio, regua, **de_onde):
    """A ESCOLA ENTREGA A DÚVIDA AO CÉREBRO (escola/duvida.py, só o que passou na trava): os pesos e o viés da camada, a escala da entrada (a média e
    o desvio de cada número), a régua e de_onde (o Intelecto de que ele é, as notas da prova guardada, quando). Só a última versão vale: a nova
    é gravada ao lado e troca a anterior de uma vez. → o endereço."""
    a = duvida_arquivo(); os.makedirs(os.path.dirname(a), exist_ok=True); t = a + '.novo'
    json.dump(dict(de_onde, pesos=[float(v) for v in pesos], vies=float(vies), media=[float(v) for v in media], desvio=[float(v) for v in desvio], regua=float(regua)), open(t, 'w', encoding='utf-8'))
    os.replace(t, a); return a


def duvida_entregue():
    """a dúvida que está no cérebro (relido só se o arquivo mudou), ou None: não há"""
    a = duvida_arquivo()
    try: mk = os.path.getmtime(a)
    except OSError: _DUVIDA.clear(); return None
    if _DUVIDA.get('marca') != mk:
        try: _DUVIDA.update(marca=mk, vale=json.load(open(a, encoding='utf-8')))
        except (OSError, ValueError): _DUVIDA.clear(); return None
    return _DUVIDA['vale']


def duvida_lembra(frase, candidatas, f, com_ficha):
    """CADA LEITURA GUARDA O QUE ELE PENSOU (dono 19/12, o Intelecto um só: "se eles virarem um só: o juiz aprende junto com o intelecto" — hoje são um só —
    aprender com o USO, sem a escola a cada mudança; parte 1): uma linha por leitura da conversa, no cérebro do PC — a frase, a mesa (os nomes
    das candidatas), a que ele escolheu, o "bate", a certeza e as alternativas que pesou, se a ficha do robô estava na mesa e o estado de
    dentro. SÓ GUARDA. A nota não vai junto (sai do estado e da certeza: nota, abaixo) e a VERDADE também não: ela chega depois e mora onde
    já mora (o caso da conversa: quem respondeu, a ficha, o veredito do dono; a aula que o motor dá na dúvida) — junta-se pela frase na hora
    de reajustar. Sem o cérebro do PC (a nuvem), ou sem o estado ou a certeza, não há o que guardar. Guardar nunca derruba a leitura."""
    try:
        d = os.path.dirname(duvida_arquivo()); c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; e = (f.get('_estado') or [None])[0]
        if not os.path.isdir(d) or not e or not c: return
        with open(os.path.join(d, LEITURAS), 'a', encoding='utf-8') as a:
            a.write(json.dumps({'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'frase': frase, 'candidatas': [x[0] for x in candidatas], 'escolheu': str(f.get('mais_proxima') or ''), 'bate': f.get('bate'),
                                'certeza': round(float(c[0]), 4), 'pesou': [[str(x), round(float(p), 4)] for x, p in c[1]], 'com_ficha': bool(com_ficha), 'estado': [round(float(v), 4) for v in e]}, ensure_ascii=False) + '\n')
    except Exception: pass


def duvida_nota(estado, certeza):
    """A NOTA DE DENTRO para a escolha dele → (a nota de 0 a 1, a régua: abaixo dela é dúvida) · None = ele não tem a nota (não há o arquivo no cérebro,
    falta o estado ou a certeza, ou o estado não é do tamanho do Intelecto que ele estudou)."""
    j = duvida_entregue(); x = duvida_entrada(estado, certeza)
    if not j or not x or len(x) != len(j['pesos']): return None
    z = j['vies'] + sum(p * (v - m) / d for p, v, m, d in zip(j['pesos'], x, j['media'], j['desvio']))
    return 1 / (1 + math.exp(-max(-60.0, min(60.0, z)))), j['regua']


