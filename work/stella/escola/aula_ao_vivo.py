import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O NOME DESTE ARQUIVO é aula_ao_vivo (19/12): até aí chamava-se ao_vivo.py, o MESMO nome da porta do laboratório (robos/argus/setor_app/
# ao_vivo.py, a SalaNuvem). Desde 18/12 13:44 o plantão importava ESTE (central/estuda.conta_o_comeco) e o Argus, no mesmo programa, pedia
# `import ao_vivo` para entrar na mesa e recebia este — "module 'ao_vivo' has no attribute 'SalaNuvem'", de 30 em 30 s: a mesa abria no
# celular do dono e ninguém entrava. Dois arquivos da casa nunca levam o mesmo nome de módulo.
# A ESCOLA CONTA A AULA AO VIVO (dono 16/12 18:38–18:54; estudo: work/esbocos/mapa-unico/stella-estudando/tela/DADOS-AO-VIVO.md).
# A tela "Central Stella" do app mostra a Stella estudando: para o painel escrever a aula de VERDADE, a aula (treina.aula) conta aqui cada
# passo — a pergunta chegou · a resposta foi corrigida · a aula acabou — e este arquivo grava UM lugar no canal ao vivo do escritório
# (o mesmo da presença): escola/agora = {aula, faz, materia, cad: o caderno, total, feitas, certas, fase, de, f, e, r, fez, g, c, s, nome, rodada, antes, em}.
# UMA LÓGICA SÓ (dono 17/12 14:56, aprovado 15:08: "literalmente mostrar o que ela ta fazendo agora"): QUEM FAZ DIZ O QUE FAZ — `faz`
# (aula · correcao · prova · treino · recuperacao · contas · ouvir; a tabela da tela: src/familias/stella-agora.js ST_FAZ) — e a tela só mostra.
# O COMEÇO E O FIM SÃO DE QUEM LIGA (dono 18/12: "pq não é automático?"): o plantão conta que um estudo começou (central/estuda.conta_o_comeco) e que
# acabou (conta_o_fim) — TODO estudo aparece, sem o programa dele lembrar de nada; o programa que tem perguntas só acrescenta o detalhe (Aula).
# O último passo fica também no PC (AGORA, abaixo): o plantão, que não lê a nuvem, diz o FIM do que parou ou caiu (fecha).
#   de = quem escreveu ('dono' | 'cliente') · f = a fala da pergunta · e = o que ela entendeu · r = o que ela escreveu · fez = o que ela FEZ, em
#   palavras simples · g = a correção · c = acertou? · s = os segundos que ela levou (a caneta do caderno anda nesse tempo). Na prova da folha:
#   nome = o título da aula · rodada = 1 (antes da aula) | 2 (com a aula nova) · antes = quantas acertava nas MESMAS perguntas (a Central nova,
#   aprovada 22/12 00:41: work/esbocos/central-viva). Sem a fala dela (as matérias da língua), r e g são os campos do gabarito.
# Quem grava é o crachá do Argus no PC (a câmera da escola é o olho dele; central/ponte_stella.cracha, sem chave guardada).
# CONTAR NUNCA ATRAPALHA A AULA: grava numa fila à parte, em ordem; se a nuvem ou o crachá falhar, diz uma vez e a aula segue igual.
import contextlib, glob, json, os, queue, re, threading, time, urllib.request, zlib

LUGAR = 'escola/agora'
FAZ = ('aula', 'correcao', 'prova', 'treino', 'recuperacao', 'contas', 'ouvir')   # o que ela pode estar fazendo: as linhas da tabela da tela (ST_FAZ); fora delas a tela não mostra nada
# O BOLETIM (dono 17/12 17:26–17:44; todas as matérias, 22/12 00:41): escola/boletim = [{n: a matéria, v: a nota da ÚLTIMA prova, d: o dia, aulas: [{n, v, d}]}].
# Não é um caderno novo: é a LEITURA do que a escola já guarda — as matérias são as PASTAS dela (escola/intelecto/base/<matéria>/, cada uma com o
# seu MATERIA.txt: o nome na 1ª linha, o lugar no boletim na 2ª) e as notas, um arquivo por prova de aula feita (treina.aula, na pasta do candidato).
# MATÉRIA NOVA ENTRA SOZINHA (dono 17/12 17:57–17:58): criou a pasta, aparece — sem prova, diz que ainda não tem (v fica de fora).
BOLETIM = 'escola/boletim'
CADERNO, PAGINAS, MATERIAL = 'escola/caderno', 'escola/paginas/', 'escola/material'   # o caderno dela (o índice) · as páginas de cada parte dele · o material esperando o dono ou o estudo, com as estantes da biblioteca
TETO = 400   # letras por texto (a regra da nuvem recusa mais)


def _texto(v):
    if isinstance(v, (list, tuple)): v = ', '.join(str(x) for x in v)
    return re.sub(r'\s+', ' ', str('' if v is None else v)).strip()[:TETO]


def fala(frase):
    """a fala que vai ao caderno e ao quadro → (quem escreveu: 'dono' | 'cliente' | '' = ninguém: é a frase de um EXERCÍCIO, a fala): a linha 'Fala:'; senão a
    última da CONVERSA; sem elas, a pergunta inteira (dono 24/12 10:45: a frase do exercício aparecia como "O cliente escreveu"). (Até 22/12 procurava só 'cliente:': nas perguntas do dono o quadro mostrava "QUEM RESPONDE:".)"""
    t = str(frase or ''); L = [l.strip() for l in t.split('\n') if l.strip()]
    for l in reversed(L):
        if l.startswith('Fala:'): return 'cliente', _texto(l[5:])
    c = t.split('CONVERSA:\n')[-1].split('\n\n')[0] if 'CONVERSA:\n' in t else t
    for l in reversed(c.split('\n')):
        m = re.match(r'\s*(dono|cliente): (.*)', l)
        if m: return m.group(1), _texto(m.group(2))
    return '', _texto(' · '.join(L))


def pedido(a):
    """o que a aula PERGUNTA, em uma linha: a 1ª do pedido dela (dono 24/12 10:50: a página do caderno tem de ter a pergunta e a aula)"""
    return _texto(str((a or {}).get('pedido') or '').strip().split('\n')[0])


def fez(f):
    """o que ela FEZ com o pedido, em palavras simples ('' = esta matéria não pede ação)"""
    if not isinstance(f, dict) or 'o_que_fazer' not in f: return ''
    n = str(f.get('o_que_fazer') or '').strip()
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas   # como se conta cada uma: o registro dela (ferramentas-ensino.json)
    return {ferramentas.CONVERSAR: 'Só respondeu', ferramentas.OUTRA: 'Pediu ajuda ao motor'}.get(n) or ferramentas.ensino(n).get('fez') or 'Usou "%s"' % n


OPCOES = 4   # quantas opções cabem na página do caderno


def opcoes(q, a=None, D=None):
    """AS OPÇÕES QUE ELA TINHA (dono 26/12 03:08 e 03:15: na múltipla escolha, "em vez dela escrever a opção ela marca com um circulo"): as situações que estavam na mesa, ou a lista do formulário da
    aula → (o campo que ela preenche, [(o valor, o que se lê na página)]). Vão até OPCOES, na ordem delas: a certa, a que ela marcou e as primeiras das outras. A pergunta que já as traz escritas
    ("1) …") fica como está, e a de resposta livre não tem nenhuma → (None, [])"""
    g = q.get('gabarito') or {}; t = str(q.get('frase') or ''); P = ((a or {}).get('formulario') or {}).get('properties') or {}
    if 'numero' in g and 'SITUAÇÕES CANDIDATAS:\n' in t: c, L = 'numero', re.findall(r'(?m)^\[(\d+)\] .*? — (.+)$', t.split('SITUAÇÕES CANDIDATAS:\n')[1]) + [('0', 'nenhuma destas')]
    else: c = next((k for k, v in g.items() if isinstance(v, str) and v in (P.get(k) or {}).get('enum', ())), None) if not re.search(r'(?m)^\s*(?:\[\d+\]|\d+\)) ', t) else None; L = [(v, v) for v in P[c]['enum'] if v] if c else []
    fica = list(dict.fromkeys([str(g.get(c)), *([str(D[c])] if D and D.get(c) else []), *(v for v, _ in L)]))[:OPCOES]
    curta = lambda s: s if len(s) <= 64 else s[:63].rsplit(' ', 1)[0] + '…'
    return c, [(v, curta(_texto(s))) for v, s in L if v in fica]


def do_gabarito(gabarito, de):
    """os campos que o gabarito corrige, lidos em `de` (a resposta dela ou o próprio gabarito); o '*' (basta dizer algo) não é um certo a mostrar."""
    T = [_texto(de.get(k)) for k, v in (gabarito or {}).items() if v != '*' and isinstance(de, dict)]
    return _texto(' · '.join(t for t in T if t)) or ('nenhuma' if any(isinstance(v, list) for v in (gabarito or {}).values()) else '')   # a lista vazia é resposta: nenhuma palavra


@contextlib.contextmanager
def a_vez(para=None, log=print):
    """UMA PROVA DE CADA VEZ (dono 24/12 20:16: "ela ta fazendo duas aulas ao mesmo tempo?" — a folha e a prova das ferramentas dividiam a placa, e a
    tela pulava de uma para a outra): quem vai perguntar pega a vez e a solta no fim; a outra espera. A vez é uma PASTA na caixa do PC (criar pasta é
    de um só, no Windows e no Ubuntu); quem a tem a toca de 15 em 15 s: sem toque há 1 minuto, o dono dela caiu, e ela é de quem chegar.
    → True, ou False se mandaram parar enquanto esperava."""
    d = os.path.join(casa.pc_central(), 'a-vez-da-prova'); avisou = False
    while True:
        try: os.mkdir(d); break
        except FileExistsError: pass
        except OSError: yield True; return   # sem a caixa do PC (outra máquina): não há com quem dividir
        try:
            if time.time() - os.path.getmtime(d) > 60: os.rmdir(d); continue
        except OSError: continue
        if para and para(): yield False; return
        if not avisou: avisou = True; log('outra prova está rodando: espero a vez')
        time.sleep(2)
    fim = threading.Event()
    def toca():
        while not fim.wait(15):
            try: os.utime(d)
            except OSError: pass
    threading.Thread(target=toca, daemon=True).start()
    try: yield True
    finally:
        fim.set()
        try: os.rmdir(d)
        except OSError: pass


def faz_de(materia, faz):
    """a cena da matéria (dono 24/12 20:38: nas contas, "a animação onde ela usa a calculadora dela"): a aula e a prova de uma matéria que diz "faz: contas" no
    MATERIA.txt são contadas à tela com a cena dela, e não com a de escrever. Matéria nova escolhe a sua na mesma linha."""
    L = [l[4:].strip() for l in diz_a_materia(str(materia or '')).split('\n') if l.startswith('faz:')]
    return L[0] if L and L[0] in FAZ and faz in ('aula', 'prova') else faz


def _agora(): return os.path.join(casa.pc_central(), 'escola-agora.json')   # o último passo contado, no PC


def _poe(lugar, valor):
    sys.path.insert(0, casa.central()); import ponte_stella
    u = '%s/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), lugar, ponte_stella.cracha('argus'))
    urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(valor).encode(), method='PUT', headers={'Content-Type': 'application/json'}), timeout=10).read()


