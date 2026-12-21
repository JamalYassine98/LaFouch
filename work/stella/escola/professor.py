import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PROFESSOR LÊ A FOLHA (dono 18–19/12: "ele encher até certo ponto, e dali você faz" · "você prepara a escola, e espera a folha encher 100" ·
# o plano mestre: "quem atende é A MEMÓRIA… claude do plano da semana para ensinar a memória"). Desenho: work/esbocos/colheita-fila-de-entrada.
#   A FOLHA (memoria/estudo.folha) → A LIMPEZA (estudo.limpa) → O PROFESSOR (aqui: o Claude do plano da semana, pela escada — uso 'estudo
#   difícil' — lê TUDO DE UMA VEZ, seguindo as orientações do dono, e diz de cada linha se SERVE e ONDE entra: o que a bibliotecária precisa
#   de quem lê, estudo.leu) → A ESCOLA (escola/entrada.entrada: o ensaio, a prova do novo, a prova de tudo) → A MEMÓRIA.
# Aqui não se guarda nem se prova nada: só a LEITURA. Cada passo fica marcado na própria folha — parar no meio e continuar segue dali.
# Roda como programa ao lado do plantão (a prova da escola troca a memória pela de ensaio enquanto dura: dentro do plantão a conversa leria o
# ensaio). Quem liga: o plantão (central/plantao.estudo_da_folha), quando o dono toca nos Controles da Stella ou a folha enche.
import os, json
sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.escola(), casa.base()]
import estudo, bibliotecaria

LE = ('Você é o PROFESSOR da Stella, o cérebro de seis robôs de uma loja. Abaixo está A FOLHA: o que ela achou de novo e ainda NÃO entrou na '
      'memória. Leia TODAS as linhas e diga, de cada uma, se SERVE para entrar.\n\n%s'
      'COMO JULGAR:\n· não serve: o que é vago, errado, inventado, ou que não ensina nada a um robô que atende.\n'
      '· REGRA com "na memória, parecida": diga a relação com a parecida — "regra": 1 = diz o mesmo (não entra) · 2 = é outra ideia (entra '
      'separada) · 3 = a mesma ideia com um detalhe novo (escreva em "texto" UMA regra só, limpa, com as duas) · 4 = corrige ou contradiz '
      '(diga em "vale" qual fica: "nova" ou "velha"). REGRA sem parecida: 2.\n'
      '· FRASE e DÚVIDA RESPONDIDA: só "serve".\n· "errou na última prova": leve em conta — a linha já voltou da escola uma vez.\n\n'
      'A FOLHA:\n%s\n\nResponda SÓ com JSON: {"linhas": [{"id": "<o id da linha>", "serve": true ou false, "regra": 1 a 4, "texto": "", "vale": ""}]} '
      '— uma entrada por linha da folha, com o id igual.')


def orientacoes():
    """AS ORIENTAÇÕES DO DONO À ESCOLA (o material, a lógica, a pedagogia, a didática — dono 19/12): o lugar onde o professor as lê, na
    memória (stellaAprendizado/orientacoes: linhas {'em', 'texto'}). Quem as escreve é a Stella na conversa com o dono (ainda por ligar):
    até lá, vazio."""
    try:
        import guarda
        return [x['texto'] for x in guarda.le('stellaAprendizado', 'orientacoes', os.path.join(os.path.dirname(estudo._arq()), 'orientacoes.jsonl')) if isinstance(x, dict) and x.get('texto')]
    except Exception: return []


