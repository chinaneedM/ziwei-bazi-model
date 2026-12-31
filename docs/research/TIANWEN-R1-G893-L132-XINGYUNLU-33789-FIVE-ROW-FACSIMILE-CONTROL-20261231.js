"use strict";
// Finite transcription comparison; not a calibrated historical lunar algorithm.
function verify(){
 // Transcriptions from a single G893 object's previously archived collation and the newly viewed later print.
 // Unit = one millionth of an original 損益分. Do not conflate the two with independent early editions.
 const g893=[7631325,7759675,7886075,8010525,8133025];
 const print33789=[7631325,7759675,7886075,8010525,8133025];
 const rows=print33789.map((v,i)=>({limit:i+130,print:v,g893:g893[i],difference:v-g893[i]}));
 const differences=print33789.slice(1).map((v,i)=>v-print33789[i]);
 const second=differences.slice(1).map((v,i)=>v-differences[i]);
 if(rows.some(x=>x.difference!==0)||differences.join(",")!=="128350,126400,124450,122500"||second.join(",")!=="-1950,-1950,-1950"||print33789[2]!==7886075)throw Error("collation");
 return {status:"PASS",units:"1e-6 original 損益分",rows,differences,secondDifferences:second,scope:"direct read of a later print; not the missing 1600 Xu An original"};
}
console.log(JSON.stringify(verify(),null,2));
