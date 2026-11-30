# ARGUS · tempo (lentidão), parte do motor: quanto o app demora para abrir e para responder a cada toque, com a loja cheia
# (dia de evento). Conta do toque até a tela parar de mudar (nenhuma mudança por 150 ms). Limites escritos só aqui.
ABRIR_MS = 3000; TOQUE_MS = 500   # simulador de PC; no celular é mais lento, então o limite aqui é apertado de propósito
import dedo
# Abrir é medido de verdade (navegador + página), e depende da máquina: numa de 2 núcleos o app inteiro abre em 11–14 s (APP 29/11).
# Por isso, tela que passa do limite é medida também no MAIN, na mesma máquina e logo em seguida; só é lentidão do app se o commit
# conferido for mais de 15% mais lento que o main (ESBOCO 29/11). No próprio main (ou sem main para comparar) vale só o limite.
RELATIVO = 1.15; PORTA_MAIN = 8841
_MAIN = {}
def porta_main():
    """O main de agora montado numa cópia e servido uma vez por rodada; None se o commit conferido É o main."""
    if 'porta' not in _MAIN:
        import subprocess, esboco
        sh = lambda *a: subprocess.run(['git', '-C', esboco.R] + list(a), capture_output=True, text=True).stdout.strip()
        sh('fetch', '-q', 'origin', 'main'); m = sh('rev-parse', 'origin/main')
        _MAIN['porta'] = None if not m or m == sh('rev-parse', 'HEAD') else esboco.serve(esboco._monta('/tmp/argus_main_' + m[:12], m), PORTA_MAIN)
        _MAIN['commit'] = m[:9]
    return _MAIN['porta']
def abrir_main(pw, tela, navegador):
    """A mesma tela aberta no main, em ms. Se o main não chega lá (a tela mudou no commit conferido, ex.: o texto de um botão do
    caminho), mede até o último passo que ele alcança e soma 1 s por passo que faltou — a mesma conta do limite. None = sem main."""
    import time, planta
    if not porta_main(): return None
    p = list(tela['passos'])
    while True:
        t = time.time()
        try: b, pg = planta._abre_tela(pw, dict(tela, passos=p), 'escuro', porta_main(), navegador=navegador)
        except planta.NaoAbre as e:
            if not getattr(e, 'passo', 0): return None
            p = p[:e.passo - 1]; continue
        ms = (time.time() - t) * 1000; b.close()
        return ms + 1000 * (len(tela['passos']) - len(p))
def abrir_lento(ms, limite, ms_main):
    """(é falha?, texto). ms_main = a mesma tela aberta no main nesta máquina (None = sem comparação)."""
    if ms <= limite: return False, ''
    if ms_main is None: return True, 'abrir com a loja cheia levou %d ms' % ms
    if ms > ms_main * RELATIVO: return True, 'abrir com a loja cheia levou %d ms — %d%% mais lento que o main nesta máquina (%d ms)' % (ms, round((ms / ms_main - 1) * 100), ms_main)
    return False, 'abrir levou %d ms, o main nesta máquina %d ms (a máquina, não o app)' % (ms, ms_main)
SOZINHA_MS = 1000; SOZINHA_MAX = 10   # parada, a tela pode ter um resto de animação; mais que 10 mudanças em 1 s sem toque = laço
def muda_sozinha(m):
    """Mudanças da tela em 1 s, parada (ninguém tocando). Acima do limite, a tela nunca para: os tempos de toque não valem (não conferidos)."""
    return dedo.mao(m).ev("(ms)=>window.__argus.sozinha(ms)", SOZINHA_MS)
def toque_ms(m, i):
    """Do dedo encostar até a tela parar de mudar (motor/js/base.js: vigia/parou), em ms; -1 se o botão não existe. Mão = dedo.Mao ou página."""
    m = dedo.mao(m); r = m.ev(dedo.ALVO, i)
    if not r: return -1
    m.ev("()=>window.__argus.vigia()"); dedo.toca_xy(m, r['x'], r['y'], r.get('toque', True)); return m.ev("()=>window.__argus.parou()")
