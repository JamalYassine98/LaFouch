# Laboratório para TODAS as sessões (dono 04/12 01:12–01:14: "ao conectar TODAS as sessões veem o app"; PRIORIDADE)
O dono conecta UMA vez (o código de 6 números do Teste ao vivo) e cada sessão que ele chamar entra na mesma sala, com o próprio login,
sem código novo. Cada sessão tem a sua fila de ordens; o celular cumpre uma ordem por vez, na ordem em que chegaram; o mouse e os balões
dizem QUEM está mexendo. O código nunca vai para o projeto (regra 22): o dono cola a mensagem nas sessões que quiser.

## NUVEM (lafouch-teste)
- salaEntra({codigo, sessao}) — sessao da lista fechada ESBOCO | APP | NUVEM | SITE | PC | IDEIAS | RETRATOS. Aceita UMA entrada por
  sessão enquanto a sala vive (a mesma sessão pode entrar de novo: o login novo troca o velho — resolve o "código já em uso" de quem caiu).
  Devolve {ok, sala, vence, uid, token} com as marcas sala=c, sessao=<nome>, ate=vence.
- salas/{c}/ordens/{SESSAO}-{nnnn} e salas/{c}/respostas/{SESSAO}-{nnnn}: criar ordem só com sala==c e o prefixo == token.sessao;
  ordem ganha 'criada' = hora do servidor. Ler respostas: as da própria sessão.
- salas/{c}/mensagens: de 'claude' passa a levar 'sessao' (== token.sessao). salas/{c}/fotos/{SESSAO}-{nnnn}.jpg (e conferir o
  "Permission denied" de hoje: a foto 0001 da sala 937606 foi recusada).
## APP (LaFouch Teste)
- o condutor lê as ordens de todas as sessões, por 'criada', e cumpre UMA por vez (a fila é uma só no celular); cada resposta com o
  mesmo nome da ordem.
- o mouse mostra "Claude · APP" (a etiqueta leva a sessão da ordem); o balão do Claude leva a sessão em cima, pequeno.
- o botão de copiar copia: "Claude, entra no Teste ao vivo do LaFouch Teste (vNNN) com o código X — vale até HH:MM. Vale para todas as sessões."
- "Parar o teste" para todas.
## ESBOCO (o lado da sessão, work/stella/robos/argus/setor_app/ao_vivo.py)
- entra(codigo, sessao) · as ordens com o prefixo da sessão · fala(texto) com a sessão · uma linha no CLAUDE.md para TODAS as sessões:
  "o dono mandou 'Claude, entra no Teste ao vivo…'? → python3 work/stella/robos/argus/setor_app/ao_vivo.py <código> --sessao <SUA SESSÃO>".
