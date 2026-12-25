r=$1; n=$(python3 snd.py $r) || exit 1; h=$((n/2))
python3 cap.py $r r 0 $h seg/$r.a.mp4 & python3 cap.py $r r $h $n seg/$r.b.mp4 & wait
printf "file 'seg/$r.a.mp4'\nfile 'seg/$r.b.mp4'\n" > l_$r.txt
ffmpeg -v error -y -f concat -safe 0 -i l_$r.txt -i mix_$r.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 25 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.2:LRA=11" -ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart out/$r.mp4
python3 cap.py $r cover out/$r-cover.jpg; ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv=p=0 out/$r.mp4 | tr '\n' ' '; ls -la out/$r.mp4 | awk '{print $5}'
