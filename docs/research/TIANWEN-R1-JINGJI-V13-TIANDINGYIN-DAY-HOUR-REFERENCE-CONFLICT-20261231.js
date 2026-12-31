"use strict";
// Nominal legal day/hour labels under conventional five-rat rule only; not actual historical dates or predictions.
function verify(){
  const S="甲乙丙丁戊己庚辛壬癸", B="子丑寅卯辰巳午未申酉戌亥", E="木火土金水";
  const N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
  const P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:E.indexOf(N[Math.floor(i/2)]),name:S[i%10]+B[i%12]}));
  const mod=(a,b)=>(a%b+b)%b, get=x=>P.find(p=>p.name===x), hour=(d,b)=>P.find(p=>p.s===mod(2*(d.s%5)+b,10)&&p.b===b);
  const rel=(d,h)=>{
    const a=Math.floor(d.s/2), b=Math.floor(h.s/2), same=d.s%2===h.s%2;
    return [["比肩","劫財"],["食神","傷官"],["偏財","正財"],["七殺","正官"],["偏印","正印"]][mod(b-a,5)][same?0:1];
  };
  const legal=(d,h)=>hour(get(d),get(h).b).name===h;
  const rules=[["庚戌","丙"],["己亥","乙"],["乙巳","辛"],["丙辰","壬"]];
  const positive=rules.map(([d,s])=>({d,s,nayin:E[get(d).n],hours:Array.from({length:12},(_,b)=>hour(get(d),b)).filter(h=>S[h.s]===s).map(h=>({h:h.name,r:rel(get(d),h)}))}));
  const cited=[["丙辰","壬辰"],["丙辰","壬子"],["庚戌","丁亥"],["庚戌","丁丑"],["己亥","乙亥"],["己亥","乙丑"],["己亥","乙未"]].map(([d,h])=>({d,h,legal:legal(d,h),actual:hour(get(d),get(h).b).name,r:rel(get(d),get(h)),alsoPositive:rules.some(([a,s])=>a===d&&s===h[0])&&legal(d,h)}));
  const general=P.flatMap(d=>Array.from({length:12},(_,b)=>({d:d.name,h:hour(d,b).name,r:rel(d,hour(d,b))})));
  const four=[["甲","丙寅"],["乙","己卯"],["庚","甲申"],["辛","丁酉"]].map(([s,h])=>({s,h,r:rel(P.find(p=>S[p.s]===s),get(h)),days:P.filter(p=>S[p.s]===s&&legal(p.name,h)).length}));
  const grade=(y,top)=>top.includes(y)?"上":("甲庚".includes(y)?"次":"未列");
  const gradeDifferences=[...S].filter(y=>grade(y,"乙癸丁")!==grade(y,"乙丙丁"));
  const counts={all:general.length,seven:general.filter(p=>p.r==="七殺").length,threeRule:positive.filter(x=>x.d!=="乙巳").flatMap(x=>x.hours).length,fourRule:positive.flatMap(x=>x.hours).length,exact2621:positive.filter(x=>x.d==="丙辰").flatMap(x=>x.hours).map(x=>x.h),overlap:cited.filter(x=>x.alsoPositive).length,gradeDifferences,gradeDifferenceAbstractTriples:gradeDifferences.length*6};
  if(counts.all!==720||counts.seven!==72||counts.threeRule!==5||counts.fourRule!==6||counts.overlap!==3||cited.filter(x=>!x.legal).length!==2||four.some(x=>x.days!==6)||gradeDifferences.join(",")!=="丙,癸"||counts.gradeDifferenceAbstractTriples!==12)throw Error(JSON.stringify({counts,positive,cited,four}));
  return {status:"PASS",counts,positive,cited,four};
}
console.log(JSON.stringify(verify(),null,2));
