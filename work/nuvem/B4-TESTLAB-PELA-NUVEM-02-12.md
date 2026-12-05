# B4 · Test Lab chamado pela nuvem (parte 3) · 02/12/2026 · APROVADO pelo dono 02/12 13:22

Objetivo: o Android de verdade com o PC desligado, sem o GitHub e só no grátis (regra 19). Hoje o Test Lab é chamado pelo robô do
GitHub `teste-celular.yml`, no projeto **lafouch-teste**: teste de instrumentação, aparelho físico escolhido sozinho, 25 min no máximo.
O B4 leva esse mesmo teste para a nuvem. Nada é publicado sem o dono.

## Grátis (plano Blaze, por dia)
- Aparelhos virtuais: 60 min por dia. Depois disso, US$ 1 por aparelho por hora.
- Aparelhos físicos: 30 min por dia. Depois disso, US$ 5 por aparelho por hora.
- Fonte: https://firebase.google.com/pricing (Test Lab). Na 1ª rodada, confirmo no painel se o grátis conta por projeto.

## Como funciona
1. **Quem pede:** o dono, uma sessão ou o Argus manda o pedido `android` na Stella (`stella/pedidos`).
   Não mexe na loja, então não pede a digital.
2. **Quem executa:** o Argus da nuvem (Cloud Run Job, B3) ou uma função própria. Ele chama a API do Test Lab com o MESMO
   APK de teste e o MESMO teste do `teste-celular.yml`. A configuração mora num lugar só (`work/stella/robos/argus/setor_app/testlab.json`),
   lida pelo PC e pela nuvem.
3. **Antes de chamar, a trava do grátis** (`testlab/dia/<data>`, só o servidor escreve):
   - Soma os minutos já usados no dia, físicos e virtuais separados.
   - Só começa se o que vai pedir (aparelhos × tempo máximo) cabe no que sobra: físico no máximo 25 min por rodada (regra 19) e
     30 por dia; virtual 60 por dia.
   - Não cabe: não chama. Entrega à Stella "fica para amanhã" (normal, sem apito) e guarda o pedido para o dia seguinte.
   - O tempo máximo vai DENTRO do pedido ao Test Lab (`timeout`). Mesmo que algo trave, o Google corta no prazo.
4. **Ordem das telas:** primeiro as que mais quebram (A4 do Argus). O que não couber espera o PC ou o dia seguinte, e o Argus avisa
   o que ficou faltando.
5. **Resultado:** os vídeos e os registros ficam no Storage do teste. O Argus lê, compara com o retrato e entrega à Stella:
   "conferido no Android (Test Lab)", ou o que deu diferente, com o link.

## Segurança e custo
- O pedido ao Test Lab sai com a conta de serviço do Argus da nuvem, só no projeto de teste. Nenhuma chave fica no projeto.
- Nunca passa do grátis sozinho: a trava (3) recusa antes. A conta é medida pelo que o Google informa ao terminar, não por estimativa.
- Alarme de gasto do lafouch-teste: já existe (US$ 1).

## Provas (quando implementar)
- Pedido que passaria de 25 min físicos → recusado antes de chamar.
- 2º pedido no mesmo dia com o grátis gasto → "fica para amanhã" e não chama.
- O prazo (`timeout`) sempre vai no pedido.
- O resultado vira uma entrega do Argus na Stella.

## O dono decide
- **Físico ou virtual primeiro?** Recomendo começar pelo **virtual** (60 min por dia, mais folga) para conferir as telas. O
  **físico** (30 min) fica para a prova final antes de publicar, porque é o que mais parece com o seu celular.

## Aprovado (dono 02/12 13:22): a escada do Android
1. o celular do dono (teste ao vivo, quando ele abre a sala) → 2. o Android emulado no PC (quando ligado) → 3. Test Lab VIRTUAL (60 min/dia) → 4. Test Lab FÍSICO (30 min/dia, aparelho de verdade do Google; prova final antes de publicar). O Argus escolhe o primeiro disponível; o grátis do Google só quando o PC está fora.
