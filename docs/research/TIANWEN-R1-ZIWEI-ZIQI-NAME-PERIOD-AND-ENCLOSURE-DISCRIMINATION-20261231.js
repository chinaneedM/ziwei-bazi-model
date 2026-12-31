"use strict";
// Idealized mean phase only; no historical epoch, real ephemeris or predictive claim.
function verify(){
 const C=102271792n,Y=3652564n;
 if(C!==28n*Y)throw Error("period identity");
 const mod=(x,m)=>(x%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
 const period=12*28/gcd(12,28),eq=[],reverseEq=[],sameCell=[];
 for(let n=0;n<period;n++){
  if(mod(7*n,84)===mod(3*n,84))eq.push(n);
  if(mod(7*n,84)===mod(-3*n,84))reverseEq.push(n);
  if(mod(n,12)===Math.floor(mod(3*n,84)/7))sameCell.push(n);
 }
 const shifts=[1,12,28,60,84].map(n=>({years:n,yearStep:mod(n,12),qiPhaseNumerator:mod(n,28),qiPhaseDenominator:28,qiSectorNumerator:12*mod(n,28),qiSectorDenominator:28}));
 if(period!==84||eq.join(",")!=="0,21,42,63"||reverseEq.join(",")!=="0,42"||shifts[1].qiPhaseNumerator!==12||shifts[2].yearStep!==4||shifts[3].qiPhaseNumerator!==4)throw Error("model mismatch");
 let phaseCounter=0;
 for(let a=0;a<84;a++)for(let n=0;n<84;n++)for(const sign of [-1,1]){
  const sector=t=>Math.floor(mod(a+sign*3*t,84)/7);
  if(sector(n)===sector(n+12))throw Error("12-year collision");
  if(sector(n)===sector(n+60))throw Error("60-year collision");
  phaseCounter++;
 }
 return {status:"PASS",ancientPeriodDays:Number(C)/1e4,meanYearDays:Number(Y)/1e4,commonYearPeriod:period,alignedEqualPhaseYears:eq,alignedReversedEqualPhaseYears:reverseEq,equalSectorYearsSameZero:sameCell,phaseCounter,shifts}
}
console.log(JSON.stringify(verify(),null,2));
