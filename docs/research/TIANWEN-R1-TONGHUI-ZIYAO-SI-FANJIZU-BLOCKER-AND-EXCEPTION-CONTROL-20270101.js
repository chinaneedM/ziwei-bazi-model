"use strict";
// Textual case-label comparison and idealized historical mean qi. Not a verified birth or prediction rule.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),mod=(a,b)=>(a%b+b)%b;
 const entries=[["樊繼祖","庚子","己卯"],["行人","戊子","己丑"],["進士一","戊午","丙辰"],["進士二","己未","乙亥"],["解元","甲戌","丁卯"],["丞相","己巳","乙亥"],["少保","甲寅","甲戌"],["郎中一","丁酉","壬子"],["郎中二","庚寅","癸未"],["通判","戊子","辛酉"]];
 const expected=(y,m)=>S[mod(2*(S.indexOf(y[0])%5)+2+mod(B.indexOf(m[1])-2,12),10)]+m[1];
 const blocks=(q,st,br)=>q.flatMap(p=>[...(st.includes(p[0])?[p[0]]:[]),...(br.includes(p[1])?[p[1]]:[])]);
 const rows=entries.map(([n,y,m])=>({n,y,m,expected:expected(y,m),legal:expected(y,m)===m,strict6:blocks([y,m],"庚辛丙","申酉巳丑午"),strict8:blocks([y,m],"庚辛","申酉丑午")}));
 const full=P.flatMap(y=>[...B].map(b=>[y,expected(y,"甲"+b)]));
 const count=(st,br)=>full.filter(row=>blocks(row,st,br).length===0).length;
 const j=(y,m,d)=>{let a=Math.floor((14-m)/12),v=y+4800-a,u=m+12*a-3;return d+Math.floor((153*u+2)/5)+365*v+Math.floor(v/4)-32083;};
 const gz=jdn=>P[mod(jdn+49,60)],jdn=j(1480,3,24),U=240000n,Y=3652425n*24n,Q=Y/24n,w=mod((1480n-1384n)*Y+550375n*24n,60n*U);
 const solar=[5,7].map(k=>{let x=mod(w+BigInt(k)*Q,60n*U);let i=Number(x/U);return{term:k===5?"惊蛰":"清明",g:P[i],offset:mod(i-mod(jdn+49,60)+30,60)-30,seconds:Number(x%U)*86400/Number(U)}});
 const summary={samples:rows.length,legal:rows.filter(x=>x.legal).length,strict6:rows.filter(x=>x.strict6.length===0).length,strict8:rows.filter(x=>x.strict8.length===0).length};
 const fullCounts={all:full.length,strict6:count("庚辛丙","申酉巳丑午"),strict8:count("庚辛","申酉丑午")};
 if(summary.legal!==9||summary.strict6!==3||summary.strict8!==4||rows[0].strict6.join("")!=="庚"||rows[1].expected!=="乙丑"||fullCounts.all!==720||fullCounts.strict6!==120||fullCounts.strict8!==212||gz(j(1480,3,11))!=="辛亥"||gz(jdn)!=="甲子"||jdn-j(1480,3,11)!==13||solar[0].offset!==-26||solar[1].offset!==4||expected("庚子","己卯")!=="己卯")throw Error("audit");
 return{status:"PASS",rows,summary,fullCounts,conditionalBirth:{dateJulian:"1480-03-24",jdn,secondMonthShuo:"辛亥",lunarDay:14,day:gz(jdn),month:"己卯",solar},scope:"strict local exclusion predicates, not a complete pattern classifier or verified birth"};
}
console.log(JSON.stringify(verify(),null,2));
