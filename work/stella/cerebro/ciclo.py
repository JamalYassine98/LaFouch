import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path.insert(0, casa.memoria())   # a memória (guarda, aprende…) mora em memoria/ (12/12)
# O CICLO DO CÉREBRO DA STELLA (08/12; POR MOTIVO desde 10/12 — ver abaixo). O plantão do PC chama motivos() a cada batida e passo() de
# minuto em minuto, numa linha ao lado (central/plantao.py por_motivo e estudo_sozinho — o plantão nunca espera o cérebro), com as
# funções de verdade (central/dono.py, a placa, as cotas). Tudo o que decide é injetável (a prova troca); nada aqui gasta sem passar
# pelas cotas.
# Prova: work/stella/provas/prova_ciclo.py
import os, time, datetime
sys.path[:0] = [casa.cerebro(), casa.memoria()]; import cotas, estudo   # o estudo da memória mora em memoria/ (13/12)

RODADAS = 6                # rodadas por passo (cada rodada = um item): o estudo é em passos pequenos que guardam onde pararam


def memoria_do_dia(agora=None, pensa=None):
    """(f) a camada do DIA: o resumo de ONTEM (com link para o bruto em cada linha; o que o resumo esquecer entra inteiro), uma vez só."""
    sys.path.insert(0, casa.memoria()); import camadas, escada
    d = datetime.date.fromtimestamp((agora or time.time()) - 86400); data = d.strftime('%d/%m/%Y')
    if os.path.exists(os.path.join(camadas.PASTA, 'dia-%s.md' % d.isoformat())): return 'o dia %s já está resumido' % data
    pen = pensa or (lambda p: escada.pensa(p, (), uso='dentro', aceita=lambda j: bool(j.get('topicos')), prazo=120)['resposta'])
    texto, faltam = camadas.resume_dia(data, pen)
    if not texto: return 'o dia %s não tem decisões no bruto' % data
    camadas.grava_dia(data, texto); return 'o dia %s resumido (%d linhas entraram inteiras)' % (data, len(faltam))


# POR MOTIVO, NÃO POR TEMPO (dono 10/12 12:20: "por que por tempo e não por lógica?" — o intervalo de 30 min não protege cota nenhuma,
# quem protege são as cotas; ele só fazia tudo esperar até meia hora sem razão). Cada coisa do cérebro roda quando o MOTIVO dela acontece:
#   · A LISTA do que ela não sabe (estudo.lista) e os exercícios (placar): quando uma conversa acaba de ser GUARDADA — quem atendeu
#     anota (conversa_guardada, chamada pelo atendimento, central/vigia.atende: vale igual no PC e na nuvem);
#   · OS LIVROS (aprende.le_livros): quando um livro mudou no disco (o código novo chegou) — e uma vez quando o corpo nasce;
#   · A COLHEITA (estudo.junta_colheita): do mesmo jeito dos livros — um arquivo dela mudou no disco → entra na memória (15/12: as
#     situações novas e a marca "o que resolve" ficavam no projeto esperando alguém rodar à mão no PC);
#   · O CATÁLOGO DA MEMÓRIA (17/12): as fichas mudaram → a bibliotecária lê de novo só as que mudaram (_catalogo);
#   · O RESUMO de ontem: quando o DIA virou · O TITAN (a conferência da semana): quando a SEMANA virou;
#   · O ESTUDO DO INTELECTO: quando ele JUNTA AULAS da conversa (o veredito do dono e as dúvidas respondidas — _estuda_intelecto);
#   · A VOZ E O OUVIDO (24/12): um dia novo ou material novo → a aula deles (_estuda_voz);
#   · O TEMPO LIVRE DA STELLA (22/12): acabou um estudo, virou o dia → ela escolhe, faz e escreve (livre.py);
#   · O ESTUDO (passo): quando DÁ — há item na fila, o dono parou, a placa está livre e o plano da semana está livre (18/12).
# O plantão chama motivos() a cada batida e ela só age se o estado mudou. O relógio ficou só no que é de fato sobre tempo: a virada
# do dia e da semana, "o dono parou" (olhado de minuto em minuto pelo plantão) e a pergunta da SOBRA (a regra dela conta horas).
_VISTO = {}      # motivo → a marca do estado já atendido
_FALHOU = {}     # motivo → o último erro dito (o mesmo erro não se repete no registro a cada volta)
LIVROS = None     # a pasta dos livros (a prova troca); None = work/stella/conhecimentos
_TRAVA_LISTA = __import__('threading').Lock()


