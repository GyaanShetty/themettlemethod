export default P=>{
 P.text("TODAY'S TASK",540,300,0,.4,'n');
 P.rect(140,380,800,1180,.1,.9);
 P.text('My assumptions',190,500,.8,.5,'c','start');
 ['I need more money','I need permission','it is too late'].forEach((s,i)=>{P.text('— '+s,210,620+i*110,1.4+i*.5,.5,'c','start',46);P.strike(200,890,605+i*110,3.2+i*.45)});
 P.line([[190,1010],[890,1010]],4.8,.4,'ink thin');
 P.text('The one step left',190,1120,5.2,.5,'c','start');
 P.line([[210,1270],[880,1265]],6.2,.6);P.text('do it today',540,1420,7.3,.6,'s');
 return {dur:9.9,caps:[[0,3.4,'Write every assumption you hold.'],[3.4,6.2,'Cross out what you cannot prove.'],[6.2,9.9,'Do the one step that remains.']]}}
