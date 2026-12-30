// Tianwen historical reading error margin. Node.js, offline, no production rule change.
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
function load(n,expected){const raw=fs.readFileSync(path.join(__dirname,n));const blob=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");if(blob!==expected)throw Error("Git blob mismatch "+n);return JSON.parse(raw)}
function compute(data,index){
 const B="子丑寅卯辰巳午未申酉戌亥",S="紫机日武同廉府阴贪巨相梁杀破昌曲辅弼",G="甲乙丙丁戊己庚辛壬癸",F="禄权科忌", mod=v=>(v%12+12)%12;
 const ck=(v,m)=>{if(!v)throw Error(m)};
 function layout(row){const [m,H,Z]=row,h=B.indexOf(H),z=B.indexOf(Z);ck(m>=1&&m<=12&&h>=0&&z>=0,"anchor");const arr=[0,-1,-3,-4,-5,-8].map(x=>z+x).concat([0,1,2,3,4,5,6,10].map(x=>4-z+x),[10-h,4+h,m+3,11-m]);return Object.fromEntries([...S].map((s,i)=>[s,B[mod(arr[i])]]))}
 const keys=Object.keys(data.rows);ck(keys.length===114&&keys.join()===Object.keys(index.years).join(),"rows");const rows=keys.map(k=>({k,g:index.years[k][0],v:data.rows[k],L:layout(data.rows[k])}));
 const clean=r=>r.v.slice(3,7).every(x=>x.length===1), hist=(v,key)=>v.reduce((o,a)=>(o[a[key]]=(o[a[key]]??0)+1,o),{});
 function metrics(filter,omit=[]){const out=[];for(const g of G)for(let i=0;i<4;i++){
 const rr=rows.filter(r=>r.g===g&&filter(r,i)&&!omit.includes(r.k));const sc=[...S].map(s=>({s,bad:rr.filter(r=>r.L[s]!==r.v[3+i]).map(r=>r.k)})).sort((a,b)=>a.bad.length-b.bad.length);
 ck(sc[0].bad.length===0&&sc[1].bad.length>0,"nonunique "+g+F[i]);const d=sc[1].bad.length;
 function pageCounts(v){let counts={};for(const k of v.bad)counts[k.slice(0,3)]=(counts[k.slice(0,3)]??0)+1;return Object.values(counts).sort((a,b)=>b-a)}
 function pageTie(v){let n=0,j=0;for(const z of pageCounts(v)){n+=z;j++;if(2*n>=v.bad.length)return j}throw Error("empty rival")}
 const rivals=sc.slice(1);
 out.push({key:g+F[i],target:sc[0].s,n:rr.length,d,tie:Math.ceil(d/2),strict:Math.floor(d/2)+1,pageErase:Math.min(...rivals.map(v=>pageCounts(v).length)),pageTie:Math.min(...rivals.map(pageTie)),rivals:rivals.filter(v=>v.bad.length===d)});
 }return out}
 const complete=metrics(clean),all=metrics((r,i)=>r.v[3+i].length===1),omit=metrics(clean,["228R"]);
 ck(rows.filter(clean).length===109&&all.reduce((s,v)=>s+v.n,0)===444,"coverage");
 ck(JSON.stringify(hist(complete,"tie"))===JSON.stringify({2:7,3:3,4:18,5:7,6:2,7:3}),"tie counts");
 ck(JSON.stringify(hist(complete,"pageTie"))===JSON.stringify({1:2,2:5,3:9,4:12,5:8,6:4}),"page counts");
 ck(complete.filter(x=>x.pageTie===1).map(x=>x.key).join()==="乙科,戊禄","weak pages");
 ck(complete.filter(x=>x.tie===2).map(x=>x.key).join()===all.filter(x=>x.tie===2).map(x=>x.key).join(),"weak all singles");
 const w=complete.find(x=>x.key==="乙科"),v=complete.find(x=>x.key==="戊禄");
 ck(w.rivals.some(x=>x.s==="府"&&x.bad.join()==="228R,228L,233L,241L")&&v.rivals.some(x=>x.s==="廉"&&x.bad.join()==="208R,208L,236R,238L"),"target witnesses");
 ck(omit.find(x=>x.key==="乙科").d===3&&omit.find(x=>x.key==="乙科").pageTie===2,"remove uncertain year");
 return {complete,all,omit,counts:{charts:114,complete:109,singleFields:444,tie:hist(complete,"tie"),pageTie:hist(complete,"pageTie")}};
}
const result=compute(load("TIANWEN-R1-NANYANG-114-FOUR-TRANSFORMATIONS-20261230-evidence.json","3b07a67899d38e49d75225dd4292c76522ce18d7"),load("TIANWEN-R1-NANYANG-114-GENG-FIFTEEN-DOUBLE-KE-20261230-evidence.json","220bf5d915e6fd000b375e6bc0248f15df8f89da"));
console.log(JSON.stringify(result,null,2));
