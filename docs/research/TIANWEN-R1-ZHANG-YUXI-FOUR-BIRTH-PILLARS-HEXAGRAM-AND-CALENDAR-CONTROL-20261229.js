// Conditional historical calendar and rule comparisons. Not a production chart or empirical prediction test.
function verify(){
 const G="甲乙丙丁戊己庚辛壬癸",Z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>((x%n)+n)%n,need=(p,m)=>{if(!p)throw Error(m)};
 const cyc=Array.from({length:60},(_,i)=>G[i%10]+Z[i%12]), n=x=>cyc.indexOf(x), next=(x,d)=>cyc[mod(n(x)+d,60)];
 const pillars=["庚寅","庚辰","乙酉","壬午"];need(pillars.every(p=>n(p)>=0),"pillars legal");
 const monthStart=(G.indexOf("庚")%5*2+2)%10, month=G[(monthStart+2)%10]+"辰";
 const hourStart=(G.indexOf("乙")%5*2)%10, hour=(z)=>G[mod(hourStart+Z.indexOf(z),10)]+z;
 need(month==="庚辰"&&hour("午")==="壬午"&&hour("子")==="丙子","modern comparison");
 const days=[29,30].map(k=>({monthLength:k,thirdMonthFirst:next("丁未",k),thirdMonthDay10:next("丁未",k+9)}));
 need(days[0].thirdMonthFirst==="丙子"&&days[0].thirdMonthDay10==="乙酉"&&days[1].thirdMonthDay10==="丙戌","calendar control");
 const lines={震:["庚子","庚寅","庚辰","庚午","庚申","庚戌"],兑:["丁巳","丁卯","丁丑","丁亥","丁酉","丁未"],坎:["戊寅","戊辰","戊午","戊申","戊戌","戊子"]};
 const hex=(lower,upper)=>lines[lower].slice(0,3).concat(lines[upper].slice(3));
 const three=[{name:"归妹",lines:hex("兑","震")},{name:"困",lines:hex("坎","兑")},{name:"震",lines:hex("震","震")}].map(h=>({...h,matching: pillars.filter(p=>h.lines.includes(p))}));
 need(JSON.stringify(three.map(x=>x.matching))===JSON.stringify([[],[],["庚寅","庚辰"]]),"naive direct NaJia candidate");
 const combined=three.flatMap(x=>x.lines);need(pillars.filter(p=>combined.includes(p)).length===2,"partial coverage only");
 const groups=[{kind:"同日异时",size:2},{kind:"异日同时",size:2},{kind:"同日异时",size:2},{kind:"四时标同",size:2},{kind:"同日异时",size:3},{kind:"同日异时",size:2}];
 const count=Object.fromEntries(["同日异时","异日同时","四时标同"].map(k=>[k,groups.filter(g=>g.kind===k).length]));
 need(groups.reduce((a,b)=>a+b.size,0)===13&&count["同日异时"]===4,"selected anecdote group counts");
 return {pillars,indices:pillars.map(p=>n(p)+1),modernConditional:{month,hours:[hour("午"),hour("子")]},calendar:days,threeHexagrams:three,exactPillarCoverage:2,anecdotes:{groups:groups.length,people:13,types:count}};
}
console.log(JSON.stringify(verify(), null, 2));
