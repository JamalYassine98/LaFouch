#!/usr/bin/env python3
"""A TROCA DOS NOMES DOS OLHOS POR DENTRO (dono 15/12 22:44 "sim"; plano: PLANO-NOMES.md) — de uma vez, repetível.
   python3 troca_nomes.py conta    quantas linhas do que está VIVO ainda usam um nome antigo como nome (o alvo é 0)
   python3 troca_nomes.py troca    troca no que está vivo (arquivos de texto do git, fora os registros) e renomeia os arquivos com o nome
   python3 troca_nomes.py conta-app | troca-app    o mesmo, no ramo do app (só src/, tests/, android-extra/)
Roda na raiz do projeto. Os REGISTROS (status, recados, fila, esboços, planos, retratos, lista viva) não são tocados: a tabela abaixo
é a chave para lê-los. PC e NUVEM como LUGAR do Argus (onde: pc|nuvem, minúsculos) nunca casam: só o nome em maiúsculas, como nome."""
import os, re, subprocess, sys

DE_PARA = {'ESBOCO': 'TRACO', 'APP': 'OBRA', 'SITE': 'VITRINE', 'NUVEM': 'COFRE', 'PC': 'OFICINA', 'IDEIAS': 'ARAUTO', 'AJUDANTE': 'ATALHO'}   # RETRATOS fica
A = '|'.join(DE_PARA)
SO = 'ESBOCO|AJUDANTE'   # nomes que em maiúsculas só existem como nome de olho: trocam em qualquer lugar do que está vivo
# o nome usado COMO NOME: entre aspas · NOME-0001 · para-NOME · "sessão NOME" · NOME.json · FENIX-NOME · numa lista a|b · m.NOME · { NOME: · "olho NOME" · sessoes.NOME · comodo=NOME
# (ESBOCO.md e ESBOCO-MAOS.md são nomes de DOCUMENTO de esboço, não o olho: não casam)
# a lista escrita em texto: duas ou mais seguidas com " · ", ", " ou "," (CLAUDE.md: APP · SITE · NUVEM · ESBOCO; "ESBOCO, APP, SITE…"; 'ESBOCO,APP,…')
SEQ = re.compile(r"\b(?:%s|RETRATOS|PLANTAS|CLAUDINHO|ARGUS)(?:(?: · |, ?| e )(?:%s|RETRATOS|PLANTAS|CLAUDINHO|ARGUS|SEMP|TITAN|ELIA))+\b" % (A, A))
# o nome dentro de um COMANDO que a sessão roda (olho.py APP olha · mesa.py entra ESBOCO · status.py ler ESBOCO · status.py pede-pc APP · LF_SESSAO=APP)
CMD = re.compile(r"(?<=olho\.py )(%s)\b|(?<=mesa\.py entra )(%s)\b|(?<=mesa\.py escuta )(%s)\b|(?<=mesa\.py diz )(%s)\b|(?<=mesa\.py ultimas )(%s)\b|(?<=status\.py ler )(%s)\b|(?<=status\.py comeco )(%s)\b|(?<=status\.py fim )(%s)\b|(?<=status\.py pede-pc )(%s)\b|(?<=status\.py recado )(%s)\b|(?<=LF_SESSAO=)(%s)\b|(?<=--sessao )(%s)\b" % tuple([A] * 12))
RX = re.compile(r"(?<=['\"`])(%s)(?=['\"`])|\b(%s)(?=-[0-9]{4}\b)|(?<=para-)(%s)\b|(?<=sess[aã]o )(%s)\b|(?<=sess[õo]es )(%s)\b|(?<![/\w-])(%s)(?=\.json\b)|(?<=FENIX-)(%s)\b|(?<=\|)(%s)\b|\b(%s)(?=\|)|(?<=\bm\.)(%s)\b|(?<=[{,] )(%s)(?=: )|(?<=olho )(%s)\b|(?<=-)(%s)(?=-chegando)|(?<=sala-[0-9]{6}-)(%s)\b|(?<=sessoes\.)(%s)\b|(?<=sessoes/)(%s)(?=\.json)|(?<=comodo=)(%s)\b|(?<![/\w-])(%s)\b(?!\.md|-[A-Za-z])" % tuple([A] * 17 + [SO]))
# O OLHO CITADO EM TEXTO CORRIDO (lido linha a linha em 16/12): APP, SITE, NUVEM e PC são também palavras comuns (o app, o site, a nuvem,
# o computador) — só troca onde o texto fala da SESSÃO: o artigo feminino ("a APP", "da SITE", "pela PC": a coisa é masculina), a marca
# de autoria com data ("(NUVEM; dono 23:17)", "(PC 08/12: …)", "02/12/2026, NUVEM;"), o nome sozinho entre parênteses, "X · implementa",
# "X renascida", o recado ("recado VIGIA NUVEM", "→ NUVEM") e as frases em que NUVEM é quem faz ("a NUVEM publica", "contrato da NUVEM").
# A nuvem como LUGAR ou coisa ("na NUVEM", "pela NUVEM", "o corpo da NUVEM", "setor NUVEM", "NUVEM SEGURA") e as falas do dono entre aspas ficam.
B = 'APP|SITE|PC|NUVEM|IDEIAS'
PROSA = re.compile('|'.join((
    r"(?:(?<=\b[aAàÀ] )|(?<=\b[dDnN]a )|(?<=\b[pP]ela )|(?<=\bpara a )|(?<=\bcom a ))(APP|SITE|PC)(?![\w.-])",
    r"(?<=\()(%s)(?=(?:[;,]? ?(?:\d\d/\d\d|dono|mesa \d|Fase|ramo|f\d\d|· )|/dono))" % B,
    r"(?<=\d\d\d\d, )(%s)(?=[;,) ]| ·| —)" % B, r"(?<=\d\d:\d\d, )(%s)(?= —)" % B,
    r"(?<![\w.]\()(?<=\()(APP|SITE|NUVEM)(?=\))", r"(?<![\w/.-])(APP|SITE|NUVEM)(?= · implementa)", r"(?<![\w/.-])(APP|SITE|NUVEM|PC)(?= renascida)",
    r"(?<=recado VIGIA )(NUVEM)\b", r"(?<=recado )(NUVEM)(?= \d)", r"(?<=→ )(NUVEM|APP|SITE)(?![\w.-])", r"(?<=ligar: )(NUVEM)\b", r"(?<=Por trás: )(NUVEM)\b",
    r"(?<=Ordem: )(NUVEM)\b", r"(?<=Faz: )(NUVEM)\b", r"(?<=; )(NUVEM)(?=:)", r"(?<=; )(APP)(?=;)", r"(?<=  \+ )(APP)(?= ·)",
    r"(?<=fatia \d da )(NUVEM)\b", r"(?<=\(parte )(NUVEM)(?=\))", r"(?<=contrato da )(NUVEM)\b", r"(?<=estrutura da )(NUVEM)\b", r"(?<=B2 da )(NUVEM)\b",
    r"(?<=S3 da )(NUVEM)\b", r"(?<=achado da )(NUVEM|IDEIAS)\b", r"(?<=[eE]studo da )(NUVEM)\b", r"(?<=Pendências da )(NUVEM)\b", r"(?<=depende da )(NUVEM)\b",
    r"(?<=é da )(NUVEM)(?= criar)", r"(?<=só a )(NUVEM)(?= \(CLAUDE)", r"(?<=[aA] )(NUVEM)(?= (?:publica|roda|escolhe|acompanha|troca|fizer|já publicou|ajusta)\b)",
    r"(?<=vai à )(NUVEM)(?=,? por recado)", r"(?<=recado para a )(NUVEM)\b", r"(?<=formato da )(NUVEM)(?= \(recado)", r"(?<![\w/.-])(NUVEM)(?= \(eu\))",
    r"(?<=aceita: )(NUVEM)\b", r"(?<=\()(IDEIAS)(?= em )", r"(?<=vaga )(IDEIAS)\b", r"(?<![\w/.-])(APP|SITE|NUVEM)(?=-chegando\b)")))
