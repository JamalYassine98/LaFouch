#!/usr/bin/env python3
"""A BATERIA DA SESSÃO (dono 08/12: "o Argus se encarrega de recarregar essa bateria dos olhos"; work/esbocos/reuniao-unica/ESBOCO.md):
mede, pela própria conversa da sessão (o arquivo .jsonl do Claude Code), quanto ela pesa AGORA (C = os tokens que cada passo relê) e
quanto custou nascer (B = o 1º passo da conversa ou depois do último resumo), e diz em quantos passos renascer (Fênix) se paga:

    N ≈ 12,5 · B / (C − B)     (reler do cache custa ~10%; a 1ª leitura de quem nasce, ~125%)

Cada passo pesado relê C a 10% → 0,1·C; nascer de novo custa ~1,25·B uma vez e depois 0,1·B por passo. Renascer compensa quando
N passos·0,1·(C−B) > 1,25·B. N pequeno (≤ 20) e trabalho pela frente = renascer no próximo intervalo natural (work/esbocos/FENIX.md).

    python3 tools/bateria.py            → a linha da bateria (C, B, N e o conselho)
    python3 tools/bateria.py --json     → o mesmo em JSON (para o Argus juntar)
"""
import glob, json, os, sys

RENASCE_SE = 20   # passos: com N abaixo disto, renascer já se paga logo


def conversa(pasta=None):
    """o .jsonl mais novo das conversas deste projeto (a sessão que está rodando é a que escreveu por último)."""
    pasta = pasta or os.path.expanduser('~/.claude/projects')
    fs = sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl')), key=os.path.getmtime)
    return fs[-1] if fs else None


def passos(arq):
    """o tamanho de cada passo: os tokens de entrada (novos + lidos do cache + escritos no cache)."""
    out = []
    for l in open(arq, encoding='utf-8', errors='ignore'):
        try: m = json.loads(l).get('message')
        except ValueError: continue
        u = m.get('usage') if isinstance(m, dict) else None
        if u: out.append(u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0))
    return out


def mede(tam):
    """C (agora), B (o nascer: o 1º passo depois do último resumo — uma queda de mais da metade) e N."""
    if not tam: return None
    ini = 0
    for i in range(1, len(tam)):
        if tam[i] < tam[i - 1] * 0.5: ini = i   # o resumo (a conversa foi compactada): ali ela "nasceu" de novo
    B, C = tam[ini], tam[-1]
    N = 12.5 * B / (C - B) if C > B else float('inf')
    return {'C': C, 'B': B, 'N': round(N, 1) if N != float('inf') else None, 'passos': len(tam) - ini,
            'renascer': N <= RENASCE_SE}


def linha(m):
    if not m: return 'bateria: não achei a conversa'
    if m['N'] is None: return 'bateria: leve (C %dk = o nascer) — seguir' % (m['C'] // 1000)
    return ('bateria: C %dk · nascer B %dk · renascer se paga em %s passos → %s' %
            (m['C'] // 1000, m['B'] // 1000, m['N'], 'RENASCER no próximo intervalo (FENIX.md)' if m['renascer'] else 'seguir'))


if __name__ == '__main__':
    a = conversa(); m = mede(passos(a)) if a else None
    print(json.dumps(m) if '--json' in sys.argv else linha(m))
