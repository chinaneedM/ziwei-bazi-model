# 15FF-R11｜TW-OPEN-0061 原字證據前向修訂正式發布回執（2026-12-08）

## 一、預檢與實際字節

原預檢基線 98add9721678fcedab7a54054edf46d5a1d7b7e7，20/20 push Actions success，無相關開放PR。該提交的[只讀預檢47975888227/job147173039508](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47975888227/job/147173039508) success，候選00e95da7434e03f35703a9a1e1ebb86eaa3831e1，tree ba84ac526046bb0f18a7590d4944b0ec73eef2e9，63風險＋26 R2測試通過。實際下載artifact16130830985（ZIP 688210 bytes），本地逐文件計算Git blob SHA1（含blob長度標頭）與回執9/9相同。讀候選issue part-0002及history part-0011，0061仍P1 OPEN，保留原REGISTERED_UNRESOLVED事件並追加SCOPE_REVISION，保存3個舊值及固定證據blob cdfd0e0390400c83c266faf92e9ef1d4133175db。不是把古字改成算法預期值。

## 二、限定原子發布及遠端驗證

候選Git blob c0ae632162a5e22015ff4a685d38729e45392b48在正式發布前直接fetch_blob返回404，故不假設隔離checkout中的對象已在遠端。以單一固定父提交、固定準備器blob 6ebd2701895c3e11d89a7eaab51dcee0e62d0569、9個已獨立核驗的物理blob、邏輯ledger固定SHA及精確變更路徑，執行一次性限定發布；不開放通用寫入器、不force push。觸發843c54e1b798cad08bbdc33e4992499dd63ac97e，[發布47978228212/job147180866956](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47978228212/job/147180866956) success，重新完成既有門禁和63風險＋26 R2測試；實際日誌 R11_NANYANG_BUREAU_EXACT_PREFLIGHT_BLOBS_MATCH=9、R11_NANYANG_BUREAU_PUBLISHED_AND_VERIFIED_HEAD=cad554e81260be8941964496f0be7d8069831ff1。實際遠端HEAD同值，tree 6f1e1ea6c94aec20d17cf03bda7d4bb53ae4c26c，父843c54e1b798cad08bbdc33e4992499dd63ac97e。逐項核對實際docs tree及parts tree：

|物理路徑（docs/下）|Git blob SHA|
|---|---|
|PROJECT-CURRENT-STATE-R1.json|3bf8b1e2cef40058a64712bc86caba6a981d39e0|
|PROJECT-RECOVERY-VIEW-R2.json|c0ae632162a5e22015ff4a685d38729e45392b48|
|PROJECT-REGISTRY-QUERY-R2.json|acd6feaad5655e73145c2d75a4a72a476c4c0f8c|
|RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json|2cfc074150c90c0072f906dd6a8328814e816937|
|RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/manifest.json|8ca135a7ce7ca976852c0aa3d329178620602071|
|RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/part-0000.json|a6014e9c90cf19b90882a9f626bcffb6d5beff7d|
|RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/part-0002.json|f24a41792d354135fa4d4d0be5189e0f65c0d2d3|
|RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/part-0011.json|01f3d198d9cb2b61ada41a33e3475a7570a7f589|
|RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/part-0020.json|db3a4b57cc576a177433cb6ecb6da6fda95158ee|

實際發布日誌確認21片重建4761166 bytes，邏輯ledger blob 22792e3e38c3756565ca3ef49f898511a3bb9a57，SHA256 5cb34acb3e11550b2e60c75c70dc0c90ecca8015349fec22b386dc5afaf54f1b，63 issues、904 history、1092 checkpoints，byte_equal/object_equal/canonical_unchanged true；最大分片262077 bytes，預算262144，保留自動分片機制，不宣稱容量餘量充足。恢復視圖6848 bytes，checkpoint及query均為 TW-CHECKPOINT-15FF-R11-NANYANGTANG-BUREAU-EVIDENCE-REVISION-20261208。根registry、擴展manifest、Matrix與graph均不變；state1.1661.0、1748/348、222/222、819/581、63 OPEN五P0、core CLOSED。正式bot提交的精確HEAD push Actions查詢0條；以實際隔離發布門禁和遠端hash確認，不冒稱該提交獨立CI成功。

## 三、退役與研究邊界

本回執同一提交刪除已消費的兩個臨時workflow：.github/workflows/publish-tianwen-r11-nanyangtang-bureau-evidence-once.yml、.github/workflows/preflight-tianwen-r11-nanyangtang-bureau-evidence-revision.yml。保留prepare腳本、原Git歷史、回執、原圖URL及哈希；不重新執行已消費發布器，不再引入通用寫權限。退役提交不更改六權威輸入；精確HEAD獨立CI須另核。此次正式同步的是[15AM§13](TIANWEN-15AM-JIELAN-FIVE-BUREAU-BIRTHDAY-VS-XUDAOZANG-YEAR-BRANCH-ZIWEI-R1.md)證據：南陽堂金四30/30，木三辰巳重十二、缺十一；星格寅宮初九重列及金四缺三十為不同的受讀異文。TN208旁證不替代可定年獨立刻本或館方native。0061仍OPEN，五P0及其餘62項保留，無來源准入、譜系邊、產品算法修改或歷史終裁。NEXT：回歸獨立早期紫微操作見證與宋元日干取財官，停止重複取已核84/85幅及其相同路徑；有獨立原葉再行對校。TRANSMISSION_IMPACT=NONE。
