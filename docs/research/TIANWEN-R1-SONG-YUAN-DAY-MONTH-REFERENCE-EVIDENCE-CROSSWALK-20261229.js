// Abstract stem-label discrimination control. No actual chart population or empirical prediction claim.
function verify() {
 const S="甲乙丙丁戊己庚辛壬癸",mod=(x,n)=>((x%n)+n)%n,require=(p,m)=>{if(!p)throw Error(m)};
 const e=x=>Math.floor(S.indexOf(x)/2), polarity=x=>S.indexOf(x)%2;
 const five=(a,t)=>mod(e(t)-e(a),5);
 const ten=(a,t)=>2*five(a,t)+Number(polarity(a)!==polarity(t));
 const groups={sameStem:{pairs:0,fiveEqual:0,tenEqual:0,officerFlagEqual:0},sameElementOpposite:{pairs:0,fiveEqual:0,tenEqual:0,officerFlagEqual:0},differentElement:{pairs:0,fiveEqual:0,tenEqual:0,officerFlagEqual:0}};
 let robe={both:0,yearOnly:0,dayOnly:0,neither:0};
 const inRobe=x=>"甲丙庚".includes(x);
 for(const y of S)for(const d of S){
   const g=groups[y===d?"sameStem":e(y)===e(d)?"sameElementOpposite":"differentElement"];g.pairs++;
   for(const t of S){g.fiveEqual+=Number(five(y,t)===five(d,t));g.tenEqual+=Number(ten(y,t)===ten(d,t));g.officerFlagEqual+=Number((five(y,t)===3)===(five(d,t)===3))}
   robe[inRobe(y)?inRobe(d)?"both":"yearOnly":inRobe(d)?"dayOnly":"neither"]++;
 }
 const sums=Object.fromEntries(["pairs","fiveEqual","tenEqual","officerFlagEqual"].map(x=>[x,Object.values(groups).reduce((s,g)=>s+g[x],0)]));
 require(sums.pairs===100&&sums.fiveEqual===200&&sums.tenEqual===100&&sums.officerFlagEqual===680,"enumeration");
 require(robe.both===9&&robe.yearOnly===21&&robe.dayOnly===21&&robe.neither===49,"robe partition");
 const rows=[["徐注乙酉例","乙","乙","庚"],["向公安撫例","戊","乙","庚"],["锦衣黄例","甲","丙",null],["锦衣石例","壬","甲",null]].map(([id,y,d,t])=>({id,y,d,t,five:t?[five(y,t),five(d,t)]:null,ten:t?[ten(y,t),ten(d,t)]:null,robe:t?null:[inRobe(y),inRobe(d)]}));
 require(rows[0].five[0]===rows[0].five[1]&&rows[1].five[0]!==rows[1].five[1]&&rows[2].robe.every(Boolean)&&rows[3].robe.join(",")==="false,true","existing example controls");
 return {groups,sums,robe,rows};
}
console.log(JSON.stringify(verify(), null, 2));
