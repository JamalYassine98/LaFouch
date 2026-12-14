# TIRAR UMA LIÇÃO DA MEMÓRIA DA STELLA, pelo texto EXATO (dono 10/12 16:21, "pode tirar": a lição de teste da ESBOCO de 07/12 —
# "a Stella é uma só, na nuvem e no PC (teste da ESBOCO)" — guardada como 'dono/aprovada', entrava em quase toda pergunta do Argus).
# Só roda no cérebro de verdade (o PC): copia TODAS as lições antes (a cópia de segurança, regra 8), tira só a linha igual e mostra a conta.
#   pedido 'estuda' → script work/stella/memoria/tira_licao.py, args ["<robô>", "<texto exato>"]
import sys, os, json, time, pathlib
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(R / 'work/stella')); sys.path.insert(0, str(R / 'work/stella/cerebro'))
import casa, aprende
robo, texto = sys.argv[1], sys.argv[2]
L = aprende._le('licoes.jsonl'); alvo = [l for l in L if l.get('robo') == robo and l.get('texto') == texto]
print('antes: %d lições; iguais ao texto: %d' % (len(L), len(alvo)))
if len(alvo) != 1: print('NÃO MEXI: esperava exatamente 1 lição com esse texto.'); sys.exit(1)
d = casa.pc_central('aprendizado', 'copias'); os.makedirs(d, exist_ok=True)
c = os.path.join(d, 'licoes-antes-de-tirar-%s.json' % time.strftime('%Y%m%d-%H%M%S'))
json.dump(L, open(c, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cópia de segurança: %s (%d lições)' % (c, len(json.load(open(c, encoding='utf-8')))))
aprende._grava('licoes.jsonl', [l for l in L if l is not alvo[0]])
D = aprende._le('licoes.jsonl')
print('depois: %d lições; a tirada ainda está? %s' % (len(D), any(l.get('texto') == texto for l in D)))
print('tirada:', json.dumps(alvo[0], ensure_ascii=False))
