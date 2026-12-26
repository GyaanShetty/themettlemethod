# two workers, one reel each
one(){ r=$1; n=$(python3 snd.py $r) || { echo FAIL $r; return; }; rm -f seg/$r.mp4; python3 cap.py $r r 0 $n seg/$r.mp4 && echo "$r $n done $(date +%T)"; }
export -f one; printf '%s\n' "$@" | xargs -P2 -I{} bash -c 'one {}'
