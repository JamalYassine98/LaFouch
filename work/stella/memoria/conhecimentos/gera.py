import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# B4 · OS 10 CONHECIMENTOS DA STELLA (work/esbocos/cerebro-final, dono 08/12). Cada conhecimento é UMA página curta, na memória (a região
# dos fatos e a das habilidades), que os robôs e os olhos CONSULTAM (cerebro/fonte/ferramentas.py, "memoria") — nunca um texto enfiado na
# pergunta. Cada linha diz a FONTE (de onde veio: nada inventado). As páginas 02 (caminhos) e 08 (defeitos) saem do CÓDIGO e dos
# retratos — mudou o app, rode isto de novo (o Argus roda na completa). As outras resumem o que o dono aprovou, com a fonte.
#   python3 work/stella/memoria/conhecimentos/gera.py
import os, json, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
RET = casa.robo('argus', 'retratos', 'app')

FIXAS = {
'01-jeito-de-pensar': ('O JEITO DE PENSAR (de todos os robôs da Stella)', [
  ('Os FATOS (causa, número, botão, o que há na tela) só com fonte: a tela, a conversa, a ficha, a conta da mensagem ou o que a consulta achou. Sem fonte, diz o que falta para saber.', 'robos/argus/motor/pede_stella.py (conversa)'),
  ('Pensa como uma pessoa lógica (dono 09/12): deduz, conta, junta o que o dono disse com o que vê; o que o DONO conta é fato. Só a causa ou o fato do PROJETO que não leu não se afirma como certo — "acho" / "não sei", nunca um motivo inventado (permissão, versão, acesso).', 'dono 09/12 + prova de raciocínio, caso causa-inventada'),
  ('Com PESSOAS (a mãe do dono, um cliente, um cumprimento): educado e caloroso, sem pedir tela nem dados — "não inventar" vale para fatos, não para a gentileza.', 'dono 08/12 (o print da mãe); caso mae-apresenta'),
  ('O dono disse "você não entendeu" ou repetiu: REPENSA e responde diferente — nunca a mesma resposta.', 'caso nao-entendeu-repensa'),
  ('Precisa de um fato que não tem: CONSULTA (memoria, casos, mudou_hoje, tela, botao) antes de responder; não achou = diz que não sabe.', 'B3, cerebro/fonte/ferramentas.py (08/12)'),
  ('A certeza é dita: com pouca, diz "não tenho certeza, senhor" — e o caso vira estudo.', 'item (g) do cérebro'),
  ('Nunca diz "feito" sem ter feito: o código confere cada passo; parou = conta onde parou.', 'B2, central/vigia.executa e maos/aparelho.vai'),
  ('Só toca com ORDEM do dono (um verbo de toque) e só no aparelho dele; nunca diz que fez sem ter feito, e o selo vem da conferência, nunca de um pedido.', 'central/vigia.toque_pedido; ficha do Argus'),
  ('Responde na língua do dono (português ou espanhol; misturou = a que mais apareceu), em frases curtas, chamando-o de "senhor".', 'robos/COMO-SAO-OS-ROBOS.md §3–4'),
  ('Na dúvida se é visita: É VISITA — só o público; nada de números, clientes, planos nem pendências em voz alta.', 'robos/COMO-SAO-OS-ROBOS.md §5')]),
'03-botoes': ('O QUE CADA BOTÃO FAZ', [
  ('O que cada botão do app faz mora em docs/APP-BOTOES.md (e o código em docs/APP-COMO-FUNCIONA.md): consulte "botao" com o nome do botão.', 'docs/APP-BOTOES.md'),
  ('A mesma função = o mesmo botão em todo lugar: o + redondo ao lado do título adiciona; criar/editar é na janela de baixo com um "Salvar" (sem × nem "Fechar"; fecha arrastando, tocando fora ou Esc; mudou = pergunta "Sair sem salvar?"); confirmar mantém "Voltar" embaixo do botão vermelho.', 'CLAUDE.md regra 15'),
  ('"›" sai para outro lugar; "⌄" abre ali mesmo; tarefa = janela de baixo.', 'CLAUDE.md regra 16')]),
'04-telas': ('COMO CADA TELA DEVE SER', [
  ('O que está APROVADO mora só no mapa: docs/APP-MAPA.md (a linha da tela) — os retratos do Argus são a planta de hoje de cada tela. Consulte "tela" com o nome.', 'CLAUDE.md regra 2; mapa'),
  ('O aprovado (mesmo não implementado) é a base: a proposta vai por cima sem contrariar nenhum.', 'CLAUDE.md regra 10; dono 25/11'),
  ('Uma tela, um título; etapa = tela própria com "‹ etapa anterior".', 'CLAUDE.md regra 16'),
  ('Tela vazia = ícone + frase + explicação; carregando, erro, sem internet e salvo iguais em todo lugar.', 'CLAUDE.md regras 15 e 17'),
  ('O chat único: a barra presa embaixo em todas as telas, nunca cobre um botão (aprovado 08/12).', 'docs/APP-MAPA.md §1 chat-único')]),
'05-design': ('AS REGRAS DE DESIGN (luxo; o app só escuro)', [
  ('Alinhamento: duas margens e um eixo por bloco; texto pela linha de base, texto × ícone pelo centro; espaços só 8/16/24/32/48; texto nunca quebra nem sai (a letra do grupo diminui).', 'CLAUDE.md regra 14'),
  ('Família inteira: mudar um botão = mudar a família toda, a regra num lugar só.', 'CLAUDE.md regra 13'),
  ('Uma curva e um tempo para todo movimento (respeitando "reduzir movimento"); o mesmo verbo para a mesma ação.', 'CLAUDE.md regra 17'),
  ('Cores: verde certo, vermelho perigo, amarelo atenção, rosa/vinho ação; poucos tamanhos de letra, um conjunto de ícones.', 'CLAUDE.md regra 17'),
  ('Números: G$ 25.000 · US$ 3,79 · 18/11.', 'CLAUDE.md regra 17'),
  ('O app é só escuro e só a letra 1× (as letras maiores são do site).', 'CLAUDE.md regra 18 (dono 01/12 e 02/12)')]),
'06-loja': ('AS REGRAS DA LOJA', [
  ('Nada muda na loja (preço, cupom, publicar, dinheiro, apagar) sem o "sim" do dono pela DIGITAL; conversar, ver, sugerir e explicar nunca pedem; uma digital vale para o pacote e por 5 minutos.', 'robos/COMO-SAO-OS-ROBOS.md §3; mapa §3'),
  ('Os clientes são atendidos sempre pela API, nunca pelo plano do dono.', 'caderno, princípio 6'),
  ('Nunca falar de cliente pelo nome fora do necessário; nunca dado de saúde por nome (da Laulinet os colegas recebem só totais).', 'robos/COMO-SAO-OS-ROBOS.md §3'),
  ('Desconto fora da regra vai ao Titan e ao dono; a Lulinet não decide sozinha.', 'mapa §3, comunicação entre os robôs'),
  ('O oficial só muda com o PUBLICAR do dono; o novo vive no LaFouch Teste (o laboratório).', 'CLAUDE.md regras 6 e 20b')]),
'07-quem-conserta': ('QUEM CONSERTA O QUÊ', [
  ('Obra (o olho do app): o app (src/, www/) — implementa o esboço aprovado, um item da Fila por vez.', 'CLAUDE.md regra 1b; casa.OLHOS_NOMES'),
  ('Vitrine: o site (catalogo, www/loja). Cofre: functions/, as regras do Firebase, a segurança.', 'CLAUDE.md regra 1b; casa.OLHOS_NOMES'),
  ('Traço: os esboços, os estudos e as conferências (nunca src/, www/, catalogo, functions/ nem firestore.rules). Retratos: o conferente (Retrato × Projeto). Oficina: o próprio computador (o plantão, a placa, o Ubuntu).', 'CLAUDE.md regra 1b; .claude/agents'),
  ('Os 8 olhos são as ferramentas do Argus, que é parte da Stella: a sessão é o Argus, uma só.', 'dono 15/12; work/esbocos/sessoes-potenciadas'),
  ('Quem conserta é o Argus: o pedido do dono que as ferramentas não resolvem vai à sessão dele, que reparte entre os olhos, confere e conta. Os outros robôs contam o defeito ao Argus.', 'dono 15/12 12:22 (a ficha do Argus)')]),
'09-vocabulario': ('O VOCABULÁRIO DO DONO (português e espanhol)', [
  ('As palavras que mandam: ESBOÇO, APROVADO, IMPLEMENTAR, PUBLICAR, PARAR — "aprovado" guarda e entra na Fila; "implementar" faz exatamente o esboço.', 'CLAUDE.md regra 6'),
  ('RETRATO = a planta de hoje de uma tela (trava) · PROJETO/PROPOSTA = o esboço aprovado · a PLANTA = Retrato × Proposta, tela por tela.', 'memória 30/11; caderno (a planta e o selo)'),
  ('A MESA = o escritório do Argus (a Reunião) · o LABORATÓRIO = o LaFouch Teste · o OFICIAL = a loja de verdade · o SELO = o ok do Argus para publicar.', 'mapa §3; CLAUDE.md'),
  ('FÊNIX = a sessão pesada que renasce numa conversa nova com o mesmo nome · os OLHOS = as ferramentas do Argus (Traço, Obra, Vitrine, Cofre, Oficina, Retratos, Arauto, Atalho); a sessão é o Argus, uma só.', 'CLAUDE.md regra 1e; casa.OLHOS_NOMES; dono 15/12'),
  ('O dono mistura português e espanhol na mesma frase ("pantalla", "señor", "acá"): entender os dois.', 'robos/COMO-SAO-OS-ROBOS.md §4'),
  ('"Senhor" para o dono; os robôs: Semp, Titan, Elia, Lulinet (a Luna), Laulinet (a Lana), Argus.', 'robos/COMO-SAO-OS-ROBOS.md §1')]),
'10-casos-resolvidos': ('OS CASOS RESOLVIDOS (o que já deu errado e como ficou)', [
  ('Os casos de cada pedido (o que deu certo e errado) se consultam em "casos"; aqui ficam os grandes.', 'memoria/aprende.py'),
  ('A trava das mãos apagava a resposta certa ("Não toquei" no lugar de "9"): consertada em 07/12 — a trava só troca a resposta quando ela anuncia um gesto que não aconteceu.', 'central/vigia.fala_final; c81bd6fed'),
  ('O andamento das sessões vazava em toda resposta ("sem a conferência, não dou o selo"); desde 21/12 o andamento é a ferramenta "andamento" (o que o PC faz agora e como terminaram os últimos pedidos), usada quando a pergunta precisa.', 'cerebro/fonte/ferramentas._andamento (21/12; antes pede_stella._andamento, 08/12)'),
  ('Sem o Claude, o modelo pequeno do PC passava por cima do Groq dizendo ter mais certeza: agora vale o mais forte na ordem da escada.', 'cerebro/escada.soma (08/12)'),
  ('"Não possuo dados sobre sua mãe": a gentileza com pessoas não pede dados.', 'caso mae-apresenta (08/12)'),
  ('"Feito: parei…": o Feito só quando tudo deu.', 'B2, central/vigia.executa (08/12)')]),
}


