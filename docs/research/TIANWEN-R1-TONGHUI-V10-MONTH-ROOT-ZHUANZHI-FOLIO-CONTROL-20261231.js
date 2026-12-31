"use strict";
// Formal sexagenary labels; not actual historical dates or predictions.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>({i,s:i%10,b:i%12,n:S[i%10]+B[i%12]})),opp=(a,b)=>a.s===b.s&&(a.b+6)%12===b.b,eq=(a,b)=>a.i===b.i;
 const hour=(d,b)=>P.find(x=>x.b===b&&x.s===(2*(d.s%5)+b)%10);
 let pairCounts=[0,0,0,0],counts=Array(8).fill(0),examples={};
 for(const a of P)for(const y of P){[eq(a,y),opp(a,y),eq(a,y)||opp(a,y),a.s===y.s].forEach((x,i)=>pairCounts[i]+=+x);if(opp(a,y)!==((y.i-a.i+60)%60===30))throw Error("opposition");}
 for(const d of P)for(let b=0;b<12;b++){const h=hour(d,b);if(!h)throw Error("hour");for(const y of P){const de=eq(d,y),he=eq(h,y),d2=de||opp(d,y),h2=he||opp(h,y);const vals=[de,he,de||he,de&&he,d2,h2,d2||h2,d2&&h2].map(Number);vals.forEach((x,i)=>counts[i]+=x);const sig=vals.join("");if(!examples[sig])examples[sig]=[d.n,h.n,y.n];}}
 const get=n=>P.find(x=>x.n===n),d=get("庚申");const checks=["庚申","庚寅","庚午","甲寅"].map(y=>{const x=get(y);return{y,same:eq(d,x),oppositeSameStem:opp(d,x),sameStem:d.s===x.s}});
 if(pairCounts.join(",")!=="60,60,120,360"||counts.join(",")!=="720,720,1428,12,1440,1440,2832,48"||!checks[0].same||!checks[1].oppositeSameStem||checks[2].oppositeSameStem||checks[3].sameStem)throw Error("unexpected model");
 return {status:"PASS",pairs:3600,pairCounts,triples:43200,counts,checks,examples};
}
console.log(JSON.stringify(verify(),null,2));
