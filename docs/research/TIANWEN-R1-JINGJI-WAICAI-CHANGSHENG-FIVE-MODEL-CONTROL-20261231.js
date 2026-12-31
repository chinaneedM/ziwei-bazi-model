// Tianwen conditional historic models, no production or calendar engine.
function verify(){
 const G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水",nayin="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
 const e=g=>Math.floor(g/2),sheng=[11,2,8,5,8],stemSheng=[11,6,2,9,2,9,5,0,8,3],mod=(x,y)=>(x%y+y)%y,ck=(x,m)=>{if(!x)throw Error(m)};
 const cycle=Array.from({length:60},(_,k)=>({g:k%10,b:k%12,s:G[k%10]+B[k%12],n:E.indexOf(nayin[Math.floor(k/2)])}));
 ck([...nayin].length===30&&cycle.every(x=>x.n>=0),"nayin");
 const table=[];
 for(let i=0;i<10;i++){const f=mod(e(i)+2,5),pred=[p=>e(p.g)===f&&p.b===sheng[f],p=>e(p.g)===f&&p.b===stemSheng[p.g],p=>e(p.g)===f&&p.b===sheng[p.n],p=>e(p.g)===f&&p.n===f&&p.b===sheng[p.n],p=>p.n===f&&p.b===sheng[p.n]];
 table.push({ref:G[i],wealth:E[f],sets:pred.map(test=>cycle.filter(test).map(x=>x.s))})}
 const totals=Array.from({length:5},(_,i)=>table.reduce((sum,r)=>sum+r.sets[i].length,0));
 const examples=[["甲","戊申"],["癸","丙寅"]].map(([g,p])=>table.find(x=>x.ref===g).sets.map(a=>a.includes(p)));
 const pairs=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let both=0,onlyA=0,onlyB=0;for(let r of table)for(let p of cycle){let a=r.sets[i].includes(p.s),b=r.sets[j].includes(p.s);if(a&&b)both++;else if(a)onlyA++;else if(b)onlyB++}pairs.push({models:[i+1,j+1],both,onlyA,onlyB})}
 ck(totals.join()==="10,12,10,6,10","totals");ck(examples[0].join()==="true,false,true,true,true"&&examples[1].every(Boolean),"examples");
 ck(table.find(x=>x.ref==="甲").sets[2].includes("己亥"),"stem wealth versus nayin");
 const synthetic=[["甲","己亥"],["戊","壬申"],["戊","甲申"],["庚","乙亥"],["庚","甲申"],["庚","己亥"]].map(([ref,p])=>({ref,p,hit:table.find(x=>x.ref===ref).sets.map(a=>Number(a.includes(p)))}));
 const remaining=[0,2,3,4],dist=remaining.map(i=>synthetic.map(x=>x.hit[i]).join(""));
 ck(new Set(dist).size===4,"synthetic discriminatory set");
 return {status:"PASS",table,totals,examples,pairs,synthetic,remainingSignatures:dist};
}
console.log(JSON.stringify(verify(),null,2));
