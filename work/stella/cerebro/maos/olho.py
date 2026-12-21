# O APARELHO DO OLHO, DE QUALQUER LUGAR (pacote "juntar o Argus + os olhos vivos", dono 15/12 01:37). A sessão do Argus no PC e os olhos
# dela (o `claude -p` e os agentes dele, outro processo) têm o MESMO corpo que a conversa usa: cada olho, o aparelho dele (aparelho.py —
# o LaFouch Teste filmado ao vivo, o olho-cursor andando e tocando). Este comando deixa o gesto na pasta de pedidos; a ponte (o processo
# dos aparelhos) o faz e responde. Antes a sessão tinha o "ver e tocar" pela mesa (tools/mesa.py), que não existe mais desde 14/12.
#   python3 work/stella/cerebro/maos/olho.py <OLHO> olha
#   python3 work/stella/cerebro/maos/olho.py <OLHO> vai "<tela>"
#   python3 work/stella/cerebro/maos/olho.py <OLHO> toca "<botão>"
#   python3 work/stella/cerebro/maos/olho.py <OLHO> foto                (a foto do que o corpo vê: o caminho do .jpg, para o balão)
#   python3 work/stella/cerebro/maos/olho.py <OLHO> confere "<tela>"     (o olho aponta cada diferença e fica no defeito)
# UM CORPO SÓ (dono 21/12 18:41): olha, vai, toca e foto são do corpo no celular do dono (o vigia); só o confere abre o navegador do PC.
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
GESTOS = {'olha': None, 'vai': 'tela', 'toca': 'texto', 'foto': None, 'confere': 'tela'}


def manda(quem, gesto, prazo=240, pasta=None):
    """o gesto pela pasta → a resposta da ponte (ou a frase do que faltou)"""
    import aparelho
    pasta = pasta or aparelho.OLHOS_PEDIDOS; os.makedirs(pasta, exist_ok=True)
    if not aparelho.ponte_viva(pasta): return 'a ponte do PC não está atendendo agora (o plantão está desligado?): sem o aparelho'
    pid = '%s-%d' % (quem.lower(), int(time.time() * 1000)); arq = os.path.join(pasta, pid + '.json')
    tmp = arq + '.tmp'; json.dump({'quem': quem, 'gesto': gesto}, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, arq)
    r = os.path.join(pasta, pid + '.resposta.json'); t0 = time.time()
    while time.time() - t0 < prazo:
        if os.path.exists(r):
            try: x = json.load(open(r, encoding='utf-8'))['r']
            except (OSError, ValueError, KeyError): time.sleep(0.2); continue
            os.remove(r); return x
        time.sleep(0.3)
    return 'o aparelho de %s não respondeu a tempo' % quem


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[1] not in GESTOS or (GESTOS[a[1]] and len(a) < 3):
        sys.exit('uso: olho.py <OLHO> olha | vai "<tela>" | toca "<botão>" | foto | confere "<tela>"')
    g = {'faz': a[1]}
    if GESTOS[a[1]]: g[GESTOS[a[1]]] = ' '.join(a[2:])
    r = manda(a[0].upper(), g)
    print(json.dumps(r, ensure_ascii=False, indent=1) if isinstance(r, (dict, list)) else r)
