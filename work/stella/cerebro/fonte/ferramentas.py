import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path.insert(0, casa.memoria())   # a memória (guarda, aprende…) mora em memoria/ (12/12)
# B3 · AS FERRAMENTAS NA CONVERSA — CONSULTAR, NÃO DECORAR (work/esbocos/cerebro-final/ESBOCO.md, dono 08/12: "vamos começar").
# O robô pensa; se precisa de um FATO que não está na pergunta, ele pede {"consulta": {"onde": "<ferramenta>", "busca": "<o quê>"}};
# o código faz a consulta e pergunta de novo com o que achou (no máximo MAX_CONSULTAS por mensagem). Tudo SÓ LEITURA. Uma lista só,
# na casa da Stella. O que a consulta não acha volta como "não achei" — e ele diz que não sabe.
import os, re, json, glob, subprocess
sys.path.insert(0, casa.cerebro())   # o intelecto e a escada, ao lado
MAX_CONSULTAS = 2
LONGAS = {'pesquisar_na_internet': 3000}   # a que traz mais do que uma consulta comum: o que LEU e VIU em três páginas (29/12)
TAM = 1500   # o que uma consulta devolve, no máximo (a pergunta continua curta) — a RECEITA (as mãos com passos) volta inteira: ela é a resposta (programa.SAIDA)
R = casa.raiz()


def _memoria(busca, robo):
    sys.path.insert(0, casa.memoria()); import indice
    A = indice.busca(busca or '', n=4)
    return '\n'.join('- %s:%s — %s%s' % (x['arq'], x['linha'], re.sub(r'\s+', ' ', x['texto'])[:330], ' (%s)' % x['aviso'] if x.get('aviso') else '') for x in A)


GIRIAS = 12   # quantas gírias a consulta entrega de uma vez (as da frase primeiro)


def _girias(busca, robo):
    """AS GÍRIAS E ABREVIAÇÕES QUE A CASA CONHECE (o dicionário da memória: intelecto.girias — até 19/12 só servia para ENTENDER a frase; o
    dono perguntou 5 vezes "o que significa kd vc?" e a resposta estava aqui): as que estão na frase primeiro, depois outras, até GIRIAS."""
    import intelecto
    D = intelecto.girias(intelecto.lingua(busca) or 'pt'); W = [w for w in dict.fromkeys(re.findall(r'[^\W\d_]+', (busca or '').lower())) if w in D]
    return ' | '.join('%s = %s' % (w, D[w]) for w in (W + [w for w in D if w not in W])[:max(GIRIAS, len(W))])


def _casos(busca, robo):
    import aprende; return aprende.para_o_cerebro(robo, busca or '', quem='dono')   # a consulta é ferramenta do DONO: só a conversa com o carimbo dele chega às ferramentas (vigia.atende)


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
# botões por tela → como o código funciona. (08/12, consulta-botao: "o + redondo ao lado do título" não era achado — a busca exigia a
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


def _confere_tela(busca, robo, quem=None):   # quem: as mãos de quem pediu (a mesa) — a conferência é sempre no aparelho do Retratos; sem o parâmetro, a consulta quebrava (16/12 21:00: TypeError)
    """CONFERIR UMA TELA DE VERDADE (dono 14/12: "conferir a tela de Ajustes" — ele respondia de memória, sem olhar): o app de HOJE (o
    pacote publicado do Teste, o mesmo que o celular do dono recebe) comparado com o RETRATO APROVADO pelo comparador do selo
    (motor/compara.py: peça por peça, posição, tamanho, cor, letra, ícone) — NO APARELHO DE UM OLHO (maos/aparelho.confere, o corpo único
    dos olhos, 15/12): a câmera dele mostra a conferência ao vivo e o olho fica parado no defeito. Só o escuro. Só olha. Uns 20 s."""
    if not retratos(busca): return ''
    sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
    return aparelho.pede(casa.OLHOS_TODOS[0], {'faz': 'confere', 'tela': busca})   # a conferência roda no navegador do PC, uma por vez: a 1ª câmera (28/12: os olhos sem nome)


# AS MÃOS SÃO FERRAMENTA (dono 15/12 02:56: "o sistema precisa entender se dá para usar uma ferramenta sem chamar a sessão, e faz um simples
# toque — essa MESMA ferramenta a sessão pode usar"): tocar e ir a uma tela sem motor nenhum. O CÓDIGO acha o alvo: o nome de uma tela que o
# mapa conhece (caminhos) e os botões que estão NA TELA do aparelho daquele olho (aparelho.olha) — o que a frase nomeia, em ordem ("aperta
# ajustes e depois atualização" = dois toques). Nada achado = '' (o cérebro decide). As mãos são as do aparelho (aparelho.pede), as mesmas
# do maos/olho.py da sessão.
_FOTO = {'foto', 'fotos', 'fotografa', 'fotografar', 'fotografe', 'fotografia', 'print', 'captura'}   # o gesto da foto, dito na frase (_maos)
_SO_LIGA = {'e', 'o', 'a', 'os', 'as', 'de', 'do', 'da', 'em', 'no', 'na', 'y', 'el', 'la', 'en'}


def _ditas(t):
    """AS PALAVRAS QUE AS MÃOS COMPARAM — um lugar só, para a frase, o botão e a tela: sem acento e sem pontuação (25/12: "ajustes," não
    achava Ajustes e a ordem ia para o motor)"""
    from fonte import caminhos
    return re.findall(r'[a-z0-9]+', caminhos._n(t))


def _rotulo(t):   # as palavras de um botão como o dono as diz: sem números e sem o valor ao lado ("Atualização 5.86.22" → ['atualizacao'])
    return [w for w in _ditas(t) if not re.search(r'\d', w)]


def _depois(resto, usou):
    """o que vem DEPOIS do que já foi feito: o gesto seguinte não relê a tela ou o botão que já usou"""
    i = next((i for i in range(len(resto) - len(usou) + 1) if resto[i:i + len(usou)] == usou), None)
    return resto if i is None else resto[i + len(usou):]


