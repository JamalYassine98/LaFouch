"""REAPRENDE O QUE MUDOU: o dono disse "mudou: …" → as lições daquele assunto saem de uso → o que era dele volta à folha, e ela estuda de novo. Só aquele assunto: o resto da memória
não é tocado. Quem ouve o aviso, e conta o que caiu, é ordens_do_dono.cumpre. É a página "estuda_mudou" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import time
import folha


def assuntos():
    """os nomes de assunto que ela tem: nas fichas, na folha e nas lições"""
    import cadernos, fichas
    return sorted({x['assunto'] for x in fichas.todas() + folha.le() + cadernos.le('licoes.jsonl') if isinstance(x, dict) and x.get('assunto')})


def mudou(assunto, nota=''):
    """nota = o que mudou, nas palavras dele → {'aposentadas': as lições que saíram de uso (guardadas), 'do_dono': as que ele ensinou (não caem sozinhas: ele decide), 'voltam': as linhas
    que ela vai estudar de novo}"""
    import cadernos
    a = folha.so_palavras(assunto); sai, dono, voltam = [], [], []
    def aposenta(L):
        sai.clear(); dono.clear()
        for l in L:
            if folha.so_palavras(l.get('assunto')) != a or l.get('estado') not in ('aprovada', 'provada', 'pendente'): continue
            if l.get('de') == 'dono': dono.append(l); continue
            l['estado_antes'], l['estado'] = l['estado'], 'aposentada'
            l['aposentada_em'], l['mudou'] = time.strftime('%Y-%m-%dT%H:%M:%S'), (nota or '')[:200]; sai.append(l)
        return L if sai else None
    def volta(F):
        dele = [x for x in F if folha.so_palavras(x.get('assunto')) == a]; voltam.clear()
        for x in dele:
            if nota: x['mudou'] = nota[:200]
            if x['estado'] in ('feito', 'dono', 'folha'): x['estado'], x['tentativas'], x['onde_parou'] = 'fila', 0, None; x.pop('novo', None); voltam.append(x)      # o que ela tinha achado era do assunto velho
        return F if voltam or nota and dele else None
    if a: cadernos.muda('licoes.jsonl', aposenta); folha.muda(volta)
    return {'aposentadas': sai, 'do_dono': dono, 'voltam': voltam}
