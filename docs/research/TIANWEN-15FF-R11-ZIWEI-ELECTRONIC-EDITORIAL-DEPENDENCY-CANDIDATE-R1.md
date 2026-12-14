# 15FF-R11 紫微电子文本依赖与编辑校改控制（候选，不准入）

2026-12-14；固定基线 `06371ba468671df833afd021f8f3c3380b9d2999` / tree `867532110c4b14af20f25f555be2d32847e5e482`。研究树 b3f3ea1b9f36eff7332177a990a919a0b04877c9，2874直接条目，未截断。以 WIKISOURCE、QUANSHU、TEXT、DIGITAL、TRANSCRIP、NAYIN、GUIREN、ELECTRONIC、SNDMP、GUOXUE-APP、K105 等筛文件名；未发现这两个现代域名题名直接对应文件，但尚未完成所有史纲、既有技术专题和全部来源分片的语义排重，故只记可能重复的现代对照候选，不宣称发现古代新规则。

## 1. 依赖与可复现文字对照

- [國學紫微斗數全書](https://guoxue.app/zh-TW/library/classics/ziwei/ziwei-quanshu) l33–57：自述所据维基文库三卷，原刊本未明，无独立版本对校；旧版与今版同源，旧注解和后加章目/表格撤回，字符图表不能作原图。90章是现代分段，不等于90古篇。
- [该站校勘记](https://guoxue.app/zh-TW/library/classics/ziwei/ziwei-quanshu/jiaokan) l39–77：自报33处校改，其中卷二安身命例列出甲戊→甲戌、已→己、桑拓→桑柘、免→兔、戍→戌、廉真→廉贞、火玲→火铃等。属于现代文义改订，不是独立原叶投票。未全面重算33条。
- [维基文库卷二](https://zh.wikisource.org/wiki/紫微斗數全書/卷二) l149–155、175–183、278–281、306–314：实际受读核对上述纳音、贵人、驿马、飞天三杀、命身主字样；三组关键区别：甲戊不是合法干支，甲戌是合法配对且对应山头火；已亥不是合法干支，己亥是合法配对；免蛇不是一组明确生肖，兔蛇是卯巳候选。语义修复的合理性与原刊具体字形是不同命题。火玲与廉真亦不得据电子更改反推古本。未取得原刊目标叶或原始影像哈希。
- [紫微研習古籍目录](https://sndmp.com/library) 和 [全书目录](https://sndmp.com/library/quanshu)：搜索索引回显自述维基文库三卷53篇／749段与日本国立公文书馆两册266张影像分列，另有全集105图入口。直接网页读取本轮失败，只有搜索索引元数据，未取官方读图链接，不将它列为实际翻阅原叶。90现代章和53现代篇不是古本卷数或异文差异。两站自述使用同一电子传统，不得计两个独立古本文本证人；具体修订快照依赖仍待查。

## 2. 作用域、反证与后续

以上仅用于区分电子转录、现代编辑、馆方影像与原刻的证据等级。已有纳音、贵人、命身主、三杀和早期紫微规则继续复用，不重复登记。若官方原叶所见与电子校改不同，应保留原字及版本限定；若同一电子修订的转引出现，应去重。尤其 TW-OPEN-0067 的三杀几何分歧不能借现代戍/戌字形校改解决；K105、独立早刻、宋元日干实际术式仍未取得。

## 3. 回执

一项现代电子依赖/编辑范围候选，未完成全部语义排重及新查询，0正式来源、0新独立古代原叶、0新历史机械规则。上一轮徐仲远查询结果领取另见既有候选§6，不重复计数。保持2003来源／396片、69 OPEN／五P0、Matrix222/222、graph819/581、确定性排盘CLOSED；不修改六权威输入、算法、候选盘、传承图或NEXT。主CI基线查询时仍在运行，不能宣告全套通过。本轮恢复时误输出两次过大状态字段（数组被误用 slice，随后改为显式单元素、严格3000码点检查）；不将恢复或提交计作研究成果。常规目标未达，后续优先独立早期紫微安星与宋元日干术式，不扩大现代站点外围。无可靠单轮有效耗时记录。


## 4. 精确全库查询领取及去重（2026-12-14）

HEAD `7b95f9420bf19d2f57eeac2e34c6121b6ddf057c` / tree `2cff665c624368d947f7dfb7c1fa2c3dda222aff`；[continuity run49326843979](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/49326843979) / job151784911720 success。六权威绑定均匹配（ledger为逻辑SHA，通过存储绑定核对）。精确query 15ff-r11-ziwei-electronic-editorial-dependency-20261214，request blob `2b3a68cfe7b5d80b5509d569b1df9e7acf6ae736`，manifest `6f244940fa6392dc3479f86c5f200cdc7d2b4962`，397文件/2003记录，PASS、3命中文件、truncated=false。根“稗編”及 RETREAT-FOOD-YINGTIAN-ATTRIBUTION 分片两词系上一专题已有命中；新 sndmp.com 命中 TIANWEN-13ZZ-WENYUANGE-NANYANGTANG-SOURCE-SHARD-R1.json（ce01df5c3bc6d71b630ae9e85c6ac572e8d4eb82），实际源 EXT-TIANWEN-13ZZ-NANYANGTANG-OPENING-J3-VISUAL，https://sndmp.com/library/quanshu/scan，已记录南阳堂镜像。不得把该影像入口再计物件/古本。guoxue.app、ziwei-quanshu、jiaokan、甲戊乙亥、戊戌已亥、壬癸免蛇、桑拓木、火玲、廉真均0字面；仅允许保持现代编辑依赖候选，不视作语义全查或古本独立。新旧电子修订来源关系及原叶仍未证，0正式来源、0历史规则变更。主CI仍在运行。回执是辅助，不重计上一轮成果，暂收束现代站点外围。
