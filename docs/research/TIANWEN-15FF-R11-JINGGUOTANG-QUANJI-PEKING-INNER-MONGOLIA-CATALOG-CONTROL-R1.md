# 15FF-R11｜經國堂六卷斗數本：北大李氏書目與內蒙古藏本候選（2026-12-08）

基線 f1d76d3ffbf7e5b2dd9b7b900082b22998c6ced5 / tree 02c17fad3d125a30819b9eea49cf1ace21c1a184。精確HEAD 19/20 push Actions success、clean-training-system 47984190342 in_progress，相關開放PR0。[continuity 47984190148/job147200478080](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47984190148/job/147200478080)實際同HEAD SHARDED bootstrap PASS、ledger 22792e3e38c3756565ca3ef49f898511a3bb9a57/4761166 bytes、父63/63、registry1748/348、R2 view6848 bytes PASS。五非ledger bindings、storage、parts tree及view同本會話已核1.1661.0；復用此前已核manifest、五P0及治理約束，未本地重新組合全部台帳；不宣稱主CI已成功。Matrix222/222、graph819/581、63 OPEN五P0、core CLOSED。

## 一、不同於舊入口的定點書目線索

本輪先檢索可免費閱覽的獨立明清刻本；1581捷覽、南陽堂、東洋文庫VII-3-157及1870明經閣均為已知物件。東洋文庫第三方入口[105幅說明](https://sndmp.com/library/quanji)明稱原館影像、不轉錄全文且未確認影像再利用授權；點原館TOYO_1646查看器失敗。與15AJ既有105幅、100張筆寫本記錄一致，不作新物件或再次下載探針。明經閣一簑古523.5-J562b的第三方售賣／目錄線索與既有登記相近；無新原葉，不取付費件。

真正新增至本輪專題的線索為[《北京大學圖書館藏李氏書目》中冊 SSID10495577](https://upload.wikimedia.org/wikipedia/commons/3/33/SSID-10495577_%E5%8C%97%E4%BA%AC%E5%A4%A7%E5%AD%B8%E5%9C%96%E6%9B%B8%E9%A4%A8%E8%97%8F%E6%9D%8E%E6%B0%8F%E6%9B%B8%E7%9B%AE_%E4%B8%AD.pdf#page=86)，實際取得PDF提取l6891–6948：第86數字幅（提取印頁83），術數類列「新刻合併十八飛星策天紫微子數全集六卷」「清經國堂刻本」。零基85截图實際失敗，未直接核讀原印字；「子數」可能為題名異文或目錄／提取誤字，勿靜默改成斗數。底部提取另有冊數及李氏書號，但未可靠建立與上欄一一對位，故不把李8716或其他附近號碼指派給該書。文件詳情頁亦無法取得；無PDF字節／SHA、無館藏當前索書號或目標書原葉。

[國學大師1629596oa](https://www.guoxuedashi.com/shumu/gj-1629596oa.html)實際搜索返回同全題、六卷、清經國堂刻本，標中國古籍總目、北京大學圖書館。[906629cl](https://www.guoxuedashi.com/shumu/gj-906629cl.html)另列「新刻合幷十八飛星策天紫微斗數合集六卷」、清經國堂、內蒙古自治區圖書館、四冊；[483071c](https://www.guoxuedashi.com/shumu/483071c.html)簡題紫微斗數六卷清經國堂，無館藏字段。三者是次級書目入口，均明示只提供館藏線索，未取得目標書影像；1629596oa與李氏目錄同物件可能性高，不計兩古本，483071c不能僅憑簡題再增加第三館藏。

|候選版本層|題名／卷冊|目前可證範圍|
|---|---|---|
|北大李氏目錄|十八飛星策天紫微子數全集六卷；清經國堂|後出目錄PDF提取；次級總目轉錄相合|
|內蒙古圖書館候選|十八飛星策天紫微斗數合集六卷四冊；清經國堂|次級館目，原館記錄和原書未取|
|既有1870明經閣|十八飛星策天紫微斗數全集六卷|已登記確年及有限封面，非經國堂日期|
|既有清經綸堂等|另題全書及其他作品|不同堂號與書系；不因近形堂號合併|

現代網文曾將經國堂列入全書而非全集的坊刻列表；這種概括不能代替上述具體題名，也不能據此認為所有經國堂本皆同一作品。相同堂號、卷數亦不能證同一板片、刊年或冊次裝訂；全集／合集、子／斗的真實原字及目錄相依性保留待原件。新線索只有清代寬泛斷代，未取得1581以前可復算安星原葉，不能以清刻推定明代祖本或術式。

## 二、現行全庫查重及停止點

上一請求 acd6feaad5655e73145c2d75a4a72a476c4c0f8c 在本HEAD continuity實際PASS，349文件1748記錄、3命中、無截斷，仍為蘇繹、池師惠及現代研究既有三分片，無新增。此次以同一checkpoint TW-CHECKPOINT-15FF-R11-NANYANGTANG-BUREAU-EVIDENCE-REVISION-20261208、manifest 98f67e8425dd8a12ee2e420f38b1d49d5908c190 新發16詞查重請求，覆蓋兩候選及已登近鄰版本，待精確HEAD回執。有限史綱與13ZP/15AJ字面未見經國堂、SSID10495577，不等於全庫語義無重複。下一步先領查重，若已有登記即復用；若候選可確證原館索書號再評估限域書目准入。不為次級條目反覆建立發布器、購書或擴大同樣搜索。無新正式source、獨立古本票、圖譜、風險、Matrix、算法變更；TRANSMISSION_IMPACT=NONE，不終驗。

## 三、2026-12-08｜正式查重回執、舊證復用及內蒙古原館目定位

精確基線 a05b034c7079acb30234b3f097a7c0dcaba89b4e / tree ee2ed116f7c69c774d9fe323c40cd96cbeea87e9；19/20 push Actions success、主CI47984956341仍運行，相關開放PR0。[continuity 47984956395/job147203040160](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47984956395/job/147203040160)實際同HEAD SHARDED PASS、ledger 22792e3e38c3756565ca3ef49f898511a3bb9a57/4761166 bytes、父63/63、1748/348 registry及6848 bytes R2 view PASS。五非ledger bindings、storage、parts tree及view與前輪已核相同，五P0保留；未本地重組台帳。state1.1661.0、222/222、819/581、63 OPEN五P0、core CLOSED。

全庫實際回執：query_id=15ff-r11-jingguotang-quanji-pku-inner-mongolia-20261208；request blob a866efd5eac720f49f83092c33b7c8bab7237af4；checkpoint TW-CHECKPOINT-15FF-R11-NANYANGTANG-BUREAU-EVIDENCE-REVISION-20261208；manifest 98f67e8425dd8a12ee2e420f38b1d49d5908c190；PASS / ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY / 349 files / 1748 records / matching_files=2 / truncated=false。16詞逐項：經國堂0、经国堂1、10495577 1、1629596oa 1、906629cl 0、483071c 0、李氏書目1、李氏书目0、紫微子數1、紫微子数0、紫微斗數合集0、紫微斗数合集0、TOYO_1646 1、Ⅶ-3-157 1、VII-3-157 1、J562b 1。

已實讀兩命中權威文件及舊准入專題：
- [SIX-JUAN-ZIWEI-CATALOGUE分片](TIANWEN-15FF-R11-SIX-JUAN-ZIWEI-CATALOGUE-SOURCE-SHARD-R1.json) blob 5aa64ce11da472f4fbf876ce77e5c72f5174696c，EXT-TIANWEN-15FF-R11-PKU-LISHI-SSID10495577-JINGGUOTANG 已登SSID10495577、1629596oa及「子數」疑字。[2026-12-02正式准入回執](TIANWEN-15FF-R11-SIX-JUAN-ZIWEI-CATALOGUE-BOUNDARY-ADMISSION-R1.md)確認12月2日已正式發布；同報告已明列內蒙古906629cl待一手館目，**前節所謂真正新增線索須更正為既有資料的重見，而非新發現**。此次不重複增加史料、候選或古本票。
- 根registry blob ea2ab50479450c39ce3fc7a00ea91cd713bf4a60：EXT-TOYO-BUNKO-ZWDSQJ-VII-3-157、EXT-KOSTMA-TOYO1646-ZIWEI-QUANJI-MANUSCRIPT、EXT-SNU-ILSA-MINGJINGGE-ZWDSQJ-DIGITIZATION-DERIVATIVE全數復用。零字面命中的906629cl不等於語義新件，舊報告已留線索，故不准入。

本輪新增有用定位為2015年《內蒙古自治區圖書館古籍普查登記目錄》的可核現代書目。實讀[國家圖書館出版社7476](https://www.nlcpress.com/ProductView.aspx?Id=7476) l53–71：ISBN 9787501355679，2015-06-30出版與印刷日期，收五千三百餘種，列普查號、索書號、題名、版本、冊數、存卷，正文始1、書名筆畫索引始607。[CiNii BB19303676](https://ci.nii.ac.jp/ncid/BB19303676) l117–155、169–185 同ISBN、2015.5、759頁、四館著錄。出版方6月與CiNii 5月不同，保留現代目錄版本日期差，不賦予目標古書。2004《內蒙古自治區線裝古籍聯合目錄》是另一部聯合目錄，不能替代2015普查項。906629cl重開返回不可訪問，搜索提取仍見清經國堂六卷四冊及內蒙古館名；未得2015目錄目標條、普查號、索書號或目標古書圖，不購買目錄或猜原館號，不宣稱2015目錄一定包含該書。國圖古籍普查及智慧化服務平台屬可核目錄入口，並非本次目標命中。

本輪完成歷史索引的前向糾錯與查重，不再對北大SSID10495577、1629596oa、906629cl及已登東洋文庫/明經閣循環搜索。待有真正新一手條目或原葉才重啟。無新增正式來源、圖譜、風險關閉或算法。NEXT：優先早期可定年實際術式與獨立原頁，不以旁支目錄數量充當歷史覆蓋。TRANSMISSION_IMPACT=NONE。
