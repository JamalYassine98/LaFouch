import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O PROFESSOR LEU OS 275 "ESTRANHO" DA FILA DO ESTUDA (TRACO, 19/12; dono: "Pode começar"): lidos um a um na cópia
# aprendizado/copias/estudo-antes-ler-os-estranhos-2026-12-19.jsonl. 262 são alarme falso do conferidor (pede_stella.sem_fonte: a fonte que
# ele não conhece — memoria, foto, onde_estou, status, casos — e a paráfrase verdadeira da mensagem/conversa/ficha/tela/consulta, que
# palavra igual não mede) → saem da fila como 'recusada' (ficam guardados: apagados, o estudo.lista os criaria de novo dos casos).
# 13 FICAM (causa, número ou capacidade que não estava em fonte nenhuma).   python3 le_estranhos.py [ver|faz]
sys.path.insert(0, casa.memoria()); import estudo, collections
FICAM = {'argus-214286432', 'argus-214109567', 'argus-459883036', 'argus-254614671', 'argus-213853675', 'argus-213853676', 'argus-194715694',
         'argus-213913008', 'argus-213913007', 'argus-395884779', 'argus-396460393', 'argus-396496451', 'argus-396496449'}
do_caso = lambda x: x.get('estado') == 'fila' and ':estranho' in str(x.get('de'))
F = estudo.le(); E = [x for x in F if do_caso(x)]
print('a fila: %d itens · estranho na fila: %d · ficam: %d · saem: %d' % (len(F), len(E), sum(x['id'] in FICAM for x in E), sum(x['id'] not in FICAM for x in E)))
print('antes:', dict(collections.Counter(x.get('estado') for x in F)))
if len(E) != 275 or sum(x['id'] in FICAM for x in E) != 13: print('A FILA NÃO É A QUE EU LI (275 e 13): não mexo.'); sys.exit(1)
if sys.argv[1:] == ['faz']:
    def muda(L):
        for x in L:
            if do_caso(x) and x['id'] not in FICAM: x['estado'] = 'recusada'; x['onde_parou'] = 'o professor leu (19/12): alarme falso do conferidor de fontes'
        return L
    F = estudo.muda(muda)
    print('depois:', dict(collections.Counter(x.get('estado') for x in F)), '· total', len(F))
