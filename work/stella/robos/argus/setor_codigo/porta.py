"""A PORTA DO CÓDIGO: a conferidora olha o código inteiro, e dele sai o selo que o PC pede antes de a Stella o usar (motor/selo). É a irmã de setor_app/porta e setor_site/porta.

    python3 work/stella/robos/argus/setor_codigo/porta.py

Só onde está o circuito: sem ele não há com o que comparar, e não sai selo."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import conferidora, selo


def confere():
    """→ (os defeitos, deu selo?)"""
    if not conferidora.TEM: return ['o circuito não mora nesta máquina: não há com o que comparar o código'], False
    envio = selo.commit('codigo'); F = conferidora.inteira(); cega = [x for x, viu in conferidora.enxerga() if not viu]
    s = selo.grava('codigo', {'completa': True, 'falhas': len(F), 'autoprova_ok': not cega, 'commit': envio, 'resumo': 'o código inteiro, igual ao circuito'})
    return F + ['ela não viu o estrago: ' + x for x in cega], bool(s)


if __name__ == '__main__':
    F, deu = confere(); print('\n'.join('FALHA  ' + x for x in F)); print('SELO DADO · ' + selo.leva('codigo')[1] if deu else 'SEM SELO · %d defeitos' % len(F)); sys.exit(not deu)