REGISTROS = ('docs/status/', 'docs/STATUS.md', 'docs/FALTA-APROVAR', 'docs/MEMORIA', 'docs/ESTUDO-', 'docs/LISTA-', 'work/obsoletos', 'work/s3', 'work/s4', 'work/relatorios', 'work/ideias', 'work/conf',
             'work/kit/', 'work/status-metodo', 'work/esbocos/', 'work/stella/memoria/planos', 'work/stella/memoria/conversas', 'work/stella/escola/intelecto/colheita',
             'work/stella/escola/intelecto/PASSAGEM', 'work/stella/robos/argus/retratos', 'work/stella/robos/argus/projetos', 'work/stella/central/aprendizado', 'work/stella/CADERNO.md',
             'work/stella/robos/argus/ESTUDO-ARGUS.md', 'work/stella/robos/argus/PROMPT-SETOR', 'www/app.js', 'www/loja/', 'catalogo/',
             'work/esboco/', 'work/nuvem/', 'work/argus/', 'work/s2', 'work/fornecimento', 'docs/PLANO-', 'work/stella/robos/argus/PLANO-ARGUS.md',
             'work/stella/robos/argus/REGRAS-20-21', 'work/stella/robos/argus/relatorios', 'work/stella/robos/semp/identidade', 'work/stella/robos/titan/POR-QUE',
             # duas provas presas a um app ANTIGO (a base guardada do esboço reuniao-nova, com os nomes daquele dia): são registro montável, não o app de hoje
             'work/stella/provas/prova_diagnostico.py', 'work/stella/provas/prova_comodos.py',
             'work/pc/', 'work/estudo-c', 'work/remendos', 'docs/FALTA-PARA-LANCAR', 'docs/INVENTARIO-', 'docs/MOCHI-')   # pastas e documentos de trabalhos antigos, datados
