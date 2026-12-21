#!/usr/bin/env python3
"""Gera um meme PNG sem bibliotecas externas (letras de pontos 5x7 + um olho desenhado).
Uso: python3 work/esbocos/meme/gera_meme.py "<texto de cima>" "<texto de baixo>" <saida.png> [oculos]"""
import sys, zlib, struct

G = {
 "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
 "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11110 10001 10001 10001 10001 10001 11110",
 "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
 "G": "01110 10001 10000 10111 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
 "I": "01110 00100 00100 00100 00100 00100 01110", "J": "00111 00010 00010 00010 00010 10010 01100",
 "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
 "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
 "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
 "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
 "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
 "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
 "W": "10001 10001 10001 10101 10101 11011 10001", "X": "10001 10001 01010 00100 01010 10001 10001",
 "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
 "0": "01110 10001 10011 10101 11001 10001 01110", "8": "01110 10001 10001 01110 10001 10001 01110",
 ":": "00000 00100 00100 00000 00100 00100 00000", ",": "00000 00000 00000 00000 00110 00100 01000",
 "?": "01110 10001 00001 00110 00100 00000 00100", "!": "00100 00100 00100 00100 00100 00000 00100",
 ".": "00000 00000 00000 00000 00000 00110 00110", "-": "00000 00000 00000 11111 00000 00000 00000",
 " ": "00000 00000 00000 00000 00000 00000 00000",
}
ACC = {"ac": [(3, -2), (2, -1)], "gr": [(1, -2), (2, -1)], "ci": [(2, -2), (1, -1), (3, -1)],
       "ti": [(1, -1), (2, -2), (3, -1)], "ce": [(2, 7), (3, 8)]}
COMP = {"Á": ("A", "ac"), "À": ("A", "gr"), "Â": ("A", "ci"), "Ã": ("A", "ti"), "É": ("E", "ac"),
        "Ê": ("E", "ci"), "Í": ("I", "ac"), "Ó": ("O", "ac"), "Ô": ("O", "ci"), "Õ": ("O", "ti"),
        "Ú": ("U", "ac"), "Ç": ("C", "ce")}

W = H = 800
MARGEM = 40          # margem lateral dos textos, igual para todos os blocos
ESC_CIMA = 6         # escala (px por ponto) do texto de cima
ESC_BAIXO = 8        # escala do texto de baixo (dono 21/12: "deixa o texto de baixo maior")


def larg_letra(sc):
    return 6 * sc


def alt_linha(sc):
    return 12 * sc


def max_letras(sc):
    """Quantas letras cabem na largura útil (W menos as duas margens) nesta escala."""
    return (W - 2 * MARGEM) // larg_letra(sc)


def pontos(ch):
    base, acc = COMP.get(ch, (ch, None))
    rows = G[base].split()
    pts = [(x, y) for y, r in enumerate(rows) for x, c in enumerate(r) if c == "1"]
    if acc:
        pts += ACC[acc]
    return pts


def quebra(txt, sc):
    maxc = max_letras(sc)
    linhas, atual = [], ""
    for p in txt.upper().split():
        if len(p) > maxc:
            sys.exit(f"palavra '{p}' não cabe na escala {sc} (máx. {maxc} letras)")
        if atual and len(atual) + 1 + len(p) > maxc:
            linhas.append(atual)
            atual = p
        else:
            atual = (atual + " " + p).strip()
    if atual:
        linhas.append(atual)
    return linhas


