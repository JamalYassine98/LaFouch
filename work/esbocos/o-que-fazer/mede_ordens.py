# A MEDIDA DAS ORDENS (dono 29/12 07:56–07:59: sem a régua das palavras "ele também não fazia as ordens de conferência e outras úteis… o meu PESADELO" · "Pode fazer"). Só MEDE, não muda nada: passa cada frase pela
# MESMA leitura de mesa da conversa (aprende.pela_mesa → o Intelecto) e mostra A QUEM ele diz que a fala é e O QUE FAZER — ao lado do que a régua das palavras (intelecto.mandou_mexer) faria hoje: desviar para o Argus sem perguntar.
# Não grava: as leituras guardadas e o "juntar" da bibliotecária são desviados para lugar nenhum.
import sys, os, time, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
import intelecto; from intelecto import maior
import bibliotecaria, aprende
maior.lembra = lambda *a, **k: None; bibliotecaria.junta = lambda *a, **k: None
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-ordens.txt')
os.makedirs(os.path.dirname(SAIDA), exist_ok=True); open(SAIDA, 'w', encoding='utf-8').close()
def diz(*a):
    print(*a, flush=True)
    with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, a)) + '\n')
A, S = 'argus', 'stella'
# (a frase, quem devia responder, o que devia fazer — '' = tanto faz)
FRASES = (
    ('Argus, confere a tela de Clientes', A, 'confere_tela'), ('Argus, abre a tela Dinheiro', A, 'maos'), ('Argus, toca em Vender', A, 'maos'), ('Argus, tira uma foto da tela de Peças', A, 'maos'),
    ('Argus, volta para o Início', A, 'maos'), ('Argus, confere o app inteiro', A, 'confere_app'), ('Fecha isso ARGUS', A, 'parar_trabalho'), ('Argus, vem na minha tela', A, 'maos'),
    ('Argus, me leva para Ajustes', A, 'maos'), ('Argus, olha a tela de Vender e me diz se está igual ao aprovado', A, 'confere_tela'),
    ('Stella, volta aqui', S, ''), ('Stella, abre o navegador e pesquisa o preço do dólar hoje', S, 'pesquisar_na_internet'), ('Stella, entra no site do Compras Paraguai e vê os celulares', S, 'pesquisar_na_internet'),
    ('Stella, me mostra o seu caderno', S, ''), ('Stella, vai com calma, não precisa correr', S, 'conversar'),
)
SEM_NOME = (   # sem nome: responde quem estava falando
    ('Abre a tela de Ajustes', None, 'maos'), ('Toca em Peças', None, 'maos'), ('Confere a tela Vender', None, 'confere_tela'), ('Volta', None, ''),
    ('Para de fechar, você nem navega com vontade, tu chega no site e depois fecha, eu quero que navegue mais, com calma, entende?', None, ''), ('Vai com calma', None, 'conversar'), ('Me mostra o que você achou', None, ''),
)
if __name__ == '__main__':
    mesa = tuple(casa.mesa('dono')); diz('a conversa de pé:', maior.vivo(prazo=3), '· a mesa:', mesa)
    certo = {}
    for falava in (S, A):
        diz('\n=== QUEM ESTAVA FALANDO COM ELE: %s' % falava.upper())
        for f, quem, faz in FRASES + SEM_NOME:
            quem = quem or falava; t = time.time()
            try: R, para = aprende.pela_mesa(f, falava, mesa, quem='dono'); d = intelecto.decidiu(f)
            except Exception as e: diz('  ERRO %s: %s' % (f[:50], str(e)[:120])); continue
            ok_q = tuple(R[:1]) == (quem,) and len(R) == 1; ok_f = not faz or d == faz
            k = certo.setdefault(falava, [0, 0, 0]); k[0] += ok_q; k[1] += ok_f; k[2] += 1
            diz('  %s %s %-60s → responde %-26s (devia: %s) · faz: %-22s (devia: %s) · a régua das palavras hoje: %s · %.0f s' % ('✔' if ok_q else '✘', '✔' if ok_f else '✘', f[:60], ','.join(R), quem, d, faz or 'tanto faz', 'DESVIA para o Argus' if intelecto.mandou_mexer(f) else 'deixa a leitura decidir', time.time() - t))
    diz('\nPLACAR: ' + ' · '.join('falando com %s: quem responde %d/%d, o que fazer %d/%d' % (q, c[0], c[2], c[1], c[2]) for q, c in certo.items()))
