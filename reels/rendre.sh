#!/bin/bash
# Rend un ou plusieurs montages. Usage : ./rendre.sh <dossier des rushs> <dossier de travail> 01-avant-apres 02-ambiance ...
set -e
cd "$(dirname "$0")"; R=$1; W=$2; shift 2; mkdir -p exports
for n in "$@"; do
  node textes.js montages/$n.json $W/$n/txt
  python3 monter.py montages/$n.json $R $W/$n exports/$n.mp4
  ffmpeg -y -v error -i exports/$n.mp4 -vf "fps=1,scale=180:320,tile=20x1" -frames:v 1 $W/$n-controle.jpg
done
