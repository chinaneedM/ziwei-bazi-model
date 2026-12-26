# 天问R1｜三组候选的隔离只读全库查重真实回执（2026-12-26）

## 1. 验收范围及可恢复入口

历史候选固定HEAD `8ea1c86b7aeeed634a4318694c10f8118af57d5e`、tree `87815278e4a78e91ef064beb5b2029f9736a6ba5`；活动HEAD `8d4c47116a29094a6613beaae4d89dd090fca626` 的13HB网络验证仍失败，正式分支原门禁保持。独立验证分支 `agent/tianwen-pending-registry-audit-20261226` 的HEAD `c042b4b5435cfa8e01cbca9efb67f484b1f015fc`、run51951817256/job160625192823 实际成功。checkout固定候选SHA，调用未修改的bootstrap-ledger、verify、run_request及R1全登记验证；三次原请求完整执行。临时查询文件finally恢复、git diff检查通过，日志AUDIT_COMPLETE确认3请求/72词项及固定快照。未把隔离工作流合入历史候选或活动分支。

| 专题 | 原请求blob | 文件/记录 | 命中文件 | 截断 |
|---|---|---|---:|---|
| 苏伯衡〈书徐进善三命辩后〉 | `f9227b2566c0d6bfd85f90600553eba7a349cead` | 409/2040 | 3 | 否 |
| 邹浩〈冯贯道传〉 | `433357c9945a7bec6772b243f80ddf0413e06c4b` | 409/2040 | 0 | 否 |
| 洪适〈送王秀才序〉及陈郁接受 | `f419d80d2d2c0f5f5cab11edf9153a854ee77336` | 409/2040 | 0 | 否 |

manifest均为`7fa8684691091a65f22b9e285921e0ed49002899`，每组24词、合计72词项（不宣称跨组72个不同字符串），每次覆盖647根记录+1393扩展记录、408分片。原20命中上限均未触发。完整原回执见[证据JSON](TIANWEN-R1-PENDING-REGISTRY-READONLY-AUDIT-RECEIPT-20261226-evidence.json)；Actions归档17913596561（平台元数据digest `sha256:7509ef31ae042db7c88fc81e1c9aafcd523eeafd1eae76739cd3053adb957af6`、到期2027-03-26T13:05:17Z）实际列为存在，未独立下载ZIP重算。

## 2. 命中消歧

- `docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json`，blob `ea2ab50479450c39ce3fc7a00ea91cd713bf4a60`，7条记录，词项1775、52431；1775/52431等数字同词，与本专题物件身份无关。
- `docs/research/MING-DATONG-YEHUOBIAN-12WZ-TOKYO-SEVEN-DIRECT-FIRSTPARTY-DETAIL-SOURCE-SHARD-R1.json`，blob `a17d79207f9cb35060e3050af77a0e75c287ae02`，1条记录，词项1775；1775/52431等数字同词，与本专题物件身份无关。
- `docs/research/TIANWEN-15FF-R11-SU-BOHENG-SOURCE-SHARD-R1.json`，blob `034b83d3aefe43a05317738b32c0c428bea4f872`，1条记录，词项EXT-TIANWEN-15FF-R11-SU-BOHENG-XU-JINSHAN-SANMINGBIAN、书徐进善三命辩后、蘇平仲集、苏平仲集、596796；既有苏氏受读登记；新馆目候选不另立原本票。

三个文件均按固定候选SHA实际打开并核对记录ID与blob。苏氏本题只有EXT-TIANWEN-15FF-R11-SU-BOHENG-XU-JINSHAN-SANMINGBIAN为已有相关登记，根表及《野获编》分片为数字同词。冯、洪两请求均零字面命中；已有旧报告、PR392及图证，不因零命中声称首次发现、独立古本、全历史语义唯一性或准入完成。

## 3. 史稿承接与门禁

[苏氏版本候选](TIANWEN-R1-SU-BOHENG-XU-JINSHAN-1442-EDITION-AND-RECEIVED-LOCATOR-20261226.md)已定位1442重刊馆目及四部丛刊系正文；早刊原叶待核。 [冯、洪、陈候选](TIANWEN-R1-FENG-YAOFU-SONG-NATAL-PRACTICE-AND-HONG-CHEN-DEPENDENCY-20261219.md)：冯传后出四库影印印530页明确四项出生时间与干支配合；洪适所影宋刊111幅追述李虚中术法，陈郁提及邹、洪仍仅受读。实践记载、隔代追述、后出接受不可互换，不推出唐代原算法、日干独占或现代十神完备。史稿增订为候选说明，不是正式准入。

隔离查重已完成；活动仍14/15成功、13HB失败，PR389真实网络试点失败。不得以查重PASS代替实时图像验证、正式分支全量CI或发布。原苏伯衡查询文件保留，隔离workflow不合入历史候选链。2040来源/408片、222/222、819/581、69未决五P0、完整NEXT、CLOSED不变。TRANSMISSION_IMPACT=NONE。
