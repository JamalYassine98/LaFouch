# Mesa · parte 3 — o APARELHO e as MÃOS do Argus (ESBOCO 05/12/2026 18:5x)

Era o passo 5 do caderno ("mãos na sala, só depois do vazamento"). Mudou com a Mesa (ideia do dono 15:27 + junção 17:37–17:39):
as mãos mexem no aparelho DELE — o LaFouch Teste aberto num navegador no PC, entrando na mesa pela porta interna como ARGUS — e não
no celular do dono. Por isso não esperam o vazamento (nunca tocam no celular do dono nem no app oficial). Não muda tela do app.

## Medido (05/12 18:5x, aqui, v654, loja CHEIA, celular do dono 412 × 915) — /tmp/maos/mede.py
| passo | mediana | maior |
|---|---|---|
| abrir o navegador | 5,1 s | (uma vez) |
| abrir o app com a loja cheia | 4,6 s | (uma vez) |
| ir a uma tela | 0,68 s | 2,6 s |
| ler a tela (o texto) | 0,007 s | 0,14 s |
| foto da tela | 0,05 s | 0,75 s |
| voltar | 0,73 s | 2,2 s |
| tocar por PARTE do nome | 0,05 s | 0,32 s |
**Uma olhada (ir + ler + foto) ≈ 0,75 s.** Hoje, pela sala (ordem na nuvem, o celular olha a cada 2 s, foto subindo, resposta,
a sessão olha de novo): 20 s a 1 min por olhada (visto ao vivo 05/12 11:24–11:43). **De 25× a 80× mais rápido**, e sem os passos que
a sala não sabe (navegar, voltar, aba pelo nome, tocar por parte do nome). A máquina daqui não é o PC: o PC confirma os números.

## Como fica
- **O aparelho**: o PC baixa o pacote do LaFouch Teste publicado (o mesmo zip que o celular recebe), serve no próprio PC com o nome
  `lafouch-teste` (o canal diz "teste") e abre num navegador do Argus. Entra na mesa por `window.__lfMesa.entra(código, 'ARGUS')`
  — o código vem no pedido sala_entra, que o Argus já recebe — e pede a entrada na sincronização: o DONO aprova no celular.
- **As mãos (livres)**: ir a uma tela · voltar · aba pelo nome · tocar por parte do nome · rolar · digitar · ler · foto. O Argus
  decide a ordem; o cérebro (a escada) ajuda a escolher quando a tela é nova.
- **As travas (só nas bordas)**: só o endereço `lafouch-teste` (nunca o oficial, nunca o site real) · nunca "Este é o aparelho
  principal" nem trocar a base (o gatilho do vazamento) · nunca "Fechar mesa", sair da conta ou apagar cópias · nunca preço, cupom,
  publicar, dinheiro ou apagar (a lista MEXE de sempre). Ordem do dono só vem do dono.
- **A câmera dele na Reunião**: depois de cada passo, a foto (jpeg, ~0,05 s) + onde está o ponteiro + a tela e o que faz vão para a
  sala (quem.ARGUS: foto, ponteiro, tela, faz), no máximo 1 por segundo e só com a mesa aberta. O ponteiro azul na tela do dono só
  aparece quando o Argus mexe no aparelho DO DONO (hoje não mexe).
- **Onde mora**: `work/stella/robos/argus/maos/` — aparelho.py (baixa, serve, abre, entra) · maos.py (os passos e as travas) ·
  camera.py (a foto e o ponteiro para a sala). A prova: `work/stella/provas/prova_maos.py` (cada trava recusa; cada passo funciona
  na cópia; nada sai para outro endereço). Quem faz: ESBOCO escreve e prova aqui; o PC roda.

## Fica para "as melhorias que sobrarem"
A RODADA do conferidor (os toques 17 de 26 min, a autoprova 6 min, o site com 54 combinações) é outra coisa — vem depois da Mesa.

## Não testado
No PC (os números são desta máquina) · a entrada de verdade na mesa (a porta e a regra da NUVEM ainda não estão no ar) · a câmera
chegando na Reunião do celular do dono.
