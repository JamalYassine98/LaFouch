# Plano do Argus novo — em partes (ESBOCO, 24/11/2026 15:58 · espera o dono)
Base: aprovado 15:30 (SEMP · TITAN · ARGUS) e o estudo work/argus/ESTUDO-ARGUS.md (respostas do dono 15:40–15:44).
Regras de cada parte: pasta nova work/argus/, nada copiado de código velho · a pergunta "isto é remendo?" antes de mandar ·
cada parte termina com a autoprova (estrago) passando e com o dono vendo o resultado · a ferramenta velha que a parte substitui
vai para work/obsoletos NO MESMO PASSO · o que não dá para conferir aparece "não conferido", nunca "passou".
Ordem: primeiro o App (prioridade do dono), depois o Site.

## Parte 0 · Chão firme
- Uma porta só para abrir site e app: work/kit/sim.py.
- Aparelhos: faixa por lógica (320 → 2560, celular/tablet/PC, deitado) + o celular do dono (work/argus/aparelho_dono.json) como mais um.
- Loja de teste fixa (peças, vendas, clientes) e relógio parado; cenários: normal, vazio, cheio (dia de evento), sem internet, datas da loja, logado/deslogado, atacadista, biometria (app), cada temática (site).
- Prova: a mesma tela aberta duas vezes sai igual (o que mudar sozinho é ruído, reconhecido sem lista).

## Parte 1 · A planta
- O esboço passa a ser montado numa cópia do app (pasta só de esboço, nunca src/), com as peças de família; esboço com estilo escrito na hora não vira planta.
- Ao aprovar, a planta é gravada: a tela inteira por dentro (o que aparece: texto, caixa, cor, letra, desenho do ícone), as dobras, os dois temas no app, os dados usados, o caminho e o nome da tela, e as ligações de cada botão.
- Ajuste aprovado → planta nova; a anterior vai para work/obsoletos. Planta só muda com linha de aprovação na lista viva.
- Prova: 3 telas (Preços › Regras, Fornecedores, Início) com planta gravada e reaberta igual.

## Parte 2 · O comparador
- Compara o app com a planta, peça por peça, pelo que aparece na tela (não pelo nome do código), com a medida exata escrita uma vez (±1 px, cor oficial, letra).
- Autoprova: toda rodada estraga uma cópia da planta, um defeito de cada família; se não pegar todos, a rodada não vale.
- Sai: titan/compara.py, fichas/, indice.py, lado.py, triagem.py, molde_de_esboco.py.

## Parte 3 · Toques, explorador e cobertura
- Toca em cada botão de cada planta e confere a ligação: ⌄ abre ali, › sai para a tela certa, janela de baixo com Salvar (fecha arrastando, tocando fora, Esc; "Sair sem salvar?"), voltar ao mesmo ponto, vários toques seguidos; gestos (arrastar, rolar com o dedo, teclado subindo). Nunca toca em botão de perigo.
- Mapa de cobertura: toda tela, dobra, janela e estado precisa de planta; "sem planta" nunca passa.
- Código morto: anota o que nunca roda e o que roda sem estar na planta (vai ao dono com foto).
- Mudança sem aprovação: tela diferente sem planta nova trava.
- Sai: roteiro.py, explorador velho, titan.py.

## Parte 4 · O medidor de família (um só)
- Regras 13–17 numa medida só: L1–L4, espaços 8/16/24/32/48, linha ≥ 44 px, mesma função = mesmo botão, telas e links, verbos, números, cores de sentido, uma curva e um tempo (movimento e "reduzir movimento"), estados (carregando, erro, sem internet, salvo, vazio), textos; família inteira (inventário 1 = inventário 2).
- Prova permanente: cada erro pego vira prova fixa.
- Sai: titan/familia.py, medir.py, prova_medidor.py, roteiro.py. (Ajuste 24/11: mede.js, mede.py, mede_prova.py, alin.js, centro.js, olho.js, sobre.js e o "revisa" do kit ainda são usados pelo Argus atual do SITE e pelo kit de esboço — saem na Parte 7, quando o setor Site do Argus novo assumir; tirar antes deixaria o site sem porteiro.)

## Parte 5 · Setor App (a porta do app)
- Modos do app: claro E escuro · as 3 letras do app (1×, 1,15×, 1,3×) · com e sem biometria · a faixa de aparelhos + o Xiaomi 13T.
- Emulador Android do GitHub a cada publicação: fotografa as telas mexidas (com as barras de cima e de baixo do APK) e compara com a planta.
- Etapas da porta: tests/run.py (lógica) · provas de segurança da NUVEM (só roda) · lentidão com loja cheia · prova com uma versão antiga do app (tem de falhar nos erros conhecidos).
- Selo: o Argus grava um selo com o número do commit; o publicar do app recusa sem ele. Commit da APP que mexe em planta trava.
- Sai: work/kit/base_app.py, work/s435/varredura/aprovados.py, work/s349/ap.py (o gabarito por cima), o resto de work/titan/.

## Parte 6 · Plantas do app (em lotes)
- Um esboço consolidado por tela (com todos os aprovados dela), montado na cópia do app; o dono aprova em lote, de manhã (regra 3b); cada um vira a planta.
- Enquanto uma tela não tem planta aprovada, o Argus mostra "sem planta" para ela.

