"use strict";
// Textual arithmetic and independent ideal solar geometry only; not historical weather, empirical divination or production logic.
function verify(){
 const unit=12,step=4*unit+4,start=13*unit;
 const lead=Array.from({length:4},(_,i)=>start-i*step);
 const surplus=Array.from({length:3},(_,i)=>(i+1)*step);
 const altitude=(lat,decl)=>90-Math.abs(lat-decl);
 const cases=[-35,0,35,45].map(lat=>({latitude:lat,noonAtPositiveDecl:+altitude(lat,23.44).toFixed(2),noonAtEquinox:+altitude(lat,0).toFixed(2),noonAtNegativeDecl:+altitude(lat,-23.44).toFixed(2)}));
 const directions={east:["木","金","水","火"],south:["火","水","木","金"],west:["金","木","火","水"],north:["水","火","金","木"]};
 const rot=["木","火","金","水"],cycle=x=>rot[(rot.indexOf(x)+1)%4];
 const ordered=[directions.east,directions.south,directions.west,directions.north];
 const rotations=ordered.every((a,i)=>a.every((v,j)=>cycle(v)===ordered[(i+1)%4][j]));
 if(lead.join(",")!=="156,104,52,0"||surplus.join(",")!=="52,104,156"||!rotations||cases[0].noonAtPositiveDecl!==31.56||cases[2].noonAtPositiveDecl!==78.44)throw Error("model");
 return {status:"PASS",unit:"nominal shichen",step,lead,surplus,cases,directions,rotations,decimalCheck:{annualDays:(3+4/100+37.5/10000)*120,smallKeDays:43.83/6,meanMonth:365.25/12}};
}
console.log(JSON.stringify(verify(),null,2));