def caminhos_pagina():
    sys.path.insert(0, casa.cerebro()); from fonte import caminhos
    L = []
    for t in caminhos.telas():
        p = caminhos.plano(t)
        L.append(('%s: %s' % (t, ' → '.join(('a aba ' + a) if k == 'aba' else ('tocar "%s"' % a) for k, a in p['passos'])), 'retratos aprovados (cerebro/fonte/caminhos.py)'))
    return ('OS CAMINHOS (como chegar a cada tela, a partir da barra de baixo)', L)


def defeitos_pagina():
    L = []
    for f in sorted(glob.glob(os.path.join(RET, '*.json'))):
        try: x = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        c = x.get('conhecidos') or {}; tq, md = c.get('toques') or [], c.get('medidor') or []
        if tq or md:
            ex = '; '.join((tq + md)[:2])[:220]
            L.append(('%s: %d nos toques e %d no medidor (gravados %s) — ex.: %s' % (x.get('tela'), len(tq), len(md), c.get('gravado', '?'), ex), 'retrato %s, conhecidos' % x.get('id')))
    return ('OS DEFEITOS CONHECIDOS (aviso, não trava; consertar nas fases — dono 28/11)', L or [('nenhum defeito conhecido gravado', 'retratos')])


def telas_pagina():
    """04 · as telas: as regras fixas + a CONTA do mapa, tirada dele a cada geração (a mesa 08/12: "quantas telas aprovadas tem o mapa?"
    — o modelo pequeno achava o mapa mas não conseguia contar pelos pedaços; o número vira um fato pronto, com a fonte)."""
    ti, L = FIXAS['04-telas']
    try: t = open(os.path.join(casa.raiz(), 'docs', 'APP-MAPA.md'), encoding='utf-8').read()
    except OSError: return ti, L
    i = t.find('\n## 2.'); j = t.find('\n## ', i + 5)
    linhas = [l for l in t[i:j].splitlines() if l.startswith('| ') and not l.startswith('| Tela |') and not l.startswith('|---')]
    nomes = [l.split('|')[1].strip() for l in linhas]
    sup = [n for n, l in zip(nomes, linhas) if 'SUPERADA' in l]
    conta = ('Quantas telas aprovadas tem o mapa: %d telas aprovadas (docs/APP-MAPA.md §2, "Tela por tela", uma por linha (o último aprovado de cada uma; nem todas implementadas)%s. As primeiras: %s.'
             % (len(nomes), (', %d delas superadas (%s)' % (len(sup), ', '.join(sup)[:120])) if sup else '', ' · '.join(nomes[:5])[:300]))
    return ti, [(conta, 'docs/APP-MAPA.md §2, contado por conhecimentos/gera.py')] + L


