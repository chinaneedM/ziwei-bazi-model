// 卷十三局部读法。逐日起时，不输入真实历日或吉凶。
'use strict';
const assert = require('node:assert/strict');
const stems = '甲乙丙丁戊己庚辛壬癸', branches = '子丑寅卯辰巳午未申酉戌亥';
const hours = new Map();
for (let i=0;i<60;i++) {
  const start = stems.indexOf('甲丙戊庚壬甲丙戊庚壬'[i%10]);
  hours.set(stems[i%10]+branches[i%12], [...branches].map((b,j)=>stems[(start+j)%10]+b));
}
assert.equal(hours.size,60);
for (const row of hours.values()) {
  assert.equal(new Set(row).size,12);
  assert(row.every(h=>hours.has(h)));
}
function compare(first, yi, fourth, ren) {
  // null = 一时不释，第四组仅按巳规范化后试算。将广信集另举两项纳入相容性试验。
  const targets = [['庚戌','丙'],['己亥',yi],['乙巳',fourth?'辛':null],['丙辰',ren]];
  const matched = targets.flatMap(([d,t])=>hours.get(d).filter(h=>t && h.startsWith(t)).map(h=>d+h));
  const named = [['丙辰','壬辰'],['丙辰','壬子'],['庚戌','丁亥'],['庚戌','丁丑'],
                 ['己亥',first],['己亥','乙丑'],['己亥','乙未']];
  assert(named.every(([d,h])=>hours.has(d)&&hours.has(h)));
  const invalid = named.filter(([d,h])=>!hours.get(d).includes(h)).map(x=>x.join(''));
  const common = named.map(x=>x.join('')).filter(x=>matched.includes(x));
  return {matched, invalid, common};
}
const readings = {
  N:['己亥',null,true,'壬辰'], Q:['己亥','乙',true,'壬'],
  K:['乙亥','乙',true,'壬'], C:['乙亥','乙',true,'壬'], W:['乙亥','乙',false,'壬']
};
const expected = {N:[4,4,1],Q:[6,4,2],K:[6,5,3],C:[6,5,3],W:[5,5,3]};
for (const [id,args] of Object.entries(readings)) {
  const r=compare(...args);
  assert.deepEqual([r.matched.length,7-r.invalid.length,r.common.length],expected[id]);
  assert.deepEqual(r.common.filter(s=>!s.startsWith('己亥')),['丙辰壬辰']);
  assert.deepEqual(r,compare(...args.slice(0,3),'壬辰'));
  const strict=compare(args[0],args[1],false,args[3]);
  assert.deepEqual(r.matched.filter(x=>!strict.matched.includes(x)),id==='W'?[]:['乙巳辛巳']);
  assert.deepEqual(strict.common,r.common);
  console.log(id,JSON.stringify(r));
}
assert.deepEqual(compare(...readings.K).common,['丙辰壬辰','己亥乙亥','己亥乙丑']);
assert.deepEqual(compare(...readings.Q).invalid,['丙辰壬子','己亥己亥','己亥乙未']);
assert.deepEqual(compare('己亥','乙',true,'壬辰'),compare(...readings.Q));
console.log('PASS');
