# ARGUS · DEFEITOS CONHECIDOS (decisão do dono 28/11 16:55: "gravar os ~60 defeitos que já existem como conhecidos — aviso; só
# defeito NOVO trava — consertar nas fases"). Cada retrato guarda em 'conhecidos' o que o toque e o medidor achavam no dia em que ela
# foi aprovada. A porta mostra esses como AVISO ("defeito conhecido"); qualquer outro achado continua FALHA. Consertou → some da
# lista sozinho na próxima gravação (nunca se acrescenta à mão).
import re
CONHECIDO = 'defeito conhecido (consertar nas fases): '
def chave(*partes):
    """O mesmo achado com outros números (px, contagens, valores) é o mesmo defeito."""
    return re.sub(r'\d[\d.,]*', '#', ' | '.join(str(p) for p in partes)).strip()
_BOTAO = re.compile(r'^botão "(.*?)" \| (.*)$', re.S)
def _igual(atual, gravado):
    """O mesmo achado. O nome do botão é guardado CORTADO (40 letras); as gravações até 28/11 cortavam antes de tirar os números, as
    de agora tiram os números e depois cortam (toques.ROTULO) — o mesmo botão, então, é o nome gravado como começo do nome de agora."""
    if atual == gravado: return True
    a, g = _BOTAO.match(atual), _BOTAO.match(gravado)
    return bool(a and g and a.group(2) == g.group(2) and a.group(1).startswith(g.group(1).rstrip()))
def tem(pl, tipo, *partes):
    c = chave(*partes); return any(_igual(c, g) for g in (pl.get('conhecidos') or {}).get(tipo, []))
