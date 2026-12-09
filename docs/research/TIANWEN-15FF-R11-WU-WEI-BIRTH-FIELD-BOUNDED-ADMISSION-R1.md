# 15FF-R11｜吴震方馆藏与魏宁出生字段六条限域准入候选（2026-12-10）
基线 4cf2c8e09e6d4937e84765087195bfd886a63391 / dd9ea0b20409af684e08810746d6cf6d0bd5ce79。上一正式准入3836ee320619d3694cb6b455cd281a7f001f6bcf 主CI48343353400/job148443654696实为success，6321 tests/670.022s；WenzhouScope7、FourEraImageControlled12、ImageBoundLoci10全部ok。现HEAD continuity48346934647/job148456497993成功，SHARDED逻辑ledger 30a3c8e6690c8ad72d7d38127b379fa6d3610945/5074191 bytes，registry1835/367、63风险测试、26 R2测试、view7008字节通过。现HEAD 18 runs中17 success，主CI48346934433当时仍运行；中间HEAD主CI48345821533亦未结束。不变更12WB/12WK触发条件、权威对象及正式NEXT。

## 已取得实际完整回执与候选
当前query 15ff-r11-wu-catalog-pre-tang-input-crosscheck-20261210，request 86633d6d7a3719293958c1f394f2791c74aaee07，manifest 094e4de2fa9fbd805689c4ad1acda2deca8fdbc7，实际log PASS，scope ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，368 files/1835 records、24词均0、matching_files=0、hits=[]、truncated=false。前一query 39bc7eedea8f703a5637b4db46a9438c9e4324a1 的唯一命中为卷39 EXT-TIANWEN-15FF-R11-ZHAOYI-GAIYU-SAME-BIRTH，非卷34。同书不同章不增物理见证。原候选与馆藏详情见 TIANWEN-15FF-R11-SHIYAN-EXAM-CROSSCHECK-QING-HISTORIOGRAPHY-AND-CI-TRIGGER-REVIEW-R1.md §6。此次实际重新打开三个CiNii馆目并核检索原文（BB18432221、BB09319341、BB24721427），北史LS0015_837、北齐书卷49、陔餘叢考卷34两种受读。将3馆目+3受读形成六条明确限定候选，不因六条而声称六个古代独立证人。史言、科举、吉士瞻、袁充等留在旧候选队列，未合并此次预检。零字面命中不等于语义穷尽。

## 反证与复审
1. 北齐书卷49校勘记 https://www.donglishuzhai.net/chapter/1701.html l96–115 记钱氏考异认为或删节或由高氏小史补；目录提要 https://zh.wikisource.org/wiki/北齊書 另论全书后出补亡。不可断言卷49必全抄北史；两书共同写生年月不直接计两票，保留各本和补本依赖。实际搜索《通志》SK0801 1lcywpmkr5dtg和《古今图书集成》艺术典629均写年月，暂列后出引文比较候选，未查重，不增本次六条。《冊府元龜》876的受读检索仅明确魏宁善推禄命、武成试之，不补写具体生辰字段。后续可追查不同编纂路径，不能把缺字段作为实际未使用该字段的证明。
2. 赵翼扫描候选 SSID-12340580，PDF文本l170含年月日，但截图零基22与0均失败；北齐书NAJDA-280-0060第4册 PDF实际打开，全文find魏寧/生年月/入墓无匹配，截图零基96/97失败，不能认定藏本无目标文字或原页已核。停止重复失败探针。
3. 紫微主线：实际显示常先南阳堂73/85/86/87幅，73左见安身命月顺/时命逆身顺及闰月后移、87右见寅申同宫和填斜作对，85–86为四局图。仓库15AM第11及13节实际已复核该镜像和相同四幅；本轮发现入口的初步判断被旧证据纠正，归为重复复核，0新图、0新独立古本、0新增机制控制，不把网页图当馆方native，原风险0061不变。主星实现main_stars.py blob704471632b4d91a0c7a54a9c9e313d220ae5cfd7保持。
4. 学术史复核：实际截图雲科漢學學刊22期赵翊吾〈紫微斗數之起源與發展〉印79、81、82（官方PDF https://ghc.yuntech.edu.tw/images/Journal/Journal22.pdf 零基82/84/85），作者区分1550署序、1581书名/现存刻本及1607续道藏星系差异，但也将道佛星名/宫位列为起源元素， footnote3引用百科。此类文献是现代解释，不是原叶。已有史纲、赵2021候选及多项早期佛道研究先复用，不以这次截图判新论文或直接传承。未进行全面学术史检索，不声称原创。
5. CI独立工程观察：已收到前一正式准入主CI全部成功和29个专题测试实际日志，但尚未取得当前检查点主CI终局、完整直接依赖/必需分支检查确认；保留12WB/12WK候选，不删触发，不将该观察算作完成性能优化。

## 预检边界
只读既有R11 sharded preflight case wuweibirthfields，沿用原prepare、风险/连续性/父比较、artifact路径规则；候选六条均physical_glyph_authority=false。预检不等于发布。前一检查点主CI未完成，正式发布必须先核实适用门禁、实际预检artifact及blob树。不变六权威、五P0、63 OPEN、Matrix222/222、graph819/581、core CLOSED。无直接传承、前唐日主、独立原叶或预测裁决，TRANSMISSION_IMPACT=NONE。
本轮实质：六条候选成组准入准备（1）；史书依赖反证（1）；现代紫微学术史原刊页复审（待查重、1候选）；原图和现行实现重复检查不计；CI例行领取不计；12WB/12WK未完成不计。有效3组低于高复杂5–10，纠偏为将重复取源退出计数、把上一轮真实候选转向只读预检而非扩大外围检索。实际有效耗时未知。NEXT先领只读预检、独立复验artifact；其余宋代候选、早期紫微独立原叶、宋元日干实际操作继续，不重复同图同源。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: six bounded records, three Wu Zhenfang union catalogue holdings and three received text loci for Wei Ning and Zhao Yi. 1841 sources/368 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve birth-month versus birth-day citation variation and possible BeiQiShu abridgment/recopy; no independent ancient witness, original glyph, chronology of day-master, direct lineage, prediction or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
