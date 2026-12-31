"use strict";
// The observed Qian example and bounded nominal pillar label model, not a full Fanweishu algorithm or actual calendar nativities.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
 const aS=[9,8,7,6,5,9,8,7,6,5],aB=[9,8,7,6,5,4,9,8,7,6,5,4],bS=[3,8,7,2,5,10,9,4,1,6],bB=[1,10,3,8,5,2,7,10,9,4,5,6];
 const P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,n:S[i%10]+B[i%12]})),get=n=>P.find(p=>p.n===n),p=(s,b)=>P.find(p=>p.s===s&&p.b===b);
 const x=q=>aS[q.s]+aB[q.b],y=q=>10*bS[q.s]+bB[q.b];
 function calc(Y,M,D,H){const prior=[x(M),10*x(D),100*x(H)],later=[Y,M,D,H].map(y),F=prior.reduce((a,b)=>a+b),G=later.reduce((a,b)=>a+b);return{prior,later,F,G,T:F+G};}
 const ex=calc(...["甲子","丙寅","己巳","庚午"].map(get));if(ex.F!==1844||ex.G!==303||ex.T!==2147||p(2,2).n!=="丙寅"||p((2*(5%5)+6)%10,6).n!=="庚午")throw Error("source example");
 let count=0,min=Infinity,max=-Infinity,cs=new Map(),pair=new Set(),first=new Map(),coll=null,extrema={};
 for(const Y of P)for(let m=0;m<12;m++){const M=p((2*(Y.s%5)+2+m)%10,(2+m)%12);for(const D of P)for(let h=0;h<12;h++){const H=p((2*(D.s%5)+h)%10,h),v=calc(Y,M,D,H),key=[Y.n,M.n,D.n,H.n].join(" "),k=v.T;
 count++;cs.set(k,(cs.get(k)||0)+1);pair.add(v.F+","+v.G);
 if(k<min){min=k;extrema.min={key,v}}if(k>max){max=k;extrema.max={key,v}}
 if(!first.has(k))first.set(k,{key,v});else if(!coll&&first.get(k).v.F!==v.F)coll={a:first.get(k),b:{key,v}};}}
 const r={ex,count,unique:cs.size,pairs:pair.size,min,max,maxMultiplicity:Math.max(...cs.values()),extrema,collision:coll,originalMultiplicity:cs.get(2147)};
 if(count!==518400||r.unique!==1182||r.pairs!==127767||min!==1151||max!==2337||r.maxMultiplicity!==927||r.originalMultiplicity!==336||coll.a.v.T!==coll.b.v.T||coll.a.v.F===coll.b.v.F)throw Error(JSON.stringify(r));
 return{status:"PASS",...r};
}
console.log(JSON.stringify(verify(),null,2));
