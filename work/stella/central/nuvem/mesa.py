# A MESA NA NUVEM — a entrada da máquina stella-mesa (o molde da Stella, central/lugar.py): a função da NUVEM a liga quando um robô é
# chamado na sala e o PC dele não está presente:  python3 mesa.py <robô> <código da sala> <vence em segundos desde 1970>
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import lugar
if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit('uso: mesa.py <robô> <código> <vence>')
    sys.exit(lugar.na_nuvem(sys.argv[1], sys.argv[2], float(sys.argv[3]), log=lambda t: print(t, flush=True)))
