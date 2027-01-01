// node <file>     NLC 02608 fasc.167 PDF 29–30, 49, 52, 87, 110.
// Relative coordinates only. No prediction, no assumed historical definition of 拱.
'use strict'
const assert = require('node:assert/strict')
const ring = [...'子丑寅卯辰巳午未申酉戌亥']
const all = ring.map((_, i) => i)
const mod = n => ((n % 12) + 12) % 12
const at = (list, start, step) => {
  assert.equal(new Set(list).size, list.length)
  return Object.fromEntries([...list].map((s, i) => [s, mod(start + step * i)]))
}
const natal = all.map(y => at('紫虛貴印壽空鸞庫貫文福祿', 7 + y, -1))
const move = '紫鸞文貴虛印壽福祿庫貫' // 紫微 is one name. No silent 空.
const offsets = p => [...'貴印庫福祿'].map(s => mod(p[s] - p.貫))
const dist = (a,b) => Math.min(mod(a-b), mod(b-a))
const tri = (a,b) => [4,8].includes(mod(a-b))
const broad = (a,b) => [0,4,6,8].includes(mod(a-b))
const common = (p, relation) => all.filter(h => [p.祿,p.貫].every(x => relation(x,h)))
const liuhe = []
for (const [y,p] of natal.entries()) {
  // Independent branch-pair lookup vs. index rotation
  assert.equal(ring[p.紫], [...'未申酉戌亥子丑寅卯辰巳午'][y])
  assert.equal(p.貫, mod(y-1))
  assert.deepEqual(offsets(p), [6,5,1,10,9])
  assert.deepEqual(common(p,broad), [])
  assert.equal(tri(p.福,p.貫) || tri(p.福,p.祿), false)
  if ([...'丑子亥戌酉申未午巳辰卯寅'][p.貫] === ring[p.印]) liuhe.push(ring[y])
}
assert.deepEqual(liuhe, ['巳','亥'])
assert.deepEqual(natal[2], {紫:9,虛:8,貴:7,印:6,壽:5,空:4,鸞:3,庫:2,貫:1,文:0,福:11,祿:10})
let mixed = 0, trials = 0, gapTrials = 0, gapCommon = 0, gapFu = 0
for (const start of all) for (const step of [-1,1]) {
  const q = at(move,start,step)
  assert.deepEqual([...'貴印庫福祿'].map(s=>dist(q[s],q.貫)),[5,5,1,3,2])
  assert.deepEqual(common(q,tri), [])
  assert.equal(common(q,broad).length,2)
  assert(!common(q,broad).includes(q.福))
  for (const p of natal) {
    trials++
    if (p.庫 === q.貫) mixed++
  }
  // Sensitivity only: keep 紫 as start, place a blank in any one remaining slot.
  for (let i=1; i<=11; i++) {
    const r = at(move.slice(0,i)+'□'+move.slice(i),start,step)
    gapTrials++
    gapCommon += Number(common(r,broad).length>0)
    gapFu += Number(common(r,broad).includes(r.福))
    assert(!common(r,tri).length)
  }
}
assert.deepEqual([mixed,trials,gapTrials,gapCommon,gapFu],[24,288,264,216,0])
console.log({natalFromGuan:offsets(natal[0]),liuhe,mixed,trials,gapTrials,gapCommon,gapFu})
