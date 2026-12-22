# 天问 R1｜12月22日全库字面查询回执与飞廉候选前向查重纠偏
基线 89199dd85baa12b6e1dbcc53155172337198b4c0 / tree 7f0b9199e8fbbce407920a1d1dc5ec4526cff9c7。精确主连续性 run50983818783/job157397964547 success。主完整50983818780启动时仍运行；五鬼暗禄、袁树珊候选各自CI通过，范围数仍运行；不提前归档。未完成全六权威本轮逐项恢复，不作正式准入。
## 1. 实际领取的查询回执
```json
{"query_id":"15ff-r11-dec22-cross-art-pattern-time-candidate-overlap","checkpoint_id":"TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220","request_blob_sha":"617785b9e222ae04c66e778834bf17d7567813d7","registry_manifest_blob_sha":"cd019f1247841ab7867f98e9eba302dd13787bfe","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":409,"records":2040,"matching_files":3,"per_term_matching_files":{"三台八座":0,"三臺八座":0,"勇將":0,"勇将":0,"月煞":0,"飛廉":0,"飞廉":1,"截路空亡":0,"截路":0,"CNTS-00047981911":2,"1kutiho2qv2fn":0,"1lvorfh9qyih2":0,"1mjq1695jytde":0,"專食合祿":0,"专食合禄":0,"財官雙美":0,"财官双美":0,"三餘贅筆":0,"三余赘笔":0,"餘冬序錄":0,"余冬序录":0,"1m8kldtecdl3d":0,"1lbezbxo5h3cj":0,"1lcp5jd43okd7":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["飞廉"]},{"path":"docs/research/TIANWEN-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-SOURCE-SHARD-R1.json","blob_sha":"6813fc953f48ac645004945cae149a8e6f5d80e7","terms":["CNTS-00047981911"]},{"path":"docs/research/TIANWEN-15FF-R11-JOSEON-CURRICULUM-CATALOG-SOURCE-SHARD-R1.json","blob_sha":"ba64071b629ddb2a00e854c211cb95a2350fdf52","terms":["CNTS-00047981911"]}],"truncated":false}
```
核对query id、checkpoint、request blob、manifest、PASS、409文件2040记录及未截断。该范围是正式登记来源字面查询，未覆盖全部历史报告正文、未正式准入的候选和语义变体，不将零命中解释为史料不存在。
## 2. 三个命中文件实读
- root registry blob ea2ab50479450c39ce3fc7a00ea91cd713bf4a60，实际筛出三条含飞廉的来源：EXT-SHIDIAN-LISHIMINGYUAN-FEILIAN（曹震圭《历事明原》公开转录），EXT-CTEXT-XINGLI-KAOYUAN-FEILIAN（1713《星历考原》受读），EXT-WIKISOURCE-XIEJI-BIANFANG-FEILIAN（协纪卷3受读）。三条均登记于Batch 12NY，2026-10-05访问。第三条quality_notes明确已有岁名飞廉/月名大煞及三合生旺墓逆历解释。
- WUXING-JINGJI-KOREAN-HOLDINGS shard blob 6813fc953f48ac645004945cae149a8e6f5d80e7，EXT-TIANWEN-15FF-R11-WUXING-JINGJI-NLK-CNTS-00047981911，KOL000021672，34卷6册，既有书目等级，不按册增加物件。本轮截路卷23的PDF提取层属于同一对象的目标段补证，不是新增古本，失败截图不改变等级。
- JOSEON-CURRICULUM-CATALOG shard blob ba64071b629ddb2a00e854c211cb95a2350fdf52，实际命中 EXT-TIANWEN-15FF-R11-JINGJI-NLK-CNTS-00047968483 的quality_notes：以卷30–33残本与已登记CNTS-00047981911作对照。不是第二条对81911本身的独立登记。这说明命中文件数3不等于命中物件数或来源条数。
## 3. 前向纠偏
实际重读[12NY审计](../FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-12-ZIWEI-STANDALONE-FEILIAN-HISTORICAL-IDENTITY-CLOSURE-NY.md) blob 1662d33034e20f0b98777f4927cf0bf68a79605c，已明确年支十二值、岁/月名称、三合生旺墓机制、广圣历引用链尚未裁定、博士十二神飞廉身份分离。故[勇将月煞候选](TIANWEN-R1-YONGJIANG-YUESHA-FEILIAN-MONTH-TABLE-CANDIDATE-20261222.md)中年飞廉表、岁月命名及其正月建寅的直接重述不得计作新历史发现。其有限候选增量仅保留勇将现代传文、清类书月煞目标书影及六壬异表的四处对宫差异；尚未全库语义查重，不认定首次、直接传承或玄藪原叶。已归档候选原文件保持，本文作前向勘误。
## 4. 结算
旧研究成果不重复计。新增来源0、新独立术式0。本轮一项治理复核，未达到研究批次目标。全部69未决及五P0、正式来源、图谱、NEXT、运行时及core CLOSED不改。保留近期已验候选的后续集中归档条件，不为领取查询重复改变请求或开新workflow。
