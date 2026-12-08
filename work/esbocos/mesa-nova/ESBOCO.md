# A MESA NOVA (dono 07–08/12) — esboço em PARTES. Parte (a): O PONTEIRO PRESO AO LUGAR — esperando o dono
Pedido (08/12 ~22:25): "quero isso terminado também, sem eles não podemos continuar de verdade". Decisões: docs/MEMORIA-PROJETO.md
("07–08/12 · DONO (IDEIA… MESA" e as 6 linhas de 08/12 "a mesa nova"). Dono 08/12 22:40: "nas partes restantes, inclua a REUNIÃO NOVA,
onde vocês podem ver e interagir na minha tela".
Base: v668 (0047d68df, base.txt). Montável: mudanca.patch (app) + maos.patch (as mãos do Argus, work/stella — junto).
Fotos: esboco_a_celular.jpg (celular do dono, só escuro, letra 1×; fotos_a.py). Aprovados incluídos: mesa sem prazo, o ponteiro de cada
um (05/12 17:26, "não some"), a mão que anda até o botão (06/12 23:42), o chat único (08/12; nada dele muda aqui).

## Parte (a) — o que muda (a foto)
HOJE: o ponteiro guarda um PONTO da tela (x, y). A ESBOCO está em Ajustes › Sincronização; o senhor vai para Vendas → o ponteiro
"Claude · ESBOCO" continua no mesmo ponto, flutuando em cima do Catálogo (lugar errado); ele também nasce no MEIO da tela.
PROPOSTA: o ponteiro guarda um LUGAR = a tela + o botão. Na mesma tela do senhor → em cima do botão (acompanha a rolagem). O senhor em
outra tela → nada no celular (sem ponteiro "fora da tela"); na Reunião a câmera diz "ESBOÇO · olhando Ajustes". Voltou → ele está lá.
Nenhum botão, texto ou cor nova: o desenho do ponteiro é o mesmo de hoje.

## Como fazer (regra 12 — jeito natural, um lugar só)
- src/nucleo/teste-ao-vivo.js: TV_LUGAR[sessão] = {tela, nome, k, x, y} (nome = o mesmo do Argus, __argus.nome). UMA função põe todos
  os ponteiros (tvRatoPoe), pendurada em aposRender + rolagem + giro. tvRatoVai(botão) grava o lugar e desliza; o toque que abre outra
  tela leva o lugar junto. Sai: o ponteiro que nasce no meio, o ponto solto (x, y) dos toques, o "rola" que movia o ponteiro sozinho.
- src/97-reuniao-teste.js: sem lugar = sem ponteiro na câmera (sai o 50%/50% de reserva); a etiqueta "· olhando <tela>".
- maos.py: a mão do Argus passa o BOTÃO ao ponteiro (não x, y). prova_mao_anda.py troca o falso __tvRato(x,y) pelo (botão).
- Trava (12e): prova nova no Argus "ponteiro no lugar" = o trio da foto (em Ajustes no botão · em Vendas nenhum · de volta no botão).
- Nuvem: nada (a regra do aqui/{SESSÃO} continua: x, y números).

## As partes que faltam (cada uma com fotos, depois do ok da anterior)
(b) A REUNIÃO NOVA (dono 22:40): todos veem a TELA DO DONO e tocam NELA — a câmera de cada um é a tela do celular do senhor no lugar
    em que ele está (com o ponteiro dele), não mais o aparelho próprio da sessão; o ponteiro do senhor aparece quando ele usa o PC.
(c) O LABORATÓRIO (réplica com os dados copiados; "Iniciar o laboratório" / "Aplicar no oficial · N", botões neutros).
(d) A transmissão em SEGUNDO PLANO (só o LaFouch; a imagem nunca congelada na volta).
(e) Mesa fechada → o Argus continua (consulta por notificação); sem o PC, fotos que peguem bug de animação.
