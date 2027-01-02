"""OS TRABALHOS CURTOS: cada um com o seu livro, e um assunto só. O mesmo Intelecto lê, escreve e olha.

    vale: O QUE AINDA VALE numa ficha, depois do que ele corrigiu · cuida: CUIDAR DA PASTA, pela conversa que passou: guardar, corrigir ou esquecer · duas: COMO JUNTAR duas pastas (as três são da arrumação) · respondeu: ELE RESPONDEU AO QUE ELA PEDIU? · caderno: ESCREVER NO CADERNO · passa: PASSAR PARA O ESPANHOL ·
    olha: A LUPA, uma foto ou um vídeo de perto. São caixas da página "O INTELECTO · ele ouve" do circuito; a lupa, e o livro dela, da página "A VISÃO"."""
import functools, io, math, re, subprocess
import casa
from . import livros, modelo, ouvir
from .querer import SOLTA


OUTRA_COISA = 'outra coisa'      # o que ele fez não mexe na ficha: uma bronca, um pedido, uma pergunta (o livro 'o-que-ainda-vale')


def vale(nome, linhas, disse, ouviu, porta):
    """lê as linhas de uma ficha, numeradas, e o que o dono disse depois (ouviu = a fala a que ele respondia) → {'o_que_ele_fez': corrigiu ou negou, mandou esquecer, ou OUTRA_COISA, 'a_coisa': a errada, uma só,
    'o_que_vale': a certa, 'nao_valem': [os números das linhas que dizem a errada]}. Não reescreve nada"""
    livro, forma = livros.aula('o-que-ainda-vale'); forma = dict(forma, properties=dict(forma['properties'], nao_valem={'type': 'array', 'maxItems': len(linhas), 'items': {'type': 'integer', 'enum': list(range(1, len(linhas) + 1))}}))
    return modelo.usa(porta, prazo=600)(livro, 'A FICHA "%s":\n%s\n%sO SENHOR DISSE: "%s"' % (nome, '\n'.join('%d. %s' % x for x in enumerate(linhas, 1)), 'ELE RESPONDIA A ISTO: "%s"\n' % ouviu[:600] if ouviu else '', disse[:600]), forma, 300)[0]


def cuida(conversa, pastas, prateleiras, nomes, linhas, quantas, porta):
    """CUIDAR DA PASTA: lê a conversa que passou, com as pastas parecidas ao lado → [{'coisa', 'pasta': uma destas, ou NOVA, 'faz': guardar, CORRIGIR ou ESQUECER, 'saem': [os números das fichas], 'de_onde': ELE ou ELA, 'da_linha', 'ate_linha': o texto pesquisado, como foi dito · 'frase': o que
    ele contou, 'ja_diz', 'estante', 'prateleira'}], uma para cada coisa que muda; [] = nada muda. linhas = quantas a conversa tem com número · quantas = as fichas das pastas"""
    livro, forma = livros.aula('o-que-ela-ensinou'); P = forma['properties']; i = P['fichas']['items']; n = {'type': 'integer', 'minimum': 0, 'maximum': linhas}
    i = dict(i, properties=dict(i['properties'], pasta={'type': 'string', 'enum': [*nomes, NOVA]}, da_linha=n, ate_linha=n, saem=dict(i['properties']['saem'], items={'type': 'integer', 'minimum': 1, 'maximum': max(1, quantas)}))); forma = dict(forma, properties=dict(P, fichas=dict(P['fichas'], items=i)))
    r = modelo.usa(porta, prazo=600)(livro, 'A CONVERSA:\n%s\n\nAS PASTAS PARECIDAS:\n%s\n\nAS ESTANTES E AS PRATELEIRAS QUE JÁ EXISTEM:\n%s' % (conversa, pastas or '(nenhuma)', prateleiras or '(nenhuma)'), forma, 1200)[0]
    return [f for f in r.get('fichas') or [] if isinstance(f, dict)] if r.get('ha_o_que_fazer') == 'sim' else []


NOVA, ELE, ELA = 'nova', 'ele contou', 'ela pesquisou'      # a pasta que ainda não existe · de onde veio (o livro 'cuidar da pasta')
CORRIGIR, ESQUECER = 'corrigir', 'esquecer'                 # os finais em que uma ficha sai
MESMA, FALA_DELA = 'a mesma coisa', 'uma fala da outra'      # o que duas pastas são uma da outra (o livro 'como juntar'); a que falta é não serem nada


