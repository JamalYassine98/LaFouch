"""▤ A LISTA DAS FERRAMENTAS, UMA SÓ, para todos os robôs (dono 15/12: "todas as ferramentas dele precisam estar sempre com ele"): cada uma diz para que serve, e quem a roda. Quem responde
pede qualquer uma do mesmo jeito. Ferramenta nova é uma linha aqui e o ensino dela em ferramentas-ensino.json: nada mais muda.

    PROCURAR, o código acha: o agora (agora) · o que a casa já sabe (o_que_a_casa_sabe) · como o app é (como_o_app_e) · a conta (calculadora) · a internet (pesquisa) · um colega (o_colega)
    FAZER, o código faz: as mãos, e o que já aprendeu (as_maos) · conferir uma tela (as_maos) · começar e parar (comeca_e_para)
    SÓ A CABEÇA FAZ: as que não têm função aqui; o pedido vai à sessão dela com o nome
    AS QUE A STELLA GANHOU: a receita que ela aprendeu com a cabeça, só lê, e o dono aprovou (ganhas) · as da Elia estão na fonte dela (biblia)

Todas rodam por um lugar só (usa), e ela diz sempre uma de três coisas: o que trouxe · que não achou · que falhou, e por quê. É a página "A FONTE" do circuito.

    python3 work/stella/cerebro/fonte/ferramentas.py → a lista, para a cabeça · … consulta <nome> "<o quê>" → uma delas"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, json, os, re, time
import guarda_nuvem, quem_ouve
from fonte import agora, as_maos, calculadora, comeca_e_para, o_colega, o_que_a_casa_sabe, pesquisa
import como_o_app_e

MAX_CONSULTAS = 2                # quantas um motor pede numa mensagem só
TAM, LONGAS = 1500, {'pesquisar_na_internet': 3000}      # quantas letras uma traz; a que traz mais. A receita volta inteira: ela é a resposta
ESTA = 'python3 work/stella/cerebro/fonte/ferramentas.py'


def _por_aqui(nome, o_que='o quê'): return '%s consulta %s "<%s>"' % (ESTA, nome, o_que)


def _foto_do_boletim(busca, robo, quem=None):
    if not quem: return ''
    import boletim; return boletim.fotografa()


# o nome → (para que serve, como a lê quem escolhe · quem a roda na hora, ou None: a sessão da cabeça · como a cabeça a roda)
FERRAMENTAS = {
    'onde_estou': ('onde VOCÊ está agora (no PC ou na nuvem), a sua versão e desde quando — nunca responda isso de cabeça', agora.onde_estou, _por_aqui('onde_estou')),
    'memoria': ('as decisões do dono, o mapa do que foi aprovado, os documentos e os 10 conhecimentos (o jeito de pensar, os caminhos, os botões, as telas, o design, a loja, quem conserta o quê, os defeitos conhecidos, o vocabulário do dono, os casos resolvidos)', o_que_a_casa_sabe.memoria,
                'python3 work/stella/memoria/indice.py busca "<assunto>"  ·  os planos do dono: python3 work/stella/memoria/planos.py busca "<palavras>" | cartao argus "<assunto>" | falas "<assunto>" | mapa'),
    'girias': ('as gírias e abreviações que a casa conhece e o que cada uma quer dizer (kd = cadê, vc = você…)', o_que_a_casa_sabe.girias, _por_aqui('girias', 'a frase')),
    'calculadora': ('FAZER UMA CONTA com os números que a pessoa disse: parcelas, desconto, porcentagem, troco, quanto dá no total, dólar em guarani com a cotação dita — nunca calcule de cabeça', calculadora.responde, _por_aqui('calculadora', 'a pergunta, com os números')),
    'pesquisar_na_internet': ('PROCURAR NA INTERNET o que não é da casa (um fato, uma pessoa, um lugar, o tempo, como se faz uma coisa). O jeito: abre o Chrome do PC, escreve no %s (não trouxe? no %s), abre as páginas que apareceram, lê, e vê se alguma responde — traz o que LEU, com o endereço, e diz quando nenhuma respondeu, ou quando o site barrou' % (pesquisa.SITES[0][0], ', e depois no '.join(n for n, _ in pesquisa.SITES[1:])), pesquisa.responde, _por_aqui('pesquisar_na_internet', 'o que procurar')),
    'perguntar_ao_colega': ('PERGUNTAR A UM COLEGA o que é do ofício DELE, e não do seu (OS MEUS COLEGAS diz o que cada um faz; quem já conversa: %s). Comece a pergunta pelo nome dele. Ele responde na frente do dono, cada um no seu balão, e você conta ao dono o que ele disse, e que foi ele' % ', '.join(r.capitalize() for r in o_colega.quem_conversa()), o_colega.pergunta, _por_aqui('perguntar_ao_colega') + ' (só pela conversa)'),
    'casos': ('o que já deu certo ou errado das outras vezes, em pedidos parecidos, e as lições da sua área', o_que_a_casa_sabe.casos, _por_aqui('casos')),
    'andamento': ('o que o PC está RODANDO agora e como terminou o que ele rodou por último (terminou, parou com erro, foi parado): os pedidos e o passo de cada um, os olhos trabalhando, o ESTUDO da folha (se está estudando, a nota da prova, o que errou) e o que a Stella fez no TEMPO LIVRE de hoje', agora.andamento, 'python3 tools/status.py pc <id>  ·  o registro: Stella/central/trabalho.log'),
    'mudou_hoje': ('o que MUDOU no projeto hoje (o que foi enviado) e o que o Claudinho está fazendo nele (o status)', agora.mudou_hoje, _por_aqui('mudou_hoje')),
    'tela': ('como uma tela do app foi aprovada (o que tem nela)', como_o_app_e.tela, _por_aqui('tela')),
    'botao': ('o que um botão do app faz e onde ele fica', como_o_app_e.botao, _por_aqui('botao')),
    'maos': ('TOCAR um botão ou IR a uma tela no aparelho (o código acha o alvo na frase e na tela; a busca = a frase do dono)', as_maos.maos, 'python3 work/stella/cerebro/maos/olho.py <OLHO> olha | vai "<tela>" | toca "<botão>"   (cada olho tem o aparelho dele, filmado ao vivo para o dono; o seu é ARGUS)'),
    'tela_do_dono': ('VER A TELA DO CELULAR DO DONO: o que está aberto no app dele agora — é o que fazer quando ele pede para olhar o celular ou a tela dele; você TEM como ver, por aqui', None,
                     'python3 work/stella/cerebro/maos/olho.py ARGUS ve_dono   (o .jpg da tela dele agora: leia a imagem com o Read)  ·  só aparece o app LaFouch: outro app aberto no celular não se vê  ·  não veio = diga a ele o motivo que voltou, e nunca descreva uma tela que você não viu'),
    'exercicio_do_bug': ('FAZER O EXERCÍCIO DO BUG: uma cópia do app com um defeito escondido, e os olhos do Argus o procuram (uns 2 minutos)', as_maos.exercicio_do_bug, ESTA + ' (só pela conversa)'),
    'ir_para_a_nuvem': ('SAIR DO PC E IR PARA A NUVEM por alguns minutos: a nuvem atende o dono no lugar do PC, que volta sozinho', agora.ir_para_a_nuvem, ESTA + ' (só pela conversa)'),
    'estudar': ('ESTUDAR o que o dono mandou: a aula do assunto que ele disse; ou a folha, se é dela que ele fala (o professor lê o que espera nela, e a escola prova) — é o que fazer quando ele pede para estudar; nunca só dizer que vai estudar', comeca_e_para.estudar, 'python3 work/stella/central/estuda.py (o mesmo estudo da folha dos Controles da Stella)'),
    'parar_estudos': ('PARAR os estudos agora (a placa fica livre; a folha pausada continua de onde ficou)', comeca_e_para.parar_estudos, 'python3 work/stella/central/estuda.py (o mesmo parar dos Controles da Stella)'),
    'parar_trabalho': ('PARAR NA HORA o que está sendo FEITO para o dono, por você ou pelos outros: o trabalho que ele mandou, a resposta que ainda estão pensando', comeca_e_para.parar_trabalho, 'python3 tools/status.py para-pc <id>'),
    'foto_do_boletim': ('TIRAR UMA FOTO do BOLETIM da Stella e mandar no chat, para o dono ver as notas das provas dela, de todas as matérias', _foto_do_boletim, 'python3 work/stella/escola/boletim.py (as notas; a foto sai no PC, pela conversa)'),
    'confere_tela': ('CONFERIR uma tela do app de hoje (o Teste publicado) com o retrato aprovado: abre, compara peça por peça e diz o que está diferente (a busca = o nome da tela; demora uns 20 s) — é o que fazer quando o dono pede para conferir/checar uma tela, nunca responder de memória', as_maos.confere_tela, 'python3 work/stella/cerebro/maos/olho.py <OLHO> confere "<tela>"'),
    'confere_app': ('CONFERIR O APP e dar o SELO: a rápida (o que mudou), a inteligente (a força da completa só nas telas do pedido; dá o selo inteligente, sobre o último completo) e a completa (tudo; ~30 min) — a sua sessão roda', None,
                    'python3 work/stella/robos/argus/setor_app/porta.py rapida [--pedido <item> | --telas "A, B"] | inteligente --pedido <item> | completa  ·  o selo: python3 work/stella/robos/argus/motor/selo.py app'),
    'confere_site': ('CONFERIR O SITE e dar o selo dele (as conferências do site, os retratos, os toques, o medidor) — a sua sessão roda', None,
                     'python3 work/stella/robos/argus/setor_site/porta.py rapida | completa  ·  o selo: python3 work/stella/robos/argus/motor/selo.py site'),
    'esboco_montavel': ('fazer um ESBOÇO montável: a mudança aplicada numa cópia do app (o src/ real não muda), Hoje × Proposta — a sua sessão faz, com o olho Traço', None,
                        'work/stella/robos/argus/motor/esboco.py (prepara) · na mesa: python3 tools/esbocos_mesa.py'),
    'olho_com_motor': ('um trabalho PESADO ou MECÂNICO num olho (mudar o app, o site, a nuvem; rodar algo longo) — a sua sessão reparte, cada parte com o motor que a escada der', None,
                       'python3 tools/status.py pede-pc <PAPEL> "<a tarefa completa>" [haiku|sonnet|opus]  ·  pc <id>  ·  para-pc <id>'),
    'confere_parte': ('conferir a parte que um olho devolveu (OBRIGATÓRIO na sessão: o app/site pela porta, a resposta pela fonte e os números medidos; a escada aprende com o resultado)', None,
                      'python3 work/stella/cerebro/fonte/confere.py parte <pedido> <OLHO> <motor> <peso> --resposta "<o que o olho disse>" --fonte <arquivos que ele leu; a tela do aparelho dele: tela:<OLHO>>  ·  "subir" → a mesma parte no motor de cima e de novo com --compara "<a resposta de cima>" --modelo-cima <motor>'),
    'status': ('quem faz o quê, e a Fila do que há para fazer; marcar antes de mexer (a sua sessão)', None, 'python3 tools/status.py ler|comeco|fim|fila <SESSÃO> …'),
    'bateria': ('o peso da conversa da sua sessão: diz quando recarregar e por quê', None, 'python3 work/stella/central/cabeca/bateria.py'),
}
FAZEM = ('maos', 'exercicio_do_bug', 'ir_para_a_nuvem', 'confere_tela', 'estudar', 'parar_estudos', 'parar_trabalho', 'foto_do_boletim')      # as que FAZEM: o que devolvem já é a resposta. As outras só procuram
DO_CADERNO = ('foto_do_boletim',)      # as que se fazem sem mexer em nada: não contam como a coisa feita por fala


# ── uma ferramenta ──────────────────────────────────────────────────────────────────────────────

def da_sessao(nome):
    """SÓ A CABEÇA FAZ?"""
    f = FERRAMENTAS.get(str(nome or '').strip().lower()); return bool(f) and f[1] is None


def so_consulta(nome, robo='argus', aula=None):
    """◇ é para procurar? Ela só traz o que dizer"""
    return nome in de_quem(robo, aula) and nome not in FAZEM and not da_sessao(nome) and (a_ficha_de(nome) is None or so_le(a_ficha_de(nome)['resolve']['passos']))


def so_le(passos):
    """a receita só lê (programas que só leem, consultas, e o olhar da própria tela), e não mexe no aparelho nem começa nada?"""
    return bool(passos) and all(p.get('programa') or p.get('faz') == 'olha' or p.get('ferramenta') and p['ferramenta'] not in FAZEM for p in passos)


Veio = collections.namedtuple('Veio', 'como o_que')      # O QUE UMA FERRAMENTA TROUXE. como = uma destas
ACHOU, NADA, QUEBROU = 'achou', 'nada', 'quebrou'         # procurou e há · procurou e não há · não conseguiu ver


def usa(nome, robo='argus', busca='', aula=None, quem=None, passos=None):
    """UMA FERRAMENTA, e ◇ achou? → Veio: ACHOU, e o que ela trouxe (a fonte da Elia traz as falas já escritas) · NADA: que não achou, e onde procurou · QUEBROU: que falhou agora, e por quê;
    "não consegui ver" é diferente de "não existe". quem = o carimbo do dono: só o recebem as que fazem, e as que ela ganhou · passos = os da ficha"""
    k = re.sub(r'[\s_]+', '_', str(nome or '').strip().lower()); F = {**FERRAMENTAS, **de_quem(robo, aula)}
    if k not in F: return Veio(NADA, 'a ferramenta "%s" não existe (não achei nada).' % k)
    if F[k][1] is None: return Veio(NADA, ('a ferramenta "%s" roda pela sua sessão, com: %s' % (k, F[k][2]))[:TAM])
    carimbo = {n: v for n, v in (('quem', quem), ('passos', passos)) if v and (k in FAZEM or a_ficha_de(k) is not None)}
    try: t = F[k][1](busca, robo, **carimbo)
    except Exception as e: return Veio(QUEBROU, 'a ferramenta "%s" FALHOU agora (não consegui ver: não é que não exista): %s' % (k, _porque(e)))
    if isinstance(t, str): t = t.strip()[:None if passos else LONGAS.get(k, TAM)]
    return Veio(ACHOU, t) if t else Veio(NADA, 'não achei nada sobre "%s" em %s.' % (busca, k))


def _porque(e): return (str(e) if isinstance(e, RuntimeError) else '%s: %s' % (type(e).__name__, e))[:400]      # a ferramenta que sabe por que não deu levanta um RuntimeError, em palavras


def consulta(pedido, robo='argus'):
    """uma ferramenta pedida por um motor, pela cabeça ou pela reserva → em palavras: o que ela achou, ou por que não. pedido = {'onde': o nome, 'busca': o quê, 'quem': o carimbo de quem pede,
    'passos': os da ficha}"""
    if not isinstance(pedido, dict): return 'consulta inválida (não achei nada).'
    return usa(pedido.get('onde'), robo, str(pedido.get('busca') or '')[:200], quem=pedido.get('quem'), passos=pedido.get('passos')).o_que


def viva(nome, robo='argus', busca='', aula=None, quem=None):
    """SÓ O QUE ELA ACHOU, para a frase pronta que a pede pelo nome ("{onde estou}") e para a mesa de quem monta: não achou, ou falhou, é None, e a frase não sai"""
    v = usa(nome, robo, busca, aula, quem); return v.o_que if v.como == ACHOU else None


# ── as de cada um ──────────────────────────────────────────────────────────────────────────────

def de_quem(robo='argus', aula=None):
    """as ferramentas de quem responde → {o nome: (para que serve, quem a roda, como a cabeça a roda)}: as da casa são de todos, e mais as que o dono aprovou para ele; a Elia, só as dela"""
    if robo in casa.SO_DO_DONO: from fonte.elia import as_ferramentas; return as_ferramentas.como_as_da_casa(aula)
    F = dict(FERRAMENTAS, **{n: f for n, f in ganhas().items() if a_ficha_de(n)['oficio'] in (casa.TODOS, robo)})
    return {n: f for n, f in F.items() if f[1] and n not in FAZEM + ('perguntar_ao_colega',)} if o_colega.respondendo() else F      # a um colega, só se olha


_GANHAS = [None, {}, {}, 0]      # (quando o caderno das fichas mudou, as que havia nele, a ficha de cada uma, e quando se olhou)


def ganhas():
    """AS QUE ELES GANHARAM (dono 28/12): a receita que se aprendeu, e que ele aprovou no cartão, é uma ferramenta como as da casa. Quem a roda é quem refaz as receitas"""
    import fichas, cadernos
    if time.time() - _GANHAS[3] < guarda_nuvem.FRESCO: return _GANHAS[1]      # uma fala pergunta por dezenas delas: o disco do PC se olha uma vez só
    try: m = os.path.getmtime(cadernos.pasta('assuntos.jsonl'))
    except OSError: m = None
    if m is None or _GANHAS[0] != m:
        G, F = {}, {}
        for f in fichas.do_atendimento():
            n = ganha_de(f); r = f['resolve'] if n else {}
            if n and n not in FERRAMENTAS:      # (a casa passou a ter uma com este nome: vale a da casa)
                feita = 'quem a fez e testou foi a cabeça, e não você%s; o dono a aprovou' % (', em ' + r['em'] if r.get('em') else '')
                G[n] = (' — '.join(x for x in (str(r.get('faz') or f.get('em_palavras') or f['assunto']).strip(), str(r.get('regra') or '').strip(), feita, r.get('nao') and 'NÃO FAZ: ' + str(r['nao']).strip()) if x), _a_receita(r['passos']), None); F[n] = f
        _GANHAS[:3] = m, G, F
    _GANHAS[3] = time.time()
    return _GANHAS[1]


def _a_receita(passos): return lambda busca, robo, quem=None: as_maos.maos(busca, robo, quem, passos)


def ganha_de(f):
    """o nome da ferramenta que ela ganhou com esta ficha; '' = nenhuma"""
    r = f.get('resolve') if isinstance(f, dict) and isinstance(f.get('resolve'), dict) else {}; P = r.get('passos') or []
    nome = re.sub(r'[^a-z0-9]+', '_', str((f or {}).get('situacao') or '').lower()).strip('_') if isinstance(f, dict) else ''
    return nome if nome and P and r.get('de') == 'dono' and f.get('oficio') not in casa.SO_DO_DONO else ''


def a_ficha_de(nome):
    """a ficha em que mora a receita de uma que ele ganhou; None = é uma da casa"""
    ganhas(); return _GANHAS[2].get(nome)


def linha(nome, robo='argus', aula=None):
    """o que ela faz, e o que não faz, como a lê quem escolhe"""
    nao = ensino(nome).get('nao'); return de_quem(robo, aula)[nome][0] + (' · NÃO FAZ: ' + nao if nao else '')


def lista(entre='; ', robo='argus', aula=None):
    """todas as de quem responde, sempre. entre = o que separa uma da outra"""
    return entre.join('"%s" = %s' % (n, linha(n, robo, aula)) for n in de_quem(robo, aula))


# ── o ensino de cada uma ─────────────────────────────────────────────────────────────────────────────

ENSINO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ferramentas-ensino.json')
_ENSINO = [None, {}]             # (quando o arquivo mudou, o que ele diz)
DO_BALAO = ('faz', 'avisa')      # o que só diz o que o balão mostra: a prova não o mede
PROVADAS = 'ferramentas-provadas.json'      # na caixa: a prova mais nova {marca, em, notas: {a ferramenta: [certas, de]}, errou}


def ensino(nome=None):
    """de cada ferramenta: o que ela não faz, as falas que a pedem, as parecidas que não, o tipo dela, e o que o balão diz"""
    m = os.path.getmtime(ENSINO)
    if _ENSINO[0] != m: _ENSINO[:] = m, {k: v for k, v in json.load(open(ENSINO, encoding='utf-8')).items() if k != '_sobre'}
    return _ENSINO[1] if nome is None else _ENSINO[1].get(nome) or {}


def marca():
    """◇ MUDOU UMA FERRAMENTA? O que a prova mede, num número: a lista de cada um, o ensino, e a aula da leitura. Mudou: a escola prova de novo (ciclo)"""
    import zlib; from intelecto import livros
    dito = {n: {k: v for k, v in x.items() if k not in DO_BALAO} for n, x in ensino().items()}
    return '%08x' % zlib.crc32((''.join(lista(robo=r) for r in casa.CONVERSAM) + json.dumps(dito, ensure_ascii=False, sort_keys=True) + livros.aula('ouvir-o-dono')[0]).encode('utf-8'))


def avisa(nome):
    """ela fala antes de usar esta (“vou pesquisar isso, senhor”)? Só a pesquisa, que abre a câmera; nas outras, quem diz é o balão"""
    return bool(ensino(nome).get('avisa'))


def no_balao(nome=None):
    """O PASSO DELA VAI AO BALÃO, no lugar do “pensando…”. Sem nome: ela ainda prepara o que entrega"""
    quem_ouve.conta('passo', (ensino(nome).get('faz') or 'usando %s' % str(nome).replace('_', ' ')) + '…' if nome else 'carregando a ferramenta…')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['consulta'] and len(a) > 2: print(consulta({'onde': a[1], 'busca': ' '.join(a[2:])}))
    else:
        print('AS FERRAMENTAS (uma lista só: as fixas, de todos, e no fim as que o dono aprovou para a Stella):')
        for n, f in de_quem(casa.STELLA).items(): print('  %s — %s\n      %s' % (n, f[0][:260], f[2]))
