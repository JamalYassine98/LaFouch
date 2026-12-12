import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# (f) A MEMÓRIA EM CAMADAS QUE NUNCA PERDE (dono 08/12: "o resumo precisa ser MUITO bem elaborado, para não esquecer partes essenciais — vocês
# farão parte da memória e as Fênix precisam dos detalhes do projeto"). Com (h) as sessões são parte do cérebro e (i) as regiões da memória.
#   1 · O BRUTO fica INTEIRO para sempre: a lista viva (docs/FALTA-APROVAR-15-11.md), a memória do projeto, as atas, os casos, os commits.
#   2 · OS RESUMOS EM CAMADAS: o DIA (camadas/dia-AAAA-MM-DD.md: cada linha com o LINK para a linha do bruto de onde veio — sem link, não
#       entra) → o ASSUNTO e o "ONDE ESTAMOS" (o caderno da Stella). O índice da memória busca em todos.
#   3 · A PROVA DA MEMÓRIA (prova_memoria.json): as decisões do dono que todo "onde estamos" tem de guardar; um resumo novo só entra se
#       guardar TODOS os fatos que o anterior guardava (como a lição que não pode piorar a prova).
#   4 · A Fênix lê o "onde estamos" e BUSCA o detalhe no bruto (indice.py busca) quando precisa.
# Prova: work/stella/provas/prova_camadas.py
import os, re, json
LISTA = 'docs/FALTA-APROVAR-15-11.md'
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'camadas')


def bruto_do_dia(data, arq=LISTA):
    """as linhas do bruto de um dia ('08/12/2026' ou '08/12'): [(número da linha, texto)]."""
    d = data if data.count('/') == 2 else data + '/2026'; curto = d[:5]
    out = []
    for i, l in enumerate(open(os.path.join(casa.raiz(), arq), encoding='utf-8'), 1):
        if re.match(r'^- (%s|%s)\b' % (re.escape(d), re.escape(curto)), l) or re.match(r'^- \d{2}[–-]%s' % re.escape(curto), l): out.append((i, l.rstrip()))
    return out


RESUME = ('Resuma as decisões do dono deste dia em tópicos curtos, SEM perder nenhuma decisão, aprovação, recusa, número, data ou nome. '
          'Cada tópico TERMINA com a linha do bruto de onde veio, assim: (L1234). Não junte assuntos diferentes num tópico. As linhas:\n%s\n'
          'Responda SÓ com JSON: {"topicos": ["… (L1234)", "…"]}')


def resume_dia(data, pensa, arq=LISTA):
    """o resumo do DIA, com link para o bruto em cada linha. Volta (o texto do arquivo, as linhas do bruto que FICARAM SEM resumo)."""
    B = bruto_do_dia(data, arq)
    if not B: return None, []
    r = pensa(RESUME % '\n'.join('L%d: %s' % (i, t[:900]) for i, t in B))
    T = [t for t in ((r or {}).get('topicos') or []) if isinstance(t, str)]
    validos = {i for i, _ in B}; ok, cobertas = [], set()
    for t in T:
        refs = {int(x) for x in re.findall(r'\(L(\d+)\)', t)}
        if refs and refs <= validos: ok.append(t); cobertas |= refs   # sem link (ou link para linha que não é do dia) = não entra
    faltam = [i for i in validos if i not in cobertas]
    for i in sorted(faltam):   # NUNCA perde: a linha que o resumo esqueceu entra inteira (curta), com o link
        ok.append('%s (L%d)' % (dict(B)[i][2:300], i))
    texto = '# O DIA %s — resumo com link para o bruto (%s)\n' % (data, arq) + '\n'.join('- ' + t for t in ok) + '\n'
    return texto, faltam


def grava_dia(data, texto):
    os.makedirs(PASTA, exist_ok=True)
    d = data if data.count('/') == 2 else data + '/2026'; dd, mm, aa = d.split('/')
    p = os.path.join(PASTA, 'dia-%s-%s-%s.md' % (aa, mm, dd)); open(p, 'w', encoding='utf-8').write(texto); return p


def prova(texto, fatos=None):
    """quais fatos da prova da memória o texto GUARDA: {id: True/False}."""
    F = fatos or json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prova_memoria.json'), encoding='utf-8'))['fatos']
    return {f['id']: all(re.search(p, texto or '', re.I) for p in f['deve']) for f in F}


def aceita(novo, antigo, fatos=None):
    """o resumo NOVO só entra se guardar todos os fatos que o ANTIGO guardava. Volta (aceita?, os fatos que ele perderia)."""
    a, n = prova(antigo, fatos), prova(novo, fatos)
    perdeu = [k for k, v in a.items() if v and not n.get(k)]
    return not perdeu, perdeu


# (h) AS SESSÕES SÃO PARTE DA MEMÓRIA: antes de uma Fênix renascer (ou de reescrever o "onde estamos"), a sessão confere o que escreveu:
#   python3 work/stella/memoria/camadas.py prova work/stella/CADERNO.md work/esbocos/FENIX-<SESSÃO>.md   → os fatos que FALTAM (nenhum = ok)
# e a lição que a sessão aprendeu (um conserto, uma causa, uma receita) entra no cérebro como as dos robôs, na ÁREA dela:
#   python3 work/stella/memoria/camadas.py licao <área: app|site|nuvem|pc|esboco|argus|…> "<a lição>" "<a fonte: arquivo, commit, linha>"
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['prova']:
        t = ''.join(open(os.path.join(casa.raiz(), f), encoding='utf-8').read() for f in a[1:])
        falta = [k for k, v in prova(t).items() if not v]
        print('a memória guarda todos os fatos da prova' if not falta else 'FALTAM: ' + ', '.join(falta)); sys.exit(1 if falta else 0)
    if a[:1] == ['licao'] and len(a) >= 4:
        import time
        sys.path.insert(0, casa.memoria()); import aprende
        aprende._grava('licoes.jsonl', aprende._le('licoes.jsonl') + [{'robo': a[1], 'texto': a[2][:300], 'fonte': a[3][:300], 'de': 'sessão',
                       'estado': 'pendente', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}])
        print('lição guardada (pendente até a prova da área ou o dono): %s' % a[2][:120]); sys.exit(0)
    print(__doc__ or 'uso: camadas.py prova <arquivos…> | licao <área> "<lição>" "<fonte>"')
