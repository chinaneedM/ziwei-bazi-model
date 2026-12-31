"use strict";
// Historical table-label comparison, not certified birth records or natal interpretation.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),mod=(x,m)=>(x%m+m)%m;
 const day=(first,d)=>G[mod(G.indexOf(first)+d-1,60)],year=y=>G[mod(y-4,60)],month=(y,m)=>S[(2*(S.indexOf(year(y)[0])%5)+2+m-1)%10]+B[(2+m-1)%12],hour=(d,b)=>S[(2*(S.indexOf(d[0])%5)+B.indexOf(b))%10]+b;
 function jd(y,m,d){const a=Math.floor((14-m)/12),v=y+4800-a,u=m+12*a-3;return d+Math.floor((153*u+2)/5)+365*v+Math.floor(v/4)-32083;}
 const observed=["癸卯","辛酉","丁酉","庚戌"];
 const a19=[year(1223),month(1223,7),day("壬寅",19),hour(day("壬寅",19),"寅")],a29=[year(1223),month(1223,7),day("壬寅",29),hour(day("壬寅",29),"寅")];
 const ming=[year(1543),month(1543,8),day("癸酉",25),hour(day("癸酉",25),"戌")];
 const candidates=Array.from({length:29},(_,i)=>i+1).filter(i=>day("壬寅",i)==="庚午");
 const mismatches=a=>a.map((v,i)=>v===observed[i]?0:1).reduce((a,b)=>a+b,0);
 const cases={song19:a19,song29:a29,ming1543Conditional:ming,ming1553Year:year(1553),observed,songChronicleDays:candidates,mismatches:[mismatches(a19),mismatches(a29),mismatches(ming)],julianJDN:[jd(1223,8,17),jd(1223,8,27),jd(1543,9,23)],conditionalTitleNotBefore:1615};
 if(a19.join(" ")!=="癸未 庚申 庚申 戊寅"||a29.join(" ")!=="癸未 庚申 庚午 戊寅"||ming.join(" ")!==observed.join(" ")||candidates.join(",")!=="29"||year(1553)!=="癸丑"||cases.mismatches.join(",")!=="4,4,0")throw Error(JSON.stringify(cases));
 if(cases.julianJDN.map(j=>G[(j+49)%60]).join(",")!=="庚申,庚午,丁酉")throw Error("Julian JDN");
 return {status:"PASS",...cases};
}
console.log(JSON.stringify(verify(),null,2));
