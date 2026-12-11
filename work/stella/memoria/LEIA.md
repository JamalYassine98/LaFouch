# A MEMÓRIA DA STELLA (reestruturação, etapa 1, parte 1b · dono 11/12 17:29 "concordo")
Tudo o que ela GUARDA mora aqui, numa pasta só (o endereço `casa.memoria()`, o mesmo que as regras do projeto usam).
Antes a memória estava em duas pastas (`cerebro/` e `memoria/`); em 11/12 só os caminhos e os nomes mudaram — nada no que cada peça
faz, nem nos dados guardados (as coleções da nuvem e os arquivos da caixa do PC são os mesmos). Desenho: `work/esbocos/stella-ferramentas/ESBOCO.md`.
A regra dos fios (dono 11/12 17:11): **só a memória guarda** (só o leitor lê a frase · só a escada chama motor).

## Para que serve (os usos)
- **Responder sem pensar**: a resposta pronta do que ela já sabe (só o que ela não sabe sobe a escada).
- **Ensinar e desensinar**: "Argus, aprende / esquece / mudou: …", a lição que o estudo provou, a que o dono aprovou.
- **Lembrar a conversa**: o que se falou num lugar (reunião, sala, escritório) ela sabe no outro — um Argus só.
- **Achar o que o dono decidiu**: a busca do índice (os olhos antes de propor: regra 2 do CLAUDE.md) e os planos dele.
- **Guardar na nuvem**: a casa dela (`casa.CASA_NUVEM`); o disco do PC é só a cópia (sem internet ela segue e manda depois).

## Quem usa
O vigia (o atendimento: a resposta pronta, os comandos, a conversa) · o pede_stella do Argus (o caderno e as lições na pergunta) ·
o cérebro (o estudo grava lições; o ciclo lê os livros; as ferramentas de consulta "memoria") · as sessões (índice, planos, camadas).

## As portas que JÁ existem (cada uma num arquivo; nenhuma repetida)
| Porta | Arquivo | O que faz |
|---|---|---|
| a resposta pronta | `licoes.py` → `pronta(robo, pergunta)` | a resposta que ela já sabe (fichas, fatos, respostas ensinadas) |
| as lições e as fichas | `licoes.py` → `comando` · `ensina` · `licoes` · `para_o_cerebro` · `fichas`/`ficha` · `fato`/`fatos` · `caso`/`veredito` · `le_livros` | o que ela APRENDE (lições, casos, fichas dos assuntos, os livros de `conhecimentos/`) — `stellaAprendizado` |
| a conversa | `conversa.py` → `lembra` · `recente` | o que ela LEMBRA da conversa, por robô e lugar — `stellaMemoria` |
| o caderno | `caderno.py` (+ `caderno/BASE.md`) → `base` · `anota` · `texto_exemplos` · `placar` | a base de cada robô e o que o dono já julgou em casos parecidos |
| a busca do índice | `indice.py busca "assunto"` | o que o dono decidiu, aprovou ou recusou (a mesma busca dos olhos e da ferramenta "memoria" dos robôs) |
| os planos | `planos.py` → `guarda` · `lista` · `muda` (e `busca` pela linha de comando) | o que o dono PLANEJOU, por ofício → assunto, com o estado |
| as camadas | `camadas.py licao <área> "<lição>" "<fonte>"` · `prova` | a lição que uma sessão aprende; a prova de que nenhum fato se perdeu |
| a guarda da nuvem | `guarda.py` → `le` · `grava` · `acrescenta` | a ÚNICA porta para a nuvem: tudo o que se guarda passa por aqui |
| tirar uma lição | `tira_licao.py` | tirar uma lição errada (com o ofício e o texto exatos) |

## Como se chega aqui
Do código: `sys.path.insert(0, casa.memoria())` e `import licoes` (ou `conversa`, `caderno`, `guarda`, `indice`, `planos`).
Atenção: `ferramentas/voz/regua/` tem OUTRO módulo de aprendizado (o banco de erros da voz) — não é este.

## A porta única (ainda NÃO existe — de propósito)
Hoje cada uso chama o arquivo dele (a tabela acima). A porta única da memória (`porta.py`, no padrão das ferramentas) nasce JUNTO com o
leitor da frase (etapa 2): é ele quem vai chamá-la. Uma porta de fachada agora seria código novo sem ninguém usando.

## Escola (o que ela estuda, a nota, o que falta)
O estudo (`cerebro/estudo.py`, que vai para `cerebro/escola/` na parte 1c) grava aqui as lições que passaram na prova. Juntar os TRÊS
lugares do que ela sabe (os livros de `conhecimentos/`, o caderno, as lições) muda o que ela responde: fica para a etapa 3, com prova própria.

## Provas
`provas/prova_aprende.py` (as lições) · `prova_cerebro_nuvem.py` (a guarda e a conversa na nuvem) · `prova_memoria_porta.py` (a busca) ·
`prova_ata.py` · `prova_camadas.py` · `prova_indice.py`.
