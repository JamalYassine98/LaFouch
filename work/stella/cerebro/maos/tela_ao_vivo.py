"""A TELA AO VIVO (visao.seuapp): a tela do dono entra na visão, enquanto ele usa o app. Daqui em diante é o mesmo caminho das outras telas.

    o app copia cada quadro da própria janela (android-extra/LfFilme.java) → o filme chega em pedaços, na hora em que a tela para → A VISÃO assiste (cerebro/visao.py: a mesma do Argus)
    → com a tela parada, o conferidor do app mede cada peça dela (robos/argus/motor/compara) → O QUE ELA VIU, para quem pediu

Com a faixa acesa, e só nela. Nada muda na tela dele, e ninguém toca em nada."""
import io, os, subprocess, tempfile, time
import sala_do_app, visao

PASTA = os.path.join(sala_do_app.PORTAS, 'filme')                 # o que se guarda para olhar depois, nesta máquina, fora do projeto
NOTA = 10                                                        # níveis de cor: o filme comprimido mexe um pouco em tudo


def quadros(h264, quando):
    """um pedaço do filme → [(o instante, em segundos, o quadro em PNG)]"""
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'h264', '-i', '-', '-fps_mode', 'passthrough', '-compression_level', '1', d + '/%05d.png'], input=h264, capture_output=True); N = sorted(os.listdir(d))
        if not N: raise RuntimeError('o pedaço do filme não abriu: %s' % r.stderr.decode()[-160:])
        return [(q / 1000, open(os.path.join(d, n), 'rb').read()) for n, q in zip(N, quando)]


def chega(S, r):
    """O FILME ENTRA NA VISÃO de quem assiste (uma por sala: S.visao) → ([(o instante, o quadro)], a tela em que ele está, filma? o APK de antes só manda a foto de agora)"""
    Q, tela, filma = [], '', False
    for m in r.get('viu') or []:
        b = S.baixa(m['foto']); tela = m['tela'] or tela
        if not b: continue
        if not m['foto'].endswith('.h264'): Q.append((m['quando'][0] / 1000, b)); continue
        q = quadros(b, m['quando']); filma = True; v = getattr(S, 'visao', None)
        if not v: from PIL import Image; w, h = Image.open(io.BytesIO(q[0][1])).size; v = S.visao = visao.Visao(m['largura'], round(h * m['largura'] / w), w / m['largura'], nota=NOTA)
        for t in m['toques']: v.marca(t['o'], t['em'] / 1000, t['onde'])
        v.vivos([x['onde'] for x in m['vivos']]); [v.quadro(png, t, m['repete'] and not k) for k, (t, png) in enumerate(q)]; Q += q[1:] if m['repete'] else q
    return Q, tela, filma


def viu(S):
    """o que aconteceu na tela dele, e ainda não foi dito → [(o Visto, em quantos gestos)]"""
    v = getattr(S, 'visao', None); ditos = S.ditos = getattr(S, 'ditos', set()); N = [x for x in v.viu(0) if (x.o_que, x.quando) not in ditos] if v else []; ditos.update((x.o_que, x.quando) for x in N); return visao.cada_uma(N)


def confere(r):
    """O CONFERIDOR DO APP, em cima da tela dele: cada peça, com o retrato que ele aprovou → as diferenças, em palavras; None = não há retrato aprovado dela, ou ela ainda se mexia"""
    import compara, mapa_do_app, retrato as retratos
    c = r.get('coleta') or {}; R = [x for x in mapa_do_app.aprovados(c.get('titulo') or '') if retratos.valida(x) == 'aprovada']
    return ['%s: %s' % (d[0], compara.frase(d)) for d in compara.ao_vivo(R[0]['temas']['escuro']['pecas'], c['pecas'])] if R and c.get('pecas') else None


def _png(im): b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()


