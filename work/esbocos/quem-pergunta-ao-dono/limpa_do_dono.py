import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A LIMPEZA DO QUE ESPERAVA O DONO (dono 18/12 15:07: "Limpa essas dúvidas e para a próxima cada robô pode me perguntar e a Stella também"):
# tira do Estuda os itens parados em 'dono' (ninguém os mostrava a ele). A fila, as dúvidas e os feitos não se mexem.
# Roda UMA vez, no PC (pedido "estuda"), DEPOIS da cópia de estudo.jsonl (regra 8). Mostra a contagem antes e depois; rodar de novo não muda nada.
#   python3 limpa_do_dono.py          só conta e lista (não grava)
#   python3 limpa_do_dono.py limpa    tira e grava (a nuvem e a cópia do PC, pela guarda)
sys.path.insert(0, casa.memoria()); import estudo, collections
F = estudo.le(); sai = [x for x in F if x.get('estado') == 'dono']; fica = [x for x in F if x.get('estado') != 'dono']
print('ANTES: %d itens · por estado: %s' % (len(F), dict(collections.Counter(x.get('estado') for x in F))))
print('saem %d (estado=dono): %s' % (len(sai), dict(collections.Counter(x.get('de') if x.get('de') == 'colheita' else 'caso' for x in sai))))
for x in sai: print('  - [%s] %s' % (x.get('area'), (x.get('pergunta') or '')[:110]))
if sys.argv[1:] == ['limpa'] and sai:
    estudo.grava(fica); D = estudo.le()
    print('DEPOIS: %d itens · por estado: %s' % (len(D), dict(collections.Counter(x.get('estado') for x in D))))
else: print('nada gravado')
