# As ligações soltas do cérebro da Stella (estudo da TRACO, 18/12 — só leitura, nada mudado)

Pedido do dono: "tem ligação solta. Preciso de um fluxograma do que tá errado. Estude o cérebro inteiro da Stella e pegue também o circuito dela."
O circuito de referência: `work/esbocos/sessoes-potenciadas/circuito.png` (a parte "as peças no caminho de uma frase").
O fluxograma: `fluxograma.html` (nesta pasta; publicado como página).

**Como foi lido:** três ajudantes leram por inteiro vigia.py, aprende.py, o intelecto (maior, modelo, juncao, porta, regua), escada.py,
pede_stella.py, ferramentas.py, confere.py, estudo.py, central/estuda.py, ciclo.py, plantao.py, lugar.py (treina.py e cotas.py em partes).
A TRACO conferiu no código e nos arquivos do PC (`D:\LaFouch\Stella\central\aprendizado`) cada item que foi para o fluxograma.
**Não feito:** nada testado ao vivo; só os dados do Argus; escada.py 1–424 e trabalho.py não lidos.

## A conclusão
A IDA funciona (entende → memória → escada → resposta). A VOLTA (aprender) está cortada em três pontos: 10, 5/13 e 2.

## As 14 do fluxograma (endereço · como foi conferido)
1. A dúvida nem sempre sobe — `aprende._achados` 491–499: `if f: return …`; sem ficha do intelecto, o laço das palavras continua e a `pronta` pode responder. (lido)
2. A reescrita pelo Groq — `vigia.no_jeito` 205–220, `aprende.no_jeito` 688–700, `_mapa_licoes` 98–100; no PC 29 lições `de: ficha` (28 provadas); o caso sai com degrau 'Memória' (vigia 327). (lido + contado)
3. O `falta` jogado fora — `aprende.pronta` 660 devolve `{'resposta': None, 'falta': …}`; `vigia.atende` 326–327 só olha `crua` e `resposta`. (lido)
4. A personalidade vai ao motor em toda conversa — `pede_stella._ficha` 77 → a pergunta de toda conversa (283). (linha conferida)
5. A resposta boa do motor não ensina — depois do motor só há `ap.caso` (vigia 374) e `aprende_do_uso` (375: 3 iguais + cortesia ou resposta viva, aprende 860–892). (lido)
6. A conferência do de cima só anota — `escada._audita` 522–527 e `_confere_degrau` 620–623: `_anota(ok/subiu)`; a resposta de quem conferiu não vai a lugar nenhum. (lido)
7. A resposta da sessão não vira caso — `.caso(` só em vigia 374 e `.lembra(` só em vigia 383 / aprende 142; a entrega da sessão (vigia `chama_olho`, ponte `fecha_pendentes`) não passa por eles. (grep conferido; o caminho da sessão: lido pelo ajudante)
8. A reclamação depende do `_ULTIMA` — aprende 594 (dicionário do processo; 6 usos, nenhum grava); `desaprende` 900 volta None calado depois de religar ou no outro corpo. (lido)
9. O "bom" não guarda a resposta — `aprende.veredito` 192–205: a frase vira nome da ficha (só com gaveta), o placar da escada e o `resolve`; o texto da resposta não vira lição. (lido pelo ajudante; linhas vistas)
10. O Estuda nunca rodou — `ciclo.passo` 223: `if not s.get('pode', 0) > 0: return nao(estudo.SEM_SIM)`; `cotas.sobra_estudo` 323–354: só nos DIAS_FINAIS = 3, com crédito sobrando e `dono == 'sim'` (ou 24 h sem pendência); a página `sobra-<ciclo>` só é LIDA (cotas 310; grep em work/stella, tools, functions, src). No PC: 4.683 itens, `tentativas > 0`: 0. (lido + contado)
11. 4.121 itens 'duvida' (da colheita) — `estudo.junta_colhido` 357; `escolhe` só pega 'fila'; nenhum leitor. (contado; leitor: grep do ajudante)
12. 168 itens 'dono' + 19 lições 'pendente' (12 de 08/12) — ninguém lista ao dono; `aprende.decide` só age com "aprova/recusa". (contado)
13. O "nunca viu respondido bem" não entra — `estudo.lista` 184–224 só olha ruim/misto, repetiu, estranho, hesitou e "não sei". (lido)
14. A aula que a escola não lê — `ensina_gaveta` soma `aulas` em qualquer ficha (aprende 242, 245); `treina._da_conversa` 46 só lê `de == 'colheita' and situacao`. (linhas conferidas)
· Só no PC: `ciclo.motivos`/`passo` só o plantão chama (plantao 602–604); a nuvem só roda `conversa_guardada`.

## Menores (dos ajudantes; NÃO conferidos pela TRACO)
- `maior.interpreta` sem chamador, mas o docstring de `_do_intelecto` ainda diz que ele lê primeiro.
- `maior.monta` devolve (fala, tipo) e as peças usadas; a memória só usa a fala; `_usou`/`_ULTIMA` apontam para a 1ª peça sorteada, não para o que foi dito.
- `pronta` devolve None em 7 pontos sem dizer o motivo; `_do_intelecto` e `_intelecto_monta` engolem qualquer erro sem registro.
- A mesma leitura do intelecto é pedida 5 vezes por mensagem (a 1ª dentro do veredito, vigia 310).
- `quem` (dono × cliente) não é passado por ninguém: `atende` não tem o argumento; a consulta pedida pelo motor vai sem `quem` (ferramentas 139 devolve '').
- `vigia.py:310` a variável `ruim` nunca é lida; o caso sem certeza fica sem `degrau` e o veredito não ensina a escada; `c['juntou']` e `gasto` gravados sem leitor; `escada.anota_pc` sem leitor e contado como erro no placar.
- `pede_stella._ficha` roda duas vezes por mensagem (os usos contam em dobro); `no_jeito` chama `soma` sem `compara` (infla o placar).
- A lição do estudo (`de: stella`) não tem `resposta`: nunca responde direto.
- `estudo.faz_frase` sem alimentador; `tudo=True` sem chamador; `ciclo.json` e `estudos/registro.jsonl` gravados sem leitor.
- Duplicados: `estudo.NAO_SEI` × `aprende._NAO_SOUBE`; a regra dos 60% em pede_stella 149–152 × `confere.tem_fonte`; `sem_nome` × aprende 877.
- Comentários que não batem com o código: plantao 435/604, ciclo 29–36, aprende 348/847, estudo 418.

