# 15FF-R11｜目录、文山与日本接受史五候选合批预审（未正式准入）

2026-12-03。基线 161aca1446da5563ca8fb0d629085e6575239eac / tree fcd8260d3ecbea50bff3a70514fbbbf729c1528e。精确 [continuity run47128240311](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47128240311)/job144330483640 实际SHARDED bootstrap PASS，逻辑blob fbfc6c827613ce70a88f64f0835d39449a33f307，4229906 bytes，registry/view/父提交60事项保持 PASS，63+21专项测试通过。提交前20/21 Actions成功，未见失败；未完成项不计通过。保持state1.1625.0、1634/315、222/222、819/581、60 OPEN含5 P0、core CLOSED。

## 1. 近期候选收束与来源角色

复用[十八格专题](TIANWEN-15FF-R11-YUANYUAN-EIGHTEEN-PATTERN-MEMBERSHIP-CONTROL-R1.md) §§5–9、[文山专题](TIANWEN-15BC-WENSHAN-TWO-ZHU-DOUNAN-PREFACES-SOUTHERN-SONG-BAZI-RULE-AND-CRITIQUE-R1.md) §§6–7，不重复写已有原文。此次实际再次打开识典CADAL02091188卷十、NDL正编000000882866（1930、1495p、PID1787678）、续编000000946493（1951、68p、PID2939610）、阿藤031480946（2021.6、355p）；既有书影核读限定为原专题记录，不声称本次重新取得这些PDF。五候选仅2条RECEIVED_TEXT_VERIFIED、3条BIBLIOGRAPHIC_METADATA_ONLY，physical_glyph_authority全部false。固定同一证据文档及候选分片；不写正式manifest，不更新state/ledger/view，不建立图谱边。

- 《百川书志》为古代书目受读，不将三个数字转录另计三条；日本公文书馆扫描提取未获目标原页。
- 静嘉堂正续为两次目录出版，不计两件原命书；目标藏本仍未知。此前术数类仅限正编第43幅、续编第19幅。
- 阿藤现代出版物与JPRO书志同一对象，只记录现代传播；不买书，不证明其底本。
- 文山为后出排印本实际版面证据，不当宋代原刻，不重登15BB四库、四部丛刊传文。两种己巳与期数异读保留。
- 伯克利目录提取冲突、五曜源流古本身份、KU原叶、静嘉堂未定位目标古本、NLK十二变曜原叶、现代教学自述与1997道藏馆目暂不准入本批。既有2018论文及馆藏复用详15P新节。

## 2. 真实既有查重及本轮请求

十八格专题§7的精确query 15FF-R11-yuanyuan-seikado-object-20261203：316文件1634条、4命中文件；§9的baichuan-eighteen-and-japan-reception：19词全零、316/1634；文山专题§7的wenshan-zhengyitang-folio：316/1634、2命中文件，均已实际核读。同一正式manifest 2cb254fccc5b01c3c0f6ec1d06451d4ea5a542cb。上述回执不涵盖1951续编的所有编号和高儒别名；本轮统一24词请求，待实际CI取得新回执并按对象语义逐项消歧，不能提前报已查重或准入。

## 3. 分片写入门禁及NEXT

现有prepare-tianwen-r11-bounded-source-admission.py历史case保持旧五逻辑输出，不修改历史预期blob。当前分片布局唯一权威；实际8503a2aeedcc301586a791f6535b6f3447c6037a曾将锁定五逻辑输出转为8个物理路径变更，证明可复用prepare_ledger_storage_payload。现阶段新case尚未准备，当前checkout原旧路径仅经bootstrap产生未跟踪投影；不得直接用旧preflight覆盖投影后声称通过真实分片父比较。下一步读取实际合批查询，冻结新case及候选，优先用只读权限、隔离Git commit检验logical prepare→storage payload→精确pinned重建、forward-only、registry、R2 view与原门禁；新旧case均保留回放，不授予任意写权限。实际候选树预检及精确CI成功后才非强制lease原子发布。未取得全量新case门禁，本轮不增加正式来源数、不终验。继续独立早期紫微安星与宋元日干机制，不为已登记对象重复检索。

## 4. 合批真实回执与分片只读预检（2026-12-03）

基线 9e8430ae35c823be669a176fa2a2744d6d482d77 / tree 6bb42dba92d5564d6fdfe0aa47d8755775cc00bf；[continuity run47130063199](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47130063199)/job144337005126 实读精确日志，SHARDED bootstrap PASS，逻辑blob fbfc6c827613ce70a88f64f0835d39449a33f307/4229906 bytes，registry/view/父提交60项保留PASS，63+21测试成功；初核20/21 Actions success，主CI仍运行。query 15FF-R11-catalog-wenshan-reception-admission-20261203、request 0c6f2a7f9b3f1d2415e6821181a9376f440bd761、manifest 2cb254fccc5b01c3c0f6ec1d06451d4ea5a542cb，316文件/1634记录，24词全部零字面命中，无截断。前轮语义排重及既有15BB等对照见§1–2，限定五候选，两条传本文字与三条书目，不新增原古本或谱系边。冻结候选blob c79c8583d164e51583b0fcbc6534b730b07fdc19。

新增现有有界准备器的分片checkout只读预检路径：严格固定case、六逻辑权威及query/候选/证据blob，先校验实际父树、bootstrap原台账并调用原prepare，再以原prepare_ledger_storage_payload生成物理替换；只在无持久凭证的独立detached Actions checkout中构造本地候选commit。禁止旧单体入索引、检查精确物理diff/逻辑摘要/R2 view/父提交，运行原连续性、registry、risk、R2及84专项测试。保留历史单体case与回放输出；不赋予contents:write，不push。只读预检成功时输出逻辑/物理blob摘要及固定路径候选文件短期Actions artifact（1日），供后续核实实际发布候选字节；artifact不构成权威或发布。新预检提交本身不改变六权威、正式来源数或风险，预计候选1639/316仅为待验目标。NEXT领取真实预检回执，检查实际候选路径、逻辑与物理blob，必要时在暂存分支全量验收，再非强制lease原子发布；任何失败先修复，不把本地测试等同正式准入。保持60 OPEN五P0、222/222、819/581、CLOSED及既有未决，不终验。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: five scoped records (Baichuan received bibliographic text, Seikado 1930 catalogue and 1951 supplement, Ato 2021 modern book catalogue, Wenshan later reset-print received text); 1639 source records/316 shards, 60 OPEN five P0, Matrix222/222, graph819/581, deterministic core CLOSED; no ancient original glyph authority, direct lineage, prediction claim or final breadth acceptance.