def duas(a, b, porta):
    """COMO JUNTAR: lê duas pastas lado a lado, cada uma (o nome, as fichas), as fichas numeradas em seguida → {'sao': MESMA, FALA_DELA, ou coisas separadas, 'nome': o que fica, 'iguais': [{'sai', 'fica'}],
    'nao_sao_informacao': [os números], 'brigam': sim ou não, 'linha_da_1', 'linha_da_2': as que brigam}"""
    livro, forma = livros.aula('duas-fichas'); diz = lambda k, f, de: 'PASTA %d "%s":\n%s' % (k, f[0], '\n'.join('%d. %s' % x for x in enumerate(f[1], de)))
    return modelo.usa(porta, prazo=600)(livro, diz(1, a, 1) + '\n' + diz(2, b, len(a[1]) + 1), forma, 400)[0]


def respondeu(pedi, fio, fala, pedido=True):
    """lê o que ela pediu (ou perguntou) e a conversa até a última fala dele → 'sim', 'ainda não', 'não' (a um pedido) · 'respondeu' (a uma pergunta) · 'outra coisa'"""
    livro, forma = livros.aula('resposta-do-dono'); cabe = ['sim', 'ainda não', 'não'] if pedido else ['respondeu']
    forma = dict(forma, properties=dict(forma['properties'], resposta={'type': 'string', 'enum': cabe + ['outra coisa']}))
    return modelo.usa(prazo=modelo.da_conversa())(livro, 'O ROBÔ %s: %s\n\n%s' % ('PEDIU' if pedido else 'PERGUNTOU', pedi, ouvir.a_conversa(fala, fio, 'dono')), forma, 80)[0].get('resposta')


def caderno(ficha, fez, material, recado=False):
    """o que ficou do que ela fez → {'lapis': o que viu, 'tinta': o que ficou para ela} e, se for para o senhor, 'recado': como ela o diz a ele"""
    livro, forma = livros.capitulo('caderno')
    if recado: forma = dict(forma, required=forma['required'] + ['recado'], properties=dict(forma['properties'], recado={'type': 'string', 'maxLength': 300}))
    return modelo.usa(prazo=modelo.da_conversa())(livro, 'ESCREVER NO CADERNO\n\nQUEM EU SOU:\n%s\n\nO QUE FIZ: %s\n\nO QUE EU VI:\n%s' % (ficha, fez, material), forma, 700, solta=SOLTA)[0]


PASSA = ('Você passa um texto para o %s, simples e natural, como se fala no Paraguai. Diga exatamente o que está escrito: não acrescente, não tire, não explique, não resuma. "Senhor", quando é a quem se fala, '
         'vira "%s". Os nomes da Bíblia vão como se escrevem nessa língua (João = Juan, Zaqueu = Zaqueo). As marcas [1], [2]… ficam iguais, no mesmo lugar.')


@functools.lru_cache(maxsize=256)
def passa(texto, lingua='es'):
    """o mesmo texto noutra língua, sem mudar o que diz. As marcas vão como [1], [2]…"""
    forma = {'type': 'object', 'required': ['texto'], 'additionalProperties': False, 'properties': {'texto': {'type': 'string'}}}
    return str(modelo.usa(prazo=modelo.da_conversa())(PASSA % {'es': ('espanhol', 'señor'), 'pt': ('português', 'senhor')}[lingua], texto, forma, 900)[0].get('texto') or '').strip()


# ── A LUPA ──────────────────────────────────────────────────────────────────────────────────────

OLHADA = 960 * 672              # quantos pontos cabem numa olhada sem encolher: 280 pedaços, cada um de 48 por 48 pontos
PEDACOS, EM_VOLTA = 6, 24       # em quantos pedaços, no máximo, uma foto grande é vista de perto · os pontos da tela que vão em volta do que importa: o que está ao lado ajuda a entender
VIDEO = ('.mp4', '.webm', '.mov', '.mkv')


