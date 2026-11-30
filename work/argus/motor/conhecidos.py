# ARGUS · DEFEITOS CONHECIDOS (decisão do dono 28/11 16:55: "gravar os ~60 defeitos que já existem como conhecidos — aviso; só
# defeito NOVO trava — consertar nas fases"). Cada retrato guarda em 'conhecidos' o que o toque e o medidor achavam no dia em que ela
# foi aprovada. A porta mostra esses como AVISO ("defeito conhecido"); qualquer outro achado continua FALHA. Consertou → some da
# lista sozinho na próxima gravação (nunca se acrescenta à mão).
import re
CONHECIDO = 'defeito conhecido (consertar nas fases): '
def chave(*partes):
    """O mesmo achado com outros números (px, contagens, valores) é o mesmo defeito."""
    return re.sub(r'\d[\d.,]*', '#', ' | '.join(str(p) for p in partes)).strip()
def tem(pl, tipo, *partes):
    return chave(*partes) in set((pl.get('conhecidos') or {}).get(tipo, []))
