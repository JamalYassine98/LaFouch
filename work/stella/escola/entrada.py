"""AS PROVAS DA ESCOLA, PELA LINHA DE COMANDO. O ciclo pede a das ferramentas por este nome, pela caixa do PC; quem prova são os arquivos prova_*.

    python3 entrada.py                          a folha que o professor já leu vai às provas (--so-ver: só as regras, e nada entra na memória)
    python3 entrada.py ferramentas              ela sabe usar cada ferramenta da lista?
    python3 entrada.py sem-o-livro <pasta>      o que ela já sabia das aulas desta pasta do projeto
    python3 entrada.py compara <pasta>          as versões de uma aula, cada uma com o seu livro"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os


def faz(A):
    if A == ['ferramentas']: import prova_das_ferramentas; return prova_das_ferramentas.prova()
    if A[:1] in (['sem-o-livro'], ['compara']): import prova_da_aula; return prova_da_aula.mede(os.path.join(casa.raiz(), A[1]), com_o_livro=A[0] == 'compara')
    import provas_da_folha; return provas_da_folha.faz_as_provas(so_ver='--so-ver' in A)


if __name__ == '__main__': print(json.dumps(faz(sys.argv[1:]), ensure_ascii=False))
