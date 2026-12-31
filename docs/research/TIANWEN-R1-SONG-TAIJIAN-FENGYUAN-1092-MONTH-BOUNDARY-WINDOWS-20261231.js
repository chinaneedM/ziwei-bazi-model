"use strict";
// Reconstructed calendar arithmetic, not official surviving almanacs or certified births. Dates Julian.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
 const mod=(a,b)=>(a%b+b)%b, nmod=(a,b)=>(a%b+b)%b;
 function jdn(y,m,d){const a=Math.floor((14-m)/12),v=y+4800-a,u=m+12*a-3;return d+Math.floor((153*u+2)/5)+365*v+Math.floor(v/4)-32083;}
 function date(j){let c=j+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153);return [d-4800+Math.floor(m/10),m+3-12*Math.floor(m/10),e-Math.floor((153*m+2)/5)+1].map((x,i)=>i?String(x).padStart(2,"0"):String(x)).join("-")}
 const civil=[[1092,2,10,"甲申"],[1092,3,11,"甲寅"],[1092,4,10,"甲申"],[1092,5,9,"癸丑"],[1092,6,8,"癸未"],[1092,7,8,"癸丑"],[1092,8,6,"壬午"],[1092,9,5,"壬子"],[1092,10,4,"辛巳"],[1092,11,2,"庚戌"],[1092,12,2,"庚辰"],[1092,12,31,"己酉"],[1093,1,30,"己卯"]];
 const anchors=civil.map(([y,m,d,g])=>{let j=jdn(y,m,d);if(G[nmod(j+49,60)]!==g)throw Error("table date mismatch "+[y,m,d,g]);return j});
 const models=[{name:"Fengyuan_Li",U:23700n*360n,Y:8656273n*360n,n:83185070n+18n,printed:15n*23700n*360n+5178n*360n+15n},{name:"Guantian_plus1",U:12030n*36n,Y:4393880n*36n,n:5944808n,printed:15n*12030n*36n+2628n*36n+12n}];
 function gcd(a,b){return b?gcd(b,a%b):a}
 function frac(x,u){let g=gcd(x,u);return `${x/g}/${u/g}`}
 function term(model,i,j){const {U,Y,n,printed}=model;let q=Y/24n;if(q!==printed)throw Error("qice");let w=mod(n*Y,60n*U),z=w+BigInt(3+2*i)*q;
 let g=Number(mod(z/U,60n)),off=nmod(g-nmod(j+49,60)+30,60)-30;
 let tick=mod(z,U);return{day:G[g],date:date(j+off),jdn:j+off,frac:frac(tick,U),offset:off}}
 let rows=anchors.map((j,i)=>{let [f,g]=models.map(m=>term(m,i,j));let maxTerm=Math.max(f.jdn,g.jdn),minTerm=Math.min(f.jdn,g.jdn);let lo,hi,kind;
 if(maxTerm<j){lo=maxTerm+1;hi=j-1;kind="節新/朔舊"}else if(minTerm>j){lo=j;hi=minTerm-1;kind="朔新/節舊"}else {lo=1;hi=0;kind="none"}
 return {i:i+1,shuo:date(j),gz:civil[i][3],feng:f,guan:g,window:lo<=hi?[date(lo),date(hi)]:[],days:Math.max(0,hi-lo+1),kind};});
 let b=anchors[11]+7,day=G[nmod(b+49,60)],month=S[(2*(S.indexOf("壬")%5)+2+11)%10]+B[(2+11)%12],hour=S[(2*(S.indexOf(day[0])%5)+10)%10]+"戌";
 if(date(b)!=="1093-01-07"||day!=="丙辰"||month!=="癸丑"||hour!=="戊戌"||rows[11].feng.day!=="戊申"||rows[12].feng.day!=="己卯"||rows[11].guan.day!=="戊申"||rows[12].guan.day!=="己卯")throw Error("case");
 if(!(rows[11].feng.jdn<b&&b<rows[12].feng.jdn&&rows[11].guan.jdn<b&&b<rows[12].guan.jdn))throw Error("branch");
 const total=rows.reduce((a,x)=>a+x.days,0);
 if(total!==64||rows.some(x=>x.feng.date!==x.guan.date)||rows.filter(x=>x.days>0).length!==11||rows[12].days!==0||83185277n-83185070n!==1281n-1074n||5944997n-5944808n!==1281n-1092n)throw Error("window or epoch");
 return {status:"PASS",case:{date:date(b),lunarday:8,day,month,hour},windowDays:total,rows:rows.map(({i,shuo,gz,feng,guan,window,days,kind})=>({i,shuo,gz,feng:[feng.date,feng.frac],guan:[guan.date,guan.frac],window,days,kind}))}
}
console.log(JSON.stringify(verify(),null,2));
