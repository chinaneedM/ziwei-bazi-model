// Research-only selector. Node.js; pass the exact pinned src/calendarData.js as input.
// The external JS file is read as text, never imported or executed.
const fs = require("node:fs");
const crypto = require("node:crypto");
function analyze(source, includeWindows=false){
 const need=(x,m)=>{if(!x)throw Error(m)};
 function extract(name){const i=source.indexOf("function "+name+"()");const s=source.indexOf("[",i),e=source.indexOf("];}",s);need(i>=0&&s>=0&&e>=0,"array "+name);return JSON.parse(source.slice(s,e+1))}
 const lunar=extract("ChineseToGregorian"),compressed=extract("calendricalSolarTerms");
 const first=-105;need(lunar[0][0]===first&&source.includes("function calendricalSolarTerms_ystart() {return -105;}"),"epoch");
 const types=["节先朔后","朔先节后","同日"];let stats={};const windows=[],cases=[];
 const targets=[{name:"欧阳修命书丙辰候选",y:1007,civilMonth:6,civilDay:22,compare:7},{name:"朱勔",y:1075,civilMonth:10,civilDay:26,compare:11},{name:"王黼",y:1079,civilMonth:11,civilDay:2,compare:11},{name:"晁谦之1097候选",y:1097,civilMonth:2,civilDay:5,compare:2},{name:"掌禹锡",y:990,civilMonth:3,civilDay:10,compare:3}];
 for(const k of types)stats[k]={boundaryPairs:0,strictDays:0,margin2Days:0,nonLeapPairs:0,nonLeapDays:0,excludedLeapDays:0,nonAdjacentDays:0};
 const all=new Set();
 function julianDate(y,d){const lens=[31,y%4===0?29:28,31,30,31,30,31,31,30,31,30,31];let m=0;while(m<12&&d>lens[m])d-=lens[m++];need(m<12&&d>0,"date outside year");return `${y}-${String(m+1).padStart(2,"0")}-${String(d).padStart(2,"0")}`}
 for(let y=960;y<=1126;y++){
   let l=lunar[y-first],s=compressed[y-first].reduce((a,x,i)=>(a.push(i?a[i-1]+14+x:x),a),[]);
   need(l[0]===y&&l.length===16&&s.length===24,"year schema");
   let months=l.slice(1,13).map((day,i)=>({day,m:i+1,leap:false}));
   if(l[14])months.push({day:l[13],m:l[14],leap:true});
   months.sort((a,b)=>a.day-b.day);
   need(months.every((a,i)=>!i||[29,30].includes(a.day-months[i-1].day)),"month lengths "+y);
   let terms=Array.from({length:11},(_,i)=>({day:s[2*(i+1)],m:i+1}));
   for(let m=2;m<=11;m++){
     const P=l[m],J=s[2*m],kind=J<P?"节先朔后":J>P?"朔先节后":"同日",st=stats[kind];
     st.boundaryPairs++;if(!l[14])st.nonLeapPairs++;
     let valid=[],safe=[];
     for(let d=Math.min(P,J)+1;d<Math.max(P,J);d++){
       const civ=months.filter(x=>x.day<=d).at(-1),term=terms.filter(x=>x.day<=d).at(-1);
       if(civ?.leap){st.excludedLeapDays++;continue}
       if(!civ||!term||civ.m!==(kind==="节先朔后"?m-1:m)||term.m!==(kind==="节先朔后"?m:m-1)){st.nonAdjacentDays++;continue}
       const key=y+":"+d;need(!all.has(key),"double count "+key);all.add(key);valid.push(d);if(Math.min(...months.map(x=>Math.abs(x.day-d)),...terms.map(x=>Math.abs(x.day-d)))>=2)safe.push(d);
     }
     st.strictDays+=valid.length;st.margin2Days+=safe.length;if(!l[14])st.nonLeapDays+=valid.length;
     if(includeWindows)windows.push({year:y,month:m,leapMonth:l[14]||null,newMoon:julianDate(y,P),jie:julianDate(y,J),kind,strictDates:valid.map(d=>julianDate(y,d)),margin2Dates:safe.map(d=>julianDate(y,d))});
     for(const c of targets.filter(x=>x.y===y&&x.compare===m)){
       const d=l[c.civilMonth]+c.civilDay-1;
       const civ=months.filter(x=>x.day<=d).at(-1),term=terms.filter(x=>x.day<=d).at(-1);
       need(civ?.m===c.civilMonth&&!civ.leap,"case civil label");
       cases.push({...c,date:julianDate(y,d),newMoon:julianDate(y,P),jie:julianDate(y,J),civilModel:civ.m,jieModel:term?.m,strictWindow:valid.includes(d),margin2:safe.includes(d)});
     }
   }
 }
 const summary={scope:[960,1126],months:[2,11],pairs:Object.values(stats).reduce((n,v)=>n+v.boundaryPairs,0),strictUniqueDays:all.size,margin2UniqueDays:Object.values(stats).reduce((n,v)=>n+v.margin2Days,0),stats,cases};
 need(summary.pairs===1670&&summary.strictUniqueDays===10047&&summary.margin2UniqueDays===7251,"pinned summary");
 need(stats["节先朔后"].boundaryPairs===858&&stats["朔先节后"].boundaryPairs===758&&stats["同日"].boundaryPairs===54,"pinned pair counts");
 need(cases.filter(x=>x.strictWindow).length===4&&cases.find(x=>x.name==="掌禹锡").civilModel===cases.find(x=>x.name==="掌禹锡").jieModel,"case controls");
 return includeWindows?{...summary,windows}:summary;
}
if (process.argv.length < 3) throw Error("usage: node <script> calendarData.js [--windows]");
const raw=fs.readFileSync(process.argv[2]);
const blob=crypto.createHash("sha1").update(Buffer.from("blob "+raw.length+"\0")).update(raw).digest("hex");
if(blob!=="71d363e732fed0fff2d018b30cf8a4dcaf6b8536") throw Error("not the pinned external Git blob: "+blob);
console.log(JSON.stringify(analyze(raw.toString("utf8"),process.argv.includes("--windows")),null,2));
