"use strict";
// Abstract nominal month/day/hour labels, not actual historical nativities.
function verify(){
 const mod=x=>(x%12+12)%12, signs=[-1,1], hist={}, histE={};
 let eqE=0,masked=0,eqAll=0,allDistinct=0,example=null,meetNeg=[],meetPos=[],relative=0;
 for(let m=0;m<12;m++){
  if(mod(4+m)===mod(10-m))meetNeg.push(m+1);
  if(mod(4+m)===mod(10+m))meetPos.push(m+1);
  for(let d=0;d<30;d++){
   const v=signs.flatMap(s=>signs.map(a=>mod(10+s*m+a*d))),k=new Set(v).size;
   histE[k]=(histE[k]||0)+1;
   if(v[0]===v[3]){eqE++;if(mod(10-m)!==mod(10+m))masked++;}
   for(let h=0;h<12;h++){
    const vals=signs.flatMap(s=>signs.flatMap(a=>signs.map(c=>[mod(10+s*m),mod(10+s*m+a*d),mod(10+c*h)].join(","))));
    let n=new Set(vals).size;hist[n]=(hist[n]||0)+1;
    if(vals[0]===vals[7])eqAll++;
    if(n===8){allDistinct++;if(!example)example={month:m+1,day:d+1,hour:h,values:vals};}
   }
  }
 }
 for(let h=0;h<12;h++){const q=mod(4+h);if(mod(q+2)===mod(6+h)&&mod(q-2)===mod(2+h))relative++;}
 const actual={cases:4320,eightSeatOnly:histE,joint:hist,eqE,masked,eqAll,allDistinct,meetNeg,meetPos,relative,example};
 const ok=JSON.stringify(histE)==='{"1":10,"2":110,"3":80,"4":160}'&&JSON.stringify(hist)==='{"1":20,"2":300,"4":1500,"8":2500}'&&eqE===60&&masked===50&&eqAll===20&&allDistinct===2500&&meetNeg.join(",")==="4,10"&&meetPos.length===0&&relative===12&&example.month===2&&example.day===2&&example.hour===1;
 if(!ok)throw Error(JSON.stringify(actual));return {status:"PASS",...actual};
}
console.log(JSON.stringify(verify(),null,2));
