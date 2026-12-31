"use strict";
// Historical received-table predicates only; artificial labels, no prediction or production changes.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水",N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
 const P=Array.from({length:60},(_,i)=>({i,s:i%10,b:i%12,n:S[i%10]+B[i%12],e:E.indexOf(N[Math.floor(i/2)])}));
 const mod=(x,m)=>(x%m+m)%m,j=b=>[5,2,11,8][b%4],get=(s,b)=>P.find(p=>p.s===s&&p.b===b),named=n=>P.find(p=>p.n===n),finance=s=>2*mod(Math.floor(s/2)+2,5)+1-s%2,officer=s=>2*mod(Math.floor(s/2)+3,5)+1-s%2;
 const group=[[2,6,10],[5,9,1],[8,0,4],[11,3,7]],F=["己辛癸乙丁","戊庚壬甲丙","己辛癸乙丁","戊庚壬甲丙"],O=["辛癸乙丁己","庚壬甲丙戊","辛癸乙丁己","庚壬甲丙戊"];
 let rows=0,financeOK=0,officerOK=0,combOK=0;
 for(let k=0;k<4;k++)for(let i=0;i<5;i++){const s=2*i+(k%2),b=j(group[k][0]);if(group[k].some(x=>x%2!==s%2||j(x)!==b))throw Error("group");rows++;financeOK+=+(S[finance(s)]===F[k][i]&&!!get(finance(s),b));officerOK+=+(S[officer(s)]===O[k][i]&&!!get(officer(s),b));combOK+=+(finance(s)===mod(s+5,10));}
 const check=(a,b)=>({base:b.b===j(a.b),f:b.b===j(a.b)&&b.s===finance(a.s),o:b.b===j(a.b)&&b.s===officer(a.s),nayinF:b.b===j(a.b)&&mod(b.e-a.e,5)===2,nayinO:b.b===j(a.b)&&mod(b.e-a.e,5)===3,he:b.b===j(a.b)&&mod(b.s-a.s,10)===5});
 let counts={base:0,f:0,o:0,nayinF:0,nayinO:0,fAndN:0,oAndN:0,he:0,fAndHe:0,both:0};
 for(let a of P)for(let b of P){let c=check(a,b);for(let k of ["base","f","o","nayinF","nayinO","he"])counts[k]+=+c[k];counts.fAndN+=+(c.f&&c.nayinF);counts.oAndN+=+(c.o&&c.nayinO);counts.fAndHe+=+(c.f&&c.he);counts.both+=+(c.f&&c.o);}
 const triples=[["甲子","己巳","己巳"],["甲子","丙子","己巳"]].map(ar=>{let a=ar.map(named);let edges=[];for(let i=0;i<a.length;i++)for(let k=0;k<a.length;k++)if(i!==k&&j(a[i].b)===a[k].b)edges.push([i,k]);return{ar,yearTargets:edges.filter(([i])=>i===0).length,edges,distinctSources:new Set(edges.map(x=>x[0])).size,distinctTargets:new Set(edges.map(x=>x[1])).size};});
 const hh=(d,b)=>get(mod(2*(d.s%5)+b,10),b);let differing={total:0,yF:0,dF:0,bothF:0,yO:0,dO:0,bothO:0};
 for(let y of P)for(let d of P)for(let b=0;b<12;b++){let h=hh(d,b),a=check(y,h),c=check(d,h);differing.total++;differing.yF+=+a.f;differing.dF+=+c.f;differing.bothF+=+(a.f&&c.f);differing.yO+=+a.o;differing.dO+=+c.o;differing.bothO+=+(a.o&&c.o);}
 const oneSha=[..."甲丙戊庚壬"].flatMap((s,i)=>[["寅","亥"],["申","巳"]].map(([a,b])=>[s+a,F[0][i]+b]));
 const naExample=check(named("丙子"),named("乙巳"));
 if(rows!==20||financeOK!==20||officerOK!==20||combOK!==10||JSON.stringify(counts)!==JSON.stringify({base:300,f:60,o:60,nayinF:60,nayinO:60,fAndN:14,oAndN:8,he:60,fAndHe:30,both:0})||differing.total!==43200||differing.yF!==720||differing.dF!==720||differing.bothF!==36||differing.yO!==720||differing.dO!==720||differing.bothO!==36||triples.some(x=>x.edges.length!==2)||triples.map(x=>x.distinctSources).join(",")!=="1,2"||triples.map(x=>x.distinctTargets).join(",")!=="2,1"||oneSha.length!==10||oneSha.some(([a,b])=>{let c=check(named(a),named(b));return !c.f||!c.he})||!naExample.nayinF||naExample.f)throw Error("audit");
 return {status:"PASS",rows,financeOK,officerOK,combOK,counts,triples,differing,oneSha,explicitNayin:{example:["丙子","乙巳"],r:naExample}};
}
console.log(JSON.stringify(verify(),null,2));
