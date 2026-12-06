# 15FF-R11：續道藏紫微斗數 HFL/ZTDZ 固定文本比對與身宮六日邊界復算

2026-12-06。候選檢查點，非新原葉、非正式來源准入。基線 b768fb80f3e3d6134ff53b5b16f7aec5ed76ded7、tree c67c7134d4da88037033421621f398e022de5626；精確HEAD連續性run47629572144 success；280項Actions中279 success、clean-training-system仍in_progress，零已知失敗。state 1.1645.0，1708 sources/335 shards，222/222，819/581，62 OPEN五P0，core CLOSED。五P0 0001/0002/0005/0006/0007保留。沿用既有14I原頁，不重新計數或聲稱本輪新取圖像。

## 1. 既有明刊圖像控制

復讀 `docs/research/TIANWEN-14I-XUDAOZANG-ZIWEI-FOLIO-EVIDENCE-R1.json` blob e47048e36cfc9947afdb6aa91a4f7b5e371b1416，來源 EXT-TIANWEN-14I-NLC-02608-XUDAOZANG-ZIWEI-FOLIOS，NLC892-411999007380-139580，167冊112 PDF頁，source SHA256 ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760。先前已存p27–32直接圖像核讀及逐頁原生JPX哈希；p29–30分別有命宮、紫微與天杖例，p31–32安身、大小限、陰陽。既有復算僅明列寅年紫微酉及正月天杖子等兩個樣例；本輪新增下列限域邊界對照，不冒充重新目驗圖像。1445年圖版題記不等於正文寫作年，1607是館目/鏡像著錄，物理本身份和獨立早期刻本仍未證。

## 2. 兩個固定電子文本及相依性

