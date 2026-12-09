import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O CADERNO DA STELLA · o livro dos vereditos (C2 do cérebro, aprovado pelo dono 05/12 14:59). Um cérebro só, uma página por robô.
# Cada lição: o que o robô achou (a linha), o que a Stella disse e o que o DONO disse — verdadeira (é defeito de verdade), falsa (não
# é defeito: ninguém nota ou foi aprovado assim) ou não sei — com a frase dele. Antes de olhar de novo, a Stella recebe as lições
# parecidas como EXEMPLOS: aprende sem treinar modelo nenhum. O PLACAR mede quantas vezes ela concordou com o dono.
# Princípio do dono (14:33): a lição confirmada vira REGRA do robô com o tempo — o robô erra menos e depende menos da IA.
# O caderno mora no projeto (vale no PC e na nuvem, com o histórico); as fotos das lições ficam junto, pequenas.
# Prova: work/stella/provas/prova_cerebro.py
import os, json, time, re, shutil

DONO = ('verdadeira', 'falsa', 'nao_sei')
CASA_DA_STELLA = {'defeito': 'verdadeira', 'igual': 'falsa'}   # o que a Stella disse ↔ o veredito do dono que concorda


RAIZ = casa.cerebro('caderno')   # a prova troca por uma pasta de mentira (nunca escreve no caderno de verdade)
def pasta(*m): return os.path.join(RAIZ, *m)
def pagina(robo): return pasta('%s.jsonl' % robo)


def base(robo, pergunta='', teto=None):
    """O que a Stella passa ao robô (dono 06/12 18:39: um caderno só, o dela): a parte GERAL da BASE.md + a seção com o nome dele +
    (dono 18:43: "uma grande quantidade de conhecimento, para ele não ficar zerado") o que o MAPA APROVADO diz sobre o assunto da
    pergunta — o mapa é a fonte (docs/APP-MAPA.md, regra 2): nada copiado para cá, nada inventado. Relida a cada chamada.
    teto (B3: o caderno vem CURTO): cabe o que mais importa para ESTA pergunta — primeiro as lições que têm a ver com ela, depois quem
    o robô é (a seção dele), o mapa e o de sempre de todos — em blocos inteiros (antes cortava o texto pronto no meio e as lições da pergunta, que vêm no fim, sumiam:
    prova_vigia_entra "lição nova vale na próxima resposta")."""
    try: t = open(pasta('BASE.md'), encoding='utf-8').read()
    except OSError: t = ''
    partes = re.split(r'(?m)^## +', t); sec = {p.split('\n', 1)[0].strip().lower(): p.split('\n', 1)[1] if '\n' in p else '' for p in partes[1:]}
    (fg, pg), (fr, pr) = _blocos(sec.get('geral', ''), pergunta), _blocos(sec.get(robo, ''), pergunta)
    fixo, perto = fg + fr, pg + pr
    m = do_mapa(pergunta); mapa = ['\nO QUE O DONO APROVOU SOBRE ISSO (o mapa):\n' + m] if m else []
    if teto:   # escolhe pela importância, mostra na ordem de sempre
        cabe, n = set(), 0
        for b in perto + fr + mapa + fg:   # a lição da pergunta → quem o robô é → o mapa → o de sempre de todos
            if n + len(b) + 1 <= teto: cabe.add(b); n += len(b) + 1
        fixo, perto, mapa = [b for b in fixo if b in cabe], [b for b in perto if b in cabe], [b for b in mapa if b in cabe]
    return ('\n'.join(fixo + perto).strip() + ('\n' + mapa[0] if mapa else '')).strip()


def _blocos(secao, pergunta, n=5):
    """(o de sempre: o texto antes do 1º "###" e os "### Sempre: …", [as n lições mais perto da pergunta])"""
    blocos = re.split(r'(?m)^(?=### )', secao); topo = blocos[0].strip() if blocos and not blocos[0].startswith('### ') else ''
    lic = [b.strip() for b in blocos if b.startswith('### ')]
    sempre = [b for b in lic if b.lower().startswith('### sempre')]
    q = _palavras(pergunta)
    def nota(b): t = b.split('\n', 1)[0]; return 2 * len(q & _palavras(t)) + len(q & _palavras(b))
    outras = [b for b in sorted((b for b in lic if b not in sempre), key=nota, reverse=True)[:n] if nota(b) > 0]
    return [x for x in [topo] + sempre if x], outras


def _escolhe(secao, pergunta, n=5):
    """MUITO conhecimento sem afogar o cérebro pequeno (dono 06/12 20:47): da seção vai SEMPRE o texto antes do 1º "###" e os blocos
    "### Sempre: …"; das LIÇÕES (os outros "###") vão só as n que mais têm a ver com a mensagem (palavras em comum; o título vale o
    dobro). Mensagem sem palavra em comum com nenhuma lição = nenhuma lição (só o sempre)."""
    f, p = _blocos(secao, pergunta, n); return '\n'.join(f + p).strip()


