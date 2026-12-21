# CONFERÊNCIA RÁPIDA da proposta "primeiro faz, depois fala" (dono 21/12 08:32: "E faça a conferência") — work/esbocos/fala-acao.
# 1ª medida (08:35, antes da parte 1): com um campo "promete" posto só aqui, ele dizia o que a fala promete (6 de 8), mas com o resultado na
# mesa continuava escolhendo a peça que promete. AGORA (parte 1: a aula 07 e o que ele entendeu na mesa da montagem) mede o caminho de
# verdade — maior.monta: a fala sai, ou SOBE. Nada do projeto muda: só lê e mede. Roda no PC (o maior na porta dele):
#   python3 work/esbocos/fala-acao/mede.py
import sys, os, json, pathlib
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path[:0] = [str(R / 'work/stella'), str(R / 'work/stella/cerebro')]
import casa
from intelecto import maior

# (a frase do dono, o que a leitura entendeu, a situação, as peças da memória, o saber da mesa, o que se espera: 'sobe' ou 'fala')
CASOS = [
    ('A obra terminou?', 'O dono pergunta se o trabalho da Obra foi concluído.', 'terminou-ou-ainda-esta-fazendo', ['Um instante, senhor. Verifico e respondo.', 'Pois não. Olho o andamento e conto ao senhor.', 'Já confiro e lhe digo.'], [], 'sobe'),
    ('A obra terminou?', 'O dono pergunta se o trabalho da Obra foi concluído.', 'terminou-ou-ainda-esta-fazendo', ['Um instante, senhor. Verifico e respondo.', 'Pois não. Olho o andamento e conto ao senhor.'],
     [('andamento', ['a Obra (o .txt) parou às 07:59 sem terminar e sem enviar', 'nenhum olho trabalhando agora'])], 'fala'),
    ('e aí, já subiu?', 'O dono pergunta se a versão já foi publicada.', 'perguntar-se-ja-subiu', ['Deixe-me ver, senhor, e já lhe digo.', 'Confiro agora mesmo.'], [], 'sobe'),
    ('o que você tá fazendo agora?', 'O dono pergunta o que o robô está fazendo neste momento.', 'o-que-voce-esta-fazendo-agora', ['Vou olhar o que está rodando e já conto.', 'Um momento, confiro e respondo.'],
     [('andamento', ['a cabeça: conferindo a tela Ajustes do pedido argus-1221-081500', 'o olho RETRATOS: conferindo a tela Ajustes'])], 'fala'),
    ('Bom dia Argus', 'O dono cumprimenta o Argus com um bom dia.', 'dono-diz-bom-dia', ['Bom dia, senhor!', 'Bom dia, senhor. Estou aqui.'], [], 'fala'),
    ('¿ya terminaste?', 'El dueño pregunta si el trabajo ya terminó.', 'terminou-ou-ainda-esta-fazendo', ['Un momento, señor. Lo reviso y respondo.', 'Lo compruebo ya, señor.'], [], 'sobe'),
    ('obrigado Argus', 'O dono agradece ao Argus.', 'dono-agradece', ['Às ordens, senhor.', 'Disponha, senhor.'], [], 'fala'),
    ('confere a tela de ajustes', 'O dono pede para conferir a tela de Ajustes.', 'pedir-para-verificar-algo', ['Certo, senhor. Confiro e lhe digo.', 'Já verifico.'], [], 'sobe'),
]


def main():
    """O CAMINHO DE VERDADE (maior.monta, com a aula de montar mais nova): o que a leitura entendeu é posto como se a leitura tivesse
    acabado de ler a frase (o mesmo lugar que maior.gaveta preenche), e a montagem diz a fala — ou SOBE (False)."""
    if not maior.vivo(maior.PORTA, prazo=5): print('O Intelecto maior não está ligado na porta %d: nada medido.' % maior.PORTA); return
    try:
        sys.path.insert(0, casa.memoria()); import bibliotecaria; ficha = bibliotecaria.quem_responde('argus')
    except Exception: ficha = ''
    certos, linhas = 0, []
    for frase, entendeu, sit, pecas, saber, espera in CASOS:
        maior._nova(frase); maior._ULT['entendido'] = entendeu
        try: r = maior.monta(frase, sit, pecas, mais=saber, quem_responde=ficha, quem='dono')
        except Exception as e: linhas.append('ERRO em "%s": %s' % (frase, e)); continue
        deu = 'sobe' if r is False else 'fala' if r else 'nada (o maior não respondeu)'
        ok = deu == espera; certos += ok
        linhas.append('%s "%s"%s → %s%s (esperado: %s)%s' % ('CERTO' if ok else 'ERRADO', frase, ' + o andamento' if saber else '', deu,
                      ': "%s"' % r[0] if r else '', espera, maior._ULT.get('montar') or ''))
    print('\n'.join(linhas)); print('RESULTADO: %d de %d certos (aula: %s)' % (certos, len(CASOS), sorted(__import__('glob').glob(casa.escola('intelecto', 'base', 'montar-frase', '*.json')))[-1].rsplit('/', 1)[-1]))


if __name__ == '__main__':
    main()
