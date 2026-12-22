export default P=>{
 const F=0.58, Q={};
 for(const k of Object.keys(P)){Q[k]=P[k]}
 const W=new Proxy(P,{get:(o,k)=>{const f=o[k];if(typeof f!=='function')return f;
  const pos={path:1,line:1,rect:4,circ:3,text:3,arrow:4,cross:4,strike:3,fig:2,column:4,clock:3,paper:4,img:4,vid:5,hatch:4}[k];
  return (...a)=>{if(pos!==undefined&&typeof a[pos]==='number')a[pos]*=F;if(['path','line','text','rect','circ','column','hatch'].includes(k)){const di={path:2,line:2,text:4,rect:5,circ:4,column:5,hatch:5}[k];if(typeof a[di]==='number')a[di]*=F}return f.apply(o,a)}}});
 const r=(P=>{
 const C='cut/';
 P.text('THE FOUR PILLARS',540,230,0,.4,'n');
 P.img(C+'mind.png',20,290,440,1.2,-6);
 P.vid(C+'gym.webm',560,300,330,400,2.2,5);
 P.img(C+'faith.png',90,660,460,3.2,4);
 P.img(C+'rel.png',560,700,460,4.4,-4);
 const Y=975;
 P.line([[150,Y+170],[540,Y+30],[930,Y+170],[150,Y+170]],.2,.8);
 P.circ(540,Y+110,34,.7,.35);P.circ(540,Y+110,20,.9,.3,'ink thin');
 P.line([[130,Y+185],[950,Y+185]],.9,.25);P.line([[130,Y+225],[950,Y+225]],1.0,.25);
 for(let i=0;i<21;i++)P.line([[145+i*38,Y+185],[145+i*38,Y+203]],1.05+i*.015,.05,'ink thin');
 const xs=[185,385,585,785],nm=['MIND','BODY','FAITH','BONDS'];
 xs.forEach((x,i)=>{P.column(x,Y+235,100,400,1.1+i*.3,.8);P.hatch(x+70,Y+255,22,360,1.8+i*.3,.4,12,'ink thin')});
 P.line([[110,Y+640],[970,Y+640]],2.2,.3);P.line([[90,Y+672],[990,Y+672]],2.3,.3);P.line([[70,Y+704],[1010,Y+704]],2.4,.3);
 const nl=['Mind','Body','Faith','Bonds'];nl.forEach((n,i)=>P.text(n.toUpperCase(),xs[i]+50,Y+762,1.3+i*1.0,.4,'h',undefined,36));
 P.line([[810,Y+245],[850,Y+360],[822,Y+450],[862,Y+560],[835,Y+635]],7.3,.9,'ink ox');
 P.line([[850,Y+360],[885,Y+400]],7.9,.3,'ink ox thin');P.line([[822,Y+450],[795,Y+490]],8.1,.3,'ink ox thin');
 P.text('neglect one',540,Y+838,8.2,.6,'s',undefined,84);
 return {dur:10.4,caps:[]}})(W);return {dur:6.4,caps:[]}}
