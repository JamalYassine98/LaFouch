# monta as duas cópias para trabalhar no montável: a base pura e a de trabalho (base + mudanca.patch)
#   python3 work/esbocos/reuniao-nova/monta_copias.py  → /tmp/rn_base (base pura) e /tmp/rn_work (base + patch)
import sys, os, pathlib
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(R / 'work/stella')); sys.path.insert(0, str(R / 'work/stella/robos/argus/motor'))
import esboco
D = os.path.dirname(os.path.abspath(__file__)); BASE = open(D + '/base.txt').read().strip()
esboco._monta('/tmp/rn_base', BASE)
esboco._monta('/tmp/rn_work', BASE, D + '/mudanca.patch')
print('ok', BASE)
