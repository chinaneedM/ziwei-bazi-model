// Offline fixed-evidence verification. No production algorithm calls.
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
function load(n,want){const raw=fs.readFileSync(path.join(__dirname,n));const sha=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");if(sha!==want)throw Error("Git blob mismatch "+n);return JSON.parse(raw)}
function verify(data,index){
 const ck=(v,m)=>{if(!v)throw Error(m)},B="子丑寅卯辰巳午未申酉戌亥",S="紫机日武同廉府阴贪巨相梁杀破昌曲辅弼",G="甲乙丙丁戊己庚辛壬癸",F="禄权科忌",mod=x=>(x%12+12)%12;
 function layout(row){let [m,H,Z]=row,h=B.indexOf(H),z=B.indexOf(Z);ck(m>=1&&m<=12&&h>=0&&z>=0,"inputs");let arr=[0,-1,-3,-4,-5,-8].map(x=>z+x).concat([0,1,2,3,4,5,6,10].map(x=>4-z+x),[10-h,4+h,m+3,11-m]);return Object.fromEntries([...S].map((s,i)=>[s,B[mod(arr[i])]]))}
 let keys=Object.keys(data.rows);ck(keys.length===114&&keys.join()===Object.keys(index.years).join(),"chart keys");let rows=keys.filter(k=>data.rows[k].slice(3,7).every(s=>s.length===1)).map(k=>({k,p:k.slice(0,3),g:index.years[k][0],v:data.rows[k],L:layout(data.rows[k])}));ck(rows.length===109,"complete count");
 function fit(rr){const out=[];for(const g of G)for(let i=0;i<4;i++){let v=rr.filter(x=>x.g===g);ck(v.length,"missing stem");let sc=[...S].map(s=>({s,bad:v.filter(x=>x.L[s]!==x.v[3+i]).map(x=>x.k)})).sort((a,b)=>a.bad.length-b.bad.length);ck(sc[0].bad.length===0&&sc[1].bad.length>0,"not unique "+g+F[i]);out.push({k:g+F[i],s:sc[0].s,n:v.length,d:sc[1].bad.length,rivals:sc.slice(1).map(x=>({s:x.s,pages:[...new Set(x.bad.map(k=>k.slice(0,3)))].sort(),rows:x.bad}))})}return out}
 const base=fit(rows),hold=rows.filter(x=>!["208","228"].includes(x.p)),full=fit(hold),pages=[...new Set(hold.map(x=>x.p))].sort(),key=q=>q.map(x=>x.s).join("");
 ck(hold.length===105&&pages.length===56&&key(base)===key(full),"holdout");
 const constraints=full.flatMap(x=>x.rivals.map(v=>({k:x.k,s:v.s,pages:v.pages})));ck(constraints.length===680,"contrast count");let min=Math.min(...constraints.map(x=>x.pages.length));ck(min===2,"min page supports");let critical=constraints.filter(x=>x.pages.length===2);ck(critical.length===2&&critical[0].k==="乙科"&&critical[0].s==="府"&&critical[0].pages.join()==="233,241"&&critical[1].k==="戊禄"&&critical[1].s==="廉"&&critical[1].pages.join()==="236,238","critical");
 let deletions=0;for(const p of pages){ck(key(fit(hold.filter(x=>x.p!==p)))===key(base),"additional folio omission "+p);deletions++}
 let groupA="194 195 197 198 202 206 211 212 213 216 230 233 234 236".split(" "),groupB="196 200 201 207 209 210 215 221 229 231 238 241".split(" ");
 ck(groupA.every(p=>pages.includes(p)&&!groupB.includes(p))&&groupB.every(p=>pages.includes(p)),"disjoint");
 let groups=[groupA,groupB].map(ps=>{let rr=hold.filter(x=>ps.includes(x.p)),ff=fit(rr);ck(key(ff)===key(base),"subset result");ck(constraints.every(x=>x.pages.some(p=>ps.includes(p))),"contrast coverage");return {pages:ps,charts:rr.length,fields:ff.length,minDistance:Math.min(...ff.map(x=>x.d)),table:key(ff)}});
 ck(groups[0].charts===28&&groups[1].charts===22&&groups.every(x=>x.minDistance===1),"subset metrics");
 return {status:"PASS",fullCharts:rows.length,holdCharts:hold.length,holdPages:pages.length,fields:full.length,comparisons:constraints.length,minWitnessPages:min,critical,additionalPageDeletions:deletions,groups,changes:full.map((x,i)=>({key:x.k,star:x.s,base:base[i].d,hold:x.d,charts:x.n})).filter(x=>x.base!==x.hold)};
}
console.log(JSON.stringify(verify(load("TIANWEN-R1-NANYANG-114-FOUR-TRANSFORMATIONS-20261230-evidence.json","3b07a67899d38e49d75225dd4292c76522ce18d7"),load("TIANWEN-R1-NANYANG-114-GENG-FIFTEEN-DOUBLE-KE-20261230-evidence.json","220bf5d915e6fd000b375e6bc0248f15df8f89da")),null,2));