# DE QUEM É CADA PÁGINA DE REGRAS (10/12, dono: as páginas eram "um manual na gaveta" — o robô só via se pedisse a consulta). A página
# com OFÍCIO é um LIVRO: o cérebro lê uma vez e guarda cada linha como lição daquele ofício, na Memória da Stella (aprende.le_livros).
# Sem ofício = página de CONSULTA (sai do código ou é história: 02 caminhos, 08 defeitos, 10 casos resolvidos), como sempre.
OFICIO = {'01-jeito-de-pensar': 'todos', '03-botoes': 'argus', '04-telas': 'argus', '05-design': 'argus', '06-loja': 'todos',
          '07-quem-conserta': 'argus', '09-vocabulario': 'todos'}


def escreve(nome, titulo, linhas):
    t = '# %s\n_Um conhecimento da Stella (B4). Cada linha diz a FONTE. Gerado por work/stella/memoria/conhecimentos/gera.py — não editar à mão._\n' % titulo
    t += ('_Ofício: %s — livro: cada linha vira lição desse ofício na Memória da Stella._\n\n' % OFICIO[nome]) if nome in OFICIO else '\n'
    t += '\n'.join('- %s  _(fonte: %s)_' % (l, f) for l, f in linhas) + '\n'
    open(os.path.join(AQUI, nome + '.md'), 'w', encoding='utf-8').write(t)


if __name__ == '__main__':
    for n, (ti, L) in FIXAS.items(): escreve(n, ti, L)
    escreve('02-caminhos', *caminhos_pagina()); escreve('08-defeitos-conhecidos', *defeitos_pagina()); escreve('04-telas', *telas_pagina())
    print('ok: %d páginas' % len(glob.glob(os.path.join(AQUI, '*.md'))))