_PARADA = set('a o e de do da dos das que em no na um uma para com por se é não me te eu você ele ela isso esse essa tela'.split())
def _palavras(t): return {w for w in re.findall(r'[a-zà-ú0-9]+', (t or '').lower()) if len(w) > 2 and w not in _PARADA}
def do_mapa(pergunta, n=4, teto=2400):
    """as n linhas do mapa aprovado que mais têm a ver com a pergunta (palavras em comum; a 1ª coluna — o nome da tela — vale o dobro)"""
    q = _palavras(pergunta)
    if not q: return ''
    try: linhas = [l for l in open(os.path.join(casa.raiz(), 'docs', 'APP-MAPA.md'), encoding='utf-8') if l.startswith('| ') and not l.startswith('| ---')]
    except (OSError, RuntimeError): return ''
    def nota(l):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        return 2 * len(q & _palavras(c[0] if c else '')) + len(q & _palavras(l))
    melhores = [l for l in sorted(linhas, key=nota, reverse=True)[:n] if nota(l) > 0]
    limpa = lambda l: re.sub(r'`[^`]*`|\*\*|\s+', ' ', l).strip(' |')[:600]
    return '\n'.join('- ' + limpa(l) for l in melhores)[:teto]


def licoes(robo):
    try: return [json.loads(l) for l in open(pagina(robo), encoding='utf-8') if l.strip()]
    except FileNotFoundError: return []


def anota(robo, linha, dono, frase, stella=None, foto=None, assunto=''):
    """grava UMA lição: a linha que o robô achou, o veredito do dono (verdadeira | falsa | nao_sei) e a frase dele; o que a Stella
    disse ({veredito, certeza, motivo, degrau}) e a foto, se houver. Volta a lição gravada."""
    if robo not in casa.robos(): raise ValueError('robô desconhecido: %s' % robo)
    if dono not in DONO: raise ValueError('veredito do dono: verdadeira, falsa ou nao_sei (não %r)' % dono)
    os.makedirs(pasta('fotos'), exist_ok=True)
    n = len(licoes(robo)) + 1; lid = '%s-%04d' % (robo, n)
    f = None
    if foto and os.path.exists(foto):
        f = os.path.join('fotos', lid + os.path.splitext(foto)[1].lower()); shutil.copy(foto, pasta(f))
    L = {'id': lid, 'em': time.strftime('%Y-%m-%d %H:%M'), 'robo': robo, 'assunto': assunto, 'linha': linha, 'foto': f,
         'stella': stella or None, 'dono': dono, 'frase': frase}
    with open(pagina(robo), 'a', encoding='utf-8') as a: a.write(json.dumps(L, ensure_ascii=False) + '\n')
    return L


def _palavras(t): return {w for w in re.findall(r'[\wáéíóúâêôãõç]+', (t or '').lower()) if len(w) > 2}


def exemplos(robo, linha, k=3):
    """as k lições mais parecidas com esta linha (palavras em comum), só as que o dono julgou (verdadeira ou falsa)."""
    p = _palavras(linha)
    cand = [(len(p & _palavras(L['linha'] + ' ' + L.get('assunto', ''))), L) for L in licoes(robo) if L['dono'] in ('verdadeira', 'falsa')]
    return [L for s, L in sorted(cand, key=lambda x: -x[0]) if s > 0][:k]


def texto_exemplos(robo, linhas):
    """o bloco que vai antes da pergunta: 'da última vez, numa diferença parecida, o dono disse…'. Vazio quando não há lição."""
    vistos, out = set(), []
    for l in linhas:
        for L in exemplos(robo, l):
            if L['id'] in vistos: continue
            vistos.add(L['id'])
            out.append('"%s" → o dono disse %s: %s' % (L['linha'], 'DEFEITO DE VERDADE' if L['dono'] == 'verdadeira' else 'NÃO É DEFEITO', L['frase']))
    if not out: return ''
    return ('Lições do caderno (casos parecidos que o dono já julgou — siga o critério dele): ' + ' | '.join(out[:6]) + '. ')


def placar(robo):
    """quantas vezes a Stella concordou com o dono (só onde os dois deram veredito): {'julgadas', 'concordou', 'pct', 'erros'}."""
    j = [L for L in licoes(robo) if L['dono'] in ('verdadeira', 'falsa') and (L.get('stella') or {}).get('veredito') in CASA_DA_STELLA]
    c = [L for L in j if CASA_DA_STELLA[L['stella']['veredito']] == L['dono']]
    return {'julgadas': len(j), 'concordou': len(c), 'pct': round(100 * len(c) / len(j)) if j else None,
            'erros': [L['id'] for L in j if L not in c]}


if __name__ == '__main__':   # python3 caderno.py placar argus  ·  python3 caderno.py anota argus "linha" falsa "frase" [foto]
    if sys.argv[1:2] == ['placar']: print(json.dumps(placar(sys.argv[2]), ensure_ascii=False))
    elif sys.argv[1:2] == ['anota']:
        a = sys.argv[2:]; print(json.dumps(anota(a[0], a[1], a[2], a[3], foto=a[4] if len(a) > 4 else None), ensure_ascii=False))
    else: sys.exit(__doc__ or 'uso: caderno.py placar <robo> | anota <robo> "linha" verdadeira|falsa|nao_sei "frase" [foto]')