def _marca(*padrao):   # os arquivos de um lugar com o tamanho e a hora de cada um: mudou um = a marca muda
    import glob
    return tuple((os.path.basename(p), os.path.getsize(p), int(os.path.getmtime(p))) for p in sorted(glob.glob(os.path.join(*padrao))))


def _marca_livros(agora): return _marca(LIVROS or casa.memoria('conhecimentos'), '*.md')


def _livros(agora):
    import aprende; r = aprende.le_livros(LIVROS); return r if r['novas'] or r['sairam'] else None


def _titan(agora): cotas.semanal(agora); return None   # a pendência da semana tem id fixo: não repete


TESTE = 'https://lafouch-teste.web.app/version.json'
sys.path.insert(0, casa.cerebro()); from fonte import caminhos   # o endereço do mapa vivo é um só: caminhos.VIVO (13/12)


def _versao_teste(agora=None):
    """a versão publicada no LaFouch Teste (o motivo do mapa vivo mudar: dono 13/12 14:56)."""
    import urllib.request, json
    return str(json.load(urllib.request.urlopen(TESTE, timeout=15))['v'])


_PASSEIO = {'linha': None, 'fim': 0, 'falhou': None}   # o passeio do mapa vivo em curso (um por vez), quantos já terminaram e a versão em que o último falhou


def _marca_mapa(agora=None):
    """o motivo do mapa vivo: a versão do Teste mudou — ou um passeio terminou (aí se olha de novo se o mapa ficou na versão)."""
    return _versao_teste(), _PASSEIO['fim']


def _passeia():
    """o Argus roda o programa do passeio (não pensa): motor/explorador.py mapa-vivo, no app publicado do Teste pelo aparelho dele."""
    import subprocess
    return subprocess.run([sys.executable, casa.robo('argus', 'motor', 'explorador.py'), 'mapa-vivo'], capture_output=True, text=True)   # sem prazo: acaba quando acaba (21/12)


def _mapa_vivo(agora=None, roda=None):
    """O MAPA VIVO na versão do app (dono 13/12 14:56: refeito a cada publicação do Teste, por motivo e não por tempo): se o mapa guardado
    é de outra versão, o passeio roda de novo — como PROGRAMA, numa linha ao lado (é longo: os outros motivos não esperam por ele).
    O ARGUS SÓ RODA, NÃO PENSA (dono 16/12 02:05; até aqui era um pedido em texto ao Argus no PC, que parou na permissão do
    `git worktree add` em todas as versões desde 13/12 — 48 pedidos lidos, nenhum mapa guardado). roda = a prova troca.
    Quando o passeio termina, o motivo é OLHADO DE NOVO (a marca muda: _marca_mapa): deu certo = o mapa já é o da versão e nada roda; saiu outra versão
    no meio = passeia nela; falhou = tenta de novo na PRÓXIMA versão (a causa nova), sem relógio e sem martelar (dono 21/12 20:14)."""
    v = _versao_teste()
    try: feito = caminhos.versao_viva()
    except Exception: feito = None
    if feito == v: return None
    if (_PASSEIO['linha'] and _PASSEIO['linha'].is_alive()) or _PASSEIO['falhou'] == v: return None   # um por vez; nesta versão já falhou: espera a próxima
    import threading
    def anda():
        try: r = (roda or _passeia)(); ok = not r.returncode; fim = ((r.stdout if ok else r.stderr or r.stdout) or '').strip().split('\n')[-1][:200]
        except Exception as e: ok, fim = False, '%s: %s' % (type(e).__name__, str(e)[:160])
        _PASSEIO['falhou'] = None if ok else v
        _PASSEIO['fim'] += 1
        print('mapa vivo (versão %s): %s' % (v, fim or ('feito' if ok else 'o passeio falhou sem dizer por quê')), flush=True)
    _PASSEIO['linha'] = threading.Thread(target=anda, daemon=True); _PASSEIO['linha'].start()
    return 'o passeio da versão %s começou (o Argus roda o programa, sem pensar)' % v


AULAS_PARA_ESTUDAR = 30   # o Intelecto estuda quando junta estas aulas da conversa (o veredito do dono e as dúvidas respondidas)
APRENDE = 'intelecto-aprende-'   # o começo do id do estudo por motivo (um por vez)


def _aulas(agora=None):
    """o motivo do estudo do Intelecto: cada AULAS_PARA_ESTUDAR aulas novas da conversa mudam a marca"""
    import aprende; return aprende.aulas_pendentes() // AULAS_PARA_ESTUDAR


