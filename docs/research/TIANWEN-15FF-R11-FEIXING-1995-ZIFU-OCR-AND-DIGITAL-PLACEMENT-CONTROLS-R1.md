# 15FF-R11｜《飞星紫微斗数》点校文字层与数字安星误读反证（2026-12-15）

状态：CHECKPOINT_ONLY / 可能重复候选；不作正式来源准入、清刻原叶裁决或软件修改。基线 2ab2704a8e96c52b9b15ada527707cd04e13989c / tree 968440f9d90fe314c03a4437c2772a16754c3b1e。14/14精确HEAD Actions成功，既有2006来源/397分片、Matrix222/222、graph819/581、69未决五P0、CLOSED与完整NEXT不动。

## 上一请求的实际回执
run 49345399313/job 151851699596；query 15ff-r11-jinglan-case-counterexamples-jicheng607-20261215；request 24a7c5fde142c382148d0ff11b8eeea8575691df；manifest 1e21166d70856c72b826b3535bc3366d7c57dd6a；398文件/2006记录，5命中、未截断，全部仅SK1610：
- docs/research/TIANWEN-15BV-ZIPING-MING-RETROSPECTIVE-SOURCE-SHARD-R1.json @ 1a9dd466aa8e63bbbff34d2562ed0f2481f278fb
- docs/research/TIANWEN-15FF-R11-SANCHE-JINGJI-REFERENCE-SOURCE-SHARD-R1.json @ a358a8d367b806adef5d79c921350d4e241ded2f
- docs/research/TIANWEN-15FF-R11-WUYAO-SIYAN-DUBU-SOURCE-SHARD-R1.json @ de5a4e709600189e88eea4489efaff46700f65a5
- docs/research/TIANWEN-15FF-R11-REPUBLICAN-FU-WENSHAN-SOURCE-SHARD-R1.json @ 2ba8e544439df7338e75454b0434c89be83189a5
- docs/research/TIANWEN-15FF-R11-WUXING-STRENGTH-UPSTREAM-SOURCE-SHARD-R1.json @ 88dfdcad2eff659aabc05314cc6eb5ecada11b39
此仅全登记来源字面范围，不等于历史语义查重或准入完成。

## A. 丑卯／丑寅异文的竞争解释
[八字谱规则清单](https://bazipu.com/rules) ZWDS-004 声称1995中州古籍点校（据1856连元梓本）之OCR中三处为丑→寅，认作真实流派异文，并在其本站作废。[国学术数馆转载出版说明](https://www.ixssu.com/zwds/zwds001.html) 称1856连元阁本、现代断句点校、地盘东西对调。均非1856实物证明。
另公开[中州古籍《飞星紫微斗数》PDF](https://vr-d.com/pdf-file/%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0%2F%E9%A3%9E%E6%98%9F%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0_%E9%99%88%E6%8A%9F.pdf)卷三印刷115–116页可检索文字层，l2802–2817：诀句丑卯互安、金四局初三紫微丑天府卯/初八反向、图后复述丑→卯和卯→丑。l2821–2829（117页）明列紫微寅、廉贞午；l2879–2886（119页）羊陀以禄存为中心。尝试web页图索引121/122/123/125及3均不可访问；未取PDF字节、未核原字/图格、版次页或物理1856底本。该文字层自身亦有“且”“午卯”等疑识；不能用另一OCR直接裁决。出版说明中东西对调不足以解释明确地支字名变化。
与既有15AM《捷览》现代受读和已登记原叶证据分开；该PDF不新增一件清刻实物。至少两种解释仍待核：①同一版点校OCR异识；②不同版次/数字对象确有异文。优先锁定两PDF对象、出版页、115–116页图及清刻原图，逐字与图格同核，不先用流派标签裁断。

## B. 现代古籍网站机械反证（非古史证据）
[紫微阁卷一](https://ziwei.abn.cn/library/quanji/0/) l19把安紫微写成生年干直接决定；[卷八](https://ziwei.abn.cn/library/quanji/7/) l12–14把廉贞与紫微说成对宫、羊陀夹紫微。网页标签称明代刊本但当前所见无具体底本/原叶定位。复用既有[15AM](./TIANWEN-15AM-JIELAN-FIVE-BUREAU-BIRTHDAY-VS-XUDAOZANG-YEAR-BRANCH-ZIWEI-R1.md)五行局+生日例（不重复计数）、[捷览受读布南北二斗及禄存羊陀](https://tool.shixingji.club/library/ziweidoushujielan)以及上述点校文字层作对照。
1. 廉贞：子=0，十二支顺数，受读紫微系廉贞偏移-8（即+4）；网页对宫则+6。实枚举12个紫微宫，吻合0/12。例紫微寅，受读廉贞午，网页对宫为申（网页另述廉贞戌，戌亦非寅对宫）。
2. 羊陀：以年干禄存为中心，假设前后各一宫，网页若以紫微中心则不同。按甲至癸禄存索引2,3,5,6,5,6,8,9,11,0；枚举10年干×12个条件紫微宫共120，中心相同10，中心不同110；比较的是有序羊陀宫位，不是完整出生历法的可达性。例甲年禄存寅、紫微子，旧受读羊卯陀丑，网页按紫微中心则羊丑陀亥。
```js
const lu=[2,3,5,6,5,6,8,9,11,0];let l=0,n=0,m=0;
for(let z=0;z<12;z++){if((z+4)%12===(z+6)%12)l++;
 for(let g=0;g<10;g++){n++;if(lu[g]===z)m++;}}
console.log(l,n,m); // 0,120,10
```
网站可作为数字转录污染反例，不认作明刻独立传本；不推断其生成机制。此不证明现行产品有缺陷。

## 查重与下一步
实际树8519条，筛查JIELAN、QUANJI、FEIXING、LIANYUAN、ABN、YANGTUO、LIANZHEN、DIGITAL等；复核15AM与14E及紫微史纲对应段落；15AM同年支两生日的差分、既有拾星集四卷/五卷边界不重计。14E为民国/1972出版范围，与待核1995页图不能混同。尚未读遍所有历史主题和命中分片，故A、B均为待查重候选，不宣称新增历史见证。下一轮读取本请求CI完整命中并消歧，原页访问若无获准免费路径保留未决，转独立早期紫微及宋元日干术式。宋元检索所见主要为明清追述、旧注和现代论文，未找到新的独立原叶，未计成果。独立候选2组（A异文反证，B数字机械反证）；低于高复杂5–10目标。TRANSMISSION_IMPACT=NONE。
