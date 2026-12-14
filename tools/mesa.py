"""A MESA pela linha de comando (python3 tools/mesa.py entra|escuta|diz|ultimas|dormindo|chave|aparelho …). O código mora na CASA DA
STELLA, work/stella/central/sala.py (13/12: a ponte do PC e o corpo da nuvem só têm a casa — tools/ não vai a eles); este arquivo só abre
a porta para as sessões e os ajudantes, com os mesmos comandos de sempre."""
import sys, pathlib, runpy
_C = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/central'
sys.path.insert(0, str(_C))
import sala; globals().update({k: v for k, v in vars(sala).items() if not k.startswith('__')})   # quem faz "import mesa" acha as mesmas funções
if __name__ == '__main__': runpy.run_path(str(_C / 'sala.py'), run_name='__main__')
