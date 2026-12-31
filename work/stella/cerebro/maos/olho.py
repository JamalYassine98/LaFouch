# O APARELHO DO OLHO, DE QUALQUER LUGAR (pacote "juntar o Argus + os olhos vivos", dono 15/12 01:37). A sessão do Argus no PC e os olhos
# dela (o `claude -p` e os agentes dele, outro processo) têm o MESMO corpo que a conversa usa: cada olho, o aparelho dele (aparelho.py —
# o LaFouch Teste filmado ao vivo, o olho-cursor andando e tocando). Este comando manda o gesto; a ponte (o processo
# dos aparelhos) o faz e responde — pelo CANAL dela, na mesma ligação (sem pasta nem relógio, 21/12). Antes a sessão tinha o "ver e tocar" pela mesa (tools/mesa.py), que não existe mais desde 14/12.
#   python3 work/stella/cerebro/maos/olho.py <OLHO> olha
#   python3 work/stella/cerebro/maos/olho.py <OLHO> vai "<tela>"
#   python3 work/stella/cerebro/maos/olho.py <OLHO> toca "<botão>"
#   python3 work/stella/cerebro/maos/olho.py <OLHO> foto                (a foto do que o corpo vê: o caminho do .jpg, para o balão)
#   python3 work/stella/cerebro/maos/olho.py <OLHO> ve_dono             (a tela que o DONO vê agora: o caminho do .jpg)
#   python3 work/stella/cerebro/maos/olho.py <OLHO> ve_video            (os últimos 20 s dela: os momentos em que piscou, travou ou apagou, com as fotos, e a última tela)
#   python3 work/stella/cerebro/maos/olho.py <OLHO> confere "<tela>"     (o olho aponta cada diferença e fica no defeito)
# UM CORPO SÓ (dono 21/12 18:41): tudo é do corpo no celular do dono (o vigia); só o confere abre o navegador do PC.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
GESTOS = {'olha': None, 'vai': 'tela', 'toca': 'texto', 'foto': None, 've_dono': None, 've_video': None, 'confere': 'tela'}


def manda(quem, gesto, pasta=None):
    """o gesto pelo CANAL da ponte → a resposta dela (ou a frase do que faltou). Espera na mesma ligação, sem olhar de tempo em tempo:
    a ponte sempre responde — o feito, o erro, ou que o corpo saiu (aparelho.na_mesa)."""
    import aparelho, socket
    try:
        with socket.socket(socket.AF_UNIX) as c:
            c.connect(aparelho.canal(pasta))
            c.sendall((json.dumps({'quem': quem, 'gesto': gesto}, ensure_ascii=False) + '\n').encode('utf-8'))
            l = c.makefile('r', encoding='utf-8').readline()
    except OSError: return 'a ponte do PC não está atendendo agora (o plantão está desligado?): sem o aparelho'
    try: return json.loads(l)['r']
    except (ValueError, KeyError): return 'a ponte fechou a ligação sem responder'


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[1] not in GESTOS or (GESTOS[a[1]] and len(a) < 3):
        sys.exit('uso: olho.py <OLHO> olha | vai "<tela>" | toca "<botão>" | foto | ve_dono | ve_video | confere "<tela>"')
    g = {'faz': a[1]}
    if GESTOS[a[1]]: g[GESTOS[a[1]]] = ' '.join(a[2:])
    r = manda(a[0].upper(), g)
    print(json.dumps(r, ensure_ascii=False, indent=1) if isinstance(r, (dict, list)) else r)