## O QUE FOI CONSERTADO (TRACO 18/12, ordem do dono: "aplique as correções no código. SEM EMENDOS, utilize o que já existe")
Backup: ramo `backup-2026-12-18-antes-ligacoes-soltas`. Commits f5e696820 e ef7e7f38d. No PC desde 11:59 (commit ef7e7f38d2).
- **2** · saiu a reescrita pelo motor (vigia.no_jeito, aprende.no_jeito, _crua, crua/texto_cru, de_colhida): a colhida é peça do Intelecto.
  As 29 reescritas saíram da memória (97.887 → 97.858 lições; de=ficha: 0; as 29 originais valendo). Cópia antes:
  `D:\LaFouch\Stella\central\aprendizado\copias\licoes-antes-tirar-reescritas-2026-12-18.jsonl` (conferida igual, 97.887 linhas).
- **8** · o caso guarda a lição que respondeu (`caso['licao']`); `desaprende(robo, caso)` a desfaz mesmo depois de religar.
- **1** · `maior.gaveta`: False = leu e não escolheu (sobe) · None = não leu (a reserva das palavras). `aprende._achados` não deixa as
  palavras escolherem o que ele leu e recusou (`_le_o_maior`; as ordens de trabalho, que ele não lê, continuam pelas palavras).
- **3** · o fato que faltou vai ao registro da conversa.
- **9** · o elogio que o INTELECTO leu ensina a resposta do motor (`aprende_do_uso`: o "bom" vale pelas 3 vezes; número nunca; o elogio
  lido só pelas palavras não cria memória — "Argus, tudo certo?" tem "certo"). Só age com o maior ligado (o PC).
- **14** · `aprende.na_escola`: a aula só conta nas fichas que o treino lê (uma regra, dois usos).
Provas: aprende 186/186 (eram 180) · estudo 74/74 · ciclo 28/28 · cerebro 35/35 · chat_pc 28/28 · casos 15/15 · argus_obedece 27/28 (a falha antiga).
NÃO visto ao vivo: nenhuma conversa do dono passou pelo código novo ainda.
Sobrou no PC (não apaguei): `aprendizado\licoes.jsonl.novo-12552-20564` (31 MB), resto da 1ª tentativa da limpeza, que parou sem gravar.

## O QUE FALTA E POR QUÊ
- **10 · 11 · 12 · 13 (o Estuda):** destravar o estudo GASTA crédito do Claude (regra 23: só com o dono) e o "sim" e as pendências precisam de
  um lugar para aparecer ao dono (tela do app = a sessão do APP, com esboço). O 13 precisa do nome da situação que o motor dá.
- **4** (a personalidade no motor que pensa): decisão do dono (quem dá o jeito quando a memória não sabe).
- **5** pelo silêncio (sem elogio): entra pelo Estuda (13).
- **6** (a conferência do de cima joga fora a resposta certa) e **7** (a resposta da sessão não vira caso): a estudar por dentro (escada 1–424 e trabalho.py não lidos).

## A LIGAÇÃO 10 — O ESTUDA SEGUE A HIERARQUIA DO PLANO (TRACO 18/12 à tarde; as palavras do dono)
"mas ela já não tem a hierarquia de plano do claude?" · "Vamos mudar por algo mais flexível" · "essa trava perdeu o sentido" ·
"Quanto mais a stella estudar, MENOS eu gasto do claude" (sem marca no plano: decisão dele).
- `escada.SO_PLANO`: o uso 'estudo' paga só pelo plano da semana (livre = estuda; cheio = o degrau é pulado; nunca os créditos nem a reserva).
- `estudo.aberto()` = `escada.plano_livre()`. `ciclo.passo`: fila + dono parado + placa livre + plano livre.
- Saíram: `cotas.sobra_estudo`, `resposta_sobra`, `pendencias_do_dono`, `_proximo_ciclo`, DIAS_FINAIS/FOLGA_RITMO/ULTIMO/ESPERA_H, a cota
  `estudo_claude_usd`, `pendencias()` dos cadernos; `estudo.orcamento_claude`, `gasto_estudo_hoje`, `SEM_SIM`, `tudo`, `pagos`, `gasto_usd`;
  `ciclo._SOBRA`. (tools/regras-teste.py ainda lista `estudo_claude_usd` nos campos das cotas: é da COFRE, não mexi.)
- Provas: estudo 72/72 · ciclo 22/22 · cotas 38/38 · plantao 152 com as 2 falhas antigas · aprende 186/186 · cerebro 35/35 · escada 23/23.
- NÃO visto ao vivo: o Estuda nunca rodou de verdade; no PC ele começa sozinho quando o dono para, a placa está livre e o plano está livre.
  Parar: "Stella, para os estudos" no chat.
- Combinado com o dono e AINDA NÃO FEITO: a caixa "SEM SENTIDO · SPAM" na porta dos clientes (no app do dono nada se corta); as 168
  perguntas "para o dono" e as 19 pendentes (onde aparecem); 11 e 13; 6 e 7 (lidas, o como está acima nos relatórios).
