#!/usr/bin/env bash
# film.sh <name> <recording> <from> <seconds> : one silent 720p loop (its end is folded into its start) and its poster
F="$(dirname "$0")/../assets/film"; X=0.6
ffmpeg -y -v error -ss "$3" -t "$(python -c "print($4+$X)")" -i "$2" -filter_complex "[0:v]scale=1280:720:flags=lanczos,fps=30,format=yuv420p,split[a][b];[a]trim=0:$X,setpts=PTS-STARTPTS[h];[b]trim=$X,setpts=PTS-STARTPTS[t];[t][h]xfade=transition=fade:duration=$X:offset=$(python -c "print(round($4-$X,2))")[v]" -map "[v]" -an -c:v libx264 -preset slow -crf 25 -movflags +faststart "$F/$1.mp4"
ffmpeg -y -v error -ss "$(python -c "print($3+$X)")" -i "$2" -frames:v 1 -vf scale=1920:1080 -c:v libwebp -quality 80 "$F/$1.webp"
