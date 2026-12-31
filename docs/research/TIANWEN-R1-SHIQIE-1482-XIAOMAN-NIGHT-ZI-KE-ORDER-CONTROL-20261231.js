"use strict";
// Historical nominal arithmetic, not modern ephemerides or verified 1482 calendar facsimile.
function verify(){
 const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",gz=n=>S[n%10]+B[n%12],mod=(x,m)=>(x%m+m)%m;
 const U=10000n*24n,Y=3652425n*24n,Q=Y/24n,C=60n*U;
 const w=mod((1482n-1384n)*Y+550375n*24n,C);
 function jdn(y,m,d){const a=Math.floor((14-m)/12),v=y+4800-a,u=m+12*a-3;return d+Math.floor((153*u+2)/5)+365*v+Math.floor(v/4)-32083;}
 const newmoon=jdn(1482,4,18),day=jdn(1482,5,13),winterJDN=day-Number((w%U+10n*Q)/U);
 const terms=[["winter",0],["lichun",3],["xiaoman",10]].map(([name,k])=>{let full=w+BigInt(k)*Q,z=mod(full,C),j=winterJDN+Number((w%U+BigInt(k)*Q)/U),secs=(z%U)*86400n;if(secs%U!==0n||gz(Number(z/U))!==gz((j+49)%60))throw Error("day coordinate");return{name,gz:gz(Number(z/U)),smallUnits:String(z%U),seconds:Number(secs/U),jdn:j}});
 if(day-newmoon!==25||gz((newmoon+49)%60)!=="己亥"||gz((day+49)%60)!=="甲子"||terms.map(x=>x.gz).join(",")!=="壬辰,戊寅,甲子"||terms[2].seconds!==85266)throw Error("term");
 const z=mod(w+10n*Q,C),small=z%U,scale=12n*small,whole=scale/U,rem=scale%U,half=rem>=U/2n;
 const remainder=rem-(half?U/2n:0n),idx=Number(remainder/(1200n*24n));
 const sizes={initial:[144,864,864,864,864],terminal:[864,864,864,864,144]},off=terms[2].seconds%3600,names=["初初","初一","初二","初三","初四"];
 const windows=Object.fromEntries(Object.entries(sizes).map(([k,a])=>{let v=0;const edges=[0];for(const n of a){v+=n;edges.push(v)}let i=a.findIndex((_,i)=>off>=edges[i]&&off<edges[i+1]);if(edges[5]!==3600||i<0)throw Error("windows");return[k,{label:names[i],edges:edges.map(n=>23*3600+n),selected:[23*3600+edges[i],23*3600+edges[i+1]]}]}));
 if(whole!==11n||!half||idx!==2||windows.terminal.label!=="初二"||windows.initial.label!=="初三")throw Error("ke");
 return {status:"PASS",inputs:{epoch:1384,target:1482,years:98,dayUnits:10000,yearUnits:3652425,qiYing:550375},terms,newmoon:{jdn:newmoon,gz:"己亥"},day:{jdn:day,gz:"甲子",lunarDay:26},official:{wholeShichen:Number(whole),half:"子初",residualNumerator:String(remainder),scaleDenominator:24,keIndex:idx,label:"初二"},windows};
}
console.log(JSON.stringify(verify(),null,2));
