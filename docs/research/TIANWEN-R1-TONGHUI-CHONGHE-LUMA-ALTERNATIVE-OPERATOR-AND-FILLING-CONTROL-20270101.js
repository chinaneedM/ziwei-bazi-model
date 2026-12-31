"use strict";
// Working transcription, finite nominal pillar-label controls. No complete pattern classifier or predictive inference.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:S[i%10]+B[i%12]}));
 const mod=(x,m)=>(x%m+m)%m,get=(s,b)=>P.find(p=>p.s===s&&p.b===b),month=(y,b)=>get(mod(2*(y.s%5)+2+mod(b-2,12),10),b),hour=(d,b)=>get(mod(2*(d.s%5)+b,10),b);
 const rel=(s,t)=>[["比肩","劫財"],["食神","傷官"],["偏財","正財"],["七殺","正官"],["偏印","正印"]][mod(Math.floor(t/2)-Math.floor(s/2),5)][s%2===t%2?0:1];
 const mapping=[{stem:"甲",target:"酉",officer:"辛",chong:"卯",helpers:"巳丑"},{stem:"乙",target:"申",officer:"庚",chong:"寅",helpers:"子辰"},{stem:"戊",target:"卯",officer:"乙",chong:"酉",helpers:"亥未"},{stem:"己",target:"寅",officer:"甲",chong:"申",helpers:"午戌"}];
 const hidden=["癸","己癸辛","甲丙戊","乙","戊乙癸","丙戊庚","丁己","己丁乙","庚壬戊","辛","戊辛丁","壬甲"];
 for(const m of mapping){let b=B.indexOf(m.target),s=S.indexOf(m.stem),g=S.indexOf(m.officer);if(rel(s,g)!=="正官"||!hidden[b].includes(m.officer)||B[mod(b+6,12)]!==m.chong||[...m.helpers].map(x=>mod(B.indexOf(x)-b,12)).sort((a,b)=>a-b).join(",")!=="4,8")throw Error("mapping");}
 const counts={all:0,absent:0,none:0,onlyChong:0,onlyHe:0,both:0};let examples={};
 for(const y of P)for(let b=0;b<12;b++)for(const d of P.filter(x=>x.s===1))for(let hb=0;hb<12;hb++){
  let m=month(y,b),h=hour(d,hb);if(!m||!h)throw Error("legal labels");let q=[y,m,d,h];counts.all++;
  if(q.some(p=>p.b===8||p.s===6))continue;
  counts.absent++;
  let bs=new Set(q.map(x=>x.b)),c=bs.has(2),a=bs.has(0)&&bs.has(4);
  let k=c?(a?"both":"onlyChong"):(a?"onlyHe":"none");counts[k]++;if(!examples[k])examples[k]=q.map(x=>x.n).join(" ");
 }
 if(JSON.stringify(counts)!==JSON.stringify({all:51840,absent:30000,none:22122,onlyChong:7020,onlyHe:774,both:84})||counts.absent!==counts.none+counts.onlyChong+counts.onlyHe+counts.both)throw Error("counts");
 const union=counts.onlyChong+counts.onlyHe+counts.both;
 if(union!==7878||union-counts.both!==7794)throw Error("comparison");
 return{status:"PASS",mapping,counts,examples,intersection:counts.both,union,scope:"necessary structural comparisons only; no full pattern or real-calendar reachability"};
}
console.log(JSON.stringify(verify(),null,2));
