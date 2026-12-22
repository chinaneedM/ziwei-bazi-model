# 15CY｜越南胜严寺 TN208 安星手稿与 TN213 命盘：公开图像阶段性核读

2026-11-24。BREADTH_FIRST_PROVISIONAL_INTERRUPTION_CHECKPOINT；不是完整批次验收。复用15R的已登记同一实物/数字对象，不新增来源或覆盖等级，不修改15R历史快照。此前15R仅定位公开图像入口，现取得可视原页的局部规则证据。抄写年份与2013数字化/移交年份分别记录。

## 1. 对象与可回放的页图

TN208/TNVNPF-110（馆目57页），既有来源 EXT-TIANWEN-15R-VNPF-TN208-ANXINGZIWEI-57P；TN213/TNVNPF-115（馆目90页、公开查看器61页，仍不一致），既有来源 EXT-TIANWEN-15R-VNPF-TN213-CHARTS-90V61。来源分片 docs/research/TIANWEN-15R-VIETNAM-THANGNGHIEM-TN208-TN213-SOURCE-SHARD-R1.json，blob e66e51d6de0d226462b3e40eed0f4bf75c5fb519。

以下链接为提供方JPEG，本轮在线渲染直接目视，未下载图像字节、未获原生分辨率哈希；因此仅为有页界的正例核读，不宣称完整逐字校勘、认证原字终裁或升级原登记等级。页4访问失败，不能据此推断缺页。

| 对象/查看器页 | JPEG | 局部可辨内容及界限 |
|---|---|---|
| TN208 p3 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-003.jpg) | 紫微斗數题头、安陰陽命法；甲丙戊庚壬为阳命、乙丁己辛癸为阴命；下接干支纳音内容。旁注未完整释读。 |
| TN208 p5 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-005.jpg) | 干支纳音续表；未完成60组逐项校勘。 |
| TN208 p6 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-006.jpg) | 安身命法：从寅起正月顺至本生月，以该月起子时逆至生时安命、顺至生时安身；安十二宮例不拘男女俱逆。十二宫次序可辨为命、兄弟、妻妾、子息、財帛、疾厄、遷移、奴仆、官祿、田宅、福、父母。第十一宫简写福，不强改原文。 |
| TN208 p7 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-007.jpg) | 定局例，甲己年丙起寅、乙庚戊、丙辛庚、丁壬壬、戊癸甲的对应线索；以宫干支纳音定五行局。细小夹注未逐字校。 |
| TN208 p8 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-008.jpg) | 定局例续、五行納音、安紫微天府法题头。纳音字形及口诀余文未全部核校。 |
| TN208 p9 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-009.jpg) | 紫對府、紫府相对宫位图及定紫微五局图线索；可辨火六局、金四局、土五局、木三局、水二局，未完整抽取每个生日位置。 |
| TN208 p10 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-010.jpg) | 金四局、木三局两幅格图及日数栏。所有数字和方向待逐格复核。 |
| TN213 p45 | [原图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-115/jpeg/tnvnpf-115-045.jpg) | 实际十二宫方格命盘、可见星曜与金四局字样；未转录个人姓名或完整生辰。未重放该人的全盘，不推定使用TN208。 |

## 2. 有限的机械重放（非产品测试）

以子=0、寅=2，月序m从1起、时支序h从子0起，p6的候选读法为 a=(2+m-1) mod12，命=(a-h) mod12，身=(a+h) mod12，命宫起逆布十二宫。三个独立虚构输入重放：
- 正月子时：命寅、身寅；
- 二月卯时：命子、身午；
- 十二月亥时：命寅、身子。

该重放只说明该段文字的操作方向和整数索引可执行，不代表整本安星法一致，不证明产品运行时全路径或历法规则，未据此调整算法、Matrix或任何候选盘。

## 3. 证据限界与下一步

根登记647条及218分片的路径/blob对应已核；全分片内容遍历尝试触发工具调用上限，未取得完整扫描结果。已读取与越南相关的九个命名分片，确认本轮两个物件早在15R登记；不声明全局查重完成或不存在其他同源记录。无新来源准入，无原始字节SHA，无版次/师承确认。待完成其余分片针对对象号与题名的检查；优先复核TN208 p4和后续生日安紫微格图、TN213第45页匿名结构及90/61页数边界；再据强证据决定是否正式补充历史纲要和覆盖图。

