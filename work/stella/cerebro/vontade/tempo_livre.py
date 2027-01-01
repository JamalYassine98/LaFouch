"""♡ A VIDA DELA, o tempo livre: ela escolhe o que fazer, faz de verdade, escreve no caderno, e escolhe de novo, até querer descansar. Sem sorteio, sem frase pronta, e sem limite de vezes.

    ALGO ACONTECEU (acabou um estudo, ou o dia virou: sem relógio; quem chama é o ciclo) → ◇ ela está livre? → ELA PENSA E ESCOLHE (intelecto.quer) → FAZ → ▤ o caderno → de novo
    o senhor falou, ou um estudo começou? para entre um passo e o outro: ele vem sempre primeiro
    A CERCA é a lista (PODE): tudo ali só lê, não gasta o plano, não fala com cliente, e não entra na memória nem na escola

São as quatro páginas "A VIDA DELA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import itertools, json, os, threading, time
import personalidade
from . import com_o_senhor, diario, estudar, lembrar, o_dia


# ── A CERCA: O QUE ELA PODE, e o que tem na mão em cada coisa → (o nome na página, o material), ou None: agora não há ────────────────────────

def _do_que_viveu(P): return 'vivido: ' + diario.quando(), ''        # sempre pode: o material é o que aconteceu


def _duvida(P):
    """uma pergunta por vez, com a última conversa e o que ela acabou de escrever"""
    if any(p.get('escolha') == 'perguntar' and not p.get('resposta') for p in P[-12:]): return None
    c = _a_ultima_conversa(); e = '\n'.join('- ' + p['tinta'] for p in P[-3:] if p.get('tinta'))
    return ('pergunta: ' + diario.quando(), 'A ÚLTIMA CONVERSA:\n%s%s' % (c, '\n\nO QUE VOCÊ ESCREVEU NO CADERNO:\n' + e if e else '')) if c or e else None


def _a_ultima_conversa():
    """da fala mais nova para trás, até encher a leitura, com quem disse cada uma de verdade: o que um motor, ou uma frase pronta, disse no lugar dela, não é dela"""
    import conversa; L, n = [], 0
    for x in reversed([x for x in conversa._todas(casa.STELLA) if x.get('texto')]):
        c = x.get('caso') or {}; quem = 'dono' if x.get('de') == 'dono' else 'uma frase pronta, no seu lugar' if c.get('licao') else 'você' if c.get('degrau') in (None, 'Memória', 'Ferramenta', 'Vontade') else 'o motor, no seu lugar'
        f = '%s: %s' % (quem, ' '.join(x['texto'].split())[:500]); n += len(f)
        if n > estudar.LIVRO: break
        L.append(f)
    return '\n'.join(reversed(L))


def _pedido(P):
    """PEDIR o que ainda não tem, um por vez. Quem decide se faz é o senhor"""
    if diario.aberto(P): return None
    J = [p['tinta'] + (' (ele respondeu: %s)' % p['resposta'] if p.get('resposta') not in (None, diario.SEGUIU) else '') for p in P if p.get('escolha') == 'pedir' and p.get('tinta')]
    return 'pedido: ' + diario.quando(), 'O QUE VOCÊ JÁ PODE FAZER SOZINHA: %s\nO QUE JÁ PEDIU ANTES:\n%s' % ('; '.join(d for k, (d, _) in PODE.items() if k != 'pedir'), '\n'.join('- ' + t for t in J[-10:]) or 'nada ainda')


def _riscado(P):
    """RISCAR: vontade também passa"""
    p = diario.aberto(P); return p and ('riscou o ' + p['sobre'], 'O QUE VOCÊ TINHA PEDIDO: ' + p['tinta'])


PODE = {'rever': ('olhar de novo uma pergunta que errei na prova e entender o que confundi', estudar.erro),
        'estudar': ('abrir uma aula, ler o que ela ensina e refazer perguntas dela', estudar.aulas),
        'escrever': ('escrever no meu diário', _do_que_viveu),
        'falar': ('dizer mais alguma coisa ao senhor', _do_que_viveu),
        'perguntar': ('escrever uma pergunta para o senhor', _duvida),
        'pedir': ('pedir ao senhor uma coisa que eu gostaria de ter, de aprender ou de fazer e ainda não posso', _pedido),
        'riscar': ('riscar do caderno o que pedi ao senhor, porque não quero mais', _riscado),
        'esperar': ('guardar o que eu quero mostrar, contar, saber ou fazer com o senhor e ainda não aconteceu, e esperar até ele falar comigo', _do_que_viveu),
        'descansar': ('descansar, até acontecer algo', None)}
QUIS = ('escrever', 'falar', 'perguntar', 'pedir', 'riscar')      # as páginas em que o assunto é o que ela quis
AO_SENHOR = ('falar', 'perguntar', 'pedir')      # as que são para ele: levam o recado


# ── ALGO ACONTECEU ────────────────────────────────────────────────────────────────────────────

def aconteceu(CX):
    """→ a marca do que mudou no mundo dela: [o último estudo que acabou, o dia]; ou None: não é o PC dela"""
    if not os.path.isdir(CX): return None
    import estuda; e = estuda.folha(CX); return [e.get('em') if e.get('estado') == 'parado' and e.get('resumo') else None, time.strftime('%Y-%m-%d')]


def _o_que_aconteceu(CX, m, antes, P):
    """em palavras. A conversa com o senhor também é da vida dela: vai junto do motivo, e sozinha não abre um tempo livre"""
    import estuda; T = []
    if m[0] and (not antes or m[0] != antes[0]):
        try: c = json.loads(estuda.folha(CX)['resumo']).get('conta')
        except (KeyError, ValueError): c = None
        if c: T.append('Acabou um estudo: %s.' % c[:700])
    if not antes or m[1] != antes[1]: T.append('Começou um dia novo.')
    if T and P and P[-1]['escolha'] == 'escrever': T.append('Conversei com o senhor, e guardei: "%s"' % P[-1]['tinta'])
    if T: T += ['Anotei o que ele me respondeu: "%s"' % p['tinta'] for p in reversed(list(itertools.takewhile(lambda p: p['escolha'] in ('anotar', 'escrever'), reversed(P)))) if p['escolha'] == 'anotar']
    return '\n'.join(T)


def _a_conversa_acabou(entendeu, respondeu):
    """a conversa que acabou está respondida, e o que ela fez nela está feito: sem isso ela respondia outra vez"""
    import conversa; u = (conversa.casos(casa.STELLA) or [{}])[-1]; fez = u.get('resultado') if str(u.get('resposta'))[:200] == respondeu[:200] else ''
    return 'Conversei com o senhor. %s%s Eu já respondi a ele: "%s". Isso está respondido, e agora a vez de falar é dele.' % (entendeu, ' Eu fiz, e está pronto: %s.' % fez if fez else '', respondeu)


# ── ELA É LIVRE ──────────────────────────────────────────────────────────────────────────────

_VIVE = threading.Lock()        # uma vida por vez: a de antes acaba o passo em que está, vê que o senhor falou, e para
PAROU = 'parou: o senhor falou, ou um estudo começou'


def vive(CX=None, log=print, conversa=None):
    """→ o que fez, em uma linha; ou None: nada novo. conversa = (o que ela entendeu, o que respondeu): o senhor acabou de falar com ela"""
    import dono; CX = CX or casa.pc_central(); falou = dono.ultima(CX)[0]
    with _VIVE:
        P = diario.paginas(CX); antes = P[-1].get('motivo') if P else None; m = antes if conversa else aconteceu(CX)
        if not conversa and (not m or antes == m): return None      # o PC só religou: nada mudou no mundo dela
        from intelecto import modelo
        if not modelo.vivo(prazo=2): raise RuntimeError('o tempo livre espera o Intelecto ligar')
        com_o_senhor.ouviu(CX, log); T = Tempo(CX, log, m, conversa, falou); T.motivo = _a_conversa_acabou(*conversa) if conversa else _o_que_aconteceu(CX, m, antes, T.P)
        return T.vive() if T.motivo else None


class Tempo:
    """um tempo livre: do que aconteceu até querer descansar"""

    def __init__(self, CX, log, marca, conversa, falou):
        self.CX, self.log, self.marca, self.conversa, self.falou = CX, log, marca, conversa, falou      # falou = a hora da última fala do senhor quando ela ficou livre
        self.P, self.feito = diario.paginas(CX), []                                     # o caderno · o que ela fez neste tempo livre
        self.ficha = personalidade.para_falar(casa.STELLA)
        self.tinha = [g for g in diario.esperam(self.P) if diario.hora(g) <= falou] if conversa else []      # o que ela guardou esteve com ela nesta conversa: ela o relê antes de querer de novo
        for g in self.tinha: diario.marca(CX, g, resposta=diario.SEGUIU)

    def um_estudo(self): import estuda; return estuda.folha(self.CX).get('estado') == 'estudando' or bool(estuda._RODANDO)

    def livre(self):
        """◇ ELA ESTÁ LIVRE? o senhor calado, e nenhum estudo"""
        import dono; return dono.ultima(self.CX)[0] == self.falou and not self.um_estudo()

    def vive(self):
        fim = None
        while not fim:
            if not self.livre(): fim = PAROU; break
            q, da = self.pensa_e_escolhe(); e = q['escolha']
            if not self.feito: self.gostou(q)
            p = {'em': diario.quando(), 'motivo': self.marca, 'escolha': e, 'importa': q.get('importa'), 'quero': q.get('quero'), 'porque': q.get('porque')}
            if da:
                if not self.livre(): fim = PAROU; break
                t = time.time(); fez = self.faz(e, q, da, p)
                if fez is None: fim = PAROU; break
                p.update(fez, s=round(time.time() - t, 1))
            if not (self.conversa and e == 'descansar'): diario.escreve(self.CX, p, self.log)      # descansar depois de uma conversa não é página
            self.P.append(p); self.feito.append(p); com_o_senhor.chama(self.CX, self.P, self.log)
            self.log('o tempo livre: ela quis %s — "%s" (%s) · foi lembrar de: "%s" e veio: %s%s' % (e, p['quero'], p['porque'], q.get('lembrar'), ' · '.join(x[:90] for x in q.get('lembrou') or ()) or 'nada', ' · escreveu: "%s"' % p['tinta'] if p.get('tinta') else ''))
            fim = {'descansar': 'descansou', 'esperar': 'espera o senhor'}.get(e)
        return 'o tempo livre: %s · %s' % (', '.join(['respondi a ele'] * bool(self.conversa) + [p['escolha'] for p in self.feito]) or 'nada', fim)

    def pensa_e_escolhe(self):
        """ELA PENSA, E DIZ O QUE QUER, E POR QUÊ → (o que quis, o material do que escolheu). A aula que escolheu na conversa já está escolhida"""
        da = {k: f and not self.agora_nao(k) and f(self.P) or None for k, (_, f) in PODE.items()}; pode = {k: PODE[k][0] for k in PODE if da[k] or k == 'descansar'}; A = da['estudar'] or {}
        if A: pode['estudar'] += estudar.diz(A)
        ja = estudar.ABRE.pop('q', None); import intelecto
        q = ja if ja and ja.get('aula') in A else intelecto.quer(self.ficha, self.motivo, '\n'.join('- %s: está feito' % x for x in (['respondi a ele'] if self.conversa else []) + [t for _, t in diario.ficou(self.feito)][-30:]), pode, tuple(A), self.ainda_quer(),
                                                                 vivi='\n'.join('- ' + x for x in o_dia.vivi(self.CX)), busca=lembrar.busca)
        if q.get('escolha') not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(q)[:120])
        return q, da[q['escolha']]

    def agora_nao(self, k):
        """o que acabou de pedir só se risca noutro tempo livre · disse uma coisa ao senhor (responder também é falar), e ele ainda não falou: espera · o que perguntou na resposta está perguntado"""
        return (k == 'riscar' and diario.aberto(self.P) in self.feito or k == 'falar' and (bool(self.conversa) or any(p['escolha'] == 'falar' and diario.hora(p) > self.falou for p in self.P[-30:]))
                or k == 'perguntar' and self.conversa and '?' in self.conversa[1])

    def ainda_quer(self):
        """o desejo que fica: ela o lê antes de cada escolha"""
        a = diario.aberto(self.P); L = ['"%s" (pedi ao senhor em %s/%s, e ele %s)' % (a['tinta'], a['em'][8:10], a['em'][5:7], 'respondeu: ainda não' if a.get('resposta') else 'ainda não respondeu')] if a else []
        return '\n'.join(L + ['"%s" (tinha guardado, e estava comigo nesta conversa)' % g['tinta'] for g in ([] if self.feito else self.tinha)] + ['"%s" (guardei para quando o senhor falar comigo)' % g['tinta'] for g in diario.esperam(self.P)])

    def gostou(self, q):
        """DO QUE ELA GOSTOU, OU NÃO, no que acabou de viver: vai ao diário uma vez, com as palavras dela"""
        import bibliotecaria; g = ' '.join(str(q.get('gostei') or '').split())
        if not g or g.strip(' ."').lower() == 'nada' or bibliotecaria.perto([x['tinta'] for x in self.P if x.get('sobre') == 'gosto'], g, 1, .9): return
        x = {'em': diario.quando(), 'motivo': self.marca, 'escolha': 'escrever', 'sobre': 'gosto', 'tinta': g if g[-1] in '.!?' else g + '.'}; diario.escreve(self.CX, x, self.log); self.P.append(x); self.log('o gosto dela: "%s"' % g)

    def faz(self, e, q, da, p):
        """FAZ DE VERDADE, e escreve o que ficou → o que vai na página; None: parou no meio"""
        if e == 'esperar': return {'sobre': da[0], 'lapis': q.get('porque'), 'tinta': q.get('quero')}      # as palavras já são dela
        if e == 'estudar':
            t = q.get('aula') if q.get('aula') in da else max(da, key=lambda k: da[k]['erros']); nova = da[t].get('nova')      # não disse qual: a que ela mais errou
            r = estudar.estuda(t, da[t], self.um_estudo if nova else lambda: not self.livre(), self.log)      # a prova de uma aula nova vai até o fim, mesmo que ele fale com ela
            return r and {**r[0], **self.escreve('estudar: abri a aula "%s", li e %s %d perguntas' % (t, 'fiz a prova, de' if nova else 'refiz', r[0]['total']), r[1])}
        L = q.get('lembrou') if e in QUIS else ()
        return {'sobre': da[0], **self.escreve(PODE[e][0], ('O QUE VOCÊ QUIS: %s\nPOR QUÊ: %s\n\n' % (p['quero'], p['porque']) if e in QUIS else '') + (da[1] or 'O QUE ACONTECEU: ' + self.motivo) + ('\n\nO QUE ISTO FAZ VOCÊ LEMBRAR:\n' + '\n'.join('- ' + x for x in L) if L else ''), e in AO_SENHOR)}

    def escreve(self, fez, material, recado=False):
        import intelecto; c = intelecto.caderno(self.ficha, fez, material, recado)
        return {'lapis': c.get('lapis'), 'tinta': c.get('tinta'), **({'recado': diario.inteira(c.get('recado')) or c.get('tinta')} if recado else {})}
