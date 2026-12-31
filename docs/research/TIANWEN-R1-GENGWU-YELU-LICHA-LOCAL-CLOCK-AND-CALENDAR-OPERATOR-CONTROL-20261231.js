"use strict";
// Exact received-table arithmetic. No actual historical birth, no modern ephemeris or production rule.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
 const U=5230n*100000n,Y=1910224n*100000n,M=154445n*100000n,N=20275270n,mod=(a,b)=>(a%b+b)%b;
 const div=(a,b)=>(a-mod(a,b))/b;
 const calc=l=>4359n*BigInt(l),sec=t=>Number(t)*86400/Number(U);
 const show=t=>({dayOffset:Number(div(t,U)),gz:G[Number(mod(BigInt(G.indexOf("壬戌"))+div(t,U),60n))],remainder:Number(mod(t,U))/100000,nominalSeconds:sec(mod(t,U))});
 const base=N*Y,mean=base-mod(base,M);
 const rows=[-20000,0,20000].map(l=>({li:l,correctionSeconds:sec(calc(l)),winter:show(base+calc(l)),meanNewMoon:show(mean+calc(l)),recomputeBeforeLunationFloor:show(div(base+calc(l),M)*M),inJiaoCorrectionOriginalUnits:Number(calc(l))/100000/18}));
 let count={east:0,west:0};
 for(let i=0n;i<5230n;i++){const t=i*100000n;count.east+=+(div(t+calc(20000),U)===1n);count.west+=+(div(t+calc(-20000),U)===-1n);}
 const sample=5000n*100000n,modernSec=(116.39723-66.96445)*240;
 const edgeCase=M-100n*100000n;
 const difference=(div(edgeCase+calc(20000),M)-div(edgeCase,M))*M;
 const east=show(sample+calc(20000)),west=show(100n*100000n+calc(-20000));
 if(rows[1].meanNewMoon.remainder!==3340||rows[0].meanNewMoon.remainder!==2468.2||rows[2].meanNewMoon.remainder!==4211.8||count.east!==871||count.west!==872||difference!==M||east.dayOffset!==1||west.dayOffset!==-1||Math.abs(sec(calc(10000))-7201.101338432122)>1e-8)throw Error(JSON.stringify({rows,count}));
 return {status:"PASS",dayUnits:5230,yearDays:Number(Y)/Number(U),moonDays:Number(M)/Number(U),rows,carryCount:count,exampleEast:east,exampleWest:west,modernSeconds:modernSec,ancientDifferenceSeconds:sec(calc(20000))-modernSec,syntheticLunationIndexDifference:Number(difference/M)};
}
console.log(JSON.stringify(verify(),null,2));
