"use strict";
// Nominal historical-text inputs; not verified births, predictions or production changes.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水",mod=x=>(x%12+12)%12;
 const P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,name:S[i%10]+B[i%12],element:N[Math.floor(i/2)]}));
 const A=[["紫微",0],["天機",-1],["太陽",-3],["武曲",-4],["天同",-5],["廉貞",-8]],C=[["天府",0],["太陰",1],["貪狼",2],["巨門",3],["天相",4],["天梁",5],["七殺",6],["破軍",10]];
 function chart(y,month,d,h){const Y=P.find(x=>x.name===y),m=month-1,M=mod(2+m-h),body=mod(2+m+h),official=mod(M-8),stem=(2*(Y.s%5)+2+(M-2+12)%12)%10,palace=P.find(x=>x.s===stem&&x.b===M),bureau=({"水":2,"木":3,"金":4,"土":5,"火":6})[palace.element],q=Math.ceil(d/bureau),c=q*bureau-d,z=mod(2+q-1+(c%2?-c:c)),f=mod(4-z);
 const stars=Object.fromEntries([...A.map(([k,v])=>[k,mod(z+v)]),...C.map(([k,v])=>[k,mod(f+v)])]);
 stars["左輔"]=mod(4+m);stars["右弼"]=mod(10-m);if(Y.s===0)stars["擎羊"]=3;
 const ages=Array.from({length:7},(_,i)=>({from:bureau+10*i,to:bureau+10*i+9,forward:B[mod(M+i)],backward:B[mod(M-i)]}));
 const pos=Object.fromEntries(Object.entries(stars).map(([k,v])=>[k,B[v]]));return{y,month,d,h,M:B[M],body:B[body],official:B[official],palace:palace.name,bureau,z:B[z],annualZiwei:B[mod(7+Y.b)],positions:pos,ages};}
 const a=chart("甲戌",1,23,3),b=chart("丙子",4,14,5);
 const trineOrOpp=(a,b)=>[0,4,6,8].includes(mod(B.indexOf(a)-B.indexOf(b)));
 const triples=["廉貞","破軍","武曲"].map(n=>({star:n,p:a.positions[n],toChen:trineOrOpp(a.positions[n],"辰")}));
 const hourStem=(day,h)=>S[(2*(S.indexOf(day)%5)+h)%10],monthStem=(year,m)=>S[(2*(S.indexOf(year)%5)+2+(m-1))%10];
 if(a.M!=="亥"||a.body!=="巳"||a.official!=="卯"||a.palace!=="乙亥"||a.bureau!==6||a.z!=="辰"||a.positions["天同"]!=="亥"||a.positions["天梁"]!=="巳"||a.positions["擎羊"]!=="卯"||a.positions["天相"]!=="辰"||a.positions["左輔"]!=="辰"||a.positions["右弼"]!=="戌"||!triples.every(x=>x.toChen)||a.ages[4].forward!=="卯"||a.ages[5].forward!=="辰"||b.M!=="子"||b.body!=="戌"||b.positions["太陽"]!=="子"||b.positions["天同"]!=="戌"||b.positions["巨門"]!=="辰"||monthStem("丙",4)!=="癸"||hourStem("辛",5)!=="癸")throw Error(JSON.stringify({a,b,triples}));
 return{status:"PASS",a,b,triples,luPillars:{month:monthStem("丙",4)+"巳",hour:hourStem("辛",5)+"巳"}};
}
console.log(JSON.stringify(verify(),null,2));
