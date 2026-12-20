# O ROBÔ MANDA UMA IMAGEM NA CONVERSA — esboço (TRACO, 20/12/2026) · esperando o dono

**Por que este esboço chega DEPOIS do código:** dono 20/12 15:03: "A gente fez um erro… Esquecemos de fazer o esboço dele mandando as imagens."
A parte D (a imagem na conversa) foi implementada e publicada (v751) sem esboço — contra a regra 5. Este é o esboço que faltou; o que está na
v751 é exatamente o que as fotos mostram. Se o dono mudar algo aqui, a v751 é ajustada.

**Imagem:** `1-o-robo-manda-uma-imagem.jpg` — o app de verdade (v751, `base.txt`), o celular do dono, 6 quadros:
HOJE (o Argus diz que não consegue) · PROPOSTA: o Argus manda · a Stella manda · enquanto a imagem chega · se a imagem não vier · tocar amplia.
Montável: `mudanca.patch` (só o gancho de esboço que põe a imagem no lugar da que viria da nuvem) + `fotos.py`.

**O que a tela faz (e o que reusa):**
- A imagem vem DENTRO do balão de quem responde, em cima do texto: a MESMA peça da foto que o dono manda (`.cvFt`: largura do balão, até 320 px
  de altura, cantos de 8 px) — nenhuma peça nova.
- Tocar na imagem amplia (o `zoomFoto` que já existe para as fotos do dono).
- Enquanto a imagem chega: "Carregando a imagem…" (letra pequena, cinza). Se não vier: "A imagem não carregou." O texto do balão aparece sempre.
- Vale para qualquer um que responda (o Argus, a Stella): o poder é da cabeça.

**Incluídos (aprovados):** o chat único (08/12), a foto do chat (13/12), a Stella na conversa (20/12).
**Não conferido:** só o celular do dono foi fotografado (sem tablet, PC nem o comparador do Argus); a imagem das fotos é o circuito de verdade,
posto pelo gancho de esboço — a subida pelo PC e a nuvem não foram vistas funcionando.
**Dúvidas para o dono:** a imagem cortada no balão (mostra o começo; inteira só ao ampliar) está bom? · quer o texto em cima ou embaixo da imagem?
