"""A CONVERSA JÁ ESTÁ ABERTA: perguntar ao Claude pelo plano da semana. Em cada motor fica um Claude Code sem janela, sempre aberto, que recebe uma pergunta atrás da
outra sem pagar a partida (~6 s) a cada fala. Depois de cada resposta a conversa é apagada: uma pergunta nunca vê a outra. Ocupada com outra pergunta, não abriu, ou caiu
com a pergunta na mão: o mesmo Claude Code, de uma vez só; o plano já está pago, e vem antes dos créditos. Ele pensa numa pasta vazia, e não lê o projeto; e sem chave nenhuma: nunca gasta os créditos."""
import json, os, queue, subprocess, threading, time
import quem_ouve
from . import foto, quem_paga
from .motores import Pula, segundos

PASTA = os.path.join(os.path.expanduser('~'), '.stella', 'pensa')
ABERTAS = {}                     # o motor → a conversa dele
_ABRE = threading.Lock()         # duas perguntas ao mesmo tempo nunca abrem duas do mesmo motor


class Aberta:
    """a conversa aberta de UM motor"""
    def __init__(self, motor): self.motor, self.vez, self.p, self.linhas = motor, threading.Lock(), None, None

    def abre(self):
        if self.p and self.p.poll() is None: return
        os.makedirs(PASTA, exist_ok=True)
        self.p = subprocess.Popen([quem_paga.claude_bin(), '-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose', '--model', self.motor, '--max-turns', '6',
                                   '--allowedTools', 'Read', '--include-partial-messages'],
                                  cwd=PASTA, env=quem_paga.sem_as_chaves(), text=True, bufsize=1, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.linhas = queue.Queue(); threading.Thread(target=_le, args=(self.p.stdout, self.linhas), daemon=True).start()

    def diz(self, texto, prazo, nome=None):
        """→ tudo o que ele escreveu até acabar a vez; None = a conversa caiu, e a próxima pergunta abre outra. nome = o balão mostra o que ele vai escrevendo. Calou-se até o prazo: ela
        também morre"""
        p, linhas = self.p, self.linhas
        try: p.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': texto}]}}) + '\n'); p.stdin.flush()
        except (OSError, ValueError): _mata(p); return None
        ate = None if prazo is None else time.time() + prazo; saida = []; mostra = _Mostra(nome)
        while True:
            try: l = linhas.get(timeout=None if ate is None else max(0.1, ate - time.time()))
            except queue.Empty: _mata(p); raise Pula('o plano não respondeu em %d s' % prazo)
            if l is None: _mata(p); return None
            if '"stream_event"' in l: mostra(l); continue
            saida.append(l)
            if '"type":"result"' in l.replace(' ', ''): return ''.join(saida)

    def esquece(self):
        try: self.diz('/clear', 15)
        except Pula: pass      # (morreu aqui: a próxima já nasce sem esta conversa)


def _mata(p):
    try: p.kill(); p.wait(5)
    except Exception: pass


def _le(escrito, linhas):
    try:
        for l in escrito: linhas.put(l)
    finally: linhas.put(None)      # (quem espera por ela nunca fica esperando para sempre)


class _Mostra:
    """O QUE ELE VAI ESCREVENDO APARECE NO BALÃO, de pedaço em pedaço. Quem ouve nunca derruba o pensamento"""
    def __init__(self, nome): self.nome, self.escrito, self.ja = nome if quem_ouve.quem() else None, '', ''
    def __call__(self, l):
        if not self.nome: return
        try:
            d = (json.loads(l).get('event') or {}).get('delta') or {}
            if d.get('type') == 'text_delta': self.escrito += d.get('text') or ''
            dito = quem_ouve.ja_escreveu(self.escrito)
            if dito and dito != self.ja: self.ja = dito; quem_ouve.conta(self.nome, dito)
        except Exception: pass


def deixa_aberta(motor):
    """abre a conversa deste motor, ou a acha aberta"""
    with _ABRE:
        if motor not in ABERTAS: ABERTAS[motor] = Aberta(motor)
        ABERTAS[motor].abre(); return ABERTAS[motor]


def pergunta(d, texto, imagens=(), prazo=None):
    """→ o que o Claude respondeu, no motor d. O plano cheio, ou qualquer falha dele: Pula, e o mesmo motor segue pelos créditos (uma_pergunta.pensa). O prazo é da pergunta, e não de cada tentativa"""
    os.makedirs(PASTA, exist_ok=True); motor, ate, fotos = d['nome'].lower(), segundos(prazo) and time.time() + segundos(prazo), []; resta = lambda: ate and max(5, ate - time.time())
    try:
        for f in imagens: fotos.append(foto.em_arquivo(f, PASTA))
        pedido = texto + ('\n\n(As fotos estão nestes arquivos — abra cada uma com a ferramenta Read antes de responder: %s)' % ', '.join(fotos) if fotos else '')
        saida, erro = _na_aberta(motor, pedido, resta(), d['nome']), ''
        if saida is None: saida, erro = _de_uma_vez(motor, pedido, fotos, resta())
    finally:
        for f in fotos:
            try: os.remove(f)
            except OSError: pass
    fim = _fim(saida); quem_paga.anota_plano(saida, fim)
    if fim.get('result') and not fim.get('is_error') and not erro: return fim['result']      # (respondeu: vale, mesmo que a semana tenha enchido com esta)
    raise Pula('o plano da semana está no limite' if quem_paga.plano_cheio() else 'o plano falhou (%s)' % str(fim.get('result') or erro or saida[-200:])[:120])


def _na_aberta(motor, pedido, tempo, nome):
    """na conversa que já está aberta → o que ele escreveu; None = ela não abriu, está com outra pergunta, ou caiu com esta"""
    try: c = deixa_aberta(motor)
    except OSError: return None
    if not c.vez.acquire(blocking=False): return None
    try:
        saida = c.diz(pedido, tempo, nome)
        if saida is not None: c.esquece()
        return saida
    finally: c.vez.release()


def _de_uma_vez(motor, pedido, fotos, tempo):
    """→ (o que ele escreveu, o erro dele, ou '')"""
    try: r = subprocess.run([quem_paga.claude_bin(), '-p', pedido, '--model', motor, '--output-format', 'stream-json', '--verbose', '--max-turns', str(2 + len(fotos)), *(['--allowedTools', 'Read'] if fotos else [])],
                            cwd=PASTA, env=quem_paga.sem_as_chaves(), capture_output=True, text=True, timeout=tempo, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: raise Pula('o plano não respondeu em %d s' % tempo)
    except OSError as e: raise Pula('o Claude Code não abriu (%s)' % e)
    return r.stdout, (r.stderr or r.stdout[-200:]) if r.returncode else ''


def _fim(saida):
    """a linha em que ele acabou"""
    fim = {}
    for l in saida.splitlines():
        try: x = json.loads(l)
        except ValueError: continue
        if isinstance(x, dict) and x.get('type') == 'result': fim = x
    return fim
