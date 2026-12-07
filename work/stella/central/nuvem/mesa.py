# A MESA NA NUVEM — a entrada da máquina stella-mesa (o molde da Stella, central/lugar.py): a função da NUVEM a liga quando um robô é
# chamado na sala e o PC dele não está presente:  python3 mesa.py <robô> <código da sala>   (sem prazo: a mesa acaba quando a SALA diz — dono 06/12 23:40)
# e quando o dono conversa com ele no escritório com o PC desligado:  python3 mesa.py <robô> escritorio   (o mesmo atendimento do PC)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import lugar
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit('uso: mesa.py <robô> <código> | mesa.py <robô> escritorio')
    log = lambda t: print(t, flush=True)
    sys.exit(lugar.no_escritorio(sys.argv[1], log=log) if sys.argv[2] == 'escritorio' else lugar.na_nuvem(sys.argv[1], sys.argv[2], log=log))