def _pede_estudo(comeco, script, args, porque, CX=None, materia='intelecto'):
    """um pedido 'estuda' na caixa do PC, no main de agora — um por vez: com um do mesmo começo já pedido ou rodando, espera ele terminar (None)"""
    import glob, json, subprocess
    CX = CX or casa.pc_central(); sys.path.insert(0, casa.central()); import estuda
    if glob.glob(os.path.join(CX, 'pedidos', comeco + '*.json')): return None
    for a in glob.glob(os.path.join(CX, 'resultados', comeco + '*.json')):
        try:
            if json.load(open(a, encoding='utf-8')).get('estado') not in estuda.ESTADOS_FIM: return None
        except (OSError, ValueError): pass
    g = lambda *a: subprocess.run(['git', '-C', casa.raiz()] + list(a), capture_output=True, text=True)
    g('fetch', '-q', 'origin'); commit = g('rev-parse', 'origin/main').stdout.strip()
    if not commit: raise RuntimeError('sem o main de agora')
    return estuda.pede(CX, {'commit': commit, 'materia': materia, 'script': script, 'args': args, 'quem': 'STELLA', 'porque': porque}, comeco + str(int(time.time())))


def _estuda_intelecto(agora=None, CX=None):
    """O INTELECTO ESTUDA POR MOTIVO (dono 15/12 00:01; "como a stella vai aprender se ninguém ensina ela?"): juntou aulas da conversa →
    o pedido 'estuda' na caixa do PC (escola/treina.py aprende: cresce por dentro, estuda, e só vai ao cérebro se a prova de sempre não
    cair), no main de agora."""
    import aprende
    if aprende.aulas_pendentes() < AULAS_PARA_ESTUDAR: return None
    pid = _pede_estudo(APRENDE, 'work/stella/escola/treina.py', ['aprende'], '%d aulas da conversa para estudar' % aprende.aulas_pendentes(), CX)
    return pid and 'o Intelecto vai estudar (%s)' % pid


def _marca_voz(agora=None):
    sys.path.insert(0, casa.escola('voz')); import estuda_voz; return '%s·%s' % (datetime.date.fromtimestamp(agora or time.time()).isoformat(), estuda_voz.material())


def _estuda_voz(agora=None, CX=None):
    """A VOZ E O OUVIDO NA ESCOLA (dono 24/12 21:42: "é só colocar ele como parte da escola"): um dia novo, ou material novo → a aula de voz e ouvido
    (escola/voz/estuda_voz.py), pelo mesmo pedido 'estuda' das outras. Já feita com a marca de hoje: nada."""
    m = _marca_voz(agora); import estuda_voz
    if estuda_voz._le('feita.json', {}).get('marca') == m: return None
    pid = _pede_estudo('voz-aprende-', 'work/stella/escola/voz/estuda_voz.py', ['--marca', m] + estuda_voz.tem_novo(), 'a aula de voz e ouvido', CX, 'voz')
    return pid and 'a aula de voz e ouvido (%s)' % pid


def _marca_ferramentas(agora=None):
    from fonte import ferramentas; return ferramentas.marca()


def _ferramentas(agora=None, CX=None):
    """A FERRAMENTA NOVA (dono 24/12 16:40: "futuras ferramentas… ela tem que já ir se adaptando sempre"): a lista, o ensino de uma ferramenta ou a aula
    mudou → ela faz a prova das ferramentas (escola/entrada.prova_ferramentas). Já feita com a lista de hoje: nada."""
    import json; from fonte import ferramentas; CX = CX or casa.pc_central()
    try: feita = json.load(open(os.path.join(CX, ferramentas.PROVADAS), encoding='utf-8')).get('marca')
    except (OSError, ValueError): feita = None
    if feita == ferramentas.marca(): return None
    pid = _pede_estudo('ferramentas-', 'work/stella/escola/entrada.py', ['ferramentas'], 'a lista de ferramentas mudou', CX)
    return pid and 'a lista de ferramentas mudou: ela vai fazer a prova delas (%s)' % pid


_CATALOGO = {'linha': None}


def _marca_catalogo(agora=None):
    import aprende; return aprende._versao('assuntos.jsonl'), _marca(casa.escola('intelecto', 'base'), '*', '*.json'), bool(_CATALOGO['linha'] and _CATALOGO['linha'].is_alive())


