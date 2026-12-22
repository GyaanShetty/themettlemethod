export default P=>{
 P.text('BROKEN DOWN',540,300,0,.4,'n');
 P.text('the test',540,430,.2,.4,'c',undefined,60);P.rect(330,470,420,4,.4,.3);
 // 1 four topics
 [0,1,2,3].forEach(i=>P.rect(250+i*150,560,110,110,.8+i*.25,.3));P.text('4 topics',540,740,1.6,.4,'c');
 // 2 past papers free
 P.paper(260,860,190,240,3.0);P.paper(300,890,190,240,3.3);P.text('past papers',760,980,3.6,.4,'c');P.text('free',760,1070,4.1,.3,'s');
 // 3 timed practice
 P.clock(360,1380,120,5.6);P.text('timed',740,1360,6.4,.3,'c');P.text('practice',740,1440,6.7,.4,'s');
 P.rect(170,1250,760,260,7.6,.6,'ink ox');
 return {dur:9.9,caps:[[0,2.6,'Broken down, the test has four topics.'],[2.6,5.4,'Past papers are free.'],[5.4,9.9,'What matters is timed practice.']]}}
