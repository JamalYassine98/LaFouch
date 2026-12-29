# A MEDIDA DO "PARA QUEM" (dono 29/12 06:05–06:31: "eles continuam intrometidos" — fala sem nome lida como "para todos"). Só MEDE: pede ao Intelecto
# da conversa a MESMA leitura de sempre (maior._entende, o livro 'situacao'), sem candidatas e sem ferramentas, para as mesmas frases em mesas e
# conversas diferentes, e mostra o "para" de cada uma. Não grava nada: nem a memória, nem as leituras (lembra é desviado para lugar nenhum).
import sys, os, time, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
from intelecto import maior
import bibliotecaria

maior.lembra = lambda *a, **k: None   # nada vai para as leituras guardadas
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-para.txt')   # a saída inteira, para se ler no PC (o resumo do pedido corta)
_print = print
def print(*a, **k):
    _print(*a, **k)
    try:
        os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
        with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
    except OSError: pass
FRASES = ('Caraca, tu consegue usar emoji. Que massa', 'Bom, muito bom', 'Fiquei surpreso, viu', 'Você repetir as mesmas coisas no mesmo texto é um erro', 'Gostei', 'E qual a função dela então?', 'Argus, o que você acha disso?')
SO_ELA = (('dono', 'Por que você não usa emojis e ri junto comigo?'), ('robô', 'Ah, claro que sim, senhor! Eu fico super feliz com essa sua energia!'))
COM_OUTROS = SO_ELA + (('dono', 'Que legal'), ('Argus', 'Consigo sim, senhor! Emoji e risada junto com o senhor.'), ('robô', 'Fico muito feliz que o senhor tenha gostado!'))
MESAS = (('Argus', 'Elia', 'Stella'), ('Argus', 'Elia', 'Stella', 'Claudinho'), ('Stella',))

if __name__ == '__main__':
    quem = bibliotecaria.quem_responde(casa.STELLA)
    print('a conversa de pé:', maior.vivo(prazo=3), '· a ficha de quem responde tem %d letras' % len(quem), flush=True)
    for mesa in MESAS:
        for nome, fio in (('só ela tinha falado', SO_ELA), ('o Argus tinha entrado', COM_OUTROS)):
            print('\n=== NA MESA: %s · antes: %s' % (', '.join(mesa), nome), flush=True)
            for f in FRASES:
                t = time.time()
                try: r = maior._entende.__wrapped__(f, (), quem, fio, maior.PORTA, mesa if len(mesa) > 1 else (), 'dono')[0]
                except Exception as e: print('  %-58s → ERRO %s' % (f[:58], str(e)[:80]), flush=True); continue
                print('  %-58s → para %-34s · %.1f s · "%s"' % (f[:58], r.get('para') if len(mesa) > 1 else '(sem mesa)', time.time() - t, str(r.get('interpretacao'))[:70]), flush=True)
