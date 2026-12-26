# freeze the kit so a render is not disturbed by edits: bash snap.sh dir port
D=$1;P=$2;mkdir -p $D;cp *.js *.html *.json *.py *.sh *.ttf *.webp *.png $D/
for d in v ph cut tr wav seg out mx ia ia2 sp;do [ -e $D/$d ]||ln -s $PWD/$d $D/$d;done
sed -i "s/8794/$P/g;s#gen/k8 #$(echo $D|sed 's###') #;s#gen/k8;#$(echo $D|sed 's###');#" $D/*.py $D/*.sh
