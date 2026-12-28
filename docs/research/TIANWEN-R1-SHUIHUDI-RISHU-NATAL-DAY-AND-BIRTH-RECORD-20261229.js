// Received-text key coverage, not predictive validity.
function verify(){
 const groups=[
 "甲戌 乙亥 丙子 丁丑 戊寅 己卯 庚辰 辛巳 壬午 癸未",
 "甲申 乙酉 丙戌 丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸巳",
 "甲午 乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅 癸卯",
 "甲辰 乙巳 丙午 丁未 戊申 己酉 庚戌 辛亥 壬子 癸丑",
 "甲寅 乙卯 丙辰 丁巳 戊午 己未 庚申 辛酉 壬戌 癸亥",
 "甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉"
 ].map(s=>s.split(" "));
 const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";
 const cycle=Array.from({length:60},(_,i)=>stems[i%10]+branches[i%12]),flat=groups.flat();
 const need=(x,m)=>{if(!x)throw Error(m)};
 need(flat.length===60&&new Set(flat).size===60&&flat.every(x=>cycle.includes(x)),"60 keys");
 need(flat.every((x,i)=>x===cycle[(10+i)%60]),"rotation from 甲戌");
 need(groups.every(g=>g.every((x,i)=>x[0]===stems[i])),"ten-stem layout");
 const counts=(part)=>Object.fromEntries([...new Set(flat.map(x=>x[part]))].map(x=>[x,flat.filter(y=>y[part]===x).length]));
 const s=counts(0),q=counts(1);
 need(Object.values(s).every(x=>x===6)&&Object.values(q).every(x=>x===5),"projection counts");
 const lookup=["甲午","己亥","乙未"].map(k=>({key:k,canonicalOrdinal:cycle.indexOf(k)+1,tableOrdinal:flat.indexOf(k)+1,strip:140+(flat.indexOf(k)%10),column:1+Math.floor(flat.indexOf(k)/10)}));
 need(lookup[0].strip===140&&lookup[0].column===3&&lookup[1].strip===145&&lookup[1].column===3&&lookup[2].strip===141&&lookup[2].column===3,"reference addresses");
 return {keys:flat.length,distinct:new Set(flat).size,rotationStart:flat[0],rotationEnd:flat.at(-1),stemProjectionMultiplicity:6,branchProjectionMultiplicity:5,lookup};
}
console.log(JSON.stringify(verify(), null, 2));
