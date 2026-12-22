#!/bin/sh
# Donguyu site boylarina kodlar. Kullanim: kodla.sh dongu.mkv sehir|beton|sehir-mobil
g="$1"; ad="$2"; o=assets/arkaplan
k() { ffmpeg -v error -y -i "$g" -vf "$2,format=yuv420p" -c:v libx264 -preset slow -crf $3 -g 60 -threads 6 -movflags +faststart -an $o/$1.mp4 && ffmpeg -v error -y -i $o/$1.mp4 -frames:v 1 -c:v libwebp -quality 78 -compression_level 6 $o/$1.webp; }
case "$ad" in
 sehir) k sehir-1920 scale=1920:-2:flags=lanczos 26 & k sehir-2560 scale=2560:-2:flags=lanczos 26 & ;;
 sehir-mobil) k sehir-mobil scale=1080:2342:flags=lanczos 25 & ;;
 # %40 gorunurlukte arka plan: yuksek sikistirma gozle gorulmez. Telefon kirpmasi object-position 58% ile ayni yeri tutar.
 beton) k beton-1920 scale=1920:-2:flags=lanczos 28 & k beton-mobil "scale=1920:-2:flags=lanczos,crop=960:1080:557:0" 29 & ;;
esac; wait
