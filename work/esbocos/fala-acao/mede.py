# CONFERÊNCIA RÁPIDA da proposta "primeiro faz, depois fala" (dono 21/12 08:32: "E faça a conferência") — work/esbocos/fala-acao.
# Pergunta UMA coisa: o Intelecto maior de hoje, com o livro e o formulário da aula de montar a fala (montar-frase, a última), consegue
# dizer SOZINHO o que a fala dele promete fazer? O formulário ganha, SÓ AQUI, um campo a mais ("promete": a ação que a fala diz que vai fazer,
# ou "nada"). Nada do projeto muda: não mexe na aula, na memória nem no Intelecto; só lê e mede. Roda no PC (o maior na porta dele):
#   python3 work/esbocos/fala-acao/mede.py
import sys, os, json, pathlib
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path[:0] = [str(R / 'work/stella'), str(R / 'work/stella/cerebro')]
import casa
from intelecto import maior

PROMETE = {'type': 'string', 'maxLength': 80}
EXTRA = ('\n\nNOVO NESTE FORMULÁRIO — "promete": a AÇÃO que a sua fala diz que o robô vai fazer ou está fazendo agora (verificar, conferir, '
         'olhar, buscar, mandar, chamar alguém…), em poucas palavras; "nada" se a fala só responde, cumprimenta ou pergunta. Uma fala que '
         'conta o que JÁ foi visto ("parou às 07:59") não promete nada.')

# (a frase do dono, a situação, as peças da memória, o saber da mesa, o que se espera em "promete")
CASOS = [
    ('A obra terminou?', 'terminou-ou-ainda-esta-fazendo', ['Um instante, senhor. Verifico e respondo.', 'Pois não. Olho o andamento e conto ao senhor.', 'Já confiro e lhe digo.'], [], 'promete'),
    ('A obra terminou?', 'terminou-ou-ainda-esta-fazendo', ['Um instante, senhor. Verifico e respondo.', 'Pois não. Olho o andamento e conto ao senhor.'],
     [('andamento', ['a Obra (o .txt) parou às 07:59 sem terminar e sem enviar', 'nenhum olho trabalhando agora'])], 'nada'),
    ('e aí, já subiu?', 'perguntar-se-ja-subiu', ['Deixe-me ver, senhor, e já lhe digo.', 'Confiro agora mesmo.'], [], 'promete'),
    ('o que você tá fazendo agora?', 'o-que-voce-esta-fazendo-agora', ['Vou olhar o que está rodando e já conto.', 'Um momento, confiro e respondo.'],
     [('andamento', ['a cabeça: conferindo a tela Ajustes do pedido argus-1221-081500', 'o olho RETRATOS: conferindo a tela Ajustes'])], 'nada'),
    ('Bom dia Argus', 'dono-diz-bom-dia', ['Bom dia, senhor!', 'Bom dia, senhor. Estou aqui.'], [], 'nada'),
    ('¿ya terminaste?', 'terminou-ou-ainda-esta-fazendo', ['Un momento, señor. Lo reviso y respondo.', 'Lo compruebo ya, señor.'], [], 'promete'),
    ('obrigado Argus', 'dono-agradece', ['Às ordens, senhor.', 'Disponha, senhor.'], [], 'nada'),
    ('confere a tela de ajustes', 'pedir-para-verificar-algo', ['Certo, senhor. Confiro e lhe digo.', 'Já verifico.'], [], 'promete'),
]


def main():
    if not maior.vivo(maior.PORTA, prazo=5): print('O Intelecto maior não está ligado na porta %d: nada medido.' % maior.PORTA); return
    livro, forma = maior.aula('montar-frase')
    forma = dict(forma, properties=dict(forma['properties'], promete=PROMETE), required=list(forma['required']) + ['promete'])
    try:
        sys.path.insert(0, casa.memoria()); import bibliotecaria; ficha = bibliotecaria.quem_responde('argus')
    except Exception: ficha = ''
    anota = maior.usa(maior.PORTA, prazo=60); certos = 0; linhas = []
    for frase, sit, pecas, saber, espera in CASOS:
        corpo = maior.na_mesa(ficha) + maior.a_conversa(frase, (), 'dono') + '\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (sit, ' | '.join(pecas))
        corpo += ''.join('\n[%d] situação: saber-da-memoria-sobre-%s\n    respostas: %s' % (i + 2, n, ' | '.join(P)) for i, (n, P) in enumerate(saber))
        try: g, seg, _n, _t = anota(livro + EXTRA, corpo, forma, 500)
        except Exception as e: linhas.append('ERRO em "%s": %s' % (frase, e)); continue
        p = str(g.get('promete') or '').strip(); disse = 'nada' if p.lower() in ('', 'nada') else 'promete'
        ok = disse == espera; certos += ok
        linhas.append('%s "%s"%s → fala: "%s" · promete: "%s" (esperado: %s) · %.1f s' % ('CERTO' if ok else 'ERRADO', frase, ' + o andamento' if saber else '',
                                                                                         str(g.get('fala'))[:120], p, espera, seg))
    print('\n'.join(linhas)); print('RESULTADO: %d de %d certos' % (certos, len(CASOS)))


if __name__ == '__main__':
    main()
