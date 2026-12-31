"use strict";
// Conditional reciprocal replay and outer integer bounds; not a historical coefficient constructor.
function verify(){
 const N=8200000000n;
 const raw=[[0,"疾",12071,679214],[0,"遲",9855,832064],[1,"疾",12065,679651],[1,"遲",9861,831558],[166,"疾",9861,831558],[166,"遲",12065,679651],[167,"疾",9855,832064],[167,"遲",12071,679214]];
 const rows=raw.map(([limit,lane,rate,coefficient])=>{
  const r=BigInt(rate),c=BigInt(coefficient),floor=N/r,roundLow=2n*N/(2n*r+1n),roundHigh=2n*N/(2n*r-1n),truncLow=N/(r+1n),truncHigh=N/r;
  return {limit,lane,rate,coefficient,floor:Number(floor),residual:Number(c-floor),roundedRateEnvelope:[Number(roundLow),Number(roundHigh)],truncatedRateEnvelope:[Number(truncLow),Number(truncHigh)],roundedRatePossible:c>=roundLow&&c<=roundHigh,truncatedRatePossible:c>=truncLow&&c<=truncHigh,impliedRateLower:Number(N)/Number(c+1n),impliedRateUpper:Number(N)/Number(c)};
 });
 const pairs=raw.filter(x=>x[0]===0||x[0]===1).map(x=>{const q=raw.find(y=>y[0]===167-x[0]&&y[1]!==x[1]);return {limits:[x[0],q[0]],lanes:[x[1],q[1]],equal:x[2]===q[2]&&x[3]===q[3]};});
 if(rows.filter(x=>x.residual===0).length!==6||rows.filter(x=>x.residual===-100).length!==2||rows.some(x=>x.residual===-100&&(x.roundedRatePossible||x.truncatedRatePossible))||pairs.some(x=>!x.equal))throw Error(JSON.stringify({rows,pairs}));
 return {status:"PASS",pairs,rows};
}
console.log(JSON.stringify(verify(),null,2));
