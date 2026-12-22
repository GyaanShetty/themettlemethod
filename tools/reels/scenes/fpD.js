export default P=>{
 P.text('THE QUESTION',540,300,0,.4,'n');
 P.circ(540,860,250,.2,.9);P.text('?',540,960,.9,.3,'big',undefined,300);
 P.text('What is',540,1270,1.6,.5,'big',undefined,80);P.text('actually true?',540,1380,2.1,.8,'s',undefined,110);
 P.line([[330,1410],[750,1405]],3.0,.5,'ink ox');
 return {dur:5.8,caps:[[0,5.8,'First principles asks one question.']]}}
