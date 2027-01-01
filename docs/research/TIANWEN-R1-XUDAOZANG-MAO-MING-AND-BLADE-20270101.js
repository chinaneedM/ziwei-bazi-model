// PDF 29–31, 40–41. Work only with named months, branch labels and palace indices.
'use strict'
const assert = require('node:assert/strict')
const z = [...'子丑寅卯辰巳午未申酉戌亥']
const range = z.map((v,i)=>i)
const mod = n => (n%12+12)%12
// Independent forward walk: label the staff palace with the hour and stop at Mao.
function walk(month, hour, step) {
  let p = 0
  for (let i=1; i<month; ++i) p = mod(p-1)
  const blade = mod(p-3)
  while(hour!==3) {
    hour = mod(hour+1)
    p = mod(p+step)
  }
  return {ming:p,blade}
}
function check(step) {
  const mao=[], snake=[], knife=[], pair=[], seated=[]
  for (const m of range) for (const h of range) {
    const {ming,blade} = walk(m+1,h,step)
    assert.equal(ming,mod(-m+step*(3-h)))
    assert.equal(z[blade],[...'酉申未午巳辰卯寅丑子亥戌'][m])
    const item = [m+1,z[h]]
    if (ming===3) mao.push(item)
    if (ming===3 && h===3) snake.push(item)
    if (ming===blade) knife.push(item)
    for (const y of range) {
      const xu = mod(7+y-1)
      if (blade===3 && xu===3) {
        pair.push([z[y],...item])
        if (ming===3) seated.push([z[y],...item])
      }
    }
  }
  assert.equal(mao.length,12)
  assert.equal(new Set(mao.map(x=>x[1])).size,12)
  assert.deepEqual(snake,[[10,'卯']])
  assert.deepEqual(knife,range.map(m=>[m+1,step===1?'午':'子']))
  assert.deepEqual(pair,z.map(h=>['酉',7,h]))
  assert.deepEqual(seated,[['酉',7,step===1?'午':'子']])
  return {mao,snake,knife:knife.length,pair:pair.length,seated}
}
assert.equal(z[walk(1,8,1).ming],'未')
assert.equal(z[walk(1,8,-1).ming],'巳')
const direct=check(1), control=check(-1)
assert.deepEqual(direct.mao.filter(([m,h])=>control.mao[m-1][1]===h),[[4,'酉'],[10,'卯']])
console.log({direct,control},JSON.stringify(direct.mao))
