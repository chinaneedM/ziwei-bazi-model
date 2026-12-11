# 2026-12-11｜歷史專項 CI 全局觸發負荷及有限等價試點候選

精確正式HEAD 048437b14f5a13aa530592ec5831b0a4a0dfe3e6/tree 25219eaf95c4aa02b5d82585f606861fc8c3a82a，Actions三頁(1–3)實查257唯一run，256 success、clean-training-system 48776359469仍Full unittest，無failure；continuity48776357558成功。初始256後增加至257，不能沿用舊計數。倉庫workflow目錄1120個條目；按run名稱分組：verify-batch-12 104、verify-yehuobian-12 50、verify-tianwen-13 85、close-batch-12 13，合計252（98.05%）；other5=主CI、continuity、verify-xuxiu1174-source-loci-exact-head-r1、probe-tianwen-13iv-khs-source-scope、probe-tianwen-13iw-official-xml-byte-binding。名稱分類不證所有252均可省略。基線不改任何門禁。

## 實際抽樣與可行性
抽四組各3個workflow（共12）及continuity。12組抽樣中8個含全局state，3個不含（12cg、13mx、close12aa、close12x共4個不含，故實際8/12）；13FG、13IU同時含ledger/storage/parts。12JW含statuses:write，不可按名稱批量剝離；13FG與13IF用Python3.11，主CI3.12，保留版本差異；13IF另有Pillow、圖像目錄及CLI，未證全等價。12HO、12UH、12VL、12XG、12AK等皆需核獨立內嵌斷言或CLI依賴，不憑通用腳本重疊自動縮減。此前R2已記錄12XB等state觸發縮減成功與三案試點，沿用，不另創標準。

## 有限候選：13IU/13IR
實讀verify-tianwen-13iu-microfilm-identity-firewall.yml SHA6d5eb3aca7f4421588e1da2c780c5372be2f8552，Python3.12、contents:read、固定bootstrap、13IU CLI+10 tests+13IR CLI；scripts/verify-tianwen-13iu-microfilm-identity-firewall.py SHA c3e4bda65a8eed08389f01dc3b16ddfb98960031 CLI等於check(load())，test_genuine直接調用同函數；13IR script e688493e02f7ed556d1329d6b2c6d925892c6538同樣check(load())，test_current_active_controls直接調用。兩者均讀當前state/ledger及歷史動作helper，13IU另校驗前序固定blob；主CI ci.yml Python3.12、精確bootstrap、Full unittest實際前HEAD c14a0816092b44dc7c846923f8b764f539d636a1 run48773247117/job149942507490：6321 tests in512.071s、4 skip，13IU10/10、13IR4/4、13FG12/12均ok。這是前HEAD覆蓋證據，不冒稱當前主CI已完成；當前13IU專項已成功，待主CI同HEAD實際日誌比對。rulesets API空、branch protection403，不能宣稱已查明所有必需status；不改保護或status-write workflow。

下一輪若精確主CI同14項通過，優先僅對13IU作有限試點：保留所有job、CLI、test、3.12、workflow_dispatch、自身及既有專題觸發；增補前序13IT實際path、13IR doc/script/test、historical_action helper、bootstrap腳本變更等實際依賴觸發；只移除4項全局state/ledger/storage/parts廣域觸發，前提是主CI及continuity覆蓋同一當前權威、required check風險已按既有R2約束處置。正式修改後驗證自身觸發成功、主CI與continuity；下一次實際state更新中核13IU不觸發且主CI14測試仍執行，才認定收益。失敗前向恢復觸發。13FG/13IF及其他不明等價者不動。不以減少run數交換P0精度。此為一項實質工程診斷與一項候選等價驗證，尚無實際縮減結果。可靠輪次耗時未知。

## 續接查重
正式准入已完成的14條見048437b14f5a13aa530592ec5831b0a4a0dfe3e6，post-admission query實際PASS，回執[保存](https://github.com/chinaneedM/ziwei-bazi-model/pull/373#issuecomment-7619464745)。現行唯一新查重請求 15ff-r11-ming-time-institution-wurong-20261211 綁定manifest c615fc32c841db059d16015583463c9a451ef0d6 / checkpoint TW-CHECKPOINT-15FF-R11-CHA-BIAN-CHUNSHU-YUANCHONG-ADMISSION-20261211，24詞含前批明末時計及吳融候選，限定識別碼減少過寬截斷；尚未覆蓋通用書名、李天經姓名及全部清人/吳融別名，下一輪視實際命中再分組。此次不改六權威，不搶跑正式准入。
