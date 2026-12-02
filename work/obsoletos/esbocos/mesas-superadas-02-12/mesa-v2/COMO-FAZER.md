# Mesa da S.T.E.L.L.A v2 + escritório de cada robô — COMO FAZER (ESBOCO 29/11 20:12; aprovado pelo dono 20:11)
Substitui o `mesa-stella/COMO-FAZER.md` (v1). Esboços: `esboco_mesa-escritorio_escuro.jpg` e `_claro.jpg` (Pendências hoje · Mesa limpa · Mesa com "Todas as pendências" aberta · escritório do Semp); animação `animacao/chamar-semp.mp4`. Mudança: `mudanca.patch` (base em `base.txt`).
Aprovados incluídos: tudo do v1 (Notificações × Mesa, Início "Stella · N", consertos do "Caixa não bate"/"Fechar o dia?") + retratos dos seis (18:39) + ideia do dono 20:01 (Mesa limpa; escritório por robô; pendências de tudo recolhidas) + vida do Semp (19:20) + personalidade (19:42) + bilíngue (20:04).

## Etapa 112a — sem IA (implementar já)
1. Sino = **Notificações** (só o que aconteceu) e Pendências vira **Stella** (`v-mesa`), como no v1 (itens 1–5 do COMO-FAZER antigo continuam valendo: uma lista só `notifAgora` com o campo `robo`; consertos do caixa; links).
2. A Mesa limpa: título "Stella"; o desenho da mesa (`mesaSvg`) com os **retratos** em círculo de 52 px no lugar das letras (arquivos em `mesa-stella/retratos/512/` → copiar para `www/` em tamanho de tela; no esboço foram embutidos só para o esboço); nome · número embaixo; fio do centro até quem tem assunto; quem tem **urgente** ganha anel vermelho (`--bad`); "reduzir movimento" = sem pulso.
3. Embaixo da mesa, UMA linha que abre no lugar (⌄, família das dobras `details/summary.dbS` + seta do conjunto): **"Todas as pendências"**, à direita "N urgentes" em vermelho (se houver) · total. Aberta: as pendências separadas por robô (rótulo `.lbl` + `.nvLista .nvL`). Fechada por padrão.
4. Tocar num retrato = o **escritório** dele (lugar ›, `v-robo` com `S.rbK`), "‹ STELLA" pela família Voltar automática (pilha `nvP`). No escritório: título = nome; cabeçalho com o retrato 72 px + papel + "aprende com o senhor" (Argus: "só informa"); rótulo "Pendências · N" + as linhas do setor; vazio = "nada para o senhor agora".
5. Uma regra para todos os seis (MESA = id, nome, papel, ângulo, retrato), sem código por robô.

## Etapa 112b — com a IA (depois, quando a S.T.E.L.L.A virar IA; NÃO implementar agora)
Na Mesa: a conversa com todos ("Falar com todos" + microfone; responde quem é do assunto, na própria Mesa). No escritório: a conversa só com ele + Hoje · Lições · Caderno · Aulas (dobras ⌄; lição = janela de baixo com Salvar e "Apagar lição" vermelho + Voltar). As cenas de vídeo no retrato (parado/ouvindo/pensando/contente, troca com esmaecimento em dois vídeos — nunca trocar o `src` de um vídeo só, isso pisca). Bilíngue PT/ES. Voz e boca no PC do dono. Até lá NÃO aparece nada disso (nem o "EXEMPLO").

## Provas novas no Argus
o número do sino = só "aconteceu" · cada pendência tem um robô · retrato de cada assento existe · urgente ⇒ anel vermelho e "N urgentes" na linha fechada · "Todas as pendências" nasce fechada · tocar no retrato abre `v-robo` do mesmo robô e "‹ STELLA" volta à Mesa · nenhum texto quebra linha (L4).
