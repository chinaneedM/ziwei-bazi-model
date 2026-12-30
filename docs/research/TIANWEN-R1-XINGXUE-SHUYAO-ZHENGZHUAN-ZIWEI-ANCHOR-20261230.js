// Tianwen historical research candidate only; no production charting.
// y=birth-year branch; f=transiting-year branch; hour=birth-hour branch. Zi=0.
function mod12(v){return ((v%12)+12)%12}

function pair(a){return [mod12(4+a),mod12(10-a)]}

function equal(a,b){return a.every((x,i)=>x===b[i])}

function ziwei(y){return mod12(7+y)}

function verify(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)}, counts={total:0,all_distinct:0,exactly_two_equal:0,all_equal:0,natal_hour_pair_equal:0,natal_flow_pair_equal:0,hour_flow_pair_equal:0,ziwei_dijie_equal:0,zhengzhuan_longchi_santai_equal:0,shuyao_longchi_santai_equal:0}, distinct=new Set();
 for(let a=0;a<12;a++){const p=pair(a);distinct.add(p.join(","));assert(mod12(p[0]+p[1])===2,"pair sum")}
 assert(distinct.size===12,"bijection");
 for(let y=0;y<12;y++)for(let f=0;f<12;f++)for(let hour=0;hour<12;hour++){
  const py=pair(y),pf=pair(f),ph=pair(hour),n=new Set([y,f,hour]).size;
  counts.total++;counts[n===3?"all_distinct":n===2?"exactly_two_equal":"all_equal"]++;
  counts.natal_hour_pair_equal+=Number(equal(py,ph));
  counts.natal_flow_pair_equal+=Number(equal(py,pf));
  counts.hour_flow_pair_equal+=Number(equal(ph,pf));
  counts.ziwei_dijie_equal+=Number(ziwei(y)===mod12(7+f));
  counts.zhengzhuan_longchi_santai_equal+=Number(ph[0]===pf[0]);
  counts.shuyao_longchi_santai_equal+=Number(pf[0]===pf[0]);
  assert(equal(py,ph)===(y===hour),"hour natal scope");
  assert(equal(py,pf)===(y===f),"flow natal scope");
  assert(equal(ph,pf)===(hour===f),"hour flow scope");
  assert((ph[0]===pf[0])===(ph[1]===pf[1]),"co-location of both pairs");
 }
 assert(counts.total===1728&&counts.all_distinct===1320&&counts.exactly_two_equal===396&&counts.all_equal===12,"partition");
 for(const k of ["natal_hour_pair_equal","natal_flow_pair_equal","hour_flow_pair_equal","ziwei_dijie_equal","zhengzhuan_longchi_santai_equal"])assert(counts[k]===144,k);
 assert(counts.shuyao_longchi_santai_equal===1728,"flow pair");
 const example={y:2,f:8,hour:5,ziwei:ziwei(2),dijie:mod12(7+8),birth_year:pair(2),birth_hour:pair(5),flow_year:pair(8)};
 assert(example.ziwei===9&&example.dijie===3,"example");
 return {status:"PASS",scope:"conditional abstract branch inputs; not historical frequency or runtime",counts,example};
}
console.log(JSON.stringify(verify(),null,2));
