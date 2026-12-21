# OS CASOS RESOLVIDOS (o que já deu errado e como ficou)
_Um conhecimento da Stella (B4). Cada linha diz a FONTE. Gerado por work/stella/memoria/conhecimentos/gera.py — não editar à mão._

- Os casos de cada pedido (o que deu certo e errado) se consultam em "casos"; aqui ficam os grandes.  _(fonte: memoria/aprende.py)_
- A trava das mãos apagava a resposta certa ("Não toquei" no lugar de "9"): consertada em 07/12 — a trava só troca a resposta quando ela anuncia um gesto que não aconteceu.  _(fonte: central/vigia.fala_final; c81bd6fed)_
- O andamento das sessões vazava em toda resposta ("sem a conferência, não dou o selo"); desde 21/12 o andamento é a ferramenta "andamento" (o que o PC faz agora e como terminaram os últimos pedidos), usada quando a pergunta precisa.  _(fonte: cerebro/fonte/ferramentas._andamento (21/12; antes pede_stella._andamento, 08/12))_
- Sem o Claude, o modelo pequeno do PC passava por cima do Groq dizendo ter mais certeza: agora vale o mais forte na ordem da escada.  _(fonte: cerebro/escada.soma (08/12))_
- "Não possuo dados sobre sua mãe": a gentileza com pessoas não pede dados.  _(fonte: caso mae-apresenta (08/12))_
- "Feito: parei…": o Feito só quando tudo deu.  _(fonte: B2, central/vigia.executa (08/12))_
