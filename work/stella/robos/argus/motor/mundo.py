# ARGUS · O MUNDO FIXO (Fase A1, aprovada pelo dono 02/12 00:59). UM lugar só para a regra do mundo em que o Argus confere —
# simulador (app e site) e Android emulado usam esta mesma regra. Os 3 erros da v642 nasceram de o mundo ter regras soltas em
# cada porta: (1) um dado da internet de fora entrou (a cotação de verdade, no Android), (2) a loja cheia de uma abertura vazou
# para a seguinte (o WebView do APK guardava tudo) e (3) a letra grande chegou DEPOIS de o app medir se o texto cabe (lfCabe).
#   · REDE: só a cópia que o Argus serve responde (localhost). Pedido para fora é cortado e anotado; RESPOSTA de fora = a rodada não vale.
#   · ABERTURA LIMPA: cada abertura começa num aparelho novo (nada guardado da origem do app) — conferido, não suposto.
#   · RELÓGIO E SORTEIO parados (js/relogio.js) e a base do Argus (js/base.js) entram antes da página — conferido.
#   · LETRA: o CSS chega já crescido de quem serve (como o Android, que aplica a letra na hora de desenhar, antes de qualquer medida);
#     o que o código do app escreve direto na peça cresce no mesmo instante (js/letra.js) — nunca depois de o app medir.
import re
from urllib.parse import urlsplit

DENTRO = ('localhost', '127.0.0.1')   # os únicos endereços do mundo: a cópia servida pelo Argus
# · LETRAS e FERRAMENTAS viajam com o Argus (03/12): as letras em letras/ (o navegador abre com elas pelo kit/sim.py) e o ffmpeg daqui
#   (o do sistema; se a máquina não tem — o PC do dono —, o do pacote imageio-ffmpeg, que o plantão instala). Nada da máquina muda o desenho.


def ffmpeg():
    """O ffmpeg do mundo fixo: o da máquina se houver, senão o que vem no pacote imageio-ffmpeg (sem precisar instalar no sistema)."""
    import shutil
    if shutil.which('ffmpeg'): return 'ffmpeg'
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return 'ffmpeg'


def dentro(url):
    """O endereço é do mundo do Argus? (a cópia servida aqui). data:, blob: e about: são da própria página."""
    u = urlsplit(url)
    if u.scheme in ('data', 'blob', 'about', 'chrome-extension'): return True
    return (u.hostname or '') in DENTRO


def bloqueio_android():
    """Os padrões que o Android emulado recusa (CDP Network.setBlockedURLs): tudo que tem ponto no nome — localhost não tem."""
    return ['*://*.*/*']


_COOKIE = re.compile(r"CapacitorCookies: Setting cookie .*? at: 'https?://([^/']+)")


def fora_no_registro(texto):
    """Os endereços DE FORA que responderam ao app, lidos do registro do Android (os pedidos nativos, CapacitorHttp, não passam
    pelo WebView: a resposta deixa o cookie no registro). Vazio = o mundo ficou fechado."""
    return sorted({h.split(':')[0] for h in _COOKIE.findall(texto)} - set(DENTRO))


# ── a letra no CSS (o mesmo cálculo de js/letra.js, feito em quem serve) ─────────────────────────────────────────────────────
_FS = re.compile(r'(font-size\s*:\s*)([^;}{]+)', re.I)
_PX = re.compile(r'^(-?[\d.]+)px$')


def _cresce(valor, f, na_peca=False):
    v = valor.strip(); imp = ''
    if v.lower().endswith('!important'): v, imp = v[:-10].strip(), ' !important'
    m = _PX.match(v)
    if m and na_peca: return 'calc(%s * var(--argus-letra))%s' % (v, imp)   # escrito na peça: quem lê recebe o valor escrito de volta (js/letra.js)
    if m: return '%spx%s' % (('%.2f' % (float(m.group(1)) * f)).rstrip('0').rstrip('.'), imp)
    if 'px' in v and re.match(r'^(calc|clamp|min|max)\(', v): return 'calc(%s * %s)%s' % (v, f, imp)
    return valor   # em, rem, %, palavras: crescem pela letra de base (:root) ou pelo pai — como no Android


def letra_css(texto, f, na_peca=False):
    """O CSS com cada tamanho de letra em px multiplicado pela letra do celular (1,1 · 1,2 …)."""
    if f == 1.0: return texto
    return _FS.sub(lambda m: m.group(1) + _cresce(m.group(2), f, na_peca), texto)


_STYLE = re.compile(r'(<style\b[^>]*>)(.*?)(</style>)', re.I | re.S)
_ATTR = re.compile(r'(\sstyle\s*=\s*")([^"]*)(")', re.I)


def letra_html(texto, f):
    """A página com a letra já crescida: os blocos <style>, os estilos escritos na peça (style="…") e a letra de base (:root, 16 px)."""
    if f == 1.0: return texto
    t = _STYLE.sub(lambda m: m.group(1) + letra_css(m.group(2), f) + m.group(3), texto)
    t = _ATTR.sub(lambda m: m.group(1) + letra_css(m.group(2), f, na_peca=True) + m.group(3), t)
    base = '<style data-argus-letra>:root{font-size:%spx;--argus-letra:%s}</style>' % (('%.2f' % (16 * f)).rstrip('0').rstrip('.'), f)
    k = t.lower().find('<head>')
    return t[:k + 6] + base + t[k + 6:] if k >= 0 else base + t


# ── a conferência: o mundo está mesmo fixo nesta abertura? ───────────────────────────────────────────────────────────────────
DO_ARGUS = {'sessionStorage:lf_ni'}   # o que o PRÓPRIO Argus põe antes da página (js/relogio.js: "não é instalação nova") — não é vazamento


def confere(pg, letra=1.0, fora=(), guardado=None):
    """Confere o mundo de UMA abertura (já aberta). Volta a lista do que quebrou (vazia = o mundo ficou fixo). Quem chama não segue
    conferindo num mundo quebrado: a rodada daquela tela não vale (nunca vira 'igual').
      fora      = endereços de fora que RESPONDERAM (simulador: page.on('response'); Android: fora_no_registro)
      guardado  = o que a origem do app já tinha antes de a loja entrar (deve ser nada: aparelho novo)"""
    q = []
    f = pg.evaluate("()=>[!!window.__argus,!!window.__argusRelogio,!!window.__argusSorte,window.__argusLetra||1]") if hasattr(pg, 'evaluate') else pg
    if not all(f[:3]): q.append('o mundo parado do Argus não entrou na página (base, relógio, sorteio = %s)' % f[:3])
    if abs(float(f[3]) - float(letra)) > 1e-6: q.append('a letra do celular não entrou antes do app (pedida %s, na página %s)' % (letra, f[3]))
    if fora: q.append('a página recebeu resposta da internet de fora (%s) — os números não são os da loja de teste' % ', '.join(sorted(set(fora))[:5]))
    guardado = [g for g in (guardado or []) if g not in DO_ARGUS]
    if guardado: q.append('a abertura não começou limpa: a origem do app já tinha %s (vazamento da abertura anterior)' % ', '.join(guardado[:6]))
    return q
