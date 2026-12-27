# 子正起算，何以还要退一日？元明历书的时刻、命日与刻度复核

2026-12-27　历法史校勘候选　基线 `87b7ff1748e2b8e9f29304a55b0283fdfb1060b3`，树 `8e7a5cdf0067ac23cc4eded8d5fc1f8cfd97dc1a`。

《紫微数》晚子时讨论中有三件事容易混淆。历算从哪里开始数时刻，历书把一次天象记在哪天，命书用哪一天的天干来起时。前两问在同一部历法里就有不同处理。

## 一、周相本相邻两法

[《大明大統曆法》卷册影像](https://www.kotenmon.com/cal/arabe/vol6.pdf#page=41)，隆庆三年周相重刊本的身份沿用项目著录。实看本 PDF 第41、42、43页（从零数40、41、42），只作公开影像目读，未新增独立文件哈希。请按下列栏位复查。

|所在|所问|实际读法|
|---|---|---|
|第41页左半末至[42页右半开头](https://www.kotenmon.com/cal/arabe/vol6.pdf#page=42)〈推各定朔弦望日辰法〉|天象归哪天？|定朔由日数命甲子。另起定弦望，依盈缩历日取立成日出分，与小余比较。以日出分为比较主体，在小余之上的一支见“當退一日而命之”。|
|第42页左半至[43页右首](https://www.kotenmon.com/cal/arabe/vol6.pdf#page=43)〈推合朔時刻法〉|日内时刻从哪里起？|定朔小余乘十二，“滿萬為時起子正”。余数到半辰还有子初起命的分支。初、正是时刻标签，不能据后一分支把日界也改为子初。|

[《元史》卷54](https://zh.wikisource.org/wiki/元史/卷054)〈推发敛加时〉及〈求朔弦望定日〉（电子录文 L359、1107），与[《明史》卷35](https://zh.wikisource.org/zh-hant/明史/卷35)〈推定朔望〉及〈推发敛加时〉（L221、226）可互读。两史都以子正计时，弦望条都改从弦望分相对日出分的高低来表述。前者为明修史载元法，后者为清修史载明法。二者、明刊与现代录文须分别记年代。本次补读[13TP](TIANWEN-13TP-YUANSHI-RECEIVED-DUAL-820-STAGE-AND-XING-ORIGINAL-OPERATOR-R1.json)所论加减差紧随的退日条件。

**判别例。** 在同一万分制刻度下设小余1000、日出分2500，只比较两条处理分支。若为定朔，仍按原日命名。若为弦望，则因尚未日出退一日。这不是同日同刻发生两种月相的观测记录。日出前的弦望特例不能推出百姓生日、所有天象或命书一律日出换日。明刊的已上、已下与史志录文均有等值解释问题，严格早于或晚于才用于这里的判断。

据此缩窄[上一轮的缺证描述](TIANWEN-R1-ZIWEISHU-CATALOGUE-DATING-AND-LATE-ZI-EVIDENCE-BOUNDARY-20261227.md)。[11G](../FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-11-BAZI-MING-DATONG-TIME-COORDINATE-G.md)和[12PK](../FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-12-BAZI-MING-DATONG-QISHUO-ZIZHENG-CLOCK-STANDARD-SEMANTICS-PK.md)已有明代子正起算依据。仍缺《紫微数》本身将晚子生日、起时天干、定局及起运连在一起的明文。历算时制的经度基准、地方时问题另存。下文“夜子初”取自现代对照表所录历书标签，不移作周相这两叶的逐字原文。

## 二、56个合朔时刻能检验到哪一位？

[现代对照表](https://ytliu0.github.io/ChineseCalendar/MingCalendar_simp.html)表一收六部历书。网页说明同年另本可能没有合朔时刻。1616年四月条据其说明属《国家图书馆藏明代大统历日汇编》第五册281–282页。下列年月、时刻标签及112个D1、D2印值已逐行与仓内[56行记录](MING-DATONG-D1-56-CONJUNCTION-VALIDATION-R1.json)对照。本次未逐册核读六部古本。D1指迟疾限行度算法，D2指定限度算法。

按该表采用的落地算法，以甲子为第0日，子正为日内0时，夜子初为23时。若半时起点为 a（单位日），初刻起 k=0，则第 k 刻取左闭右开区间：

`[a + k/100, min(a + (k+1)/100, a + 1/24))`。

第四刻只有1/600日，即2.4分钟。1639年四月条印出的 ±0.0008 日总宽2.304分钟。1604年五、六月刻字缺失，仍按整个半时验证。数字换算假设沿用现代比较表，不拿它倒证古刻采用何种中间舍入。

|检查对象|D1|D2|
|---|---|---|
|沿用网页印出的小数范围和点值|56/56|8/56|
|从时刻标签以分数重建区间，印值作精确点|54/56|8/56|
|假设按所印位数就近舍入，取末位半单位上下界|52个完全在内，4个跨界|8个完全在内，48个完全在外|
|另取仓内12OX四种配置独立重算，按重建区间验收|每种56/56，合计224/224|未对D2作四配置重算|

第一行复现[12OW](../FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-12-BAZI-MING-DATONG-DYNAMIC-D1-PRECISION-GENERALIZATION-OW.md)所依小数边界。第三行的舍入仅是假设，1639年四月按四位，其余按三位，包括末尾的零。四个跨界点是1531年五月、1532年九月、1604年正月与1616年四月。仅第二、第四个印值本身落在区间外。

- **1616年四月**，庚子夜子初三刻下界为36+23/24+3/100，即36.988333…日。网页D1印36.988，仓内全精度配置给36.988676…，两者分别在界外、界内。仓内数值不能补作网页未刊尾数。
- **1639年五月**，丁巳夜子初二刻区间为 [53.978333…, 53.988333…)。D1印53.979在内，D2印54.019已经跨到下一日。这个差异大于显示末位的不确定性。

[12OX](../FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-12-BAZI-MING-DATONG-D1-PRECISION-PROFILE-SENSITIVITY-OX.md)原报的最小余量约13.65秒对应印出的小数区间。取精确分数界后，最近的是1616年十一月，余11.7216秒。四种算法精度配置仍全部相容。现有时刻足以区分这两种D公式的表现，不能判定古人用了哪一种中间取舍。

[只读重放](TIANWEN-R1-DATONG-EXACT-KE-WINDOWS-20261227.py)以五个受控输入的摘要校验版本，在仓库根运行 `python3 -B docs/research/TIANWEN-R1-DATONG-EXACT-KE-WINDOWS-20261227.py --rows` 可显示全部分数上下界、印值及各配置结果。

## 三、证据与未决

查重词含 DATONG、SHOUSHI、12OW、12OX、12PK、13TP、弦望、日出分、推合朔時刻法、夜子初、刻界、精度。登记中 EXT-KOTENMON-DAMING-DATONG-1569 与 EXT-KOTENMON-ZHOUXIANG-DAMING-DATONG-VOL6-1569 共指同一卷册网址，依研究范围复用，不增加独立见证。另复用 EXT-WIKISOURCE-YUANSHI-V54-SHOUSHI-FALIAN-ZIZHENG、EXT-WIKISOURCE-MINGSHI-V35-DATONG-TIME、EXT-YTLIU-MING-DATONG-CONJUNCTION-D1-D2。未改变12OW、12OX历史验收口径及原始记录，未关闭 TW-OPEN-0006、0007。
