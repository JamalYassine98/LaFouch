# A MEDIDA DO "O QUE AINDA VALE" NA SEGUNDA CADEIRA (dono 29/12 05:48–05:52: quem arruma a ficha errada é o Intelecto, na memória do PC; a bibliotecária
# arruma a biblioteca — o desenho: o circuito, LEMBRAR › "depois da conversa, a segunda cadeira arruma"). Só MEDE: liga o mesmo modelo noutra porta, sem
# camada na placa (mede_arrumar.liga), lê fichas que já existem com as linhas numeradas, pergunta quais deixaram de valer, mostra e desliga. NÃO grava nada.
#   mede_vale.py <palavras do nome das fichas, separadas por |> …   cada argumento é medido à parte, ficha por ficha
import sys, os, json, time
import mede_arrumar as M
from mede_arrumar import maior, aprende

if __name__ == '__main__':
    A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aula-vale.json'), encoding='utf-8'))
    print('a placa antes (MiB):', maior.placa(), '· a conversa de pé:', maior.vivo(prazo=3), flush=True)
    t0 = time.time(); p = M.liga(); pronto = False
    try:
        while time.time() - t0 < 240 and p.poll() is None:
            try:
                if maior._pede(M.PORTA, '/health', prazo=3).get('status') == 'ok': pronto = True; break
            except Exception: pass
            time.sleep(2)
        print('a segunda cadeira %s em %.0f s' % ('ficou pronta' if pronto else 'NÃO ficou pronta', time.time() - t0), flush=True)
        anota = maior.usa(M.PORTA, prazo=900) if pronto else None
        for w in sys.argv[1:] if pronto else ():
            P = [x.strip().lower() for x in w.split('|') if x.strip()]
            for a in [a for a in aprende.fichas() if a.get('de') == 'viveu' and any(x in a['assunto'].lower() for x in P)]:
                L = list(a.get('contou') or [])
                if not L: continue
                forma = dict(A['formulario'], properties=dict(A['formulario']['properties'], nao_valem={'type': 'array', 'maxItems': len(L), 'items': {'type': 'integer', 'enum': list(range(1, len(L) + 1))}}))
                t = time.time(); f, seg, _n, tempos = anota(A['livro'] + '\n\n' + A['pedido'], 'A FICHA "%s":\n%s' % (a['assunto'], '\n'.join('%d. %s' % (i, x) for i, x in enumerate(L, 1))), forma, 300)
                print('\n=== a ficha "%s": %d linhas → %.1f s' % (a['assunto'], len(L), time.time() - t), flush=True)
                for i, x in enumerate(L, 1): print('  %s %d. %s' % ('✗' if i in (f.get('nao_valem') or []) else ' ', i, x[:230]), flush=True)
                print(json.dumps({k: v for k, v in f.items() if not k.startswith('_')}, ensure_ascii=False), flush=True)
        print('\na conversa continuou de pé durante a medida:', maior.vivo(prazo=3), flush=True)
    finally:
        M.desliga(p); time.sleep(3); print('a segunda cadeira foi desligada · a placa depois (MiB):', maior.placa(), flush=True)
