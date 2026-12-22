export default P=>{
 P.text('THE FOUR PILLARS',540,300,0,.4,'n');
 P.line([[110,700],[540,470],[970,700],[110,700]],.2,.9);
 P.line([[90,725],[990,725]],.9,.3);
 const xs=[150,370,590,810],L=['MIND','BODY','FAITH','BONDS'];
 const nm=['Mind','Body','Faith','Relationships'];
 xs.forEach((x,i)=>{P.column(x,740,120,560,1.1+i*.35,.8);P.text(nm[i],x+60,1400,2.6+i*1.0,.5,'c',undefined,i==3?36:44)});
 P.line([[70,1320],[1010,1320]],2.4,.3);P.line([[50,1350],[1030,1350]],2.5,.3);
 // crack in one column at in3 (starts ~7.1)
 P.line([[835,760],[870,900],[845,1000],[890,1120],[860,1300]],7.3,.9,'ink ox');
 P.line([[870,900],[905,950]],7.9,.3,'ink ox thin');P.line([[845,1000],[815,1050]],8.1,.3,'ink ox thin');
 P.text('neglect one',540,1530,8.3,.5,'s');
 return {dur:10.4,caps:[[0,7.0,'Mind. Body. Faith. Relationships.'],[7.0,10.4,'Neglect one, and the whole temple cracks.']]}}
