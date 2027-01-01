"""AS MÃOS: tocar um botão, ir a uma tela, tirar a foto, com o corpo de quem pede (maos/gestos), sem motor nenhum. O código acha o alvo: o nome de uma tela que o mapa conhece
(mapa_do_app), e os botões que estão na tela agora. O que a frase nomeia, na ordem em que foi dito: “aperta ajustes e depois atualização” são dois toques.

    REFAZ O QUE JÁ APRENDEU: os passos que a ficha guardou, um de cada vez, até o primeiro que não der (receita)
    O EXERCÍCIO DO BUG: uma cópia do app com um defeito escondido, e os olhos do Argus o procuram

Só com o carimbo do dono (quem = de quem são as mãos). Não achou nada: '', e quem decide é a conversa. É a página "A FONTE · fazer" do circuito."""
import os, re, time
import casa
import mapa_do_app

FOTO = {'foto', 'fotos', 'fotografa', 'fotografar', 'fotografe', 'fotografia', 'print', 'captura'}
LIGA = {'e', 'o', 'a', 'os', 'as', 'de', 'do', 'da', 'em', 'no', 'na', 'y', 'el', 'la', 'en'}      # sozinhas, não dizem qual é o botão
GESTOS = 4                       # quantos numa frase só
DEU = ('toquei', 'cheguei')


def maos(busca, robo, quem=None, passos=None):
    if not quem: return ''
    return _Receita(busca, robo, quem).refaz(passos) if passos else _o_que_a_frase_nomeia(busca, quem)


def _o_que_a_frase_nomeia(busca, quem):
    """os alvos, na ordem; e a foto, se ela a pede"""
    import gestos; resto, telas, fez, usadas = _palavras(busca), _telas(), [], []
    for _ in range(GESTOS):
        botao, usou = _acha_botao(resto, _na_tela(quem)); t = None if botao else _tela_da_frase(resto, telas)
        if not botao and not t: break
        usou = usou or _palavras(t['tela']); r = str(gestos.pede(quem, {'faz': 'toca', 'texto': botao} if botao else {'faz': 'vai', 'tela': t['tela']})); fez.append(r); usadas += usou
        if not r.startswith(DEU): break
        resto = _depois(resto, usou)
    if any(w in FOTO and w not in usadas for w in _palavras(busca)) and all(r.startswith(DEU) for r in fez):      # (um botão que se chama “foto” já gastou a palavra)
        r = gestos.pede(quem, {'faz': 'foto'}); marca = _guarda_a_foto(r) if isinstance(r, dict) and r.get('jpg') else None
        if marca: return marca + ' ' + '; '.join(fez + ['tirei a foto'])
        fez.append('não deu a foto: %s' % str(r.get('erro') if isinstance(r, dict) else r)[:120])
    return '; '.join(fez)


class _Receita:
    """REFAZ O QUE JÁ APRENDEU: qualquer gesto do corpo, uma consulta da lista, ou um programa que só lê. O alvo “<frase>” é o que a frase de agora nomeia. O que o corpo viu vai
    no balão; o que se leu é a resposta, inteiro"""
    def __init__(self, busca, robo, quem): self.busca, self.robo, self.quem, self.resto, self.leu, self.fotos = busca, robo, quem, _palavras(busca), [], []

    def refaz(self, passos):
        import gestos; conta, deu, feitos = gestos.executa(passos, self._um)
        if not deu: return 'não achei como fazer agora: ' + conta
        return ' '.join(self.fotos[:1] + ['\n'.join(self.leu) if self.leu else '; '.join(str(r) for _, r in feitos)])      # (a foto na frente: o corte do tamanho nunca a parte)

    def _um(self, g):
        """UM passo → o que aconteceu, em palavras: é por elas que gestos.executa sabe se deu"""
        import gestos
        if g.get('ferramenta') or g.get('programa'): return self._le(g)
        g, usou, nao_achei = self._alvo(dict(g))
        if nao_achei: return nao_achei
        r = gestos.pede(self.quem, g)
        if str(r).startswith('sem o meu corpo'): return 'não achei o meu corpo no celular agora'
        if not isinstance(r, dict):
            if usou and str(r).startswith(DEU): self.resto = _depois(self.resto, usou)
            return str(r)
        marca = _guarda_a_foto(r)
        if r.get('erro') or not (marca or r.get('textos')): return 'não deu: %s' % (r.get('erro') or 'nada voltou')
        if marca: self.fotos.append(marca)
        return 'vi a tela' if g.get('faz') in ('olha', 've_dono') else 'tirei a foto'

    def _le(self, g):
        """o que veio vai inteiro. Quem diz se o passo deu é quem o rodou, e não as palavras do que veio: uma decisão que fala em “recusado” não é um passo que falhou"""
        from . import ferramentas, programa
        if g.get('programa'): deu, t = programa.roda(g, self.busca)
        else: v = ferramentas.usa(g['ferramenta'], self.robo, self.busca); deu, t = v.como == ferramentas.ACHOU, v.o_que
        if not deu: return 'não achei como: %s' % t
        self.leu.append(t); return 'li %s' % (g.get('ferramenta') or os.path.basename(g['programa']))

    def _alvo(self, g):
        """→ (o gesto, com o alvo que a frase diz · as palavras que o disseram · por que não achou)"""
        if g.get('faz') == 'vai' and g.get('tela') == '<frase>':
            t = _tela_da_frase(self.resto, _telas())
            return (dict(g, tela=t['tela']), _palavras(t['tela']), '') if t else (g, None, 'não achei na frase qual tela')
        if g.get('faz') == 'toca' and g.get('texto') == '<frase>':
            botao, usou = _acha_botao(self.resto, _na_tela(self.quem))
            return (dict(g, texto=botao), usou, '') if botao else (g, None, 'não achei na tela o botão que a frase diz')
        return g, None, ''


