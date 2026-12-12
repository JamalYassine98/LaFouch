# PARA QUEM É A MENSAGEM DO DONO NA MESA — a regra ÚNICA da conversa de grupo (aprovada pelo dono 07/12 04:16, work/esbocos/conversa-grupo):
# usada pelas sessões (tools/mesa.py) e pela Stella/Argus (central/vigia.py) — mora na casa da Stella porque ela roda no PC e na nuvem
# (onde tools/ não existe: 07/12 04:59 o Argus calou no PC ao buscar a regra em tools/). Prova: work/stella/provas/prova_conversa_grupo.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re
# AS LISTAS VÊM DA CASA (12/12, dono: "juntar tudo"): as sessões são casa.OLHOS com o apelido (casa.APELIDOS: "Ideias" = a ESBOCO) e os
# robôs são casa.ROBOS — aqui só os nomes de chamar que a casa não tem (Luna, Lana, "Stella" e "Claude" = a sessão que estava falando).
NOMES = {o: (o.lower(),) + tuple(a.lower() for a, v in casa.APELIDOS.items() if v == o) for o in casa.OLHOS}
OUTROS = dict({r.upper(): (r,) for r in casa.ROBOS}, STELLA=('stella',), CLAUDE=('claude',))
OUTROS['LULINET'] += ('luna',); OUTROS['LAULINET'] += ('lana',)
PREP = {'do', 'da', 'de', 'dos', 'das', 'o', 'a', 'os', 'as', 'ao', 'no', 'na', 'pro', 'pra', 'para', 'com', 'sem', 'que', 'e', 'um', 'uma',
        'el', 'la', 'los', 'las', 'del', 'al', 'con', 'sin', 'en', 'y', 'un', 'una'}   # o espanhol (11/12: os robôs ouvem as duas línguas desde a 1ª frase)
SAUDA = ('oi', 'ola', 'ei', 'ok', 'certo', 'bom', 'dia', 'boa', 'noite', 'tarde', 'hola', 'ey', 'buen', 'buenos', 'buenas', 'dias', 'tardes', 'noches')   # sem acento: o texto é comparado sem acento (casa.sem_acento)
def chamados(texto):
    """quem o dono CHAMOU pelo nome (UM lugar só para as sessões e para o Argus — o vigia usa esta mesma regra):
    (1) os nomes que ABREM a frase ("App, …", "Nuvem e site: …", "Oi esboço …"); "todos"/"todo mundo" = todas as sessões;
    (2) sem nome no começo, o nome que FECHA a frase como vocativo ("Abre Ajustes, Argus", "…minhas mensagens claude?") — nunca uma
    menção ("o escritório do Argus", "e sim o Argus": depois de do/o/a/para… é falar DELE, não com ele)."""
    t = casa.sem_acento(texto).lower()
    dono = {x: k for k, v in list(NOMES.items()) + list(OUTROS.items()) for x in v}
    # o começo da frase = o 1º pedaço que não é só cumprimento ("Oi, Luna e Titan: …" abre com os nomes — 11/12)
    P = [re.findall(r'[a-z]+', x) for x in re.split(r'[,:;\-–—!?.]', t)]
    pal = next((x for x in P if any(w not in SAUDA for w in x)), P[0] if P else [])
    if {'todos', 'todas'} & set(pal) or ('todo' in pal and 'mundo' in pal): return set(NOMES)
    while pal and pal[0] in SAUDA: pal = pal[1:]
    quem = set()
    for w in pal:   # os nomes que ABREM a frase; a 1ª palavra que não é nome encerra
        if w in dono: quem.add(dono[w])
        elif w != 'e' or not quem: break
    if quem: return quem
    tudo = re.findall(r'[a-z]+', t)
    if len(tudo) >= 2 and tudo[-1] in dono and tudo[-2] not in PREP: return {dono[tudo[-1]]}   # o vocativo do fim
    return set()


def so_chamou(texto):
    """a frase é SÓ o chamado — só os nomes ("Argus", "Luna e Titan")? É o "acordar" (dono 11/12: "chamar o
    robô para ele começar a me escutar"): quem ouve acorda o robô e NÃO manda a frase como pergunta a um motor."""
    dono = {x for v in list(NOMES.values()) + list(OUTROS.values()) for x in v}
    pal = re.findall(r'[a-z]+', casa.sem_acento(texto).lower())
    return bool(pal) and any(w in dono for w in pal) and all(w in dono or w in ('e', 'y') for w in pal)   # "Bom dia, Argus" é um cumprimento: merece resposta


