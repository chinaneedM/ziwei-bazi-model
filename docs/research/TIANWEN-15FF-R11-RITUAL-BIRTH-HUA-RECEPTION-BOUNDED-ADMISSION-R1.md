# 15FF-R11｜出生与礼仪生日、现代四化重建：六项限域准入候选

固定父HEAD ab502f894399346884bc17af977afcab89d822ef/tree 8331435f2e2b36b98375dc55f19bce8d52433c39，state1.1693.0，1907/378、68 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。父HEAD精确Actions 18/18 success；连续性run48978968047/job150646953220的实际回执：SHARDED bootstrap PASS、逻辑ledger c5ae4f339346b59abebe7ef6d7b0664cf34dc367 / 5271474 bytes、parent 68 preserved、registry 1907/378 PASS、view 6888 bytes PASS。上一轮候选评论：https://github.com/chinaneedM/ziwei-bazi-model/pull/373#issuecomment-7652443749 。本轮直接重新打开六个主页面及识典两个对读入口；不把前次评论或旧聊天的引用标识当作本轮网页取证。当前冻结候选，待只读预检，不改变正式统计。

## 证据与等级
- EXT-TIANWEN-15FF-R11-LUYOU-LAOXUEAN-V1：[陆游《老学庵笔记》卷一生日改期](https://zh.wikisource.org/zh-hant/老學庵筆記/卷一)。本轮实际l225–229定位九月一日；与金史交叉核对，区别出生日期与使节贺期。作者转述边境文书而非原文书；识典SK1878卷一为同作品另一受读，不额外计独立古代作者。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
- EXT-TIANWEN-15FF-R11-JINSHI-V9-BIRTH-RITUAL：[《金史》卷九章宗本纪出生与天寿节](https://www.hanyuguoxue.com/zh-hant/book/jinshi/9)。l27、39等记大定八年七月丙戌冰井出生及即位后九月一日外交贺期；元代编纂史书受读，非金代原始文书。识典LS0022_19另核同一篇，不视作另一独立古本；无出生时刻。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
- EXT-TIANWEN-15FF-R11-HENGGUAN-MATURE-LU：[紫微衡观《成熟化禄的数学重建》](https://ziweihengguan.com/mature-hua-lu.html)。l5–25明确甲壬互换为公设，8/10到10/10；仅条件复现，不证古代编表者。本站四篇同研究脉络，不作独立古代投票。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
- EXT-TIANWEN-15FF-R11-HENGGUAN-QUAN-FIVE-STEPS：[紫微衡观《化权五步生成》](https://ziweihengguan.com/quan-five-steps.html)。l16–52明确L(g−1)骨架7/10，乙壬癸差异；本轮以固定HEAD现行代码独立枚举十种循环偏移，+9为7/10唯一最高，+7/+8各1，其余0；上一轮已复算指定置换10/10。该检验以成熟表为对照，非独立历史推导。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
- EXT-TIANWEN-15FF-R11-HENGGUAN-MATURE-KE：[紫微衡观《成熟化科的生成重建》](https://ziweihengguan.com/mature-hua-ke.html)。l164–243、285–314：G0庚阴科同忌/壬辅科；G1庚同科相忌/壬府科。独立核现行代码另有中州候选三格差异，非此二支的简单等同。文章的历史组合缺口未裁，不能以结构整齐度选定唯一运行表。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
- EXT-TIANWEN-15FF-R11-HENGGUAN-MATURE-JI：[紫微衡观《成熟化忌的生成重建》](https://ziweihengguan.com/mature-hua-ji.html)。l5–16明示前1581食合之印转入独立印星例的具体指令待证；现代作者的封板及唯一性主张仅登记其公开论证，不独立验证全部模型或源页。上一轮只核成熟输出列10/10，非独立完整复算。 等级：RECEIVED_TEXT_VERIFIED（现代网页指实际读到作者公开陈述，非古籍原文等级）。
对读：[识典老学庵笔记SK1878](https://www.shidianguji.com/zh/book/SK1878/chapter/1jurpn51vvod7)、[识典金史LS0022_19](https://www.shidianguji.com/zh/book/LS0022/chapter/LS0022_19)，不单独登记这两个入口。复用洪皓与来集之既有条目。陆游对改期理由的叙述与本纪日期互补，不能假定两作品史料链完全独立。无原叶图像和具体历史时刻；不转换绝对历日或排完整命盘。

## 新增独立机械负控
实际读取固定父HEAD src/fortune_training/ziwei_chart/transformations.py、four_transformation_historical_candidates.py，按十干顺序解析三表。对S08禄列与权列，Q_k(g)=L((g+k) mod 10)，k=0..9得吻合数[0,0,0,0,0,0,0,1,1,7]。+9唯一最高但仍非全表；其差仅乙壬癸。禄/权星池各十星，权以紫微替廉贞。上一轮显式局部置换使输出一致10/10；成熟表参与模型比较，不能将此回归拟合误作古代算法的独立预测。

以S08为对照，《全书》收本候选四列命中[10,10,8,9]，差庚科太阴→天同、庚忌天同→天相、壬科左辅→天府；中州候选[10,10,7,10]，差戊科右弼→太阳、庚科太阴→天府、壬科左辅→天府。三表均禄权相同，科忌差异不是可以任意组合的独立单格；whole_table_only保留。不是对所有历史四化表的穷尽性断言。

## 去重与发布边界
当前实际query 15ff-r11-ritual-birth-date-and-hua-lu-reception-20261212，24词、379文件、1907记录；仅生朝一词命中既有来集之/洪皓分片，未截断。四篇现代文章同站同研究链，分篇仅表示不同证据对象；查询为字面，不能证明所有异名无重复。六条候选非六个独立古代见证，不提升古字权威、直接传承、预测验证或运行规则。NEXT收束礼仪日期专题，回到独立早期紫微与宋元实际日干术式；保留五P0与68未决。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: six bounded Lu You, Jinshi and modern transformation reconstruction text records; 1913 sources/379 shards, 68 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve date-type distinction, received text dependency, modern conditional model and three whole-table candidates; no new independent ancient physical witness, original glyph, direct lineage, predictive validation or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
