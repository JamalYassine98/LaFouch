#!/usr/bin/env python3
"""A porta da Mesa para as sessões (dono 05/12 20:56: chamar é MANUAL — o dono diz "vem").

  python3 tools/mesa.py chave <SESSÃO>         gera a chave da sessão (uma vez) e mostra a impressão digital
  python3 tools/mesa.py entra <SESSÃO> <chave> [roteiro.json | -]
        entra na mesa aberta: a NUVEM (mesaEntra) confere a chave, a mesa aberta e se o dono te marcou, e devolve o código
        da sala SÓ para ti; liga o TEU APARELHO na mesa (a tua câmera na Reunião, parte 2 aprovada 05/12 17:26) e segue a
        porta de sempre do laboratório (ao_vivo.py --sessao) com o MESMO crachá dele, sem o código passar pelo chat
  python3 tools/mesa.py escuta <SESSÃO> [segundos]   O SEGUNDO MONITOR (dono 06/12 22:16): rode EM SEGUNDO PLANO enquanto trabalha;
        ele termina — e te acorda — no instante em que o DONO escreve na mesa, mostrando SÓ as mensagens novas (guarda até onde
        você já leu). Não gasta tokens esperando. Ao acordar: responda NA MESA e rode o escuta de novo.
  python3 tools/mesa.py dormindo APP,NUVEM [segundos]   A CAMPAINHA: das chamadas, quem não respondeu em 45 s → "ACORDAR <SESSÃO>";
        quem está acordado as acorda pelo Cofre delas (fire do "Cofre da Mesa — <SESSÃO>" com a mensagem do dono)
  (interno) python3 tools/mesa.py aparelho <SESSÃO>   o aparelho da sessão, em segundo plano (o código vem por MESA_CODIGO)

A CHAVE nunca vai para o projeto, o chat, um arquivo ou um recado (o repositório é público): ela mora só no
"Cofre da Mesa — <SESSÃO>" da própria sessão (uma tarefa agendada que nunca toca antes de um ano).
Só a IMPRESSÃO DIGITAL (sha256) vai à NUVEM, por recado.
"""
import hashlib, json, os, secrets, subprocess, sys, time, urllib.error, urllib.request

SESSOES = ('APP', 'ESBOCO', 'NUVEM', 'SITE', 'PC')


def digital(chave):
    return hashlib.sha256(chave.encode()).hexdigest()


def sessao(nome):
    s = (nome or '').strip().upper()
    if s not in SESSOES:
        sys.exit('sessão desconhecida: use ' + ', '.join(SESSOES))
    return s


def chave(nome):
    s = sessao(nome)
    k = secrets.token_urlsafe(32)
    print(f'CHAVE de {s} (só para o teu Cofre; nunca no projeto, chat, arquivo ou recado):\n  {k}')
    print(f'IMPRESSÃO DIGITAL de {s} (esta sim vai à NUVEM por recado):\n  {digital(k)}')


FUNCOES = os.environ.get('MESA_FUNCOES', 'https://southamerica-east1-lafouch-teste.cloudfunctions.net')   # SÓ o projeto de teste
AO_VIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'stella', 'robos', 'argus', 'setor_app', 'ao_vivo.py')
MOTIVO = {'sem-mesa': 'não há mesa aberta para você (o dono não abriu ou não te marcou) — nada a fazer',
          'chave': 'a chave não confere (o Cofre é o desta sessão?)', 'bloqueado': 'muitas tentativas erradas — espere 10 min',
          'so-teste': 'isso só existe no projeto de teste', 'sessao': 'sessão fora da lista'}


def pede_codigo(s, k):
    """mesaEntra (NUVEM, ramo nuvem/f127): POST {sessao, chave} → 200 {ok, sessao, codigo, vence} · 4xx {motivo}"""
    r = urllib.request.Request(FUNCOES.rstrip('/') + '/mesaEntra', data=json.dumps({'sessao': s, 'chave': k}).encode(),
                               headers={'Content-Type': 'application/json'}, method='POST')
    try:
        d = json.loads(urllib.request.urlopen(r, timeout=20).read() or b'{}')
    except urllib.error.HTTPError as e:
        try: m = json.loads(e.read() or b'{}').get('motivo', '')
        except Exception: m = ''
        sys.exit('não entrou: ' + MOTIVO.get(m, 'erro %d' % e.code))
    except urllib.error.URLError:
        sys.exit('não entrou: a mesaEntra não respondeu (a NUVEM já publicou?)')
    c = str(d.get('codigo', ''))
    if not (d.get('ok') and len(c) == 6 and c.isdigit() and d.get('sessao') == s): sys.exit('não entrou: resposta estranha da NUVEM')
    return c


