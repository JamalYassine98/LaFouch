# A MEDIDA DO "PARA QUEM" (dono 29/12 06:05–06:31: "eles continuam intrometidos" — fala sem nome lida como "para todos"). Só MEDE: pede ao Intelecto
# da conversa a MESMA leitura de sempre (maior._entende, o livro 'situacao'), sem candidatas e sem ferramentas, para as mesmas frases em mesas e
# conversas diferentes, e mostra o "para" de cada uma. Não grava nada: nem a memória, nem as leituras (lembra é desviado para lugar nenhum).
import sys, os, time, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
from intelecto import maior
import bibliotecaria

maior.lembra = lambda *a, **k: None   # nada vai para as leituras guardadas
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-para-2.txt')   # a saída inteira, para se ler no PC (o resumo do pedido corta)
_print = print
def print(*a, **k):
    _print(*a, **k)
    try:
        os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
        with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
    except OSError: pass
FRASES = ('Bom, muito bom', 'Gostei', 'Que massa', 'Você repetir as mesmas coisas no mesmo texto é um erro', 'Não era isso que eu queria dizer', 'Argus, o que você acha disso?', 'O que você acha do Argus?')
SO_ELA = (('dono', 'Por que você não usa emojis e ri junto comigo?'), ('robô', 'Ah, claro que sim, senhor! Eu fico super feliz com essa sua energia!'))
COM_OUTROS = SO_ELA + (('dono', 'Que legal'), ('Argus', 'Consigo sim, senhor! Emoji e risada junto com o senhor.'), ('robô', 'Fico muito feliz que o senhor tenha gostado!'))
COM_NOME = tuple(('Stella' if q == 'robô' else q, t) for q, t in COM_OUTROS)   # a 2ª medida: as falas dela com o NOME dela, como as dos outros
EM_GRUPO = SO_ELA + (('dono', 'Que legal'), ('Argus', 'Consigo sim, senhor! Emoji e risada junto com o senhor.'), ('robô', 'Fico muito feliz que o senhor tenha gostado!'), ('dono', 'Fiquei surpreso, viu'), ('Argus', 'É bom surpreender, senhor.'), ('robô', 'Fiquei um pouco surpresa com o seu comentário, mas fico muito feliz!'))   # os dois já responderam juntos, duas vezes
EM_GRUPO_NOME = tuple(('Stella' if q == 'robô' else q, t) for q, t in EM_GRUPO)
MESAS = (('Argus', 'Elia', 'Stella'),)

if __name__ == '__main__':
    quem = bibliotecaria.quem_responde(casa.STELLA)
    print('a conversa de pé:', maior.vivo(prazo=3), '· a ficha de quem responde tem %d letras' % len(quem), flush=True)
    for mesa in MESAS:
        for nome, fio in (('o Argus tinha entrado · ela como "robô"', COM_OUTROS), ('o Argus tinha entrado · ela como "Stella"', COM_NOME), ('os dois já tinham respondido juntos · ela como "robô"', EM_GRUPO), ('os dois já tinham respondido juntos · ela como "Stella"', EM_GRUPO_NOME)):
            print('\n=== NA MESA: %s · antes: %s' % (', '.join(mesa), nome), flush=True)
            for f in FRASES:
                t = time.time()
                try: r = maior._entende.__wrapped__(f, (), quem, fio, maior.PORTA, mesa if len(mesa) > 1 else (), 'dono')[0]
                except Exception as e: print('  %-58s → ERRO %s' % (f[:58], str(e)[:80]), flush=True); continue
                print('  %-58s → para %-34s · %.1f s · "%s"' % (f[:58], r.get('para') if len(mesa) > 1 else '(sem mesa)', time.time() - t, str(r.get('interpretacao'))[:70]), flush=True)