# o que casa com a regra mas NÃO é nome de olho (lido linha a linha em 15/12): o selo "SITE" do cliente, o aparelho "PC", o degrau "PC" da escada,
# o lugar do Argus escrito em maiúsculas num texto, e a trava que vigia justamente os nomes antigos na fala do Argus
NAO = (('src/familias/maquinas.js', 'etiqueta PC|Nuvem'), ('src/familias/maquinas.js', "'Nuvem' : 'PC'"),   # o LUGAR do Argus (PC | Nuvem), não o olho
       ('src/96-clientes.js', "'SITE' : 'BALCÃO'"), ('tests/run.py', "nome: 'PC'"), ('work/stella/robos/argus/setor_site/consertos.py', "else 'PC'"),
       ('work/stella/robos/argus/motor/pede_stella.py', '[PC|Groq]'), ('work/stella/robos/argus/motor/pede_stella.py', "('PC', 'Groq')"),
       ('work/stella/central/trabalho.py', "'NUVEM' if info.get('onde')"), ('work/stella/memoria/prova_memoria.json', '"deve": ["PC"]'),
       ('work/stella/cerebro/prova/argus.json', 'ESBOÇO|SITE|PLANTAS'), ('docs/APP-MAPA.md', 'marcado "SITE e APP"'))
ARQUIVOS = {'work/esbocos/FENIX-ESBOCO.md': 'work/esbocos/FENIX-TRACO.md', 'work/esbocos/FENIX-PC.md': 'work/esbocos/FENIX-OFICINA.md',
            '.claude/agents/esboco.md': '.claude/agents/traco.md', '.claude/agents/app.md': '.claude/agents/obra.md', '.claude/agents/site.md': '.claude/agents/vitrine.md',
            '.claude/agents/nuvem.md': '.claude/agents/cofre.md', '.claude/agents/pc.md': '.claude/agents/oficina.md', '.claude/agents/ajudante.md': '.claude/agents/atalho.md'}


SO_APP = None   # no ramo do app (troca-app) só o app conta: src/, tests/, android-extra/ (o resto dele é cópia velha do main)


def vivos():
    fs = subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout.split('\n')
    if SO_APP: fs = [f for f in fs if f.startswith(SO_APP)]
    return [f for f in fs if f and not any(f.startswith(r) for r in REGISTROS) and f != 'work/esbocos/cracha-unico/troca_nomes.py']


def poupada(f, linha): return any(f == a and t in linha for a, t in NAO)


def passa(troca):
    n = arqs = 0; onde = {}
    for f in vivos():
        try: s = open(f, encoding='utf-8').read()
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError): continue
        if not (RX.search(s) or SEQ.search(s) or CMD.search(s) or PROSA.search(s)): continue
        L = s.split('\n'); mudou = False
        for i, l in enumerate(L):
            tem = [m.group(0) for m in SEQ.finditer(l) if re.search(r"\b(%s)\b" % A, m.group(0))]
            if not (RX.search(l) or tem or CMD.search(l) or PROSA.search(l)) or poupada(f, l): continue
            n += len(RX.findall(l)) + len(tem) + len(CMD.findall(l)) + len(PROSA.findall(l)); onde[f] = onde.get(f, 0) + 1
            if troca:
                l = SEQ.sub(lambda m: re.sub(r"\b(%s)\b" % A, lambda k: DE_PARA[k.group(0)], m.group(0)), l)
                l = CMD.sub(lambda m: DE_PARA[m.group(0)], l)
                l = PROSA.sub(lambda m: DE_PARA[m.group(0)], l)
                L[i] = RX.sub(lambda m: DE_PARA[m.group(0)], l); mudou = True
        if mudou: open(f, 'w', encoding='utf-8').write('\n'.join(L)); arqs += 1
    return n, onde, arqs


