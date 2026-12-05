import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o Argus PEDE À STELLA (dono 05/12 14:33: "um cérebro só"). O cérebro é dela (work/stella/cerebro/escada.py); aqui mora só
# o que é do Argus: o OFÍCIO dele (conferir telas do app) e o que conta como resposta certa. O programa mede tudo (regra 18); a
# Stella só OLHA o que o programa já achou suspeito e diz, em palavras, o que parece ser. Nunca dá nem tira o selo.
import os
sys.path.insert(0, casa.cerebro()); import escada

PERGUNTA = ('Você confere um app de loja. A 1ª imagem é a tela de HOJE e a 2ª o RETRATO APROVADO pelo dono. O programa mediu esta '
            'diferença: "%s". Responda SÓ com JSON: {"veredito": "defeito" | "igual" | "nao_sei", "certeza": 0 a 1, "motivo": '
            'uma frase em português simples, sem termos técnicos}. "igual" = a diferença não se vê ou não muda nada para quem usa.')


def olha(diferenca, foto_hoje, foto_retrato, ate=escada.GRATIS):
    """A Stella olha UM suspeito do Argus. Volta {'veredito', 'certeza', 'motivo', 'degrau', 'caminho'}. Padrão: só os degraus
    grátis (regra 23); ate=None sobe até o Opus (só com o dono autorizando o gasto)."""
    minimo = escada.cfg()['certeza_minima']
    def serve(r):
        try: return r.get('veredito') in ('defeito', 'igual') and float(r.get('certeza') or 0) >= minimo
        except (TypeError, ValueError): return False
    p = escada.pensa(PERGUNTA % diferenca, [foto_hoje, foto_retrato], aceita=serve, ate=ate)
    r = p['resposta']
    if not r: return {'veredito': 'nao_sei', 'certeza': 0, 'motivo': 'nenhum degrau resolveu — fica para o dono olhar', 'degrau': None, 'caminho': p['caminho']}
    return {'veredito': r['veredito'], 'certeza': float(r['certeza']), 'motivo': r.get('motivo', ''), 'degrau': p['degrau'], 'caminho': p['caminho']}
