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


## 2026-12-14 恢复正常研究｜《稗編》卷62轉錄範圍及異文候選

固定基線 99ffef87a6084694cffdead339f2111268976e50 / tree 0c10639aea177219c0ec3c73a55f97b03f93671b。本次只是既有《就日錄》專題的待核轉載見證，不另立作者、術式或宋代獨立見證，不計新增正式來源。R1專題門：實際tree以jiurilu/quyishuo/shuohai及semantic-dedup篩選五路徑，讀本文件完整既有段落與已准入三條分片（古今說海108、說郛34上、席上腐談下）；根registry有《稗編》卷54晝夜刻數，不等於本卷62。初查state及checkpoint、根/manifest的繁簡詞存在性不是393分片全庫查重。先發現《稗編》後回查本專題，證實主要日取用材料已做，拒絕把轉載當新發現；前置門應在外查前執行，本次順序需糾正。工具層一次不當回顯manifest全部欄名，超出預期限幅，非平台容量觀測，後續只返回計數/白名單。

- [唐順之《稗編》四庫本卷62](https://zh.wikisource.org/wiki/稗編_(四庫全書本)/卷062)，網頁l136–138，題「論命術 説海」，與既有《就日錄》命術段明顯重合；受讀作「三元九氣」「專取於日」「山西廖君」「五行精記」。緊接臨安中御街術士之敘事，須核摘錄範圍和來源，不能以相鄰段落直接證同一作者。與[《古今圖書集成》藝術典629](https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第629卷)所題《說海·論命術》對讀，後者受讀「三元九氣」「江西」「五行精紀」，不據近似文字推定直接抄襲路徑。山西/江西、紀/記屬傳文異文候選，待原圖，不以電子轉錄裁字。此一對照僅可能增加明清接受/選編證據，非宋代新術式。
- 再讀既有SSID-11387346零基p26（印頁一二），實際screenshot成功，圖上「三元九氣」「專取於日」「江西」「五行精紀」可辨；文本提取二元的差異不能覆蓋影像。本頁已在12-04目驗，**不計新原頁**。1909年代仍以外部目錄為限。明刊候選NLC892-GBZX0301015676-297225 p30本次screenshot仍不可用；可讀提取文字不算目驗，不改古原字待核。此前三來源ID全部復用。
- [Commons CADAL06063598《稗編》卷62–63物件入口](https://commons.wikimedia.org/wiki/Category:稗編) 類別列170頁，CTP library res6089 書系指浙江大學圖書館四庫影印、CADAL掃描；未核目標葉，不等同明原刻。識典SK1989章1l9o0xtgyfj27本次只見篇首，不能用以確認目標文字。尚需核CADAL物件頁與目標原圖，明清選編來源、同本/異本關係及全部registry查重（可含稗編/稗编、06063598、SK1989、1l9o0xtgyfj27、論命術/论命术、說海/説海/说海、專取於日/专取于日、山西廖君/江西廖君、五行精記/五行精紀、臨安中御街/临安中御街、就日錄/就日録/就日录）。未清重疊前不送正式准入。

結論：以既有《就日錄》為文本主體，本次保留一組轉載異文候選，零正式新增、零新原頁、零新術式。日取用仍不能等同日干或完整子平法；獨立早期紫微安星及宋元日干操作主線優先，暫不擴大此旁證。完整NEXT、69 OPEN五P0、1992/393、Matrix222/222、graph819/581、CLOSED不變。主HEAD 13/14 Actions成功、clean-training-system未完，僅獨立可恢復候選，不改權威或主分支。


## 2026-12-14｜既有候選補核：物件指紋及摘錄邊界（仍待准入）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50、候選前HEAD e3281a7dd9c8b7ec14f8fde05a1c8dd749d790d8。復用本專題已登受讀及此前候選，不新立題、不新增registry。直接開啟[CADAL06063598物件頁](https://commons.wikimedia.org/wiki/File:CADAL06063598_稗編·卷六十二~卷六十三.djvu)，l122–143、l156–162、l187–205：唐順之編、四庫子部類書、浙江大學及CADAL來源標注，170圖，957×1359，5,194,431 bytes，公開頁公布SHA-1 e1651147fc837fe6db602859dde8f07cc5cb392e，2019-12-29上載。這是網站公布的數字替身物件指紋，非本地復算或原葉校驗，與其他四庫替身物件關係未裁。原DJVU連結：https://upload.wikimedia.org/wikipedia/commons/3/3c/CADAL06063598_%E7%A8%97%E7%B7%A8%C2%B7%E5%8D%B7%E5%85%AD%E5%8D%81%E4%BA%8C~%E5%8D%B7%E5%85%AD%E5%8D%81%E4%B8%89.djvu 。web未能取得，容器curl DNS解析失敗；零目驗、零本地hash、未取得目標圖，停止重複探針。

[文淵閣0955冊索引](https://zh.wikisource.org/wiki/Index:文淵閣四庫全書_0955冊.djvu) l110–122 和[文件頁](https://zh.wikisource.org/wiki/File:文淵閣四庫全書_0955冊.djvu)另見荊川稗編（三）、臺灣商務影印系列、624圖；尚未核該冊卷62實際所在及目標圖，不能認作CADAL同一替身或不同古本。

再次核[卷62受讀](https://zh.wikisource.org/wiki/稗編_(四庫全書本)/卷062) l134–141：前有劉虞臣贈序，l136另標説海，l137命術批評與l138臨安術士敘事相鄰，l139另題儲泳辨歲本。故電子承載明確可切出l136–138範圍，但l138沒有另題並不證宋代同作者；l139之子時與歲本論必須獨立歸屬，不可用作就日錄日取用的同作者機制。此為摘錄邊界控制，非新術式、非歲本新專題。仍待目標圖、全分片精確查重及前置語義審核，不更改六權威、NEXT、P0或產品。可恢復候選，未驗收；本輪不把物件頁和相鄰範圍拆計多個成果。


## 2026-12-14｜四承載電子錄文對校及前向勘誤（本節優先，仍待准入）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50、候選前HEAD 9deadd7ef72c188ba0714e3f9ed59fb4d80b6813。本次直接重開四個頁面的目標段，復用既有就日錄專題及既有候選，不另立來源。上文將《古今圖書集成》卷629寫成「江西」有誤，本次實際l270明作「山西」。以下僅記本次電子頁所呈現文字，未核紙本、原圖或電子版本歷史，非古籍定字。

| 電子承載與行定位 | 元數 | 地名 | 書名 | 祈禱議論段 |
|---|---|---|---|---|
| [古今說海108](https://zh.wikisource.org/zh-hant/古今說海_(四庫全書本)/卷108) l118 | 二元 | 江西 | 五行精紀 | 有 |
| [說郛34上](https://zh.wikisource.org/zh-hant/説郛_(四庫全書本)/卷034上) l134 | 二元 | 江西 | 五行精紀 | 有 |
| [稗編62](https://zh.wikisource.org/wiki/稗編_(四庫全書本)/卷062) l137–138 | 三元 | 山西 | 五行精記 | 無 |
| [古今圖書集成629](https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第629卷) l270 | 三元 | 山西 | 五行精紀 | 無 |

四者均有專取於日；兩個後出選編載體共同缺失「以事求用於神」起至「肆欺於其間也」的議論，保留前後命術議論。三元、山西及共同省段形成值得追查的傳文群組候選，不能單憑此斷定直接抄襲、共同祖本或早晚優劣。書名紀/記仍有差別。後出選編的臨安術士段實際連續出現，但不因此證明原作者相同。日干、日柱、日支之區別仍未裁。

另實際核[Commons類別](https://commons.wikimedia.org/wiki/Category:稗編)所列CADAL06063598 170頁、957×1359、4.95MB；物件頁直接重開失敗，故上一節公布SHA-1在本輪未能獨立複驗，不能把它記為本輪已核hash。芬蘭國家圖書館Finna [nelli06_oa.3790000000408811](https://kansalliskirjasto.finna.fi/Record/nelli06_oa.3790000000408811) l19–40列同卷名、中文電子書及全文入口；不證明獨立古本，也不另登此目錄。CTP物件目錄find失敗。未取得原圖，停止同物件重複探針。

本輪一項實質勘誤候選（四承載對校合計一次），零原葉、零正式來源、零新術式。固定主線14/14成功；完整邏輯台帳再讀嘗試遇單次工具調用上限，尚未完成，禁止正式准入。全部69 OPEN、五P0、完整NEXT、六權威及核心CLOSED不變。後續轉獨立早期紫微安星和宋元可定年日干實際操作，不把就日錄外圍持續擴大。


## 2026-12-14｜候選驗收分流與精確查重請求（仍待回執）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50、tree 0c10639aea177219c0ec3c73a55f97b03f93671b，14/14 push CI成功。候選前HEAD 74a9bf9e4f618b2c3f03d33d0e8d216b817fc136，clean-training-system run49278087776成功，僅工程檢查，非史料准入。此前四電子錄文此次實際再開並定位《古今說海》卷108 L118、《說郛》卷34上 L134、《稗編》卷62 L137、《古今圖書集成》藝術典629 L270；核對二/三元、江西/山西、紀/記及祈禱議論段有無均與前向勘誤表相符，復驗不另計新研究。無新原圖。

按R1專題前置門定點檢索當前主線research tree（JIURILU、BAIBIAN、BAI-BIAN、SHUOHAI、SHUOFU、DAY-FOCUS、XISHANG），實讀原正式《就日錄》專題及分片，復用三個已准入ID：EXT-TIANWEN-15FF-R11-JIURILU-GUJINSHUOHAI-J108、EXT-TIANWEN-15FF-R11-JIURILU-SHUOFU-J34A、EXT-TIANWEN-15FF-R11-JIURILU-XISHANGFUTAN-J2。另命中並讀《TIANWEN-15FF-R11-WULAI-SONGLIAN-DEPENDENCY-AND-BAIBIAN-V62-R1.md》，已覆蓋同卷吳萊、王應麟、宋濂等範圍，不能把卷62作新書系；其記錄的段落與此處L137及L270比較須按篇章作用域分開。根已登EXT-BAIBIAN-V54-DIZHONG-YANDU-DAYNIGHT亦非本卷. 仍待全庫回執及所有匹配來源逐一消歧。

本提交只在候選分支原子保存24詞精確查重請求 15ff-r11-jiurilu-baibian-reception-20261214 與該分支專用既有continuity觸發範圍，不動主線請求、不改六權威、不帶草稿觸發進正式主線。未取得精確HEAD回執前禁止宣稱全庫完成、正式准入或增加來源。此項是候選驗收準備，不冒充新增實質學術成果。後續按實際命中及物件身份處理；不再擴大就日錄旁支。

## 2026-12-14｜第一輪全庫回執與截斷糾偏（未准入）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50、tree 0c10639aea177219c0ec3c73a55f97b03f93671b，14/14 push CI成功；候選前HEAD 5d30ba6cc46eeb55cda65fe83a4e796be2690d22。實際continuity run49281697270/job151625902364成功，直接解析日誌：query 15ff-r11-jiurilu-baibian-reception-20261214、request 6151cbf9025d6090cce64fcc75c93a9fb12ddb87、manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193、checkpoint TW-CHECKPOINT-15FF-R11-CHUOGENG-V20-NAYIN-HUAQI-ADMISSION-20261214；PASS/ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，394文件/1992記錄，25匹配文件、返回20、truncated=true。不可把通過視為排重完成。五行精記/紀/纪分別命中2/17/7文件（交疊），造成廣詞噪聲；本輪去掉三廣詞並補卷062、識典章ID、Finna物件ID，保留其餘21詞，24詞總數，limit20。原回執可重放，新請求只在候選分支替換，未改主線。

本輪實讀四個匹配來源文件、按具體來源ID消歧：
- 根 EXT-BAIBIAN-V54-DIZHONG-YANDU-DAYNIGHT 是卷54晝夜刻數，不是卷62論命術。
- 原《就日錄》分片三已准入ID均復用，不再登《古今說海》108、《說郛》34上及《席上腐談》下。
- EXT-TIANWEN-15FF-R11-LIUYUCHEN-XUZHONGYUAN-JICHENG-RECEIVED 已使用同一《古今圖書集成》藝術典629卷不同鏡像，範圍是劉虞臣贈徐仲遠序異署；與本篇相鄰，不能按新網址或同卷計獨立物件，若最終准入應在既有載體上追加篇章範圍證據。
- SONG-FOUR-PILLAR-SOURCE-SHARD 的 CBM1218-371030、NLC511-027032013020324-14397、日本211・182枝0024 均是既有《古今說海》物件，須復用原頁及範圍，不另計。
原回執中目標物件06063598、論命術、山西廖君、江西廖君、臨安中御街皆零字面命中，未證語義零重複。先取得縮窄後不截斷回執，再核剩餘匹配及同一載體身份。其他未回顯廣詞匹配未逐一審定，不得說已審全25文件。本輪是查重與候選驗收準備，零新增實質研究、零正式來源，原影仍缺，六權威、全部NEXT、五P0與核心CLOSED不變。


## 2026-12-14｜縮窄查重完整回執與局部異文補校

主HEAD 99ffef87a6084694cffdead339f2111268976e50、tree 0c10639aea177219c0ec3c73a55f97b03f93671b，主push CI14/14成功。候選前HEAD 22e3ea343f764550f2b73986cbd40deaaf268771。實際continuity run49282733738/job151629462905成功，日誌query 15ff-r11-jiurilu-baibian-reception-focused-20261214，request f5d793ee94c961eccda88fedbc8aff1b5622d268（與固定候選blob實核一致）、manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193；PASS，394 files/1992 records，matching_files=4，truncated=false。四命中恰為上節已逐條核讀的根registry、SONG-FOUR-PILLAR、JIURILU、RETREAT-FOOD-YINGTIAN-ATTRIBUTION分片，故縮窄查詢的命中範圍均已有具體ID消歧。這是完成此次定向字面查重，不替代全部歷史語義審核；原廣詞回執仍保留。同載體《集成》629不得當新物件；《稗編》62目標章的電子承載可能補充，原圖仍缺。候選常規CI在復查時仍運行。

本輪實際重新開啟[稗編卷062](https://zh.wikisource.org/wiki/稗編_(四庫全書本)/卷062) L137 及[集成藝術典629](https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第629卷) L270，核得局部受讀差異：稗編「燭理明之人」，集成「燭理明道之人」；稗編「與造物争功」，集成「與造物爭巧」。這不是繁簡差或單純標點差；既有本候選正文未載此兩異讀，作補充校勘候選。同時兩者都明記同年月日時而境遇反向的故事，屬作者所述反例，不是現代可核實的配對出生資料。兩異文不能裁定古本原字或直接抄錄關係；不從「明道」增字推定作者思想改變。未得影像，本輪不增古本、史料ID、圖譜邊或術式。保存完整查重回執摘要與補校，仍須正式準入合同、適用CI及必要源物件核查，禁止把查重PASS等同正式來源入庫。研究NEXT及核心CLOSED不變。


## 2026-12-14｜影印冊次實圖邊界校正及候選精確驗收

主HEAD 99ffef87a6084694cffdead339f2111268976e50，候選前HEAD d55ea13afa801e9b9220a1d77424eee6fdd20736。本輪直接重核主push CI 14/14成功；候選精確run49284377804/job151635091920成功，另兩clean-training-system成功。候選全庫查重15ff-r11-jiurilu-baibian-reception-focused-20261214，request f5d793ee94c961eccda88fedbc8aff1b5622d268，manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193，394 files/1992 records，四匹配文件；沿用前節已審具體ID，不以CI代替語義排重。魏寧另一候選精確run49276250041/job151607057776成功，僅三匹配文件，已收縮為既有來源之影像定位，不另立早期日主證據；兩者不可混計。

**新定位增量（仍為候選）**：實際點開文淵閣影印[第0954冊第6圖](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0954冊.djvu/6)的3840px圖像入口，圖下954–1，題簽與正文均為「稗編卷四十三」。同法點開[第0955冊第6圖](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0955冊.djvu/6)，圖下955–1，題簽與正文均為「稗編卷八十七」。兩幅均已實際目驗（非僅頁面OCR）；[第0954冊文件頁](https://zh.wikisource.org/wiki/File:文淵閣四庫全書_0954冊.djvu)標876圖、2023×3022像素、104.07 MB、臺灣商務印書館來源。結合冊次先後，卷62應優先在0954冊（卷43起，下一冊卷87起）定位，排除前節0955冊作正常卷62搜索路徑；不宣稱已連續校閱全冊或排除裝訂錯漏。0954冊圖350、400、450的1280px探針均未取得圖，卷62目標葉及山西/江西、燭理、争功/爭巧原字仍未目驗。兩個起首圖未取得原始字節及本地hash，不升格為明刊獨立見證。

本輪僅計一組影印冊次定位候選，非新術式、非正式registry增量；新增0954物件別名需單獨查重，先前四命中定向回執不覆蓋新冊號。停止無效中間圖探針，待可公開定位目標葉後補校；不再擴大旁支，回到宋元日干實際術式與獨立早期紫微安星。主權威及NEXT未改，1992來源/393分片、69 OPEN五P0、Matrix222/222、graph819/581、核心CLOSED不變。僅保存既有候選PR，不合入草稿專用CI觸發範圍。本輪啟動曾不慎回顯完整大型state envelope，造成嚴重輸出超限；這是已觀測的執行失誤，非平台容量改變證據。後續恢復白名單投影、分段核讀，不把這次啟動當作限幅試點成功。


## 2026-12-14｜1581文霞閣刊本跨館物件定位（待准入）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50 / tree 0c10639aea177219c0ec3c73a55f97b03f93671b；候選父 120bdf3234b24845b86bf14af754a1b79f4c1911。本輪優先可驗證原葉路徑，初查實際主docs遞歸tree未截斷，命中本專題、既有JIURILU分片及WULAI-SONGLIAN-DEPENDENCY-AND-BAIBIAN-V62。復用前節同卷語義消歧、原四匹配回執，未把舊受讀、新網站或同一物件拆成獨立文本。原父continuity run49298318288成功、兩clean-training取數時未完；上一輪公式候選c44ab5024b40bb9bf8774458dc72bc69e55d0cdf亦continuity成功、兩clean-training未完。精確主線未變。

1. **國家圖書館實物書目及公開替身**：[館方詳目](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=c904ecc877ab4e409440208797626ab0fDc0MTY10.f79koxzV58MIuDE1PQ3_QSnd9vhhY1Mz2wS5d39W_OM_&page=2&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE1ODElJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNTgxJScgKSA1.Vi9X_85SulJP9VT8mIOCMKyAEycvKEAsI0FaKNDIFtU_) L35–62實讀：309 08047，1581東海茅氏文霞閣刊、120卷60冊、10行20字雙欄白口單魚尾，匡19.2×14.1cm，錄國立中央圖書館收藏及吳正裕號印，列茅坤序及茅一相刻書引。頁面有影像入口、JS與拼圖驗證，不繞過。Commons備份[文件列表](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/Rare_Books_&_Special_Collections,_National_Central_Library/古籍與特藏文獻2) L717–721列08047五個PDF，實讀[第1部分](https://commons.wikimedia.org/wiki/File:NCL-08047_1_新刊唐荊川先生稗編.pdf)1000頁81.09MB、[第4部分](https://commons.wikimedia.org/wiki/File:NCL-08047_4_新刊唐荊川先生稗編.pdf)1000頁82.29MB、[第5部分](https://commons.wikimedia.org/wiki/File:NCL-08047_5_新刊唐荊川先生稗編.pdf)226頁18.97MB的HTML物件描述及相同館號。第3部分詳目本次未能開啟，第4部分原PDF連結開啟失敗，未取得可截圖PDF，不推定卷62在哪一部分。五個數字文件同館藏號不算五本，且未核頁序、卷首、原字及hash。此組僅一項書目及替身定位候選。
2. **傅斯年圖書館另一藏本**：[中研院資源oid3205247](https://digiarch.sinica.edu.tw/digiarch3/content/repository/resource_content.jsp?oid=3205247&queryString=%E8%8D%8A%E5%B7%9D&queryType=qs) L14–34實讀：A 041 345，120卷目錄3卷，1581同版題署、32冊27cm、民國24年11月入館，現藏傅斯年圖書館。與08047館號、館藏、冊數不同，作另一館藏物件候選，不因同版題署確立版片同一或文本獨立。原始資料入口未取目標葉；不把中研院聯合目錄8446332的同書鏡像另計。
3. **東京大學東洋文化研究所殘本及負向取證控制**：[CiNii BC05504939](https://ci.nii.ac.jp/ncid/BC05504939?l=ja) L117–144、163–196實讀：1581序、存74卷22冊，卷62–64具體冊號大木;子部:類書類:26-18、6403780619，10行20字、四周雙邊有界、白口無魚尾、匡18.6×13.4cm。其卷62列存，不等於目標葉未缺；書目明載破損蟲損嚴重及禁閱。不得因1581序而直接與08047的刊本、單魚尾版式合併。僅館藏及可用性候選，不能聲稱新原圖。另哈佛listview drs-54275143搜索摘要指FHCL:28674737，但直開失敗，保留未核線索而不計成果。

主根registry與manifest定向字面初查08047、BC05504939、6403780619、文霞閣/文霞阁、3205247、8446332、A 041 345、28674737、54275143、0954冊均0；根稗編1次為舊卷54，未覆蓋全分片；新詞可能有其他別名，不能宣稱零重複。以同一候選分支原子保存24詞精確查重請求15ff-r11-baibian-1581-holding-identity-20261214，不得以舊查重代替。三組館藏物件/定位候選，零原葉、零新術式、零正式來源、零獨立文本見證；明刊原頁和傳文異字仍未裁，不把年代/館藏直接當宋元日主證明。前兩輪限域候選尚未全部CI結束，不合入、不改六權威、完整NEXT、1992來源393分片、69 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。下輪優先另一路早期紫微安星或真正可取得的目標葉，停止單純擴大書目。


## 2026-12-14｜三藏本限域准入预检（未发布）

固定主HEAD 99ffef87a6084694cffdead339f2111268976e50，候选父 008bd20fb85f090b485301c32044c94c7c201fc0；该候选三项Actions已全部success。再次实际核读三馆目录（国家图书馆08047、傅斯年A 041 345、CiNii BC05504939），确认馆号、卷册及书目版本/序年区别：08047为1581文霞阁刊本，傅斯年同题版32册，东京东洋文化研究所残本22册、卷62–64具体列藏，只有1581序、出版者不明；后者禁阅且白口无鱼尾，不能以序年升格为同版。馆藏物件不同，不能据此计独立文本证人。

精确continuity run49300739821/job151692046533，query 15ff-r11-baibian-1581-holding-identity-20261214，request 298018e0766dc527e84392d717e5f6fe309c8ae5，manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193；394文件/1992记录，唯一命中根registry旧卷54，未截断。该旧条目研究昼夜刻数，不是此三件藏本的身份记录，复用。当前定向查重及已核命中支持三件书目对象的限定预检，不宣称语义穷尽、卷62目标叶、古字或术式裁决。新准入候选分片三条全部BIBLIOGRAPHIC_METADATA_ONLY，physical_glyph_authority=false。预检在原有只读、隔离的R11 sharded runner执行；本次不发布、不调整完整NEXT、不改变五P0、原有69未决或算法。只有实际预检产物与哈希通过后才考虑独立原子发布，绝不合入草稿专用workflow触发设置。

另对其余候选保持证据边界：CADAL与0954影印尚未定位卷62目标叶，本批不入；电子传文、转引和山西/江西等原字仍待核。停止扩大馆目范围，后续恢复独立早期安星及宋元日干操作。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three bounded Baibian holding catalogues (NCL08047, Sinica A041345, Tokyo BC05504939); 1995 sources/394 shards upon admission, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Distinguish 1581 print and 1581 preface, physical holding and textual independence, preserve target folio and glyph uncertainty; no ancient technical witness, lineage, prediction or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operations.


## 2026-12-26｜嘉靖刻CBM1218第27册目标影像补证（候选）

[第31幅原字及册首末界](TIANWEN-R1-JIURILU-CBM1218-371033-JIAJING-P31-DAY-FOCUS-VARIANT-20261226.md)实际打开371033扫描PDF39幅并核截图：第29幅就日录起、第31幅二元九氣及專取於日、第32幅同年月日時反例、第39幅就日録終。旧1909本三元读法及天津297225提取层保留，不重计旧图；未核本册确切1544刊记、版本独立性、古代作者原字或日干机制。CBM1218第24册既有登记，不以册数增加古本票。新24词待验，不更改正式来源或算法。