def _grava(valor):
    try: json.dump({k: v for k, v in valor.items() if k != 'em'}, open(_agora(), 'w', encoding='utf-8'), ensure_ascii=False)
    except OSError: pass
    _poe(LUGAR, valor)


def pasta_da(materia):
    """onde mora a pasta de uma matéria: as que ela lê (escola/intelecto/base) e as que ela escuta (escola/voz/base: a entonação e ouvir gente, dono 24/12 21:42)"""
    return next((d for d in (casa.escola(x, 'base', str(materia)) for x in ('intelecto', 'voz')) if os.path.isdir(d)), casa.escola('intelecto', 'base', str(materia)))


def materias(): return sorted(d for x in ('intelecto', 'voz') for d in glob.glob(casa.escola(x, 'base', '*')) if os.path.isdir(d))


def feitas(): return [f for x in casa.MATERIAS for f in glob.glob(os.path.join(casa.pc_escola('candidatos', '*', materia=x), 'aula-*.json'))]   # o resultado de cada prova, na escola do PC


ENSAIO = 10   # menos perguntas do que isto é ensaio: não entra no caderno


def _quando(a):
    """a hora em que a prova acabou, para pôr em ordem: o nome já a traz (…-AAAAMMDD-HHMM.json, treina.prova). Perguntar ao disco a hora de cada uma das 2.000 custava ~3 s em toda fala do dono (livre.vivi); só a que não traz a hora no nome pergunta."""
    m = re.search(r'-(\d{8}-\d{4})(\d\d)?\.json$', a)
    return m[1] + (m[2] or '00') if m else time.strftime('%Y%m%d-%H%M%S', time.localtime(os.path.getmtime(a)))


