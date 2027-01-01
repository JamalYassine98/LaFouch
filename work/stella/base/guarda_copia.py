"""▤ A CÓPIA DESTE PC, e o que ainda espera a internet. A memória vale na nuvem; aqui fica uma cópia de cada caderno, que se lê na hora e responde quando a nuvem não responde.

    <o arquivo>               as linhas do caderno, uma embaixo da outra
    <o arquivo>.por-mandar    só quando há aqui coisa que a nuvem ainda não tem: o caderno COMO ELA O TINHA. O que mudou dele para a cópia é o que falta mandar
    <o arquivo>.horas         a hora de cada página na nuvem, e a conta do que estava nela: quem religa pergunta só as horas

    GRAVA   um rascunho ao lado → no disco → a vez deste programa → ◇ a cópia ainda é a que eu li? não: quem grava lê de novo · sim: troca de uma vez
    JUNTA   a internet voltou: o que eu mudei, em cima do que ela tem agora. Nenhuma linha some, e nenhuma dobra

A luz que cai no meio nunca deixa a cópia pela metade. Quem decide quando ler e quando gravar é a porta (guarda.py). É a página "CUIDA DA CÓPIA DESTE PC" do circuito."""
import contextlib, json, os, threading, time
import valores

PACIENCIA = 20                   # s: quanto espera outro programa soltar a cópia
FALTA = object()                 # não está lá (≠ está lá, e é nada)


# ── ler ───────────────────────────────────────────────────────────────────────────────────────

def le(arq):
    """as linhas da cópia. None = não há, ou está estragada: fica escrito no registro, a nuvem manda, e a próxima leitura a refaz"""
    try: return valores.linhas(open(arq, encoding='utf-8').read())
    except OSError: return None
    except ValueError as e:
        registra(arq, 'cérebro: a cópia %s desta máquina estava estragada (%s) — não uso; refaço da nuvem' % (os.path.basename(arq), type(e).__name__))
        return None


def _espera(arq): return arq + '.por-mandar'


def por_mandar(arq):
    """◇ ficou aqui alguma coisa que a nuvem ainda não tem?"""
    return os.path.exists(_espera(arq))


def da_nuvem(arq):
    """o caderno como a nuvem o tinha, da última vez que esta máquina a viu: a cópia; ou, se há o que mandar, o que ficou guardado com a marca"""
    return le(_espera(arq)) or [] if por_mandar(arq) else le(arq)


def marca(arq):
    """a marca da cópia: muda quando o arquivo muda"""
    try: st = os.stat(arq); return ('copia', st.st_mtime_ns, st.st_size, st.st_ino)
    except OSError: return ('copia', None)


# ── gravar ─────────────────────────────────────────────────────────────────────────────────────

def grava(arq, linhas, espera, leu):
    """as linhas viram a cópia, se ela ainda for a que quem grava leu (leu = a marca dela) → a marca nova; None = outro programa desta máquina gravou no meio: lê-se de novo. espera = a nuvem ainda não as tem: a cópia
    de antes, que é a dela, fica guardada com a marca, até subir"""
    os.makedirs(os.path.dirname(arq), exist_ok=True); rascunho = _rascunho(arq, b''.join(map(valores.linha, linhas)))
    with vez(arq):
        if marca(arq) != leu: os.remove(rascunho); return None
        if espera and not por_mandar(arq): troca(_rascunho(_espera(arq), open(arq, 'rb').read() if os.path.exists(arq) else b''), _espera(arq))
        if not espera and por_mandar(arq): os.remove(_espera(arq))
        troca(rascunho, arq); return marca(arq)


def _rascunho(arq, dados):
    """→ o arquivo ao lado, cada um com o seu. No disco ANTES de trocar: senão a máquina que cai no meio deixa um arquivo de zeros no lugar da cópia"""
    r = '%s.novo-%d-%d' % (arq, os.getpid(), threading.get_ident())
    with open(r, 'wb') as o: o.write(dados); o.flush(); os.fsync(o.fileno())
    return r


