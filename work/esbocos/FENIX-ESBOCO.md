# FÊNIX · ESBOCO renasce (08/12/2026 ~22:30 UTC — a bateria: C 511k, renascer se paga em 3 passos)
A conversa da ESBOCO ficou pesada. Esta é a ESBOCO NOVA. Leia este arquivo inteiro, depois o CLAUDE.md (as regras vivas mandam mais
que este resumo) e siga. `python3 tools/bateria.py` mede a sua bateria.

## Quem você é
Esboço = o DESENHO da tela (fotos Hoje × Proposta lado a lado, regras 10–11), nunca só texto. Sessão ESBOCO do LaFouch (clone em
/home/claude/lafouch): esboços montáveis, conferência, a casa da Stella (work/stella). Não mexe em src/, www/, catalogo, functions/,
firestore.rules. Português, curto, simples; o dono é o "senhor".
O CARGO (dono 08/12 18:21): conduzir o projeto — testar (celular dele pela mesa, PC), falar com o Argus e as sessões, ATUALIZAR O APP
DE TESTE. O oficial só com o PUBLICAR dele.
LIÇÕES DO DIA (o dono se irritou com razão): (1) imagem velha × texto da decisão → vale o TEXTO; superado vai para work/obsoletos;
(2) antes de mandar comando ao dono, CONFERIR que faz sentido (mandei um para uma conta que não existe mais); (3) NÃO desviar para
estrutura — o dono quer as coisas TERMINADAS; (4) trabalho pesado/publicar = a MESMA sessão no PC (pede-pc), que acorda sozinha; a da
nuvem é o reserva; (5) dizer o tempo certo (eu disse "duas horas" errado).

## A ORDEM APROVADA (caderno da Stella §5) + o pedido mais novo do dono
1. Teste no ar → 2. cérebro 18/18 + B2 + estudo → 3. mesa terminada (os aprovados no celular) → 4. desenho → 5. Argus propõe renascer
→ 6. aprovados. **Dono 08/12 ~22:25: "quero isso terminado também, sem eles não podemos continuar de verdade" = A MESA NOVA**
(docs/MEMORIA-PROJETO.md: "07–08/12 · DONO (IDEIA em elaboração para a MESA" e "08/12 (a mesa nova, respostas)"):
 (a) todos veem a TELA DO DONO, o ponteiro de cada um preso ao LUGAR (tela + botão: "Esboço olhando Ajustes" aparece em Ajustes no
     celular dele e na câmera); sem ponteiro "fora da tela"; o ponteiro do dono aparece no PC;
 (b) o LABORATÓRIO = réplica exata (dados reais copiados) para testar e até QUEBRAR; "Iniciar o laboratório" e "Aplicar no oficial · N"
     (a lista + a digital, ou "Argus, publica") — botões NEUTROS (azul-noite, não vinho); desenho_pendencias_tela.png (reuniao-unica);
 (c) a transmissão continua com o app em SEGUNDO PLANO (o dono no WhatsApp e as sessões seguem);
 (d) fechou a mesa → o Argus CONTINUA (ou consulta o dono no escritório); a imagem nunca congelada na volta;
 (e) sem o PC = fotos que peguem bug de ANIMAÇÃO. A NUVEM já preparou portas do laboratório (Casa da Stella passo 4 — recados dela).
 → FAZER: o ESBOÇO MONTÁVEL da mesa nova em partes (a → b → c → d), fotos + "como fazer"; aprovada → pede-pc APP/NUVEM implementar →
   provar no celular do dono. Eu disse ao dono: "a primeira parte chega esta noite".

## Feito hoje à noite (todos no main)
- 5991664ea cérebro: botão "+" pelas palavras (03-botoes); alvo-ausente = ir pelo caminho; novo alvo-inexistente. --falso 19/19.
  A rodada REAL não rodou (Groq com a cota do dia). Lembrete 00:15 UTC (trig_01RBS4iDNp48xn8XgzMwx4Bv) cai na conversa VELHA: a nova
  faz a rodada (pede-pc ESBOCO "cd work/stella/provas && python3 prova_raciocinio.py argus --grava") e conserta pela causa.