def agora(S, ordem, espera=0):
    """PARA OS OLHOS: a tela dele agora, e o que aconteceu nela desde a última vez → {'tela', 'jpg': ela, 'viu': cada coisa em palavras, 'diferente': do aprovado, 'tres': as três fotos de cada coisa}, ou {'erro'}"""
    r = ordem(S, 'olhar', pecas=1, **({'espera': espera} if espera else {}))
    if not r.get('ok'): return {'erro': r.get('erro') or 'o celular não respondeu'}
    Q, tela, _ = chega(S, r); V = viu(S); D = confere(r)
    if not Q and not espera: return {'erro': 'a tela não chegou'}
    return {'tela': tela or r.get('tela', ''), 'viu': [visao.frase(v, n) for v, n in V] or ['nada de errado' if Q else 'nada mudou na tela dele em %d s' % (espera // 1000)], **({'jpg': Q[-1][1]} if Q else {}), **({'diferente': D} if D else {}),
            **({'tres': [_png(visao.tres_fotos(v, S.visao.largura)) for v, _ in V[:4]]} if V else {})}


def _guarda(nome, im):
    os.makedirs(PASTA, exist_ok=True); arq = os.path.join(PASTA, nome + '.png'); im.save(arq); return arq


def _folha(Q):
    """um movimento, quadro a quadro, numa imagem só: para quem só enxerga imagem parada"""
    from PIL import Image
    passo = max(1, len(Q) // 6); F = [Image.open(io.BytesIO(q[1])).convert('RGB') for q in (Q[::passo][:5] + Q[-1:] if len(Q) > 6 else Q)]; o = Image.new('RGB', (sum(f.width + 16 for f in F) - 16, F[0].height), (24, 26, 32)); x = 0
    for f in F: o.paste(f, (x, 0)); x += f.width + 16
    return o


def assiste(sala, segundos=60, log=print):
    """PARA O CLAUDINHO: assiste junto com ele, até o tempo acabar → [o que a visão viu]. Cada coisa numa linha, na hora"""
    sala.entra(); n, T, fotos, ate, dito = sala.inicio, [], 0, time.time() + segundos, None; hora = lambda q: time.strftime('%H:%M:%S', time.localtime(q)) + ',%03d' % (q % 1 * 1000)
    while time.time() < ate:
        falta = ate - time.time(); n += 1; r = sala_do_app.uma(sala, n, {'faz': 'olhar', 'pecas': 1, 'espera': int(min(sala_do_app.FILME_MAX, falta * 1000))}, falta + 20)
        if r == sala_do_app.PARADA or not r or not r.get('ok'): log('a tela ao vivo parou: %s' % ('o dono fechou' if r == sala_do_app.PARADA else (r or {}).get('erro') or 'o celular não respondeu')); break
        Q, tela, filma = chega(sala, r)
        if Q: log('%s · está em %s · %d quadro(s) · %s · chegou %.1f s depois' % (hora(Q[0][0]), tela, len(Q), _guarda(time.strftime('%H%M%S', time.localtime(Q[0][0])) + '-%d' % n, _folha(Q)), time.time() - Q[-1][0]))
        if Q and not filma:
            fotos += 1
            if fotos > 2: log('(o APK dele ainda não filma: só a foto de agora)'); break
            time.sleep(2); continue
        for v, k in viu(sala): T.append(v); log('   A VISÃO: %s%s · %s' % (visao.frase(v, k), ', ao ' + v.de if v.de else '', _guarda(time.strftime('%H%M%S', time.localtime(v.quando)) + '-viu-%d' % len(T), visao.tres_fotos(v, sala.visao.largura))))
        D = confere(r)
        if D is not None and (r['coleta']['titulo'], D) != dito: dito = (r['coleta']['titulo'], D); log('   O CONFERIDOR, em %s: %s' % (dito[0], 'IGUAL ao aprovado' if not D else '%d diferença(s)\n      ' % len(D) + '\n      '.join(D)))
    return T
