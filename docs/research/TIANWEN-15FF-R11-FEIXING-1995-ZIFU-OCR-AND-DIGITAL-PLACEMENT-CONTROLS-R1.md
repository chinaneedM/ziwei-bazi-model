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


## 2026-12-15｜精确回执、书目实体与互安约束（续查，CHECKPOINT_ONLY）
基线 b4f93033df1a2b20ce0a78ec22d6ab9c87b28785 / tree 4a680cea3346c0f78a9ab77c3241cda48d851891；精确HEAD Actions 13/14成功；continuity run 49445594930/job 152205807310成功。查询 `15ff-r11-feixing-1995-zifu-ocr-abn-placement-20261215` request 3e7d55254b42e5c870778718db0ff85c5c6d1f72 返回398文件/2006记录、23命中、truncated=true；不能领作完整命中列表或准入。1995单词命中18，属高噪声。根注册表返回徐良弼为韩国大学江左书林本 EXT-KOREA-UNIVERSITY-JIANGZUO-ZIWEI-QUANJI-CAT737166 等；vr-d域名另有南阳堂、王亭之及康节说易扫描，域名命中不等于本次目标对象。保留未消歧记录，不删除旧数据。本次缩窄为对象ID、章句、URL与ISBN；下一轮须读完整精确回执及命中原分片。

### C. 1995书目与数字对象边界
直接读[CiNii BA74300310](https://ci.nii.ac.jp/ncid/BA74300310) l108–175：郑州中州古籍出版社1995.1第一版、陈抟旧题/徐良弼校正、中国神秘文化通鉴丛书、4,326p、21cm、ISBN7534812992，列东北大学附属图书馆00960265062、佛教大学附属图书馆0011014105；东北大学原OPAC跳转本环境不可达，未验证单册。日本[NDL Search](https://ndlsearch.ndl.go.jp/books/R100000136-I1970586434836911246) l44–68、169–188明示提供元CiNii，同一NCID，不是第三馆实物证据。Google Books同ISBN但URL题名千里命稿、页面标题飞星紫微斗数，未确认扫描身份。Scribd公开目录[11191278](https://ro.scribd.com/document/573250856/飞星紫微斗数-11191278)标326正文/336平台页，六卷，并非本轮直接页图；[问灵枢](https://www.asklingshu.com/classics/books/zw_feixing_doushu_general)列388网页页、现代分节及点校，不能用388与326的差直接推古本增删。数字站自称同系或公版亦不证底本年代、源流。此为1995版书目及替身页码的候选定位，不构成1856或宋代实体。

### D. 同一现代PDF受读对象中的两套操作及互安反证
重新打开前次PDF的[锚点page=123](https://vr-d.com/pdf-file/%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0%2F%E9%A3%9E%E6%98%9F%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0_%E9%99%88%E6%8A%9F.pdf#page=123)（不带锚点接口不可达），l2802–2817印刷115–116明确丑卯、寅申同宫；截图请求122返回不支持，仍是文字层非亲验图。另同一URL的[page=13](https://vr-d.com/pdf-file/%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0%2F%E9%A3%9E%E6%98%9F%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0_%E9%99%88%E6%8A%9F.pdf#page=13) l248–267印刷6–7给出生年支从未起子顺至年支安紫微，寅年酉，随后逆布虚贵等。卷三则五局及生日安紫府。两规则在同一现代受读对象不同卷并存，不能以书名“飞星”给全卷指定一种起星规则；直接刊本编合年代及谱系未证。复用15AM两函数反例，不再计为新函数；本轮仅限定其同一数字对象内并存的位置。未核PDF图页或1995版权页，不据此确定实际编者。

[八字谱ZWDS-004](https://www.bazipu.com/rules) l169–170明确其OCR另读丑→寅，并同时接受寅申同宫；若额外要求“互安”是双射且自反的配对（互换两次回原），则 f(1)=2 与 f(2)=2 已发生输出碰撞，且 f(f(1))=2≠1。不能扩展为任何满足这三条约束的全表。实际枚举传统条件镜像 f(b)=(4-b) mod12，子=0；12输出互异、固定寅申、互换两次12/12。仅把丑→卯改成丑→寅的最小扰动，11个不同输出、两处二次回归失败（丑、卯）。复算：
```js
let f=Array.from({length:12},(_,i)=>(4-i+12)%12);
let g=f.slice();g[1]=2;
for(let a of [f,g])console.log(new Set(a).size,a.filter((v,i)=>a[v]!==i).length);
// 12,0 ; 11,2
```
这是一项条件一致性检验，不假设古人所有安星函数都必须双射、不以数学证OCR必错、不还原未见的图。若所谓异文另有非互安规则，须独立取原文与完整十二宫表。旧15AM已有丑卯例，新增候选仅为对丑寅解释的约束反证及同对象卷级定位，不重复计数。

查重实际读15J/14E/15L及紫微史纲对应段落，已有不同星系、年支和生日参照及历史书目，不重计；现仍未排除其他语义重复，保持候选。下一轮领窄查询结果，若已覆盖则前向勘误并关联；不再扩大1995外围书目，回到独立早期原叶和宋元日干操作。核心CLOSED、五P0、原NEXT及六权威不变；TRANSMISSION_IMPACT=NONE。本轮候选2组（C、D），高复杂目标未达；正式准入0。