def entra(nome, k, resto=()):
    s = sessao(nome)
    if not k or len(k) < 20:
        sys.exit('falta a chave: ela está no teu "Cofre da Mesa — ' + s + '"')
    c = pede_codigo(s, k)
    print('mesa aberta: entrando como ' + s + ' (código só nesta máquina, não vai para o chat)')
    liga_aparelho(s, c)
    # a porta de sempre do laboratório (regra 1c): o mesmo ao_vivo.py, agora com o código que a NUVEM deu só a esta sessão
    sys.exit(subprocess.call([sys.executable, AO_VIVO, c, '--sessao', s] + list(resto)))


def _vivo(pid):
    try: os.kill(pid, 0); return True
    except (OSError, TypeError): return False


def _cmd(pid):
    try: return open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode(errors='ignore').strip()
    except OSError: return ''


def liga_aparelho(s, c, espera=90):
    """o aparelho da sessão (uma vez por sala): em segundo plano, guarda a porta e mostra a tela dela na Reunião. As ordens esperam a
    porta dele (um crachá só por sessão). Sem a porta — o aparelho caiu ou demorou — as ordens seguem sozinhas, como antes."""
    sys.path.insert(0, os.path.dirname(AO_VIVO)); import ao_vivo as A
    pidf = os.path.join(A.PORTAS, s + '.pid')
    try: pid = int(open(pidf).read())
    except (OSError, ValueError): pid = None
    if A.porta_guardada(c, s) and _vivo(pid): return print('o teu aparelho já está na mesa')
    # UM APARELHO SÓ POR SESSÃO (dono 06/12 22:21): o de uma mesa anterior ainda vivo prende o perfil do navegador — sai antes
    # (todos os 'mesa.py aparelho <SESSÃO>' vivos, não só o do arquivo .pid; cada um fecha o próprio navegador ao receber o aviso)
    import signal
    velhos = [int(d) for d in os.listdir('/proc') if d.isdigit() and int(d) != os.getpid() and _cmd(int(d)).endswith(' aparelho ' + s)]
    for v in velhos:
        try: os.kill(v, signal.SIGTERM)
        except OSError: pass
    for _ in range(30):
        if not any(_vivo(v) for v in velhos): break
        time.sleep(0.5)
    os.makedirs(A.PORTAS, mode=0o700, exist_ok=True)
    p = subprocess.Popen([sys.executable, os.path.abspath(__file__), 'aparelho', s], env=dict(os.environ, MESA_CODIGO=c),
                         stdout=open(os.path.join(A.PORTAS, s + '.log'), 'a'), stderr=subprocess.STDOUT, start_new_session=True)
    open(pidf, 'w').write(str(p.pid))
    for _ in range(espera * 2):   # espera a porta dele OU ele cair (o que vier primeiro)
        if A.porta_guardada(c, s): return print('o teu aparelho entrou na mesa (a tua câmera aparece na Reunião)')
        if p.poll() is not None: break
        time.sleep(0.5)
    print('o teu aparelho não entrou (veja %s); sigo sem câmera' % os.path.join(A.PORTAS, s + '.log'))


def aparelho(nome):
    s = sessao(nome); c = os.environ.get('MESA_CODIGO', '')
    if not (len(c) == 6 and c.isdigit()): sys.exit('aparelho: falta o código (MESA_CODIGO)')
    sys.path.insert(0, os.path.dirname(AO_VIVO)); import ao_vivo as A
    sys.path[:0] = [os.path.join(os.path.dirname(AO_VIVO), '..', 'maos'), os.path.join(os.path.dirname(AO_VIVO), '..', 'motor'),
                    os.path.join(os.path.dirname(AO_VIVO), '..', '..', '..', '..', 'kit')]
    import aparelho as AP, threading
    import signal; para = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: para.set())   # outro aparelho desta sessão vai abrir: este fecha o navegador direito e sai
    S = A.SalaNuvem(c, sessao=s); S.entra(guarda=True)
    log = lambda t: print(time.strftime('%d/%m %H:%M:%S ') + t, flush=True)
    AP.na_mesa(S, log, para, s)


