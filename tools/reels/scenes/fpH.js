export default P=>{
 P.text('THE REAL NEED',540,300,0,.4,'n');
 P.clock(540,700,200,.2);P.text('2 hours a day',540,1030,1.4,.6,'big',undefined,80);
 P.text('+ a timer',540,1130,2.2,.4,'s');
 P.rect(260,1300,560,160,3.4,.5);P.text('coaching fee',540,1400,3.8,.4,'c',undefined,56);
 P.cross(260,1300,560,160,4.5);P.text('an assumption',540,1560,5.1,.5,'s',undefined,70);
 return {dur:6.8,caps:[[0,3.3,'The real need: two hours a day, and a timer.'],[3.3,6.8,'The fee was an assumption.']]}}