_LIDO = {}   # {(o que se tirou dele, o arquivo): (a hora do arquivo, o que se tirou)}


def _hora(f):
    """a hora do arquivo de uma prova. A prova feita não muda mais: pergunta-se ao disco uma vez, e de novo só enquanto é nova (o arquivo pode estar sendo escrito)"""
    if ('hora', f) not in _LIDO or _quando(f) >= time.strftime('%Y%m%d-%H%M%S', time.localtime(time.time() - 600)): _LIDO['hora', f] = os.path.getmtime(f)
    return _LIDO['hora', f]


def _uma_vez(que, f, le, hora=_hora):
    """O QUE SE TIRA DE UM ARQUIVO, TIRADO UMA VEZ SÓ (dono 27/12 01:41: cada página nova relia as 2.000 provas, ~30 s, e a mensagem dele esperava à porta) → le(f); o que não deu para ler não fica guardado"""
    h = hora(f); v = _LIDO.get((que, f))
    if not v or v[0] != h: v = (h, le(f)); _LIDO[que, f] = v
    return v[1]


def _cabeca(f):
    """o cabeçalho do resultado (a matéria, o arquivo da aula, as perguntas, a nota): as linhas da prova vêm depois e não são lidas"""
    c = open(f, encoding='utf-8').read(3000)
    return {k: json.loads((re.search(r'"%s": ("[^"]*"|[\d.]+)' % re.escape(k), c) or [None, 'null'])[1]) for k in ('materia', 'arquivo', 'perguntas', 'tudo_certo_%')}


def provas(pasta=None, minimo=50):
    """as PROVAS DE AULA FEITAS, da mais nova para a mais velha → (a matéria, o arquivo da aula, a nota, o caminho do resultado): só as de `minimo`
    perguntas ou mais (o arquivo do resultado em `pasta`: os candidatos da escola do PC). Um lugar só: o boletim, a nota da prova pedida pela
    conversa (central/estuda.nota) e as estantes leem por aqui."""
    for a in sorted(glob.glob(os.path.join(pasta, 'aula-*.json')) if pasta else feitas(), key=_quando, reverse=True):
        try: d = _uma_vez('cabeca', a, _cabeca)
        except (OSError, ValueError): continue
        if isinstance(d['tudo_certo_%'], (int, float)) and (d['perguntas'] or 0) >= minimo: yield d['materia'], d['arquivo'], d['tudo_certo_%'], a


def dela(arq):
    """a prova é DELA, com a aula? Não: a rodada com o livro de antes, a sem o livro (só medem) e a que ela refez no tempo livre (cerebro/livre._estuda)"""
    return not re.search(r'\((antes|sem o livro|refeita)\)', str(arq or ''))


def nome_da_aula(arq):
    """o nome da aula sem o número e sem a marca da rodada: a prova da folha grava "o-que-foi-mandado.json" (a aula ainda não tem número) e na pasta ela é
    "10-o-que-foi-mandado.json" — até 22/12 as duas não se achavam e a nota dela não entrava no boletim (Montar a frase: 99 do dia 16, com a última em 72)."""
    return re.sub(r'^\d+-', '', re.sub(r'( \(antes\))?\.json$', '', os.path.basename(str(arq or ''))))


def _da_base(f): return {k: v for k, v in json.load(open(f, encoding='utf-8')).items() if k in ('aula', 'pedido', 'formulario')}   # de uma aula, o que o boletim e o caderno mostram: o título, o que ela pergunta e as opções


def boletim(pasta=None, aulas=None):
    """→ [{n, v, d, aulas: [{n, v, d}]}]: de cada matéria, a nota da ÚLTIMA prova (50 perguntas ou mais) das aulas que ela tem hoje, o dia, e as aulas com
    nota, da prova mais nova para a mais velha. Sem prova feita ainda: só o nome. A matéria que não tem prova (a 3ª linha do MATERIA.txt: "sem prova") fica de fora. A ordem: o lugar que a matéria diz (MATERIA.txt); sem ele, depois das outras."""
    N = {}
    for m, arq, nota_, cam in provas(pasta): N.setdefault((m, nome_da_aula(arq)), (nota_, _hora(cam)))   # da mais nova para a mais velha: a primeira de cada aula vale
    B = []
    for d in sorted(x for x in glob.glob(os.path.join(aulas, '*')) if os.path.isdir(x)) if aulas else materias():
        m = os.path.basename(d); T = {}
        for x in sorted(glob.glob(os.path.join(d, '*.json'))):
            try: T[nome_da_aula(x)] = str(_uma_vez('aula', x, _da_base, os.path.getmtime).get('aula') or '')
            except (OSError, ValueError): T[nome_da_aula(x)] = ''
        titulo = lambda k: (lambda v: v[:1].upper() + v[1:])(T[k] if T[k] and list(T.values()).count(T[k]) == 1 else k.replace('-', ' '))[:60]   # aulas com o mesmo título (Montar a frase): o nome do arquivo diz qual é
        A = sorted(((N[(m, k)], titulo(k)) for k in T if (m, k) in N), key=lambda x: -x[0][1])
        try: L = [l.strip() for l in open(os.path.join(d, 'MATERIA.txt'), encoding='utf-8').read().split('\n') if l.strip()]
        except OSError: L = []
        if 'sem prova' in L[2:]: continue   # a vontade e o tempo livre não têm certo nem nota: não são do boletim (dono 22/12 01:07)
        dia = lambda e: time.strftime('%d/%m', time.localtime(e)); A = [{'n': t, 'v': int(v + .5), 'd': dia(e)} for (v, e), t in A]
        B.append((int(L[1]) if len(L) > 1 and L[1].isdigit() else 999, (L[0] if L else m)[:40], dict({'v': A[0]['v'], 'd': A[0]['d'], 'aulas': A[:20]} if A else {})))
    return [dict({'n': n}, **x) for _, n, x in sorted(B, key=lambda b: b[:2])]


