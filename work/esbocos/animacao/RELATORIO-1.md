# Fala animada do Argus — teste 1 (PC, 06/12)

Grátis, só na placa do PC (RTX 4060 Ti 8 GB). Nada de pesos nem vídeos no repositório.

## 1. Licença
- **ditto-talkinghead** (escolhido): código e pesos Apache-2.0 → serve para a loja.
- **Porém** dois modelos auxiliares que ele usa para achar o rosto vêm do InsightFace (`det_10g.onnx`, `2d106det.onnx`) e são **só não comercial**.
  O LivePortrait que já temos instalado tem o mesmo problema; o JoyVASA (MIT) também depende deles, então não resolve.
- Antes de ir para a loja: trocar esses dois pelo MediaPipe face_landmarker (Apache-2.0; ele já vem junto do ditto e é o que a régua usa).

## 2. Instalação
- `D:\Stella\ferramentas\gesto\ditto-talkinghead\` (ao lado do LivePortrait), venv próprio em Python 3.10, torch 2.6 cu124, caminho PyTorch (2,2 GB de pesos).
- O PC não tem compilador C, então a mistura em Cython (`blend`) ganhou uma versão em numpy na cópia local (mesmo resultado, só mais lenta).
- O código do projeto: `work/stella/ferramentas/gesto/fala.py retrato.jpg fala.wav saida.mp4` (mede tempo e VRAM).

## 3–4. Teste e medidas (argus.jpg 256×256, 3 falas do Argus escolhidas na régua da voz)

| Fala | Vídeo | Geração | s por s de vídeo | VRAM pico (placa toda) |
|---|---|---|---|---|
| 1 PT | 4,24 s | 20,9 s | 4,9 | 5,7 GB |
| 2 ES | 5,12 s | 22,1 s | 4,3 | 5,7 GB |
| 3 PT | 4,96 s | 22,3 s | 4,5 | 5,7 GB |

Carga do modelo ≈ 6,4 s por vez; o ditto usa ≈ 4,4 GB (a placa já tinha 1,3 GB ocupados). Não é tempo real: ≈ 4,5 s de placa por segundo de fala.

Régua do rosto (`regua.py`), antes → depois do `detalhe.py`:

| Fala | Deformação méd / pior | Tremido | Detalhe | Serrilhado | Boca |
|---|---|---|---|---|---|
| 1 PT | 2,08 / 2,65 → 1,77 / 2,46 | 1,19 → 1,41 | **0,17 → 0,39** | 0,30 → 0,52 | 0,31 → 0,29 |
| 2 ES | 1,89 / 3,03 → 1,71 / 2,95 | 1,37 → 1,24 | **0,16 → 0,47** | 0,29 → 0,57 | 0,30 → 0,36 |
| 3 PT | 2,08 / 2,66 → 2,11 / 2,79 | 1,24 → 1,51 | **0,21 → 0,53** | 0,32 → 0,57 | 0,33 → 0,35 |

- O ditto acerta a boca e o movimento, mas desenha o rosto em baixa resolução: o detalhe cai para ~0,17. O `detalhe.py` devolve 2–3× do detalhe do retrato, com tremido parecido.
- O retrato de entrada tem só 256×256: o próximo teste deve usar o retrato grande (pelo menos 512).
- O `detalhe.py` sai sem som; nos vídeos lado a lado o som foi posto de volta.

## 5. Para o dono ver
`D:\Stella\ferramentas\gesto\teste-fala\lado-a-lado-fala1-pt.mp4` (e `-fala2-es`, `-fala3-pt`): da esquerda para a direita, **retrato parado | ditto | ditto + detalhe**, com a voz do Argus.

## Não testado
Tempo real, retrato grande, falas longas (> 6 s), a troca do InsightFace pelo MediaPipe, celular.
