import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA DO LEITOR · a medida no gabarito (dono 12/12: medir antes de a colheita entrar na memória de verdade). O gabarito é a COLHEITA
# (work/esbocos/stella-estudo/colheita/juntado: cada situação com os seus jeitos de dizer). 20% dos jeitos de cada situação ficam GUARDADOS
# (o leitor nunca os vê); os outros 80% entram numa memória de MENTIRA (uma pasta à parte: nada vai à nuvem) pela entrada única
# (aprende.colhe); cada jeito guardado é perguntado ao robô da situação e conta: CERTO (a resposta veio da situação dele) · ERRADO (de outra)
# · NÃO RESPONDEU (a memória não soube: vai ao motor). Uso: python3 work/stella/cerebro/leitor/medir.py [pasta do juntado]
import os, json, glob, zlib, tempfile, collections
sys.path[:0] = [casa.memoria(), casa.escola()]
import aprende, guarda


def mede(pasta, guarda_pct=20, log=print):
    S = []
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('ao_dono') or x.get('categoria') == 'sem-etiqueta' or not x.get('respostas'): continue
            J = x.get('jeitos') or []
            fora = [j for j in J if zlib.crc32(j.encode()) % 100 < guarda_pct]
            if len(fora) == len(J): fora = fora[1:]
            S.append((x, [j for j in J if j not in fora], fora))
    aprende.PASTA = tempfile.mkdtemp(prefix='leitor_medir_'); guarda._VISTO.clear()
    aprende.colhe([{'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao'), 'categoria': x.get('categoria'),
                    'grupo': x.get('grupo'), 'colhido': {'jeitos': J, 'respostas': x['respostas']}} for x, J, _ in S])
    for f in os.listdir(aprende.PASTA):
        if f.endswith('.por-mandar'): os.remove(os.path.join(aprende.PASTA, f))   # a memória de mentira não tem nuvem: a cópia é tudo
    guarda._VISTO.clear()
    conta = collections.Counter(); por = collections.defaultdict(collections.Counter); erros = []
    for x, _, fora in S:
        nome = aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')})
        robo = 'argus' if x['oficio'] == casa.TODOS else x['oficio']
        for j in fora:
            r = aprende.pronta(robo, j.replace('{robo}', robo), conta=False)
            k = 'nao_respondeu' if not r or not r.get('resposta') else 'certo' if r['licao'].get('assunto') == nome else 'errado'
            conta[k] += 1; por[(x.get('categoria'), x.get('lingua'))][k] += 1
            if k == 'errado' and len(erros) < 15: erros.append((j, nome, r['licao'].get('assunto')))
    n = sum(conta.values()) or 1
    log('O LEITOR NO GABARITO: %d jeitos guardados · CERTO %.1f%% · ERRADO %.1f%% · NÃO RESPONDEU %.1f%%' % (n, 100 * conta['certo'] / n, 100 * conta['errado'] / n, 100 * conta['nao_respondeu'] / n))
    for (cat, lg), c in sorted(por.items(), key=lambda kv: -sum(kv[1].values()))[:14]:
        t = sum(c.values()); log('  %-28s %s  %5d  certo %4.0f%%  errado %4.0f%%  não %4.0f%%' % (cat, lg, t, 100 * c['certo'] / t, 100 * c['errado'] / t, 100 * c['nao_respondeu'] / t))
    log('ERRADOS (amostra): ' + ' | '.join('"%s" → %s (era %s)' % (j, a, b) for j, b, a in erros[:8]))
    return conta


if __name__ == '__main__':
    mede(sys.argv[1] if len(sys.argv) > 1 else os.path.join(casa.raiz(), 'work/esbocos/stella-estudo/colheita/juntado'))