def acertos():
    """o que a regra geral não alcança, lugar por lugar (cada um lido em 15/12)"""
    def troca(f, de, para, vezes=1):
        s = open(f, encoding='utf-8').read(); assert s.count(de) == vezes, (f, de, s.count(de)); open(f, 'w', encoding='utf-8').write(s.replace(de, para))
    # 1) as fichas dos olhos: o nome da ficha é o papel em minúsculas (trabalho.py chama por papel.lower()); "o olho ESBOÇO" → "o olho TRAÇO"
    for de, para in ARQUIVOS.items():
        if '.claude/agents/' in de:
            troca(para, 'name: ' + os.path.basename(de)[:-3] + '\n', 'name: ' + os.path.basename(para)[:-3] + '\n')
    t = '.claude/agents/traco.md'; s = open(t, encoding='utf-8').read(); open(t, 'w', encoding='utf-8').write(s.replace('olho ESBOÇO', 'olho TRAÇO'))
    # 2) as digitais da entrada pela chave: as chaves do objeto no começo da linha
    f = 'functions/mesa.js'; s = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(re.sub(r"(?m)^  (%s)(?=: ')" % A, lambda m: DE_PARA[m.group(1)], s))
    # 3) OS NOMES ANTIGOS SAEM DE VEZ (dono 15/12 23:54: "prefiro que tire os nomes antigos"): com o nome de dentro igual ao que se vê
    # (sem acento, em maiúsculas), não sobra apelido nenhum — sai a tabela dos apelidos da casa e quem a lia (quem.py, ponte_stella.py)
    f = 'work/stella/casa.py'; s = open(f, encoding='utf-8').read()
    a = s.index('# os nomes que CHAMAM um olho além do de dentro'); b = s.index('def nome_do_olho(papel):')
    s = s[:a] + s[b:]
    a = s.index('def olho(nome):'); b = s.index('def fuso(z=None):')
    s = s[:a] + ('def olho(nome):\n'
                 '    """o nome de um olho como foi dito ou escrito ("Traço", "traco", "TRAÇO") → o papel dele (TRACO). UM lugar só: sem acento e em\n'
                 '    maiúsculas — o nome de dentro É o que se vê (16/12: saíram os nomes antigos e os apelidos; dono 15/12 23:54)."""\n'
                 '    return sem_acento(nome).strip().upper()\n') + s[b:]
    open(f, 'w', encoding='utf-8').write(s)
    troca('work/stella/central/quem.py', "# AS LISTAS VÊM DA CASA (12/12, dono: \"juntar tudo\"): as sessões são casa.OLHOS com o apelido (casa.APELIDOS: \"Ideias\" = a TRACO) e os",
          "# AS LISTAS VÊM DA CASA (12/12, dono: \"juntar tudo\"): as sessões são casa.OLHOS (o nome de dentro é o que se vê, sem acento) e os")
    troca('work/stella/central/quem.py', "NOMES = {o: (o.lower(),) + tuple(a.lower() for a, v in casa.APELIDOS.items() if v == o) for o in casa.OLHOS}", "NOMES = {o: (o.lower(),) for o in casa.OLHOS}")
    # 4) o papel escrito em minúsculas como nome (lidos um a um): a prova que entra na sala em minúsculas e a palavra que chama o Atalho
    troca('functions/teste-sala.js', "sessao: 'esboco' }", "sessao: 'traco' }")
    troca('work/stella/central/ponte_stella.py', " | {a.lower() for a in casa.APELIDOS} | {'ajudante', ", " | {'atalho', ")
    # 5) as provas que citam o olho em texto corrido (o que o código agora escreve com o nome novo)
    def todas(f, pares):
        s = open(f, encoding='utf-8').read()
        for de, para in pares: assert de in s, (f, de); s = s.replace(de, para)
        open(f, 'w', encoding='utf-8').write(s)
    todas('tools/status.py', [('SESSÕES: APP (OBRA · implementa, S436) · SITE (VITRINE · implementa, S429) · NUVEM (COFRE · implementa) · TRACO (Esboço · famílias, S435)', 'SESSÕES: OBRA (o app) · VITRINE (o site) · COFRE (a nuvem) · TRACO (esboço)')])   # a linha de ajuda dizia o nome duas vezes
    todas('work/stella/provas/prova_chat_pc.py', [('app-1208-120000-001', 'obra-1208-120000-001')])   # o pedido nasce com o papel em minúsculas
    todas('work/stella/provas/prova_bateria.py', [("'APP: fazendo agora", "'OBRA: fazendo agora"), ("'SITE: fazendo agora", "'VITRINE: fazendo agora")])
    # 6) AS PROVAS QUE FALAM COMO O DONO: sem apelido, o dono chama o olho pelo nome que vê ("Traço, …", "Obra, …") — as frases de mentira mudam junto
    FALADO = ((r'Esboço', 'Traço'), (r'esboço', 'traço'), (r'ESBOÇO', 'TRAÇO'), (r'\bEsboco\b', 'Traco'), (r'\besboco\b', 'traco'), (r'Ideias y Nuvem', 'Traço y Cofre'),
              (r"'app me diz'", "'obra me diz'"), (r'\bApp,', 'Obra,'), (r'(?<![/\w-])APP(?![\w-])', 'Obra'), (r'(?<![/\w-])PC, ', 'Oficina, '), (r'é para o PC \(07/12', 'é para a Oficina (07/12'))
    for f in ('prova_conversa_grupo.py', 'prova_chat_pc.py', 'prova_argus_chama_olho.py', 'prova_argus_obedece.py'):
        f = 'work/stella/provas/' + f; s = open(f, encoding='utf-8').read()
        for de, para in FALADO: s = re.sub(de, para, s)
        open(f, 'w', encoding='utf-8').write(s)

