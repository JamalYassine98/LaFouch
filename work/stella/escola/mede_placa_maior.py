import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA (dono 16/12 19:39–19:40: "o maior pode diminuir e ir para memória/cpu" · "sim"; plano: work/esbocos/intelecto-maior-no-cerebro):
# o Intelecto maior ligado com MENOS camadas na placa — quanto da placa ele ocupa, quanto demora para ligar e quanto demora por frase.
# As frases e o livro são os da aula da situação (o ENTENDER). SÓ MEDE: não muda nada, não vai ao cérebro. Roda como pedido "estuda"
# (matéria intelecto); usa uma porta só dela, para nunca pegar um servidor que já esteja ligado.
import os, json, glob, time, subprocess
sys.path[:0] = [casa.cerebro()]
from intelecto import maior


def placa():
    try: return int(subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0])
    except Exception: return None


def main(camadas=(99, 24, 12, 0), frases=6, porta=8138):
    a = json.load(open(sorted(glob.glob(casa.escola('intelecto', 'base', 'situacao', '*.json')))[-1], encoding='utf-8'))
    livro, forma, F = a['livro'] + '\n\n' + a['pedido'], a['formulario'], [q['frase'] for q in a['prova'][:frases]]
    print('MEDIDA DO MAIOR: livro de %d letras · %d frases · a placa antes de tudo: %s MiB' % (len(livro), len(F), placa()), flush=True); R = []
    for c in camadas:
        antes, t0, L = placa(), time.time(), []
        try:
            with maior.ligado(L.append, porta=porta, camadas=c) as anota:
                ligou, com = round(time.time() - t0, 1), placa(); S = []
                for f in (F if c else F[:3]):   # tudo no processador é lento: 3 frases bastam
                    r, seg, n, tm = anota(livro, f, forma, 300); S.append(seg); print('  camadas %s · %.2f s · %s pedaços · %s' % (c, seg, n, json.dumps(r, ensure_ascii=False)[:120]), flush=True)
            x = {'camadas_na_placa': c, 'placa_antes_mib': antes, 'placa_com_ele_mib': com, 'ele_ocupa_mib': (com - antes) if None not in (com, antes) else None,
                 'ligar_s': ligou, 'primeira_frase_s': S[0], 'depois_mediana_s': sorted(S[1:])[len(S[1:]) // 2] if len(S) > 1 else None, 'pior_s': max(S)}
        except Exception as e: x = {'camadas_na_placa': c, 'erro': '%s: %s' % (type(e).__name__, str(e)[:200]), 'recados': L[-2:]}
        R.append(x); print('RESULTADO ' + json.dumps(x, ensure_ascii=False), flush=True); time.sleep(5)
    print('TABELA ' + json.dumps(R, ensure_ascii=False), flush=True)


if __name__ == '__main__': main()
