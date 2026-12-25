import subprocess,sys,json,shutil,os
r=sys.argv[1];D=json.load(open('words.json'));L={'inversion':'i1 i2 i3 i4 i5 i6','circle':'c1 c2 c3 c4 c5','memento':'m1 m2 m3 m4 m5','moon':'j1 j2 j3 j4'}[r].split()
c=.15
for k in L:c+=D[k]['d']+.2
n=round((c+1.2)/.62);shutil.rmtree('st_'+r,1);os.mkdir('st_'+r)
subprocess.run(['python3','cap.py',r,'stills','st_'+r]+[f'{.05+i*.62:.2f}' for i in range(n)]);subprocess.run(['python3','sheet.py','st_'+r,f'/tmp/{r}.jpg','10']);print(r,n)
