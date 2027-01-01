// 卷十三名福。判断名义年干、月、日、时标签相容性，不计出生概率。
'use strict';
const assert = require('node:assert/strict');
const S='甲乙丙丁戊己庚辛壬癸', B='子丑寅卯辰巳午未申酉戌亥';
const cycle = Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
const born = (a,b)=>(Math.floor(S.indexOf(a)/2)+1)%5===Math.floor(S.indexOf(b)/2);
const different = (a,b)=>S.indexOf(a)%2!==S.indexOf(b)%2;
const months='寅卯辰巳午未申酉戌亥子丑', lu='寅卯巳午巳午申酉亥子';
const list='酉午巳辰巳寅卯戌亥申'; // 已、己、巳及戌形的试算层
const rows=[];
for (const [i,y] of [...S].entries()) {
  const start=S.indexOf('丙戊庚壬甲'[i%5]);
  const row=[...months].map((b,j)=>S[(start+j)%10]+b);
  assert(row.every(p=>cycle.includes(p)));
  const at=b=>row[months.indexOf(b)];
  const candidates=row.filter(p=>different(p[0],y)&&born(p[0],y));
  const seat=cycle.filter(p=>p[1]===lu[i]&&born(y,p[0]));
  assert.equal(seat.length,1);
  const text=at(list[i]);
  const counts=[0,0,0,0]; // 无、仅日、仅时、同时
  for (const d of cycle) {
    const z=S.indexOf('甲丙戊庚壬'[S.indexOf(d[0])%5]);
    for (const [j,b] of [...B].entries()) {
      const h=S[(z+j)%10]+b;
      counts[Number(d===seat[0])+2*Number(h===seat[0])]++;
    }
  }
  assert.equal(counts.reduce((a,b)=>a+b),720);
  assert.equal(counts[1]+counts[3],12);
  assert.equal(counts[2]+counts[3],12);
  rows.push({y,text,candidates,annual:at(lu[i]),seat:seat[0],counts});
}
const select = pred => rows.filter(pred).map(r=>r.y).join('');
assert.equal(select(r=>different(r.y,r.text[0])),S);
assert.equal(select(r=>!r.candidates.includes(r.text)),'丙');
assert.equal(select(r=>r.candidates.length>1),'己庚');
assert.equal(rows.flatMap(r=>r.candidates).length,12);
assert.deepEqual(rows.flatMap(r=>r.candidates.filter(p=>p!==r.text)),['乙未','丙子','己丑']);
assert.equal(select(r=>r.annual===r.seat),'甲己癸');
assert.deepEqual(rows.filter(r=>r.annual===r.seat).flatMap(r=>r.candidates),['癸酉','丙寅','丙子','庚申']);
assert.deepEqual(rows.map(r=>r.seat),'丙寅 丁卯 己巳 戊午 辛巳 庚午 壬申 癸酉 乙亥 甲子'.split(' '));
assert.equal(select(r=>r.counts[3]===1),'丙丁癸');
assert.deepEqual(rows[0].counts,[696,12,12,0]);
assert.deepEqual(rows[5].counts,[696,12,12,0]);
console.table(rows.map(r=>({...r,candidates:r.candidates.join(' '),counts:r.counts.join('/')})));
console.log('PASS');