def status_vivo():
    """O ESTADO VIVO do status (tools/status.py lê e grava PELO NOME): o andamento de cada sessão (sessoes/<NOME>.json + o campo nome),
    os recados à espera (recados/para-<NOME>/) e quem já leu os recados para todas (*.lido). A fila, os pedidos ao PC e os recados já
    lidos são registro: ficam. O STATUS.md e o sessoes.json nascem de novo no próximo comando do status."""
    import glob, json
    D = 'docs/status'; n = 0
    for de, para in DE_PARA.items():
        f, g = '%s/sessoes/%s.json' % (D, de), '%s/sessoes/%s.json' % (D, para)
        if os.path.exists(f):
            subprocess.run(['git', 'mv', f, g], check=True); o = json.load(open(g, encoding='utf-8')); o['nome'] = para
            json.dump(o, open(g, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); n += 1
        f, g = '%s/recados/para-%s' % (D, de), '%s/recados/para-%s' % (D, para)
        if os.path.isdir(f): subprocess.run(['git', 'mv', f, g], check=True); n += 1
    for f in glob.glob(D + '/recados/para-todas/*.lido'):
        L = open(f, encoding='utf-8').read().split('\n'); N = [DE_PARA.get(x, x) for x in L]
        if N != L: open(f, 'w', encoding='utf-8').write('\n'.join(N)); n += 1
    return n

def acertos_app():
    """o app (ramo app/atualiza-ao-vivo): sai o apelido antigo "Ideias" do chat (os nomes antigos saem de vez)"""
    f = 'src/nucleo/chat-unico.js'; s = open(f, encoding='utf-8').read()
    for de, para in (("      CHAT_SESSAO = { claude: '', claudinho: 'CLAUDINHO', ideias: 'TRACO' };", "      CHAT_SESSAO = { claude: '', claudinho: 'CLAUDINHO' };"),
                     ('"Claudinho" (a sessão do Claude, na cadeira dela) e "Ideias", o apelido antigo\n  // do Traço (o mesmo da casa da Stella: casa.APELIDOS). Montado', '"Claudinho" (a sessão do Claude, na cadeira dela).\n  // Montado')):
        assert s.count(de) == 1, de; s = s.replace(de, para)
    open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    c = (sys.argv[1:] or ['conta'])[0]
    if c.endswith('-app'): SO_APP = ('src/', 'tests/', 'android-extra/'); c = c[:-4]
    n, onde, arqs = passa(c == 'troca')
    if c == 'troca' and SO_APP: acertos_app(); print('app: trocados %d nomes em %d arquivos' % (n, arqs))
    elif c == 'troca':
        for de, para in ARQUIVOS.items():
            if os.path.exists(de): subprocess.run(['git', 'mv', de, para], check=True)
        acertos(); print('estado vivo do status: %d coisas passadas para o nome novo' % status_vivo())
        subprocess.run([sys.executable, 'tools/regras-teste.py'], check=True, capture_output=True)   # as regras do teste e functions/nomes.json nascem de novo da casa
        print('trocados %d nomes em %d arquivos; %d arquivos renomeados' % (n, arqs, len(ARQUIVOS)))
    else:
        for f, k in sorted(onde.items(), key=lambda x: -x[1]): print('%4d  %s' % (k, f))
        print('%d nomes antigos em %d linhas de %d arquivos vivos' % (n, sum(onde.values()), len(onde)))
