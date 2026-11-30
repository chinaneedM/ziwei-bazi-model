# 15FF-R11 《玉照》四条有限候选准入回执（预检阶段）

基线 1345c2b7c819958820e22de2dc713f740389ade9；exact HEAD continuity run 46280421699 / job 141401102107 success。六权威binding 6/6；1519正式来源、282分片、222/222、819/581、60 OPEN五P0、core CLOSED。

## 全库实际查重回执

```json
{"query_id":"15FF-R11-yuzhao-witness-identity-and-variant-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R11-MING-CASE-EVIDENCE-REVISION-20261129","request_blob_sha":"abdf5c6a41c111445ed346fd960ff1e04d10b271","registry_manifest_blob_sha":"f61fe51d6f6beacf14d75482ffa691d90b84c570","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":283,"records":1519,"matching_files":4,"per_term_matching_files":{"1206553":0,"玉照定真":0,"玉照神應":0,"玉照神应":0,"玉照神經":0,"玉照神经":0,"NTUT-9910016157":0,"故庫018008":0,"故库018008":0,"BA78684928":0,"NA09025":0,"1m6t71w6ec2zu":0,"1m83vaqm6pzwm":0,"星學綱目正傳":3,"星学纲目正传":0,"1856007wq":0,"190282m":0,"190281x":0,"NLC511-023031404016761-25273":1,"KR3g0034":0,"張顒":0,"张颙":0,"藝術典/第565卷":0,"卦逢生氣":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["NLC511-023031404016761-25273"]},{"path":"docs/research/TIANWEN-15CB-XINGXUE-RUSSIA-MINGQING-VARIANTS-SOURCE-SHARD-R1.json","blob_sha":"83fc135b83b50efe51e265826216e05e9e8f0a35","terms":["星學綱目正傳"]},{"path":"docs/research/TIANWEN-15CC-MINGSHI-YIWENZHI-NLC-SCAN-SOURCE-SHARD-R1.json","blob_sha":"187ac72d8392323dad26ba7ea04fafe7d2bfd5fe","terms":["星學綱目正傳"]},{"path":"docs/research/TIANWEN-15CD-MINGSHI-CRITICAL-NOTE-SOURCE-SHARD-R1.json","blob_sha":"a46627ee0080653d0596efa3872a878867b8f41e","terms":["星學綱目正傳"]}],"truncated":false}
```

4命中文件逐一解析了记录：根 EXT-NLC-WENYUANGE-SHUMU-1937-BUSINESS-PRESS-ZHUNZHAI-JIULOU 已登记同一1937《文渊阁书目》数字物件，保留该ID，新增目标页定位只作为已有物件补证；15CB-QIANQINGTANG-JUAN13-XINGXUE-18-LU、15CB-MINGSHI-V98-XINGXUE-18-WAN、15CC-SHANGWU-CONGSHU-MINGSHI-YIWENZHI-P52-PRINTED-SCAN、15CD-DAIZHIGE-MINGSHI-98-NOTE5-EDITORIAL-RELOCATION 均为陆位、万民英及卷数著录或近代校勘，复用旧登记，不以杨淙同题书名合并人物与文本。字面检索零命中不是物件独立的证明。

## 四条候选分级

- NPM 故庫018008：本轮重新打开联合目录，实际见馆号、排架、乾隆间写本、题署与一册信息，仅馆目。
- NTUT-9910016157：实际重开PDF64页并截图8、58、59（零基），首叶张顒注和三月癸酉至甲申的连续十二宫可见；影印替身与故宫馆目属同一文渊阁传本家族，不计两个独立古证。未取得字节摘要，不升级 physical_glyph_authority。
- NA09025：实际重开目标章节 l6–24，书名/署名提取有错字，不能绑定独立明刻物理印本。
- 艺术典565卷：重新开正文确认题名及郭璞／徐子平题署；只作为电子传文，不裁定作者。

本批仅四条来源载体级记录（1馆目+3受读／影印），不等于四种古本；其余CiNii、现代论文及聚合馆目暂不准入，既有1937物件复用，原影缺失、宋元引用与文本谱系继续OPEN。无产品算法或图谱变更。候选分片 `docs/research/TIANWEN-15FF-R11-YUZHAO-SOURCE-SHARD-R1.json`，blob 61850e9d2cc89545b4b80ecc9141b8548c461107。本提交仅暂存及启动只读预检；正式manifest、state、ledger、R2 view保持原字节。只有预检实际PASS并按限定事务发布后，才能称1523/283。避免为每轮局部研究制造新来源。

## 下一步

按已存query在真实checkout重放，验证候选唯一ID、四条状态枚举、六权威旧blob及60项风险原样保留；先验后发布。无权重提升、无结项、无新增传承边。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Yuzhao records (one catalog, three received-text/facsimile carriers); 1523 sources/283 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no ancient physical glyph or direct lineage claim, no final acceptance.