@contextlib.contextmanager
def vez(arq):
    """UM PROGRAMA DE CADA VEZ troca a cópia: a conversa, a escola e as vozes são programas à parte, no Ubuntu e no Windows, e gravam nos mesmos cadernos. A troca é um instante: a vez que passou da PACIENCIA é de um
    programa que caiu no meio"""
    f = arq + '.vez'; fim = time.time() + 2 * PACIENCIA
    while True:
        try: os.close(os.open(f, os.O_CREAT | os.O_EXCL)); break
        except (FileExistsError, PermissionError):      # (o Windows diz PermissionError de um arquivo que está saindo)
            if time.time() > fim: raise
            try: parada = time.time() - os.path.getmtime(f) > PACIENCIA
            except OSError: continue                    # acabou de sair
            if parada: _tira(f)
            else: time.sleep(0.02)
    try: yield
    finally: _tira(f)


def _tira(arq):
    try: os.remove(arq)
    except OSError: pass


def troca(rascunho, arq):
    """o rascunho entra no lugar da cópia, de uma vez. No Windows ninguém troca um arquivo que outro programa está lendo naquele instante: espera ele soltar; não soltou, o rascunho sai"""
    fim = time.time() + PACIENCIA
    while True:
        try: return os.replace(rascunho, arq)
        except PermissionError:
            if time.time() > fim: os.remove(rascunho); raise
            time.sleep(0.2)


# ── as horas das páginas ──────────────────────────────────────────────────────────────────────────

def anota_horas(arq, horas, contas):
    """a hora de cada página na nuvem, e a conta do que está nela: quem nasce depois não baixa o caderno inteiro outra vez"""
    try: json.dump({'horas': list(horas), 'contas': contas}, open(arq + '.horas', 'w'))
    except OSError: pass


def horas(arq):
    """as horas anotadas → {'horas', 'contas'}; None = não há, ou não se leem"""
    try: return json.load(open(arq + '.horas'))
    except (OSError, ValueError): return None


# ── juntar: o que eu mudei, em cima do que ela tem agora ────────────────────────────────────────────────

def junta(antes, meu, dela, nome=()):
    """TRÊS VIRAM UM: antes = como a nuvem tinha quando a internet caiu · meu = como ficou aqui · dela = como ela tem agora. Só um dos dois mexeu? Vale o dele. Os dois? Num caderno, e numa lista, coisa por coisa: a que um
    pôs, entra; a que um tirou, sai; numa ficha, campo por campo; e no mesmo campo vale o que foi feito aqui, que chega por último. nome = os campos que dizem que uma linha é a mesma, depois de mudada"""
    if meu == antes or meu == dela: return dela
    if dela == antes: return meu
    if meu is FALTA or dela is FALTA: return FALTA       # um mudou, e o outro tirou: o que foi tirado não volta
    lista = isinstance(meu, list) and isinstance(dela, list)
    if not lista and not (isinstance(meu, dict) and isinstance(dela, dict)): return meu
    A, M, D = (_pelo_nome(x if isinstance(x, list) else [], nome) for x in (antes, meu, dela)) if lista else (antes if isinstance(antes, dict) else {}, meu, dela)
    J = {k: junta(A.get(k, FALTA), M.get(k, FALTA), D.get(k, FALTA)) for k in [*D, *(k for k in M if k not in D)]}      # na ordem dela; o que eu pus, no fim
    J = {k: v for k, v in J.items() if v is not FALTA}; return list(J.values()) if lista else J


def _pelo_nome(L, nome):
    """as coisas de uma lista, cada uma pelo nome dela (os campos que o dizem; sem eles, é ela inteira), na ordem. Duas iguais são a 1ª e a 2ª"""
    R, vezes = {}, {}
    for x in L:
        n = tuple(json.dumps(x.get(c), sort_keys=True) for c in nome) if isinstance(x, dict) and any(x.get(c) is not None for c in nome) else json.dumps(x, sort_keys=True)
        vezes[n] = vezes.get(n, 0) + 1; R[n, vezes[n]] = x
    return R


# ── o registro ──────────────────────────────────────────────────────────────────────────────────

def registra(arq, texto):
    """escreve no registro do corpo onde a cópia está: <caixa>/<parte>/<arquivo> → <caixa>/sala/vigia.log. Falhar aqui nunca para quem chamou"""
    try:
        reg = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(arq))), 'sala', 'vigia.log'); os.makedirs(os.path.dirname(reg), exist_ok=True)
        open(reg, 'a', encoding='utf-8').write(time.strftime('%d/%m %H:%M:%S ') + texto + '\n')
    except Exception: pass
