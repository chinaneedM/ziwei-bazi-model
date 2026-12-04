# 15FF-R11｜《就日錄》命術分類、日取用及版本傳承候選（2026-12-04）

## 1. 基線與範圍

HEAD `bf2d1805feac4ec85d82b36bf847d715cd04fd26` / tree `f9b9845e0661ca28e023e155fceeaaf2acad4ea4`。原准入HEAD f58e310f223d459bb0f154ecc675f302b743e062 284/284 Actions成功；現治理HEAD的12XB、[連續性run47276285353](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47276285353) job144850706763成功，實際SHARDED重建邏輯blob 968d36ba56be03272dd00cb3cfdc731fc6882965、4278505 bytes，registry與60項父保留PASS，63+21測試（1 skip）；主CI run47276285157在本次研究時仍執行，未宣稱完整驗收。五P0 0001/0002/0005/0006/0007保留。此為可恢復研究候選及查重請求，不作正式來源准入、算法或權威狀態變更。

## 2. 目標頁、異文與機械邊界

- [SSID-11387346 申集第3編PDF](https://upload.wikimedia.org/wikipedia/commons/7/72/SSID-11387346_%E5%8F%A4%E4%BB%8A%E8%AA%AA%E6%B5%B7_%E7%94%B3%E9%9B%86_%E7%AC%AC3%E7%B8%A8.pdf) 零基p25=篇內印頁一一，篇首題《古今說海·就日錄》、說略二十四/雜記二十四，未見作者署名；p26=一二，直接渲染目驗（無另行OCR）：五行支干、三元九氣（本次可視讀法）、專取於日、星禽、易數五方向並列；同頁見岳總卿刊廖氏命書及同年月日時的軍校與趙韓王反例。p27=一三承下論命與祈禱；p31=一七篇末。Commons [SSID列表](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/SSID/1900-1909) 著錄此數字物件為1909集成圖書公司，書端刊記尚未目驗，故年代屬外部目錄標籤，非宋原頁或古原字哈希級裁決；未取得文件字節及完整SHA。
- [四庫《古今說海》卷108受讀](https://zh.wikisource.org/zh-hant/古今說海_(四庫全書本)/卷108)、[四庫《說郛》全覽3受讀](https://zh.wikisource.org/zh-hant/説郛_(四庫全書本)/全覽3)、[識典SK1944目標篇](https://www.shidianguji.com/zh/book/SK1944/chapter/1m18fep72wkz6) 受讀候選；前兩處實際文本為二元九氣、專取於日。四庫說郛題耐得翁。不可將同一傳統的多個轉錄作獨立宋證；識典本尚待細讀，不能替代影像。
- [SSID-12406336《說郛》8 PDF](https://upload.wikimedia.org/wikipedia/commons/c/c3/SSID-12406336_%E8%AA%AA%E9%83%9B_8.pdf) 提取l540–550為三元九氣、專取于日，另有漢帝入關人數及語序差異；零基p47 screenshot失敗，字形及版次未綁。明刊候選[NLC892-GBZX0301015676-297225第27冊PDF](https://upload.wikimedia.org/wikipedia/commons/6/64/NLC892-GBZX0301015676-297225_%E5%8F%A4%E4%BB%8A%E8%AA%AA%E6%B5%B7_%E4%B8%80%E7%99%BE%E4%B8%89%E5%8D%81%E4%BA%94%E7%A8%AE%E4%B8%80%E7%99%BE%E5%9B%9B%E5%8D%81%E4%BA%8C%E5%8D%B7_%E7%AC%AC27%E5%86%8A.pdf) l266–278提取為二元九氣、專取於日，目標p29/30截图失败。相同總物件號GBZX0301015676第14冊297830的Commons館藏描述為天津圖書館、1544陸楫儼山/雲山書院刻本40冊；[全套目錄](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NLC/天津圖書館古籍/05)列第27冊297225，仍需第27冊實際書端及目標頁綁定，不能以他冊圖像替代目標字形。明刊目標頁提取不等於目驗。
- 前向更正先前口頭概括的「元氣數理」：保留二元九氣/三元九氣對立，不作規則歸一；日取用不明指日干、日柱、日支或日上其他變量，未給十神、月令或起運算法，不能據此斷言完整子平法。該段是作者批評命術和同生不同命的論述，非術者教學、案例真實性或預測效力實證。未新增古代獨立見證或傳承邊。

## 3. 著者與相對年代

- [四庫《文淵閣書目總目》全覽](https://zh.wikisource.org/zh-hant/文淵閣書目總目_(四庫全書本)/全覽) 受讀列耐得翁就日錄一部一冊；1441編目層而非當時實物原頁。與既有13ZY文淵閣材料先復用核身份，不重登。
- [俞琰《席上腐談》卷下](https://zh.wikisource.org/zh/席上腐談_(四庫全書本)/卷下) 受讀鐵牛道人敘事末標趙灌園就日録，支持作品及姓號候選、不是引用日取用段。 [《陸楫及其〈古今說海〉研究》第七章PDF](https://irlib.pccu.edu.tw/retrieve/48144/ch7gsweb.pdf) 提取印頁269（l674–686）說明不同叢書題署有宋趙□□號灌園耐得翁、元耐得翁、元虞集；作者據余嘉錫及其他書目判南宋趙氏、名字仕履未詳；並主張說郛七則、古今說海六則由前者節出。p45 screenshot失败，僅現代研究提取文本，傳承假說未由原件獨立重放。不可將趙灌園、虞集等異署直接合併。
- [《五行精紀》受讀](https://zh.wikisource.org/wiki/五行精紀) l193–203 載岳珂序署紹定元年戊子清明（1228），與就日錄「近」刊廖氏命書的說法構成相對年代候選。序日≠刊刻日，岳總卿同岳珂的身份/職名仍須同期資料與原序核實，不能以1228作確定成書或日干法首證。注意岳序借畏影論「日」為譬喻，並非日主機械定義；仍復用已有五行精紀13ZM/14U/15CG影像證據。
- 現行24詞查重請求固定當前checkpoint與manifest，待領取全部根+320分片回執再作同本/異名/版本語義去重。未執行前不宣稱零命中或新來源。既有研究1650/320，Matrix222/222、graph819/581、60 OPEN五P0、core CLOSED不變。NEXT：領取查重結果、優先明嘉靖本原葉與較早說郛底本、岳珂序與職名；並行獨立早期紫微安星原文，無須重覆醫籍或既有原頁。第一階段不終驗。

## 4. 完整查重、年代交叉核對及三項限域候選（2026-12-04）

精確基線 b8f985c6298b51def5fb1bffe54bf5537404c157 / tree c679fb47e2e8c34dd7927037d67471de6565318b；[連續性run47278395650](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47278395650) job144857675339成功，SHARDED原邏輯blob及60項父保留PASS。原治理提交主CI run47276285157已success；本HEAD主CI仍執行，未作全綠宣告。實際全庫回執：

```json
{"query_id":"15FF-R11-jiurilu-song-day-focus-20261204","checkpoint_id":"TW-CHECKPOINT-15FF-R11-XIAOYUN-NANJING-COMMENTARY-ADMISSION-20261204","request_blob_sha":"18eb804836365d33a00e25ef3ab571356fceefe4","registry_manifest_blob_sha":"991afdaeb480edb3dd564b89f402044ccba4012b","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":321,"records":1650,"matching_files":0,"per_term_matching_files":{"297225":0,"就日錄":0,"就日録":0,"就日录":0,"耐得翁":0,"灌園":0,"灌园":0,"專取於日":0,"專取于日":0,"专取于日":0,"二元九氣":0,"三元九氣":0,"二元九气":0,"三元九气":0,"岳總卿":0,"岳总卿":0,"SSID-11387346":0,"SSID-12406336":0,"GBZX0301015676":0,"1m18fep72wkz6":0,"NGJ89241199901659332882":0,"ch7gsweb.pdf":0,"席上腐談":0,"席上腐谈":0},"hits":[],"truncated":false}
```

24詞根及320分片零字面命中、不截斷；不是語義無重複或古籍獨立性結論。實讀[四庫古今說海卷108](https://zh.wikisource.org/zh-hant/古今說海_(四庫全書本)/卷108) l112–118，題闕名、二元九氣、或專取於日；[四庫說郛卷34上](https://zh.wikisource.org/zh-hant/説郛_(四庫全書本)/卷034上) 搜索可見題耐得翁及同段，易數前古今作依、說郛作寓；兩者只分文本承載範圍，不視為兩件宋原本或獨立歷史投票。[席上腐談卷下](https://zh.wikisource.org/zh/席上腐談_(四庫全書本)/卷下) l171實見趙灌園就日録引文，僅支持書名及姓號的交叉見證，不是日取用段的獨立重述。以上三傳文候選限定RECEIVED_TEXT_VERIFIED、physical_glyph_authority=false。

[宋史卷41](https://www.hanyuguoxue.com/zh-hant/book/songshi/41) l87–108寶慶三年（1227）五月壬子記岳珂任戶部侍郎、仍淮東總領兼制置使，與[五行精紀序](https://ctext.org/wiki.pl?chapter=81208&if=en)所載1228岳珂序及就日錄東淮岳總卿刊書敘述可相互支持岳氏身份候選；尚不能由職銜、序年或「近」確定刊年、原始篇章寫成日期。宋史受讀及五行精紀序先復用既有書系，新增URL若有需要另查重；不在此三條計數。[CiNii BB02937659](https://ci.nii.ac.jp/ncid/BB02937659) 劉國忠2009書目及其可能相關論證需另查重，不以付費書或第三方不明授權下載為依賴。1544青海館20冊另見[次級館目874561zf](https://www.guoxuedashi.com/shumu/gj-874561zf.html)（列存就日錄），另待查重，不與天津40冊本合併。本次舊1909 PDF及現代論文重開失敗，保留前次目驗/提取記錄，不新增圖片或版本裁決；不納入本輪三項正式候選。二元/三元原字、宋元古本、日干/日柱/日支作用域、成書與直接傳承仍未裁，不作預測有效性判斷。下一步受限準備器預檢，實際精確回執核對後才能正式准入；60 OPEN五P0、222/222、819/581、CLOSED與第一階段未終驗不變。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three scoped Jiurilu received-text records (Gujin Shuohai j108, Shuofu j34a and Xishang Futan j2 citation); 1653 sources/321 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; no ancient glyph, independent Song witness increment, day-stem rule, definitive authorship/date, direct lineage or predictive validity.