DESDE = time.mktime((2026, 12, 21, 23, 30, 0, 0, 0, -1))   # as provas entram no caderno a partir da aula 10, a primeira que ela preparou (dono 22/12 01:21)
FAZ_LIVRE = {'rever': ('Reviu um erro', 'Reviu %d erros'), 'estudar': ('Estudou uma aula',) * 2, 'reler': ('Releu a conversa',) * 2, 'perguntar': ('Deixou uma pergunta',) * 2, 'pedir': ('Fez um pedido ao senhor',) * 2, 'riscar': ('Riscou um pedido',) * 2, 'anotar': ('Anotou a resposta do senhor',) * 2, 'descansar': ('Descansou',) * 2, 'escrever': ('Escreveu no diário',) * 2, 'falar': ('Falou com o senhor',) * 2, 'esperar': ('Guardou para o senhor',) * 2}


def diz_a_materia(materia, arquivo=''):
    """o MATERIA.txt de uma matéria (o nome na 1ª linha). A que ainda não nasceu: o que a aula dela traz ("_materia") ou o que traz outra aula dela na folha —
    só a primeira da leva o trazia, e a tela mostrava a mesma matéria com dois nomes (dono 24/12 20:13)."""
    try: return open(os.path.join(pasta_da(materia), 'MATERIA.txt'), encoding='utf-8').read()
    except OSError: pass
    for f in [arquivo] * bool(arquivo) + sorted(glob.glob(casa.escola('intelecto', 'folha', '*', materia, '*.json'))):
        try: x = json.load(open(f, encoding='utf-8')).get('_materia')
        except (OSError, ValueError): continue
        if x: return x
    return materia.replace('-', ' ').capitalize() + '\n'


DIARIO, ESTUDOS, CONVERSA = 'Diário', 'Estudos', 'Conversa'   # os cadernos DELA (dono 30/12 10:08: livro é o que ela lê, caderno é o que ela escreve): o que fez sem aula · o que anotou ao estudar e ao rever · e onde moram as conversas da folha


def caderno_de(materia, arquivo=''):
    """A BIBLIOTECA (dono 24/12 12:09: "A bibliotequinha dela, em vários cadernos"; work/esbocos/biblioteca): em qual caderno fica uma matéria → o que o MATERIA.txt diz
    ("caderno: Conversa"); sem essa linha, a matéria tem o caderno dela, com o nome dela. Matéria nova ganha caderno sozinha, com a primeira aula na folha."""
    if not materia: return DIARIO
    L = [l.strip() for l in diz_a_materia(str(materia), arquivo).split('\n') if l.strip()]
    return ([l[8:].strip() for l in L if l.startswith('caderno:')] + L)[0][:40]


def estantes(esperam=()):
    """AS ESTANTES DA BIBLIOTECA (aprovado 24/12 23:56: work/esbocos/biblioteca-com-o-material) → [{e: o nome da estante, c: [os cadernos]}], na ordem de escola/ESTANTES.txt.
    Só os cadernos que ela tem: os das matérias da escola, os das provas que ela fez, os das aulas que `esperam` por ela (em branco até ela estudar) e os dois que não são
    de matéria. O caderno que o arquivo não diz entra na última estante."""
    tem = {caderno_de(os.path.basename(d)) for d in materias()} | {caderno_de(m) for m, arq, *_ in provas(minimo=ENSAIO) if dela(arq)} | {x['c'] for x in esperam} | {DIARIO, ESTUDOS}
    E = [(l.split(':', 1)[0].strip(), [c.strip() for c in l.split(':', 1)[1].split('·')]) for l in open(casa.escola('ESTANTES.txt'), encoding='utf-8').read().split('\n') if ':' in l and not l.startswith('#')]
    E[-1][1].extend(sorted(tem - {c for _, C in E for c in C}))
    return [{'e': e, 'c': C} for e, C in ((e, [c for c in C if c in tem]) for e, C in E) if C]


def _da_aula(p, T={}):
    """a matéria de uma página de estudo: a que ela guarda (desde 24/12, a biblioteca) ou, nas de antes, a da aula com esse título"""
    if p.get('materia'): return p['materia']
    if not T:
        for f in sorted(glob.glob(casa.escola('intelecto', 'base', '*', '*.json')), key=lambda f: 'espanhol' in f):   # o mesmo título nas duas línguas: o português é o primeiro
            try: t = json.load(open(f, encoding='utf-8')).get('aula')
            except (OSError, ValueError): continue
            m = os.path.basename(os.path.dirname(f)); T.setdefault(t, m); T['%s (%s)' % (t, nome_da_aula(f).replace('-', ' '))] = m
    return T.get(p.get('aula'))


