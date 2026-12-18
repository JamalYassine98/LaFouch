# "Uma não brigar com a outra" — dois gravando a mesma memória (elaboração da TRACO, 18/12; NADA implementado)

## As palavras do dono (18/12)
"Aí que você se engana, é fácil de corrigir, é só uma não brigar com a outra e aqui podemos elaborar facilmente este problema. […]
Vamos apenas elaborar, SOMENTE ELABORAR." · 18/12 15:07: "Vamos pela sua ordem."

## O que acontece hoje (lido em base/guarda.py e memoria/aprende.py em 18/12)
- Cada caderno da memória (lições, fichas, casos, a fila do Estuda…) é gravado INTEIRO: quem quer mudar uma linha lê tudo, muda e manda tudo
  (`aprende._grava(nome, linhas)` → `guarda.grava`; `aprende._soma` = ler + somar + gravar em dois passos). 46 lugares gravam assim.
- A trava que existe (`guarda._TRAVA`) vale dentro de UM programa. Quem grava são vários: a conversa (o vigia), o plantão (o Estuda sozinho),
  um estudo pedido ao PC, e o corpo da nuvem quando o PC está desligado.
- A briga: A lê · B lê · A grava · B grava → o que A escreveu some, sem aviso. O mesmo com a cópia "por mandar" (a máquina que ficou sem
  internet manda a cópia dela POR CIMA do que a nuvem recebeu enquanto isso — guarda.le, o trecho do `.por-mandar`).
- NÃO MEDIDO: quantas vezes isso já aconteceu de verdade (não há registro de perda; só o desenho permite).

## Os dois jeitos de não brigar
**A · Pela vez (a proposta).** Quem grava diz à nuvem "só aceite se ninguém mexeu desde que eu li". A nuvem já dá a hora de cada página
(o CARIMBO, que a guarda usa desde 12/12 para não baixar o caderno inteiro) e aceita essa condição no próprio pedido de gravar. Se alguém
mexeu, a guarda lê de novo, refaz a mudança em cima do que está lá e tenta outra vez. Ninguém espera ninguém; só repete quem chegou atrasado.
- Um lugar só: `guarda`. Nasce UMA porta, `guarda.muda(col, doc, arq, mudanca)` (ler + mudar + gravar na mesma vez); `acrescenta` já tem
  esse formato e passa a ser ela. `grava(linhas inteiras)` SAI no mesmo passo (regra 12d): os 46 lugares passam a dizer a mudança
  ("tira esta", "soma esta", "troca esta"), não o caderno inteiro.
- A cópia "por mandar" deixa de ir por cima: ela guarda AS MUDANÇAS que faltou mandar e as refaz na nuvem quando a internet volta.
- Dentro da mesma máquina (dois programas no PC) a mesma condição resolve: a nuvem é o juiz da vez. Sem internet, os dois programas do PC
  ainda poderiam brigar na cópia — aí entra uma trava de arquivo ao lado da cópia (a mesma porta, sem lugar novo).

**B · Cada um mexe só no que é seu.** Cada linha vira um documento próprio na nuvem; quem muda uma lição manda só ela. Acaba a briga pela
raiz, mas muda o formato de tudo (98 mil lições = 98 mil documentos; ler a memória inteira fica mais caro e mais lento; o carimbo por
página, feito em 12/12, deixa de servir). É refazer a guarda.

## Por que a A
Usa o que já existe (o carimbo), fica num lugar só, e o formato da memória não muda. A B é mais limpa no papel, mas custa refazer a guarda
e a leitura — e a leitura rápida da memória foi o que deu trabalho para acertar em 12/12.

## O que eu não sei / falta medir antes de implementar
1. Quanto custa a vez perdida: se o Estuda grava uma lição a cada minuto e a conversa a cada frase, quantas repetições por hora (deve ser
   quase zero; medir com a prova de dois programas gravando juntos).
