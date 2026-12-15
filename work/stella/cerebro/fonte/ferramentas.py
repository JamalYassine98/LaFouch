import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path.insert(0, casa.memoria())   # a memória (guarda, aprende…) mora em memoria/ (12/12)
# B3 · AS FERRAMENTAS NA CONVERSA — CONSULTAR, NÃO DECORAR (work/esbocos/cerebro-final/ESBOCO.md, dono 08/12: "vamos começar").
# O robô pensa; se precisa de um FATO que não está na pergunta, ele pede {"consulta": {"onde": "<ferramenta>", "busca": "<o quê>"}};
# o código faz a consulta e pergunta de novo com o que achou (no máximo MAX_CONSULTAS por mensagem). Tudo SÓ LEITURA. Uma lista só,
# na casa da Stella, para os seis robôs (cada ficha diz quais usa). O que a consulta não acha volta como "não achei" — e ele diz que não sabe.
import os, re, json, glob, subprocess
sys.path.insert(0, casa.cerebro())   # o intelecto e a escada, ao lado
MAX_CONSULTAS = 2
TAM = 1500   # o que uma consulta devolve, no máximo (a pergunta continua curta)
R = casa.raiz()


def _memoria(busca, robo):
    sys.path.insert(0, casa.memoria()); import indice
    A = indice.busca(busca or '', n=4)
    return '\n'.join('- %s:%s — %s%s' % (x['arq'], x['linha'], re.sub(r'\s+', ' ', x['texto'])[:330], ' (%s)' % x['aviso'] if x.get('aviso') else '') for x in A)


def _casos(busca, robo):
    import aprende; return aprende.para_o_cerebro(robo, busca or '')


# O STATUS DO TIME (B3 · R1 da recepção, 06/12: consultar em vez de inventar — veio do consulta.py, 13/12): o docs/STATUS.md que o
# status.py monta a cada passo de cada sessão (quem faz o quê agora, as últimas mudanças), lido na hora (o PC traz o main a cada 5 min).
STATUS = os.path.join(casa.raiz(), 'docs', 'STATUS.md')


def _secao(t, titulo):
    m = re.search(r'(?m)^## +%s.*$' % re.escape(titulo), t)
    if not m: return ''
    fim = re.search(r'(?m)^## ', t[m.end():])
    return t[m.end(): m.end() + fim.start()] if fim else t[m.end():]


def status(ultimas=6, arq=None):
    """o retrato do time agora, curto: quem está fazendo o quê (Em andamento) + as últimas mudanças (as mais novas)."""
    try: t = open(arq or STATUS, encoding='utf-8').read()
    except OSError: return ''
    agora = [l for l in _secao(t, 'Em andamento').splitlines() if l.startswith('| ') and not l.startswith(('| Sessão', '|---'))]
    linhas = ['- %s: %s' % tuple(c.strip() for c in l.strip('|').split('|')[:2]) for l in agora]
    mud = [l.strip() for l in _secao(t, 'Últimas mudanças').splitlines() if l.startswith('- ')][:ultimas]
    return ('Quem está fazendo o quê agora:\n' + '\n'.join(linhas) if linhas else '') + ('\nÚltimas mudanças:\n' + '\n'.join(m[:220] for m in mud) if mud else '')


