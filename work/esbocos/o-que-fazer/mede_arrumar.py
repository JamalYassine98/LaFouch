# A MEDIDA DA SEGUNDA CADEIRA (dono 28/12 15:47–15:52: "o intelecto ter uma parte específica para arrumar, depois da conversa, e ele morar na
# memória ram, faz lento mas faz" · "Tenho 64 gb de memória ram" · "Sim" à medida). Só MEDE: liga o MESMO modelo do Intelecto noutra porta, com
# nenhuma camada na placa (maior.FORA), pede duas arrumações de fichas que já existem (lidas da memória, sem gravar nada) e desliga.
# Não usa a porta da conversa, não chama maior.liga (o registro dele é o do servidor da conversa) e não muda a memória.
#   mede_arrumar.py <as fichas da 1ª arrumação> <as da 2ª> …   cada uma: palavras do nome das fichas, separadas por | (as fichas que têm QUALQUER delas vão juntas, como um assunto só)
# Cada assunto é arrumado duas vezes, com as MESMAS fichas: ANTES = a instrução curta da 1ª medida · DEPOIS = o rascunho da aula (aula-raiz.json, ao lado).
import sys, os, json, time, subprocess, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
import aprende
from intelecto import maior

PORTA = maior.PORTA + 2   # a cadeira da medida: nunca a da conversa
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto')
LIVRO = ('Você é o Intelecto da Stella. A conversa já acabou; agora você ARRUMA a memória dela, com calma.\n'
         'Você recebe as fichas de um assunto: o que o senhor disse e o que a Stella respondeu, linha por linha.\n'
         'Não decore a conversa: tire a RAIZ, o que se ENTENDE dela e vale para outros casos.\n'
         '- "fundamento": por que é assim, numa frase. O que continua verdade noutro dia e noutro assunto.\n'
         '- "exemplo": o caso que foi usado para mostrar isso, curto, com os nomes.\n'
         '- "vale_para": o que a Stella faz da próxima vez, num caso que ela nunca viu.\n'
         '- "fatos": só o que é fato do assunto e continua verdade (um lugar, um nome, uma escolha dela). Sem falas.\n'
         'Só o que está nas fichas. O que a Stella afirmou e o senhor desmentiu não é fato. Escreva de fora: "o senhor", "a Stella".')
FORMA = {'type': 'object', 'additionalProperties': False, 'required': ['fundamento', 'exemplo', 'vale_para', 'fatos'],
         'properties': {'fundamento': {'type': 'string', 'maxLength': 220}, 'exemplo': {'type': 'string', 'maxLength': 220},
                        'vale_para': {'type': 'string', 'maxLength': 220}, 'fatos': {'type': 'array', 'maxItems': 4, 'items': {'type': 'string', 'maxLength': 140}}}}


def fichas(palavra):
    """as fichas do que ela viveu cujo nome tem a palavra → o texto para arrumar, e quantas linhas"""
    P = [w.strip().lower() for w in palavra.split('|') if w.strip()]; F = [a for a in aprende.fichas() if a.get('de') == 'viveu' and any(w in a['assunto'].lower() for w in P)]
    return '\n\n'.join('A FICHA "%s":\n%s' % (a['assunto'], '\n'.join('- ' + x for x in a.get('contou') or [])) for a in F), sum(len(a.get('contou') or []) for a in F), len(F)


def liga():
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', maior.GERADOR[0], materia='intelecto')
    win = lambda p: p if os.name == 'nt' else (subprocess.run(['wslpath', '-w', p], capture_output=True, text=True).stdout.strip() or p)
    os.makedirs(SAIDA, exist_ok=True); reg = open(os.path.join(SAIDA, 'mede-arrumar-servidor.log'), 'w', encoding='utf-8')
    return subprocess.Popen([exe, '-m', win(os.path.join(pasta, maior.GERADOR[1])), '-ngl', str(maior.FORA), '-c', '24576', '--host', '127.0.0.1', '--port', str(PORTA), '--no-webui', '--reasoning', 'off'], stdout=reg, stderr=subprocess.STDOUT)


def desliga(p):
    try: p.kill()
    except Exception: pass
    try:
        import estuda
        for w in estuda._pids_windows('llama-server.exe*--port %d' % PORTA): subprocess.run(['taskkill.exe', '/PID', str(w), '/T', '/F'], capture_output=True)
    except Exception as e: print('ao desligar:', e)


if __name__ == '__main__':
    so_aula = sys.argv[1:2] == ['aula']; palavras = sys.argv[2 if so_aula else 1:] or ['cor']   # 'aula' na frente = só o DEPOIS (o ANTES já foi medido com estas fichas)
    print('a placa antes (MiB):', maior.placa(), '· a conversa de pé:', maior.vivo(prazo=3), flush=True)
    t0 = time.time(); p = liga(); pronto = False
    try:
        while time.time() - t0 < 240 and p.poll() is None:
            try:
                if maior._pede(PORTA, '/health', prazo=3).get('status') == 'ok': pronto = True; break
            except Exception: pass
            time.sleep(2)
        print('a segunda cadeira %s em %.0f s · a placa agora (MiB): %s' % ('ficou pronta' if pronto else 'NÃO ficou pronta', time.time() - t0, maior.placa()), flush=True)
        if pronto:
            anota = maior.usa(PORTA, prazo=900); A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aula-raiz.json'), encoding='utf-8'))
            MODOS = (('ANTES (a instrução curta)', LIVRO, FORMA, 420), ('DEPOIS (a aula)', A['livro'] + '\n\n' + A['pedido'], A['formulario'], 520))
            for w in palavras:
                corpo, linhas, n = fichas(w)
                if not corpo: print('nenhuma ficha com "%s"' % w, flush=True); continue
                for nome, livro_, forma_, teto in MODOS[1 if so_aula else 0:]:
                    t = time.time(); f, seg, _n, tempos = anota(livro_, corpo, forma_, teto)
                    print('\n=== "%s" · %s: %d ficha(s), %d linhas, %d letras → %.1f s (leu %s pedaços, escreveu %s)' % (w, nome, n, linhas, len(corpo), time.time() - t, (tempos or {}).get('prompt_n'), (tempos or {}).get('predicted_n')), flush=True)
                    print(json.dumps({k: v for k, v in f.items() if not k.startswith('_')}, ensure_ascii=False, indent=1), flush=True)
            print('\na conversa continuou de pé durante a medida:', maior.vivo(prazo=3), flush=True)
    finally:
        desliga(p); time.sleep(3); print('a segunda cadeira foi desligada · a placa depois (MiB):', maior.placa(), flush=True)
