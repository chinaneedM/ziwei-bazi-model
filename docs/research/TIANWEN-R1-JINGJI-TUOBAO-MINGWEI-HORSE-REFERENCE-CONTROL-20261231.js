"use strict";
// Abstract pillar pairs; not birth dates or a production algorithm.
function verify(){
const s="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥",e="木火土金水",n="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
const P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:e.indexOf(n[Math.floor(i/2)]),name:s[i%10]+b[i%12]}));
function flags(a,b){const H=b.b===[2,11,8,5][a.b%4],F=b.s===(a.s+2)%10,N=b.n===(a.n+2)%5,R=a.n===(b.n+2)%5,C=Math.floor(b.s/2)===(Math.floor(a.s/2)+2)%5;return [H,H&&F,H&&N,H&&F&&N,H&&F&&R,H&&C,H&&(C||(F&&N)),H&&(C||N)].map(Number)}
const pairs=["甲寅:丙申","甲申:丙寅","甲午:丙申","甲戌:丙申","甲子:戊寅","甲子:丙寅","甲寅:戊申","甲子:庚寅"];
const cases=pairs.map(pair=>{const [a,b]=pair.split(":").map(x=>P.find(z=>z.name===x));return{pair,nayin:[e[a.n],e[b.n]],flags:flags(a,b)}});
const counts=Array(8).fill(0);for(const a of P)for(const b of P)flags(a,b).forEach((v,i)=>counts[i]+=v);
const expected=["1,1,1,1,0,0,1,1","1,1,1,1,0,0,1,1","1,1,0,0,1,0,0,0","1,1,0,0,0,0,0,0","1,0,0,0,0,1,1,1","1,1,0,0,1,0,0,0","1,0,0,0,0,1,1,1","1,0,1,0,0,0,0,1"];
const S=P.filter(x=>x.b===[11,2,8,5,8][x.n]).map(x=>x.name).sort();
if(counts.join(",")!=="300,60,60,8,16,60,68,106"||cases.some((x,i)=>x.flags.join(",")!==expected[i])||S.join(",")!==["甲申","丙寅","己亥","辛巳","戊申"].sort().join(","))throw Error("control mismatch");
return {status:"PASS",pairs:3600,columns:["H","HF","HN","HFN","HFR","HC","H(C or FN)","H(C or N)"],counts,cases,selfBirth:S};
}
console.log(JSON.stringify(verify(),null,2));