def _acha_botao(resto, textos):
    """o botão da tela que a frase nomeia: o rótulo cujas primeiras palavras aparecem SEGUIDAS na frase (o mais comprido vence) → (texto, as
    palavras usadas) ou (None, None)"""
    melhor = (0, 0, None, None)   # (palavras, -onde na frase): o mais comprido; empate = o que foi dito primeiro
    for t in textos:
        R = _rotulo(t)
        for k in range(min(len(R), 4), 0, -1):
            pre = R[:k]
            if not [w for w in pre if w not in _SO_LIGA and len(w) >= 3]: continue
            i = next((i for i in range(len(resto) - k + 1) if resto[i:i + k] == pre), None)
            if i is not None:
                if (k, -i) > melhor[:2]: melhor = (k, -i, t, pre)
                break
    return melhor[2], melhor[3]


def _tela_da_frase(resto, telas):
    """a tela do mapa que a frase nomeia (o nome dela inteiro, seguido) → o item do mapa ou None. A que foi DITA PRIMEIRO (empate: o nome mais
    comprido): em "vai no início e clique em marketing" o "vai" é o Início, não o nome mais comprido"""
    achadas = [(i, -len(n), k) for k, v in enumerate(telas) for n in [_ditas(v['tela'])] if n
               for i in [next((i for i in range(len(resto) - len(n) + 1) if resto[i:i + len(n)] == n), None)] if i is not None]
    return telas[min(achadas)[2]] if achadas else None


def _foto(r):
    """a foto que o corpo tirou → a marca ARQUIVO{…} na pasta da sessão do Argus: a conversa a entrega no balão (ponte_stella.arquivo_da_fala). Quem grava é o aparelho (guarda_foto)."""
    import trabalho, time as _t, aparelho
    n = 'corpo-%d.jpg' % int(_t.time() * 1000)
    return 'ARQUIVO{fotos/%s}' % n if aparelho.guarda_foto(r, os.path.join(trabalho.SESSOES, 'argus', 'fotos', n)) else None


def _maos(busca, robo, quem=None, passos=None):
    """passos = O COMO FEZ que a ficha guardou (dono 21/12 18:47–18:53: a aula — a da cabeça ou o "bom" do dono, aprende.como_fez — diz
    "resolve com as mãos" e o que ele fez, em ordem): qualquer gesto do corpo (aparelho.GESTOS) ou consulta da lista; o alvo "<frase>" é o
    da frase de agora (a tela, o botão); o que o corpo VIU (a foto, a tela) vai no balão. Sem passos, o de sempre: os alvos que a frase
    nomeia, em ordem (até 4), e a FOTO, se a frase a pede ("vai na tela de Clientes e tira uma foto": até 26/12 ele ia, e a foto ficava para a sessão)."""
    if not quem: return ''
    sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit(), casa.central()]; import aparelho
    from fonte import caminhos, programa
    resto = _ditas(busca); feitos = []; usadas = []
    telas = sorted(caminhos.mapa().values(), key=lambda v: -len(caminhos._n(v['tela'])))
    if passos:   # os passos, um de cada vez, conferidos (vigia.executa: o mesmo dos vários passos — para no primeiro que não deu e conta onde)
        import vigia; marcas, leu = [], []
        def um(g):
            nonlocal resto
            g = dict(g); usou = None
            if g.get('ferramenta') or g.get('programa'):   # LER (uma consulta da lista ou um programa que só lê): o que veio vai INTEIRO e não passa pelo "deu?" dos gestos — uma decisão que fala em "recusado" não é um passo que falhou
                if g.get('programa'): ok, t = programa.roda(g, busca)
                else: t = consulta({'onde': g['ferramenta'], 'busca': busca}, robo); ok = not t.startswith(('não achei', 'a ferramenta', 'consulta inválida', 'a consulta'))
                if not ok: return 'não achei como: %s' % t
                leu.append(t); return 'li %s' % (g.get('ferramenta') or os.path.basename(g['programa']))
            if g.get('faz') == 'vai' and g.get('tela') == '<frase>':
                t = _tela_da_frase(resto, telas)
                if not t: return 'não achei na frase qual tela'
                g['tela'] = t['tela']; usou = _ditas(t['tela'])
            if g.get('faz') == 'toca' and g.get('texto') == '<frase>':
                o = aparelho.pede(quem, {'faz': 'olha'}); g['texto'] = _acha_botao(resto, o.get('textos', []) if isinstance(o, dict) else [])[0]
                if not g['texto']: return 'não achei na tela o botão que a frase diz'
                usou = _acha_botao(resto, [g['texto']])[1]
            r = aparelho.pede(quem, g)
            if usou and str(r).startswith(('toquei', 'cheguei')): resto = _depois(resto, usou)
            if str(r).startswith('sem o meu corpo'): return 'não achei o meu corpo no celular agora'
            if isinstance(r, dict):   # o que o corpo VIU (a foto, a tela do dono): a imagem vai no balão; o resto é a frase do que fez
                m = _foto(r)
                if r.get('erro') or not (m or r.get('textos')): return 'não deu: %s' % (r.get('erro') or 'nada voltou')
                if m: marcas.append(m)
                return 'vi a tela' if g.get('faz') in ('olha', 've_dono', 've_video') else 'tirei a foto'
            return str(r)
        fala, deu, F = vigia.executa(passos, um)
        if not deu: return 'não achei como fazer agora: ' + fala   # não deu: quem decide é a conversa (pede_stella._segue_a_memoria)
        return ' '.join(marcas[:1] + ['\n'.join(leu) if leu else '; '.join(str(r) for _, r in F)])   # a marca na frente: o corte do tamanho nunca a parte · leu algo: a resposta é o que leu
    for _ in range(4):   # até 4 gestos numa frase (o mesmo teto dos vários passos)
        o = aparelho.pede(quem, {'faz': 'olha'})
        tx = o.get('textos', []) if isinstance(o, dict) else []
        alvo, usou = _acha_botao(resto, tx)
        if alvo: g = {'faz': 'toca', 'texto': alvo}
        else:
            t = _tela_da_frase(resto, telas)
            if not t: break
            g, usou = {'faz': 'vai', 'tela': t['tela']}, _ditas(t['tela'])
        r = str(aparelho.pede(quem, g)); feitos.append(r); usadas += usou
        if not (r.startswith('toquei') or r.startswith('cheguei')): break
        resto = _depois(resto, usou)
    if any(w in _FOTO and w not in usadas for w in _ditas(busca)) and all(r.startswith(('toquei', 'cheguei')) for r in feitos):   # (a palavra que é o nome de um botão já foi usada por ele)
        r = aparelho.pede(quem, {'faz': 'foto'}); m = _foto(r) if isinstance(r, dict) and r.get('jpg') else None
        if m: return m + ' ' + '; '.join(feitos + ['tirei a foto'])
        feitos.append('não deu a foto: %s' % str(r.get('erro') if isinstance(r, dict) else r)[:120])
    return '; '.join(feitos)


