# Quem LIGA o estudo conta à Central — num lugar só (esboço da TRACO, 18/12; nada implementado)

O dono (18/12, vendo a Central em "tempo livre" com um treino rodando): "E pq não vejo ela estudando?" · "isso não é algo que você devia
manualmente ligar, não faz sentido" · "Sim, e se certifique de ver se já não existe isso no código".
Não muda tela nem regra da nuvem (conserto por dentro): os mesmos campos, o mesmo lugar, a mesma tabela da tela.

## O que JÁ EXISTE (lido no código)
- **O lugar:** `escola/agora` no canal ao vivo = {aula, faz, materia, total, feitas, certas, fase, f, r, g, c, em} (escola/ao_vivo.py; a regra
  da nuvem em tools/regras-teste.py:443–460; a tela mostra por UMA tabela, ST_FAZ: aula · correcao · prova · treino · recuperacao · contas).
- **O FIM já é automático e num lugar só:** todo estudo que termina, para ou cai → `central/estuda._fecha` → `_conta_o_fim` → `ao_vivo.fecha()`
  + o boletim (dono 17/12 00:48). Quem liga (o plantão) é quem avisa o fim.
- **O COMEÇO e os passos são MANUAIS:** só aparece o estudo cujo programa cria um `ao_vivo.Aula(...)`. Hoje são 5 pontos: treina.py:395 (a aula),
  lora.py:245, :288 e :597 (provas e treino do LoRA) e, desde 18/12, mede_dentro.treina_topo (posto à mão para o dono ver).
- **O que roda CALADO hoje** (não cria Aula): o treino automático do Intelecto (treina.py aprende, pelo ciclo) · o Estuda (ciclo.passo →
  estudo.estuda) · juiz.py · as outras medidas · qualquer estudo novo que alguém escreva e esqueça.
- **Não existe** aviso automático do começo em lugar nenhum (procurado em central/estuda.py, plantao.py, ciclo.py e ao_vivo.py). O plantão
  só grava o que faz na caixa do PC (estado.json, para o escudinho), não no canal que a tela lê.

## A causa
Metade no lugar certo (o fim: quem liga avisa) e metade espalhada (o começo: cada programa tem de lembrar). Quem esquece fica invisível.

## A proposta — o começo no mesmo lugar do fim
1. **`central/estuda.comeca`** (o ÚNICO lugar que liga um estudo pedido) conta o começo, com o que já existe: `ao_vivo.Aula(matéria, nome, 0,
   faz=…).passo(0)`, numa linha ao lado (como o fim: o plantão não espera a nuvem). Nenhuma função nova.
   - O NOME e o FAZ vêm do pedido (`dados.nome`, `dados.faz`), conferidos em `estuda.valida` (faz tem de ser um da tabela da tela).
     Sem eles: o nome = o programa e o que ele faz (script + args); faz = 'treino'.
2. **O Estuda** (a lista do que ela não sabe): quem o liga é o plantão (`estudo_sozinho` → `ciclo.passo`). O mesmo aviso quando ele COMEÇA a
   estudar de verdade (não a cada minuto em que só olha) e o mesmo `ao_vivo.fecha()` quando para.
3. **O detalhe continua de quem faz:** o programa que tem perguntas (a aula, a prova, o topo) segue contando pergunta a pergunta com a
   mesma `Aula` — mas deixa de ser o responsável por "aparecer".
4. **A trava (prova_estuda):** um estudo cujo programa NÃO conta nada aparece na Central enquanto roda e some no fim.

## O que sai / o que não muda
- Não sai nada: os 5 pontos manuais passam a ser só detalhe. Não muda a tela, a regra da nuvem nem o boletim.

## Não sei ainda
- Como a tela mostra um estudo com total 0 (sem perguntas): o código do app não está neste ramo; conferir no celular do dono, na mesa.
- Se o treino automático do Intelecto precisa de um nome melhor no pedido que o ciclo põe (ciclo.py:134).