NOMES = {'APP': ('app',), 'NUVEM': ('nuvem',), 'SITE': ('site',), 'PC': ('pc',), 'ESBOCO': ('esboco', 'esboço')}
OUTROS = {'ARGUS': ('argus',), 'STELLA': ('stella',), 'CLAUDE': ('claude',), 'SEMP': ('semp',), 'TITAN': ('titan',), 'ELIA': ('elia',),
          'LULINET': ('lulinet',), 'LAULINET': ('laulinet',), 'IDEIAS': ('ideias',), 'RETRATOS': ('retratos',)}   # os robôs da mesa e "Claude" (= a sessão que estava falando)
PREP = {'do', 'da', 'de', 'dos', 'das', 'o', 'a', 'os', 'as', 'ao', 'no', 'na', 'pro', 'pra', 'para', 'com', 'sem', 'que', 'e', 'um', 'uma'}
def chamados(texto):
    """quem o dono CHAMOU pelo nome (UM lugar só para as sessões e para o Argus — o vigia usa esta mesma regra):
    (1) os nomes que ABREM a frase ("App, …", "Nuvem e site: …", "Oi esboço …"); "todos"/"todo mundo" = todas as sessões;
    (2) sem nome no começo, o nome que FECHA a frase como vocativo ("Abre Ajustes, Argus", "…minhas mensagens claude?") — nunca uma
    menção ("o escritório do Argus", "e sim o Argus": depois de do/o/a/para… é falar DELE, não com ele)."""
    import re, unicodedata
    t = unicodedata.normalize('NFC', (texto or '').lower())
    dono = {x: k for k, v in list(NOMES.items()) + list(OUTROS.items()) for x in v}
    cab = re.split(r'[,:;\-–—!?.]', t, maxsplit=1)[0]; pal = re.findall(r'[a-zçáéíóúâêôãõ]+', cab)
    if {'todos', 'todas'} & set(pal) or ('todo' in pal and 'mundo' in pal): return set(NOMES)
    while pal and pal[0] in ('oi', 'ola', 'olá', 'ei', 'ok', 'certo', 'bom', 'dia', 'boa', 'noite', 'tarde'): pal = pal[1:]
    quem = set()
    for w in pal:   # os nomes que ABREM a frase; a 1ª palavra que não é nome encerra
        if w in dono: quem.add(dono[w])
        elif w != 'e' or not quem: break
    if quem: return quem
    tudo = re.findall(r'[a-zçáéíóúâêôãõ]+', t)
    if len(tudo) >= 2 and tudo[-1] in dono and tudo[-2] not in PREP: return {dono[tudo[-1]]}   # o vocativo do fim
    return set()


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
    for x in reversed(antes):   # o fio: a última mensagem do dono que chamou alguém
        if x.get('de') != 'dono': continue
        r = x.get('responde') or {}
        f = {str(r['sessao']).upper()} if isinstance(r, dict) and r.get('sessao') else chamados(x.get('texto', ''))
        if f and f != set(NOMES): return claude(f)
        if f: break   # "todos" desfaz o fio
    # sem fio: a última voz da mesa; mesa sem voz nenhuma = o Argus (a recepção da mesa, aprovada 06/12 22:34)
    return {(voz[-1].get('sessao') or '').upper()} if voz else {'ARGUS'}


def e_comigo(m, s, todas):
    """a mensagem do dono acorda esta sessão? (só quem ela chama — os outros não acordam nem gastam; leem tudo quando forem chamados)"""
    return s in para_quem(m, todas)


