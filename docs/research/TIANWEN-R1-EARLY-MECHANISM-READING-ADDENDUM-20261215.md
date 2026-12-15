# 天问｜早期术式与参照机制证据回接（第十一次候选增订）

固定父HEAD `83bf29ee55a3b017a19254bef60eda41eec3ec9d`，tree `e00f97a056364e5674a7043f81440732f2cbdbc1`。本稿只供两份独立阅读稿后续插入，不是新的权威数据库。2026-12-15，本轮最后核对13/14 Actions成功，主CI run49566491327 的 Full unittest 仍运行，后续smoke待执行，故未推进目标分支。连续性run49566491330/job152620037198实际日志证实SHARDED bootstrap PASS、逻辑台账5707902字节、blob `3c89c03578a3ed38e2b004f0a58f225fed9937a7`、父69事项保留、2023来源/403片、R2 PASS。五非ledger绑定及未改变的storage、parts、view身份已复核；完整恢复门仍有主CI未完成。复用上一轮不变的协议及待办，不新增来源、不关闭风险、不改图谱或软件。

## A. 紫微斗数独立稿：建议插入第三节「起星所依参照不同」之后

### A1 五行局表的异文应按具体位置、具体物件分别校勘

现有星格电子表的木三寅宫漏初五、重初九，金四亥宫缺三十；南阳堂明刊替身的木三辰宫则出现十二与巳宫十二重复，其寅、亥两处与复算表相符。两类问题并非同一组异文。已有受读记录 `EXT-TIANWEN-15FF-R11-XINGGE-BUREAU-RECEIVED`（l57–304等）注明现代编辑自述校勘，不能据此认定本项目首先发现或底本即南阳堂；`EXT-TIANWEN-15FF-R11-CHENSHU-3244-RECEIVED`（l4–13）仅提供标称南阳堂七卷的五局歌、紫府对位文字，不展示全日序图。现代复算只给候选读法，不代替原刻字形，也不能将南阳堂木三辰、巳重十二的TW-OPEN-0061结案。1581《捷览》目标叶仍未得到直接原页支持。

来源：[15AM 专题末节](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15AM-JIELAN-FIVE-BUREAU-BIRTHDAY-VS-XUDAOZANG-YEAR-BRANCH-ZIWEI-R1.md)。受读分片 `5722099a6b8edd43221b0cb69f325f38e856adff`。

### A2 历史术式的年代陈述

正文现有《玄藪》生时纳音起局、南阳堂命宫参照、道藏生年支起紫微三种输入结构，应各自明确：输入坐标、取局方式、星曜输出、可复算例、证据载体。规则中的同名星曜不能直接证明三个系统的发生顺序；已知单个反例只反驳机械等同，不排除复杂传承。本项为原正文比较的编辑界限，不作为新来源或独立原始证据。

## B. 四柱八字独立稿：建议插入第二节「主、本的词义与运算锚点必须分层」之后

### B1 年日主本措辞与实际取用的反例

《三命通会》受读 l6 作年本日主；《五行精纪》卷十 l59–75 作年主日本，既有报告归一化还家、持印列表后条件相符。两者分别为 `EXT-TIANWEN-15FF-R11-SANMING-BENZHU-RECEIVED`、`EXT-TIANWEN-15FF-R11-JINGJI-ZHUBEN-RECEIVED`。词序相反不必然指向不同运算；仍保留巳亥、辛癸酉及缺日、主本/主木等传录疑点，不定直抄与阎氏作者年代。

### B2 天厨禄、真官、正印不可统一成日主十神

《三车一览》卷五 l7–13 两则天厨禄例，在旧报告所列候选中年干参照两合、日干参照两不合（`EXT-TIANWEN-15FF-R11-SANCHE-FOOD-LU-RECEIVED`）；卷二 l9、29–30的正印采用五行纳音墓库语境（`EXT-TIANWEN-15FF-R11-SANCHE-ZHENGYIN-RECEIVED`）。《五行精纪》真官段 l4788明确干支而非纳音（`EXT-TIANWEN-15FF-R11-JINGJI-ZHENGUAN-RECEIVED`）。三段分别描述具体参照，不能推广为全书统一机制；阎东/冬署名与原字继续待核。两例的实际人物生辰及论命效验未证。

来源：[三车、精纪与通会六项受读报告](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-SANCHE-JINGJI-REFERENCE-BOUNDED-ADMISSION-R1.md)，分片 `a358a8d367b806adef5d79c921350d4e241ded2f`。