# ── achar o alvo ──────────────────────────────────────────────────────────────────────────────

def _palavras(t):
    """como as mãos comparam a frase, o botão e a tela: sem acento e sem pontuação"""
    return re.findall(r'[a-z0-9]+', mapa_do_app._n(t))


def _telas(): return sorted(mapa_do_app.aprovadas().values(), key=lambda v: -len(mapa_do_app._n(v['tela'])))


def _na_tela(quem):
    import gestos; o = gestos.pede(quem, {'faz': 'olha'}); return o.get('textos', []) if isinstance(o, dict) else []


def _onde(W, pedaco): return next((i for i in range(len(W) - len(pedaco) + 1) if W[i:i + len(pedaco)] == pedaco), None)


def _depois(W, usou):
    """o que vem depois do que já foi feito: o gesto seguinte não relê o que já usou"""
    i = _onde(W, usou); return W if i is None else W[i + len(usou):]


def _acha_botao(W, botoes):
    """o botão cujas primeiras palavras aparecem seguidas na frase: o mais comprido; empate, o que foi dito primeiro → (o texto dele, as palavras usadas) ou (None, None). O número
    ao lado de um botão não é do nome dele (“Atualização 5.86.22”)"""
    melhor = (0, 0, None, None)
    for t in botoes:
        nome = [w for w in _palavras(t) if not re.search(r'\d', w)]
        for k in range(min(len(nome), 4), 0, -1):
            i = _onde(W, nome[:k]) if any(w not in LIGA and len(w) >= 3 for w in nome[:k]) else None
            if i is None: continue
            if (k, -i) > melhor[:2]: melhor = (k, -i, t, nome[:k])
            break
    return melhor[2:]


def _tela_da_frase(W, telas):
    """a tela que ela nomeia inteira: a que foi dita primeiro (“vai no início e clique em marketing” vai ao Início); empate, o nome mais comprido"""
    L = [(i, -len(n), k) for k, v in enumerate(telas) for n in [_palavras(v['tela'])] if n for i in [_onde(W, n)] if i is not None]
    return telas[min(L)[2]] if L else None


def _guarda_a_foto(r):
    """a foto que o corpo tirou → a marca com que a conversa a põe no balão (saida.arquivo); None = não veio foto"""
    import gestos; from resposta_da_cabeca import FOTOS
    n = 'corpo-%d.jpg' % int(time.time() * 1000); return 'ARQUIVO{fotos/%s}' % n if gestos.guarda_foto(r, os.path.join(FOTOS, n)) else None


# ── o exercício do bug ──────────────────────────────────────────────────────────────────────────────

def exercicio_do_bug(busca, robo, quem=None):
    """uns dois minutos, no navegador do PC (escola/exercicio)"""
    if not quem: return ''
    if casa.na_nuvem(): return 'não dá daqui: o exercício é no PC, e agora eu estou na nuvem'
    import exercicio; r = exercicio.faz(casa.pc_central('aprendizado')); return r[:1].lower() + r[1:]


def confere_tela(busca, robo, quem=None):
    """CONFERE UMA TELA: o app de hoje com o retrato, peça por peça, no navegador do PC; a primeira câmera do Argus a mostra, e fica parada no defeito. Uns 20 s. Tela sem retrato: '' """
    if not mapa_do_app.aprovados(busca): return ''
    import gestos; return gestos.pede(casa.OLHOS_TODOS[0], {'faz': 'confere', 'tela': busca})
