# ESBOCO (S435) — continuar daqui (troca de conta do dono) · 29/11/2026 14:00

Uma sessão nova de esboços (ESBOCO) começa por ESTE arquivo, depois pelo CLAUDE.md (raiz), pelo docs/MEMORIA-PROJETO.md (o fim) e pelo docs/FALTA-APROVAR-15-11.md (o fim).
Rodar `python3 tools/status.py ler ESBOCO` antes de tudo.

## Quem é a ESBOCO
Faz só esboço, estudo e conferência do APP (o app de gestão da loja). Nunca mexe em src/, www/, catalogo, functions/ ou firestore.rules.
O site é da SITE e as ideias são da IDEIAS: a ESBOCO não mostra ao dono coisa do site.
Responde em português, curto, e diz sempre o que foi testado no simulador e o que NÃO foi testado em aparelho real.

## Ferramentas (lugar único)
- `work/s435/varredura/aprovados.py`: o estado APROVADO que todo esboço aplica, em `aplica(pg)` e `ajustes(pg)`.
  - Contém: barras, botões, campos, ícones, títulos, avisos, textos, sem emoji e a cor oficial (CORES/CORLIT).
  - Toda aprovação nova entra aqui.
- `work/s435/varredura/cartao_luxo.js`: o cartão de cupom de LUXO que o cliente recebe (functions/email.js luxo()).
  - Temas: vinho no tom oficial, preto e ouro, Natal, Mães e Pais.
- Simulador: `work/s349/ap.py` (`ap.abre(pw, tela, escuro, 'celular', base=False)` = o app de hoje).
- Medidor: `work/kit/mede.py` (`M.percorre`).
  - Ele NÃO pega um texto encostando num botão da mesma linha: conferir sempre olhando a imagem.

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

## PENDENTE — o dono reclamou (24/11 02:28) e ainda NÃO foi tratado
Ele mandou 6 prints do app real, já com a Parte 4. Os prints NÃO estão no repositório, porque o repositório é público e eles têm contas da loja.
Recado dele: "olha quantos botões ficaram desalinhados e não está como a gente aprovou nos esboços, o sistema de navegação usando botão voltar não funciona… do que adianta se vocês erram e no final ficam gastando token à toa".
O que aparece nos prints:
- **Fornecedores:** a frase "Compras e lotes, de cada distribuidora" fica em cima do título (sobreposta). O botão é "+ Adicionar" em pílula (devia ser o + redondo). O vazio usa uma bolinha rosa e um texto longo.
- **Pendências:** os botões "Ver margem" e "Ver conta" quebram em 2 linhas (L4). Os textos são longos e repetidos. "Conferir o caixa" e "Caixa de hoje não bate" estão duplicados.
- **Regras (Preços › Regras):** os campos da taxa ficam numa caixa com um arco embaixo (não é a linha fina do 82). O "∧" está desalinhado. O texto explicativo ficou embaixo.
- **Ajustes › Cópias e nuvem › janela "Arquivo de backup":**
  - "Voltar no tempo" está centrado, com o "›" solto embaixo (devia ser uma linha);
  - "Exportar" e "Importar" estão como dois botões grandes;
  - a janela abre por cima da lista.
- **Preços e Atacado:** parecem certos (Titan), com o ⏻ verde e as linhas.
- **O botão voltar (do aparelho e o "‹")** não funciona na navegação, segundo o dono.

Próximo passo da ESBOCO: conferir com o app REAL (v635+), listar cada desvio com imagem Aprovado × Publicado e levar à APP, com a causa de cada um (regra 12: lógica, não remendo).
Pedir uma prova nova ao Argus para cada desvio (navegação voltar, L4 em botões, sobreposição de subtítulo).

## Outras pendências
- NUVEM: perguntas do dono de 23/11 13:39 sobre o cupom que sai da conta da cliente, a sincronização e o cadastro no balcão (resposta ainda não vista).
- Decisão do dono: os subtítulos explicativos que ficaram (Catálogo, Clientes, Fornecedores) saem?
- Fora: o Estúdio (até o dono liberar). Post do Semp: 76c reprovado, novo rumo a definir.
