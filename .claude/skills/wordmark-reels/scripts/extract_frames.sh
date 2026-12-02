#!/usr/bin/env bash
# Turn a reference video into frame grids you can view with the Read tool.
# Usage: extract_frames.sh <video> <outdir> [frames=16]
# Writes <outdir>/<name>_grid.jpg (4x4 evenly spaced frames) and <outdir>/<name>_end.jpg (last frame before the end card).
set -euo pipefail
video="$1"; out="$2"; n="${3:-16}"
mkdir -p "$out"
name="$(basename "${video%.*}")"
dur="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")"
cols=4; rows=$(( (n + cols - 1) / cols ))
ffmpeg -v error -y -i "$video" -vf "fps=${n}/${dur},scale=270:-1,tile=${cols}x${rows}" -frames:v 1 "$out/${name}_grid.jpg"
# A frame about 4s from the end usually shows the last finished logo (the end card takes about 3s)
t=$(awk -v d="$dur" 'BEGIN{t=d-4; if(t<0)t=0; print t}')
ffmpeg -v error -y -ss "$t" -i "$video" -frames:v 1 -vf "scale=540:-1" "$out/${name}_end.jpg"
echo "$out/${name}_grid.jpg"
echo "$out/${name}_end.jpg"
echo "duration=${dur}s"
