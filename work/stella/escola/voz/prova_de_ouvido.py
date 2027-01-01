"""A PROVA DE OUVIDO: cada pergunta aparece na tela antes de ela ouvir, e a resposta, depois. A vez é dela do começo ao fim. No fim a prova fica com as outras, na escola do PC: o boletim e o
caderno leem dali. Aqui mora também a pasta do que a voz já aprendeu (materia/): daqui, le e guarda."""
import casa
import contextlib, json, os, time

LINGUAS = {'pt': 'português', 'es': 'espanhol'}


@contextlib.contextmanager
def prova(materia, n, nome, pedido, total):
    """n = o número da aula no caderno → quem conta: pergunta(a frase) e resposta(a frase, o certo, o que ela disse, {campo: certo?}, segundos). Caiu no meio: a tela fica sabendo, e a nota não é guardada"""
    import aula_ao_vivo
    cartao = next(f for f in sorted(os.listdir(casa.escola('voz', 'base', materia))) if f.startswith('%02d-' % n)); aula = json.load(open(casa.escola('voz', 'base', materia, cartao), encoding='utf-8'))['aula']
    with aula_ao_vivo.a_vez():
        vivo = aula_ao_vivo.Aula(materia, aula, total, faz='prova', mais={'nome': nome, 'aula': {'pedido': pedido}}); conta = Conta(vivo)
        try: yield conta
        finally: vivo.fim()
    d = casa.pc_escola('candidatos', 'estuda_voz', materia='voz'); os.makedirs(d, exist_ok=True); certas = sum(all(q['certo'].values()) for q in conta.L)
    json.dump({'materia': materia, 'aula': aula, 'arquivo': cartao, 'nome': nome, 'pedido': pedido, 'perguntas': len(conta.L), 'tudo_certo_%': round(100 * certas / max(1, len(conta.L)), 1), 'linhas': conta.L},
              open(os.path.join(d, 'aula-%s-%02d-%s.json' % (materia, n, time.strftime('%Y%m%d-%H%M%S'))), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%s: %d de %d' % (nome, certas, len(conta.L)), flush=True)


class Conta:
    """o que ela respondeu (L), contado na tela na hora"""
    def __init__(s, vivo): s.vivo, s.L = vivo, []
    def pergunta(s, frase): s.vivo.pergunta({'frase': frase})
    def resposta(s, frase, gabarito, disse, certo, seg=None): q = {'frase': frase, 'gabarito': gabarito, 'resposta': disse, 'certo': certo}; s.L.append(q); s.vivo.resposta(q, disse, all(certo.values()), seg)


# ── o que a voz já aprendeu, na escola do PC ────────────────────────────────────────────────────────

def daqui(*p): d = casa.pc_escola('materia', materia='voz'); os.makedirs(d, exist_ok=True); return os.path.join(d, *p)


def le(nome, padrao):
    try: return json.load(open(daqui(nome), encoding='utf-8'))
    except (OSError, ValueError): return padrao


def guarda(nome, v): a = daqui(nome); json.dump(v, open(a + '.novo', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(a + '.novo', a)
