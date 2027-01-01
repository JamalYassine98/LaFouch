"""▤ O RESUMO DO DIA, QUE NUNCA PERDE: o que o dono decidiu num dia, curto, e cada linha com o endereço da fala de onde veio. O bruto (a lista viva) fica inteiro para sempre.

    o dia → as linhas do bruto (bruto_do_dia) → um motor resume (resume_dia): a linha sem endereço não entra; a fala que ele esqueceu entra inteira → camadas/dia-AAAA-MM-DD.md (grava_dia)
    A PROVA DA MEMÓRIA (prova_memoria.json): as decisões que um "onde estamos" tem de guardar (prova); o texto novo só entra se guardar tudo o que o de antes guardava (aceita)

Antes de recarregar, a sessão confere o que escreveu:
    python3 work/stella/memoria/camadas.py prova work/stella/CADERNO.md work/esbocos/BATERIA-<SESSÃO>.md   → os fatos que FALTAM (nenhum = ok)"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re

LISTA = 'docs/FALTA-APROVAR-15-11.md'
PASTA = casa.memoria('camadas')
RESUME = ('Resuma as decisões do dono deste dia em tópicos curtos, SEM perder nenhuma decisão, aprovação, recusa, número, data ou nome. '
          'Cada tópico TERMINA com a linha do bruto de onde veio, assim: (L1234). Não junte assuntos diferentes num tópico. As linhas:\n%s\n'
          'Responda SÓ com JSON: {"topicos": ["… (L1234)", "…"]}')


def _com_ano(data): return data if data.count('/') == 2 else data + '/2026'


def bruto_do_dia(data, arq=LISTA):
    """as falas de um dia ('08/12/2026' ou '08/12') → [(o número da linha, o texto)]"""
    d = _com_ano(data); curto = d[:5]
    return [(i, l.rstrip()) for i, l in enumerate(open(os.path.join(casa.raiz(), arq), encoding='utf-8'), 1)
            if re.match(r'^- (%s|%s)\b' % (re.escape(d), re.escape(curto)), l) or re.match(r'^- \d{2}[–-]%s' % re.escape(curto), l)]


def resume_dia(data, pensa, arq=LISTA):
    """pensa(o pedido) → {'topicos'} → (o texto do dia, ou None: não houve decisão nenhuma; as linhas do bruto que o motor esqueceu)"""
    B = bruto_do_dia(data, arq)
    if not B: return None, []
    r = pensa(RESUME % '\n'.join('L%d: %s' % (i, t[:900]) for i, t in B)); do_dia = dict(B); ok, cobertas = [], set()
    for t in (r or {}).get('topicos') or []:
        refs = {int(x) for x in re.findall(r'\(L(\d+)\)', t)} if isinstance(t, str) else ()
        if refs and refs <= do_dia.keys(): ok.append(t); cobertas |= refs      # sem endereço, ou com o de outro dia: não entra
    faltam = sorted(i for i in do_dia if i not in cobertas)
    ok += ['%s (L%d)' % (do_dia[i][2:300], i) for i in faltam]
    return '# O DIA %s — resumo com link para o bruto (%s)\n' % (data, arq) + '\n'.join('- ' + t for t in ok) + '\n', faltam


def grava_dia(data, texto):
    os.makedirs(PASTA, exist_ok=True); dd, mm, aa = _com_ano(data).split('/')
    p = os.path.join(PASTA, 'dia-%s-%s-%s.md' % (aa, mm, dd)); open(p, 'w', encoding='utf-8').write(texto); return p


def prova(texto, fatos=None):
    """quais decisões da prova este texto guarda → {id: sim ou não}"""
    F = fatos or json.load(open(casa.memoria('prova_memoria.json'), encoding='utf-8'))['fatos']
    return {f['id']: all(re.search(p, texto or '', re.I) for p in f['deve']) for f in F}


def aceita(novo, antigo, fatos=None):
    """◇ o texto NOVO guarda tudo o que o ANTIGO guardava? → (sim ou não, o que ele perderia)"""
    n = prova(novo, fatos); perdeu = [k for k, v in prova(antigo, fatos).items() if v and not n.get(k)]
    return not perdeu, perdeu


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['prova']:
        falta = [k for k, v in prova(''.join(open(os.path.join(casa.raiz(), f), encoding='utf-8').read() for f in a[1:])).items() if not v]
        print('a memória guarda todos os fatos da prova' if not falta else 'FALTAM: ' + ', '.join(falta)); sys.exit(1 if falta else 0)
    print('uso: camadas.py prova <arquivos…>')