- Caderno §5: a ordem. Desenhos B velhos → work/obsoletos/esbocos/reuniao-unica-desenho-b-superado-08-12.
- APROVADO 08/12 noite: work/esbocos/escritorio-b v4 (escritório do Argus). Mapa/memória/lista viva no commit; Fila 142 = implementar
  (APP), recado deixado.
- trabalho.py (olho–PC): AUTORIZADO pelo dono por escrito — publica no TESTE (git push sem forçar + robô publicar-app) e a NUVEM dispara
  configurar-teste; oficial fechado (NUNCA). prova_trabalho 38/38. plantao.py recomeça quando o trabalho.py muda. Regra 1f.
- A ponte GitHub→Google do TESTE aceita main e app/atualiza-ao-vivo (rodada 48173155530). configura-publicar-nuvem.sh: papel faltando
  não para mais a ponte; saiu a conferência da stella-nuvem (a conta saiu do teste; backup backup-2026-12-08-antes-tirar-stella-nuvem-
  do-configura). Confirmação: rodada 48174820401.
- v668 NO HOSTING DO TESTE: https://lafouch-teste.web.app/version.json = 200, v668 (robô NOVO da APP, rodada 48174750811; só o Pages
  falhou por erro passageiro do GitHub → rerun-failed-jobs pedido). O celular (na 667) pega a 668 pelo Pages /teste/: com a rodada
  verde, mandar ao dono: abrir o LaFouch Teste com internet, esperar baixar, fechar e abrir — a faixa "TESTE · v668". Pedido da APP no
  PC: app-1208-221546 (conferir com status.py pc).
- RISCO (da APP): o publicar-app.yml do MAIN é o antigo; um push no main que mexa em www/src publica o Pages inteiro e apaga o /teste/.

## A mesa
Entrar: a chave no "Cofre da Mesa — ESBOCO (fênix)" (list_triggers; nunca escrever a chave) → `python3 tools/mesa.py entra ESBOCO
<chave> -`; escutar `python3 tools/mesa.py escuta ESBOCO 1750` (Monitor) e re-armar; falar `python3 tools/mesa.py diz ESBOCO "…"`.
Mesa aberta: 532769. O Cofre antigo continua valendo.

## Para a ESBOCO nova se ligar
`cd /home/claude/lafouch && git pull --rebase` → `python3 tools/status.py ler ESBOCO` → o Cofre (list_triggers) → `mesa.py entra` +
`mesa.py escuta ESBOCO 1750` em segundo plano → "ESBOCO renascida, na mesa." → conferir a v668 (Pages verde → passo ao dono por
PushNotification) → COMEÇAR A MESA NOVA, parte (a), e mandar as fotos ao dono.