2. As mudanças que não sabem se refazer sozinhas: "gravar a lista que eu limpei" (as limpezas) precisa virar "tirar as que têm tal marca".
   Conferir os 46 lugares um a um.
3. A cópia por mandar com mudanças guardadas: o formato dela.
4. O corpo da nuvem (PC desligado) usa a mesma guarda? Lido que sim (`STELLA_TRABALHO`), não rodado.

## A decisão do dono
A (pela vez) ou B (cada um no seu)?

## DECISÃO DO DONO — 18/12 15:27: "Então A" (pela vez)
Fica a A. Ainda é elaboração (ele pediu "SOMENTE ELABORAR"): implementar espera a palavra dele e as medidas da lista acima.

## IMPLEMENTADO — A PORTA E O PRIMEIRO QUE GRAVA POR ELA (18/12 20:4x; dono: a ordem "1 a trava dos dois gravando")
- **A causa do que desfez a limpeza das 170 (lida no código):** `estudo.estuda` lia a fila UMA vez e a gravava INTEIRA a cada item, por
  horas. A limpeza feita às 15:28 foi coberta pela fila velha que ele segurava.
- **A porta:** `guarda.muda(col, doc, arq, mudanca)` — quem muda diz a MUDANÇA; a guarda lê o que há agora, aplica e grava dizendo à nuvem
  "só aceite se a página ainda tiver a hora que eu li" (`Firestore.grava se=` → `currentDocument.updateTime`); se outro gravou
  (`OutroGravou`), lê de novo e refaz. A hora usada é a da LEITURA (não depende de a mudança ser rápida). `aprende._muda` e `estudo.muda`.
- **O primeiro a usar:** o Estuda — a cada rodada lê a fila de agora e devolve SÓ o item que estudou; o item que saiu no meio não volta.
- **Provas:** prova_cerebro_nuvem 34/34 (4 casos novos: a limpeza de um e o item do outro ficam os dois; outro grava no meio da vez; a
  mudança que não muda nada; sem a nuvem) · prova_estudo 72/72 · prova_aprende 180/180.
- **NÃO conferido:** a nuvem de VERDADE recusar a hora velha com o aviso que a guarda espera (confere_vez.py, a rodar no PC numa página de
  rascunho). Se o aviso vier diferente, a mudança cai no jeito antigo (grava por cima) — não quebra, mas não protege.
- **Faltam:** os outros que leem e gravam o caderno inteiro (os ~46 lugares do `aprende._grava`; a fila no ciclo, no `junta_colhido` e no
  `mudou`): são leituras e gravações de milésimos, a janela é pequena, mas existem — passam para o `muda` aos poucos, começando pelos da fila.
  Sem internet, dois programas do PC ainda podem brigar na cópia. Se a vez falha no meio de um caderno de várias páginas, ele pode ficar
  com uma página de cada (raro; a ver).
- **Sem função repetida (aviso do dono 18/12 20:5x):** `guarda.acrescenta` (pôr linhas no fim) já fazia "ler + somar + gravar" com a trava de
  dentro do programa — passou a ser o `muda` (uma mudança: somar no fim); `aprende._soma` idem. Ficou UMA porta de mudar o caderno.
- **A conferência na nuvem de verdade:** a página de rascunho deu 403 — as regras da nuvem só aceitam os cadernos da memória (casos, licoes,
  assuntos, estudo, placar, saude, mapa). Refeita para regravar o MESMO conteúdo no caderno "casos" (parado desde 14/12), com a hora
  velha e depois com a certa. **Consequência para a folha:** um caderno novo para ela pede mudar as regras da nuvem — é da COFRE, não da TRACO.
- **CONFERIDO NA NUVEM DE VERDADE (18/12 20:54, pedido traco-1218-confere-vez-2):** com uma hora velha a nuvem RECUSOU e a guarda entendeu
  (OutroGravou); com a hora certa aceitou; o caderno "casos" ficou igual (307 linhas). A vez protege de verdade.
