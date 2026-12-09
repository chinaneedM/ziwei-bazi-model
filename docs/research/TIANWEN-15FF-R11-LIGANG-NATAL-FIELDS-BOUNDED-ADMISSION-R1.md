# 天问15FF-R11｜李纲《日者赋》与版本证据范围：四项限定准入预检

2026-12-10。固定基线 eb216a44808de1f8204bdd128dd410962e2efb4a / 938f67f3748ebe47f1b9e7c142a555543733fd76。正式state1.1681.0，1841来源/368分片，Matrix222/222，graph819/581，63 OPEN五P0，core CLOSED。前一正式准入主CI48353258146已success；本基线精确HEAD 18 runs，17 success、主CI48358257116 in_progress；中间410a71c2主CI48356511971亦未终结。continuity48358257183/job148497360183实际成功，SHARDED bootstrap a73c36ed23c2f18624bf7749fc11a2d44a918d05/5090679字节，63风险、26 R2测试。当前未宣告全CI通过。

## 全库查重与语义裁决
实际回收 query 15ff-r11-li-gang-edition-scope-20261210，request d488a75aa6c283d9466779db361797ef4a12ca64、manifest 9feb006964a3744bc06aba05fe1590a6e67f391f，369文件1841记录，三命中文件，未截断。根记录10377命中EXT-NCPSSD-PUBLIC-SEARCH-SURFACE-2026为搜索表面无关数字；13WX命中EXT-TIANWEN-13WX-NLC2008-YUANSHI-01487-TAIZHOU-J54-CATALOG为同一现代名录PDF中01487《元史》条，非01126《梁溪先生文集》，不同目录条目，不增古本；儒藏命中EXT-TIANWEN-15FF-R11-ZHENDEXIU-YEZONGSHAN-PREFACE为真德秀受读，非李纲目标。实际逐条读取三命中记录；不把有限字面查询视为语义穷尽。此前《却扫编》和《赠徐仲远序》核心篇目已存在，排除本批。

## 四项证据
1. https://www.sou-yun.cn/Query.aspx?id=1230404&type=poem1 本轮实际读l19–37、82–106、126–151及193。术士以生时岁月日辰支干推算，李纲以同生异命、异禀同祸福及共同社会遭遇反驳。文学对话不能证明实测预测，也不明确十神、月令、日干中心或时柱算法。1119年十二月是现代编年标注，非已核作者署年。维基四库卷一检索文本相符，不另计。
2. https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/201412/P020141217510201045887.pdf 本轮实际截图零基110（印110），01126宋刻上图藏，存37卷；2+12+9+5+2+1+1+2+3=37，卷153—154，不含卷一。find 01126失败但图像可辨。仅现代官方目录图像证据，不是宋刻目标原叶。
3. https://ruzang.pku.edu.cn/info/1053/2488.htm 本轮实读l57–65：宋残本范围含152—154，列37卷实际38；目标卷一仍不列。清刻底本与宋残本参校是全书范围，不能证明卷一由宋刻校勘。傅增湘称旧写本源宋刻属于所引版本学判断，未取得目标叶。保留与01126差异。
4. https://toaj.stpi.niar.org.tw/index/journal/volume/article/4b1141f9896f3dcd018970cd46f1000b 本轮实际读l4–40，苗润博，汉学研究35卷3期2017年9月105–135；摘要说明研究重新考察宋代初刻补刻、年谱和清刊，并将传统道光刻本修订为咸同间。仅摘要/书目，未直接审查全文论证，不作独立版本裁定。作者机构字段中英文不合，不取其为身份论据。

四项为一个相互关联的史料准入组，非四份独立宋代物理见证。physical_glyph_authority=false；不建立传承边、不改运行规则。原始卷一影像、宋本37/38与152卷差异、编年及实际日干操作仍未证。两条先前公开替身入口未成功，不进入正式候选。下一轮主攻独立早期紫微与宋元日干实际术式，避免继续扩大李纲外围。

## 发布门禁
复用现有只读 bounded-admission preflight，新增固定case ligangfields，锁六权威、候选、本文、实际query，预计仅在预检及独立artifact校验后由正式原子提交登记四条。当前提交不修改六权威及正式NEXT，不是已准入，先复核适用CI与artifact。实质单元：全库语义消歧1、正文及反证分层1、原目录图像及存卷复算1、点校底本与目录差异1、现代论文身份及摘要限定1，共5组，其中4组为限域待验收证据、去重已核，正式新增0；不把触发预检、例行恢复、提交计入。实际有效执行耗时未知。保留63 OPEN、五P0、222/222、819/581、CLOSED；transmission_impact=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Li Gang received-text and edition records; 1845 sources/369 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve Song residual 37/38 and vol152 discrepancy, no vol1 original glyph, independent ancient witness, day-stem algorithm, direct lineage or prediction change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