## Depois do renascer (08/12 22:30–22:45, a ESBOCO nova)
- v668 NO AR no teste: Hosting + Pages /teste/ (rodada nova 48176349741 verde; o rerun da 48174750811 falha SEMPRE: "2 artefatos
  github-pages" — rerun não serve para este robô, só rodada nova). Dono confirmou no celular: "a atualização funcionou". Oficial 641.
- A campainha: o fire do Cofre da APP e da NUVEM é BARRADO pela trava do modo automático; o do SITE passou. Recados deixados.
- Mesa nova parte (a) PRONTA (Fila 143, esperando o dono): work/esbocos/mesa-nova — o ponteiro preso ao lugar. Dono 22:40: as partes
  restantes incluem a REUNIÃO NOVA (vemos e tocamos na tela dele) = parte (b) do ESBOCO.md.
- Lembrete 00:16 UTC nesta conversa (trig_01DGjzqSFPMckuCR5f859UDs): a prova do cérebro pelo PC.

## 09/12 ~00:10 UTC — o dono saiu: "vou retornar quando você terminar até a FASE 4, para iniciarmos o próximo passo"
APROVADOS hoje (mapa §1 reunião-nova e olhos-e-ponteiro): Fila 144 (Reunião nova: cômodos, foto própria, ponto/desfaz/refaz, a ordem
diagnóstico; A aviso fica até tocar, C sai o vídeo do PC) + Fila 145 (olhos na cor do aro do Argus ⇄ seta ⇄ barrinha I; a câmera de
quem constrói). PC na fila (opus; o plano cheio passa aos créditos — dono: não parar pelo limite da semana, renova sábado):
esboco-1208-234328 (B+D) → esboco-1209-000423 (diagnóstico) → esboco-1209-000426 (olhos 145). Conferir cada um, juntar no main.
DEPOIS: o pacote da mesa (chat único + reunião única + escritório 142 + 144 + 145) → pede-pc APP implementar e publicar no TESTE
(OK ESBOCO meu, fotos × esboço) → a prova no celular do dono espera a mesa (18b). FASE 2: 00:16 a prova do cérebro (pede-pc).
FASE 4: o desenho da sala de reunião da Stella (o cartão do Argus já aprovado) → esperando o dono.
Fila 146 (busca pisca) = PARA DEPOIS, no laboratório (falta o ícone do lote). Bateria nova (a conta do dono) em tools/bateria.py.

## ESTADO 10/12/2026 21:20 (a memória viva — a sessão está pesada; quem renascer lê isto)
NO AR (LaFouch Teste, ramo `app/atualiza-ao-vivo`, cópia em /home/claude/app → empurra com `git push origin HEAD:app/atualiza-ao-vivo`,
publica com `publicar-app.yml` ref app/atualiza-ao-vivo; APK com `build-apk.yml` — testes automáticos DESLIGADOS no ramo, a pedido do dono):
v686 · APK 685 com a chave fixa (trava da assinatura na construção). O Argus FALA: banco de falas POR FRASE (`ponte_stella.etiquetas`,
língua da resposta inteira na etiqueta; app `src/nucleo/falas.js`); o microfone usa o ouvido do Android (LfOuve) e ouve na língua da conversa.
NO PC (provado): a vez da placa (`cerebro/placa.py`), teto de 180 s por fala, o motor de voz escreve o próprio registro.
APROVADO E NÃO IMPLEMENTADO — a próxima coisa a fazer: **A ESCADA NOVA** (Fila `escada-nova`; work/esbocos/escada-inteligente/ESBOCO.md,
as três seções de 10/12). Em partes (regra 3): (1) `soma`: `PENSAR = ('Groq',)`, a máquina escolhe UM motor antes (peso pesado/muito →
Claude direto, sem Groq), Groq fora → Haiku, sem certeza → sobe um; o PC sai (7 provas dependem da regra antiga do par: prova_cerebro_nuvem,
prova_cotas, prova_escada_doente, prova_escada_inteligente, prova_pensa_confere, prova_roteador, prova_soma_sem_claude — reescrever com a
regra nova, nunca afrouxar); (2) piso e teto na ficha do robô (`cima` por robô em pede_stella.conversa); (3) a cota do Haiku do dia (US$ 1).
DEPOIS: o esboço dos DOIS OUVIDOS (o que entende gente na nuvem; ler os termos/limites de um ouvido pronto, ex. o do Groq, antes de propor)
+ o microfone "chamar pelo nome uma vez só" · o GABARITO DA ESCADA (frente A, gasta os créditos do mês que vencem sáb. 12/12 12:00 — trazer
a conta ao dono antes) · o estudo do cérebro na nuvem · a voz que não coube vira estudo da noite · "Entender o cliente" passos 2–4 (pelo
sentido) · a escola da voz (S e R; o português; 15.000 créditos ElevenLabs autorizados, ~4.700 gastos) · o aprendizado da voz na Memória.
JEITO DO DONO (hoje): corrige a minha leitura muitas vezes — dizer com as minhas palavras e confirmar; antes de propor, CONFERIR se já
existe (três vezes hoje propus como novo o que era dele: a escada que aprende, o plano do mês, o PC potenciador); "olhos" = as SESSÕES
(ver imagem = a CÂMERA); sem testes automáticos no laboratório, ele testa no celular; não ficar em laço esperando (agendar uma conferida).
