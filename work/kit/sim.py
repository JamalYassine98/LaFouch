"""UM simulador só (plano das ferramentas, parte 1 — aprovado pelo dono em 21/11/2026).
Todo teste, prova, comparação e esboço abre o navegador e o aparelho por aqui: o mesmo programa de navegador, as mesmas opções e os
mesmos nomes. Quem precisa de algo diferente diz no pedido (ex.: dpr=2, camera=True) — não escreve outro jeito de abrir.

    import sim
    b = sim.navegador(pw)
    c = sim.contexto(b, 390, 844, toque=True, lingua='es-PY', camera=True)
"""
import os
# o navegador de teste: o desta máquina de trabalho se existir; no PC do dono, o que o Playwright instalou (None = o dele)
EXE = os.environ.get('ARGUS_CHROMIUM') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
# câmera e microfone de mentira e som sem toque: não atrapalham quem não usa e evitam um segundo jeito de abrir para a consulta/rosto
ARGS = ['--no-sandbox', '--disable-dev-shm-usage', '--autoplay-policy=no-user-gesture-required', '--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream']

LETRAS = {'android': os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'argus', 'motor', 'letras', 'android.conf')}   # as letras que um Android tem (Roboto…)
def navegador(pw, letras=None):
    """letras = None (as do PC) ou 'android' (o navegador só enxerga as letras de um Android: telas de celular)."""
    b = pw.chromium.launch(executable_path=EXE, args=ARGS, env=dict(os.environ, FONTCONFIG_FILE=LETRAS[letras]) if letras else None)
    b._letras = letras; return b

def contexto(b, W=390, H=844, *, toque=False, celular=None, dpr=1, lingua=None, escuro=None, movimento=None, camera=False, lugar=None,
             csp_livre=True, sem_trabalhador=False, fuso=None):
    """W×H = tela; toque = dedo; celular = página de celular (padrão: igual a toque); dpr = pontos por pixel; lingua = 'pt-BR'/'es-PY';
    escuro = True/False/None (None = não diz); movimento = True (com animação) / False (reduzido) / None (não diz);
    camera = dá a permissão; lugar = (lat, lng) dá a permissão de localização; csp_livre = o teste pode rodar código na página;
    sem_trabalhador = bloqueia o service worker (app)."""
    k = dict(viewport={'width': W, 'height': H}, device_scale_factor=dpr, has_touch=bool(toque), is_mobile=bool(toque if celular is None else celular))
    if csp_livre: k['bypass_csp'] = True
    if lingua: k['locale'] = lingua
    if escuro is not None: k['color_scheme'] = 'dark' if escuro else 'light'
    if movimento is not None: k['reduced_motion'] = 'no-preference' if movimento else 'reduce'
    perm = (['camera'] if camera else []) + (['geolocation'] if lugar else [])
    if perm: k['permissions'] = perm
    if lugar: k['geolocation'] = {'latitude': lugar[0], 'longitude': lugar[1]}
    if sem_trabalhador: k['service_workers'] = 'block'
    if fuso: k['timezone_id'] = fuso   # o fuso horário do aparelho (ex.: America/Asuncion)
    return b.new_context(**k)