實際通過GitHub Git tree/file讀取 Kanripo 公開倉庫 `kanripo/KR5h0055`：
- [HFL 固定文本](https://github.com/kanripo/KR5h0055/blob/adffd19e552c397cdb5484f91e61c4c0141d5ea2/KR5h0055_000.txt)，commit adffd19e552c397cdb5484f91e61c4c0141d5ea2，blob e2163ff8dd9d6b722c46fe8b8e63dc3df122590b，110796 bytes（tree metadata）；頁標 HFL 000-012b 至014b。
- [ZTDZ 固定文本](https://github.com/kanripo/KR5h0055/blob/32e49d4c1cad591f963749d4ea089167e6270f90/KR5h0055_000.txt)，commit 32e49d4c1cad591f963749d4ea089167e6270f90，blob 9f8b1250860d626e609a33b3b151f38ef255f6e4，115457 bytes（tree metadata）；對應三家本360494a/b。兩個實際文件頭均 BASEEDITION HFL，後者 WITNESS ZTDZ、以md標HFL頁而pb標SJB頁；此為共享電子底層的版本標記，不是兩部獨立古本。
- 共同受讀有虛實/虛貴不一致、安命例「印時」與後文「起申」並列、命官、陰陽表王字與常規十干分陰陽倒置的問題。舊14I圖像記錄亦提示印/申及王形末字，不自行訂正或合併候選。HFL/ZTDZ相同異讀不足以證明兩古本一致或原字已決。
- [daozang.app KR5h0055](https://daozang.app/text/KR5h0055/) 自述來源Kanripo且頁面顯示一卷，HFL文件JUAN/檔案編排與史籍三卷需分層；網站拼音插入與白話輔助不作第三獨立文獻。[道教文化中心資料庫提要](https://zh.daoinfo.org/index.php?title=紫微斗數&variant=zh-hans)列三卷、DZ287（其索引編號）及十節；DZ1485為Kanripo文件頭，兩套編號不能混當一個編碼。現代提要不替代原圖。CText res85160著錄三卷，未取其新原頁。只針對固定電子文本新證據作查重。

## 3. 限域機械復算

設子=0、丑=1、…、亥=11，取模12。取未=7，月數m從1起，生年支y、生時支h從0起。由受讀例句推得紫微=(7+y) mod12，天杖=(1-m) mod12，命宮=(天杖+3-h) mod12。復算寅年紫微酉、正月天杖子、異亥毛戌刃酉，與既有14I兩個例一致。命宮明確以後段起申作候選：正月申時得未，印字不改。命宮公式只作本受讀候選，不輸入現行產品。

安身受讀明言二日半一宮、五日二宮，列初三、初八、十三、十八、二十三、二十八六日，以午時仍舊宮、未時進一宮。對正月天杖子，在「初一起杖、每五日兩宮」的候選展開下，六日午/未邊界作12個離散驗例：

| 農曆日 | 午時身宮（未過宮） | 未時身宮（逆過一宮） |
|---|---|---|
| 3 | 子 | 亥 |
| 8 | 戌 | 酉 |
| 13 | 申 | 未 |
| 18 | 午 | 巳 |
| 23 | 辰 | 卯 |
| 28 | 寅 | 丑 |

已在工具層實際計算：寅年、正月、申時三個定位控制及六組邊界的逆行一宮差值均符合上列候選；這是由同段文字導出的算術檢查，不是獨立原書命例或古法有效性驗證。午未交界的具體鐘錶時間、閏月、時刻分派、換日、月份長短未由此段裁決；不把現代天文月相或29.53日解說當成古作者明文，不將兩日半直接替換成連續星曆。限運與陰陽字樣仍待逐字校勘，不按現行陰陽表靜默修補。

## 4. 範圍及續接

既有14I明刊證據與此次同文重讀可支持「按年起紫、按月起杖、分別求命身」的技術結構；不能推出它是現行十四主星法的直接祖本、同一術式或借自某個外來占星體系。14I物件及原頁引用完全復用；僅對兩個Git固定電子文本、索引及相關詞發起精確查重，20詞請求 `15ff-r11-xudaozang-kanripo-body-boundaries-20261206` 綁定 9ad610cbfbc94478d90a65e9399dd3cb5f8d30c9、現有checkpoint TW-CHECKPOINT-15FF-R11-SHUDI-YAOXIANG-ADMISSION-20261206。未得實際結果前不主張新來源或零重複。保留62 OPEN五P0，尤其0006換日候選不因身宮日界而裁決；無圖譜邊、無排盤核心變更、無正式來源增量，transmission_impact=NONE，第一階段未終驗。NEXT：核對既有全書/全集及照膽經獨立物件的可定位安星術式；優先新原頁/獨立早期證人，不繼續疊加同源現代轉錄。

## 5. 實際查重、電子依存性控制及有限准入（2026-12-06）

精確HEAD c0308276c351010d1f6813454c7c3cd03e263dba，連續性run47630379374/job146021310496 success；63風險測試及25 R2測試執行完成；20項Actions中19 success、主CI in_progress。實際回執：

```json
{
  "query_id": "15ff-r11-xudaozang-kanripo-body-boundaries-20261206",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-SHUDI-YAOXIANG-ADMISSION-20261206",
  "request_blob_sha": "1e918e7f9e02c2d5bdb724d7736117a1417064cc",
  "registry_manifest_blob_sha": "9ad610cbfbc94478d90a65e9399dd3cb5f8d30c9",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 336,
  "records": 1708,
  "matching_files": 2,
  "per_term_matching_files": {
    "139580": 1,
    "KR5h0055": 0,
    "DZ1485": 0,
    "adffd19e552c397cdb5484f91e61c4c0141d5ea2": 0,
    "32e49d4c1cad591f963749d4ea089167e6270f90": 0,
    "e2163ff8dd9d6b722c46fe8b8e63dc3df122590b": 0,
    "9f8b1250860d626e609a33b3b151f38ef255f6e4": 0,
    "360494a": 0,
    "360494b": 0,
    "午時不過宫": 0,
    "午時不過宮": 0,
    "午时不过宫": 0,
    "兩日半五日二宫": 0,
    "兩日之半行一宫": 0,
    "两日半": 0,
    "印時": 0,
    "甲丙戊庚王屬隂": 0,
    "天杖": 1,
    "EXT-TIANWEN-14I-NLC-02608-XUDAOZANG-ZIWEI-FOLIOS": 1,
    "02608": 1
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-14I-XUDAOZANG-ZIWEI-SOURCE-SHARD-R1.json",
      "blob_sha": "f8c877975061c4c1519a2e13426931a842e65daf",
      "terms": [
        "EXT-TIANWEN-14I-NLC-02608-XUDAOZANG-ZIWEI-FOLIOS",
        "02608",
        "139580"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-XINGSHI-YINYUAN-EDITION-SOURCE-SHARD-R1.json",
      "blob_sha": "d530ab14fc5ac3bf7e2919d682aa514498c48e53",
      "terms": [
        "天杖"
      ]
    }
  ],
  "truncated": false
}
```

兩個命中已核：14I分片f8c877975061c4c1519a2e13426931a842e65daf為同一NLC原頁物件，完整復用。XINGSHI-YINYUAN分片d530ab14fc5ac3bf7e2919d682aa514498c48e53的「天杖」位於頂層transmission_impact.remaining_questions，而非sources條目；指向既有小說與道藏不同天杖星群的未決研究，不是Kanripo數位載體重複。已復讀小說專題8049b4be86c7ad1466b47afc73ce236ad9869be6：男命10/12、女命條件8/8年支星同位，杖群分歧、紫庫互換、陰陽異文仍未決。道藏寅年安紫、正月起杖與小說兩例復算已做；本次不重計18/20為新發現。小說專題已引識典DZ1485_4，該引用非此次新Git固定文本，保留相依性、不作獨立古代見證。

本輪重新經GitHub讀取兩固定文件，SHA分別e2163ff8dd9d6b722c46fe8b8e63dc3df122590b及9f8b1250860d626e609a33b3b151f38ef255f6e4。精確從「凶十八星於十二宫歌」至「論大小限」前截取，剝除pb/md頁標、¶○、空白（不作字形映射或異文訂正），兩段各485 Unicode codepoints，逐字符完全相同。故採一條共享電子底層來源，兩個固定Git版本作其子載體，不登兩個獨立古本。原葉及1445題記年代邊界完全沿用14I；既有15AM/AT/AU機械對照不重做。安身六日12例是同一文本條件復算，非古書12獨立命例。印/申、虛實/虛貴、王及陰陽反置、十八/十九星計數仍OPEN；不把古書疑點輸入現行十四主星或換日機制。只準備一條RECEIVED_TEXT_VERIFIED，待預檢，尚未增加正式數量。NEXT回歸獨立早期物件，不繼續累加同源轉錄。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: one dependent Kanripo KR5h0055 received-text record with two pinned HFL/ZTDZ revisions; 1709 sources/336 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Target 485 normalized characters identical; reuse 14I original image controls, preserve glyph/polarity ambiguity and conditional six body-palace boundaries, no independent ancient witness, lineage or algorithm change.