def _andamento(busca, robo):
    """O QUE O PC ESTÁ FAZENDO AGORA (dono 21/12 08:16–08:52: "A obra terminou?" → "Verifico e respondo", e nada era verificado — work/esbocos/
    fala-acao, parte 2): os pedidos que o PC está trabalhando, o passo de cada um e os olhos que estão trabalhando — os MESMOS dados que já
    alimentam as câmeras e o balão do app (central/trabalho: _RODANDO, passo, _olhos_do_argus) — e como terminaram os últimos (o registro
    trabalho.log da caixa; dos 3 mais novos, o que o pedido contou ao dono). Só no corpo do PC, onde o plantão roda os trabalhos; fora dele (a
    nuvem) não há o que ler: None. No lugar do "andamento das sessões" (pede_stella._andamento: lia docs/status/sessoes, das sessões que
    acabaram em 20/12, e só entrava quando a frase tinha certas palavras).
    O FORMATO É O DO SABER (bibliotecaria.sabe: as peças separadas por " | "): cada peça é UMA frase que se lê sozinha — o último pedido
    primeiro (21/12 09:14, na mesa: com tudo numa peça só, em linhas, o Intelecto copiava a 1ª linha, "nenhum trabalho rodando", e
    respondia isso a "o último pedido deu certo?")."""
    T = sys.modules.get('trabalho')
    if T is None or os.environ.get('STELLA_TRABALHO'): return None
    import time
    so = lambda t, n: ' '.join(str(t or '').split())[:n]
    agora = []
    for e in list(T._RODANDO.values()):
        if 'log' not in e: continue
        for p in e.get('P') or [e.get('p') or {}]:
            if not p.get('id') or p['id'] in (e.get('feitos') or set()): continue
            agora.append('agora %s trabalha no pedido "%s", desde %s; o passo: %s' % (casa.o_a(p.get('robo') or p.get('papel')), so(T.o_que(p), 140),
                         time.strftime('%H:%M', time.localtime(e.get('t') or time.time())), T.passo(p['id'], p.get('papel'))))
        for o, d in T._olhos_do_argus(e).items(): agora.append('agora %s trabalha: %s' % (casa.o_a(o), so(d, 100)))
    fim, vistos = [], set()
    try: L = open(casa.pc_central('trabalho.log'), encoding='utf-8', errors='ignore').read().splitlines()[-200:]
    except OSError: L = []
    for l in reversed(L):   # o mais novo primeiro; de cada pedido, a última linha (o estado em que ficou)
        m = re.match(r'(\d\d/\d\d) (\d\d:\d\d):\d\d trabalho (\S+) → (\w+)', l)
        if not m or m.group(3) in vistos or m.group(4) == 'rodando': continue
        vistos.add(m.group(3)); o_que = ''
        if len(fim) < 3 and m.group(3).split('-')[0] not in casa.SO_DO_DONO:   # (o que ele conversa com a Elia é só deles) dos 3 mais novos, o que o pedido contou ao dono (o resultado no ramo dele) — o log só tem o número
            try:
                r = T.resultado(casa.raiz(), {'id': m.group(3), 'papel': m.group(3).split('-')[0].upper()}) or {}
                v = sys.modules.get('vigia'); o_que = so(v.para_o_dono(r.get('resumo')) if v else r.get('resumo') or r.get('motivo'), 200)
            except Exception: o_que = ''
        fim.append('%s (às %s) %s%s' % ('o último pedido terminado' if not fim else 'o pedido antes dele' if len(fim) == 1 else 'um pedido de antes', m.group(2),
                   {'pronto': 'deu certo', 'erro': 'parou com erro', 'parado': 'foi parado'}.get(m.group(4), m.group(4)), (': ' + o_que) if o_que else ''))
        if len(fim) >= 5: break
    try:   # o estudo da folha (central/estuda.folha: o mesmo estado dos Controles da Stella)
        sys.path.insert(0, casa.central()); import estuda; e = estuda.folha(casa.pc_central())
        if e.get('estado') == 'estudando': agora.append('agora a Stella estuda a folha, desde %s' % str(e.get('em'))[11:16])
        elif e.get('resumo'): fim.insert(0, 'o último estudo da Stella terminou às %s: %s' % (str(e.get('em'))[11:16], json.loads(e['resumo']).get('conta') or 'nada para estudar'))
    except Exception: pass
    try:
        import livre; a_ = livre.agora()   # a prova que ela faz agora, com ou sem a folha
        if a_: agora.append('a Stella diz: "%s"' % a_)
        fim += livre.conta(casa.pc_central())   # o que a Stella quis fazer no tempo livre (o caderno dela)
    except Exception: pass
    return ' | '.join((agora or ['agora não há nenhum trabalho rodando no PC']) + fim)


def _material_sem_aprovar(CX):   # o rascunho de material mais novo que o dono ainda não aprovou (o cartão: ponte_stella.aula_da_fala)
    for f in sorted(glob.glob(os.path.join(CX, 'aulas', '*.json')), key=os.path.getmtime, reverse=True):
        try: a = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if a.get('material'): return '' if a.get('estado') == 'aprovada' else ': o material "%s" ainda espera o senhor aprovar no cartão' % a['titulo']
    return ''