def dormindo(lista, segundos=45):
    """A CAMPAINHA (dono 06/12 22:17): das sessões chamadas, quais NÃO falaram na mesa depois da última mensagem do dono, esperando
    até `segundos` — essas estão dormindo ou fora da mesa: quem roda isto as acorda pelo Cofre delas (fire do "Cofre da Mesa —
    <SESSÃO>", com a mensagem do dono). Imprime "ACORDAR <SESSÃO>" para cada uma."""
    sys.path.insert(0, os.path.dirname(AO_VIVO)); import ao_vivo as A
    eu = next((x for x in SESSOES if os.path.exists(A._arq_porta(x))), None)
    c = json.load(open(A._arq_porta(eu)))['codigo']; S = A.SalaNuvem(c, sessao=eu); S.entra()
    quer = [sessao(x) for x in lista.split(',') if x]
    M = S.mensagens(); ult = max([m for m in M if m.get('de') == 'dono'] or [{'em': '', 'texto': ''}], key=lambda m: m['em'])
    fim = time.time() + float(segundos)
    while time.time() < fim:
        falou = {m.get('sessao') for m in S.mensagens() if m.get('de') != 'dono' and m.get('em', '') > ult['em']}
        if not [x for x in quer if x not in falou]: break
        time.sleep(3)
    for x in quer:
        if x not in falou: print('ACORDAR %s — a mensagem do dono: %s' % (x, ult.get('texto', '')))


def escuta(nome, segundos=1800):
    """O SEGUNDO MONITOR (dono 06/12 22:16: "imagina que você tem dois monitores… e não deveriam reler toda a conversa"): espera, sem
    gastar tokens, até o DONO escrever na mesa em que esta sessão está; aí mostra SÓ o que é novo desde a última leitura e termina."""
    s = sessao(nome); sys.path.insert(0, os.path.dirname(AO_VIVO)); import ao_vivo as A
    try: c = json.load(open(A._arq_porta(s)))['codigo']
    except Exception: sys.exit('escuta: você não está em nenhuma mesa (entre primeiro: mesa.py entra)')
    S = A.SalaNuvem(c, sessao=s); S.entra()
    marca = os.path.join(A.PORTAS, s + '.lido')
    try: visto = open(marca).read().strip()
    except OSError: visto = max([m.get('em', '') for m in S.mensagens()] or [''])   # 1ª vez: só o que vier daqui para frente
    fim, olhou = time.time() + float(segundos), 0
    while time.time() < fim:
        if time.time() - olhou > 20:   # a mesa ainda está aberta? (dono 06/12 23:02: a APP ficou presa ouvindo a mesa antiga)
            olhou = time.time(); d = S.sala() or {}
            if d.get('estado') != 'ligada': sys.exit('escuta: A MESA %s FECHOU — espere a campainha da nova (o Cofre) e entre nela' % c)
        try: M = [m for m in S.mensagens() if m.get('em', '') > visto]
        except SystemExit as e: sys.exit('escuta: a mesa fechou (%s)' % str(e)[:120])
        if any(m.get('de') == 'dono' and e_comigo(m, s, S.mensagens) for m in M):
            for m in M: print('%s %s: %s' % (m['em'][11:19], 'DONO' if m.get('de') == 'dono' else (m.get('sessao') or 'claude'), m.get('texto', '')))
            ch = sorted({x for m in M if m.get('de') == 'dono' for x in chamados(m.get('texto', ''))} & set(NOMES) - {s})
            if ch: print('CHAMADOS: %s  (dormindo? → python3 tools/mesa.py dormindo %s)' % (','.join(ch), ','.join(ch)))
            open(marca, 'w').write(max(m['em'] for m in M)); return
        time.sleep(3)
    print('escuta: nada do dono em %d s' % float(segundos))


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == 'chave':
        chave(a[1])
    elif len(a) in (3, 4) and a[0] == 'entra':
        entra(a[1], a[2], a[3:])
    elif len(a) in (2, 3) and a[0] == 'escuta':
        escuta(a[1], *(a[2:]))
    elif len(a) in (2, 3) and a[0] == 'dormindo':
        dormindo(a[1], *(a[2:]))
    elif len(a) == 2 and a[0] == 'aparelho':
        aparelho(a[1])
    else:
        print(__doc__)
        sys.exit(1)
