// Conditional arithmetic controls; no historical source dating or production changes.
function verify(){
const A=[2,9,4,7,5,3,6,1,8], B=[4,9,2,3,5,7,8,1,6];
const lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
const sum=a=>a.reduce((s,n)=>s+n,0), sums=a=>lines.map(l=>sum(l.map(i=>a[i])));
const reflect=a=>a.map((_,i)=>a[Math.floor(i/3)*3+2-i%3]);
const rotate=a=>a.map((_,i)=>a[(2-i%3)*3+Math.floor(i/3)]);
const need=(p,m)=>{if(!p)throw Error(m)};
let count=0;const squares=[];
function enumPerm(p,rest){if(!rest.length){count++;if(sums(p).every(n=>n===15))squares.push(p);return}for(let i=0;i<rest.length;i++)enumPerm(p.concat(rest[i]),rest.filter((_,k)=>k!==i))}
enumPerm([],Array.from({length:9},(_,i)=>i+1));
let orbit=[], v=B;for(let i=0;i<4;i++){orbit.push(v.join(","),reflect(v).join(","));v=rotate(v)}
need(count===362880&&squares.length===8&&new Set(orbit).size===8&&squares.every(s=>orbit.includes(s.join(","))),"magic square enumeration");
need(reflect(A).join(",")===B.join(","),"mirror");
const seasonal=[1,8,3,4,9,2,7,6], durations=[46,46,46,45,46,46,46,45];
let starts=[],d=1;for(const n of durations){starts.push(d);d+=n}
const dayCycle=n=>1+(n-1)%9, joint=Array.from({length:9},(_,i)=>i+1).find(y=>y*sum(durations)%9===0);
need(d===367&&sum(durations)===366&&starts.join(",")==="1,47,93,139,184,230,276,322","nominal seasonal span");
need(dayCycle(367)===7&&joint===3,"conditional continuous phase");
need(sum([1,2,3,4,5,6,7,8,9])===45&&sum([1,2,3,4,5,6,7,8,9,10])===55,"number totals");
return {permutations:count,magic_squares:squares.length,dihedral_orbit:new Set(orbit).size,mingtang_sums:sums(A),lingshu_sums:sums(B),mirror:true,seasonal,durations,starts,nominal_days:sum(durations),next_winter_day:367,continuous_daily_palace:dayCycle(367),reset_daily_palace:1,conditional_joint_repeat_years:joint,conditional_joint_repeat_days:joint*sum(durations)};
}
console.log(JSON.stringify(verify(), null, 2));
