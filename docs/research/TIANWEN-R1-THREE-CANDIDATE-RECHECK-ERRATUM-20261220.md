# 天问 R1｜三项候选证据复核、前向勘误及合批查重
2026-12-20。父HEAD 56eab7699011d478688f33237bfc68394cbd14b6 / tree 36ee0cdca7294edc9f84edda872894b927d4f64f。精确Actions 13 success、clean-training-system 50618330943 in_progress；continuity 50618330927 success。五非ledger绑定相符，storage/view/分片目录身份未变；未声称完整新HEAD台账重建。state1.1722.0、2035来源、69 OPEN五P0、222/222、819/581、完整NEXT、core CLOSED不动。只做候选质量纠正和既有CI查询，不是正式准入。

## 1. 宋濂电子传文前向勘误
对应 TIANWEN-R1-SONGLIAN-TWELVE-THIRTEEN-HOUR-READING-CANDIDATE-20261220.md。实际重读 https://www.shidianguji.com/zh/book/HY0670/chapter/1mhrij9nu5qn7 l67–77：l68十三時、518400；l76十三子及厚薄短長语句重出，确实存在。l70吕才反例及l71十一曜批评亦完整出现。故撤回此前“缺吕才反例及随后的星躔论证等长段”的判断；仅撤回缺文这一论据，保留两个数词异文及内部算术约束。原因可能为此前提取/核读范围不足，不能据此指称底本漏页。l71网页图字链接实际显示单字而非原叶。原叶及哈佛物理本身份仍未证，不裁定古本字形。旧文保留供审计。

## 2. 《稗贩》电子缺字的定位
对应 TIANWEN-R1-BAIFAN-XU-JUYI-WUDANG-ATTRIBUTION-CONTROL-20261220.md。实际重读 https://www.shidianguji.com/zh/book/CADAL02031940/chapter/1l6x3mixxfrxg l54–57；晋华阴令、武当沙郎洞及三篇书名语境成立。l56网页在喜与篇之间嵌入单字图片（实际点击链接8，见清楚“忌”字）；这是网站数字字形替身，不是扫描原叶。因而在网页受读层可确认《喜忌篇》，避免纯文本抽取遗漏；不得升级原刻校勘等级。l57还引用韩愈墓志与林开五命，属于清人自己的论证，不等于独立宋元新证据。

## 3. 《演禽斗数三世相书》断代意见复核
对应 TIANWEN-R1-YANQIN-SANSHIXIANG-SONG-MING-DATING-COUNTERWITNESS-20261220.md。实际重读 https://ci.nii.ac.jp/ncid/BD0707728X?l=en l108–163，确认1933?、内野藏本影印、首叶及卷末缺，书名依解说。史晓雷2015《中國科技史雜誌》36(1):72–81公开论文转载的摘要及正文（https://www.academia.edu/12008419/ ）确认通过服饰、语言、器物史提出明刻反证。两项均与旧候选一致，复核不重复计新来源或新发现。旧宋刊标签与现代断代主张均保留，不定物理本最终年代，不等同十四主星。

## 4. 现有检查点合批查询
同一原子提交替换 docs/PROJECT-REGISTRY-QUERY-R2.json；24词、limit20，沿用当前checkpoint、manifest及现有连续性CI，不新增workflow或来源。查询待实际回执；若截断须进一步分批，不以排队当通过或零命中。此轮有1组实质纠错（宋濂段落存在），1组数字字形核读（稗贩忌字），演禽复核不另计。正式准入0、原叶0、图谱边0、运行时0。当前无独立早期紫微/宋元日干新证据，三候选暂不扩大，先领取查重并消歧。TRANSMISSION_IMPACT=NONE。

## 5. 精确全库查询回执与命中消歧（2026-12-20）
HEAD 6f1f0f994f93193436123b88826fdf9ba21c3a7d / tree 941f04919d1c3d5ed6f60d5bfbd6c99327c22646；continuity run50618679251/job156191121984 success。实际日志 query_id=15ff-r11-three-candidate-recheck-20261220，checkpoint=TW-CHECKPOINT-15FF-R11-YALE-FUJIWARAKYO-LINGBAO-ADMISSION-20261220，request=3da1166b64c853862f14a052700efe20741503cb，manifest=b52aec96c319292ddc6046c6db03bba07fa3dea9。scope ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，PASS，408文件/2035记录，24词，matching_files=1，truncated=false。仅繁简“演禽斗數三世相/演禽斗数三世相”各命中1文件，余22词各0。
实际读取命中分片 TIANWEN-15BH-KOREA-DANGSAJU-BOOKS-ACADEMIC-COMPARATORS-SOURCE-SHARD-R1.json，blob b134ac86b1bfc16dd813b3cdd2910d581b58c21b，6来源。其中 EXT-TIANWEN-15BH-KIM-SHIDUCK-2011-DANGSAJU-CHINA-JAPAN-COMPARATIVE-ABSTRACT、EXT-TIANWEN-15BH-CHINA-SHIDIAN-SANSHIXIANG-JIAJING1540-RECEIVED 已分别记录2011唐四柱图像比较与1540序电子传文，必须复用，不再登记。1933影印及2015科技史断代反证是不同待核文献对象；不能因此推定各1933馆藏为独立古本。其余两组字面未命中，不等于历史首次、无任何同义来源或准入合格。
本轮独立再次公开核读 HY0670 章 l68十三時及518400；CADAL02031940章 l54晋华阴令、徐居易；CiNii BD0707728X 可访问，2015史晓雷论文搜索摘要可得，正文find未获，未重新取得全文或原叶，不把摘要作完整断代论证。所有原始候选证据等级不变。
当前父CI {"success":12,"in_progress":1,"failure":1}；13HB run50618679261/job156191122434 实际再次在原图下载步骤出现URLError timeout（退出码1），非已经发现哈希或像素不符；不重试同一请求、不更改硬门。五非ledger绑定、storage、分片目录与前轮相符，69 OPEN五P0不变；未声称完整恢复或全部验收。三组候选已完成字面查重和唯一命中身份消歧，但仍未完成全部语义查重、独立原叶与正式准入。保存回执后不重复建查询，不重复计算前轮成果；本轮实质为积压候选查重验收及去重处置，新增来源0、图谱边0、原叶0、运行时0。待精确门禁通过及可得新证据后再分级处理，下一步回到独立紫微与宋元日干实际术式，不增加同类外围候选。TRANSMISSION_IMPACT=NONE。
