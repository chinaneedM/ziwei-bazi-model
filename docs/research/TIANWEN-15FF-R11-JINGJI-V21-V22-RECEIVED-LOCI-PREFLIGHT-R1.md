# 15FF-R11｜精纪卷21/22候选收束：同旬可达性、清贵内夹与限域受读准入准备

## 1. 基线及证据边界

固定HEAD `f3f889c01189d4817276e03f2dbeebf72ba45296` / tree `ead19a704f35dcc79bdd86289897e2e5a28544d2`；13/14 Actions成功、主CI未完成，continuity run49333110365/job151807428634成功；六权威绑定6/6，2003来源/396分片，Matrix222/222、graph819/581、69 OPEN五P0、core CLOSED。上轮未保存的540组合及三种冲数补记原V21/V22集成报告，不重计新单元。本轮重新实读 R1/R2，五P0与近期批次路径核对，沿已取完整NEXT。上一收藏史查询已领，保持候选、未正式准入。前两批实际查重回执分别在 V22-SANMING-V6-REFERENCE-AND-ARCH-CONTROLS §11 与 V21-V22-JICHENG-609-NATAL-COORDINATE-CANDIDATE 末节；两旧查询同一manifest，均非本新请求的精确回执。

实际重新打开电子受读：J=[五行精纪](https://zh.wikisource.org/zh-hant/五行精紀) l5753–5764、5811–5826、5927–5950；S=[三命通会四库卷6](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷06) l366–377、428–434；C=[古今图书集成艺术典609](https://www.shidianguji.com/book/GJTS17/chapter/1lpxdj5hu094j) l187–210。JN=[2621卷22](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvv9vetk8) l63–124；JQ=[瞿氏06857卷22](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjag2jo9bm) l14–38。两抄本PDF已登记卷18原影，不能再算新物件；本轮只准备不同目标范围的电子受读记录。旧专题定向文件树与九/十二份报告筛查、已有来源身份及回执见原两批报告，尚未穷尽全部主题语义；候选三条需新全库请求及命中逐项回读。集成明示引通会，不作独立宋元古籍证人。无原叶、原字或完整PDF字节验证。

## 2. 同旬条件的逐级可达性

J l5816直接将年月日時同旬写入引从格定义，S l367、C l188将同旬作为附加强化条件。前后方向按六十甲子序的正负偏移抽象处理，不替换真实年时历日。上轮540有序三柱（年锚60 × 前3 × 后3）同旬324；若只取首例显列的前+2/+3、后-1/-2，则240中144同旬，不能把540当作古法固定表格。

本轮新增三层独立条件复算：
- 六十年柱 × 十二个月支，常规五虎遁生成720个名义年月组合，仅120个同旬。60个年柱中40个完全没有同旬月份；其余20个年柱分别有2、4、6、8、10个同旬月份，各4年柱。每个年干的6个年柱合计12个同旬月。己酉年索引45属于甲午旬，十二个月柱落在索引2..13（跨子丑岁内月序时依寅起公式），无一同旬。故J所举己酉年、癸酉月、戊申日、壬子时之例无法仅通过改变月支来补成四柱同旬。
- 允许年锚前后三位分别作日、时（两种角色交换）得到1080个有序三柱条件；用五鼠遁过滤216个相容日时，136个同时与年同旬，其中仅12个存在同旬年月候选；乘上各自可用月数得到46个名义年月日时组合。46不是实际历史可出生盘数量；未检验日期可达性、节月界、历法坐标、阴阳顺逆、纳音及其他成格条件。不可把此计数当成概率、预言效验或古文原式。
- 将同旬放入硬条件会排除文本自身例子，但将其放在增强条件可保留该例；这是机械可辨别性，不证明历史上必然采用后者，也不证明《精纪》原刻有误。保留J/S/C两种作用域及原叶核查。

实际运行JS的等价最小复现（零基，mod为非负余数）：

```js
const z=Array.from({length:60},(_,i)=>[i%10,i%12]);
const mod=(a,b)=>(a%b+b)%b, xu=i=>Math.floor(mod(i,60)/10);
const M=(s,b)=>mod(2*(s%5)+2+mod(b-2,12),10);
const H=(s,b)=>mod(2*(s%5)+b,10);
const index=(s,b)=>z.findIndex(([u,v])=>u===s&&v===b);
const months=y=>Array.from({length:12},(_,b)=>index(M(z[y][0],b),b)).filter(i=>xu(i)===xu(y));
let hist={},nm=0,n=0,dh=0,sx=0,have=0,four=0;
for(let y=0;y<60;y++){
 const k=months(y).length;hist[k]=(hist[k]||0)+1;nm+=k;
 for(let a=1;a<=3;a++)for(let b=1;b<=3;b++)for(let swap of [false,true]){
  const p=mod(y+a,60),q=mod(y-b,60),d=swap?p:q,t=swap?q:p;n++;
  if(H(z[d][0],z[t][1])!==z[t][0])continue;dh++;
  if(xu(d)!==xu(y)||xu(t)!==xu(y))continue;sx++;
  if(k)have++;four+=k;
 }
}
if(nm!==120||n!==1080||dh!==216||sx!==136||have!==12||four!==46)throw Error("replay");
```

## 3. 清贵入堂的第二种解释路径

S l377在删节歌诀后紧接注称内夹戌、子、寅为官禄财。J l5759–5764完整歌诀含四组，C l210只列前二组仍保留同一命例，后者不见本注。对命例己酉、乙亥、癸丑、乙卯，实际JS核年酉→月亥→日丑→时卯每相邻柱支位正向+2，依次虚夹戌、子、寅，3/3与S注相符。因此后出受读不仅有歌诀覆盖不足，也提供独立的内夹解释路径，不能直接判为完全无从解释的例。若用日干癸起时生成三个虚支，得到壬戌/壬子/甲寅；若用己年起月生成，则甲戌/丙子/丙寅，位置3/3相同但干柱0/3相同。此仅条件算子比较，原注未说明虚夹柱须配何干；不据此建立古代虚夹十神算法或认定原文官禄财均按现代日主解释。虚支与虚干、歌诀与暗合、纳音与十神均需独立保留。

## 4. 候选收束及最小准入范围

旧两批五项+五项分析仍属限域受读及形式复算，不新增古本、预测、权威历史规则或风险终裁。本轮新增三组实质控制：年-月同旬可达性、年-日-时角色交换+同旬、清贵内夹双遁参照。补存上一轮结果、回执与候选整理是辅助不计新单元。新准备三条受读来源：JN卷22、JQ卷22、C卷609的具体范围，使用已知馆藏及作品身份，非三件新增古本；S及J常见受读入口继续复用，不另建来源ID。待当前精确query回执、全专题语义查重后才送现有只读限域准入预检；若重复则剔除。不自动登记、不创建新工作流或写权限。无原叶新取，未达常规15项；当前三项控制虽可复算但未终验。全部六权威、Matrix、graph、69 OPEN五P0、core CLOSED不动。TRANSMISSION_IMPACT=NONE。下一轮优先领取本次查询、有限准入或明确剔除，继续独立早期紫微与宋元日干术式，不继续扩大外围藏书材料。


## 5. 精确查重回执与限域准入预检准备（2026-12-15）

固定HEAD `6d81d83ab7df015828647f479c7e0e7e4b6ef710` / tree `b02993d51e4b8756275c5e77eede0cb2095772a8`，research tree b5d1888497a0ad133646d19583a9ddb7770de0dc。[continuity run49334614246](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/49334614246)/job151812849058 success；13/14 Actions success，主CI查询时运行中。六权威逻辑binding匹配，五P0保持，完整NEXT复读。精确全库查询回执：query 15ff-r11-jingji-v21-v22-received-loci-preflight-20261215，request `ece46c77c76810364f8135fef3ae747c75b20de4`，manifest `6f244940fa6392dc3479f86c5f200cdc7d2b4962`，397文件/2003记录，PASS、14命中文件、未截断。24项逐词结果及所有命中blob固定在 operations 的新case receipt中。三目标章ID及三候选source_id均零字面命中；不以零命中代替语义核查。

实际逐一解析全部14命中文件并核来源：根registry为 EXT-SHIDIAN-GUJIN-TUSHU-JICHENG-V597-SANMING-REUSE-CONTROL（卷597）；GUOLAO-HOLDINGS-AND-CASE-PREFACES为卷585杜案序；均非卷609。15CG两条为2621/06857卷18原影，复用物件，不增加物理古本。ZHENGZHUAN-JINGJI-V3、RETREAT-FOOD-YINGTIAN（卷19/18）、JINGJI-V4-V5、JINGJI-KINSHIP（24/26/28/29/30）、LUOLUZI-JINGJI-SIX-LOCI（卷10）、DAYHOUR-MONTH（卷11）、XUBIJING-BAOWENTANG（卷3）、VOLUME-SUNXINGYAN（卷首题记）、DAOZANG-JINGJI-DAY-STEM（32/10/11）、JINGJI-HORSE（卷16）、WUXING-STRENGTH-UPSTREAM（卷17）均系相同数字书标识的其他目标章节，不覆盖此次卷22范围。回读当前research tree V21/V22、集成609相关报告与覆盖检查点，复用已完成复算及既登物件；不重计旧研究、新古本或独立见证。全库检索系登记来源范围，未声称穷尽一切未登记历史报告。

本轮实际再次打开 [2621卷22](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvv9vetk8) l63–124、[06857卷22](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjag2jo9bm) l14–38及[集成609](https://www.shidianguji.com/book/GJTS17/chapter/1lpxdj5hu094j) l12–33、187–210；后者明确是通会引文，l188同旬为增强条件、l195五位纳音例、l206明确日时歌诀、l210清贵入堂删节。前二者确认拱印、龙虎、云雨及电子受读疑字；不得称古籍原字核定。清贵入堂另一内夹解释继续保留。三条仅 RECEIVED_TEXT_VERIFIED、physical_glyph_authority=false。源分片仍未进入manifest。

本次决定三条不同目标段落送既有只读受限准入预检；仅增加配置case、将现有工作流 current-preflight 的case及artifact名指向该case，不增加权限、不创建写入工作流、不改历史case或核心脚本。不更新六权威，待预检生成可独立检查的候选差量及精确回执后才另行原子发布。预检目标2006来源/397分片、state1.1712.0、manifest1.377.0，均非当前正式状态。此次为既有成果验收事务而非三项新研究，新增古代原页、独立术式发现均0，低于实质工作目标；先完成积压准入闭环，再恢复独立早期安星及宋元日干实证。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three bounded received-text loci in Jingji volume 22 (2621 and 06857) and Jicheng volume 609 Sanming reception; 2006 sources/397 shards upon admission, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse registered physical objects; preserve year/day/hour reference, same-xun scope, fetal-origin and virtual-arch uncertainties; no new original glyph, independent ancient witness, lineage, prediction or runtime change. Resume independent early Ziwei placement and Song-Yuan day-stem operations.
