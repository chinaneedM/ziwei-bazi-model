# 15FF-R11：陸深《中和堂隨筆》日干參照之跨卷次受讀與明刊定位

2026-12-06。候選研究檢查點，不是正式source准入或歷史裁決。基線HEAD 7429f31cb5cbff267dec2c6d615a68e10e819ee8、tree 4a16b66c5bd9f1f0e14771df0b4749ff2c559be4；連續性run 47626830322 success；按三頁280項Actions復核278 success、2 in_progress、零已知失敗（非全過）。state 1.1643.0，1702 sources/333 shards，Matrix222/222，graph819/581，62 OPEN/五P0，core CLOSED。五P0仍為0001/0002/0005/0006/0007，未變更。既有Beiping checkpoint已正式准入。

## 1. 獨立明人見聞的機械範圍

- [四庫本《儼山外集》卷二十二，識典SK1943](https://www.shidianguji.com/zh/book/SK1943/chapter/1jurktna3q0iu) 實讀第53行：以出生年月日時為輸入，受讀明確有「日主」「日干最爲重」，並以十二時積日、積日成月、積月成歲解釋日干重要性。這是陸深名下的術家見聞與理論解釋，不是完整排盤口訣，也未指出徐子平為創始人或證成宋元某一傳承鏈。
- [明刊系統識典NGJ89241199902779346638卷二十七〈中和堂隨筆上〉](https://www.shidianguji.com/zh/book/NGJ89241199902779346638/chapter/1lvmri6r7as5v) 實讀第54行，同一段落受讀為「歸重於主」而不是「歸重於日主」，但後文同樣明列日干最重；兩者另有「戍/戌」等轉錄差異。相鄰段落次序（霜露、命術、五行）相符。暫作OCR漏字／版刻異文候選，不裁定明刊原葉的日字存佚。
- [維基文庫四庫本卷二十二](https://zh.wikisource.org/zh-hans/俨山外集_(四库全书本)/卷22) 有相同日主、日干讀法；[《古今圖書集成》藝術典第630卷](https://zh.wikisource.org/zh-hans/欽定古今圖書集成/博物彙編/藝術典/第630卷) 後出引錄亦保留兩詞，但省列十二地支。這些不是四位獨立明代術家。後出引文不另計早期事件證言。
- 史法：日干為參照的明代見聞，不等於此前已形成完整十神、月令格局、起運順逆或換日規則。日躔子宮的解釋只記其原說，不能替代現代時角、歷法或紫微/八字各自的換日機制。無預測有效性主張。

## 2. 40卷/34卷對應，不將同一篇章誤當不同術法

[明刊系統目錄](https://www.shidianguji.com/zh/book/NGJ89241199902779346638/chapter/1lvmrhnmqxiye) 載卷二十七中和堂隨筆上、卷二十二科場條貫。[四庫本提要](https://zh.wikisource.org/wiki/儼山外集_(四庫全書本)) 說舊刻四十卷，刪存目六種成三十四卷。刪去明刊前四卷旅行記（日錄6–9）、卷22科場條貫，對應明刊27→四庫22；另刪卷32的記錄在目錄/提要有平胡錄/平北錄字樣差別，不擴大本次裁決。不能按卷二十二這個共同數字檢索明刊目標。明刊題目與四庫段落次序交叉核實，卷次映射有文本支持，尚未目驗原葉。

## 3. 原件定位及取材狀態

| 入口 | 著錄與範圍 | 實際檢查 |
|---|---|---|
| [NLC892-411999027793-46739](https://commons.wikimedia.org/wiki/File:NLC892-411999027793-46739_儼山外集_第7冊.pdf) | 第7冊，卷26–29，著錄1545陸楫刻本、善本16474，45頁 | 已讀載體描述；直開原PDF失敗，未目驗目標字 |
| [NLC892-1353-207325](https://commons.wikimedia.org/wiki/File:NLC892-1353-207325_儼山外集_第5冊.pdf) | 第5冊，卷22–28，著錄1522–1566嘉靖刻本，56頁 | 原PDF開啟有56頁但無文字層；p40/45/50截圖均失敗，僅試探頁碼，並非確定目標 |
| [NLC892-411999027793-46741](https://commons.wikimedia.org/wiki/File:NLC892-411999027793-46741_儼山外集_第6冊.pdf) | 同16474第6冊，卷21–25 | 排除為卷27目標，不算另一古本 |
| [CADAL06063379](https://commons.wikimedia.org/wiki/File:CADAL06063379_儼山外集·卷十八~卷二十三.djvu) | 類目列18–23 | 只作後續定位，未開文件/未確定底本 |
| [臺北NCL 11731《儼山文集》](https://ming.ncl.edu.tw/dihu/handle/dihu/206) | 嘉靖刊1640修補、100卷 | 正集書目不可冒充外集卷27 |
| [版本流變研究摘要](https://www.libraryjournal.com.cn/CN/abstract/abstract449.shtml) | 俨山集不同版刻總卷數、後印影印關係 | 現代書目研究入口，不代替目標頁或獨立史料 |

NGJ识典標識與16474系列文件同含411999027793，為同系列候選，不將轉錄與掃描雙計為獨立古本；另一1353系列是否別部實物須核書端/印章/館號。1545為館目所載刻年，不等於目前每頁印製年月、具體著文年月。原葉取材仍OPEN，沒有頁圖SHA-256，未提高原字證據等級。

## 4. 查重及NEXT

R2全庫字面查重請求 `15ff-r11-lu-shen-zhonghetang-day-stem-20261206` 綁定manifest 59c32e93733b21e3ef0b3e8decc11d39db88371e、現行checkpoint TW-CHECKPOINT-15FF-R11-BEIPING-REPORT-20261206。實際回執未得前不得主張新增或零重複。對命中資料檢查同題異名、轉錄載體、版本與既有引用範圍。若原頁免費可得，優先以卷27原葉/卷22四庫葉定位，停止重複失敗的整冊截圖。若仍未取得原葉，僅可有限登記受讀及書目，並保留日字差異；本單元不新增圖譜edge、算法、風險結案或正式來源數。既有62事項/五P0完整保留。明人旁證不能替代宋元可定年實際日干術式；繼續追查獨立早期紫微安星文獻與宋元證據，不將旁證擴展成新的主線。transmission_impact=NONE，第一階段未終驗。

## 5. 實際查重回執、重新核讀與准入候選（2026-12-06）

精確HEAD 97af3a06cd0bc488afea0158b1aeaa9826901f0f 的連續性run 47627377782/job 146011809980 success；63項風險測試、25項R2測試執行完成。實際請求結果：

```json
{
  "query_id": "15ff-r11-lu-shen-zhonghetang-day-stem-20261206",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-BEIPING-REPORT-20261206",
  "request_blob_sha": "18db64433f2e853f3e08a62ecba4e6c26f3e21fa",
  "registry_manifest_blob_sha": "59c32e93733b21e3ef0b3e8decc11d39db88371e",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 334,
  "records": 1702,
  "matching_files": 1,
  "per_term_matching_files": {
    "15371": 1,
    "16474": 0,
    "46739": 0,
    "207325": 0,
    "儼山外集": 0,
    "俨山外集": 0,
    "陸深": 0,
    "陆深": 0,
    "中和堂隨筆": 0,
    "中和堂随笔": 0,
    "日干最爲重": 0,
    "日干最为重": 0,
    "NGJ89241199902779346638": 0,
    "1lvmri6r7as5v": 0,
    "SK1943": 0,
    "1jurktna3q0iu": 0,
    "411999027793-46739": 0,
    "NLC892-1353-207325": 0,
    "06063379": 0,
    "目前集": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "15371"
      ]
    }
  ],
  "truncated": false
}
```

唯一命中15371來自根登記 `EXT-BEITU-1959-V7-QUDONATION-MARK-CONTROL` 的 locator_workflow_run_id=36015371114，與陸深、俨山外集、館藏編號無關。20詞完整查重無截斷；這是字面控制，不等於保證所有異名文本都不重複。

重新核讀識典SK1943卷22第53行與NGJ89241199902779346638卷27第54行，日干最爲重讀法一致；前者「歸重於日主」，後者「歸重於主」，原葉未裁。四庫提要再核[三十四卷與舊刻四十卷](https://zh.wikisource.org/zh-hans/俨山外集_(四库全书本))：明確刪六種。Wikimedia [俨山外集分類](https://commons.wikimedia.org/wiki/Category:儼山外集) 可確認46739數位載體45頁、15.06MB，單檔描述入口本輪仍不可訪問；207325亦未重新取得。本輪不重試相同大PDF路徑，不增加館藏原葉權威。另找到[CiNii BA55201559](https://ci.nii.ac.jp/ncid/BA55201559) 的1967年《百陵學山》景印《中和堂隨筆》書目（37館藏）；屬後續可比對的叢書版本定位，不在本批正式准入範圍，待獨立查重與目標頁。兩條候選只登記已重新核讀的識典明刊系統及四庫傳文，並不增加獨立明代實物證言或直接師承，不裁定日字、完整日主體系起源或算法。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: two scoped Lu Shen Zhonghetang received-text carriers (Ming-edition system j27 and Siku j22); 1704 sources/334 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Both attest day-stem emphasis in received text; preserve 日主/主 difference, no original glyph, independent early physical witness, Song-Yuan origin, full algorithm, direct lineage or predictive validity. Return to independently dated early Ziwei mechanics and Song-Yuan day-stem use.
