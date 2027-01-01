# ARGUS · tempo (lentidão), parte do motor: quanto o app demora para abrir e para responder a cada toque, com a loja cheia
# (dia de evento; porta.cheia). Conta do toque até a tela parar de mudar (nenhuma mudança por 150 ms). Limites escritos só aqui.
ABRIR_MS = 3000; TOQUE_MS = 500   # simulador de PC; no celular é mais lento, então o limite aqui é apertado de propósito
import dedo
SOZINHA_MS = 1000; SOZINHA_MAX = 10   # parada, a tela pode ter um resto de animação; mais que 10 mudanças em 1 s sem toque = laço
SEM_FIM_MS = 15000   # não parou nesse tempo: não para
def muda_sozinha(m):
    """Mudanças da tela em 1 s, parada (ninguém tocando). Acima do limite, a tela nunca para: os tempos de toque não valem (não conferidos)."""
    return dedo.mao(m).ev("(ms)=>window.__argus.sozinha(ms)", SOZINHA_MS)
def toque_ms(m, i):
    """Do dedo encostar até a página parar de mudar (motor/js/base.js: vigia/parou), em ms (SEM_FIM_MS = não parou); -1 se o botão não existe.
    A animação não conta: é o tempo que o app leva para responder. Mão = dedo.Mao ou página, sem a visão: o filme pesa, e o tempo é o que se mede."""
    m = dedo.mao(m)
    return min(SEM_FIM_MS, m.ev("(ate)=>window.__argus.parou(ate)", SEM_FIM_MS)) if dedo.toque(m, i) else -1
