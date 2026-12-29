# enc.sh frames wav seconds out
ffmpeg -v error -y -framerate 60 -i $1/%05d.jpg -i $2 -t $3 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 16 -maxrate 25M -bufsize 30M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart $4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames:format=duration,size -of csv=p=0 $4 | tr '\n' ' '
