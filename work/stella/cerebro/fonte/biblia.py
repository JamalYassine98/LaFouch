"""O PROGRAMA DA BÍBLIA, para rodar na mão: a cabeça o usa quando precisa de mais do que foi com o pedido.

    python3 work/stella/cerebro/fonte/biblia.py "<um endereço, um pedaço lembrado ou um assunto>"

A fonte da Elia mora na pasta do lado (fonte/elia)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
from fonte.elia import para_a_cabeca

if __name__ == '__main__': print(para_a_cabeca.mostra(' '.join(sys.argv[1:])) or 'Não achei nada parecido no texto nem nas aulas.')