def olha(fotos, procura, quem=casa.STELLA, onde=None, tela=None):
    """ELE OLHA DE PERTO, com a página de quem pergunta (o livro "o que procurar") → {'vejo', 'nao_deu', 'resposta', e o que mais a página pede}; quando a resposta é uma escolha, também a 'certeza' dele.
    Sem os olhos ligados, levanta: quem chama segue sem ela. A mesma coisa, perguntada do mesmo jeito, é olhada uma vez só

    fotos = uma foto, ou um vídeo (o arquivo dele); ou {o nome: a foto}, na ordem · procura = o que interessa, nas palavras de quem pergunta · quem = de quem é a página
    onde = (x, y, largura, altura), em pontos da tela: vai só aquele pedaço · tela = a largura dela, nesses mesmos pontos (a foto costuma ter dois ou três em cada um)"""
    F = fotos if isinstance(fotos, dict) else quadros(fotos) if e_video(fotos) else {'a foto': fotos}
    return dict(_olha(quem, ' '.join(str(procura or '').split())[:600], tuple(x for nome, f in F.items() for x in _de_perto(nome, f, onde, tela))))


@functools.lru_cache(maxsize=32)
def _olha(quem, procura, fotos):
    a = livros._le('o-que-procurar'); P = dict(a['formulario']['properties'], **a['campos'].get(quem, {})); escolhe = {'resposta': '[^"]'} if 'enum' in P['resposta'] else None
    r = modelo.usa(prazo=modelo.da_conversa())('\n\n'.join((a['livro'], a['paginas'].get(quem) or a['paginas'][casa.STELLA], a['pedido'])), 'O QUE PROCURAR: ' + procura, dict(a['formulario'], properties=P, required=list(P)), 320, forcas=escolhe, fotos=fotos)[0]
    c = (r.pop('_forca', None) or {}).get('resposta'); return dict(r, **({'certeza': round(c[0][0], 2)} if c else {}))


def _de_perto(nome, foto, onde, tela):
    """EM TAMANHO REAL → [(o nome, a foto)]: o pedaço que importa, ou a foto. Não cabe numa olhada? vai inteira, menor, que mostra o lugar de cada coisa; e atrás os pedaços dela, de cima para baixo, para ler"""
    from PIL import Image; from escada.foto import crua
    im = Image.open(io.BytesIO(crua(foto))).convert('RGB'); v, e = EM_VOLTA, im.width / (tela or im.width)
    if onde: x, y, l, a = onde; im = _corta(im, (x - v) * e, (y - v) * e, (x + l + v) * e, (y + a + v) * e)
    if im.width * im.height <= OLHADA: return [(nome, _png(im))]
    inteira = _png(_menor(im, OLHADA)); im = _menor(im, OLHADA * .9 * PEDACOS); colunas = 1 if im.width <= 1100 else 2
    linhas = math.ceil(im.width * im.height / colunas / (OLHADA * .9)); l, a = im.width / colunas, im.height / linhas
    P = [_png(_corta(im, c * l - v, k * a - v, (c + 1) * l + v, (k + 1) * a + v)) for k in range(linhas) for c in range(colunas)]      # um pouco do vizinho vai junto: nenhuma linha de texto fica partida
    return [(nome + ', inteira', inteira), *(('%s, pedaço %d de %d' % (nome, k, len(P)), f) for k, f in enumerate(P, 1))]


def _corta(im, x0, y0, x1, y1): return im.crop((max(0, int(x0)), max(0, int(y0)), min(im.width, math.ceil(x1)), min(im.height, math.ceil(y1))))
def _menor(im, cabe): e = math.sqrt(cabe / (im.width * im.height)); return im if e >= 1 else im.resize((int(im.width * e), int(im.height * e)))
def _png(im): b = io.BytesIO(); im.save(b, 'PNG', compress_level=1); return b.getvalue()


def e_video(arq): return isinstance(arq, str) and arq.lower().endswith(VIDEO)


def quadros(video):
    """UM VÍDEO, EM FOTOS espalhadas do começo ao fim, cada uma do tamanho de uma olhada: uma a cada 3 segundos, de 6 a 14 → {'aos 1,5 s': a foto, …}"""
    import ffmpeg; ff = ffmpeg.ffmpeg(); h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', subprocess.run([ff, '-i', video], capture_output=True, text=True, timeout=60).stderr).groups(); dura = int(h) * 3600 + int(m) * 60 + float(s); quantos = min(14, max(6, round(dura / 3)))
    foto = lambda t: subprocess.run([ff, '-loglevel', 'error', '-ss', '%.2f' % t, '-i', video, '-frames:v', '1', '-vf', 'scale=960:672:force_original_aspect_ratio=decrease', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True, timeout=60).stdout
    return {('aos %.1f s' % t).replace('.', ','): foto(t) for t in (dura * (k + .5) / quantos for k in range(quantos))}
