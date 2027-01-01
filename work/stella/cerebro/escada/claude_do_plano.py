"""A CONVERSA JÁ ESTÁ ABERTA: perguntar ao Claude pelo plano da semana. Em cada motor fica um Claude Code sem janela, sempre aberto, que recebe uma pergunta atrás da
outra sem pagar a partida (~6 s) a cada fala. Depois de cada resposta a conversa é apagada: uma pergunta nunca vê a outra. Ocupada com outra pergunta, ou não
abriu: o mesmo Claude Code, de uma vez só. Ele pensa numa pasta vazia, e não lê o projeto; e sem chave nenhuma: nunca gasta os créditos."""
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
        """→ tudo o que ele escreveu até acabar a vez. nome = o balão mostra o que ele vai escrevendo. Calou-se até o prazo, ou fechou: a conversa morre, e a próxima
        pergunta abre outra"""
        p, linhas = self.p, self.linhas; p.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': texto}]}}) + '\n'); p.stdin.flush()
        ate = None if prazo is None else time.time() + prazo; saida = []; mostra = _Mostra(nome)
        while True:
            try: l = linhas.get(timeout=None if ate is None else max(0.1, ate - time.time()))
            except queue.Empty: _mata(p); raise Pula('o plano não respondeu em %d s' % prazo)
            if l is None: _mata(p); raise Pula('a sessão quente do plano fechou')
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
    for l in escrito: linhas.put(l)
    linhas.put(None)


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
    """→ o que o Claude respondeu, no motor d. O plano cheio, ou qualquer falha dele: Pula, e o mesmo motor segue pelos créditos (uma_pergunta.pensa)"""
    os.makedirs(PASTA, exist_ok=True); motor, erro = d['nome'].lower(), ''; fotos = [foto.em_arquivo(f, PASTA, k) for k, f in enumerate(imagens)]
    pedido = texto + ('\n\n(As fotos estão nestes arquivos — abra cada uma com a ferramenta Read antes de responder: %s)' % ', '.join(fotos) if fotos else '')
    try:
        try: c = deixa_aberta(motor)
        except OSError: c = None
        if c and c.vez.acquire(blocking=False):
            try: saida = c.diz(pedido, segundos(prazo), d['nome']); c.esquece()
            finally: c.vez.release()
        else: saida, erro = _de_uma_vez(motor, pedido, fotos, prazo)
    finally:
        for f in fotos:
            try: os.remove(f)
            except OSError: pass
    fim = _fim(saida); quem_paga.anota_plano(saida, fim)
    if quem_paga.plano_cheio(): raise Pula('o plano da semana está no limite')
    if erro or fim.get('is_error') or not fim.get('result'): raise Pula('o plano falhou (%s)' % str(fim.get('result') or erro or saida[-200:])[:120])
    return fim['result']


def _de_uma_vez(motor, pedido, fotos, prazo):
    """→ (o que ele escreveu, o erro dele, ou '')"""
    try: r = subprocess.run([quem_paga.claude_bin(), '-p', pedido, '--model', motor, '--output-format', 'stream-json', '--verbose', '--max-turns', str(2 + len(fotos)), *(['--allowedTools', 'Read'] if fotos else [])],
                            cwd=PASTA, env=quem_paga.sem_as_chaves(), capture_output=True, text=True, timeout=segundos(prazo), stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: raise Pula('o plano não respondeu em %d s' % (prazo or 90))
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
