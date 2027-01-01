"""▤ O QUE ELE LEU, FICA: cada leitura e cada montagem, como ele as preencheu, no cérebro do PC (cerebro/maior/leituras.jsonl). É por aqui que se vê por que ele respondeu assim, e é material de aula. O
raciocínio dele é o formulário, na ordem, com as palavras dele. A CONVERSA NÃO SE COPIA: as falas de antes moram no histórico, e a hora desta linha (a de lá: UTC) diz onde elas estão. A verdade não vai
junto: ela chega depois, e mora na conversa (o caso). Sem o cérebro do PC (na nuvem) não há onde guardar, e guardar nunca derruba uma leitura. O QUE É SÓ DO DONO NÃO FICA (casa.SO_DO_DONO)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, time


def guarda(passo, frase, f, na_mesa, ficha, quem):
    """passo = 'ler', 'pedir mais' ou 'montar' · f = o formulário · na_mesa = o que estava na mesa dele: as situações (ler), ou a situação, as peças e o que se soube (montar) · ficha = a de quem ia responder"""
    try:
        pasta = os.path.dirname(os.environ.get('STELLA_CEREBRO_LEITURAS') or casa.pc_cerebro('maior', 'x'))
        if not os.path.isdir(pasta) or any(str(x).lower() in casa.SO_DO_DONO for x in [str(ficha).split('\n')[0], *(f.get('para') or ())]): return
        L = {'em': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'passo': passo, 'quem': quem, 'frase': frase, 'com_ficha': bool(ficha), 'pensou': {c: v for c, v in f.items() if not c.startswith('_')}}
        if passo == 'montar': L['mesa'] = na_mesa
        elif na_mesa:
            c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]; L.update(candidatas=[x[0] for x in na_mesa], escolheu=str(f.get('mais_proxima') or ''), bate=f.get('bate'))
            if c: L.update(certeza=round(float(c[0]), 4), pesou=[[str(x), round(float(p), 4)] for x, p in c[1]])
        with open(os.path.join(pasta, 'leituras.jsonl'), 'a', encoding='utf-8') as a: a.write(json.dumps(L, ensure_ascii=False) + '\n')
    except Exception: pass