def _catalogo(agora=None):
    """O CATÁLOGO ACOMPANHA A MEMÓRIA (dono 17/12 14:03: feito "da própria memória", sozinho): as fichas, ou as aulas (26/12), mudaram → a BIBLIOTECÁRIA lê de novo só as
    que mudaram (memoria/bibliotecaria.refaz_gavetas), numa linha ao lado e uma de cada vez; a conversa relê o índice sozinha (bibliotecaria.ligado).
    Sem ela nesta máquina (a nuvem, o PC sem o torch): nada."""
    import threading
    sys.path.insert(0, casa.memoria()); import bibliotecaria
    L = bibliotecaria.ligado()
    if not L or (_CATALOGO['linha'] and _CATALOGO['linha'].is_alive()): return None
    def refaz():
        try: bibliotecaria.refaz_gavetas(ligado=L, log=lambda t: print(t, flush=True)); bibliotecaria.arruma(log=lambda t: print(t, flush=True))   # e dá estante ao que nasceu do uso (19/12)
        except Exception as e: print('o índice da bibliotecária: %s: %s' % (type(e).__name__, str(e)[:160]), flush=True)
    _CATALOGO['linha'] = threading.Thread(target=refaz, daemon=True); _CATALOGO['linha'].start()
    return 'a bibliotecária está conferindo o índice'


def _copia():
    """a fila do estudo pela cópia desta máquina (não vai à nuvem a cada minuto)"""
    import json
    return [json.loads(l) for l in open(estudo._arq(), encoding='utf-8') if l.strip()]


def tem_fila():
    """há o que estudar? Sem cópia legível: deixa o estudo olhar."""
    try: return any(x.get('estado') == 'fila' for x in _copia())
    except (OSError, ValueError, AttributeError): return True


def folha_cheia(agora=None):
    """a folha ENCHEU? (estudo.CHEIA linhas esperando a leitura do professor). Sem cópia legível: não."""
    try: return len(estudo.folha(_copia(), lidas=False)) >= estudo.CHEIA
    except (OSError, ValueError, AttributeError): return False


def _marca_livre(agora=None):
    import livre; return tuple(livre.aconteceu(casa.pc_central()) or ())


def _livre(agora=None):
    """O TEMPO LIVRE (22/12): acabou um estudo ou virou o dia → a Stella escolhe o que quer fazer, faz e escreve no caderno (cerebro/livre.py)"""
    import livre; r = livre.vive(log=lambda t: print(t, flush=True))
    casa.acorda(); return r   # os outros motivos esperaram por ela (uma linha só): o plantão olha de novo


def _liga_folha(agora=None, CX=None):
    """A FOLHA ENCHEU → O PROFESSOR LÊ (dono 19/12; o desenho: work/esbocos/colheita-fila-de-entrada). Só LIGA o estudo da folha (o mesmo
    estado que o botão da Central muda: central/estuda.folha); quem estuda é o plantão (estudo_da_folha). O dono pausou ou cancelou: só ele
    liga de novo."""
    if not folha_cheia(): return None
    CX = CX or casa.pc_central(); sys.path.insert(0, casa.central()); import estuda
    c = estuda.folha(CX)
    if c.get('estado') == 'estudando' or (c.get('por') == 'dono' and c.get('estado') in ('pausado', 'parado')): return None
    estuda.folha(CX, 'estudando', 'a folha encheu'); return 'a folha encheu (%d linhas): o professor vai ler' % estudo.CHEIA


MOTIVOS = (('livros', _marca_livros, _livros),
           ('catálogo', _marca_catalogo, _catalogo),                                                       # as fichas mudaram: o catálogo lê só o que mudou                                                             # qualquer corpo
           ('colheita', lambda agora: _marca(casa.escola('intelecto', 'colheita'), '*', '*.jsonl'), lambda agora: estudo.junta_colheita(casa.escola('intelecto', 'colheita'))),
           ('dia', lambda agora: datetime.date.fromtimestamp(agora).isoformat(), lambda agora: memoria_do_dia(agora)),   # usa a IA: só o PC
           ('semana', lambda agora: datetime.datetime.utcfromtimestamp(agora).strftime('%G-S%V'), _titan),
           ('mapa vivo', _marca_mapa, _mapa_vivo),                                                         # a versão do Teste mudou (ou um passeio terminou)
           ('intelecto', _aulas, _estuda_intelecto),                                                       # juntou aulas da conversa: o Intelecto estuda
           ('ferramentas', _marca_ferramentas, _ferramentas),                                             # ferramenta nova, ou o ensino dela mudou: a prova das ferramentas
           ('voz', _marca_voz, _estuda_voz),                                                               # um dia novo ou material novo: a aula de voz e ouvido
           ('folha', lambda agora: folha_cheia(), lambda agora: _liga_folha(agora)),                         # a folha encheu: o professor lê (o plantão estuda)
           ('tempo livre', _marca_livre, _livre))


