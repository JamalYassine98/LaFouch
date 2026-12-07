# A MESA NA NUVEM — a entrada da máquina stella-mesa (o molde da Stella, central/lugar.py): a função da NUVEM a liga quando um robô é
# chamado na sala e o PC dele não está presente:  python3 mesa.py <robô> <código da sala>   (sem prazo: a mesa acaba quando a SALA diz — dono 06/12 23:40)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import lugar
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit('uso: mesa.py <robô> <código>')
    sys.exit(lugar.na_nuvem(sys.argv[1], sys.argv[2], log=lambda t: print(t, flush=True)))