def _estudos(faz):
    """OS ESTUDOS PELA CONVERSA (dono 21/12 21:17–21:18: "eu pedi para a stella iniciar os estudos, acredita que a coitada NÃO consegue iniciar
    os próprios estudos?" · "faça essa ligação"): o MESMO estudo da folha que os Controles da Stella ligam (central/estuda.folha — o plantão
    estuda: plantao.estudo_da_folha) e a mesma parada de antes (estuda.pede_parar: a placa livre). Quem decide que a frase pede isso é o
    Intelecto (a ferramenta que ele determina, maior.monta) ou a ficha — nunca uma palavra fixa (a ordem "Stella, para os estudos" saiu).
    Só no PC (é lá que se estuda); só com as mãos do dono (quem)."""
    def f(busca, robo, quem=None):
        if not quem: return ''
        sys.path.insert(0, casa.central()); import estuda; CX = casa.pc_central()
        if not os.path.isdir(CX): return 'os estudos são no PC, e daqui (a nuvem) não os ligo'
        e = estuda.folha(CX).get('estado') or 'parado'
        if faz == 'estudar':
            if e == 'estudando': return 'já estou estudando a folha'
            import estudo; F = estudo.folha()   # (a memória) o que espera na folha: vazia, não há o que começar — e ela diz (21/12 23:13: "ela começou mesmo ou é mais uma frase vazia?")
            if not F: return 'não tenho nada na folha para estudar' + _material_sem_aprovar(CX)
            A = [x['pergunta'] for x in F if x['novo'].get('tipo') == 'aula']
            estuda.folha(CX, 'estudando', 'dono (conversa)')
            return 'comecei os estudos: %s. O professor lê e a escola faz a prova; quando terminar, pergunte como fui' % ('; '.join(['a aula "%s"' % t for t in A] + (['%d linha%s da folha' % (len(F) - len(A), 's' if len(F) - len(A) > 1 else '')] if len(F) > len(A) else [])))
        estuda.pede_parar(CX, 'dono (conversa)')
        if e == 'estudando': estuda.folha(CX, 'pausado', 'dono (conversa)')
        return 'parei os estudos: a placa ficou livre%s' % (' e a folha pausada (continua de onde ficou)' if e == 'estudando' else '')
    return f


def _foto_do_boletim(busca, robo, quem=None):
    """as notas dela, no balão (cerebro/livre.fotografa_o_boletim). Só o dono pede (quem)."""
    if not quem: return ''
    sys.path.insert(0, casa.central()); import livre; return livre.fotografa_o_boletim()


def _parar_trabalho(busca, robo, quem=None):
    """PARE É PARA PARAR (dono 26/12 14:14–14:15: "Parem imediatamente, OS DOIS" · "Argus e Stella, parem, só PAREM", e nada parava: a ordem esperava atrás do trabalho): o que está sendo feito por quem
    ele chamou (o Intelecto disse; nenhum nome = todos; a sós com um, ele) para na hora — central/trabalho.para_tudo; a Stella, também o estudo dela. Só com as mãos do dono (quem)."""
    if not quem: return ''
    import intelecto; de = intelecto.para_quem(); de = [str(x).lower() for x in ((robo,) if de is None else de)]
    T = sys.modules.get('trabalho'); saiu, segue = T.para_tudo(de) if T else ([], [])
    diz = lambda L: ' e '.join('%s ("%s")' % (casa.o_a(q), o[:80]) for q, o in L)
    sys.path.insert(0, casa.central()); import estuda; CX = casa.pc_central()
    e = _estudos('parar')(busca, robo, quem) if (not de or casa.STELLA in de) and os.path.isdir(CX) and estuda.folha(CX).get('estado') == 'estudando' else ''
    if not saiu and not e: return 'não havia nada rodando' + ('. Quem trabalha agora é %s; se é para parar também, me diga' % diz(segue) if segue else '')
    return '; '.join(x for x in ('parei %s, e o que já estava feito ficou guardado' % diz(saiu) if saiu else '', e, 'continua %s' % diz(segue) if segue else '') if x)


def _calculadora(busca, robo):   # ela monta a conta, o programa a faz (fonte/calculadora.py)
    from fonte import calculadora; return calculadora.responde(busca, robo)


def _pesquisar(busca, robo):   # ela diz o que procurar, e o navegador do PC procura e lê (fonte/pesquisa.py)
    from fonte import pesquisa; return pesquisa.responde(busca, robo)


def _onde_estou(busca, robo):   # o corpo que está respondendo AGORA (10/12: o cérebro dizia "estou na nuvem" no PC — lia a conversa e chutava)
    sys.path.insert(0, casa.central()); import vigia; return vigia.quem_sou()


def _exercicio_do_bug(busca, robo, quem=None):
    """o exercício do bug (dono 07/12 00:00) com os olhos e as mãos do Argus: dois aparelhos novos no PC, uns 2 minutos (aparelho.exercicio). Só o dono pede (quem)."""
    if not quem: return ''
    if os.environ.get('STELLA_TRABALHO'): return 'não dá daqui: o exercício é no PC, e agora eu estou na nuvem'
    sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
    r = aparelho.exercicio(casa.pc_central('aprendizado')); return r[:1].lower() + r[1:]


def _ir_para_a_nuvem(busca, robo, quem=None):
    """o PC sai da conversa pelo prazo que o dono disse, ou 15 minutos (vigia.vai_para_a_nuvem). Só o dono pede (quem)."""
    if not quem: return ''
    sys.path.insert(0, casa.central()); import vigia; m = re.search(r'(\d{1,3})\s*min', busca)
    r = vigia.vai_para_a_nuvem(casa.pc_central(), int(m.group(1)) if m else None); return r[:1].lower() + r[1:]


