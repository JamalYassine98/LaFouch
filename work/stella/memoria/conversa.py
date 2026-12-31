import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# A MEMÓRIA DA STELLA (dono 07/12 04:45: "se lembre da Stella, o cérebro é dela, o Argus é só um pedaço"; 04:21: "é um Argus só").
# Cada conversa do dono com um robô fica AQUI, no cérebro da Stella — não no código do robô nem num lugar: o que o dono disse ao Argus
# na Reunião ele sabe no escritório, e o contrário. Uma linha por fala {em, robo, lugar, de, texto}. A GAVETA CONVERSAS (dono 14/12: "sim" — um
# caderno só): a fala do robô leva também O CASO daquele pedido (caso: {id, tela, acao, resultado, degrau, veredito, porque, estudar, juntou}) —
# até 14/12 o pedido e a resposta eram gravados DUAS vezes, aqui e em stellaAprendizado/casos. Quem lê os casos: aprende.casos(). MORA NA NUVEM (stellaMemoria/<robô>,
# guarda.py; dono 07/12 04:47); a máquina onde ela está guarda a cópia em <central>/memoria. A prova troca a PASTA por uma de mentira. Prova: work/stella/provas/prova_plantao.py (21) e prova_argus_obedece.py.
import json, os

PASTA = None


def _arq(robo):
    p = PASTA or casa.pc_central('memoria'); os.makedirs(p, exist_ok=True); return os.path.join(p, robo + '.jsonl')


def _todas(robo):   # a memória mora na NUVEM (guarda.py; dono 07/12 04:47) — o arquivo é a cópia desta máquina
    import guarda; return guarda.le('stellaMemoria', robo, _arq(robo))


def guarda_a_parte(robo):
    """O HISTÓRICO RECOMEÇA (dono 31/12 10:27: "Não é mais fácil limpar o histórico e dali em diante fica mais organizado?" — as respostas da Stella de antes de ela ser alguém voltavam à mesa dela como coisa que ela
    tinha dito, e ela as repetia): o caderno inteiro é copiado ao lado (backup-<robô>-<a hora>.jsonl, só nesta máquina) e fica vazio. Nada se apaga. Até aqui o caderno vazio renascia das conversas de antes de
    07/12 (conversa/<robô>/sala.jsonl…): essa mudança foi feita uma vez, há semanas, e a volta dela saiu daqui. → (quantas linhas tinha, a cópia)"""
    import guarda, time; L = _todas(robo); c = os.path.join(os.path.dirname(_arq(robo)), 'backup-%s-%s.jsonl' % (robo, time.strftime('%Y-%m-%d-%H%M%S')))
    open(c, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in L)
    guarda.muda('stellaMemoria', robo, _arq(robo), lambda X: [] if X else None); return len(L), c


def lembra(robo, lugar, em, texto, fala, caso=None):
    """a fala do dono e a do robô naquele momento (em). Lembrar de novo o MESMO momento troca as duas linhas — o caso que já estava fica
    (o atendimento lembra quando o caso fica pronto e, no fim, com tudo o que ele disse). texto None = o robô falou sem o dono ter perguntado (ponte_stella.chama)."""
    import guarda
    with guarda._TRAVA:
        L = _todas(robo); mesmo = lambda x: x.get('em') == em and x.get('lugar') == lugar
        antes = next((x.get('caso') for x in L if mesmo(x) and x.get('de') == robo and x.get('caso')), None)
        eu = {'em': em, 'robo': robo, 'lugar': lugar, 'de': 'dono', 'texto': texto}
        if casa.fuso(): eu['fuso'] = casa.fuso()   # onde o dono estava quando falou (o fuso do celular dele: casa.fuso)
        ele = {'em': em, 'robo': robo, 'lugar': lugar, 'de': robo, 'texto': fala or ''}
        if caso or antes: ele['caso'] = dict(antes or {}, **(caso or {}))
        guarda.grava('stellaMemoria', robo, _arq(robo), [x for x in L if not mesmo(x)] + ([eu] if texto is not None else []) + ([ele] if fala or ele.get('caso') else []))


def dita(robo, ate, de):
    """A FALA COMO FOI DITA, achada pela hora: a mais nova de <de> ('dono' ou o robô) no caderno deste robô, até aquela hora → a linha guardada, ou None.
    Um lugar só: a fala que o dono marca no app para responder e a que a linha de uma ficha aponta (bibliotecaria.fio e do_historico)."""
    return max((x for x in _todas(robo) if x.get('de') == de and (x.get('texto') or '').strip() and str(x.get('em'))[:23] <= str(ate)[:23]), key=lambda x: str(x['em']), default=None)


def casos(robo):
    """os CASOS do robô, na ordem: o caso de cada fala dele, com o pedido (a fala do dono no mesmo momento) e a resposta (o que ele disse)."""
    L = _todas(robo); out = []
    for i, x in enumerate(L):
        if x.get('de') != robo or not isinstance(x.get('caso'), dict): continue
        dono = next((y for y in reversed(L[:i]) if y.get('em') == x.get('em') and y.get('de') == 'dono'), {})
        out.append(dict(x['caso'], robo=robo, em=x.get('em'), lugar=x.get('lugar'), pedido=dono.get('texto', ''), resposta=x.get('texto', '')))
    return out


def julgou(robo, id_, veredito, porque):
    """o veredito do dono vai ao caso dele (pelo id), dentro da fala do robô."""
    import guarda
    with guarda._TRAVA:
        L = _todas(robo)
        for x in L:
            if x.get('de') == robo and (x.get('caso') or {}).get('id') == id_:
                x['caso'] = dict(x['caso'], veredito=veredito, porque=porque); guarda.grava('stellaMemoria', robo, _arq(robo), L); return True
    return False


def fuso():
    """O ÚLTIMO FUSO DO DONO (dono 12/12 10:09): o da fala mais nova dele com fuso, entre os robôs que conversam (casa.CONVERSAM) — e esta
    máquina passa a falar nele (casa.fuso). O corpo chama ao nascer: o que ele mostra antes da 1ª conversa já sai na hora do dono."""
    em, z = '', ''
    for robo in casa.CONVERSAM:
        try: L = _todas(robo)
        except Exception: continue
        for x in reversed(L):
            if x.get('de') == 'dono' and x.get('fuso'):
                if x.get('em', '') > em: em, z = x.get('em', ''), x['fuso']
                break
    return casa.fuso(z)
