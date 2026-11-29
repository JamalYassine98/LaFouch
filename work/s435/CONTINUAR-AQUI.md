# ESBOCO (S435) — continuar daqui (troca de conta do dono) · 29/11/2026 14:00

Uma sessão nova de esboços (ESBOCO) começa por ESTE arquivo, depois pelo CLAUDE.md (raiz), pelo docs/MEMORIA-PROJETO.md (o fim) e pelo docs/FALTA-APROVAR-15-11.md (o fim).
Rodar `python3 tools/status.py ler ESBOCO` antes de tudo.

## Quem é a ESBOCO
Faz só esboço, estudo e conferência do APP (o app de gestão da loja). Nunca mexe em src/, www/, catalogo, functions/ ou firestore.rules.
O site é da SITE e as ideias são da IDEIAS: a ESBOCO não mostra ao dono coisa do site.
Responde em português, curto, e diz sempre o que foi testado no simulador e o que NÃO foi testado em aparelho real.

## Ferramentas (lugar único) — atualizado 29/11 15:10
- **O "certo" do app é `docs/APP-MAPA.md`** (uma linha por tela: último aprovado, estado, desvio). Toda aprovação nova entra lá no mesmo commit.
- O `aprovados.py`, o `base_app.py` e o `ap.py` foram aposentados em 24/11 (work/obsoletos/gabaritos-trocados-pelo-argus-parte5-24-11/); quem os trocou foi o Argus (`work/argus/LEIA.md`).
- `work/s435/varredura/cartao_luxo.js`: o cartão de cupom de LUXO (functions/email.js luxo()).
- Conferir o app publicado: `work/s435/desvios/ap2.py` (abre o www/ do main, 407×832), `checa.py`, `fotos.py`.
- Medidor: `work/kit/mede.py` (não pega texto encostando num botão da mesma linha: olhar a imagem).

## Regras que o dono repetiu (não errar de novo)
1. Esboço SEMPRE no estado aprovado (aprovados.py). Imagem antiga de outra sessão NUNCA vai ao dono sem refazer.
2. O design aprovado fica igual; a ÚNICA mudança de cor é a cor da marca pela cor oficial do logo (101).
   - Claro: #943d6f. Escuro: letra e link em #bf8ba9.
   - Fundos, cinzas e avisos ficam como estão. O botão principal é só contorno.
3. Antes de propor um item, conferir na memória se ele já foi decidido ou reprovado.
4. Mandar em lote, com cuidado de um por vez. Alinhamento medido (DOM), não a olho.
5. Não refazer aprovados à toa: a implementação só precisa das cores certas, com cuidado.

## Plano do app (em andamento)
- `work/s435/implementar/PLANO-IMPLEMENTAR-APP-23-11.md`: 7 partes, com o ÍNDICE do último aprovado de cada item no fim.
- Publicado pela APP:
  - Parte 1 = v632 (base visual)
  - Parte 2 = v633 (Ajustes, ⏻, Fornecedores)
  - Parte 3 = v634 (cadastro)
- A Parte 4 (Titan) estava em curso. Ver o status e work/s436/CONTINUAR-AQUI.md.
- Conferência das Partes 1–3: `work/s435/conf634/`.
  - Recado à APP com 4 achados: Despesas "+ Nova" em pílula; Fornecedores com "Editar" e a lixeira no título do lote; Sons e avisos não abriu; subtítulos explicativos.

## Reclamação de 24/11 02:28 — TRATADA 29/11 (Fila 108)
`work/s435/desvios/DESVIOS-24-11.md`: D00–D09 com imagem Aprovado × Publicado (v641), a causa e a prova do Argus. D00 (app.js 640 × sw 641: o APK não atualiza) foi por recado à APP, para a v642. O resto entra depois da Fase 3. D06 (janela do backup) e D07 (Pendências) esperam esboço da ESBOCO.

## Pedido do dono 29/11 15:00 ("sim") — em partes
1. ✅ APP-MAPA.md refeito como lugar único (29/11).
2. ✅ O índice do plano aponta para o mapa.
3. ⏳ O Argus passa a ler o mapa (plantas com D = erro guardado; regravar do aprovado quando a APP consertar).
4. ⏳ Trava no Argus: sem selo se uma aprovação entrar sem o mapa atualizado no mesmo commit.
Cada parte com o "sim" do dono antes da próxima.

## Pendências da ESBOCO achadas em 29/11
- Travas do setor do SITE no Argus ("uma regra só por assunto", `.ulin` 3× no loja.html): são da ESBOCO (recado de 28/11, citado no continuar-daqui da PLANTAS).
- Esboços sem aprovado: janela "Arquivo de backup" (D06) e Pendências (D07).
- Trava do mapa no Argus (aviso até a v642 publicada; depois FALHA): sem selo sem a aprovação na lista viva e no mapa, ou com outro arquivo de aprovados.
- ✅ 29/11 16:15: os 6 documentos velhos de aprovados e os 2 programas foram para work/obsoletos/aprovados-velhos-29-11/ (backup backup-2026-11-29-antes-organizar-aprovados conferido). Falta o dono decidir docs/FALTA-PARA-LANCAR.md.

## Cuidado aprendido (29/11)
- O `tools/status.py` faz commit de TUDO o que estiver preparado (git add) no main. Preparar (git add / git mv) só logo antes do meu próprio commit, nunca antes de rodar `comeco`/`fim`. Em 29/11 isso dividiu a mudança dos aprovados velhos em dois commits (completada no 79a8aa50; nada perdido).

## Outras pendências
- NUVEM: perguntas do dono de 23/11 13:39 sobre o cupom que sai da conta da cliente, a sincronização e o cadastro no balcão (resposta ainda não vista).
- Decisão do dono: os subtítulos explicativos que ficaram (Catálogo, Clientes, Fornecedores) saem?
- Fora: o Estúdio (até o dono liberar). Post do Semp: 76c reprovado, novo rumo a definir.

- 29/11 19:21 LIÇÃO: o `status.py fim` NÃO grava arquivos JÁ EXISTENTES que mudaram (só os novos e o status). Depois de editar mapa/lista viva/memória, fazer `git commit` + `git push` próprio e conferir `git status` limpo.
