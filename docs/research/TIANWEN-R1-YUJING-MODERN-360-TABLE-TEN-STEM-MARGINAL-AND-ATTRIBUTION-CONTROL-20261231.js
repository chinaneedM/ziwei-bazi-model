"use strict";
// Formal table consistency only. Repairs are counterexamples, never textual emendations or operational rules.
function verify(){
 const S=[..."甲乙丙丁戊己庚辛壬癸"];
 const base=[["寅",{己:7,丙:5,甲:18}],["卯",{乙:18,甲:9,癸:3}],["辰",{戊:18,乙:9,癸:3}],["巳",{丙:18,戊:7,庚:5}],["午",{丁:18,丙:9,乙:3}],["未",{己:18,乙:5,丁:7}],["申",{庚:17,己:7,戊:3,壬:3}],["酉",{辛:20,庚:7,丁:5}],["戌",{戊:18,辛:7,丁:5}],["亥",{壬:18,甲:5,戊:7}],["子",{癸:18,壬:5,辛:3}],["丑",{己:18,癸:7,辛:5}]];
 const copy=x=>JSON.parse(JSON.stringify(x)),modern=copy(base);
 delete modern[2][1].癸;modern[2][1].壬=3;
 delete modern[4][1].乙;modern[4][1].己=3;
 modern[7][1].丁=3;modern[10][1].壬=9;
 const targets=Object.fromEntries(S.map((k,i)=>[k,[35,30,35,30,50,50,35,30,35,30][i]]));
 const stats=x=>{let c=Object.fromEntries(S.map(k=>[k,0]));let months=x.map(([m,a])=>{Object.entries(a).forEach(([k,v])=>c[k]+=v);return Object.values(a).reduce((s,v)=>s+v,0)});return{months,stems:c,total:months.reduce((a,b)=>a+b,0)}};
 const a=stats(base),b=stats(modern),diff=Object.fromEntries(S.map(k=>[k,b.stems[k]-targets[k]])),bound=S.reduce((s,k)=>s+Math.max(0,diff[k]),0);
 const repairs=[
 [["卯","乙","甲",2],["寅","己","甲",1],["寅","己","丙",2],["午","丁","丙",1],["巳","戊","庚",2],["亥","戊","壬",1],["酉","丁","庚",2],["酉","辛","庚",2],["子","辛","壬",1],["丑","辛","癸",2]],
 [["卯","乙","甲",2],["寅","己","甲",1],["寅","己","丙",1],["午","己","丙",1],["午","丁","丙",1],["巳","戊","庚",2],["亥","戊","壬",1],["酉","丁","庚",2],["酉","辛","庚",2],["子","辛","壬",1],["丑","辛","癸",2]]
 ];
 const outcomes=repairs.map(ops=>{let x=copy(modern);for(let [m,f,t,n]of ops){let row=x.find(y=>y[0]===m)[1];if(!(f in row)||!(t in row)||row[f]-n<=0)throw Error("invalid repair");row[f]-=n;row[t]+=n}const z=stats(x),cost=ops.reduce((s,y)=>s+y[3],0);if(cost!==bound||z.total!==360||z.months.some(v=>v!==30)||S.some(k=>z.stems[k]!==targets[k]))throw Error("repair target");return{cost,ops,table:x}});
 if(a.total!==358||b.total!==360||b.months.some(x=>x!==30)||S.filter(k=>diff[k]!==0).length!==10||bound!==16||JSON.stringify(outcomes[0].table)===JSON.stringify(outcomes[1].table))throw Error("audit");
 return{status:"PASS",original:a,modern:b,targets,diff,minimumTransferDays:bound,repairs:outcomes};
}
console.log(JSON.stringify(verify(),null,2));
