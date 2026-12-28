// Historical comparison only: received geometry, reported Shifa convention, transcribed lines, conditional calendar boundaries.
function verify(){
  const require=(x,m)=>{if(!x)throw Error(m)};
  const order=["南","西南","西","西北","北","东北","东","东南"];
  const received=["离","坤","兑","乾","坎","艮","震","巽"];
  const shifa=["坎","坤","兑","乾","离","艮","震","巽"];
  const transformations=[];
  for(const sign of [1,-1])for(let shift=0;shift<8;shift+=2){
    const a=order.map((_,i)=>received[(sign*i+shift+8)%8]);
    transformations.push({sign,shift,match:a.filter((x,i)=>x===shifa[i]).length});
  }
  require(transformations.length===8 && Math.max(...transformations.map(x=>x.match))===6 && !transformations.some(x=>x.match===8),"D4 non-equivalence");
  const trigram={"111":"乾","110":"巽","101":"离","100":"艮","011":"兑","010":"坎","001":"震","000":"坤"};
  function decode(seq){const bits=seq.map(x=>x%2).join("");return [trigram[bits.slice(0,3)],trigram[bits.slice(3,6)]];}
  const a=[6,6,1,6,6,6],b=[6,1,1,6,1,1];
  const forward=[decode(a),decode(b)],reverse=[decode(a.slice().reverse()),decode(b.slice().reverse())];
  require(JSON.stringify(forward)===JSON.stringify([["震","坤"],["兑","兑"]]),"forward");
  require(JSON.stringify(reverse)===JSON.stringify([["坤","艮"],["巽","巽"]]),"reverse");
  const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";
  const cycle=Array.from({length:60},(_,i)=>stems[i%10]+branches[i%12]);require(cycle.indexOf("乙未")===31,"day cycle");
  const months=[29,30].map(L=>({length:L,relativeLastDay:L,fixed30Exists:30<=L,window:[L,1,2,3,4],duration:5}));
  require(!months[0].fixed30Exists&&months[1].fixed30Exists&&months.every(x=>x.duration===5),"relative last day");
  return {directionOrder:order,transformations,identityMatch:transformations[0].match,forward,reverse,dayOrdinal:cycle.indexOf("乙未")+1,months};
}
console.log(JSON.stringify(verify(), null, 2));