### B3 日干起时的可复算范围

《五行精纪》卷32两种受读（`EXT-TIANWEN-15FF-R11-JINGJI-06857-V32-REFERENCE`、`EXT-TIANWEN-15FF-R11-JINGJI-2621-V32-REFERENCE`）支持遁月从年、遁时从日及纳音多层关系的并存，卷32、33不是两件新物件。日时表具体条目仍需校验：卷10 `EXT-TIANWEN-15FF-R11-JINGJI-06857-V10-DAYHOUR-TABLES`、卷11 `EXT-TIANWEN-15FF-R11-JINGJI-06857-V11-DAYHOUR-TABLE`。

本轮实际按天干从甲为0、地支从子为0的现行五鼠遁公式 `(日干序号 % 5 × 2 + 时支序号) % 10`，复算七组旧报告样例，得4合、3不合：

| 原传文样例（前两字日柱，后两字时柱） | 现行公式时柱 | 比较 |
|---|---|---|
| 甲戌辛卯 | 丁卯 | 不合 |
| 丙申戊午 | 甲午 | 不合 |
| 丙申戊子 | 戊子 | 合 |
| 丁卯丙午 | 丙午 | 合 |
| 丙寅辛卯 | 辛卯 | 合 |
| 丁未壬寅 | 壬寅 | 合 |
| 丁酉癸酉 | 己酉 | 不合 |

此为既有异文的有限独立复算，不是新发现七例，不是全表正确率；不能由不合判定何层讹误，也不能仅改时干而忽视时支。日干可以决定时干而不成为全部论命规则的唯一参照。

来源：[道藏、精纪五项报告](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-DAOZANG-JINGJI-DAY-STEM-BOUNDED-ADMISSION-R1.md)，分片 `61de7819f8ed87c61037fbab32b0a085313dab50`。

## C. 四柱独立稿：建议插入明代取格段落

### C1 《渊海子平》六事、五组关系、六格不混同

国图149610、411999032112五卷本馆目与渲染影像p3–4记录崇祯七年重梓字样，未绑定原PDF字节及原图hash（`EXT-TIANWEN-15FF-R11-NLC149610-1634-CATALOG`）；合并引l6–8叙述生日主分作六事及唐锦池合并二书（`EXT-TIANWEN-15FF-R11-NLC149610-PREFACE`）。卷1 l552–577及654–686的日干五组关系与其他柱位参照（`EXT-TIANWEN-15FF-R11-NLC149610-V1-DAY-MASTER`），卷3 l175–180的六格与十/十八格、西山/西川异文（`EXT-TIANWEN-15FF-R11-NLC149610-V3-BAOFA`）属于不同分类维度。不得把序中六事翻译为后段六格，或以明代序引确证宋代作者与术式年代。

### C2 辅助计算与日主取用的分别存在

六卷受读SDZJ0626卷1 l65–83并存胎元及两类小运（`EXT-TIANWEN-15FF-R11-SDZJ0626-V1-AUXILIARY`）；卷2 l83–107的详解定真论以日干为锚，批评仅用年命，但仍保留年柱等参照，胎元小运纳音句读未决（`EXT-TIANWEN-15FF-R11-SDZJ0626-V2-DINGZHEN`）；卷4 l65–73实/宝法平行及神趣八法的另序（`EXT-TIANWEN-15FF-R11-SDZJ0626-V4-SHIFA`）不能与五卷本强作同源同次序。计算辅助项的存在和实际取用必要性分别研究。无独立新古本计数。

来源：[渊海子平七项报告](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-YUANHAI-DAY-MASTER-BOUNDED-ADMISSION-R1.md)，分片 `ddc2cdfc9b4f7be4ec9ddc10801a2b839834b40d`。

## D. 续接说明

四片登记内容与manifest的SHA在固定父HEAD核对一致。本轮实质产出按A1、B1、B2、B3、C1、C2六组候选证据回接统计，A2仅编辑导航不计单元。未新读古籍原图、未做新来源全库查重，未新增权威记录。父提交全部必要CI通过后，重新检查分支是否变化，将本稿按锚点增补两份独立史稿并在现有综合审计追加回执，不能覆盖别的修改。第一阶段未终验，继续查15FF-R/R11关键主张遗漏索引及未覆盖宏观时段，不在日序或日时异文无限扩张。
