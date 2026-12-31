"use strict";
// Exact historical nominal-day arithmetic; not a verified official calendar or a birth record.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
 const F=10590n,K=36n,U=F*K,Y=3867940n*K,mod=(a,b)=>(a%b+b)%b;
 const T=(d,p,s)=>BigInt(d)*U+BigInt(p)*K+BigInt(s);
 const q=Y/24n,literal=T(15,5314,6),mid=T(0,4628,12),hou=T(5,771,14),gua=T(6,925,24),tu=T(3,462,30);
 const checks=[24n*q===Y,2n*q-30n*U===mid,3n*hou===q,5n*gua===2n*q,5n*tu===q,q===T(15,2314,6)];
 if(!checks.every(Boolean)||literal-q!==3000n*K)throw Error("parameter consistency");
 function frac(a,b){function gcd(x,y){return y?gcd(y,x%y):x<0n?-x:x}let g=gcd(a,b);return `${a/g}/${b/g}`;}
 function jdn(y,m,d){const a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083;}
 const birthJDN=jdn(1035,11,3),day=(birthJDN+49)%60;if(G[day]!=="辛亥")throw Error("date");
 const n=97556340n+11n,w=mod(n*Y,60n*U);
 function branch(step){const x=w+21n*step,i=Number(mod(x/U,60n)),offset=((i-day+90)%60)-30;return {day:G[i],fraction:frac(mod(x,U),U),offsetFromBirth:offset,relativeNominalHours:24*(offset+Number(mod(x,U))/Number(U)),month:offset<0?"丁亥":"丙戌"};}
 const a=branch(literal),c=branch(q);if(a.day!=="乙卯"||a.offsetFromBirth!==4||c.day!=="己酉"||c.offsetFromBirth!==-2||a.month!=="丙戌"||c.month!=="丁亥")throw Error("case");
 if(S[(2*(S.indexOf("乙")%5)+2+9)%10]+B[(2+9)%12]!=="丁亥"||S[(2*(S.indexOf("辛")%5)+11)%10]+"亥"!=="己亥")throw Error("stems");
 return{status:"PASS",checks,meanYearDays:Number(Y)/Number(U),qiceUnits:Number(q-15n*U)/36,annualMismatchDays:frac(24n*literal-Y,U),lidongMismatchDays:frac(21n*(literal-q),U),birthJDN,winter:G[Number(w/U)],literal:a,consistent:c};
}
console.log(JSON.stringify(verify(),null,2));
