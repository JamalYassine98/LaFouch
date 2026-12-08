#!/bin/sh
# O VÍDEO DO ARGUS consertado (dono 08/12 noite: "as animações dele toda bugada"; "o rosto tão para baixo"). A CAUSA, medida quadro a
# quadro no original (www/img/stella/vida/argus-calmo.mp4, 480 quadros a 24/s): ~60% dos quadros são REPETIDOS (ele congela 4 s e
# depois anda aos trancos), há um salto num quadro só (o 250) e a volta do laço pula (fim ≠ começo); e a faixa de cima (16%) é vazia.
# O jeito natural: (1) tirar os quadros repetidos (mpdecimate → 197 quadros que andam de verdade); (2) espalhar o movimento por
# igual, com quadros intermediários de verdade (minterpolate, compensação de movimento) — o aro gira contínuo, calmo; (3) o laço
# fechado: o último 1,5 s se funde no começo (xfade) — fim = começo; (4) tirar a faixa vazia de cima (crop 256×220 a partir do 36)
# e (5) o fundo no MESMO azul-noite da tela (#040a15). Uso: sh video_argus.sh <original.mp4> <saida.mp4>
set -e
O="$1"; S="$2"; T=/tmp/argus_video_$$; mkdir -p $T
ffmpeg -loglevel error -y -i "$O" -vf "mpdecimate=hi=200:lo=64:frac=0.33,setpts=N/TB/24" -an $T/d.mp4
ffmpeg -loglevel error -y -i $T/d.mp4 -vf "setpts=1.6*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -an $T/i.mp4
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/i.mp4)
OFF=$(python3 -c "print(round($L-3,3))"); TB=$(python3 -c "print(round(1.5+5/24,4))")
ffmpeg -loglevel error -y -i $T/i.mp4 -filter_complex "[0:v]crop=256:220:0:36,colorkey=0x101116:0.06:0.08[k];color=c=0x040a15:s=256x220:d=60[bg];[bg][k]overlay=shortest=1,format=yuv444p,split[a][b];[a]trim=start=1.5,setpts=PTS-STARTPTS[A];[b]trim=0:$TB,setpts=PTS-STARTPTS[B];[A][B]xfade=transition=fade:duration=1.5:offset=$OFF,format=yuv420p" -c:v libx264 -preset veryfast -crf 20 -movflags +faststart -an "$S"
rm -rf $T
