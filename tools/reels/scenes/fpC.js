export default P=>{
 P.text('MENTAL MODEL · I',540,300,0,.4,'n');P.text('FIRST PRINCIPLES',540,400,.1,.7,'h');
 P.line([[300,440],[780,440]],.6,.4,'ink ox');
 [[140],[440],[740]].forEach(([x],i)=>{P.rect(x,820,200,200,.9+i*.55,.45);if(i)P.arrow(x-80,920,x-15,920,.8+i*.55)});
 P.text('copy',240,1090,1.4,.3,'s');P.text('copy',540,1090,1.95,.3,'s');P.text('copy',840,1090,2.5,.3,'s');
 P.text('same old answer',540,1260,2.2,.5,'c');
 return {dur:3.4,caps:[[0,3.4,'Copying never reaches a new answer.']]}}