# AS FERRAMENTAS DO ARGUS — UMA LISTA SÓ, TODAS SEMPRE COM ELE (dono 15/12 12:47: "Todas as ferramentas dele precisam estar sempre com
# ele, independente do motor ou se ta usando a memória"; 12:53: "TA TUDO ESPALHADO"). Antes: as 8 consultas aqui, os 9 comandos da sessão
# em outra lista (OLHOS_FERRAMENTA), a linha "Ferramentas" escrita à mão no caderno (que ainda filtrava) e o texto fixo da conversa.
# nome → (para que serve — vai na pergunta · a função que roda NA HORA, ou None = quem roda é a SESSÃO dele · o comando da sessão).
# Na conversa ele pede qualquer uma do mesmo jeito ({"consulta": …}): a que tem função roda na hora; a que não tem, o pedido vai à sessão
# dele já com o comando (para_sessao). A sessão lê esta mesma lista: python3 work/stella/cerebro/fonte/ferramentas.py
FERRAMENTAS = {
    'onde_estou': ('onde VOCÊ está agora (no PC ou na nuvem), a sua versão e desde quando — nunca responda isso de cabeça', _onde_estou, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<o quê>"' % 'onde_estou'),
    'memoria': ('as decisões do dono, o mapa do que foi aprovado, os documentos e os 10 conhecimentos (o jeito de pensar, os caminhos, os botões, as telas, o design, a loja, quem conserta o quê, os defeitos conhecidos, o vocabulário do dono, os casos resolvidos)', _memoria,
                'python3 work/stella/memoria/indice.py busca "<assunto>"  ·  os planos do dono: python3 work/stella/memoria/planos.py busca "<palavras>" | cartao argus "<assunto>" | falas "<assunto>" | mapa'),
    'girias': ('as gírias e abreviações que a casa conhece e o que cada uma quer dizer (kd = cadê, vc = você…)', _girias, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<a frase>"' % 'girias'),
    'calculadora': ('FAZER UMA CONTA com os números que a pessoa disse: parcelas, desconto, porcentagem, troco, quanto dá no total, dólar em guarani com a cotação dita — nunca calcule de cabeça', _calculadora, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<a pergunta, com os números>"' % 'calculadora'),
    'pesquisar_na_internet': ('PROCURAR NA INTERNET o que não é da casa (um fato, uma pessoa, um lugar, como se faz uma coisa): abre o navegador do PC, escreve num site de busca, lê o que apareceu e a primeira página — traz o que LEU, com o endereço; se o site barrar, diz que barrou', _pesquisar, 'python3 work/stella/cerebro/fonte/pesquisa.py "<o que procurar>"'),
    'casos': ('o que já deu certo ou errado das outras vezes, em pedidos parecidos, e as lições da sua área', _casos, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<o quê>"' % 'casos'),
    'andamento': ('o que o PC está RODANDO agora e como terminou o que ele rodou por último (terminou, parou com erro, foi parado): os pedidos e o passo de cada um, os olhos trabalhando, o ESTUDO da folha (se está estudando, a nota da prova, o que errou) e o que a Stella fez no TEMPO LIVRE de hoje', _andamento, 'python3 tools/status.py pc <id>  ·  o registro: Stella/central/trabalho.log'),
    'mudou_hoje': ('o que MUDOU no projeto hoje (o que foi enviado) e o que o Claudinho está fazendo nele (o status)', _mudou_hoje, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<o quê>"' % 'mudou_hoje'),
    'tela': ('como uma tela do app foi aprovada (o que tem nela)', _tela, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<o quê>"' % 'tela'),
    'botao': ('o que um botão do app faz e onde ele fica', _botao, 'python3 work/stella/cerebro/fonte/ferramentas.py consulta %s "<o quê>"' % 'botao'),
    'maos': ('TOCAR um botão ou IR a uma tela no aparelho (o código acha o alvo na frase e na tela; a busca = a frase do dono)', _maos, 'python3 work/stella/cerebro/maos/olho.py <OLHO> ' + 'olha | vai "<tela>" | toca "<botão>"   (cada olho tem o aparelho dele, filmado ao vivo para o dono; o seu é ARGUS)'),
    'tela_do_dono': ('VER A TELA DO CELULAR DO DONO: o que está aberto no celular dele agora, ou o que piscou, travou ou apagou nele há pouco (os últimos 20 segundos) — é o que fazer quando ele pede para olhar o celular ou a tela dele; você TEM como ver, por aqui', None,
                     'python3 work/stella/cerebro/maos/olho.py ARGUS ve_dono   (o .jpg da tela dele agora: leia a imagem com o Read)  ·  ve_video   (os últimos 20 s: os momentos em que piscou, travou ou apagou, com as fotos)  ·  não veio = diga a ele o motivo que voltou, e nunca descreva uma tela que você não viu'),
    'exercicio_do_bug': ('FAZER O EXERCÍCIO DO BUG: uma cópia do app com um defeito escondido, e os olhos do Argus o procuram (uns 2 minutos)', _exercicio_do_bug, 'python3 work/stella/cerebro/fonte/ferramentas.py (só pela conversa)'),
    'ir_para_a_nuvem': ('SAIR DO PC E IR PARA A NUVEM por alguns minutos: a nuvem atende o dono no lugar do PC, que volta sozinho', _ir_para_a_nuvem, 'python3 work/stella/cerebro/fonte/ferramentas.py (só pela conversa)'),
    'estudar': ('COMEÇAR os estudos da folha agora (o professor lê o que espera nela — o material aprovado e o que você não soube — e a escola prova) — é o que fazer quando o dono pede para estudar; nunca só dizer que vai estudar', _estudos('estudar'), 'python3 work/stella/central/estuda.py (o mesmo estudo da folha dos Controles da Stella)'),
    'parar_estudos': ('PARAR os estudos agora (a placa fica livre; a folha pausada continua de onde ficou)', _estudos('parar'), 'python3 work/stella/central/estuda.py (o mesmo parar dos Controles da Stella)'),
    'parar_trabalho': ('PARAR NA HORA o que está sendo FEITO para o dono, por você ou pelos outros: o trabalho que ele mandou, a resposta que ainda estão pensando', _parar_trabalho, 'python3 tools/status.py para-pc <id>'),
    'foto_do_boletim': ('TIRAR UMA FOTO do BOLETIM da Stella e mandar no chat, para o dono ver as notas das provas dela, de todas as matérias', _foto_do_boletim, 'python3 work/stella/cerebro/livre.py (a foto sai no PC, pela conversa)'),
    'confere_tela': ('CONFERIR uma tela do app de hoje (o Teste publicado) com o retrato aprovado: abre, compara peça por peça e diz o que está diferente (a busca = o nome da tela; demora uns 20 s) — é o que fazer quando o dono pede para conferir/checar uma tela, nunca responder de memória', _confere_tela, 'python3 work/stella/cerebro/maos/olho.py <OLHO> ' + 'confere "<tela>"'),
    'confere_app': ('CONFERIR O APP e dar o SELO: a rápida (o que mudou), a inteligente (a força da completa só nas telas do pedido; dá o selo inteligente, sobre o último completo) e a completa (tudo; ~30 min) — a sua sessão roda', None,
                    'python3 work/stella/robos/argus/setor_app/porta.py rapida [--pedido <item> | --telas "A, B"] | inteligente --pedido <item> | completa  ·  o selo: python3 work/stella/robos/argus/motor/selo.py app'),
    'confere_site': ('CONFERIR O SITE e dar o selo dele (as conferências do site, os retratos, os toques, o medidor) — a sua sessão roda', None,
                     'python3 work/stella/robos/argus/setor_site/porta.py rapida | completa  ·  o selo: python3 work/stella/robos/argus/motor/selo.py site'),
    'esboco_montavel': ('fazer um ESBOÇO montável: a mudança aplicada numa cópia do app (o src/ real não muda), Hoje × Proposta — a sua sessão faz, com o olho Traço', None,
                        'work/stella/robos/argus/motor/esboco.py (prepara) · na mesa: python3 tools/esbocos_mesa.py'),
    'olho_com_motor': ('um trabalho PESADO ou MECÂNICO num olho (mudar o app, o site, a nuvem; rodar algo longo) — a sua sessão reparte, cada parte com o motor que a escada der', None,
                       'python3 tools/status.py pede-pc <PAPEL> "<a tarefa completa>" [haiku|sonnet|opus]  ·  pc <id>  ·  para-pc <id>  ·  nota-pc <id> certo|corrigido ["o quê"]  ·  notas'),
    'confere_parte': ('conferir a parte que um olho devolveu (OBRIGATÓRIO na sessão: o app/site pela porta, a resposta pela fonte e os números medidos; a escada aprende com o resultado)', None,
                      'python3 work/stella/cerebro/fonte/confere.py parte <pedido> <OLHO> <motor> <peso> --resposta "<o que o olho disse>" --fonte <arquivos que ele leu; a tela do aparelho dele: tela:<OLHO>>  ·  "subir" → a mesma parte no motor de cima e de novo com --compara "<a resposta de cima>" --modelo-cima <motor>'),
    'status': ('quem faz o quê, a Fila e os recados; marcar antes de mexer (a sua sessão)', None, 'python3 tools/status.py ler|comeco|fim|fila|recado <SESSÃO> …'),
    'bateria': ('o peso da conversa da sua sessão: diz quando recarregar e por quê', None, 'python3 work/stella/robos/argus/bateria.py'),
}

_ENSINO = [None, {}]   # (quando o arquivo mudou, o que ele diz)


def ensino(nome=None):
    """O ENSINO DE CADA FERRAMENTA (dono 24/12 16:40: "futuras ferramentas… ela tem que já ir se adaptando sempre"): fonte/ferramentas-ensino.json,
    um registro por ferramenta — o que ela NÃO faz (vai na linha que ele lê, em lista()), as falas que a pedem e as parecidas que não (a prova:
    escola/entrada.prova_ferramentas) e como a Central conta. Ferramenta nova = a linha em FERRAMENTAS + o registro dela lá: nada mais muda."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ferramentas-ensino.json'); m = os.path.getmtime(p)
    if _ENSINO[0] != m: _ENSINO[:] = m, {k: v for k, v in json.load(open(p, encoding='utf-8')).items() if k != '_sobre'}
    return _ENSINO[1] if nome is None else _ENSINO[1].get(nome) or {}


PROVADAS = 'ferramentas-provadas.json'   # na caixa do PC: a prova das ferramentas mais nova {marca, em, notas: {a ferramenta: [certas, de]}, errou}


def marca():
    """o que a prova das ferramentas mede, num número: a lista de cada um, o ensino e a aula que ele usa (a leitura: 'situacao'). Mudou = ela faz a prova de novo (cerebro/ciclo)."""
    import zlib; from intelecto import maior
    return '%08x' % zlib.crc32((''.join(lista(robo=r) for r in casa.CONVERSAM) + json.dumps({n: {k: v for k, v in x.items() if k not in DO_BALAO} for n, x in ensino().items()}, ensure_ascii=False, sort_keys=True) + maior.aula('situacao')[0]).encode('utf-8'))   # o que o balão mostra (DO_BALAO) não é da prova


FAZEM = ('maos', 'exercicio_do_bug', 'ir_para_a_nuvem', 'confere_tela', 'estudar', 'parar_estudos', 'parar_trabalho', 'foto_do_boletim'); DO_CADERNO = ('foto_do_boletim',)   # as que FAZEM: o que devolvem já é a resposta ao dono, sem motor (pede_stella._segue_a_memoria); as
                                   # outras LEEM — a memória manda consultar antes de pensar e o motor só diz o que elas acharam


# O QUE FAZER COM UMA FALA (dono 26/12 00:37: "Quero que TODOS os robôs tenham essa idéia"; work/esbocos/o-que-fazer): na MESMA leitura em que entende, o Intelecto diz qual das três saídas é
# a dela (maior.gaveta → intelecto.decidiu) — o NOME de uma ferramenta de quem responde · CONVERSAR (basta falar) · OUTRA (quer uma coisa que nenhuma delas faz: sobe a quem pensa). Assim uma
# fala bonita nunca passa por feito: ou uma ferramenta rodou, ou era só conversa, ou subiu.
CONVERSAR, OUTRA = 'conversar', 'outra coisa'
ACAO = ('mexer', 'criar', 'entregar')   # as ações que mudam alguma coisa ("que_acao" da leitura): olhar e nenhuma não são trabalho (intelecto.mandou)


_GANHAS = [None, {}]   # (a marca do caderno das fichas, as ferramentas que ela ganhou): só se lê de novo quando o caderno muda


def ganha_de(f):
    """o NOME da ferramenta que a Stella ganhou com esta ficha (a receita que o dono aprovou e que só lê), ou '': um lugar só para o nome — a lista (ganhas) e a dica de quem responde (vigia._pela_vontade)"""
    r = f.get('resolve') if isinstance(f, dict) and isinstance(f.get('resolve'), dict) else {}; P = r.get('passos') or []
    n = re.sub(r'[^a-z0-9]+', '_', str((f or {}).get('situacao') or '').lower()).strip('_') if isinstance(f, dict) else ''
    ok = n and r.get('de') == 'dono' and f.get('oficio') in (casa.TODOS, casa.STELLA) and any(p.get('programa') for p in P) and all(p.get('programa') or p.get('ferramenta') for p in P)
    return n if ok else ''


def ganhas():
    """AS FERRAMENTAS QUE A STELLA GANHOU (dono 28/12 20:14–20:24: "não é uma aula, ela tem que aprender automaticamente; o que tenho que ver é se a ferramenta é o que eu quero e dali eu aprovo para ela usar"): a RECEITA que ele
    aprovou e que só LÊ (a ficha da situação: resolve.passos, de 'dono' — ponte_stella.aprova_aula) é uma FERRAMENTA, na mesma lista das da casa (de_quem): aparece no que a leitura pode dizer e no que a Stella pode escolher, com a
    linha de para que serve, e quem a roda é quem já segue as receitas (_maos). Até aqui a receita ficava só na ficha: aprovada a pesquisa, ela disse "já estou buscando", e não buscou. → {o nome: (o que faz, a função, None)}"""
    sys.path.insert(0, casa.memoria()); import aprende
    try: m = os.path.getmtime(aprende.pasta('assuntos.jsonl'))
    except OSError: m = None
    if m is None or _GANHAS[0] != m:
        G = {}
        for f in aprende.fichas():
            n = ganha_de(f)
            if not n or n in FERRAMENTAS: continue   # a casa passou a ter uma com este nome (29/12: a pesquisa pelo navegador): vale a da casa, e a receita fica na ficha, sem rodar
            r = f['resolve']; P = r['passos']
            G[n] = (' — '.join(x for x in (str(r.get('faz') or f.get('em_palavras') or f['assunto']).strip(), str(r.get('regra') or '').strip()) if x), (lambda P: lambda busca, robo, quem=None: _maos(busca, robo, quem, P))(P), None)
        _GANHAS[:] = m, G
    return _GANHAS[1]


def de_quem(robo='argus', aula=None):
    """AS FERRAMENTAS DE CADA UM, num lugar só → {o nome: (o que ela faz, a função, o comando da sessão)}: as da casa (FERRAMENTAS) são de todos os robôs; quem é só do dono (casa.SO_DO_DONO:
    a Elia) tem as dela — a Bíblia e a aula que ele tem aberta na tela (biblia.ferramentas)."""
    if robo not in casa.SO_DO_DONO: return dict(FERRAMENTAS, **ganhas()) if robo == casa.STELLA else FERRAMENTAS   # as da casa, e as que ela ganhou (ganhas)
    from fonte import biblia; return biblia.ferramentas(aula)


def saidas(robo='argus', aula=None):
    """tudo o que o Intelecto pode dizer que se faz com uma fala a este robô"""
    return tuple(de_quem(robo, aula)) + (CONVERSAR, OUTRA)


def viva(nome, robo='argus', busca='', aula=None, quem=None):
    """A RESPOSTA VIVA da memória (aprende.pronta: "{onde estou}" numa resposta pronta; e o SABER que a bibliotecária leva à mesa do
    Intelecto maior — bibliotecaria.para_montar, 19/12 — com a frase do dono na busca): a consulta com esse nome, feita na hora — o MESMO lugar das
    consultas do cérebro (um mecanismo só; aqui entrará o prazo/frete das transportadoras). None = não há essa consulta, ou ela não achou.
    A fonte da Elia traz as falas já escritas, e não um texto (biblia.Mesa)."""
    k = re.sub(r'[\s_]+', '_', (nome or '').strip().lower()); F = de_quem(robo, aula)
    if k not in F: return None
    try: t = F[k][1](busca, robo, quem) if quem and F[k][1].__code__.co_argcount >= 3 else F[k][1](busca, robo)   # quem = o carimbo de quem pede: a que ela ganhou só roda com ele (_maos)
    except Exception: return None
    return (t or '').strip()[:LONGAS.get(k, TAM)] or None if isinstance(t, (str, type(None))) else t


DO_BALAO = ('faz', 'avisa')   # as linhas do ensino que só dizem o que o balão da conversa mostra: a prova das ferramentas não as mede (marca)


def avisa(nome):
    """ela FALA antes de usar esta ferramenta ("Vou pesquisar isso, senhor")? Só a que o ensino marca: a pesquisa, que abre a câmera (dono 31/12 05:13–05:16). Nas outras, quem diz o que ela está fazendo é o balão (no_balao)"""
    return bool(ensino(nome).get('avisa'))


def no_balao(nome=None):
    """O PASSO DELA VAI AO BALÃO, no lugar do "pensando…" (dono 31/12 05:13: "Carregando ferramenta · Usando calculadora"), pelo caminho que a câmera da pesquisa já usa (escada.ouvinte: 'passo' → ponte_stella: andamento).
    Sem nome = ela ainda prepara o que entrega; com nome = o que o ensino dela diz ("faz"; a que ainda não tem, pelo próprio nome). Fora de uma conversa não há quem ouça, e nada acontece."""
    e_ = sys.modules.get('escada'); ouve = e_.ouvinte() if e_ else None
    if ouve: ouve('passo', (ensino(nome).get('faz') or 'usando %s' % str(nome).replace('_', ' ')) + '…' if nome else 'carregando a ferramenta…')


def linha(nome, robo='argus', aula=None):
    """o que uma ferramenta faz e o que ela NÃO faz (o ensino dela), como quem escolhe a lê: na ficha (lista) e na vontade da Stella (livre.responde)"""
    nao = ensino(nome).get('nao'); return de_quem(robo, aula)[nome][0] + (' · NÃO FAZ: ' + nao if nao else '')


def lista(entre='; ', robo='argus', aula=None):
    """a frase das ferramentas para a pergunta: TODAS as de quem responde, sempre (dono 15/12), com o que cada uma NÃO faz (o ensino dela). entre = o que separa uma da outra (a ficha do
    robô que a bibliotecária leva ao Intelecto traz cada ferramenta na sua linha: bibliotecaria.quem_responde)."""
    return entre.join('"%s" = %s' % (n, linha(n, robo, aula)) for n in de_quem(robo, aula))


def da_sessao(nome):
    """a ferramenta que quem roda é a SESSÃO dele (sem função para rodar na hora)?"""
    f = FERRAMENTAS.get(str(nome or '').strip().lower()); return bool(f) and f[1] is None


def so_consulta(nome, robo='argus', aula=None):
    """a ferramenta dele que só TRAZ o que dizer (a resposta sai com o que ela trouxe)? As outras FAZEM (FAZEM), ou quem as roda é a sessão"""
    return nome in de_quem(robo, aula) and nome not in FAZEM and not da_sessao(nome)


def so_le(passos):
    """a receita de uma ficha (os passos que o dono aprovou) só LÊ — programas que só leem, consultas e o olhar da própria tela —, e não mexe no aparelho nem começa nada?"""
    return bool(passos) and all(p.get('programa') or p.get('faz') == 'olha' or p.get('ferramenta') and p['ferramenta'] not in FAZEM for p in passos)


def conclui(f, pensada=''):
    """o que o Intelecto disse na leitura tem CONSEQUÊNCIA (24/12): A LINHA QUE ELE COPIOU NÃO É DA FERRAMENTA QUE ELE ESCREVEU = não é ela, é a situação que ele achou (26/12: "pode ser" achou "pode-seguir"
    e saiu parar_trabalho; nas 251 leituras do dia, as 29 assim estavam todas erradas) · deu uma ideia, ou só comentou = nenhuma ferramenta que MEXE ou CRIA roda: é conversa · quer que se CRIE ou mude algo
    ("que_acao") = nenhuma que só olha ou mexe (consultar não escreve o resumo, tocar não conserta): sobe a quem faz · quer que alguma coisa se MEXA (guarda, começa, troca) = nenhuma que só consulta
    (procurar na memória não guarda nada: "Guarda sim" saía "Vou guardar"): sobe também · mandou PARAR = para, seja qual for a palavra que ele usou para a ação (26/12: "pare agora mesmo" lido como "criar" subia) · só quer SABER = nenhuma que mexe ("o que acontece quando eu aperto Vender?" apertava) · PERGUNTOU, e a situação de uma candidata é exatamente essa ("bate") = a memória
    já responde: é conversa (26/12) · MANDOU FAZER, ou disse sim ao que o robô propôs, e nenhuma ferramenta é a disso = conversar não basta (26/12 15:23: "Concordo plenamente, vamos fazer" saiu "Alegra ouvir isso", e nada começou): sobe ·
    A RESPOSTA VOLTA A QUEM PERGUNTOU ("volta": ele respondeu, ou quem pensa deixou uma pergunta e a fala dele continua o assunto): não é para a mesa inteira (aprende.pela_mesa), e, se quem falou foi
    quem pensa (pensada: a última fala do robô, quando foi a cabeça), sobe a ela, e não a uma frase pronta (26/12 15:26: "o fio da conversa não adianta nada, pq ela simplesmente corta o assunto") · com a aula da ELIA no ar, o que ele anotou da resposta diz o que ela pede: acolher, ou ajudar (biblia.ouviu) · só COMENTOU (cumprimentou, agradeceu, contou o que sente) = nenhum
    versículo que ele não pediu. O tipo de cada ferramenta é do registro dela (ensino: "acao").
    Um lugar só, para a conversa (intelecto/maior._entende) e para a prova da escola (treina.aula)."""
    if not isinstance(f, dict): return f
    from fonte import biblia
    if biblia.ouviu(f): return f
    faz = str(f.get('o_que_fazer') or ''); linha = (FERRAMENTAS.get(faz) or ganhas().get(faz) or biblia.FAZ.get(faz) or ('',))[0]
    if linha and 'a_linha' in f:
        de = lambda t: {w for w in re.findall(r'[^\W_]{3,}', casa.sem_acento(t).lower())}; w = de(str(f['a_linha']))
        if len(w & de(faz + ' ' + linha)) * 2 < max(len(w), 1): f['o_que_fazer'] = CONVERSAR
    tipo = ensino(str(f.get('o_que_fazer') or '')).get('acao'); ele = f.get('ele'); volta = ele == 'respondeu' or '?' in pensada and f.get('continua') == 'continua'
    if volta: f['volta'] = True
    if tipo and (ele == 'deu uma ideia' or ele == 'comentou' and tipo != 'olha') or ele == 'comentou' and f.get('o_que_fazer') in biblia.FAZ: f['o_que_fazer'] = CONVERSAR
    elif f.get('que_acao') == 'criar' and tipo in ('olha', 'mexe') or f.get('que_acao') == 'mexer' and tipo == 'olha' and so_consulta(f['o_que_fazer']) or f.get('que_acao') == 'olhar' and tipo in ('mexe', 'para'): f['o_que_fazer'] = OUTRA
    elif f.get('o_que_fazer') == OUTRA and ele == 'perguntou' and f.get('bate') == 'sim': f['o_que_fazer'] = CONVERSAR
    elif f.get('o_que_fazer') == CONVERSAR and (ele in ('mandou', 'respondeu') and f.get('que_acao') in ACAO or volta and pensada): f['o_que_fazer'] = OUTRA
    return f


def para_sessao(pedido, mensagem):
    """o pedido à sessão do Argus quando a conversa pede uma ferramenta que é dela: qual, para quê e as palavras do dono (o comando ela
    lê nesta lista: ferramentas.py) — curto: cabe no pedido"""
    n = str(pedido.get('onde') or '').strip().lower()
    return 'use a sua ferramenta %s (o comando: ferramentas.py) para: %s. O dono escreveu: "%s"' % (n, str(pedido.get('busca') or '')[:80], str(mensagem or '')[:230])


def consulta(pedido, robo='argus'):
    """faz UMA consulta pedida pelo cérebro → o texto do que achou (≤ TAM), ou a frase de "não achei". Nunca levanta erro."""
    if not isinstance(pedido, dict): return 'consulta inválida (não achei nada).'
    onde = str(pedido.get('onde') or '').strip().lower(); busca = str(pedido.get('busca') or '')[:200]
    if onde not in FERRAMENTAS: return 'a ferramenta "%s" não existe (não achei nada).' % onde
    if da_sessao(onde): return ('a ferramenta "%s" roda pela sua sessão, com: %s' % (onde, (FERRAMENTAS[onde] + (None,))[2]))[:TAM]
    try: t = (FERRAMENTAS[onde][1](busca, robo, **({'quem': pedido['quem']} if pedido.get('quem') else {}), **({'passos': pedido['passos']} if pedido.get('passos') else {})) or '').strip()   # quem = de quem são as mãos; passos = o como fez da ficha
    except Exception as e:   # A FERRAMENTA QUEBROU ≠ NÃO ACHOU (mesa 14/12 08:49: a confere_tela falhou e o Argus disse "não achei retrato da
        # Ajustes" — o erro era engolido e virava "não achei"): diz que falhou e o porquê, para ele não afirmar o que não é
        return ('a consulta "%s" FALHOU agora (não é que não exista): %s: %s' % (onde, type(e).__name__, str(e)[:160]))[:TAM]
    return t[:None if pedido.get('passos') else TAM] if t else 'não achei nada sobre "%s" em %s.' % (busca, onde)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['consulta'] and len(a) > 2: print(consulta({'onde': a[1], 'busca': ' '.join(a[2:])}))
    else:
        print('AS FERRAMENTAS (uma lista só: as fixas, de todos, e no fim as que o dono aprovou para a Stella):')
        for n, f in de_quem(casa.STELLA).items(): print('  %s — %s\n      %s' % (n, f[0][:260], (f + (None,))[2]))
