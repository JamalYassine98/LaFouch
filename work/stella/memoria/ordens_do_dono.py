"""☞ O DONO ENSINA DIRETO, com os dois-pontos: a ordem se cumpre na hora, e ele lê o que ficou guardado.

    “aprende: …” · “esquece: …”  → uma lição                 “resposta: pergunta = resposta” → uma resposta pronta        “fato: nome = valor” → um fato da loja
    “mudou: …”                   → o que se estudou daquele assunto cai, e volta ao estudo
    “lições paradas” · “o que você aprendeu” → a lista

Sem os dois-pontos é conversa ("esquece o trabalho por enquanto", "o que mudou hoje?")."""
import re
import casa, cadernos, fatos_da_loja, licoes
from intelecto import palavras

NOME = r'^\s*(?:argus[\s,:]+)?'
ORDEM = re.compile(NOME + r'(aprende|aprenda|esquece|esqueça|esqueca)\s*[:\-–]\s*(.+)$', re.I | re.S)
MUDOU = re.compile(NOME + r'mudou\s*[:\-–]\s*(.+)$', re.I | re.S)
FATO = re.compile(NOME + r'fato\s*[:\-–]\s*([^=]{2,60}?)\s*=\s*(.+)$', re.I | re.S)
RESPOSTA = re.compile(NOME + r'resposta\s*[:\-–]\s*([^=]{2,120}?)\s*=\s*(.+)$', re.I | re.S)
PARADAS = re.compile(NOME + r'(?:quais\s+)?(?:as\s+)?li[cç][oõ]es\s+paradas\b', re.I)
APRENDEU = re.compile(NOME + r'o\s+que\s+(?:voc[eê]|vc|tu|c[eê])\s+(?:j[aá]\s+)?aprendeu\b', re.I)
NAO_SEI = ('nao sei', 'ainda nao sei', 'nao sei ainda', '?', '')


def cumpre(robo, texto):
    """a fala é uma ordem de aprender? Cumpre → a resposta para o dono; None = não é"""
    t = texto or ''; mudou = MUDOU.match(t)
    if mudou and len(mudou.group(1).strip()) >= 3: return _mudou(mudou.group(1).strip()[:400])
    if PARADAS.match(t): return _as_paradas()
    if APRENDEU.match(t): return _o_que_aprendi(robo)
    resposta = RESPOSTA.match(t)
    if resposta: return _a_resposta(robo, *resposta.groups())
    fato = FATO.match(t)
    if fato: return _o_fato(*fato.groups())
    ordem = ORDEM.match(t)
    if not ordem or len(ordem.group(2).strip()) < 3: return None
    return (_aprende if ordem.group(1).lower().startswith('aprend') else _esquece)(robo, ordem.group(2).strip()[:400])


def _aprende(robo, o_que): licoes.ensina(robo, o_que, de='dono'); return 'Aprendi, senhor: %s' % o_que[:200]


def _esquece(robo, o_que):
    """a lição sai: a que tem o que ele disse, ou a maior parte das palavras (duas, no mínimo). Só as deste robô"""
    q = palavras(o_que); saiu = []
    def tira(L):
        fica = []; saiu.clear()
        for l in L:
            igual = l.get('robo') == robo and (o_que.lower() in l.get('texto', '').lower() or (q and len(q & palavras(l.get('texto'))) >= max(2, int(.6 * len(q)))))
            (saiu if igual else fica).append(l)
        return fica if saiu else None
    cadernos.muda(licoes.CADERNO, tira)
    return 'Esqueci, senhor: %s' % '; '.join(l['texto'][:120] for l in saiu)[:300] if saiu else 'Não achei essa lição, senhor. Diga com as palavras dela.'


def _a_resposta(robo, pergunta, resposta):
    l = licoes.ensina_resposta(robo, pergunta, resposta, de='dono')
    return 'Aprendi, senhor: a "%s" respondo "%s" — direto da memória, sem pensar.' % (l['perguntas'][-1][:80], l['resposta'][:160])


def _o_fato(nome, valor):
    """vale para todos os robôs. “ainda não sei” também se guarda: assim ninguém inventa"""
    v = valor.strip(); f, k = fatos_da_loja.guarda(nome, None if casa.sem_acento(v.lower()).strip(' .!') in NAO_SEI else v)
    if f['fatos'][k]['valor'] is None: return 'Anotado, senhor: "%s" eu ainda não sei (assunto "%s"). Não invento: digo que vou confirmar e passo para o senhor.' % (k, f['assunto'])
    return 'Anotado, senhor: %s = %s (assunto "%s"). Vale para todos os robôs a partir de agora.' % (k, f['fatos'][k]['valor'][:200], f['assunto'])


def _mudou(o_que):
    """todo assunto estudado cujo nome está inteiro na frase cai e volta ao estudo, de todos os robôs. O que o dono mesmo ensinou continua valendo, e ele fica sabendo"""
    import reaprende
    q = palavras(o_que); A = [a for a in reaprende.assuntos() if palavras(a) and palavras(a) <= q]
    if not A: return 'Não tenho nada estudado com esse nome, senhor. Os assuntos que estudei: %s.' % (', '.join(reaprende.assuntos()[:20]) or 'nenhum ainda')
    R = [(a, reaprende.mudou(a, o_que)) for a in A]
    n, v = sum(len(r['aposentadas']) for _, r in R), sum(len(r['voltam']) for _, r in R)
    suas = [l['texto'][:100] for _, r in R for l in r['do_dono']]
    return ('Anotado, senhor: mudou %s. Aposentei %d lição(ões) e %d item(ns) voltam ao estudo; o resto da memória fica como está.'
            % (', '.join('"%s"' % a for a in A), n, v)
            + (' O que o senhor mesmo me ensinou continua valendo: %s — diga "esquece: …" se também mudou.' % '; '.join(suas)[:300] if suas else ''))


def _as_paradas():
    licoes.guarda_usos(); P = licoes.paradas()
    if not P: return 'Nenhuma lição parada, senhor: todas as que estudei foram usadas nos últimos 60 dias (ou são novas).'
    return ('Senhor, %d lição(ões) que estudei e ninguém usou em 60 dias: %s. Não tirei nenhuma: diga "esquece: …" para a que não serve.'
            % (len(P), '; '.join('"%s"' % l['texto'][:90] for l in P[:8]) + (' … e mais %d' % (len(P) - 8) if len(P) > 8 else '')))[:900]


def _o_que_aprendi(robo):
    U = licoes.aprendidas(robo)
    if not U: return 'Por conta própria, ainda nada, senhor: eu guardo a resposta que o senhor diz que serviu.'
    return ('Aprendi por conta própria, senhor, %d resposta(s): %s. Se alguma estiver errada, é só reclamar logo depois dela que eu desfaço.'
            % (len(U), '; '.join('"%s" → "%s"' % (' / '.join(l.get('perguntas') or [])[:60], l['resposta'][:70]) for l in U[:8])))[:900]