def fundo():
    return [[(24 + y // 40, 24 + y // 40, 34 + y // 25) for _ in range(W)] for y in range(H)]


def rect(img, x, y, w, h, cor):
    for yy in range(max(0, y), min(H, y + h)):
        row = img[yy]
        for xx in range(max(0, x), min(W, x + w)):
            row[xx] = cor


def texto(img, linhas, y0, sc):
    cw, lh, c = larg_letra(sc), alt_linha(sc), sc // 2   # contorno proporcional à letra
    for i, ln in enumerate(linhas):
        x0 = (W - len(ln) * cw) // 2
        y = y0 + i * lh + 3 * sc
        for k, ch in enumerate(ln):
            pts = pontos(ch)
            x = x0 + k * cw
            for dx in (-c, 0, c):          # contorno preto
                for dy in (-c, 0, c):
                    if dx or dy:
                        for (px, py) in pts:
                            rect(img, x + px * sc + dx, y + py * sc + dy, sc, sc, (0, 0, 0))
            for (px, py) in pts:
                rect(img, x + px * sc, y + py * sc, sc, sc, (255, 255, 255))


def olho(img, cx, cy, a, b):
    for y in range(cy - b - 6, cy + b + 7):
        for x in range(cx - a - 6, cx + a + 7):
            u = (x - cx) / a
            lim = b * (1 - u * u) if abs(u) <= 1 else -1
            d = abs(y - cy)
            if lim >= 0 and d <= lim:
                cor = (245, 245, 240)
                r2 = (x - cx) ** 2 + (y - cy) ** 2
                if r2 <= 52 ** 2:
                    cor = (6, 6, 8)
                elif r2 <= 100 ** 2:
                    t = (r2 ** 0.5 - 52) / 48
                    cor = (int(40 + 20 * t), int(170 - 50 * t), int(110 - 30 * t))
                if (x - (cx - 22)) ** 2 + (y - (cy - 24)) ** 2 <= 17 ** 2:
                    cor = (255, 255, 255)
                if lim - d < 5:
                    cor = (0, 0, 0)
                img[y][x] = cor
            elif lim >= 0 and d <= lim + 6:
                img[y][x] = (0, 0, 0)


def oculos(img, cx, cy):
    """Óculos escuros por cima do olho: duas lentes, ponte, hastes e um brilho."""
    rx, ry, sep = 135, 95, 150
    for lado in (-1, 1):
        lx = cx + lado * sep
        for y in range(cy - ry - 12, cy + ry + 13):
            for x in range(lx - rx - 12, lx + rx + 13):
                u, v = (x - lx) / rx, (y - cy) / ry
                k = u * u + v * v if v < 0 else u * u * 1.35 + v * v * 1.1   # aviador: base mais fechada
                if k <= 1:
                    t = (y - (cy - ry)) / (2 * ry)
                    img[y][x] = (int(12 + 18 * t), int(14 + 20 * t), int(24 + 36 * t))
                elif k <= 1.12:
                    img[y][x] = (0, 0, 0)
        for d in range(46):                      # brilho grande
            rect(img, lx - 80 + d, cy - 62 + d // 2, 7, 5, (70, 90, 130))
        for d in range(20):                      # brilho pequeno
            rect(img, lx - 28 + d, cy - 66 + d // 2, 5, 4, (70, 90, 130))
    rect(img, cx - 22, cy - 56, 44, 12, (0, 0, 0))              # ponte
    rect(img, cx - sep - rx - 70, cy - 52, 72, 12, (0, 0, 0))   # hastes
    rect(img, cx + sep + rx - 2, cy - 52, 72, 12, (0, 0, 0))


def salva(img, caminho):
    raw = b"".join(b"\x00" + bytes(c for px in row for c in px) for row in img)
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) \
        + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    open(caminho, "wb").write(png)


if __name__ == "__main__":
    cima, baixo, saida = sys.argv[1], sys.argv[2], sys.argv[3]
    img = fundo()
    lc, lb = quebra(cima, ESC_CIMA), quebra(baixo, ESC_BAIXO)
    topo_cima = 14
    fim_cima = topo_cima + len(lc) * alt_linha(ESC_CIMA)
    topo_baixo = H - 14 - len(lb) * alt_linha(ESC_BAIXO)
    cy = (fim_cima + topo_baixo) // 2        # o desenho fica no meio do espaço livre entre os textos
    olho(img, W // 2, cy, 300, 120)
    if len(sys.argv) > 4 and sys.argv[4] == "oculos":
        oculos(img, W // 2, cy)
    texto(img, lc, topo_cima, ESC_CIMA)
    texto(img, lb, topo_baixo, ESC_BAIXO)
    salva(img, saida)
    print("ok", saida, W, H)
