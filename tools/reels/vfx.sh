# usage: vfx.sh in.mp3 out.wav   — Mettle voice: deeper, warm, soft room
ffmpeg -v error -y -i "$1" -af "aresample=44100,asetrate=44100*0.92,aresample=44100,atempo=1.0,equalizer=f=110:t=q:w=1:g=4,equalizer=f=3200:t=q:w=1.5:g=-2,equalizer=f=7000:t=q:w=1:g=-3,acompressor=threshold=-18dB:ratio=3:attack=10:release=200,aecho=0.8:0.5:45|90:0.18|0.10,loudnorm=I=-16:TP=-1.5" "$2"