def _na_pagina(f):
    """uma prova feita, como o caderno a mostra → ({a pergunta errada: a matéria}, a parte do caderno, ou None: a que só mede, o ensaio e a de um LIVRO — dono 30/12: "o caderno era para
    ser os livros dela, não essa goroba": no caderno fica só a prova do ouvido (escola/voz/base), que é o que ela escutou e escreveu)"""
    import livre; e = _hora(f); r = json.load(open(f, encoding='utf-8')); L = r.get('linhas') or []
    if not dela(r.get('arquivo')): return {}, None
    errou = {livre.nome_do_erro(q): r.get('materia') for q in L if not all(q['certo'].values())}
    if len(L) < ENSAIO or not os.path.isdir(casa.escola('voz', 'base', str(r.get('materia')))): return errou, None
    au = {'pedido': r['pedido']} if r.get('pedido') else {}   # (a prova guarda a pergunta de quando foi feita)
    nome = str(r.get('nome') or nome_da_aula(r.get('arquivo')).replace('-', ' ')); certas = sum(all(q['certo'].values()) for q in L); quando = time.strftime('%d/%m, %H:%M', time.localtime(e))
    return errou, {'c': caderno_de(r.get('materia')), 'id': 'p-' + time.strftime('%Y%m%d%H%M%S', time.localtime(e)), 'em': e, 't': 'Prova: ' + nome[:1].upper() + nome[1:60], 'd': '%s · %d de %d' % (quando, certas, len(L)),
                   'paginas': [dict({'faz': 'prova', 'h': quando[-5:]}, **da_resposta(q, q.get('resposta'), all(q['certo'].values()), au)) for q in L]}


def caderno(CX):
    """O QUE ELA ESCREVEU (aprovado 22/12 01:21: work/esbocos/caderno-unico), em ordem, da parte mais velha para a mais nova → [{id, c: em qual caderno da
    biblioteca, t: o título, d: quando, n: quantas páginas, em, paginas}]. É a LEITURA do que já está guardado, sem outra cópia: o tempo livre (cerebro/livre.py: caderno.jsonl; as
    coisas iguais seguidas são uma parte só) e as provas que ela fez (o resultado de cada uma, na escola do PC)."""
    sys.path.insert(0, casa.cerebro()); import livre
    quando = lambda e: time.strftime('%d/%m, %H:%M', time.localtime(e)); C = []; ERROU = {}   # a pergunta errada → a matéria da prova: o erro revisto fica no caderno dela
    for p in livre.paginas(CX):
        if p['escolha'] == 'desenhar': continue   # os desenhos saíram (dono 30/12): o que ela desenhou fica no que ela viveu, e não é mais mostrado
        e = time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S')); pg = dict({'faz': p['escolha'], 'h': p['em'][11:16]}, **{k: _texto(p.get(k)) for k in ('quero', 'porque', 'lapis', 'tinta') if p.get(k)}, **({'s': p['s']} if p.get('s') else {}))
        u = C[-1] if C else None
        if p.get('aula'): pg['t'] = 'Estudou: %s · %d de %d' % (_texto(p['aula'])[:48], p['certas'], p['total'])
        if u and u['chave'] == (p.get('motivo'), p['escolha']) and not p.get('aula'): u['paginas'].append(pg); u['em'] = e; continue
        C.append({'chave': (p.get('motivo'), p['escolha']), 'id': 'l-' + re.sub(r'\D', '', p['em']), 'em': e, 'd': quando(e), 'paginas': [pg], 'p': p})
    for x in C: um, varios = FAZ_LIVRE.get(x['chave'][1], (x['chave'][1],) * 2); n = len(x['paginas']); x['t'] = um if n == 1 else varios % n if '%d' in varios else varios
    for x in C:
        x['t'] = x['paginas'][0].pop('t', x['t'])
    for f in feitas():
        try: errou, x = (None, None) if _hora(f) < DESDE else _uma_vez('prova', f, _na_pagina)
        except (OSError, ValueError): continue
        ERROU.update(errou or {}); C.extend([dict(x)] if x else [])
    for x in C:
        p = x.get('p')
        if p: m = _da_aula(p) if p.get('aula') else ERROU.get(p.get('sobre')); x['c'] = ESTUDOS if p.get('aula') or p['escolha'] == 'rever' else DIARIO;  x['saiu'] = bool(p.get('aula')) and not (m and os.path.isdir(pasta_da(m)))   # a aula de uma matéria que saiu da escola (30/12)
    C = [x for x in C if not x.get('saiu')]
    for k, (id_, t, m, f) in enumerate(livros()):   # OS LIVROS QUE ELA LÊ, cada um no caderno dele, antes do que ela escreveu (em = a ordem deles)
        try: pg = _uma_vez('livro', f, livro, os.path.getmtime)
        except (OSError, ValueError, KeyError): continue
        if pg: C.append({'id': id_, 'c': caderno_de(m), 't': t[:1].upper() + t[1:], 'd': 'para ler', 'em': k, 'paginas': pg})
    return [{'id': x['id'], 'c': x['c'], 't': x['t'][:80], 'd': x['d'], 'n': len(x['paginas']), 'em': x['em'], 'paginas': x['paginas']} for x in sorted(C, key=lambda x: x['em'])]


