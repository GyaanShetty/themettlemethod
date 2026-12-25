import cv2,glob,os
from rembg import remove,new_session
s=new_session('u2net_human_seg')
for f in sorted(glob.glob('ob/*.png'))[::2]:
    o='obm/'+os.path.basename(f)
    if os.path.exists(o):continue
    cv2.imwrite(o,remove(cv2.resize(cv2.imread(f),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),session=s,only_mask=True))
