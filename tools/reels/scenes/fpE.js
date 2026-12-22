export default P=>{
 P.text('STRIP IT DOWN',540,300,0,.4,'n');
 P.rect(240,420,600,260,.1,.6);P.text('the problem',540,575,.5,.5,'c',undefined,60);
 P.arrow(540,710,540,820,.9);
 const a=['"everyone does it"','"it must cost a lot"','"I need help"'];
 a.forEach((s,i)=>{P.text(s,540,920+i*120,1.2+i*.35,.4,'c');P.strike(250,830,905+i*120,2.3+i*.3)});
 P.rect(300,1300,480,150,3.4,.5,'ink ox');P.text('the facts',540,1395,3.8,.5,'s');
 return {dur:4.8,caps:[[0,4.8,'Strip away every assumption.']]}}
