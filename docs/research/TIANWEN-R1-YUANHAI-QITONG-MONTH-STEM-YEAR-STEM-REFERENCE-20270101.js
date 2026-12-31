"use strict";
// Nominal sexagenary labels and comparison hypotheses only. No historical calendar reachability or prediction claim.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:S[i%10]+B[i%12]})),mod=(x,n)=>(x%n+n)%n;
 const dun=(s,b)=>mod(2*(s%5)+2+mod(b-2,12),10);
 const month=(y,m)=>({s:dun(y.s,mod(m+1,12)),b:mod(m+1,12)});
 const pal=(m,h)=>mod(4-m-h,12);
 const output=(s,b)=>S[dun(s,b)]+B[b];
 const found=[],counts={total:0,same:0,different:0},byMonth=Array.from({length:12},(_,i)=>({month:i+1,total:0,same:0})),examples=[];
 for(const y of P)for(let m=1;m<=12;m++){
  const M=month(y,m);if(M.s%2!==M.b%2)throw Error("illegal month");
  if(S[M.s]+B[M.b]==="甲子")found.push(y.n);
  for(let h=0;h<12;h++){
   const b=pal(m,h),a=output(y.s,b),c=output(M.s,b);
   counts.total++;byMonth[m-1].total++;
   if(a===c){counts.same++;byMonth[m-1].same++;}else counts.different++;
   if((a===c)!==(y.s%5===M.s%5))throw Error("equivalence");
   if(m===11&&h===2&&S[M.s]+B[M.b]==="甲子")examples.push({year:y.n,month:"甲子",hour:"寅",palace:B[b],yearRef:a,monthRef:c});
  }
 }
 const H=p=>P.find(x=>x.s===mod(p.s+5,10)&&x.b===mod(1-p.b,12));
 const pairAgreement=Array.from({length:12},(_,i)=>i).filter(i=>(i^1)===mod(1-i,12)).map(i=>B[i]);
 const literalYearConstraint=P.filter(y=>"甲己".includes(y.n[0])).map(y=>month(y,11));
 if(examples.length!==12||examples.some(x=>x.palace!=="卯"||x.yearRef!=="乙卯"||x.monthRef!=="丁卯")||counts.total!==8640||counts.same!==1728||counts.different!==6912||found.some(x=>!"戊癸".includes(x[0]))||literalYearConstraint.some(x=>S[x.s]+B[x.b]!=="丙子")||byMonth.some(x=>x.same!==144)||H(P.find(x=>x.n==="丙寅")).n!=="辛亥"||P.some(x=>H(H(x)).n!==x.n)||pairAgreement.join("")!=="子丑午未")throw Error("reference model");
 return {status:"PASS",counts,byMonth,exampleYearStems:[...new Set(found.map(x=>x[0]))],exampleCount:found.length,examples,literalYearJiaJiMonthZi:"丙子",changeExample:"丙寅→辛亥",pairAgreement};
}
console.log(JSON.stringify(verify(),null,2));
