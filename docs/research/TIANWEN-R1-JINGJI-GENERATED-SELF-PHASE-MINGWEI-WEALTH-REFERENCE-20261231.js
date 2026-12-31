// Conditional historical comparisons. No prediction or production charting.
function compute(){
 const G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水",N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
 const ck=(a,b)=>{if(!a)throw Error(b)},elem=g=>Math.floor(g/2),mod=(x,y)=>(x%y+y)%y,sheng=[11,2,8,5,8],sStem=[11,6,2,9,2,9,5,0,8,3],mu=[7,10,4,1,4];
 const cycle=Array.from({length:60},(_,k)=>({k,g:k%10,b:k%12,s:G[k%10]+B[k%12],n:E.indexOf(N[Math.floor(k/2)])}));
 ck(N.length===30&&cycle.every(p=>p.n>=0),"nayin");
 const stage=(p,e)=>mod(p.b-sheng[e],12),self=p=>[0,4].includes(stage(p,p.n)),birth=p=>stage(p,p.n)===0;
 const textSelf=new Set("甲申 丙寅 己亥 辛巳 戊申 丙子 戊午 辛卯 癸酉 庚子".split(" "));
 ck(cycle.filter(self).length===10&&cycle.filter(self).every(p=>textSelf.has(p.s)),"V7 self set");
 const data=[];
 for(let r=0;r<10;r++){const f=mod(elem(r)+2,5),tests=[p=>elem(p.g)===f&&[0,4,8].includes(stage(p,f)),p=>elem(p.g)===f&&self(p),p=>elem(p.g)===f&&[0,4].includes(stage(p,f)),p=>elem(p.g)===f&&[0,4].includes(mod((p.b-sStem[p.g])*(p.g%2?-1:1),12)),p=>p.n===f&&self(p),p=>elem(p.g)===f&&p.n===f&&self(p),p=>elem(p.g)===f&&birth(p)];data.push({r:G[r],sets:tests.map(test=>cycle.filter(test).map(p=>p.s))})}
 const totals=Array.from({length:7},(_,j)=>data.reduce((a,x)=>a+x.sets[j].length,0));
 const examples=["戊申","戊辰","戊子","戊午","己亥"].map(p=>{const x=cycle.find(x=>x.s===p);return {p,stage:stage(x,x.n),n:E[x.n],models:data[0].sets.map(x=>x.includes(p))}});
 const pairs=[];for(const [a,b] of [[0,1],[1,2],[1,3],[1,4],[1,5],[1,6]]){let both=0,onlyA=0,onlyB=0;for(const row of data)for(const p of cycle){const A=row.sets[a].includes(p.s),B=row.sets[b].includes(p.s);if(A&&B)both++;else if(A)onlyA++;else if(B)onlyB++}pairs.push({a,b,both,onlyA,onlyB})}
 const eight=[];for(let ref=0;ref<2;ref++)for(let tomb=0;tomb<2;tomb++)for(let target=0;target<2;target++){const hits=[];for(const p of cycle)for(const q of cycle){const src=ref?p.n:elem(p.g),stageSrc=tomb?p.n:elem(p.g),dst=target?q.n:elem(q.g);if(q.g===mod(p.g+2,10)&&q.b===mu[stageSrc]&&dst===mod(src+2,5))hits.push(p.s+"/"+q.s)}eight.push({ref:ref?"N":"G",tomb:tomb?"N":"G",target:target?"N":"G",count:hits.length,case:hits.includes("戊子/庚戌"),hits})}
 ck(totals.join()==="30,20,20,24,20,6,10","totals");ck(pairs[0].both===6&&pairs[0].onlyA===24&&pairs[0].onlyB===14,"overlap");ck(examples.slice(0,3).every(x=>x.models[0])&&examples.slice(3).every(x=>x.models[1]&&!x.models[0]),"examples");ck(eight.map(x=>x.count).join()==="0,12,0,10,8,6,8,10"&&eight.filter(x=>x.case).length===2&&eight.filter(x=>x.case).every(x=>x.ref==="N"&&x.tomb==="N"),"Mingwei");
 return {status:"PASS",totals,rows:data.filter((_,i)=>i%2===0),examples,pairs,eight}
}
console.log(JSON.stringify(compute(),null,2));
