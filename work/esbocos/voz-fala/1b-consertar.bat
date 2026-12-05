@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === LaFouch: completando a instalação (boca falando + pesos). 10-20 min. ===
call :tudo > consertar-log.txt 2>&1
type consertar-log.txt | findstr /i /c:"ERRO" /c:"PRONTO" /c:"OK:"
echo.
echo Terminou. Avise o Claude.
pause
exit /b

:tudo
set PIPX=--trusted-host pypi.org --trusted-host files.pythonhosted.org
set HF_HUB_DISABLE_XET=1
echo [1/3] certificados do Windows (o Kaspersky examina as conexoes)
venv-voz\Scripts\python -m pip install %PIPX% pip-system-certs || echo ERRO: certificados voz
venv-fala\Scripts\python -m pip install %PIPX% pip-system-certs || echo ERRO: certificados fala
if not exist venv-baixar py -3.10 -m venv venv-baixar
venv-baixar\Scripts\python -m pip install %PIPX% pip-system-certs "huggingface_hub>=0.34" || echo ERRO: baixador

echo [2/3] mmpose (sem o chumpy, que nao monta no Windows e o MuseTalk nao usa)
venv-fala\Scripts\python -m pip install %PIPX% "mmpose==1.1.0" --no-deps || echo ERRO: mmpose
venv-fala\Scripts\python -m pip install %PIPX% json_tricks munkres xtcocotools || echo ERRO: pecas do mmpose
venv-fala\Scripts\python -c "from mmpose.apis import inference_topdown;print('OK: mmpose abre')" || echo ERRO: mmpose nao abre

echo [3/3] pesos do MuseTalk
pushd MuseTalk
set HF=..\venv-baixar\Scripts\hf
%HF% download TMElyralab/MuseTalk --local-dir models || echo ERRO: pesos MuseTalk
%HF% download stabilityai/sd-vae-ft-mse --local-dir models\sd-vae --include "config.json" "diffusion_pytorch_model.bin" || echo ERRO: vae
%HF% download openai/whisper-tiny --local-dir models\whisper --include "config.json" "pytorch_model.bin" "preprocessor_config.json" || echo ERRO: whisper
%HF% download yzd-v/DWPose --local-dir models\dwpose --include "dw-ll_ucoco_384.pth" || echo ERRO: dwpose
%HF% download ByteDance/LatentSync --local-dir models\syncnet --include "latentsync_syncnet.pt" || echo ERRO: syncnet
%HF% download ManyOtherFunctions/face-parse-bisent --local-dir models\face-parse-bisent --include "79999_iter.pth" "resnet18-5c106cde.pth" || echo ERRO: face-parse
popd
if exist MuseTalk\models\musetalkV15\unet.pth (echo OK: pesos baixados) else (echo ERRO: pesos do MuseTalk faltando)
echo PRONTO
exit /b