def para_quem(m, todas):
    """A CONVERSA DE GRUPO (aprovada pelo dono 07/12 04:16, work/esbocos/conversa-grupo — "é tipo uma conversa de grupo do WhatsApp"):
    a quem vai esta mensagem do dono, nesta ordem: (1) ela RESPONDE a outra (arrastou o balão) → a sessão daquela mensagem;
    (2) abre com nome(s) ou "todos" → esses; (3) sem nada → o FIO: quem o dono chamou por último (pelo nome ou arrastando), mesmo que
    outra sessão tenha falado no meio; depois de um "todos" (ou sem ninguém chamado ainda) → a última voz da mesa antes dela."""
    antes = [x for x in todas() if x.get('em', '') < m.get('em', '') and x.get('texto')]
    voz = [x for x in antes if x.get('de') != 'dono']
    def claude(f):   # "Claude" = a sessão que estava falando com ele (a última voz que não é robô)
        s = [(x.get('sessao') or '').upper() for x in voz if (x.get('sessao') or '').upper() in NOMES]
        return (f - {'CLAUDE'}) | ({s[-1]} if 'CLAUDE' in f and s else set())
    r = m.get('responde') or {}
    if isinstance(r, dict) and str(r.get('sessao', '')).upper() in set(NOMES) | set(OUTROS): return {str(r['sessao']).upper()}
    ch = chamados(m.get('texto', ''))
    if ch: return claude(ch)
    # QUEM FALOU COM O DONO (dono 09/12 04:52: "Esboço, eu falei com você e ele respondeu fora de ordem"): depois da última mensagem do
    # dono, a SESSÃO que se dirigiu a ele ("Senhor, …") é com quem ele está conversando — a mensagem sem nome vai a ela, não ao fio
    # antigo. O aviso no meio (sem falar com ele: "ESBOCO renascida, na mesa.") continua sem roubar o fio (07/12).
    ult_dono = max([k for k, x in enumerate(antes) if x.get('de') == 'dono'] or [-1])
    fala_com = [(x.get('sessao') or '').upper() for x in antes[ult_dono + 1:] if x.get('de') != 'dono'
                and (x.get('sessao') or '').upper() in NOMES and re.match(r'\s*senhor\b', x.get('texto') or '', re.I)]
    if fala_com: return {fala_com[-1]}
    def chamou(x):   # quem esta mensagem do dono chamou (arrastando o balão ou pelo nome)
        r = x.get('responde') or {}
        return {str(r['sessao']).upper()} if isinstance(r, dict) and r.get('sessao') else chamados(x.get('texto', ''))
    for i in range(len(antes) - 1, -1, -1):   # o fio: a última mensagem do dono que chamou alguém
        x = antes[i]
        if x.get('de') != 'dono': continue
        f = chamou(x)
        if f and f != set(NOMES):
            f = claude(f)
            # A CONVERSA VOLTA (dono 08/12 18:36, "Argus não falei com você, falei com o esboço"): uma pergunta de lado ("Argus, a
            # ESBOCO está ocupada?") não rouba a conversa — se, depois de o chamado responder, fala uma sessão com quem o dono JÁ
            # estava conversando antes (ele a chamou mais cedo), é com ela que ele segue. Quem só chega ou avisa no meio (nunca
            # chamada antes) continua sem roubar o fio (07/12).
            depois = [(y.get('sessao') or '').upper() for y in antes[i + 1:] if y.get('de') != 'dono']
            ja = set().union(*[chamou(y) for y in antes[:i] if y.get('de') == 'dono'] or [set()]) - set(f)
            resp = max([k for k, s_ in enumerate(depois) if s_ in f] or [-1])
            volta = [s_ for s_ in depois[resp + 1:] if s_ in ja] if resp >= 0 else []
            return {volta[-1]} if volta else f
        if f: break   # "todos" desfaz o fio
    # sem fio: a última voz da mesa; mesa sem voz nenhuma = o Argus (a recepção da mesa, aprovada 06/12 22:34)
    return {(voz[-1].get('sessao') or '').upper()} if voz else {'ARGUS'}


