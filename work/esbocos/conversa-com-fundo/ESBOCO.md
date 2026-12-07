# A caixa de conversa presa com FUNDO (ESBOCO 07/12 00:22 — dono 00:20 "o meu chat ta sem fundo na parte onde eu escrevo", "onde diz Fale com o Claude")
Hoje (v664): a caixa presa embaixo ("Fale com o Claude" na Reunião, "Fale com a Stella" na Mesa da Stella) flutua solta, a 16 px
das bordas, sem faixa atrás: o conteúdo (a lista de Esboços na mesa, a grade e o pedestal da Stella) passa por trás e ao redor dela.
Proposta (um lugar só, vale para TODA caixa presa — regra 12c): a caixa mora numa FAIXA da largura da tela com o fundo da própria
tela (--bg: escuro no app, azul-noite na Stella) e um degradê de 24 px em cima, para o conteúdo sumir antes de chegar nela. A caixa
continua do mesmo tamanho e no mesmo lugar. esboco_stella_hoje_x_proposta.png (em cima hoje, embaixo a proposta).
Fica de fora (a APP já anotou): os dois botões redondos empilhados na Mesa da Stella (o da conversa do Claude por cima do enviar).
Como fazer: mudanca.patch — .cvz.doca:not(.aberta) .tvCx vira a faixa (left/right 0, padding 8px 16px, background var(--bg)) + o ::after do degradê.
