# 15FF-R11｜文翔鳳〈四柱〉：时与刻的输入辨识及文山引文（候选，2026-12-04）

固定研究基线 HEAD 3c03d8b8791bfd1a61d40c07e642dbfdba3e29cf / tree 246bb51ff661d28fb8e0e70f6d4d9418807b2d39；state 1.1628.0、1644 sources/318 shards、222/222、819/581、60 OPEN五P0保持。13GY 单项试验该HEAD专项run47258969840已成功，主CI未完成，不写全绿。前序五代会要正式准入已消费旧query，现提交新的全库查询请求，非正式来源准入。P0清单仍为0001/0002馆藏原叶、0005 G893六组目标、0006紫微早夜子时、0007绝对计时坐标；均不关闭或降级。本次使用同会话恢复与不变state/manifest核对，不宣称缺精确连续性CI的派生view为权威；完整分片扫描待实际CI。

## 1. 文翔鳳的作品层与受读
[识典 NA13453《文天瑞集》卷十三〈皇極篇第十三〉](https://www.shidianguji.com/zh/book/NA13453/chapter/1m4a9wdh8jc4y) l0及l73–74：正文明确小题〈四柱〉，上层题署文翔鳳天瑞，置于《雲夢藥溪談》之下。作者记录向星命家质问同四柱而结果不同，答以刻异；继而反问实际术式以时而非刻为入参，何以能知差别。后引文山赠朱斗南的组合数论证，明确720×720=518400。此为明代作者关于同盘辨识边界的文字见证，不是宋代独立事件见证；不证明同盘异命的频率、刻分预测有效性或术者可确知刻分。识典转录中甲巳、内寅等须保留为待原字校勘，不凭五虎遁径改底本。

[《古今圖書集成》藝術典630星命部杂录](https://zh.wikisource.org/zh-hans/欽定古今圖書集成/博物彙編/藝術典/第630卷) l230–234受读载同段问答与文山引文；该后出汇编不可增加明代独立见证票。其同卷另列刘玉《己/已瘧編》日主论，已在最近刘玉/百川相关批次开展研究，不预认新来源，留待同本异名查重。文天祥作品层也优先复用既有研究，非本次新发现。

## 2. 馆目与另一引文
[数字典藏联合目录 NCL 15332-0445](https://catalog.digitalarchives.tw/Catalog/List.jsp?CID=6532&CShowPage=1&ShowPage=1094) 搜索索引显示《雲夢藥溪談》明末版本；本次直接打开失败，具体 item URL、册叶及版本字段有编码残缺，暂作定位线索，未核实原叶或刊印年。
[Harvard DRS 54134764《倘湖樵書》v.12 数字替身](https://upload.wikimedia.org/wikipedia/commons/d/d3/Harvard_drs_54134764_%E5%80%98%E6%B9%96%E6%A8%B5%E6%9B%B8_v.12.pdf#page=15) l241–283提取层出现陆俨山纂录日主说、文太清《雲夢藥溪談》引文，以及疑似11/12时、518400/51518400等数词讹识；p14截图实际失败，未目验页面或定版，提取字形不作校定，亦不据其断定陆氏原文归属。另[清田同之《西圃叢辨》〈子平〉HY1343](https://www.shidianguji.com/book/HY1343/chapter/1l3w9bds68e9r) l8–10区分徐居易与徐彦升并标《弇州说部》，为后世追述/引文候选，不作五代人物生平确证；应追查所引源头及复用既有三徐辨析。

## 3. 机械边界
以抽象四柱字符串为例，年遁月60×12=720，日遁时60×12=720，笛卡尔积518400；此为理论编码上界，不等于历法约束下真实可达集合。若以时为唯一时间粒度，则同一输入不能凭确定性排盘规则区分同一时段的刻分；若改用刻分作为入参，则属于额外模型及需独立历史证据，不能从作者反问中推出第五柱真实存在。此处不做预测实验，也不将四柱规则移植为紫微换日/安星。既有宋元日干主导形成缺环保持开放；明代受读与后出汇编只补接受史、实际输入粒度辨析。

## 4. NEXT
新query 15FF-R11-wen-xiangfeng-four-pillars-time-resolution-20261204绑定已正式准入的五代漏刻checkpoint与当前manifest；全根及318分片的字面匹配/语义消歧尚待执行，不报零命中或新增正式来源。优先核明末NCL具体item、NA13453底本原叶、Harvard页图及陆俨山原书来源；若不可获取不绕过，不申请付费。再回到宋元实际日干参照及早期独立紫微术式。transmission_impact=NONE；无新图谱边、物理证人、原字、运行算法、风险关闭或阶段终验。

## 5. 2026-12-04 查询参数前向修复

精确失败HEAD 3e5312d6b512fc3381c5ae6bea3a891a7a338e21：连续性run47259391423/job144794803490与中央run47259391419/job144794803558均失败，原因同为R2 request limit=40超出现行1..20；中央全量6299项仅此1 error、4 skip，连续性在request之前已报view PASS。原失败请求blob cf25f46bfcf078495aa7c91c589b942235c5bfcc保留于Git历史。仅将limit恢复20，24个查询词、query_id、checkpoint、manifest、权威数据及严格验证器不变；limit限制返回命中文件列表而非扫描范围，若truncated=true须分批取得实际命中，绝不视为全量命中清单。提交前依现有validate_request逐字段检查。未做本地执行，不把静态参数检查等同精确HEAD CI通过。13GY独立检查在无关研究提交未触发，但当次中央CI失败，故其双案例验收仍未完成；不扩围。

## 6. 查重回执、馆目实物定位与三项限定候选（2026-12-04）

精确HEAD cb290ec8c8ef0db1f5969c85a61ae252d4ad0c2c / tree fa53ea73026befe88b45718a091ed8bbef56fcc7；连续性run47264557399/job144811905084 success，63+21项（R2 1 skip）；当时19/20 Actions success，主CI未完成。全量扫描319文件/1644来源，6命中，不截断。实际回执如下：

```json
{"query_id":"15FF-R11-wen-xiangfeng-four-pillars-time-resolution-20261204","checkpoint_id":"TW-CHECKPOINT-15FF-R11-WUDAI-TIMEKEEPING-BOUNDED-ADMISSION-20261204","request_blob_sha":"ce86ca7a0435747081981536b6a3ceeb249936fc","registry_manifest_blob_sha":"4c559b2767ef1ee7c504667edf811427a5d9d85e","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":319,"records":1644,"matching_files":6,"per_term_matching_files":{"54134764":0,"文翔鳳":0,"文翔凤":0,"文天瑞集":0,"雲夢藥溪談":0,"云梦药溪谈":0,"NA13453":0,"1m4a9wdh8jc4y":0,"15332-0445":0,"四柱同而禍福異":0,"四柱同而祸福异":0,"有四柱無五柱":0,"有四柱无五柱":0,"倘湖樵書":0,"倘湖樵书":0,"西圃叢辨":0,"西圃丛辨":0,"HY1343":0,"1l3w9bds68e9r":0,"己瘧編":0,"已瘧編":2,"已疟编":0,"古今圖書集成":4,"GJTS17":2},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["古今圖書集成","GJTS17"]},{"path":"docs/research/TIANWEN-15BZ-XINGXUE-GUJIN-NCL-SOURCE-SHARD-R1.json","blob_sha":"911ad8538d5d321d3f50373b672bb5bc2f5366b4","terms":["古今圖書集成"]},{"path":"docs/research/TIANWEN-15FF-R10-HISTORIOGRAPHY-AND-PATTERN-SOURCE-SHARD-R1.json","blob_sha":"7098d26c6f64b24cbb9e531905a1673ce0397285","terms":["已瘧編"]},{"path":"docs/research/TIANWEN-15FF-R11-YUZHAO-SOURCE-SHARD-R1.json","blob_sha":"61850e9d2cc89545b4b80ecc9141b8548c461107","terms":["古今圖書集成"]},{"path":"docs/research/TIANWEN-15FF-R11-GUOLAO-HOLDINGS-AND-CASE-PREFACES-SOURCE-SHARD-R1.json","blob_sha":"29e3e0ae35e16dc5886d323692a5e4480b72ea36","terms":["古今圖書集成","GJTS17"]},{"path":"docs/research/TIANWEN-15FF-R11-LIU-YU-BAICHENG-HOLDINGS-SOURCE-SHARD-R1.json","blob_sha":"0d44f1686a119071a89adb9ea762702310a1c856","terms":["已瘧編"]}],"truncated":false}
```

六个命中文件已逐记录核对：刘玉HY5912、1647馆目、1939 CiNii、1618 NCL、1939 SSID既有登记不重复；《集成》命中卷565/568/584/585/597及另一历法典同名控制，不是卷630本段。卷630文翔鳳引文可作为新目标段落受读比较，非新独立古本；文翔鳳本名、NA13453、15332-0445、原文关键句均零字面命中，不等于完全排除异名语义重复。

识典卷13 l73–74及维基文库艺术典630 l230–233本次重新实读。前者为甲巳、内寅，后者为甲己、丙寅；前者首个户数千四五百万，后者四千五百万。两者核心时/刻、四柱/五柱及518400一致；户数及干支异文必须原叶校勘，五虎遁内部算术相容性不能替代原字。识典同卷l12的紫微垣是天官/都城比附，不是紫微斗数安星证据。不得将同卷词汇混同为紫微术式。

联合目录列表入口本次可打开，l28–32点击进入[具体物件542454](https://catalog.digitalarchives.tw/item/00/08/46/f6.html)，l36–53确认国图书号15332-0445、文翔鳳、善本原件，版别仍显示明末{216B22}本，制作时间1567–1644仅馆目字段，不解码、不当精确刊年或生卒。馆方原始链接转至rbook.ncl.edu.tw/NCLSearch/Search/Index/1，本次不可访问；尚未取到册叶、书端、目标影像，不能判定与NA13453同物件。前两节其他Harvard/HY1343线索未提高证据等级，暂不纳入本轮准入候选。

三项候选固定在 docs/research/TIANWEN-15FF-R11-WEN-XIANGFENG-TIME-RESOLUTION-SOURCE-SHARD-R1.json，两项RECEIVED_TEXT_VERIFIED、一项BIBLIOGRAPHIC_METADATA_ONLY；均physical_glyph_authority=false。未改manifest、state、ledger、图谱或算法；当前仍1644来源/318片、60 OPEN五P0、core CLOSED。下一轮以此精确文档/候选blob、现行query回执接入既有R11受限准入预检；正式增加来源前必须取得真实预检及原子发布验收。13GY不扩大试验范围。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three scoped Wen Xiangfeng time-resolution records (NA13453 j13 received text, NCL 15332-0445 holding catalog, Gujin Tushu Jicheng art vol630 later quotation); 1647 sources/319 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no original glyph, independent Ming witness increment, fifth-pillar rule, predictive validity, or late-Zi adjudication.
