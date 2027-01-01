"""A CONVERSA PELA ESCADA, só na nuvem, com o PC desligado (no PC, o que a memória não sabe sobe à cabeça):

    O GROQ RESPONDE → ◇ PEDIU UM FATO? o código procura, e ele responde com o que achou · ◇ ele tem certeza, e não costuma errar nisto? → A RESPOSTA
        1 EM 10 É CONFERIDA: o Claude confere depois, sem o dono esperar
    senão, ou se a pergunta é difícil → O CLAUDE DECIDE, pela rota de menor gasto: confere com os fatos, sem copiar, e sobe um degrau se não bastar

Sem o Claude, vale o que o Groq disse, mesmo sem certeza: ninguém fica mudo. São as páginas "O GROQ, E A RESPOSTA" e "E O CLAUDE" do circuito."""
import json, random, threading
from . import peso as pesos, rota
from .motores import CLAUDE, GRATIS
from .o_que_deu_certo import MINIMO, bastou, conferido, costuma_errar, groq_conferido, tipo_dificil, viveu
from .quem_paga import claude_pode
from .uma_pergunta import pensa

CONFERE, CONFERE_NOVO = 0.10, 0.30      # a amostra que o de cima confere; um motor do Claude ainda pouco conferido num tipo: mais (ele também erra com certeza)
SORTE = random.random
RASCUNHOS = ('\n\nRASCUNHOS DOS COLEGAS (podem estar ERRADOS — confira cada coisa com os fatos acima; não copie a opinião deles):\n%s\n'
             'Decida a resposta certa e responda no MESMO formato JSON pedido acima.')


def conversa(texto, aceita=None, prazo=None, compara=None, peso=None, imagens=(), direto=False):
    """→ o mesmo que uma_pergunta.pensa. aceita(resposta) = serve? · compara(uma, outra) = dizem o mesmo? · peso = o da pergunta · direto = é difícil: o Claude primeiro"""
    v = _Vez(texto, aceita, prazo, compara, peso or 'normal', imagens); caminho = []
    if direto:
        comeca, _ = rota.de_menor_gasto(texto, v.peso); r = v.o_claude_decide([], comeca)
        caminho = ['a escada decidiu antes: pergunta difícil (peso %s) → o Claude direto, começando no %s' % (v.peso, comeca), *r['caminho']]
        if r['resposta']: return dict(r, caminho=caminho)
        caminho.append('o Claude não pôde: o Groq tenta')
    g = v.pensa([], uso='conversa'); caminho += g['caminho']; certeza = bool(g['resposta']); disse = g['resposta'] or (g.get('ultima') or (None,))[0]; tipo = disse.get('tipo') if disse else None
    do_groq = {'resposta': disse, 'degrau': GRATIS, 'caminho': caminho, 'gasto': {'usd': 0.0, 'pedacos': 0}}
    if direto and certeza: return do_groq
    if v.peso in pesos.DIFICIL: bastou(tipo_dificil(v.peso), GRATIS, certeza)
    if certeza and isinstance(disse.get('consulta'), dict): caminho.append('%s pediu uma consulta (o Claude não paga por isso)' % GRATIS); return do_groq
    rascunhos = ['- %s: %s' % (GRATIS, _resumo(disse))] if disse else []
    if certeza and not (costuma_errar(tipo) and claude_pode()):
        if not imagens and SORTE() < CONFERE and claude_pode(): v.confere_depois(rascunhos, disse, CLAUDE, lambda certo: groq_conferido(tipo, certo))
        return do_groq
    caminho.append('o tipo "%s" é arriscado — o Claude confere' % tipo if certeza else ('sem certeza' if disse else '%s fora' % GRATIS) + ' — sobe para o Claude com os fatos' + (' e o rascunho' if disse else ''))
    comeca, C = rota.de_menor_gasto(v.com(rascunhos), v.peso, tipo)
    if comeca: caminho.append('rota: começa no %s (peso %s%s; esperado %s)' % (comeca, v.peso, ', tipo ' + tipo if tipo else '', ' · '.join('%s US$ %.4f' % (k, C[k]) for k in CLAUDE if k in C)))
    r = v.o_claude_decide(rascunhos, comeca, tipo); caminho += r['caminho']
    if r['resposta']: return dict(r, caminho=caminho)
    return dict(r, caminho=caminho, ultima=(disse, GRATIS) if disse else r['ultima'])


