# 天問15FF-R11｜破軍月時、明代通書與朝鮮編纂史六項限域准入準備（2026-12-06）

基線 c7454c878dd1393920231dce50af14326b3807f8 / tree b6940767f70265e1f6eb372ea92b3a0859f9fea5。精確continuity run47645534318/job146069482079成功；實讀SHARDED bootstrap PASS（邏輯ledger cc1045ddd0622bd51938a826aedaa4c26fd3d583，4547878 bytes），registry1715/338 PASS。19/20 Actions success，主CI運行，未稱全通過。state1.1648.0，62 OPEN五P0、222/222、819/581、core CLOSED。只讀預檢候選，未正式入庫。

## 1. 本輪重新核讀的六個限定作用域

1. [三天秘法月建用時天罡例訣](https://www.shidianguji.com/zh/book/7577278733665435657/chapter/1lysw7leqtnvy) l6–10：正月十八午例戌起、破軍戌、天罡所指亥；不把東晉題署當成確切成書年代。
2. [道統大成](https://www.shidianguji.com/zh/book/CADAL01032868/chapter/1me8t5ah1gnjq) l382–386：太陽過宮與中氣不必同時，五月午過宮例艮八及九宮飛序；與前者十二辰算法分開。未裁精確印年、未過宮完整算法、原字及天文時界。
3. [類編曆法通書大全卷16](https://www.shidianguji.com/zh/book/SDZJ0731/chapter/1lcugy5t5h5og) l355–367：正月丑時巽四破軍，九星次序及三吉中宮；僅新增卷16篇章受讀範圍。復用 EXT-LIBIAN-LIFA-TONGSHU-DAQUAN-SHIDIAN（卷1）、EXT-ZIWEI-LEIBIAN-LIFA-TONGSHU-CADAL02094403、EXT-NLC-LEIBIAN-LIFA-TONGSHU-MING-VOL1、EXT-NLC-LEIBIAN-LIFA-TONGSHU-JIAJING30-1551。不得把同書異卷或網頁當新增獨立古本。既有1551年卷1原頁不轉授卷16目標葉。
4. [正祖實錄1795三月十六日](https://sillok.history.go.kr/id/kva_11903016_002) l108–135：國編官網漢文記十門二十二編及命印頒，太白山42卷53b、國編影印46冊567。這是官方編纂/刊頒事件，不是目標技術葉。
5. [奎章閣GK04984_00](https://kyudb.snu.ac.kr/book/view.do?book_cd=GK04984_00) l241–259：木版本，22卷10冊，11行20字及乙卯刊印雲觀藏板，區別此前NLK石印本線索。館目級，不給原葉權威。
6. [弘齋全書卷184](https://zh.wikisource.org/wiki/弘齋全書/卷百八十四) l188–192：正祖題署的編纂說明明載參合協紀辨方、象吉通書。工作層級關係，非具體〈斗臨時方〉直接抄錄裁決；保留後續圖譜證據分層審核。

## 2. 查重及保留邊界

四次查重均固定舊checkpoint TW-CHECKPOINT-15FF-R11-SONG-COUNTERWITNESS-BALANCE-ADMISSION-20261206、manifest 9702762782a913274a4ccecfd14a64c5a5c487db、339文件1715記錄、PASS、無截斷。
- 破軍月時初查：a688f7fa6f1fb341adb531709115a84da12186a2 / run47644051408 job146064797073，request41512d32f88a7c945b44c65b3f0f56ecc945f60d，僅選擇紀要命中15BQ。
- 時界查重：779efc79835718e041f5a956cbad8d5db74ef92a / run47644719611 job146066885117，requestf101e7b6fcd9b517bdddbd94893ac531cc000222，復用15BQ/15BR，三天秘法與道統大成精確章ID均零命中。
- 朝鮮/天心查重：11f45ce9cf18bc33d7a2ebb4200f4c0c4bcd6808 / run47645119084 job146068156836，request007aaf1b8f109c29d790748df127fd4140ab2e75，協吉通義唯一命中13ZU的1797試講政策，非1795事件/木本館目。
- 現行明通書/朝鮮查重：c7454c878dd1393920231dce50af14326b3807f8 / run47645534318 job146069482079，request0ec10956c976948e2e222fd850fd7345a65e103e；root、13ZU、15A、15AY四件命中。已讀相關條目；15A/15AY皆1791改革來源，復用而不重計；root SDZJ0731是卷1夜子隔界，卷16為新篇章而非獨立古本。GK04984_00、1795精確事件ID、弘齋全書、卷16精確章ID均零命中。通用準備器重放現行第四次請求，前三次回執只作歷史核對，不冒稱當輪重跑。

不登記選擇紀要已入庫的同一上編傳文、兩館目、AKS及2014論文；NLK石印PDF原頁未取到，不將OCR提升原刻。其他三光正炁、別章及館目候選保留在[連續研究文](./TIANWEN-15FF-R11-DIPPER-POJUN-MONTH-HOUR-NINE-PALACE-REPLAY-R1.md)，此次不全納。先正式限域六項：五受讀一館目，預計1721/339；無獨立古本票數增量、無原字裁決、無紫微直接傳承或演算法缺陷，保留62 OPEN五P0。TRANSMISSION_IMPACT=NONE（此處僅來源准入，工作層編纂聲明待圖譜按證據類型審核）。非廣度終驗。

## 3. NEXT

先完成同一準備器精確sharded preflight、核實受限delta與遠端發布；其後優先查現有NLC嘉靖30年及其他明刊本卷16，定位奎章閣木本卷七原葉，並分開圖譜編纂證詞與篇章同文。停止將相同候選反覆登記。排盤核心不重開。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: six scoped Pojun and Joseon Tongshu records (five received-text passage/event/compilation records, one first-party holding catalogue); 1721 sources/339 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse known Ming vol1 and Korean sources; no original glyph, independent ancient copy increment, direct passage lineage, natal algorithm or predictive validity.