def _mudou_hoje(busca, robo):
    st = status() or ''
    try: g = subprocess.run(['git', '-C', R, 'log', casa.ref(R), '--since=midnight', '--format=%h %s', '-n', '12'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: g = ''
    return (st + ('\nO que foi enviado hoje:\n' + '\n'.join('- ' + l[:160] for l in g.splitlines()) if g else '')).strip()


def retratos(busca):
    """os RETRATOS APROVADOS das telas do app cujo nome tem a busca ("ajustes" → Ajustes, Ajustes do catálogo…), o nome exato primeiro —
    um lugar só para achar o retrato pela tela (a consulta "tela" e a "confere_tela" usam este)."""
    b = (busca or '').lower().strip(); out = []
    if not b: return out
    for f in sorted(glob.glob(os.path.join(casa.robo('argus', 'retratos', 'app'), '*.json'))):
        try: x = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        n = (x.get('tela') or '').lower().strip()
        if n and (b in n or re.search(r'\b%s\b' % re.escape(n), b)): out.append(x)   # "ajustes" acha Ajustes; "a tela de Ajustes" também (o nome dentro do pedido)
    return sorted(out, key=lambda x: ((x.get('tela') or '').lower() != b, -len(x.get('tela') or '')))   # o nome exato, depois o mais comprido ("Ajustes do catálogo" antes de "Ajustes")


def _tela(busca, robo):
    out = []
    for x in retratos(busca):
        lig = x.get('ligacoes') or []
        out.append('- a tela "%s" (aprovada %s): %s%s' % (x['tela'], x.get('aprovacao') or '?', x.get('lugar_mapa') or x.get('titulo') or '',
                   ('; os botões e linhas: ' + ', '.join(('%s (%s)' % (l.get('nome'), l.get('faz')) if isinstance(l, dict) else str(l))[:70] for l in lig[:12])) if lig else ''))
    return '\n'.join(out[:3])


# Onde mora o que um botão faz, na ordem: a REGRA da família (o conhecimento B4 "os botões", gerado das regras do dono) → o estudo dos
# botões por tela → como o código funciona. (PC 08/12, consulta-botao: "o + redondo ao lado do título" não era achado — a busca exigia a
# frase INTEIRA dentro de uma linha e não olhava a regra da família; agora conta as PALAVRAS, e a regra vem primeiro.)
BOTAO_DOCS = (('work/stella/memoria/conhecimentos/03-botoes.md', 3), ('docs/APP-BOTOES.md', 2), ('docs/APP-COMO-FUNCIONA.md', 2))
_VAZIAS = {'que', 'serve', 'para', 'botao', 'botão', 'faz', 'esse', 'este', 'esta', 'essa', 'tela', 'argus', 'senhor', 'qual', 'como', 'uma', 'com'}


def _palavras(t):
    t = (t or '').lower(); ws = [w for w in re.findall(r'[\wà-ú]+', t) if len(w) >= 3 and w not in _VAZIAS]
    return ws + (['+'] if '+' in t else [])


def _botao(busca, robo):
    ws = _palavras(busca)
    if not ws: return ''
    precisa = max(1, (len(ws) + 1) // 2); achou = []
    for doc, n in BOTAO_DOCS:
        try: L = open(os.path.join(R, doc), encoding='utf-8').read().splitlines()
        except OSError: continue
        nota = [(sum(w in l.lower() for w in ws), i, l) for i, l in enumerate(L)]
        achou += [(s, '- %s:%d — %s' % (os.path.basename(doc), i + 1, re.sub(r'\s+', ' ', l)[:300])) for s, i, l in sorted(nota, key=lambda x: -x[0]) if s >= precisa][:n]
    return '\n'.join(t for s, t in sorted(achou, key=lambda x: -x[0])[:6])


def _confere_tela(busca, robo):
    """CONFERIR UMA TELA DE VERDADE (dono 14/12: "conferir a tela de Ajustes" — ele respondia de memória, sem olhar): o app de HOJE (o
    pacote publicado do Teste, o mesmo que o celular do dono recebe — maos/aparelho.baixa) servido nesta máquina e comparado com o
    RETRATO APROVADO pelo comparador do selo (motor/compara.py: peça por peça, posição, tamanho, cor, letra, ícone). Nada novo: só junta o
    que existe. Só o escuro (o app é só escuro, dono 02/12). Só olha: não toca nem muda nada. Demora uns 20 s."""
    R = retratos(busca)
    if not R: return ''
    pl = R[0]; sys.path[:0] = [casa.robo('argus', 'maos'), casa.robo('argus', 'motor'), casa.kit()]
    import aparelho, esboco, compara, abrir, aparelhos, aovivo
    from playwright.sync_api import sync_playwright
    www, v = aparelho.baixa(); porta = esboco.serve(www, aparelho.PORTA + 21)
    with sync_playwright() as pw:   # AO VIVO NO ESCRITÓRIO (dono 14/12 09:52): o RETRATOS aparece conferindo esta tela, em vídeo (aovivo.camera)
        nav = abrir.navegador_de(pw, 'android' if aparelhos.FAIXA[aparelhos.DONO][3] else None)
        with aovivo.camera(nav, pl) as fim: D = compara.confere(pw, pl, porta, temas=['escuro'], navegador=nav, olha=aovivo.olha).get('escuro') or []; fim(D)
    feito = 'a tela "%s" do app de hoje (versão %s) × o retrato aprovado (%s)' % (pl['tela'], v.get('v') or v.get('versao') or '?', (pl.get('aprovacao') or '?')[:16])
    if not D: return feito + ': IGUAL, nenhuma diferença.'
    return feito + ': %d diferença(s):\n' % len(D) + '\n'.join('- %s: %s' % (p, o) for p, o, *_ in D)   # TODAS (mesa 14/12 10:21: "disse 9 diferenças, mas listou 8")


def _onde_estou(busca, robo):   # o corpo que está respondendo AGORA (10/12: o cérebro dizia "estou na nuvem" no PC — lia a conversa e chutava)
    sys.path.insert(0, casa.central()); import vigia; return vigia.quem_sou()


FERRAMENTAS = {   # nome → (para que serve — vai na pergunta, a mesma frase para todos os robôs; a função)
    'onde_estou': ('onde VOCÊ está agora (no PC ou na nuvem), a sua versão e desde quando — nunca responda isso de cabeça', _onde_estou),
    'memoria': ('as decisões do dono, o mapa do que foi aprovado, os documentos e os 10 conhecimentos (o jeito de pensar, os caminhos, os botões, as telas, o design, a loja, quem conserta o quê, os defeitos conhecidos, o vocabulário do dono, os casos resolvidos)', _memoria),
    'casos': ('o que já deu certo ou errado em pedidos parecidos e as lições da sua área', _casos),
    'mudou_hoje': ('quem está fazendo o quê agora e o que foi enviado hoje', _mudou_hoje),
    'tela': ('como uma tela do app foi aprovada (o que tem nela)', _tela),
    'botao': ('o que um botão do app faz', _botao),
    'confere_tela': ('CONFERIR uma tela do app de hoje (o Teste publicado) com o retrato aprovado: abre, compara peça por peça e diz o que está diferente (a busca = o nome da tela; demora uns 20 s) — é o que fazer quando o dono pede para conferir/checar uma tela, nunca responder de memória', _confere_tela),
}





def viva(nome, robo='argus'):
    """A RESPOSTA VIVA da memória (aprende.pronta: "{onde estou}" numa resposta pronta): a consulta com esse nome, feita na hora — o
    MESMO lugar das consultas do cérebro (um mecanismo só; aqui entrará o prazo/frete das transportadoras). None = não há essa consulta."""
    k = re.sub(r'[\s_]+', '_', (nome or '').strip().lower())
    if k not in FERRAMENTAS: return None
    try: return (FERRAMENTAS[k][1]('', robo) or '').strip()[:TAM] or None
    except Exception: return None


def lista(quais=None):
    """a frase das ferramentas para a pergunta (só as que o robô usa)."""
    return '; '.join('"%s" = %s' % (n, FERRAMENTAS[n][0]) for n in (quais or FERRAMENTAS) if n in FERRAMENTAS)


def consulta(pedido, robo='argus', quais=None):
    """faz UMA consulta pedida pelo cérebro → o texto do que achou (≤ TAM), ou a frase de "não achei". Nunca levanta erro.
    consulta.achou = se ESTA consulta trouxe o que se pediu (um dado, não a frase: o F3 sabe por ele se o trabalho terminou — dono 14/12 11:02)."""
    consulta.achou = False
    if not isinstance(pedido, dict): return 'consulta inválida (não achei nada).'
    onde = str(pedido.get('onde') or '').strip().lower(); busca = str(pedido.get('busca') or '')[:200]
    if onde not in FERRAMENTAS or (quais and onde not in quais): return 'a ferramenta "%s" não existe para você (não achei nada).' % onde
    try: t = (FERRAMENTAS[onde][1](busca, robo) or '').strip(); consulta.achou = bool(t)
    except Exception as e:   # A FERRAMENTA QUEBROU ≠ NÃO ACHOU (mesa 14/12 08:49: a confere_tela falhou e o Argus disse "não achei retrato da
        # Ajustes" — o erro era engolido e virava "não achei"): diz que falhou e o porquê, para ele não afirmar o que não é
        return ('a consulta "%s" FALHOU agora (não é que não exista): %s: %s' % (onde, type(e).__name__, str(e)[:160]))[:TAM]
    return t[:TAM] if t else 'não achei nada sobre "%s" em %s.' % (busca, onde)


# OS OLHOS-FERRAMENTA DO ARGUS (dono 11/12 18:50: "1 argus com 8 sessoes e olhos de ferramentas"; 19:31: "sem duplicados"). A sessão É o
# Argus e estes são os olhos e as mãos dele: cada um JÁ EXISTE — aqui fica só a LISTA, num lugar só, para a sessão que nasce achar o
# caminho sem procurar (nome · para que serve · o comando). As consultas acima (só leitura) são as mesmas do robô, agora também para as
# sessões:  python3 work/stella/cerebro/fonte/ferramentas.py            (a lista inteira)
#           python3 work/stella/cerebro/fonte/ferramentas.py consulta <nome> "<o quê>"
OLHOS_FERRAMENTA = (
    ('memória', 'o que o dono decidiu (a interpretação e o como fazer por assunto, as palavras exatas, o mapa dos planos) e a busca em tudo',
     'python3 work/stella/memoria/planos.py cartao | mapa | falas "<assunto>" | busca "<palavras>"  ·  python3 work/stella/memoria/indice.py busca "<assunto>"'),
    ('status', 'quem faz o quê, a Fila, os recados; marcar antes de mexer', 'python3 tools/status.py ler|comeco|fim|fila|recado <SESSÃO> …'),
    ('ver e tocar', 'o LaFouch Teste com a mesa aberta: o cômodo da sessão e, com a vez dada pelo dono (puxa/solta), a tela dele. Ordens: view, aba, toca, rola, digita, coleta, foto, espera, puxa, solta, diagnostico',
     'python3 tools/mesa.py entra <SESSÃO> -   (a chave vem do Cofre; falar: mesa.py diz · o fio: mesa.py ultimas)  ·  laboratório por código: python3 work/stella/robos/argus/setor_app/ao_vivo.py <código> --sessao <SESSÃO>'),
    ('conferir a parte de um olho', 'OBRIGATÓRIO para cada parte que um olho devolve: o app/site pela porta, a resposta pela fonte e os NÚMEROS, que o código mede na fonte (linhas de tabela, itens de lista, itens de pasta; só o que ele não consegue medir sobe ao degrau de cima) — e a escada aprende com o resultado',
     'python3 work/stella/cerebro/fonte/confere.py parte <pedido> <OLHO> <motor> <peso> --resposta "<o que o olho disse>" --fonte <arquivos que ele leu>  ·  "subir" → a mesma parte no motor de cima e de novo com --compara "<a resposta de cima>" --modelo-cima <motor>'),
    ('conferir o app', 'a rápida (o que mudou), a inteligente (a força da completa só nas telas do pedido) e a completa (tudo; só ela dá o selo)',
     'python3 work/stella/robos/argus/setor_app/porta.py rapida [--pedido <item> | --telas "A, B"] | inteligente --pedido <item> | completa  ·  o selo: python3 work/stella/robos/argus/motor/selo.py app'),
    ('conferir o site', 'a porta do site (conferências próprias, retratos, toques, medidor)', 'python3 work/stella/robos/argus/setor_site/porta.py rapida | completa'),
    ('esboço montável', 'a mudança do esboço aplicada numa cópia do app (o src/ real não muda)', 'work/stella/robos/argus/motor/esboco.py (prepara) · na mesa: python3 tools/esbocos_mesa.py'),
    ('bateria', 'o peso da conversa: diz quando renascer e por quê', 'python3 work/stella/robos/argus/motor/bateria.py'),
    ('olho com motor', 'o trabalho PESADO ou MECÂNICO num olho do PC (ou da nuvem, com o PC desligado): o mecânico vai no haiku; depois, a nota do resultado',
     'python3 tools/status.py pede-pc <PAPEL> "<a tarefa completa>" [haiku|sonnet|opus]  ·  pc <id>  ·  para-pc <id>  ·  nota-pc <id> certo|corrigido ["o quê"]  ·  notas'),
)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['consulta'] and len(a) > 2: print(consulta({'onde': a[1], 'busca': ' '.join(a[2:])}))
    else:
        print('CONSULTAS (só leitura): python3 work/stella/cerebro/fonte/ferramentas.py consulta <nome> "<o quê>"')
        for n in FERRAMENTAS: print('  %s — %s' % (n, FERRAMENTAS[n][0][:150]))
        print('\nOS OLHOS-FERRAMENTA DO ARGUS:')
        for n, serve, cmd in OLHOS_FERRAMENTA: print('  %s — %s\n      %s' % (n, serve, cmd))
