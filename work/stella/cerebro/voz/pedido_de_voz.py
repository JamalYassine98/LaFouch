"""UM PEDIDO DE VOZ: vê o que ele traz, chama quem sabe fazer, e escreve o resultado. Se traz duas coisas, faz só a primeira da lista.

    python pedido_de_voz.py <pedido.json> <pasta de saída> → saída/resultado.json {setor, falas: [{arquivo, ok, problemas}], selo, estado, …}

O motor da voz chama roda() sem sair da memória. Os caminhos dentro de um pedido são os da pasta dele."""
import importlib, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lugares
if os.name == 'nt' and not os.environ.get('HF_HOME') and os.path.isdir(lugares.casa.PC_MODELOS): os.environ['HF_HOME'] = lugares.casa.PC_MODELOS        # os modelos já baixados no PC

PEDIDOS = (('ensina', 'o_que_o_dono_julgou'), ('aprende', 'o_que_o_dono_julgou'), ('medidas', 'voz_medidas'), ('natural', 'natural'), ('espelho', 'gente_de_verdade'), ('sotaque', 'gente_de_verdade'),
           ('prosodia', 'prosodia'), ('estudo', 'perfil'), ('troca', 'timbre'), ('desenho', 'timbre'), ('fala', 'estudio'), ('fonemas', 'fonemas'), ('ouve', 'o_que_se_ouve'))        # o que ele traz → quem sabe; nada disto: falas prontas, para o selo


def roda(pedido, saida):
    """→ o que quem fez devolveu, já escrito em resultado.json. Quem faz: pedido(o pedido, a pasta de saída, a pasta dele) → as falas, e o que mais tiver a dizer"""
    p = json.load(open(pedido, encoding='utf-8-sig')); base = os.path.dirname(os.path.abspath(pedido)); os.makedirs(saida, exist_ok=True); t = time.time()
    quem = next((q for k, q in PEDIDOS if p.get(k)), 'como_soou')
    r = {'setor': 'voz', 'selo': False, 'estado': 'TESTE', **importlib.import_module(quem).pedido(p, saida, base)}; r['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(r, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return r


def uma_a_uma(itens, arquivo, faz, nao_deu, corte=None):
    """cada item, um de cada vez → as falas do resultado. arquivo(item) = o nome dele; faz(item) → o que mais dizer dele, ou nada; o que der erro não derruba os outros"""
    falas = []
    for x in itens:
        try: f = {'arquivo': arquivo(x), 'ok': True, 'problemas': [], **(faz(x) or {})}
        except Exception as e: f = {'arquivo': arquivo(x), 'ok': False, 'problemas': ['%s: %s: %s' % (nao_deu, type(e).__name__, str(e)[:corte])]}
        falas.append(f)
    return falas


if __name__ == '__main__':
    r = roda(sys.argv[1], sys.argv[2])
    for f in r['falas']: print(('OK  ' if f['ok'] else 'FALHA ') + str(f['arquivo']), *['\n   - ' + x for x in f['problemas']])
    print(r['estado'])
