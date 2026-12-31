"use strict";
// Received-text relation models, not historical birth-frequency estimates, predictions or production rules.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:S[i%10]+B[i%12]}));
 const mod=(x,m)=>(x%m+m)%m,horse=b=>[2,11,8,5][b%4],dun=(s,b)=>mod(2*(s%5)+2+mod(b-2,12),10),rat=(s,b)=>mod(2*(s%5)+b,10),get=n=>P.find(x=>x.n===n);
 const rel=(s,t)=>[["比肩","劫財"],["食神","傷官"],["偏財","正財"],["七殺","正官"],["偏印","正印"]][mod(Math.floor(t/2)-Math.floor(s/2),5)][s%2===t%2?0:1];
 function output(y,d,model){let b=horse(model==="C"?d.b:y.b),s=model==="B"||model==="C"?rat(d.s,b):dun(y.s,b);return{pillar:S[s]+B[b],relation:rel(model==="D"?y.s:d.s,s)}}
 const eq=(a,b)=>a.pillar===b.pillar&&a.relation===b.relation;
 const counts={total:0,ABpillar:0,ACpillar:0,ADrelation:0,ABfull:0,ACfull:0,ADfull:0,all4full:0,yearDunRatAtHorse:0};
 for(let y of P)for(let d of P){let [a,b,c,e]=["A","B","C","D"].map(m=>output(y,d,m));counts.total++;counts.ABpillar+=+(a.pillar===b.pillar);counts.ACpillar+=+(a.pillar===c.pillar);counts.ADrelation+=+(a.relation===e.relation);counts.ABfull+=+eq(a,b);counts.ACfull+=+eq(a,c);counts.ADfull+=+eq(a,e);counts.all4full+=+(eq(a,b)&&eq(a,c)&&eq(a,e));counts.yearDunRatAtHorse+=+(dun(y.s,horse(y.b))===rat(y.s,horse(y.b)))}
 const eg=P.filter(x=>x.s===2).map(d=>({d:d.n,models:["A","B","C","D"].map(m=>output(get("丁巳"),d,m))}));
 const lu={stem:S[dun(3,6)],pillar:S[dun(3,6)]+"午",horseOfDingChou:horse(get("丁丑").b),maOfDingChou:S[dun(3,horse(get("丁丑").b))]+B[horse(get("丁丑").b)]};
 if(counts.total!==3600||counts.ABpillar!==720||counts.ACpillar!==180||counts.ADrelation!==360||counts.all4full!==180||counts.yearDunRatAtHorse!==3600||eg.some(x=>x.models[0].pillar!=="辛亥"||x.models[0].relation!=="正財"||x.models[1].pillar!=="己亥"||x.models[2].pillar==="辛亥"||x.models[3].relation!=="偏財")||lu.pillar!=="丙午"||lu.maOfDingChou!=="辛亥")throw Error(JSON.stringify({counts,eg,lu}));
 return {status:"PASS",counts,eg,lu};
}
console.log(JSON.stringify(verify(),null,2));