def fora(CX):
    """em uma linha, o que ela fez no último tempo livre"""
    sys.path.insert(0, casa.cerebro()); import livre; P = livre.paginas(CX)
    U = [p['escolha'] for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []; n = U.count('rever')
    A = list(dict.fromkeys(p['aula'] for p in P if p.get('aula') and p.get('motivo') == P[-1].get('motivo')))
    f = [x for x in ('estudou ' + ', '.join(A[:2]) if A else '', 'reviu %d erro%s' % (n, 's' if n > 1 else '') if n else '', 'releu a conversa' if 'reler' in U else '', 'deixou uma pergunta' if 'perguntar' in U else '', 'deixou um pedido para o senhor' if 'pedir' in U else '', 'riscou um pedido' if 'riscar' in U else '', 'anotou o que o senhor respondeu' if 'anotar' in U else '') if x]
    diz = lambda: ' e '.join([', '.join(f[:-1]), f[-1]] if len(f) > 1 else f)
    if len(diz()) > 120 and A: f[0] = 'estudou %d aula%s' % (len(A), 's' if len(A) > 1 else '')   # a nuvem recusa a frase maior, e com ela o índice INTEIRO (26/12 22:59)
    while len(diz()) > 120: f.pop()
    return diz()


def _paginas(CX, poe, P):
    """manda ao app as páginas que mudaram: {id: [as páginas]}"""
    arq = os.path.join(CX, 'caderno-na-tela.json')
    try: ja = json.load(open(arq, encoding='utf-8'))
    except (OSError, ValueError): ja = {}
    for i, p in P.items():
        m = '%08x' % zlib.crc32(json.dumps(p, ensure_ascii=False, sort_keys=True).encode())
        if ja.get(i) != m: poe(PAGINAS + i, p); ja[i] = m; json.dump(ja, open(arq, 'w', encoding='utf-8'))


def conta_caderno(CX, poe):
    """as páginas das partes que mudaram, e depois o índice (assim o app nunca pede uma página que ainda não chegou). O que já foi fica anotado na caixa
    (caderno-na-tela.json): religar não reenvia o caderno inteiro."""
    C = caderno(CX); _paginas(CX, poe, {x['id']: x['paginas'] for x in C})
    meus = [x['id'] for x in C if x['id'][0] == 'b']; meus += [x['id'] for x in C if x['id'][0] == 'l'][-(1000 - len(meus)):]; cabem = set(meus + [x['id'] for x in C if x['id'][0] == 'p'][::-1][:1000 - len(meus)])   # cabem 1.000 partes: os livros sempre; quem dá o lugar são as provas mais velhas, e não o que ela escreveu (26/12)
    poe(CADERNO, {'fora': fora(CX), 'indice': [{k: x[k] for k in ('id', 'c', 't', 'd', 'n')} for x in C if x['id'] in cabem]})


def _regras(velho, novo):
    """o que o livro da aula nova ACRESCENTA ao de hoje → [{c: o capítulo, x} | {t: a regra, x: o que ela diz}] — é isso que o dono lê antes de aprovar"""
    ja = {l.strip() for l in (velho or '').split('\n')}; R = []
    for l in (x.strip() for x in novo.split('\n')):
        if not l or l in ja: continue
        c = re.match(r'=+\s*(?:CAP[ÍI]TULO[^—:-]*[—:-]\s*)?(.*?)\s*=+$', l) or re.match(r'([^a-zà-ÿ]{4,60})$', l); m = re.match(r'\d+\.\s*([^a-zà-ý.,]{4,})[.,]\s*(.*)', l)
        frase = lambda v: v[:1].upper() + v[1:].lower()
        if c: R.append({'c': frase(c.group(1))[:80], 'x': ''})
        elif m: R.append({'t': frase(m.group(1))[:80], 'x': m.group(2)[:1].upper() + m.group(2)[1:]})
        elif R: R[-1]['x'] = (R[-1]['x'] + '\n' + re.sub(r'^- ', '', l)).strip()   # a linha solta pertence à regra (ou ao capítulo) de cima
        else: R.append({'x': l})
    for r in R: r['x'] = r['x'] if len(r['x']) <= 3000 else r['x'][:2960] + ' … (o resto está no arquivo da aula)'   # nada é cortado calado
    return R[:60]


def _aula_lida(arquivo, materia, titulo):
    """o que a aula ensina, para ler → (a página da tela: {regras, prova: as perguntas que a aula de hoje da matéria não tem}, quantas perguntas a prova tem)"""
    import entrada
    novo = json.load(open(arquivo, encoding='utf-8')); A = entrada._aulas(materia); velho = json.load(open(A[-1], encoding='utf-8')) if A else {}
    Q = list(novo.get('prova') or []) + list(novo.get('paralela') or []); ja = {q['frase'] for k in ('prova', 'paralela') for q in velho.get(k) or []}
    R = _regras(velho.get('livro'), novo['livro'])
    if R and R[0].get('c', '').lower() == titulo.lower(): R[0] = {'x': R[0]['x']}   # o título já está em cima
    return {'regras': [r for r in R if len(r) > 1 or r['x']], 'prova': [fala(q['frase'])[1][:200] for q in Q if q['frase'] not in ja][:80]}, len(Q)


FOLHA = 800   # letras por página de LIVRO (a nuvem aceita 1.000): impressa, cabe mais do que a página escrita à mão (TETO)


def livro(arquivo):
    """O LIVRO QUE ELA LÊ, INTEIRO, em páginas de caderno (aprovado 30/12 08:27, e 08:46 "reaproveitar o esboço dos cadernos": work/esbocos/biblioteca-so-o-util) → [{faz: 'livro', h, livro:
    a página}]. Nada é cortado: a página enche (FOLHA) e o texto segue na seguinte, partindo no fim de uma linha ou de uma frase. É o texto do arquivo da aula, sem cópia."""
    P = ['']
    for l in filter(None, (x.strip() for x in json.load(open(arquivo, encoding='utf-8'))['livro'].split('\n'))):
        l = re.sub(r'^[#=]+\s*|\s*=+$', '', l)   # o título de uma parte fica como linha do texto
        while l:
            cabe = FOLHA - len(P[-1]) - bool(P[-1])
            if cabe < 120: P.append(''); continue   # sobrou pouco: o parágrafo começa na página seguinte
            k = len(l) if len(l) <= cabe else next((x for x in (l.rfind('. ', cabe // 2, cabe) + 1, l.rfind(' ', 0, cabe)) if x > 0), cabe)   # no fim de uma frase; sem ele, no fim de uma palavra
            P[-1] = (P[-1] + '\n' + l[:k]).strip(); l = l[k:].strip()
            if l: P.append('')
    return [{'faz': 'livro', 'h': '-', 'livro': x} for x in P if x]


def livros():
    """OS LIVROS DA ESTANTE → [(o id da parte do caderno, o título, a matéria, o arquivo)]: de cada matéria da escola, o que ela lê hoje — a aula mais nova (intelecto.maior.aula) e, nas da Bíblia, todas
    (a Elia lê todas: fonte/biblia._linhas)."""
    L = []
    for d in sorted(glob.glob(casa.escola('intelecto', 'base', '*'))):
        m = os.path.basename(d); A = sorted(glob.glob(os.path.join(d, '*.json')))
        for f in A if m.endswith('biblia') else A[-1:]:
            try: t = str(_uma_vez('aula', f, _da_base, os.path.getmtime).get('aula') or '')
            except (OSError, ValueError): continue
            L.append(('b-%04d%010d' % (len(L), zlib.crc32(('%s/%s' % (m, os.path.basename(f))).encode()) % 10 ** 10), t or nome_da_aula(f).replace('-', ' '), m, f))   # b = livro (l = o tempo livre dela, p = prova)
    return L


def material(CX):
    """O MATERIAL DE ESTUDO (22/12 00:41; a folha inteira, 24/12 17:12: work/esbocos/material-na-folha) → (o que a tela lista, as páginas: {id: [a aula]}).
    A lista = {aulas: [{id, t, m: a matéria, c: o caderno da biblioteca em que ela fica, estado: 'ler' (o rascunho dela, que o dono lê antes) | 'folha', de: 'stella' |
    'professor', n: as perguntas da prova}], frases: {cliente, dono: quantas conversas esperam, c: o caderno}, estantes}. O texto da aula vai à parte: o app só o busca quando ela é aberta."""
    sys.path[:0] = [casa.memoria(), casa.escola(), casa.cerebro()]; import ciclo, estudo; M, P = [], {}
    try: F = estudo.folha(ciclo._copia())
    except Exception: F = []
    def poe(id_, titulo, materia, arquivo, estado, de, diz=''):
        try: a, n = _aula_lida(arquivo, materia, titulo)
        except (OSError, ValueError, KeyError): return False
        if not a['regras']: return False   # não ensina nada que a escola já não tenha (a aula já entrou): não há o que ler, e a nuvem recusa a página vazia
        nome = diz_a_materia(materia, arquivo).split('\n')[0].strip()
        M.append({'id': id_, 't': titulo[:80], 'm': nome[:40], 'c': caderno_de(materia, arquivo), 'estado': estado, 'de': de, 'n': n}); P['aula-' + id_] = [dict(a, diz=diz)]; return True
    dela = set()
    for f in sorted(glob.glob(os.path.join(CX, 'aulas', '*.json')), key=os.path.getmtime, reverse=True):   # as que ela escreveu: o rascunho mais novo é o que vale (os de antes ele já refez)
        try: a = json.load(open(f, encoding='utf-8')); m = a['material']
        except (OSError, ValueError, KeyError): continue
        if not m: continue
        dela.add(m['arquivo'])
        if a.get('estado') != 'aprovada' and not any(x['estado'] == 'ler' for x in M): poe(a['id'], a['titulo'], m['materia'], m['arquivo'], 'ler', 'stella', _texto(' '.join(a.get('ensina') or [])))
    for x in F:
        n = x.get('novo') or {}
        if n.get('tipo') == 'aula': poe(x['id'], n.get('titulo') or x['pergunta'], n['materia'], n['arquivo'], 'folha', 'stella' if n['arquivo'] in dela else 'professor')
    C = [x.get('para') for x in F if (x.get('novo') or {}).get('tipo') == 'frase']; nc = C.count('cliente')
    return {'aulas': M, 'frases': {'cliente': nc, 'dono': len(C) - nc, 'c': CONVERSA}, 'estantes': estantes(M)}, P


def conta_material(CX, poe):
    """os textos das aulas que mudaram, e depois a lista (como o caderno: o app nunca pede uma página que ainda não chegou)"""
    lista, P = material(CX); _paginas(CX, poe, P); poe(MATERIAL, lista)


_CONTOU = globals().get('_CONTOU') or {}   # o que já foi à tela (o código recarregado não reconta o mesmo)


_CONTA = threading.Lock(); _OUTRA = threading.Event()   # uma conta por vez; quem chega durante ela pede outra volta, e não espera


def conta_tela(CX=None, log=print, poe=_poe):
    """conta à Central o que mudou (_conta_o_que_mudou), uma conta por vez → o que contou"""
    foi = []; _OUTRA.set()
    while _OUTRA.is_set() and _CONTA.acquire(blocking=False):
        try: _OUTRA.clear(); foi += _conta_o_que_mudou(CX, log, poe)
        finally: _CONTA.release()
    return foi


def _conta_o_que_mudou(CX, log, poe):
    """O QUE A CENTRAL MOSTRA E MUDA DEVAGAR — o boletim, o caderno, o material — contado quando o ARQUIVO de cada um mudou, e o caderno quando há página nova (sem relógio): quem chama é a
    ponte, a cada vez que acorda; o fim de um estudo (central/estuda.conta_o_fim); e o tempo livre, a cada página. → o que contou"""
    CX = CX or casa.pc_central(); m = lambda F: tuple((f, os.path.getmtime(f)) for f in sorted(F)); q = lambda *p: m(glob.glob(os.path.join(*p))); foi = []
    sys.path[:0] = [casa.memoria(), casa.cerebro()]; import livre
    try: import estudo; folha = os.path.getmtime(estudo._arq())
    except Exception: folha = 0
    feito = tuple((f, _hora(f)) for f in sorted(feitas()))
    for lugar, marca, conta in ((BOLETIM, (feito, m(f for d in materias() for f in glob.glob(os.path.join(d, '*')))), lambda: poe(BOLETIM, boletim())),
                                (CADERNO, (len(livre.paginas(CX)), feito), lambda: conta_caderno(CX, poe)), (MATERIAL, (q(CX, 'aulas', '*.json'), folha, len(glob.glob(casa.escola('intelecto', 'folha', '*', '*', '*.json')))), lambda: conta_material(CX, poe))):
        if _CONTOU.get(lugar) == marca: continue
        try: conta(); _CONTOU[lugar] = marca; foi.append(lugar)
        except Exception as x:   # não deu: tenta de novo quando a ponte acordar; o mesmo erro não se repete no registro
            if _CONTOU.get('erro ' + lugar) != str(x)[:120]: _CONTOU['erro ' + lugar] = str(x)[:120]; log('ao vivo: não consegui contar %s ao app (%s)' % (lugar, str(x)[:120]))
    return foi


def fecha(log=print, grava=_grava):
    """O QUE ELA FAZIA ACABOU, PAROU OU CAIU (dono 17/12 00:48 e 15:08): o plantão chama quando um estudo termina, de qualquer jeito
    (central/estuda._fecha e arruma) — se o último passo contado não foi o fim, conta o fim: a tela vai para o tempo livre."""
    try: v = json.load(open(_agora(), encoding='utf-8'))
    except (OSError, ValueError): return False
    if v.get('fase') == 'fim': return False
    try: grava(dict({k: x for k, x in v.items() if k in ('aula', 'faz', 'materia', 'cad', 'total', 'feitas', 'certas')}, fase='fim', em={'.sv': 'timestamp'})); return True
    except Exception as x: log('ao vivo: não consegui contar o fim ao app (%s)' % str(x)[:120]); return False


def da_frase(q, a=None, D=None):
    """de quem é a frase, a frase com as opções que ela tinha (D = o que ela respondeu) e — só no exercício — a pergunta da aula (a) → {f, de} | {f, p}"""
    de, t = fala(q.get('frase')); O = ''.join(' · %d) %s' % (i + 1, s) for i, (_, s) in enumerate(opcoes(q, a, D)[1])); p = pedido(a)
    return dict({'f': t[:TETO - len(O)] + O}, **({'de': de} if de else {'p': p} if p else {}))


def da_resposta(q, f, certo, a=None):
    """uma pergunta respondida, como a página do caderno a mostra — a da prova ao vivo (Aula) e a guardada (caderno) → {de | p, f, e, r, fez, g, c}. O que ela escolheu de uma lista vai pelo número da
    opção na página: é ela que o caderno marca com o círculo"""
    g = q.get('gabarito'); D = f if isinstance(f, dict) else {}; dela = 'fala' in D; c, O = opcoes(q, a, D); N = {v: str(i + 1) for i, (v, _) in enumerate(O)}
    if c and D and not dela: g, f = (dict(x, **{c: N.get(str(x.get(c)), x.get(c))}) for x in (g, D))
    corrige = _texto(q.get('o_que_olhar')) if dela and q.get('o_que_olhar') else do_gabarito(g, g)
    return {**da_frase(q, a, D), 'e': _texto(D.get('interpretacao') or (D.get('calculadora') and '%s = %s' % (D.get('conta') or D.get('contagem'), D['calculadora']))), 'r': _texto(D.get('fala')) if dela else do_gabarito(g, f), 'fez': fez(D), 'g': corrige[:1].upper() + corrige[1:], 'c': bool(certo)}


class Aula:
    """o que ela faz, contado ao vivo. Com perguntas (faz='aula' | 'prova' | …): pergunta(q) antes de perguntar · resposta(q, f, certo) depois
    de corrigir — o quadro escreve a pergunta de verdade (dono 17/12 16:34: na prova "o quadro não atualiza"); na AULA, errou = ela lê a
    correção. Sem perguntas (faz='treino'): passo(feitas) a cada passo. fim() no fim."""

    def __init__(self, materia, nome, total, log=print, grava=_grava, faz='aula', mais=None):   # mais = {aula: a aula da prova (o que ela pergunta, e as opções), nome, rodada, antes: [acertou? de cada pergunta na 1ª rodada]} (a prova da folha: entrada.prova_aula)
        faz = faz_de(materia, faz); self.faz = faz; self.e = {'aula': _texto(nome), 'faz': faz, 'materia': _texto(materia), 'cad': caderno_de(materia), 'total': int(total), 'feitas': 0, **{k: v for k, v in (mais or {}).items() if k in ('nome', 'rodada')}}; self.antes = (mais or {}).get('antes'); self.a = (mais or {}).get('aula')
        self.log = log; self.grava = grava; self.calou = False
        self.fila = queue.Queue(); threading.Thread(target=self._anda, daemon=True).start()

    def _anda(self):
        while True:
            v = self.fila.get()
            try:
                if v is not None: self.grava(v)
            except Exception as x:
                if not self.calou: self.calou = True; self.log('ao vivo: não consegui contar a aula ao app (%s) — a aula segue igual' % str(x)[:120])
            finally: self.fila.task_done()
            if v is None: return

    def _conta(self, fase, **mais):
        self.fila.put(dict(self.e, fase=fase, em={'.sv': 'timestamp'}, **mais))

    def pergunta(self, q): self.e['faz'] = self.faz; self.e.setdefault('certas', 0); self._conta('pergunta', **da_frase(q, self.a))

    def passo(self, feitas): self.e['feitas'] = int(feitas); self._conta('passo')

    def resposta(self, q, f, certo, s=None):
        self.e['feitas'] += 1; self.e['certas'] = self.e.get('certas', 0) + bool(certo)
        self.e['faz'] = 'correcao' if self.faz == 'aula' and not certo else self.faz   # na aula, errou: ela lê a correção (dono 16/12 22:26)
        if self.antes: self.e['antes'] = sum(map(bool, self.antes[:self.e['feitas']]))
        self._conta('resposta', **da_resposta(q, f, certo, self.a), **({'s': round(float(s), 2)} if s else {}))

    def fim(self):
        self._conta('fim'); self.fila.put(None)
        t = threading.Thread(target=self.fila.join, daemon=True); t.start(); t.join(8)   # espera o último recado sair, sem prender a aula


if __name__ == '__main__':   # python3 aula_ao_vivo.py boletim: mostra o boletim de agora
    if sys.argv[1:] == ['boletim']: print(boletim())