def motivos(agora=None, quais=None):
    """uma batida: para cada motivo, se o estado mudou desde a última vez, reage. Volta só o que de fato fez ({} = nada mudou)."""
    agora = agora or time.time(); feito = {}
    for nome, marca, reage in (quais if quais is not None else MOTIVOS):
        try: m = marca(agora)
        except Exception: continue
        if m == _VISTO.get(nome, ()): continue
        try: r = reage(agora); _VISTO[nome] = m; _FALHOU.pop(nome, None)
        except Exception as e:   # falhou (sem internet, por exemplo): não fica marcado — tenta de novo na próxima volta do plantão, que acorda
            # também quando a internet volta (a presença ao vivo reconecta) — sem a espera de relógio que dobrava (dono 21/12 20:14 "Concordo")
            r = 'erro (tento de novo quando algo acordar o plantão): %s' % str(e)[:80]
            if _FALHOU.get(nome) == r: r = None   # o mesmo erro de novo: não repete no registro
            else: _FALHOU[nome] = r
        if r: feito[nome] = r
    return feito


def conversa_guardada(pasta=None):
    """QUEM ATENDEU ANOTA (dono 10/12 12:26): uma conversa acabou de ser guardada (com o caso, na conversa — 14/12) → a lista do que ela não sabe e os exercícios,
    na hora, no corpo que atendeu (PC ou nuvem). pasta = a caixa do aprendizado de quem atendeu (a mesma dos casos)."""
    with _TRAVA_LISTA:
        if pasta and estudo.PASTA != pasta: estudo.PASTA = pasta
        r = {}
        def anota(fila):
            r['novos'] = estudo.lista(fila)
            try: sys.path.insert(0, casa.escola()); import placar; r['exercicios'] = sum(placar.exercicios(fila, x) for x in ('argus',))   # B6: a habilidade fraca vira exercício
            except Exception as e: r['exercicios'] = 'erro: %s' % str(e)[:80]
            return fila if r['novos'] or (r['exercicios'] and not isinstance(r['exercicios'], str)) else None
        if anota(estudo.le()) is not None: estudo.muda(anota)   # olha antes; só quando tem o que pôr pede a vez (a escola mexe na mesma fila enquanto ele conversa)
        import aprende
        if aprende.usos_cheios(): aprende.guarda_usos()   # a conta de uso das lições vai ao caderno aqui, com a resposta já dada
        return r


_DISSE = [None]                       # o último motivo de NÃO estudar que foi ao registro (só vai de novo quando muda)


def passo(agora=None, dono_ocupado=lambda: False, placa_ocupada=lambda: False, fazer=None, forca=False, conta=lambda fase: None):
    """O ESTUDO, QUANDO DÁ (o plantão olha de minuto em minuto, uma volta de cada vez): há item na fila, o dono parou, a placa está livre
    e o plano da semana está livre (estudo.aberto) — então estuda algumas rodadas e, continuando a dar, a volta seguinte segue dali (sem esperar 30 min entre elas).
    'agiu' = estudou, ou o motivo de não estudar MUDOU (o registro não repete a mesma espera a cada minuto). forca = a prova.
    conta('comeco' | 'fim') = quem liga (o plantão) conta à Central que ela começou e parou de estudar a lista — só quando estuda de verdade."""
    agora = agora or time.time(); feito = {'agiu': False}
    def nao(m):
        feito['estudo'] = m; feito['agiu'] = bool(forca) or m != _DISSE[0]; _DISSE[0] = m; return feito
    if dono_ocupado() or placa_ocupada(): return nao('esperando: o dono ou a placa estão ocupados')
    if not tem_fila(): return nao('a fila do estudo está vazia')
    pode, motivo = estudo.aberto()
    if not pode: return nao(motivo)   # a sessão de estudo é do Claude, só pelo plano da semana (18/12): cheio, espera
    conta('comeco')
    try: r = estudo.estuda(fazer or estudo.faz, agora, dono_chamou=lambda: dono_ocupado() or placa_ocupada(), rodadas=RODADAS)
    finally: conta('fim')
    feito['agiu'] = True; feito['estudo'] = r['fim']; _DISSE[0] = None; return feito
