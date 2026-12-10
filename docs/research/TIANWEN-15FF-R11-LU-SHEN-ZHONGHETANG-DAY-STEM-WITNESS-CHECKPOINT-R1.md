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


## 2026-12-11｜叢書異題定位及晝夜刻地域、精度分層（候選）

基線 `421e6816c1af63e59ac7d1985b0c36aec674c09a` / tree `8e64d7bb7c26710d3a483e5091d91af8e87f0ad0`，state1.1685.0，1848來源/370片、Matrix222/222、graph819/581、68 OPEN五P0、core CLOSED。實際讀issues第二片確認TW-OPEN-0066/0067/0068三項P1已正式登記。精確HEAD連續性48587717695/job149298737717 success；SHARDED ledger logical blob a1911264d8bd941737a4db0c87b03b65f702d503、5134917 bytes；63風險、26 R2測試及24詞371文件1848記錄查重PASS（零命中、無截斷；query d5c5b7aa67ddd3f99007b40b2a0de3fa83115a7c）。257個Actions實際分三頁核查255成功、1主CI運行、1圖像任務失敗。失敗 run48587703586/job149298687240於官方photo4下載發生TimeoutError/URLError，既有固定圖像校驗不改；只重跑失敗工作流，實際attempt2 success（主CI仍運行）。未將運輸故障推為史料或算法缺陷；不宣稱全套驗收已完成。以上為既有正式登記與工程門禁復核，不重算新歷史成果。

### A. 兩叢書及合刊書的異題定位

