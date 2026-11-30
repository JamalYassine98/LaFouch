# ARGUS · bordas inteiras (aprovado pelo dono 30/11 07:30): nenhuma borda, contorno (outline) ou anel (box-shadow 0 0 0 Npx) com
# número quebrado no CSS — nenhuma tela desenha meio ponto, e cada uma arredondava diferente (PC 1 px, celular 1,33 px).
# Um lugar só, para o app e o site. O que já existia em 30/11 está em bordas_base.json (aviso até a Fila 125); o NOVO trava.
import os, re, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(A, 'motor', 'bordas_base.json')
REGRA = re.compile(r'(border(?:-[a-z]+)*|outline(?:-[a-z]+)*)\s*:\s*([^;}]*)|box-shadow\s*:\s*([^;}]*)')
def quebradas(css):
    """[(seletor, 'propriedade: valor')] com px quebrado em borda/contorno/anel."""
    out = []
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)   # comentários fora
    for bloco in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
        sel = ' '.join(bloco.group(1).split())[-80:]
        for m in REGRA.finditer(bloco.group(2)):
            if m.group(3) is not None:   # anel: box-shadow 0 0 0 Npx (sombra sem desfoque = uma borda)
                if re.search(r'(?:^|,)\s*(?:inset\s+)?0(?:px)?\s+0(?:px)?\s+0(?:px)?\s+-?\d*\.\d+px', m.group(3)): out.append((sel, 'box-shadow: ' + m.group(3).strip()))
            elif 'radius' in m.group(1) or 'spacing' in m.group(1) or m.group(1).startswith('border-image'): continue   # canto e espaço não são linha
            elif re.search(r'-?\d*\.\d+px', m.group(2)): out.append((sel, '%s: %s' % (m.group(1), m.group(2).strip())))
    return out
def confere(arquivos):
    """(novas, conhecidas): as novas TRAVAM; as conhecidas (base de 30/11) só avisam."""
    base = set(map(tuple, json.load(open(BASE)))) if os.path.exists(BASE) else set()
    todas = [(os.path.basename(f), s, r) for f in arquivos if os.path.exists(f) for s, r in quebradas(open(f, encoding='utf-8').read())]
    return [x for x in todas if x not in base], [x for x in todas if x in base]
def grava_base(arquivos):
    json.dump(sorted(set((os.path.basename(f), s, r) for f in arquivos for s, r in quebradas(open(f, encoding='utf-8').read()))), open(BASE, 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    import sys
    R = os.path.dirname(os.path.dirname(A)); arq = [os.path.join(R, 'www', 'style.css')]
    if sys.argv[1:] == ['--grava-base']: grava_base(arq)
    n, k = confere(arq); print('novas', len(n), 'conhecidas', len(k)); [print('  NOVA', x) for x in n]
