# 天问R1｜《御定星历考原》纳音单字讹误的检出边界（条件研究候选，2026-12-25）

主HEAD dfa6fffb6304a8c82d43ce3c96202922e13e2950 / tree d19728e69dd0d7d0c13b2974ca9c89e07363ff0c，15/15 push success。候选父3e87973fa20a6a1902b581f0aa09f854e6ea6e6e，run51753638337初查in_progress。实际从固定主读取 docs/research/evidence/batch-12mm/xingli-kaoyuan-v1.html（blob 3ed9e9fef57ae517bb136fdc5bb1e09accfe3a90，88019 JS字符）及 TIANWEN-R1-XINGLI-KAOYUAN-NAYIN-INTERMEDIATE-NUMBER-CONTROL-20261219.md，复用后者所明示合数模型与30对既有研究。实际树筛NAYIN等研究名，并读既有同模型报告；完整语义查重未完成，不称首次历史发现。未调用外部网页或截图，不声明原刻核读。

## 模型与穷举
以十干S=甲乙丙丁戊己庚辛壬癸、十二支B=子丑寅卯辰巳午未申酉戌亥，零基索引i，合法柱C[i]=S[i%10]+B[i%12]。纳音相邻对另一柱C[i XOR 1]。柱值V=18−(干序 mod5)−(支序 mod6)，对的合数为两柱V和，最终输出由模5决定。以60柱中的每柱作为变更位置，另一柱固定，分别将一干换为其余9干、一支换为其余11支。1200为形式实验样本，非真实OCR频率。实际JS结果：660非法、540仍合法（换干240、换支300）；合法换干中0个最终输出不变，合法换支中60个最终输出不变，且60个的单柱V也完全相同。固定相邻配对检查可检出全部540个合法变更（正确配对另一柱唯一）。此检出率只适用于固定另一柱且单字替换的模型，若整对被替换或双字同时改变，不得外推。

例：甲子乙丑→甲午乙丑，18+16=34；丙寅丁卯→丙申丁卯，14+12=26；戊辰己巳→戊戌己巳，10+13=23。后者均为人为构造错误，非原书实际讹文。原因：支序加6 mod12使支数完全不变。与12-19旧丙申丁酉合数36/26、余数13/23的十位误差不同：旧错误中间量检查能检出，而此处中间量及输出均无法检出对冲支替换。可复用的校勘层次：字符合法域→柱配对→每项数值及中间量→输出→回到原图。算法一致不证明古籍原字。

## 可重放代码
```js
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const C=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
const V=p=>18-S.indexOf(p[0])%5-B.indexOf(p[1])%6;
let invalid=0,valid=[0,0],same=[0,0],sameV=[0,0],pairMiss=0;
for(let i=0;i<60;i++){
 const p=C[i],q=C[i^1];
 for(let k=0;k<2;k++)for(const ch of (k===0?S:B)){
  if(ch===p[k])continue;
  const x=k===0?ch+p[1]:p[0]+ch;
  if(!C.includes(x)){invalid++;continue}
  valid[k]++;
  if((V(x)+V(q))%5===(V(p)+V(q))%5)same[k]++;
  if(V(x)===V(p))sameV[k]++;
  if(C.indexOf(x)===(C.indexOf(q)^1))pairMiss++;
 }
}
console.log({invalid,valid,same,sameV,pairMiss});
```
本次实际运行等价循环确认invalid660、valid[240,300]、same[0,60]、pairMiss0；另按支序模6可推sameV[0,60]，非外部史料。0新古本、0新原叶、0正式来源、0算法改动、0风险关闭。2040/408、222/222、819/581、69未决五P0、NEXT及CLOSED保持。条件检验一组，非古代规则新证。TRANSMISSION_IMPACT=NONE。
