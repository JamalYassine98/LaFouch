"""ELA EXPLICA, E NÃO DECIDE: o programa já marcou o que mudou numa tela; o Intelecto olha de perto cada pedaço, o de hoje e o aprovado, e diz em palavras o que parece. Quem dá a nota é a medida (regra 18).

    olha_foto(a foto marcada, as diferenças) → número por número, o que parece · frase → a linha que vai na rodada

O que ele procura está no livro "o que procurar", na página da conferência. Sem os olhos nesta máquina, o conferidor confere igual, e a foto fica sem explicação. É a caixa deste nome, na página da conferência do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import time

PARECE = {'defeito': 'parece DEFEITO', 'ninguém nota': 'parece igual (ninguém nota)', 'não sei': 'não sabe'}


def olha_foto(foto, diferencas):
    """diferencas = as de relatorio.tela, na ordem dos números da foto: (a peça, o que mudou, …, a caixa dela, a tela de hoje, a aprovada, a largura da tela)
    → {'itens': [{'n', 'veredito': uma de PARECE, 'certeza': de 0 a 1, 'motivo'}], 'degrau': quem olhou, 'caminho', 'segundos'}"""
    import intelecto; t, L, porque = time.time(), [], []
    for n, (peca, mudou, _, _, onde, hoje, aprovada, largura) in enumerate(diferencas or [], 1):
        try: r = intelecto.olha({'hoje': hoje, 'aprovada': aprovada}, '%s: %s' % (peca, mudou), 'conferencia', onde=onde, tela=largura)
        except Exception as e: porque = ['os olhos do Intelecto: %s' % str(e)[:160]]; break      # desligado: nenhuma outra seria vista
        L.append({'n': n, 'veredito': r.get('resposta', 'não sei'), 'certeza': r.get('certeza', 0), 'motivo': r.get('vejo', '')})
    return {'itens': L, 'degrau': 'Intelecto', 'caminho': porque, 'segundos': round(time.time() - t, 1)}


def frase(x, degrau):
    """a linha que vai na rodada: "1: a Stella acha que parece igual (ninguém nota) (certeza 0,9 · Intelecto): iguais" """
    return '%s: a Stella acha que %s (certeza %s · %s): %s' % (x['n'], PARECE.get(x['veredito'], PARECE['não sei']), ('%.1f' % x['certeza']).replace('.', ','), degrau, x['motivo'])