重新讀既有LUSHEN source shard，兩個識典受讀載體及12-06專題已正式准入。此次新的定位：
- [NLC892-411999015965-71859《明世學山五十種》第5冊](https://upload.wikimedia.org/wikipedia/commons/8/87/NLC892-411999015965-71859_%E6%98%8E%E4%B8%96%E5%AD%B8%E5%B1%B1%E4%BA%94%E5%8D%81%E7%A8%AE_%E7%AC%AC5%E5%86%8A.pdf#page=10)，提取層l72–74有陸深子淵、題被識別為「傀山寰錄」等疑字；l139見日主及日干重語，l143卷完後接他作《廣矩》。PDF p10零基9截圖失敗。
- [NLC892-411999017644-39700《百陵學山一百種》第4冊](https://upload.wikimedia.org/wikipedia/commons/f/f9/NLC892-411999017644-39700_%E7%99%BE%E9%99%B5%E5%AD%B8%E5%B1%B1%E4%B8%80%E7%99%BE%E7%A8%AE_%E7%AC%AC4%E5%86%8A.pdf#page=11)，提取層l53、71題名疑識及作者；l122日主及日干重語，l126卷完後接鄭善夫《要談》。PDF p11零基10截圖失敗。
- [NCL-002577422《傳疑錄；儼山纂錄》](https://upload.wikimedia.org/wikipedia/commons/2/2e/NCL-002577422_%E5%82%B3%E7%96%91%E9%8C%84_%3B_%E5%84%BC%E5%B1%B1%E7%BA%82%E9%8C%84.pdf#page=29)，搜索回顯指向p29日主段，但實際打開的提取正文查「歸重」無命中，目標p29零基28截圖亦失敗；不算已讀該段或缺文。三PDF對應Commons物件頁本輪直接開啟皆失敗，未取得原始文件/圖像SHA、印章或可鑑定刻年。第三入口僅候選，不以搜索摘要代替原文。
- [維基《百陵學山》目錄](https://zh.wikisource.org/zh-hant/百陵學山)與[開源古籍目錄](https://www.openguji.com/read/d59f2nig6e4g/001)索引列陸深《儼山纂錄》、鄭善夫《經世要談》；CiNii BA55201559已在前批定位，此輪實讀l108–144，1967藝文影印，37館，書目同時列中和堂隨筆/儼山外集。叢書所收節錄與外集章題可能不同，不能只憑CiNii書名將同一叢書所有印次的題名統一為中和堂隨筆。上兩PDF節錄相鄰文段次序高度類似，日主/日干論後均接西域日月食論與卷完；證同篇內容可跨節錄載體定位，不證兩物件版片、同底本、印次或全部段落一致。
- 另有南京圖書館NJlib-0115008-0002萬曆刻本索引及ctext chapter2285607節錄入口；尚未得到目標頁，僅保留定位，不作獨立原件。沒有新獨立古代作者或宋元術式；原始日字仍未裁。

### B. 受讀異文與漏刻旁證的界限

兩件PDF提取層另有日躔/日曜、十二時/二時、最為重/最為重要等差異，前部曆家段的六十/三十、六十二/六十一、三十九/三千九百等更顯示提取錯誤風險。這些只作提取差異，不能視作古本真正改字。與既有SK1943及NGJ46638的日主/主疑文並存；待可視原葉後裁定。

另定位[《儼山外集》卷四四庫受讀](https://zh.wikisource.org/wiki/儼山外集_(四庫全書本)/卷04)及[NGJ892411999011549100248卷四](https://www.shidianguji.com/zh/book/NGJ892411999011549100248/chapter/1lv0b8wv2qiwa)漏刻段（搜索回顯有數值，兩入口實開find未中，故非本輪完整正文讀取），實讀[《元明事類鈔》卷3](https://zh.wikisource.org/zh/元明事類鈔_(四庫全書本)/卷03) l316–320：引陸深燕閒録一般60/40、正統己巳39晝/61夜、授時62/38並提燕地偏北；另引鄭世子曆書大統南京59/41與授時大都62/38。正統己巳（1449）為文內回顧年，不是陸深親測或現存物件刻年；土木之變與陰過的歷史敘述不作因果驗證。此處只是後出類書引文，與原作者文本及引述題名需分別校核。

復用root既有EXT-YUANSHI-V55-SHOUSHI-JIUFU-LOCALITY、EXT-WIKISOURCE-YUANSHI-V55-SHOUSHI-DADU-JIUFU-LOUKE、EXT-XINGYUNLU-GUJIN-LVLIKAO-V47-NANJING-59-41、EXT-NLC-XINGYUNLU-MING-WANLI-V2-DATONG-ENDPOINT-BINDING、EXT-SHIDIAN-ZHUZAIYU-HUANGZHONG-LIYI-LOUKE-DADU-NANJING。朱載堉、邢雲路及元史原有研究不重計，類書不充當獨立觀測。另[元史卷52受讀](https://zh.wikisource.org/wiki/元史_(四庫全書本)/卷052)索引明示百刻一日、京師整刻62/38和地域差；[卷55](https://zh.wikisource.org/wiki/元史/卷055)索引給冬晝夏夜3815.92分、夏晝冬夜6184.08分，屬更細精度的既有體系。以下純以一日100刻、10000分作有條件數值復算，與歷史原圖無關：

|來源/作用域|較長值(刻)|較短值(刻)|合計|
|---|---:|---:|---:|
|陸深一般極限說|60|40|100|
|陸深正統己巳回顧|61|39|100|
|授時整刻|62|38|100|
|大統南京整刻|59|41|100|
|元史卷55大都精數|61.8408|38.1592|100|

JS實算五對皆合100；整刻授時與大統相差3刻，在等長100刻/24小時的純換算條件下43.2分鐘；大都精數與62刻顯示差0.1592刻，條件換算2.29248分鐘。不能將整刻/精數視為同一測量精度，不能以刻數之差直接認定兩地出生時辰差、歷法換日政策、經度差或用此替代地方日出入模型；不推正統己巳就是某一套實際曆表。歷法地方化與古命術晝夜取用邊界相互關聯，但不據陸深說改紫微或八字的時界。TW-OPEN-0005/0007及0068保留OPEN，此為P0旁證而非六項直接目標數值新增。

### C. 保存及下一步

本輪已實際完成前次三項風險正式登記與外部圖像失敗重跑的驗收、陸深跨叢書定位和受讀差異/歷法精度對照。定點讀雙史綱、總checkpoint、根registry、manifest及LUSHEN分片，不以定點結果宣稱完整查重。新發22詞查重 `15ff-r11-lushen-anthology-ke-20261211` 綁定現行checkpoint及manifest，待精確HEAD回執；不因此新增來源、規則、風險或傳承邊。原頁取得受阻，立即停止重複相同大PDF，後續領取查重並轉可得獨立早期原頁；不將新旁證擴成主線。高複雜度原頁任務未達目標下沿，原因是三個目標截圖/物件頁均受阻，已轉現成類書與數理核查，可靠耗時未知；本輪沒有將CI或重試充作歷史新成果。TRANSMISSION_IMPACT=NONE，core CLOSED。


### 2026-12-11｜全库字面查重回执

精确HEAD `56b501e785c4269e49d9a0b084d6ac1246ad0b53`，tree `a023ed944cf6692616ff845170e2130cb5c4f7ef`，continuity run [48590047871](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48590047871)/job149307118478 success。请求blob `a422954ed2640f5bbc1623e577f6812f8270d114`，manifest `f4fd56f97899054148aea2e44a6ba3672424a78f`，checkpoint TW-CHECKPOINT-15FF-R11-CHILDHOOD-SHA-DAYNIGHT-RISKS-20261210。实际查重371文件/1848条、21词，1命中文件、无截断；仅89999命中根registry。实际核该条EXT-NLC-WENJIN-WENHUI-2004-1938-1999-13DVD-DETAIL，命中ISBN 7-89999-583-3，非陆深物件。其余字面0命中，不等于不存在同物异名；先前CiNii及陆深传文仍须复用既有来源。原页、古字及印次未裁，不作正式准入。转[三命通会遁月时专题](TIANWEN-15FF-R11-SANMING-MONTH-HOUR-GENERATION-CONTROL-R1.md)，不改权威六绑定。
