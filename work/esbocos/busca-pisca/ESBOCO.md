# Fila 146 — A BUSCA PISCA AO DIGITAR (achado pelo dono 08/12 no vídeo dos olhos: "do segundo 3 a 6 os produtos ficam piscando") — esperando o dono
Base v668 (0047d68df). Montável: mudanca.patch (src/98-anim-novas.js + uma linha em www/style.css). Vídeo: esboco_busca.mp4 (Hoje | Proposta, digitando "Kazwini"
em Peças, celular do dono, só escuro). Medida (medida.json): HOJE 7 quedas de brilho (uma por letra; a grade vai de 96 a 22) ·
PROPOSTA 1 (a 1ª letra, quando o resultado troca; nunca abaixo de 54).
CAUSA: "l. busca em cascata" reanimava os 12 primeiros cartões a CADA letra (a busca mudou), mesmo sendo os mesmos cartões.
JEITO NATURAL (um lugar só, apaga o que substitui): a cascata guarda os cartões vistos da última vez em cada tela (data-ref) e anima
só quem é NOVO no resultado; quem fica, fica. O deslizar de lugar de Vender (FLIP) continua (não apaga o cartão).
TRAVA (12e): work/stella/provas/prova_busca_pisca.py — Peças e Vender, com e sem "reduzir movimento": HOJE 4/6 (Peças 30 e Vender 60
reanimações) · PROPOSTA 6/6. Nenhum botão, texto ou cor muda; muda só o piscar (por isso espera o "implementar" do dono, regra 6b).
AJUSTE (dono 08/12: "no seu esboço busca, ele pisca o ícone do produto agora"): a 2ª causa — a lista se REDESENHA a cada letra
(cartões novos no DOM) e cada foto nova nascia apagada e voltava em .45 s ("b. fotos carregando"). Jeito natural: a foto que JÁ
apareceu (pelo endereço) nasce pronta (classe lfJa, sem o esmaecer); só a que chega pela 1ª vez tem o brilho cinza e a entrada.
A prova passou a contar também o que há DENTRO do cartão (a foto): HOJE 4/6 · PROPOSTA 6/6.
AINDA FALTA (dono 08/12: "olha o ícone do LOTE KAZWINI, ele fica piscando quando você digita… veremos isso depois, quando chegar a hora de corrigir os bugs do app no laboratório"): o cartão de lote não tem foto, então a caixa (.pbox) nunca ganha lfOk e o brilho cinza (::after, lfShm) recomeça a cada redesenho — provável 3ª causa, a conferir. A prova não pegou porque conta só o que apaga (opacidade), não o brilho. PARA DEPOIS (laboratório).
