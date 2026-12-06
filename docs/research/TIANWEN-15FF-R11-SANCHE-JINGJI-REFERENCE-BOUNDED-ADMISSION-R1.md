# 天问15FF-R11｜三车、精纪与通会参照分层六项受读证据准入准备（2026-12-06）

## 基线与证据边界
父HEAD a77f491ac2193d4ce1f3fb9880bf9b28c569c3ff / tree 31b9c8950c871a9b8719e45fdafa1ba22960a080。精确连续性 run47653810175/job146095550414 success，20 runs中19 success，主CI47653810267仍运行（读取时）。state1.1650.0，1728来源/340片，62 OPEN五P0、222/222、819/581、core CLOSED。Chat未独立重建分片台账，预检须在精确checkout重建并检查。此次只做只读预检候选，不称已正式准入。

本轮重新实际打开并读以下六个受读范围：
1. [识典四库系三命通会论年月日時](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6ol1ufqd) l6：年本日主，四还家组及持印、三主三限等，保留巳亥原录和句读未决。
2. [中华典藏五行精纪卷十](https://www.diancangwang.cn/xuanxuewushu/5281cc95f717/26e83c76ab48.html) l59–75：年主日本，阎冬叟书还家持印，与通会列表条件正規化后相符；引书归属不等于直抄或作者年代。
3. [维基五行精纪真官段](https://zh.wikisource.org/zh-hant/五行精紀) l4788：阎東叟书署名，明确干支非纳音参照；东/冬差异保留。六项五行控制不证明所有真官的生成规则。
4. [识典三车序](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lp5m2izb13qe) l9–10：阎东叟与李虚中并举，景定辛酉署序。复用14W的1261序年及BL物件，不认定直接师承。
5. [识典三车卷五](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzybzx3pv) l7–13：天厨禄两例年干候选均合、日干候选均不合，条件仅限该段，不推广全书。
6. [识典三车卷二](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lmbsufmz5wqu) l9、29–30：年主日本、正学堂与词馆、五行正库及刘侍郎例，区别纳音正印与日干十神。原录保留甲戍，不强改古字。
另重新实际读[识典精纪卷十114408](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja469rqk3) l26，辛酉/癸酉、缺日、主本/主木差异保留为待核控制，本批不另准入此入口（现存抄本归属未核）。不准入此前图版、现代版本学整理、其他未重核载体。上述六条均仅为受读篇章的证据作用域；无新增古本物件、原字裁决、确定谱系、预言效验或算法缺陷。

## 历次精确查重回执
同manifest 73b5039f099ae2b1ae1409ea84c578802b4f47d3、checkpoint TW-CHECKPOINT-15FF-R11-YUANHAI-DAY-MASTER-ADMISSION-20261206，341文件1728记录，PASS未截断。
- 通会及还家：run47651283573/job146087682184/request117a083d7ad61b41099980cf169596b152887cd4；仅14W已登记三车物件。通会明刊NCL06589与NLC411999029701见修复后run47651895917/job146089618170/request422b0026cfe211aff1d5f12c524d72e85ee1c38a，根registry既有 EXT-SANMING-NCL-1578-MAIN、EXT-NLC-CHINA-SANMING-TONGHUI-WANLI-JUAN2-BIRTH-TIME-BRIDGE，不重计。
- 精纪卷十：run47652485341/job146091440593/request0b64d7e80f342937528ff1fc2306ea429584aaed；14U及15CG同物件组411999013122已登记，卷十定位与实体待核。
- 真官：run47652937691/job146092830800/requestb30eb80a5e7bbf0d21d9113fc5f1928f2db3b702；14U/14W/15CG三命中，复用。
- 三车序、天厨：run47653334300/job146094078846/request82500f669c01c564b1ea3ad6a64042b40b8cfd33；14W唯一命中。
- 三车正印：run47653810175/job146095550414/request57b5db8f4c8ad365736429a3e32f9025f6c2159f；14W唯一命中。准备器重放此现行查询；此前回执为历史固定证据。字面未命中不等于不存在同义材料。

## NEXT
如预检通过，预期1734来源341片，62 OPEN五P0不变。前期候选的还家四额外项、阎氏东冬、辛癸酉、书目及原叶仍需正式风险交叉核查；不以准入关闭未决。之后转独立早期紫微术式及宋元日干参照，停止反复复算已证的同一表。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: six scoped Sanche, Jingji and Sanming received passages; 1734 sources/341 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Distinguish year/day anchors, Nayin tomb seal and stem-branch officer; no new independent ancient copy, glyph adjudication, direct lineage, algorithm change or prediction validation.
