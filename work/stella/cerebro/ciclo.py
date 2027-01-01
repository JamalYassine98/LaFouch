"""O QUE MUDOU? · o que o cérebro faz por MOTIVO, e não por relógio (dono 10/12: "por que por tempo e não por lógica?").

    a cada volta do plantão (olha): cada motivo tem uma MARCA, o estado em que as coisas dele estão → ◇ ela mudou? ele é feito, uma vez só
        chegou coisa nova          → relê só o que mudou (os livros, as fichas, a colheita) · prova as ferramentas · o Argus refaz o mapa
        o dia ou a semana virou    → resume o dia de ontem · a aula de voz e de ouvido · o Titan fecha a semana
        ela terminou, ou juntou    → o Intelecto estuda · a folha encheu · o tempo é dela
    e O ESTUDO DA LISTA, quando dá (a_lista): há o que estudar, o dono parou, a placa e o plano da semana estão livres

Tudo corre numa linha ao lado: a conversa e o plantão nunca esperam por isto, e nada gasta sem passar pelas cotas. São as caixas da direita da página
"O PLANTÃO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import datetime, glob, json, os, subprocess, threading, time, urllib.request
import aviso, cotas, estudo
from fonte import caminhos

AULAS_PARA_ESTUDAR = 30                 # quantas aulas da conversa (o veredito do dono, a dúvida respondida) ela junta para o Intelecto estudar
TESTE = 'https://lafouch-teste.web.app/version.json'
_VISTO, _FALHOU = {}, {}                # de cada motivo: a marca já atendida · o último erro dito
_LINHAS = {}                            # o que corre ao lado agora


def _ao_lado(nome, faz):
    """numa linha ao lado, e uma de cada vez → False: a de antes ainda corre"""
    if nome in _LINHAS and _LINHAS[nome].is_alive(): return False
    _LINHAS[nome] = threading.Thread(target=faz, daemon=True); _LINHAS[nome].start(); return True


# ── ◇ O QUE MUDOU? ─────────────────────────────────────────────────────────────────────────

def olha(log=print):
    """a cada volta do plantão: o que mudou desde a última? O que foi feito vai ao registro"""
    def vai():
        try: feito = o_que_mudou()
        except Exception as e: feito = {'erro': '%s: %s' % (type(e).__name__, str(e)[:200])}
        if feito: log('o cérebro reagiu (por motivo): ' + json.dumps(feito, ensure_ascii=False, default=str)[:600])
    _ao_lado('o que mudou', vai)


def o_que_mudou(agora=None, motivos=None):
    """→ {o motivo: o que foi feito}; {} = nada. O que falhou (sem internet, por exemplo) não fica marcado: tenta de novo quando algo acordar o
    plantão, e o mesmo erro não se repete no registro"""
    agora = agora or time.time(); feito = {}
    for nome, marca, faz in motivos or MOTIVOS:
        try: m = marca(agora)
        except Exception: continue
        if m == _VISTO.get(nome, ()): continue
        try: r = faz(agora); _VISTO[nome] = m; _FALHOU.pop(nome, None)
        except Exception as e:
            r = 'erro (tento de novo quando algo acordar o plantão): %s' % str(e)[:80]
            if _FALHOU.get(nome) == r: r = None
            else: _FALHOU[nome] = r
        if r: feito[nome] = r
    return feito


def _arquivos(*onde):
    """a marca de um lugar: os arquivos dele, com o tamanho e a hora de cada um"""
    return tuple((os.path.basename(p), os.path.getsize(p), int(os.path.getmtime(p))) for p in sorted(glob.glob(os.path.join(*onde))))


# ── CHEGOU COISA NOVA ─────────────────────────────────────────────────────────────────────────

def _rele_os_livros(agora):
    """RELÊ SÓ O QUE MUDOU · os livros"""
    import aprende; r = aprende.le_livros(); return r if r['novas'] or r['sairam'] else None


def _marca_das_fichas(agora):
    import aprende; return aprende._versao('assuntos.jsonl'), _arquivos(casa.escola('intelecto', 'base'), '*', '*.json'), 'fichas' in _LINHAS and _LINHAS['fichas'].is_alive()


def _rele_as_fichas(agora):
    """RELÊ SÓ O QUE MUDOU · as fichas e as aulas: a bibliotecária lê de novo só as que mudaram, e dá estante ao que nasceu do uso. Sem ela nesta
    máquina (a nuvem): nada"""
    import bibliotecaria; L = bibliotecaria.ligado(); diz = lambda t: print(t, flush=True)
    def vai():
        try: bibliotecaria.refaz_gavetas(ligado=L, log=diz); bibliotecaria.arruma(log=diz)
        except Exception as e: diz('o índice da bibliotecária: %s: %s' % (type(e).__name__, str(e)[:160]))
    return 'a bibliotecária está conferindo o índice' if L and _ao_lado('fichas', vai) else None


def _marca_das_ferramentas(agora):
    from fonte import ferramentas; return ferramentas.marca()


def _prova_as_ferramentas(agora):
    """PROVA AS FERRAMENTAS: a lista, ou o ensino de uma, mudou → ela sabe qual usar, e quando? (escola/entrada.py ferramentas)"""
    from fonte import ferramentas
    try: feita = json.load(open(casa.pc_central(ferramentas.PROVADAS), encoding='utf-8')).get('marca')
    except (OSError, ValueError): feita = None
    return None if feita == ferramentas.marca() else _pede('ferramentas-', 'escola/entrada.py', ['ferramentas'], 'a lista de ferramentas mudou', 'a lista de ferramentas mudou: ela vai fazer a prova delas')


def _versao_do_teste(): return str(json.load(urllib.request.urlopen(TESTE, timeout=15))['v'])


_PASSEIO = {'quantos': 0, 'falhou': None}   # os passeios que já terminaram · a versão em que o último falhou


def _refaz_o_mapa(agora):
    """O ARGUS REFAZ O MAPA, passeando pelo app novo do Teste (ele só roda o programa, não pensa). Falhou: tenta de novo na próxima versão. Saiu outra no
    meio: passeia nela (o passeio que termina muda a marca)"""
    v = _versao_do_teste()
    try: feito = caminhos.versao_viva()
    except Exception: feito = None
    if v in (feito, _PASSEIO['falhou']): return None
    def vai():
        try: r = subprocess.run([sys.executable, casa.robo('argus', 'motor', 'explorador.py'), 'mapa-vivo'], capture_output=True, text=True); bem = not r.returncode; fim = ((r.stdout if bem else r.stderr or r.stdout) or '').strip().split('\n')[-1][:200]
        except Exception as e: bem, fim = False, '%s: %s' % (type(e).__name__, str(e)[:160])
        _PASSEIO.update(quantos=_PASSEIO['quantos'] + 1, falhou=None if bem else v); print('mapa vivo (versão %s): %s' % (v, fim or ('feito' if bem else 'o passeio falhou sem dizer por quê')), flush=True)
    return 'o passeio da versão %s começou (o Argus roda o programa, sem pensar)' % v if _ao_lado('mapa', vai) else None


# ── O DIA OU A SEMANA VIROU ─────────────────────────────────────────────────────────────────────

def _hoje(agora): return datetime.date.fromtimestamp(agora).isoformat()


def _resume_o_dia(agora):
    """RESUME O DIA DE ONTEM, uma vez, e guarda na memória: cada linha leva ao que foi dito, e o que o resumo esqueceu entra inteiro"""
    import camadas, escada
    ontem = datetime.date.fromtimestamp(agora - 86400); data = ontem.strftime('%d/%m/%Y')
    if os.path.exists(os.path.join(camadas.PASTA, 'dia-%s.md' % ontem.isoformat())): return 'o dia %s já está resumido' % data
    texto, faltam = camadas.resume_dia(data, lambda p: escada.pensa(p, (), uso='dentro', aceita=lambda j: bool(j.get('topicos')), prazo=120)['resposta'])
    if not texto: return 'o dia %s não tem decisões no bruto' % data
    camadas.grava_dia(data, texto); return 'o dia %s resumido (%d linhas entraram inteiras)' % (data, len(faltam))


def _marca_da_voz(agora):
    from voz import estuda_voz; return '%s·%s' % (_hoje(agora), estuda_voz.material())


def _a_aula_de_voz(agora):
    """A AULA DE VOZ E DE OUVIDO (dono 24/12): um dia novo, ou material novo (escola/voz/estuda_voz.py). Já feita com a marca de hoje: nada"""
    from voz import estuda_voz; m = _marca_da_voz(agora)
    return None if estuda_voz._le('feita.json', {}).get('marca') == m else _pede('voz-aprende-', 'escola/voz/estuda_voz.py', ['--marca', m] + estuda_voz.tem_novo(), 'a aula de voz e ouvido', 'a aula de voz e ouvido', 'voz')


def _o_titan_fecha(agora): cotas.semanal(agora)      # O TITAN FECHA A SEMANA: o que ela gastou


# ── ELA TERMINOU, OU JUNTOU ─────────────────────────────────────────────────────────────────────

def _aulas(agora):
    import aprende; return aprende.aulas_pendentes() // AULAS_PARA_ESTUDAR


def _o_intelecto_estuda(agora):
    """O INTELECTO ESTUDA: juntou aulas da conversa. Só vai ao cérebro o que não fizer cair a prova de sempre (escola/treina.py aprende)"""
    import aprende; n = aprende.aulas_pendentes()
    return None if n < AULAS_PARA_ESTUDAR else _pede('intelecto-aprende-', 'escola/treina.py', ['aprende'], '%d aulas da conversa para estudar' % n, 'o Intelecto vai estudar')


def _copia():
    """a lista do estudo, pela cópia desta máquina (não vai à nuvem a cada volta)"""
    return [json.loads(l) for l in open(estudo._arq(), encoding='utf-8') if l.strip()]


def _cheia(agora=None):
    """a folha encheu? (estudo.CHEIA linhas esperando a leitura do professor)"""
    try: return len(estudo.folha(_copia(), lidas=False)) >= estudo.CHEIA
    except (OSError, ValueError, AttributeError): return False


def _a_folha_encheu(agora):
    """A FOLHA ENCHEU → ESTUDA A FOLHA: aqui só se liga, como o botão da Central (estuda.folha). O dono pausou, ou cancelou: só ele liga de novo"""
    import estuda; CX = casa.pc_central(); c = estuda.folha(CX)
    if not _cheia() or c.get('estado') == 'estudando' or (c.get('por') == 'dono' and c.get('estado') in ('pausado', 'parado')): return None
    estuda.folha(CX, 'estudando', 'a folha encheu'); return 'a folha encheu (%d linhas): o professor vai ler' % estudo.CHEIA


def _marca_do_tempo_livre(agora):
    import vontade; return tuple(vontade.aconteceu(casa.pc_central()) or ())


def _o_tempo_e_dela(agora):
    """O TEMPO É DELA: acabou um estudo, ou virou o dia → ela escolhe o que fazer, faz, e escreve no caderno (vontade.vive)"""
    import vontade; r = vontade.vive(log=lambda t: print(t, flush=True)); aviso.acorda(); return r      # (os outros motivos esperaram por ela: o plantão olha de novo)


def _pede(comeco, script, args, porque, diz, materia='intelecto'):
    """um estudo na caixa do PC, um de cada vez (estuda.pede_um) → o que se diz ao registro, ou None: o de antes ainda não acabou"""
    import estuda; pid = estuda.pede_um(casa.pc_central(), comeco, script, args, materia, porque); return pid and '%s (%s)' % (diz, pid)


COLHEITA = casa.escola('intelecto', 'colheita')
MOTIVOS = (('livros', lambda agora: _arquivos(casa.memoria('conhecimentos'), '*.md'), _rele_os_livros),
           ('catálogo', _marca_das_fichas, _rele_as_fichas),
           ('colheita', lambda agora: _arquivos(COLHEITA, '*', '*.jsonl'), lambda agora: estudo.junta_colheita(COLHEITA)),
           ('dia', _hoje, _resume_o_dia),
           ('semana', lambda agora: datetime.datetime.utcfromtimestamp(agora).strftime('%G-S%V'), _o_titan_fecha),
           ('mapa vivo', lambda agora: (_versao_do_teste(), _PASSEIO['quantos']), _refaz_o_mapa),
           ('intelecto', _aulas, _o_intelecto_estuda),
           ('ferramentas', _marca_das_ferramentas, _prova_as_ferramentas),
           ('voz', _marca_da_voz, _a_aula_de_voz),
           ('folha', _cheia, _a_folha_encheu),
           ('tempo livre', _marca_do_tempo_livre, _o_tempo_e_dela))


# ── O QUE ELA NÃO SOUBE VAI À FOLHA ────────────────────────────────────────────────────────────────

_ANOTA = threading.Lock()


def conversa_guardada(pasta=None):
    """QUEM ATENDEU ANOTA (caminho_da_fala): a conversa acabou de ser guardada → o que ela não soube vai à lista, a habilidade fraca vira exercício, e a
    conta de uso das lições vai ao caderno. pasta = a caixa de quem atendeu"""
    import aprende
    with _ANOTA:
        if pasta and estudo.PASTA != pasta: estudo.PASTA = pasta
        r = {}
        def anota(fila):
            r['novos'] = estudo.lista(fila)
            try: import placar; r['exercicios'] = placar.exercicios(fila, 'argus')
            except Exception as e: r['exercicios'] = 'erro: %s' % str(e)[:80]
            return fila if r['novos'] or (r['exercicios'] and not isinstance(r['exercicios'], str)) else None
        if anota(estudo.le()) is not None: estudo.muda(anota)            # olha antes: só pede a vez quando há o que pôr (a escola mexe na mesma lista)
        if aprende.usos_cheios(): aprende.guarda_usos()
        return r


# ── O ESTUDO DA LISTA, QUANDO DÁ ────────────────────────────────────────────────────────────────────

RODADAS, CADA = 6, 60                   # quantos itens de cada vez · de quanto em quanto tempo se olha se dá (segundos)
_LISTA = {'olhou': 0.0, 'disse': None}


def a_lista(CX, log=print):
    """O ESTUDO DA LISTA, QUANDO DÁ (no máximo uma vez por minuto, e só se algo acordar o plantão). pausa-estuda.json na caixa = parado, só ele (dono
    19/12 "Pausa ele"): os pedidos, a conversa e os outros estudos seguem"""
    import dono, estuda, pausa, saude
    parado = lambda: pausa.pausado('estudo') or pausa.pausado(arq=os.path.join(CX, 'pausa-estuda.json'))
    if time.time() - _LISTA['olhou'] < CADA or parado(): return
    def vai():
        na_placa = lambda: bool(estuda.rodando() or (saude.contou().get('fazendo') or {}).get('setor') in ('voz', 'gesto') or estuda.ocupado(CX))
        conta = lambda fase: estuda.conta_o_comeco('estuda', 'O que ela não soube responder', 'aula') if fase == 'comeco' else estuda.conta_o_fim()
        try: r = estuda_a_lista(lambda: dono.ocupado(CX) or parado(), na_placa, conta)
        except Exception as e: r = {'erro': '%s: %s' % (type(e).__name__, str(e)[:200])}
        if r: log('ciclo do cérebro: ' + json.dumps({k: len(v) if isinstance(v, list) else v for k, v in r.items()}, ensure_ascii=False, default=str)[:600])
    if _ao_lado('lista', vai): _LISTA['olhou'] = time.time()


def estuda_a_lista(dono_ocupado, na_placa, conta=lambda fase: None):
    """há o que estudar, o dono parou, a placa está livre e o plano da semana também? estuda uns itens, e para entre um e outro se ele chamar
    → {'estudo': como foi, ou por que não deu}; None = o mesmo motivo de não dar já foi dito"""
    def nao(porque):
        if porque == _LISTA['disse']: return None
        _LISTA['disse'] = porque; return {'estudo': porque}
    if dono_ocupado() or na_placa(): return nao('esperando: o dono ou a placa estão ocupados')
    try: vazia = not any(x.get('estado') == 'fila' for x in _copia())
    except (OSError, ValueError, AttributeError): vazia = False          # (sem cópia que se leia: o estudo olha)
    if vazia: return nao('a fila do estudo está vazia')
    pode, porque = estudo.aberto()
    if not pode: return nao(porque)
    conta('comeco')
    try: r = estudo.estuda(estudo.faz, time.time(), dono_chamou=lambda: dono_ocupado() or na_placa(), rodadas=RODADAS)
    finally: conta('fim')
    _LISTA['disse'] = None; return {'estudo': r['fim']}
