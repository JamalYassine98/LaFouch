@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === LaFouch: instalando voz e fala (grátis, só no seu PC). Demora 20-40 min. ===
echo (tudo fica gravado em instalar-log.txt para o Claude conferir)
call :tudo > instalar-log.txt 2>&1
type instalar-log.txt | findstr /i /c:"ERRO" /c:"PRONTO"
echo.
echo Terminou. Avise o Claude: "instalei".
pause
exit /b

:tudo
echo [1/5] programas base
py -3.10 --version || winget install -e --id Python.Python.3.10 --accept-source-agreements --accept-package-agreements
where git || winget install -e --id Git.Git --accept-source-agreements --accept-package-agreements
where ffmpeg || winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
py -3.10 --version || (echo ERRO: Python 3.10 instalado agora - FECHE esta janela e rode 1-instalar.bat de novo & exit /b)
where ffmpeg || (echo ERRO: ffmpeg instalado agora - FECHE esta janela e rode 1-instalar.bat de novo & exit /b)
nvidia-smi

echo [2/5] voz: Chatterbox + Kokoro
if not exist venv-voz py -3.10 -m venv venv-voz
venv-voz\Scripts\python -m pip install -U pip
venv-voz\Scripts\pip install chatterbox-tts kokoro soundfile || echo ERRO: instalar voz
venv-voz\Scripts\pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124 --force-reinstall --no-deps || echo ERRO: torch da voz
venv-voz\Scripts\python -c "import torch;print('VOZ placa:',torch.cuda.is_available())"

echo [3/5] fala: MuseTalk
if not exist MuseTalk git clone https://github.com/TMElyralab/MuseTalk.git
if not exist venv-fala py -3.10 -m venv venv-fala
venv-fala\Scripts\python -m pip install -U pip "setuptools<70" wheel
venv-fala\Scripts\pip install torch==2.0.1 torchvision==0.15.2 torchaudio==2.0.2 --index-url https://download.pytorch.org/whl/cu118 || echo ERRO: torch da fala
venv-fala\Scripts\pip install -r MuseTalk\requirements.txt || echo ERRO: requisitos MuseTalk
venv-fala\Scripts\pip install -U openmim
venv-fala\Scripts\mim install mmengine
venv-fala\Scripts\mim install "mmcv==2.0.1" || echo ERRO: mmcv
venv-fala\Scripts\mim install "mmdet==3.1.0" || echo ERRO: mmdet
venv-fala\Scripts\mim install "mmpose==1.1.0" || echo ERRO: mmpose

echo [4/5] pesos do MuseTalk
pushd MuseTalk
if not exist ..\venv-baixar py -3.10 -m venv ..\venv-baixar
..\venv-baixar\Scripts\pip install -U "huggingface_hub[hf_xet]"
set HF=..\venv-baixar\Scripts\hf
%HF% download TMElyralab/MuseTalk --local-dir models || echo ERRO: pesos MuseTalk
%HF% download stabilityai/sd-vae-ft-mse --local-dir models\sd-vae --include "config.json" "diffusion_pytorch_model.bin" || echo ERRO: vae
%HF% download openai/whisper-tiny --local-dir models\whisper --include "config.json" "pytorch_model.bin" "preprocessor_config.json" || echo ERRO: whisper
%HF% download yzd-v/DWPose --local-dir models\dwpose --include "dw-ll_ucoco_384.pth" || echo ERRO: dwpose
%HF% download ByteDance/LatentSync --local-dir models\syncnet --include "latentsync_syncnet.pt" || echo ERRO: syncnet
%HF% download ManyOtherFunctions/face-parse-bisent --local-dir models\face-parse-bisent --include "79999_iter.pth" "resnet18-5c106cde.pth" || echo ERRO: face-parse
popd
if not exist MuseTalk\models\musetalkV15\unet.pth echo ERRO: pesos do MuseTalk faltando

echo [5/5] conferindo
venv-fala\Scripts\python -c "import torch,mmcv;print('FALA placa:',torch.cuda.is_available(),'mmcv',mmcv.__version__)" || echo ERRO: conferir fala
echo PRONTO
exit /b