transmission_impact: 既有TN208手稿和TN213命盘证据在本检查点具有局部可读文字/实际图式，未升级机器图节点、未增任何传承边。拒绝2013=手稿成书年、同一藏书群=同一底本/老师、公式相合=直接承袭的推断。

Matrix222/222、来源1236=647+589（218分片）、图谱462/374、16个风险含五P0均保持；G893最终0/6；确定性核心CLOSED；本检查点非完成批次。


## 2026-12-22｜TN208阶段性全册索引、图幅覆盖与待校边界
基线 e071a86c178c8ce4c04923521859d2a9f03136f0 / tree 6a1ae2df14f86017d763e8a807450925bff28fb7（8813项未截断）。精确主连续性50999086119成功，完整50999085895仍运行；文武星案样页50996893088、同柱星历50997843540成功，29–34幅50999235960、35–57幅51000487452仍运行，不提前归档、不改其tip。读R1启动、R2执行门、广度路线、恢复视图及五P0，未完成全六权威逐项恢复及全历史语义查重。回归整体索引，停止单一抄本无限延伸。
### 1. 图幅覆盖（依据既有实际目验记录，不是本轮重看56幅）
TN208/TNVNPF-110，登记EXT-TIANWEN-15R-VNPF-TN208-ANXINGZIWEI-57P。实际核对主树12篇TN208/TN213及TNVNPF110相关报告的页图范围，以及两个待验候选的精确blob。按明确报告见图范围去重：1–3、5–57，56/57=98.2456%。第4幅旧15CY已经记录访问失败，本轮实际再次尝试馆方无斜线/有斜线导航及JPEG（https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-004.jpg），均不可访问。访问失败不等于缺页。14–15幅在12月18日14–17幅报告中已见，12月19日相同图幅的进一步释读不算新增见图幅。上述数字是包含在途候选记录的历史图像覆盖，不是正式准入、逐字校勘覆盖或本轮独立取得图像。2013仅成像年，原物件抄年、纸叶、作者、传承未定。
### 2. 分术式内容索引（不另建数据库）
|图幅|内容|既有证据入口|
|---|---|---|
|1–3|物件题签、阴阳命法；第2幅细文未全录|[TIANWEN-15R-VIETNAM-THANGNGHIEM-TN208-TN213-MANUAL-CHART-COPY-AND-PAGEBOUNDARY-R1](TIANWEN-15R-VIETNAM-THANGNGHIEM-TN208-TN213-MANUAL-CHART-COPY-AND-PAGEBOUNDARY-R1.md)；[TIANWEN-15S-VIETNAM-TN208-TN213-PUBLIC-FOLIO-YINYANG-COPY-MEDIUM-REVIEW-R1](TIANWEN-15S-VIETNAM-TN208-TN213-PUBLIC-FOLIO-YINYANG-COPY-MEDIUM-REVIEW-R1.md)|
|4|未取得图像|本篇旧§1及本次补证|
|5–9|纳音、身命、五虎遁、定局、紫府位置|[TIANWEN-R1-TNVNPF110-ZIWEI-NATIVE-FOLIO-CANDIDATE-20261218](TIANWEN-R1-TNVNPF110-ZIWEI-NATIVE-FOLIO-CANDIDATE-20261218.md)|
|10–13|五局生日图、阴阳命图、南北星诀|[TIANWEN-R1-TNVNPF110-FIVE-BUREAU-TABLE-CANDIDATE-20261218](TIANWEN-R1-TNVNPF110-FIVE-BUREAU-TABLE-CANDIDATE-20261218.md)；[TIANWEN-15CY-VIETNAM-TN208-TN213-BOUNDED-RULE-CHART-REPLAY-R1](TIANWEN-15CY-VIETNAM-TN208-TN213-BOUNDED-RULE-CHART-REPLAY-R1.md)|
|14–17|辅曜、龙凤、红鸾天喜、桃花、长生|[TIANWEN-R1-20261218-TNVNPF110-AUXILIARY-STARS-FOLIOS14-17-CANDIDATE](TIANWEN-R1-20261218-TNVNPF110-AUXILIARY-STARS-FOLIOS14-17-CANDIDATE.md)；[TIANWEN-R1-TNVNPF110-AUXILIARY-STAR-FOLIOS14-15-CANDIDATE-20261219](TIANWEN-R1-TNVNPF110-AUXILIARY-STAR-FOLIOS14-15-CANDIDATE-20261219.md)|
|18–23|辅曜、旬空、太岁环神名|[TIANWEN-R1-TNVNPF110-FOLIOS18-23-STAR-RULES-AND-RING-TERMINOLOGY-20261219](TIANWEN-R1-TNVNPF110-FOLIOS18-23-STAR-RULES-AND-RING-TERMINOLOGY-20261219.md)|
|24–25|天贵逆数、辅曜、天官天福天刑|[TIANWEN-R1-TNVNPF110-FOLIOS24-25-TIANGUI-DIRECTION-CONTROLS-20261219](TIANWEN-R1-TNVNPF110-FOLIOS24-25-TIANGUI-DIRECTION-CONTROLS-20261219.md)；[TIANWEN-R1-TNVNPF110-TIANGUAN-TIANFU-TIANXING-GLYPH-AND-QUANJI-CONTROL-20261219](TIANWEN-R1-TNVNPF110-TIANGUAN-TIANFU-TIANXING-GLYPH-AND-QUANJI-CONTROL-20261219.md)|
|26–28|地解、罗网、身主|[TIANWEN-R1-TNVNPF110-FOLIOS26-28-DIJIE-SHENZHU-CONTROL-20261221](TIANWEN-R1-TNVNPF110-FOLIOS26-28-DIJIE-SHENZHU-CONTROL-20261221.md)|
|29–34|命主从年支、咸池、杂曜和五行分类|[待验原稿c5c09aeb](https://github.com/chinaneedM/ziwei-bazi-model/blob/c5c09aeb185aa931c2393f008e15189b002d6361/docs/research/TIANWEN-R1-TNVNPF110-FOLIOS29-34-MINGZHU-XIANCHI-REFERENCE-20261222.md)|
|35、46–48|小童限、命理韵文；重复片段与性别顺逆|[待验原稿c574de99](https://github.com/chinaneedM/ziwei-bazi-model/blob/c574de99130aefa5d3c3e406fa59d00fc2e35744/docs/research/TIANWEN-R1-TNVNPF110-FOLIOS35-57-CHILD-LIMIT-BAZHAI-COMPOSITE-BOUNDARY-20261222.md)|
|36–41|供养、诵经等科仪|同c574de99|
|42–45、53–54|三元九宫、男女命卦|同c574de99|
|49–52|八宅八方图与爻变法|同c574de99|
|55–57|十二宫图、安星注记及星属性|同c574de99|
上表仅定位，不能由物理合抄推出术式共同起源。紫微正文保留紫府、命身、辅曜及童限；三元命卦、八宅、科仪各作为共同前史或接受史互链，不直接归入紫微或八字，也不跨写其他项目。
### 3. 证据质量和待校顺序
复核五局已有150日格的实际转录计数：水木金土各30，火29，149可辨格与对照模型全合；火六十五丑为公式预测，不能替代疑墨迹。土五口诀“十居辰上”与图读初十卯的差异保留。前者是图读缺口，后者是跨文本异读，独立处理。既有天贵顺逆、命主年支/命宫支、子午火铃身主、地解/月解/年解、童限年龄及宫名、星曜五行属性等对照不重复计算。后半八宅64格为爻变文字条件模型，非全部八方图64格已逐字核实。禁止把旧149/150、22/144或64格重报为新发现。
收束阶段的复查清单：(a) 第4幅原图；(b) 五局疑墨迹和土十口诀；(c) 天贵与身主复合字及末叶星属性；(d) 35/46/47幅童限原字、端点及绝对地支方向；(e) 八宅原图全注与三元起例分开；(f) 抄年、底本及合抄层次。不将以上6项待办计新成果。未取得新原叶或独立宋元日干证据，0新增正式来源/术式/风险关闭；本轮一项学术综合与覆盖复核，非新数据库。69未决五P0、2040来源408片、222/222、819/581、六权威、NEXT、运行时与core CLOSED保持。后续在出现新原图或可定年独立证据时再回此专题，转独立早期紫微实际术式及宋元日干参照；不以CI代替历史验收。实际产出未达批次目标。