def mostra(item):
    """uma linha da folha como o professor a vê: o novo, de quem veio, onde se penduraria (bibliotecaria.lugar) e o que errou na última prova"""
    v = item['novo']; t = v.get('tipo'); L = bibliotecaria.lugar(item)
    o_novo = (v.get('texto') if t == 'regra' else
              'a pessoa diz: %s → o robô responde: %s' % (' | '.join((v.get('colhido') or {}).get('jeitos') or [])[:300], ' | '.join((v.get('colhido') or {}).get('respostas') or [])[:400]) if t == 'frase' else
              'a frase "%s" %s' % (v.get('jeito'), 'é da situação "%s"' % v['certa'] if v.get('certa') else 'não é de nenhuma destas: %s' % ', '.join(v.get('nao') or [])))
    s = '[%s] %s · área %s · veio de %s\n  o novo: %s' % (item['id'], {'regra': 'REGRA', 'frase': 'FRASE', 'gaveta': 'DÚVIDA RESPONDIDA'}.get(t, t), item.get('area'), v.get('de') or '?', o_novo)
    if (L.get('vizinha') or {}).get('texto'): s += '\n  na memória, parecida: "%s" (de %s)' % (L['vizinha']['texto'], L['vizinha'].get('de') or '?')
    if v.get('errou'): s += '\n  errou na última prova: %s' % '; '.join('%s — disse "%s"' % (e.get('caso'), (e.get('disse') or '')[:100]) for e in v['errou'])
    return s


def le(linhas, pensa=None, para=lambda: False):
    """o professor lê estas linhas da folha DE UMA VEZ e marca cada uma (estudo.leu) → (quantas servem, quantas não servem), ou None se ele
    não respondeu (o plano da semana cheio: a folha espera) ou se mandaram parar enquanto lia (nada é marcado). pensa = a prova troca."""
    import escada
    O = orientacoes()
    texto = LE % ('AS ORIENTAÇÕES DO DONO (valem acima de tudo):\n%s\n\n' % '\n'.join('· ' + o for o in O) if O else '', '\n'.join(mostra(x) for x in linhas))
    pen = pensa or (lambda t: escada.pensa(t, (), uso='estudo difícil', aceita=lambda j: isinstance(j.get('linhas'), list), prazo=escada.SEM_PRAZO))   # sem prazo (dono 21/12 20:14): demorou, a Central mostra e o dono pausa ou cancela
    r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
    if not j or para(): return None
    de = {str(x['id']): x for x in linhas}; serve, nao, guarda = [], [], {}
    for d in j.get('linhas') or []:
        x = de.get(str((d or {}).get('id')))
        if not x: continue
        if not d.get('serve'): nao.append(x['id']); continue
        serve.append(x['id'])
        if x['novo'].get('tipo') == 'regra' and d.get('regra') in (1, 2, 3, 4):
            guarda[x['id']] = {'regra': d['regra'], 'texto': str(d.get('texto') or '').strip()[:300], 'vale': d.get('vale')}
    return (estudo.leu(serve, True, guarda) if serve else 0), (estudo.leu(nao, False) if nao else 0)


def estuda(para=lambda: False, log=print, pensa=None):
    """O ESTUDO DA FOLHA, do começo ao fim → {'fim': como acabou, 'repetidas', 'servem', 'nao_servem', 'escola': o resumo da entrada}.
    para() = mandaram parar (o dono pausou ou cancelou): para entre um passo e o outro."""
    pode, motivo = estudo.aberto()
    if not pode: return {'fim': 'a folha espera: ' + motivo}
    r = {'repetidas': estudo.limpa(), 'servem': 0, 'nao_servem': 0}
    F = estudo.folha(lidas=False); log('a folha: %d linhas esperam a leitura do professor (%d repetidas saíram)' % (len(F), r['repetidas']))
    for i in range(0, len(F), estudo.CHEIA):
        if para(): return dict(r, fim='parou antes de ler tudo')
        n = le(F[i:i + estudo.CHEIA], pensa, para)
        if n is None: return dict(r, fim='parou enquanto o professor lia' if para() else 'o professor não respondeu: a folha espera')
        r['servem'] += n[0]; r['nao_servem'] += n[1]; log('o professor leu: %d servem, %d não servem' % n)
    if para(): return dict(r, fim='parou antes da prova')
    import entrada; r['escola'] = entrada.entrada(log=log)
    return dict(r, fim='pronto')


if __name__ == '__main__':   # quem roda é o plantão do PC (central/plantao.estudo_da_folha); para quando o estado deixa de ser 'estudando'
    sys.path.insert(0, casa.central()); import estuda as central
    print(json.dumps(estuda(para=lambda: central.folha(casa.pc_central()).get('estado') != 'estudando'), ensure_ascii=False, default=str), flush=True)
