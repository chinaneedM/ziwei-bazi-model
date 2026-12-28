// Received-text structural controls, not prediction or product rules.
function verify(){
 const E=["木","火","土","金","水"],mod=(x,n)=>((x%n)+n)%n;
 const need=(v,m)=>{if(!v)throw Error(m)};
 const day=[["上","中","死","不","下"],["下","上","中","死","不"],["不","下","上","中","死"],["死","不","下","上","中"],["中","死","短","小","上"]];
 const hour=[["贵","富","伤绝","贫厄","贵子"],["贵子","贵","富","伤绝","贫厄"],["贫厄","贵子","贵","富","伤绝"],["伤绝","贫厄","贵子","贵","富"],["富","伤绝","贫厄","贵子","贵"]];
 const rows=[["寅卯","巳午","四季","申酉","亥子"],["亥子","寅卯","巳午","四季","申酉"],["巳午","四季","申酉","亥子","寅卯"],["申酉","亥子","寅卯","巳午","四季"],["四季","申酉","亥子","寅卯","巳午"]];
 const phaseOf={"寅卯":0,"巳午":1,"四季":2,"申酉":3,"亥子":4};
 const names=["熹","母","子","胜","忧"],nameByOffset=["熹","子","忧","胜","母"];
 const dayExpected=["上","中","死","不","下"],hourExpected=["贵","富","伤绝","贫厄","贵子"];
 let dayExact=0,dayCandidate=0,hourMatch=0,tableMatch=0,reverseMatch=0,anomalies=[];
 for(let a=0;a<5;a++)for(let b=0;b<5;b++){
  let k=mod(b-a,5);
  if(day[a][b]===dayExpected[k])dayExact++;else anomalies.push([E[a],E[b],day[a][b],dayExpected[k]]);
  let normalized=day[a][b]==="短"?"不":day[a][b]==="小"?"下":day[a][b];
  if(normalized===dayExpected[k])dayCandidate++;
  if(hour[a][b]===hourExpected[k])hourMatch++;
 }
 for(let a=0;a<5;a++)for(let i=0;i<5;i++){const b=phaseOf[rows[i][a]];if(names[i]===nameByOffset[mod(b-a,5)])tableMatch++;if(names[i]===nameByOffset[mod(a-b,5)])reverseMatch++}
 need(dayExact===23&&dayCandidate===25&&hourMatch===25&&tableMatch===25&&reverseMatch===5,"five phase controls");
 const bm=[4,2,0,0,2,1,1,2,3,3,2,4];
 let count=Object.fromEntries(names.map(s=>[s,0]));for(let g=0;g<10;g++)for(let j=0;j<12;j++)count[nameByOffset[mod(bm[j]-Math.floor(g/2),5)]]++;
 need(Object.values(count).every(v=>v===24),"120 conditional expansion");
 const M="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸";
 const anchors="室奎胃毕井柳翼角氐心斗女";
 const delta=[...anchors].map((s,i)=>mod(M.indexOf(anchors[(i+1)%12])-M.indexOf(s),28));
 const at=(month,day)=>M[mod(M.indexOf(anchors[month-1])+day-1,28)];
 need(at(1,7)==="毕"&&at(6,3)==="张","two printed examples");
 const impossible=delta.flatMap((d,i)=>[1,2].includes(d)?[]:[i+1]);
 need(delta.filter(x=>x===2).length===8&&impossible.join(",")==="4,6,10,12","month resets");
 const star=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军"];
 const read=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军","武曲","廉贞","文曲","禄存","巨门"];
 need(read.every((s,i)=>s===star[Math.min(i,12-i)]),"seven-star comparator");
 return {dayExact,dayCandidate,hourMatch,tableMatch,reverseMatch,anomalies,conditional120:count,monthDelta:delta,impossibleContinuous29or30:impossible,examples:[at(1,7),at(6,3)],sevenStarExistingRuleMatch:12};
}
console.log(JSON.stringify(verify(), null, 2));