## Parte 7 · Setor Site (a porta do site)
- Modos do site: só claro + TODAS as temáticas e também SEM temática (evento vazio), que é o normal · letra do Android 1×, 1,1×, 1,2× · PT e ES · logado e deslogado · cupons (tentando burlar) · carrinho · selos · internet fraca. (SITE 24/11 21:06: as provas de hoje forçam temática e isso escondeu as camadas transparentes desde 20/11.)
- Segurança de verdade: as provas da NUVEM rodando no emulador da nuvem (tentativas proibidas têm de ser barradas; na dúvida, trava).
- Selo no build do site. Plantas do site em lotes, como na Parte 6; a base da 1ª planta do site NÃO é o site no ar (quebrado desde 20/11): é o original de 19/11 (catalogo ef883de) + os aprovados depois dele (SITE 24/11 21:06).
- Sai: work/fiscal/argus.py, fiscal.py, conhecidos.json, base_visual.json, diferencas-aprovadas.txt, o s430 no papel de porteiro (o Hoje × Proposta dos esboços passa a usar o comparador do motor).

## Parte 8 · Entrega
- Relatório: uma foto por tela com o erro marcado + vídeo do toque que falhou; resultado entra sozinho no docs/STATUS.md; a ESBOCO recebe as fotos para o "OK ESBOCO".
- Ponte app × site: o mesmo produto com o mesmo preço, estoque e foto.
- Rodada rápida (só o mexido + autoprova) a cada passo da implementadora; rodada completa antes de publicar, com limite de tempo.
- CLAUDE.md: regras 20 e 21 passam a citar o Argus novo e o selo (texto para o dono aprovar, reescrito no lugar, sem emenda).

## Parte 11 · Limpeza protegida e o selo obrigatório no GitHub (dono 30/11 09:32: "sim" — direção e ordem; proposta IDEIAS)
Por quê: a limpeza de 19/11 e a do site (29/11, 650 linhas) apagaram código essencial; o selo existe mas ninguém o OBRIGA (main sem proteção, conferido 30/11 09:23). Nada aqui é robô novo: cada peça entra no lugar que já existe (regra 12c).
- **11a · limpeza.py FASE 2 (mesmo arquivo, mesma catraca):**
  · o que o commit APAGA em src/, www/, catalogo e functions/ é cruzado com a cobertura do explorador (o que RODOU em alguma planta) → apagou código que roda = FALHA (sem selo);
  · todo corte precisa estar na LISTA DE CORTES aprovada pelo dono ("sai", com a foto de onde veio — regra 12d); corte fora da lista = FALHA;
  · nº de testes (tests/run.py e provas do Argus) só pode subir;
  · commit que apaga exige o ramo backup-AAAA-MM-DD-antes-<assunto> existente e conferido (abre e roda) — regra 8.
- **11a FEITA (ESBOCO 30/11 ~10:15):** `motor/limpeza.py` FASE 2 (`confere_fase2`), etapa nas portas do app e do site; cobertura do explorador guardada por commit (`dados/cobertura_app.json`, relógio de verdade); lista de cortes = linhas da lista viva com `DONO: SAI \`nome\``; backup = ramo `backup-AAAA-MM-DD-antes-<assunto>` no GitHub com o publicado e sem o corte, que monta; corte não mexe nos Retratos no mesmo commit; catraca dos testes (tests/run.py e provas). As bordas inteiras entraram na limpeza.py (item 6; `motor/bordas.py` saiu). Prova `provas/parte11a_limpeza_fase2.py` 11/11. Falta: o site não tem cobertura → apagar função do site trava até o explorador do site (fatia 11a-2).
- **11b · selo obrigatório (a "ligação no publicar" da Parte 8, nunca feita):** o selo passa a ser publicado junto do commit (forma a desenhar: marca no git / arquivo que o GitHub lê) e uma verificação do GitHub recusa o push no main sem selo do MESMO commit. A proteção do main só é ligada pelo DONO, e só DEPOIS que a verificação existir e for provada (ligar antes trava todas as sessões).
- **Telas iguais antes e depois:** já existe (plantas + comparador) — não se escreve de novo.
- **Ordem aprovada:** (1) travas 11a e 11b, com prova cada uma · (2) implementar família por família na ordem da Fila — cada família entra no novo, os desvios D dela são consertados no mesmo passo e o código velho dela sai, tudo com selo · (3) varredura final: o que sobrar sem dono vai ao dono como "sai ou fica", com foto, e sai em fatias com selo.
- **Respostas da ESBOCO (30/11 09:35) — no plano; 11a FEITA pela ESBOCO 30/11 09:45 (commit 7bc694da, prova parte11a 11/11):**
  · a cobertura hoje é SÓ do app.js; para a 11a valer no site, o MESMO explorador abre o site (mesma função, outro setor) e junta a cobertura de lf-site.js, lf-i18n.js e lf-mochi-datas.js;
  · a cobertura é medida no relógio DE VERDADE (nunca com o tempo de mentira da foto), senão código de temporizador parece morto — vira prova;
  · motor/bordas.py (catraca de bordas de 30/11) muda para DENTRO da limpeza.py como item 6 (um lugar só);
  · commit que apaga código não pode regravar plantas (planta.refotografa) no mesmo commit — a planta não pode "lavar" uma limpeza;
  · 11b sem arquivo paralelo: o selo.py, ao gravar o selo, publica o STATUS DE COMMIT do GitHub "argus/selo" (success) no mesmo commit — é o que a proteção do main lê ("require status checks"); a regra 21 muda só a ordem: commit → push num ramo de passagem → porta completa → status → push no main (texto novo da regra para o dono aprovar, reescrito no lugar);
  · prova antes de o dono ligar: num ramo de TESTE protegido, commit sem status é recusado e com status entra;
  · ordem: 11a → 11b → depois a troca de nome Retrato/Projeto (para não mexer duas vezes nos mesmos arquivos).
