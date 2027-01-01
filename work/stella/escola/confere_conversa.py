"""A CONFERÊNCIA DA CONVERSA: as frases, ditas pelo dono a um robô uma depois da outra, passam pela memória DE VERDADE. Mostra quem responde, a ficha que o Intelecto leu, o que se faria e a fala que
sairia. Só lê: nenhuma ferramenta que faz roda, nenhum uso se conta, e a conversa é só a desta lista.

    chega uma frase → lê a frase → ◇ achou uma fala? → roda a receita, se ela só lê → diz o que seria feito → mostra o caminho da frase → ◇ acabaram as frases?

É a página "CONFERE UMA CONVERSA" do circuito. Quem chama: medir.py le [robo=elia] [aula=rm-3-27] "frase" "frase"…
    "=="               começa outra conversa
    "robô: a fala"     a última fala do robô foi esta, e não a que saiu aqui
    "rm-3-27| a frase" a aula da Elia que está aberta na tela, só para esta frase"""
import re, time
import casa, intelecto, o_que_resolve, atendimento, conversa; from intelecto import leitura
from fonte.elia import a_aula_do_dia; from fonte import ferramentas


def le(frases, robo='argus', aula='', log=print):
    """a conferência inteira. aula = a da Elia, aberta na tela"""
    C = []; conversa.arquivo, conversa.todas = (lambda r: __file__ if r == robo else ''), (lambda r: C if r == robo else [])      # a conversa de verdade fica de fora
    guarda = lambda i, de, texto, degrau: C.append({'em': '%06d' % i, 'lugar': 'sala', 'de': de, 'texto': texto, 'caso': {'quem': 'dono', 'degrau': degrau}})
    for i, f in enumerate(frases):
        if f == '==': C.clear(); log('\n— outra conversa —'); continue
        if f.startswith('robô: '):
            if C and C[-1]['de'] == robo: C.pop()
            guarda(i, robo, f[6:], 'ninguém'); log('     (o robô tinha dito: %s)' % f[6:]); continue
        m = re.match(r'([a-z0-9]+-\d+-\d+)\|\s*(.*)', f); id_, f = m.groups() if m else (aula, f)
        fala = mostra(f, id_, o_caminho(f, robo, a_aula_do_dia.aula(id_, '', [x['texto'] for x in C if x['de'] == robo]) if id_ else None), log)
        degrau = 'Memória' if fala else 'ninguém'; guarda(i, 'dono', f, degrau); guarda(i, robo, fala or 'Já volto com a resposta, senhor.', degrau)


def o_caminho(f, robo, a):
    """a frase pela memória, como na conversa → {quem: os que respondem, ficha, leu: o caminho da leitura, por: quem resolve, nome: a ferramenta, fala, faria, segundos}. a = a aula aberta"""
    t = time.time(); quem, _ = leitura.pela_mesa(f, robo, casa.mesa('dono'), quem='dono', aula=a); ficha = leitura.lida(f, quem[0], quem='dono', aula=a); leu = intelecto.ultima()
    por, nome = o_que_resolve.decide(ficha, f); fala = (atendimento.pronta(quem[0], f, conta=False, quem='dono', aula=a if quem[0] in casa.SO_DO_DONO else None) or {}).get('resposta') or ''
    if not fala and ficha and ferramentas.so_le((ficha.get('resolve') or {}).get('passos')):
        fala, passos = a_receita_que_so_le(f, ficha); leu += ' | ' + passos; por = por if fala else 'sobe'
    return {'quem': quem, 'ficha': ficha, 'leu': leu, 'por': por, 'nome': nome, 'fala': fala, 'faria': o_que_faria(por, nome, fala, quem[0], a), 'segundos': time.time() - t}


def a_receita_que_so_le(f, ficha):
    """→ (a fala com o que a receita trouxe, os passos dela)"""
    import reserva_da_fala; K = []
    return (reserva_da_fala._segue_a_memoria(f, ficha, None, K, quem='ARGUS') or {}).get('texto') or '', ' | '.join(K)


def o_que_faria(por, nome, fala, robo, a):
    """a ferramenta que FAZ não roda aqui: só se diz qual é, e quem a faria"""
    if por != 'ferramenta' or fala or ferramentas.so_consulta(nome, robo, a): return ''
    return ('A SESSÃO FAZ, com %s' if ferramentas.da_sessao(nome) else 'FAZ JÁ: %s') % nome


def mostra(f, id_, c, log):
    """o caminho da frase, em três linhas → a fala"""
    log('\n"%s"%s → %s · %s · %s · %.1f s\n     %s\n     %s' % (f, ' [%s]' % id_ if id_ else '', ' e '.join(c['quem']).upper(), c['nome'] or c['por'] or 'sem marca', c['ficha']['assunto'] if c['ficha'] else 'nenhuma ficha',
        c['segundos'], c['leu'], c['faria'] or c['fala'] or 'SOBE à cabeça (%s)' % intelecto.ultima()[-160:]))
    return c['fala']
