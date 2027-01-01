"""O OLHO, PELA LINHA DE COMANDO: por aqui a sessão da cabeça, no PC, e os olhos dela usam o mesmo corpo que a conversa usa, o do celular do dono. Só o confere abre o navegador do PC.

    python3 work/stella/cerebro/maos/olho.py <OLHO> olha                 o que está na tela
    python3 work/stella/cerebro/maos/olho.py <OLHO> vai "<tela>"         vai até ela
    python3 work/stella/cerebro/maos/olho.py <OLHO> toca "<botão>"
    python3 work/stella/cerebro/maos/olho.py <OLHO> foto                 a foto do que o corpo vê: o endereço dela, para o balão
    python3 work/stella/cerebro/maos/olho.py <OLHO> ve_dono              a tela que o dono vê agora, e o que aconteceu nela desde a última vez
    python3 work/stella/cerebro/maos/olho.py <OLHO> assiste              espera a próxima coisa acontecer nela (até 30 s), e conta: mudou, piscou, pulou, travou, apagou
    python3 work/stella/cerebro/maos/olho.py <OLHO> confere "<tela>"     com o retrato aprovado: aponta cada diferença, e fica no defeito"""
import json, sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2])); import casa  # a casa da Stella: o endereço de tudo
import canal

GESTOS = {'olha': None, 'vai': 'tela', 'toca': 'texto', 'foto': None, 've_dono': None, 'assiste': None, 'confere': 'tela'}      # o alvo de cada um

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[1] not in GESTOS or (GESTOS[a[1]] and len(a) < 3): sys.exit(__doc__)
    r = canal.manda(a[0].upper(), {'faz': a[1], **({GESTOS[a[1]]: ' '.join(a[2:])} if GESTOS[a[1]] else {})})
    print(json.dumps(r, ensure_ascii=False, indent=1) if isinstance(r, (dict, list)) else r)
