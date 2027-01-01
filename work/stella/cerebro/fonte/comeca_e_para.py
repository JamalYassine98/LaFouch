"""COMEÇA E PARA: o estudo da folha, e tudo o que se faz para o dono. “Estuda” liga a folha (as aulas à espera), e nunca um assunto novo; “pare” é para parar na hora. Só com o
carimbo dele (quem). É uma caixa da página "A FONTE · fazer" do circuito."""
import glob, json, os
import casa


def estudar(busca, robo, quem=None):
    """o mesmo estudo dos Controles da Stella (central/estuda.folha). Não há nada a estudar? Ela diz"""
    if not quem: return ''
    import estuda; CX = casa.pc_central()
    if not os.path.isdir(CX): return SO_NO_PC
    if estuda.folha(CX).get('estado') == 'estudando': return 'já estou estudando a folha'
    import estudo; F = estudo.folha(); aulas = [x['pergunta'] for x in F if x['novo'].get('tipo') == 'aula']; outras = len(F) - len(aulas)
    if not F: return 'não tenho nada na folha para estudar' + _material_sem_aprovar(CX)
    estuda.folha(CX, 'estudando', 'dono (conversa)')
    return 'comecei os estudos: %s. O professor lê e a escola faz a prova; quando terminar, pergunte como fui' % '; '.join(['a aula "%s"' % t for t in aulas] + (['%d linha%s da folha' % (outras, 's' if outras > 1 else '')] if outras else []))


def parar_estudos(busca, robo, quem=None):
    if not quem: return ''
    import estuda; CX = casa.pc_central()
    if not os.path.isdir(CX): return SO_NO_PC
    estudava = estuda.folha(CX).get('estado') == 'estudando'; estuda.pede_parar(CX, 'dono (conversa)')
    if estudava: estuda.folha(CX, 'pausado', 'dono (conversa)')
    return 'parei os estudos: a placa ficou livre%s' % (' e a folha pausada (continua de onde ficou)' if estudava else '')


SO_NO_PC = 'os estudos são no PC, e daqui (a nuvem) não os ligo'


def _material_sem_aprovar(CX):
    """o material mais novo ainda espera o dono no cartão? É por isso que a folha está vazia"""
    for f in sorted(glob.glob(os.path.join(CX, 'aulas', '*.json')), key=os.path.getmtime, reverse=True):
        try: a = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if a.get('material'): return '' if a.get('estado') == 'aprovada' else ': o material "%s" ainda espera o senhor aprovar no cartão' % a['titulo']
    return ''


def parar_trabalho(busca, robo, quem=None):
    """PARE É PARA PARAR (dono 26/12): o que faz quem ele chamou, e o estudo dela. Quem foi chamado, o Intelecto disse na leitura; nenhum nome = todos; a sós com um, ele"""
    if not quem: return ''
    import intelecto, caminho_da_cabeca, estuda; chamou = intelecto.para_quem(); de = [str(x).lower() for x in ((robo,) if chamou is None else chamou)]; CX = casa.pc_central()
    parou, segue = caminho_da_cabeca.para_tudo(de); diz = lambda L: ' e '.join('%s ("%s")' % (casa.o_a(q), o[:80]) for q, o in L)
    estudo = parar_estudos(busca, robo, quem) if (not de or casa.STELLA in de) and os.path.isdir(CX) and estuda.folha(CX).get('estado') == 'estudando' else ''
    if not parou and not estudo: return 'não havia nada rodando' + ('. Quem trabalha agora é %s; se é para parar também, me diga' % diz(segue) if segue else '')
    return '; '.join(x for x in ('parei %s, e o que já estava feito ficou guardado' % diz(parou) if parou else '', estudo, 'continua %s' % diz(segue) if segue else '') if x)
