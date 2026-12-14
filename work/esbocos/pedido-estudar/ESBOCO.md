# O PEDIDO "ESTUDAR" — as sessões usam a placa de vídeo do PC pela caixa da Stella (ESBOCO 08/12; dono: "o seu método é perfeito — como
# vocês vão ser parte da Stella, é natural que possam usar a placa de vídeo de forma LIVRE")
Por dentro: nenhuma tela nova. Quem implementa: a sessão PC (o plantão e a ponte moram com ela).

## Por quê
A sessão da nuvem é fraca (2 processadores, reinicia e derruba os estudos — 2× em 08/12; a prova do Whisper levou 1h30). A ponte do app
(D:\Stella liberada 08/12) só troca arquivos — roda numa máquina virtual pequena, sem a placa. O plantão da Stella NO PC (Ubuntu, com a
placa) já atende uma lista FECHADA de pedidos (voz_gera e voz_ensina na placa; pausar, retomar, religar, sala_entra, conversa).

## O pedido novo: `estuda`
1. QUEM PEDE: qualquer sessão (é parte da Stella) — escreve o pedido na CAIXA do PC pela ponte (D:\Stella\central\pedidos\<id>.json) ou
   pela nuvem (o mesmo caminho dos outros pedidos da ponte).
   {"acao": "estuda", "dados": {"commit": "<o commit do main>", "script": "work/obsoletos/voz-estudos-13-12/estudo_dois_ouvidos.py",
    "args": ["..."], "dados_de" (opcional, padrão casa.pc_escola()): "D:\\Stella\\escola\\voz", "quem": "ESBOCO", "porque": "a prova dos dois ouvidos"}}
2. LIVRE, MAS DENTRO DO PROJETO: roda QUALQUER script Python do projeto (só debaixo de work/), no COMMIT pedido do main (código que já
   está no GitHub — nada escrito na hora, nenhum comando de shell solto). Nunca toca o oficial, src/, www/, functions/ (são estudos).
3. ONDE RODA: numa cópia só dos estudos (~/.stella/estudos: o projeto no commit pedido) com o ambiente da Stella e a PLACA (CUDA no WSL);
   os dados grandes na escola, D:\Stella\escola\voz (até 13/12: escola-voz; o endereço mora só na casa: casa.pc_escola() = o ESTUDO_DADOS; o /tmp/cv22 da
   nuvem virou isto, 08/12).
4. A RESPOSTA: D:\Stella\central\resultados\<id>.log (a saída inteira, ao vivo) + <id>.json {estado: rodando|pronto|erro, começo, fim,
   a placa usada} — a sessão lê pela ponte, sem esperar ninguém e sem cair quando a nuvem reinicia.
5. A VEZ DA PLACA (a regra de 05/12: voz e cérebro REVEZAM a placa de 8 GB): um estudo por vez; a voz do dono e a conversa vêm primeiro;
   o dono usando o PC (jogo, vídeo) = o estudo espera ou roda devagar; "Stella, para os estudos" = para na hora.
6. O REGISTRO: cada estudo fica anotado (quem pediu, o script, o commit, quanto durou) — o dono vê no "o que a Stella estudou".
## Depois
Os OLHOS do Argus (o Claude Code no Ubuntu, work/esbocos/argus-claude-code) usam a mesma vez da placa — a caixa continua servindo às
sessões da nuvem quando o olho do PC está ocupado ou desligado.
