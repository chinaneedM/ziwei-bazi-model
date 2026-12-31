"use strict";
// Exact calendrical arithmetic and official-date comparison, not a verified almanac or observational ephemeris.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),mod=(x,m)=>(x%m+m)%m;
 const U=1000000n,Y=365242500n,M=29530593n,Q=55037500n;
 const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),v=y+4800-a,u=m+12*a-3;return d+Math.floor((153*u+2)/5)+365*v+Math.floor(v/4)-32083;};
 const gz=j=>G[mod(j+49,60)];
 const rev=j=>{let c=j+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153);return [d-4800+Math.floor(m/10),m+3-12*Math.floor(m/10),e-Math.floor((153*m+2)/5)+1].map((x,i)=>i?String(x).padStart(2,"0"):String(x)).join("-")};
 const evidence=[{year:1478,month11:"戊午",winter:"丁丑",month12:"戊子",proposal:"己丑",hour:0},{year:1497,month11:"戊戌",winter:"丙辰",month12:"戊辰",proposal:"戊辰",hour:18}];
 const years=evidence.map(e=>{
  const x=(BigInt(e.year+1-1384)*Y+Q)%(60n*U);
  const g=G[Number(x/U)],date=Array.from({length:21},(_,i)=>jdn(e.year,12,i+1)).filter(j=>gz(j)===g);
  if(g!==e.winter||date.length!==1)throw Error("winter anchor");
  const j=date[0],offset=mod(G.indexOf(g)-G.indexOf(e.month11),60),length=mod(G.indexOf(e.month12)-G.indexOf(e.month11),60),delta=mod(G.indexOf(e.proposal)-G.indexOf(g)+30,60)-30;
  const p=j+delta,shuo=j-offset,month12=shuo+length;
  if(length!==30||delta!==12||gz(shuo)!==e.month11||gz(month12)!==e.month12||gz(p)!==e.proposal)throw Error("official anchor");
  return {year:e.year,month11:rev(shuo),month12:rev(month12),officialWinter:{date:rev(j),day:g,lunarDay:offset+1,nominalSeconds:Number(x%U)*86400/1e6},proposal:{date:rev(p),day:e.proposal,nominalHour:e.hour,officialLunarMonth:12,officialLunarDay:p-month12+1},deltaDays:delta,jdnWinter:j,jdnProposal:p};
 });
 const solar=19n*Y,lunar=235n*M,phase=lunar-solar,implied=BigInt(years[1].jdnProposal-years[0].jdnProposal)*U+18n*U/24n;
 if(solar!==6939607500n||lunar!==6939689355n||phase!==81855n||implied!==6939750000n||implied/19n!==365250000n||years.map(x=>x.officialWinter.lunarDay).join(",")!=="20,19"||years.map(x=>x.proposal.officialLunarDay).join(",")!=="2,1")throw Error("cycle");
 // 12/13 mean lunations cross-check with published Datong remainder constants.
 const lunarRemainders=[12n,13n].map(k=>Number(k*M%(60n*U))/100);
 if(lunarRemainders.join(",")!=="543671.16,238977.09")throw Error("lunar constants");
 const a=jdn(1482,4,18),d=jdn(1482,5,13),f=jdn(1482,5,18);
 if(gz(a)!=="己亥"||gz(d)!=="甲子"||gz(f)!=="己巳"||d-a!==25||f-a!==30)throw Error("1482 anchors");
 return {status:"PASS",years,cycles:{solarDays:Number(solar)/1e6,lunarDays:Number(lunar)/1e6,lunarMinusSolarDays:Number(phase)/1e6,lunarMinusSolarSeconds:Number(phase)*86400/1e6,proposalIntervalDays:Number(implied)/1e6,impliedSolarYearDays:Number(implied)/19e6,proposalMinusDatongSolarDays:Number(implied-solar)/1e6,lunarRemainders},year1482:{shuo:rev(a),day26:rev(d),nextShuo:rev(f),monthLength:f-a}};
}
console.log(JSON.stringify(verify(),null,2));
