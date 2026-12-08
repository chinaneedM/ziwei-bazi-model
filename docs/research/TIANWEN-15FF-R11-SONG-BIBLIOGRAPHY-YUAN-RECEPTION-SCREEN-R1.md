# 15FF-R11｜宋代星占书目、唐宋星命研究及元代命论候选筛查（2026-12-08）

基线 7c023410197b0c99ca80444011d35a731309ec97 / tree 133300b5564b04cee0a010466336cc0631ce9f0b。exact-HEAD continuity run 48044282424/job147401285535 success；SHARDED bootstrap PASS，逻辑ledger fc36cae8bb12f50d8514c7cd4fff1ba1feb56420（4793895 bytes）；registry 1759/350。末次分页检查280 workflows：279 success、1 in_progress；不宣称全套验收。五P0实际按issue分片核阅，0001/0002原叶访问阻塞、0005授时历立成、0006早夜子、0007绝对计时适配器继续OPEN。未本地重组21片；使用已执行回执及实际绑定。state1.1663.0，222/222、819/581、63 OPEN五P0、core CLOSED。

## 候选与排除
1. 张之《从书目分类及星占书籍收录看宋代文人的星占文化》，[CiNii CRID 1390582551267942144](https://cir.nii.ac.jp/crid/1390582551267942144?lang=en)，[大阪公立大学机构库PDF定位](https://omu.repo.nii.ac.jp/record/2001076/files/2024000461.pdf)。检索索引页19与25分别提及易类星占著作和星占知识跨门类；实际PDF入口无法读取，未核原页，不作全文校读或具体宋代术式裁决。应对照《通志》《文献通考》《宋史》目录原条，区分历史书目分类与实际运算、存书与亡书、单一书名与独立版本。此研究仅为目录学指路候选。
2. [全国哲学社会科学工作办公室2015-07-30中期报告](https://www.nopss.gov.cn/n/2015/0730/c362289-27386320.html)明确介绍宋神秘2014博士论文《继承、改造和融合：文化渗透视野下的唐宋星命术研究》，范围涵盖五星与二十八宿、黄道十二宫、十二命宫、五行、本命；[后续论文参考文献](https://soyj.cbpt.cnki.net/portal/journal/portal/client/paper/cb8db3223b6c46968e2b7fb97e23dcba)确认题名及上海交通大学学位论文信息。只是现代研究目录与摘要，不把报告的跨文化叙述视为紫微十四主星直接源流。此前已登记/研究宋神秘2025宫主度主论文（ee3455be9d91293f66d896f31145a013），不重复。
3. [杨维桢集卷27](https://zh.wikisource.org/wiki/楊維楨集/27)实际阅读《命说赠夫容子》及相邻《数说赠吴钟山》；[四部丛刊卷27](https://zh.wikisource.org/zh-hant/東維子文集_(四部叢刊本)/卷第二十七)受读标题为余説贈夫容子，[CText 426774](https://ctext.org/wiki.pl?chapter=426774&if=en)亦然。标题异文不等于另篇，未目验原叶；前篇只见德命之辨及寿富贵命论，未提供日干、财官或十四星运算规则；后篇明述大一九宫，不能归入紫微斗数或八字。仅接受史候选，不作为技术首证，不扩展太一。宋濂祿命辨已由15CF及后续影像工作覆盖，不重登。
4. 上述关键词在本次可读根登记、当前宽度检查点及史纲的局部筛查不构成全库零命中。与本记录同提交更新现有R2只读全库查询，锚定当前已准入checkpoint及manifest；待真实结果后再分级、消歧。未写新增source shard，未更改六权威输入、图谱、矩阵、风险及运行时。

## 工程观察
前3提交Actions数量21/20/20，本次正式state和ledger变更触发280。抽查12ID、12VX含通用state触发、13LQ含state与分片路径；不推及所有工作流，不删除门禁。首次投影错误输出巨量历史字段而截断，后续已切换有界筛选。尚未完成整体触发治理或验证真实对话容量。

NEXT：先取精确HEAD查询及连续性回执；复用已登记项，只有独立新物件/可复核原条才进入有限准入；未获全文不反复空转，继续早期紫微实际术式及宋元日干操作证据。无新古物、直接传承边或算法变更，TRANSMISSION_IMPACT=NONE，未终验。

## 2026-12-08｜全库查重回执、旧候选复用及限定准入预检
基线 9c76a8b41ea4fa76e9f88c49fb57e44ac5cfecc0 / tree b2f7713135067614d393cee5011c84a59aeff9d2，精确连续性 [48046675778/job147409515544](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48046675778/job/147409515544) success，63风险与26上下文测试完成；全套主CI最后观察仍运行。六逻辑绑定一致，21分片，未自行重组；台账63 OPEN五P0，1759来源/350片，Matrix222/222、graph819/581、core CLOSED。实际全库查询（前一候选提交也有同一请求回执）：
```json
{"query_id":"15ff-r11-song-bibliography-yuan-reception-20261208","checkpoint_id":"TW-CHECKPOINT-15FF-R11-XINGPING-JINSUO-ADMISSION-20261208","request_blob_sha":"be234dda927e91ee341058259caa280b92bff677","registry_manifest_blob_sha":"21aabd2a86a51b57634a9f8675d290080ffce667","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":351,"records":1759,"matching_files":1,"per_term_matching_files":{"426774":0,"2001076":0,"27386320":0,"2024000461":0,"1390582551267942144":0,"从书目分类及星占书籍收录":0,"從書目分類及星占書籍收錄":0,"继承、改造和融合":0,"繼承、改造和融合":0,"文化渗透视野下的唐宋星命术研究":0,"文化滲透視野下的唐宋星命術研究":0,"cb8db3223b6c46968e2b7fb97e23dcba":1,"夫容子":0,"東維子文集":0,"东维子文集":0,"楊維楨":0,"杨维桢":0,"命說贈夫容子":0,"余説贈夫容子":0},"hits":[{"path":"docs/research/TIANWEN-15I-SONG-BREADTH-SECONDARY-SCHOLARSHIP-SOURCE-SHARD-R1.json","blob_sha":"eb40a0d6fc9608b0e0bdd896d18d2f4170e67247","terms":["cb8db3223b6c46968e2b7fb97e23dcba"]}],"truncated":false}
```
唯一命中15I分片：实际读取 EXT-TIANWEN-15I-ZHAOJIANGHONG-2023-XINGPING-ACADEMIC-ABSTRACT，复用赵江红2023论文，不重复登记。
 
**研究范围校正（前向追加）**：张之论文不是首次发现；2026-11-29已有[西天紫微七政专题](./TIANWEN-15FF-R11-SONG-CATALOG-XITIAN-ZIWEI-QIZHENG-R1.md)的候选、DOI和当时的全库查重。此次核对CiNii索引 CRID1390582551267942144：2024-07-31《大阪公立大学東洋史論叢》24期65–95页；既有专题记录机构PDF首页直接见DOI10.24729/0002001076和公开日2024-08-02。出版日、机构公开日分开；本次机构PDF/DOI直开仍失败，不把搜索片段作完整论文或原书正文。当前正式库字面查询无命中，仅拟以现代书目元数据范围收束既有待准入候选。
 
宋神秘2014论文：实读[2015官方项目报告](https://www.nopss.gov.cn/n/2015/0730/c362289-27386320.html) l103、318–319、413，已完成答辩、拟出版、21万字，研究五个主题；2014年度依据赵江红2023文献项，不能由2015报告推定专著实际出版或全文已获。与2025论文复用、不混同。只收官方项目报告这一现代研究摘要。2023项目23FZSB021为另一题目，后期资助不等于2014论文出版；暂不扩展该项目外围。
 
杨维桢：实读[楊維楨集27](https://zh.wikisource.org/wiki/楊維楨集/27) l191–195、[四部叢刊27](https://zh.wikisource.org/zh-hant/東維子文集_(四部叢刊本)/卷第二十七) l452–519、[同系目錄](https://zh.wikisource.org/zh-hant/東維子文集_(四部叢刊本)/目録) l651–669。四部正文作余説、目录作命説；现代整理受读命說，故题名差异已缩小到同系目录/正文，不虚构另一作品，不裁底本原字。正文讲德命，未见具体财官、年日干或安星程序。相邻大一九宫、拆字、神鉴、相术文分开，不作紫微/八字材料。CTEXT426774 l60明确自动OCR；其集题显示清华图书馆藏印提取，非直接原叶，不单独登记为已核受读。CiNii BA63971267 上海1936.12、BA71190500台湾1965.8缩印江南图书馆藏鸣野山房旧钞本，馆目与四部受读底本表述相容；两个馆目未列入当前19词查重，不正式准入，不判两版目标页同字。作品确切成文时点、原件和原字未得。
 
**拟准入4个限定来源**（2现代书目/报告元数据、2同作品不同受读入口，非独立古代物证）。现有只读R11有界预检，正式计数不预增；通过后须验证产物、原子发布和精确HEAD门禁。未修改六权威对象、不新增传承边、不改变算法、不终验。

## 后续主线：宋代书目异文的直接图页控制（不纳入本次4条）
已知22952《通志略》印页94/零基95早在旧专题目验，本轮复核相同页，不计新物证。不同数字载体[SSID-12633546《崇文總目》第3册](https://upload.wikimedia.org/wikipedia/commons/0/06/SSID-12633546_%E5%B4%87%E6%96%87%E7%B8%BD%E7%9B%AE_3.pdf) 实际截图零基25、印页251，直接见书名“西天陰府紫微七政論一卷”，按语“錫鬯按”而非提取层“錫彥按”；按语说《通志略》多經、宋志同且陰府作陰符。未取原PDF字节、原生像素或印次说明，不当北宋原叶。与既有22952印页94“西天陰符紫微七政經論一卷”及《宋史》卷206受读同题相合；为两个书目传载的差异而非两部佚书正文。CADAL04201270拆分标点及經綸异文仍是受读问题；不推断十四星、四化或南印度直传。SSID-12379373 p140与国史经籍志256768 p48截图失败，仅提取，不得代替原叶。新SSID号尚未完成当前全库查重，后续定点查询后判级。既有题名专题已收束，不重复22952或张之论文检索。NEXT：继续独立早期斗数技术与宋元日干实际术式，有合格证据才升级；保留五P0及全部未决。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Song bibliography and Yuan natal reception records (two received texts, two modern metadata/report sources); 1763 sources/351 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse prior Zhang 2024 candidate and Zhao 2023 abstract; no new independent ancient witness, direct lineage, day-stem or Ziwei algorithm authority, predictive validation or final acceptance. Resume early Ziwei and Song-Yuan operational evidence.