class _Vez:
    """uma pergunta da conversa, enquanto é respondida"""
    def __init__(self, texto, aceita, prazo, compara, peso, imagens): self.texto, self.aceita, self.prazo, self.compara, self.peso, self.imagens = texto, aceita, prazo, compara, peso, imagens

    def com(self, rascunhos): return self.texto + (RASCUNHOS % '\n'.join(rascunhos) if rascunhos else '')
    def pensa(self, rascunhos, foto=True, **quem): return pensa(self.com(rascunhos), self.imagens if foto else (), aceita=self.aceita, prazo=self.prazo, **quem)

    def o_claude_decide(self, rascunhos, comeca, tipo=None):
        """O CLAUDE DECIDE, do motor onde a rota começa para cima. Cada um recebe os fatos e o que os de baixo disseram, marcado como rascunho: confere, e não recomeça"""
        caminho, gasto, ultima, primeiro = [], {'usd': 0.0, 'pedacos': 0}, None, None
        for k, motor in list(enumerate(CLAUDE))[CLAUDE.index(comeca) if comeca in CLAUDE else 0:]:
            r = self.pensa(rascunhos, ordem=(motor,)); caminho += r['caminho']; gasto = {g: gasto[g] + r['gasto'][g] for g in gasto}
            disse = r['resposta'] or (r.get('ultima') or (None,))[0]
            if disse is not None: primeiro = primeiro or motor
            if r['resposta']:
                bastou(tipo, primeiro, primeiro == motor)
                if k + 1 < len(CLAUDE) and SORTE() < (CONFERE_NOVO if viveu(tipo, motor)[1][0] < MINIMO else CONFERE):
                    acima = CLAUDE[k + 1]; caminho.append('o %s confere esta resposta do %s em segundo plano (amostra)' % (acima, motor))
                    self.confere_depois([*rascunhos, '- %s (resolveu com certeza — confira): %s' % (motor, _resumo(disse))], disse, (acima,), lambda certo: conferido(tipo, motor, certo, acima))
                return dict(r, caminho=caminho, gasto=gasto)
            if disse is not None: ultima = (disse, motor); rascunhos = [*rascunhos, '- %s (sem certeza — o de cima confere): %s' % (motor, _resumo(disse))]
        if primeiro: bastou(tipo, primeiro, False)
        return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': gasto}

    def confere_depois(self, rascunhos, disse, quem, anota):
        """1 EM 10 É CONFERIDA pelo de cima, na linha dele: respondeu outra coisa? O placar aprende"""
        def confere():
            r = self.pensa(rascunhos, foto=False, ordem=quem)
            if r['resposta']: anota(self.compara(disse, r['resposta']) if self.compara else True)
        threading.Thread(target=confere, daemon=True).start()


def _resumo(disse):
    """o que sobe do que ele disse: só o que decide"""
    return json.dumps({k: disse[k] for k in ('resposta', 'certeza', 'tipo', 'acao', 'consulta') if k in disse}, ensure_ascii=False)[:400]


def quem_ensina(motor, qual, pensou=1):
    """A RESPOSTA TAMBÉM ENSINA, quando o Intelecto ficou em dúvida entre duas situações: a deste motor ensina? O Claude, sempre; o Groq, só quando diz o mesmo que o
    Intelecto tinha pensado: dois que não se combinaram. Não ensinou: a dúvida vai ao Estuda. qual = o número que ele respondeu (0 = nenhuma)"""
    return motor in CLAUDE or qual == pensou
