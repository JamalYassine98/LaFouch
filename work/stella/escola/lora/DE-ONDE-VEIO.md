# De onde veio o programa que treinou o LoRA da língua real (16/12)

Pedido traco-1216-235845-920 (dono 16/12 23:58). Cópia só de leitura: nada foi rodado, treinado, instalado nem alterado.

## O que NÃO deu para alcançar daqui
A sessão só enxerga a pasta do próprio worktree (/home/jamal/.stella/sessoes/argus). Por isso:
- /mnt/d/LaFouch/Stella/escola/intelecto/lora/lingua-real (passo3, passo4, passo5, passo6, passo7) — bloqueado ao listar.
- /mnt/d/LaFouch/Stella/escola/intelecto (vigia.log, 03-orquestra.log, 03-ocupador.log, dados.pt, exemplos.pt) — bloqueado.
- /mnt/d/LaFouch/Stella/ferramentas/intelecto (venv e llama-cpp, onde fica o convert_lora_to_gguf.py) — bloqueado.
- /home/jamal/.stella/sessoes fora do argus — bloqueado.
- Não se usou nenhum desvio (nada de permissão ampliada). D:\LaFouch\chaves não foi aberto nem listado.

Por isso o que foi copiado vem do que o próprio PC enviou ao git (commits pc/traco/... que o plantão publicou). Esses commits são a cópia exata dos arquivos que o PC rodou no passo 5 (pedido traco-1216-140802-269).

## Arquivos copiados (work/stella/escola/lora/)

| arquivo copiado | origem (commit:caminho) | tamanho (bytes) | o que faz |
|---|---|---|---|
| lora_lingua.py | 3a3fa86dd:work/stella/escola/lora_lingua.py (passo 5, pedido traco-1216-140802-269) | 38707 | O programa do treino do LoRA da língua real. Subcomandos: treina, vigia (abre de novo e retoma se cair), mede, orquestra/amplia (sobe e desce conforme a placa), ocupa (ocupador), tamanhos, respostas. Monta o treino e a prova, guarda o melhor adaptador e a parada em 3 medidas sem melhora. |
| lora_lingua-versao-posterior-726fca410.py | 726fca410:work/stella/escola/lora_lingua.py (pedido traco-1216-171710-051, versão mais nova) | 46184 | A mesma peça, versão posterior (passo 7 e conferência do preenchimento). Guardada para comparação; NÃO foi a usada no passo 250. |
| treina.py | 3a3fa86dd:work/stella/escola/treina.py | 68183 | O treinador da escola que o lora_lingua chama (o treino real roda `treina`). Versão do passo 5. A versão atual do repositório (HEAD) é diferente: 13 linhas acrescentadas e 68 tiradas. |
| supergerar.py | work/stella/escola/supergerar.py (igual no 3a3fa86dd e no HEAD) | 51948 | Gera os exemplos: gerar_real(parte='treino'/'prova') — a fala suja do cliente com o gabarito limpo da colheita. É quem alimenta o dados.pt e o exemplos.pt. |
| traco-1216-140802-269.log | 3a3fa86dd:docs/status/pc/resultados/traco-1216-140802-269.log | 60116 | Registro da sessão do PC (o passo 5). Traz os comandos rodados e as linhas do vigia: "MEDIDA da prova no passo 250: perda 0.0370 — MELHOR". |
| traco-1216-140802-269.json | 3a3fa86dd:docs/status/pc/resultados/traco-1216-140802-269.json | 976 | Resumo do pedido do passo 5 (estado parado, passou de 60 min sem notícia). |

Cópias conferidas com cmp contra o git (ver resultado no commit).

## Linha de comando (registro do log traco-1216-140802-269.log)
```
/mnt/d/LaFouch/Stella/ferramentas/intelecto/venv/Scripts/python.exe '\\wsl.localhost\Ubuntu\home\jamal\.stella\sessoes\argus\work\stella\escola\lora_lingua.py' vigia --saida 'D:\LaFouch\Stella\escola\intelecto\lora\lingua-real\passo5' --max-passos 25
```
O vigia então abre o treina em processo filho com o mesmo lora_lingua.py (passo 5 medido a cada 25 passos, parada em 3 medidas sem melhora).

## O que NÃO achei
- Conversão para GGUF (lora-lingua-passo250-f16.gguf): o comando de conversão não aparece em nenhum log do repositório; a ferramenta é o convert_lora_to_gguf.py do llama.cpp, em D:\LaFouch\Stella\ferramentas\intelecto\llama-cpp\conversion (fora do alcance desta sessão). Não achei a linha de comando.
- vigia.log, 03-orquestra.log, 03-ocupador.log: ficam em D:\...\lingua-real (fora do alcance). Não copiados.
- dados.pt e exemplos.pt: são gerados pelo próprio lora_lingua.py (função de exemplos) e ficam em D:. Não copiados (são dados, não programa).
- O binário do modelo e o LoRA (passo250) — NÃO copiados, de propósito.

## Não copiado de propósito
- Nenhum arquivo de chave, senha, .env, token ou credencial foi encontrado nem copiado. A busca por essas palavras nas cópias só achou palavras de código (tokens do modelo).
- mede_lora_conversa.py e passo7_confere.py: são de medida, não de treino; ficam no repositório, não foram copiados.
