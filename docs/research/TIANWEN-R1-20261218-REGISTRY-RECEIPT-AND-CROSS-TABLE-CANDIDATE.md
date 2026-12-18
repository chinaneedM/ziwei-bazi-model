# 天问 R1｜全库查重回执与越南抄本—俞樾五局表直接互校候选

2026-12-18（墨尔本）。固定 HEAD `1401101d993c79bd844ff477e15f2ebb91ecec67`，tree `eb6002606b8f5c8ed50a5a4a6a49f520be4d5b2a`，8648 tree entries。仅为本地候选回执，不代表正式准入或远端提交。末次复核 HEAD 未变，`clean-training-system` run 50250093464 尚运行，其他13项成功。continuity run 50250093486/job 154983094808 成功。正式来源2023（647+1376）/403分片，Matrix222/222，图谱819/581，69 OPEN含五P0，core CLOSED，完整NEXT不变。

## 1. 查重实际回执

精确 job：https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/50250093486/job/154983094808

query_id `15ff-r11-recent-vietnam-luoluzi-yijian-zou-controls-20261218`；request blob `e62bec6326231c2cfd61417bfafd91c3788666e1`；manifest `dffef72d73b181b142964a8f1ec773e82c332664`；checkpoint `TW-CHECKPOINT-15FF-R11-CHENZHU-YUSHI-ADMISSION-20261215`。实际日志 PASS，ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，404 files / 2023 records，24 terms，3 matching files。零命中不等同语义查重通过。

实际读取三命中分片：
- `EXT-TIANWEN-15R-VNPF-TN208-ANXINGZIWEI-57P`：TNVNPF-110/TN208 同物件已登记，目录与影像导航不能重新算独立物件。新候选仅为图像替身已转录范围及机械互校，不是另一个古本。
- `EXT-TIANWEN-15CL-YIJIAN-BU18`、`EXT-TIANWEN-15CL-YIJIAN-CLASS-XIN2`：汴岸术士两受读文本早已登记。NA09912 省“日”电子文及08520、BC09203843馆藏身份可作限域候选，不重复登记原故事。仍须核原叶和传本依赖。
- `EXT-TIANWEN-15FF-R11-HONGMAI-YIJIAN-HUANGDAI`：实际为黄戴二士；汴岸术士只见于质量说明中的区分，非同一故事的第三独立证据。

其余21检索词零命中，珞琭子、邹元佐及 VNv.91/A.2238 等仍需完整历史专题语义查重；不声称正式新增。

## 2. 紫微独立研究：直接互校，不经现代公式反填

本轮从精确 HEAD 的两候选文件分别解析原有转录：
- `docs/research/TIANWEN-R1-TNVNPF110-FIVE-BUREAU-TABLE-CANDIDATE-20261218.md`（149个图像观察转录值，火六局十五缺读）
- `docs/research/TIANWEN-R1-YUYUE-FIVE-BUREAU-TABLE-CANDIDATE-20261218.md`（清俞樾《游艺录》150个电子受读字符，其中11个非地支）

按(局数,生日)建立字面键；越南表从每宫的日期清单转换，俞樾表按金木水火土列映射4,3,2,6,5；不调用现代安紫微公式，不修订转录，不反填疑字。实际工具执行结果：

|局|双方均可比|相同|不同|俞樾非地支|越南缺读|
|---|---:|---:|---:|---:|---:|
|水二|30|30|0|0|0|
|木三|26|26|0|4|0|
|金四|27|25|2|3|0|
|土五|27|27|0|3|0|
|火六|28|28|0|1|1|
|合计|138|136|2|11|1|

差异全部集中在金四局二十日（越南午/俞樾亥）及三十日（越南亥/俞樾午），是互换候选。火六十五日俞樾电子录文丑、越南图原转录缺读，不能据前者补后者。俞樾11个非地支的位置：木三4、14、23、29；金四6、16、18；土五8、10、16；火六24。

此结果是双方既有转录的直接字面对照，不是本轮原图目验。前序两研究已分别做公式复算，因此此处独立增量只计一组跨载体直接对照，不重复计149或150格。晚清受读文本与未断年越南抄本的一致性可以说明候选表格的机械相近，不能断定谁先谁后、传承方向、独立底本、预测有效性或生产算法变化。金四局两处互换、11个非法字符及火六一处缺读待原页复核。暂不无限追逐单页。

## 3. 恢复控制与下一步

台账采用分片模式：实际 tree 无旧单体路径，storage blob `cce1ca5df6187339171a1fcebc1e685bd2aa7d26`，manifest blob `234372a6b9d02b6654f0022b9ada8e63a8c46b01`，25个正规分片。连续性 CI 实际 SHARDED bootstrap PASS，逻辑ledger blob `3c89c03578a3ed38e2b004f0a58f225fed9937a7`、5707902 bytes与storage及view一致；5个其他逻辑绑定逐一核对一致。首轮调用错误输出巨型state，随后改用工具内白名单解析；不声称已独立逐片重建，且主CI未结束，正式恢复/发布门禁尚未全部满足。

全部69未决及五P0保留。下一步核验精确HEAD的主CI及完整语义查重，先将本候选回执与已有专题合并，按已有事务合同准入；不新增重复物件、不提前修改权威state/registry/graph。优先紫微早期独立安星材料与宋元八字日干实际术式。TRANSMISSION_IMPACT=NONE（待证）。
