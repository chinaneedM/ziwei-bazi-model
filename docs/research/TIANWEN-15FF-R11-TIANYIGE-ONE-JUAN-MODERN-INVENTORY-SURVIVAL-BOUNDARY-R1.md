# 15FF-R11｜天一閣一卷本《紫微斗數》：近現代藏書清查與存續界限（2026-12-15，候選檢查點）

基線 7ef2fe945345e7081e62908ec2e743189068e9a8 / tree d696c18d2e27bbde39d7662d33bb423f74145b2d。精確HEAD三頁共252 runs，251 success，clean-training-system 49510289858仍in_progress，無已知失敗；continuity 49510285331/job152422952599 success，實際SHARDED bootstrap PASS，logical ledger 3c89c03578a3ed38e2b004f0a58f225fed9937a7 / 5707902 bytes。前一陳著/于石post-admission query掃404文件、2023 records、1個命中文件（正是新准入shard），未截斷，request feb2bb6403f9b85f14787ba113f320346bf37c25，manifest dffef72d73b181b142964a8f1ec773e82c332664。69 OPEN含五P0，Matrix222/222，819/581，core CLOSED。沿用同會話已驗證權威綁定，未宣稱所有CI通過。

## A. 清嘉慶歷史藏書條目與OCR異讀
復用[13ZX原專題](TIANWEN-13ZX-SONG-YUAN-NATAL-METHODS-AND-CATALOGS-R1.md) L19、890、912（嘉慶目、千頃堂目及既有明清目錄控制），不是新發現。重新實讀[NAJDA297-0088第五冊PDF](https://upload.wikimedia.org/wikipedia/commons/1/15/NAJDA-297-0088_%E5%A4%A9%E4%B8%80%E9%96%A3%E6%9B%B8%E7%9B%AE5.pdf#page=26) 文字層L739–784，及[CADAL02091205](https://www.shidianguji.com/zh/book/CADAL02091205/chapter/1mjgbyu0vqip2) L537–560：題名一卷、未著撰人、分類天文，後接五星、歷法、算法，術數類另起。PDF文字層作「列本」，CText chapter53988檢索層有嚴重OCR污染；尚不可裁版刻標記原字。實際PDF screenshot index25失敗；不使用圖像自動描述替代原頁目驗。另識典CADAL同書章1lhh0t2d8l3c6與前者屬同數字書ID，不計兩本。CText579466千頃堂卷13搜尋摘要與既有651896條文相合，直接開啟失敗，不計獨立古本。嘉慶目與千頃堂目即便均一卷，仍不證同一文本或直接傳承。

## B. 1996《新編天一閣書目》具體物件與年代張力
[CiNii BA30116518](https://ci.nii.ac.jp/ncid/BA30116518) L108–135、327–349：駱兆平編著、中華書局、北京1996.7、ISBN7101015603、6+7+337頁；32館所藏（聯合著錄，不是32種版本）。未讀目標頁、未取得版權頁。既有根EXT-NLC-TIANYIGE-CATALOG-HISTORY與[國家圖書館普查頁](https://www.nlc.cn/pcab/ztzl/gjpcml/page5/201810/t20181026_173280.htm) 說1995，與CiNii出版著錄1996.7有張力。[臺灣國圖展覽PDF](https://nclfile.ncl.edu.tw/files/201611/d8901320-5119-4f27-8076-2913106e314a.pdf#page=22) 文字層L314–322亦作1996，列遺書、訪歸、進呈校錄及明抄本聞見四部分；實際screenshot index21失敗。保留1995/1996差異，不判為兩版或強行改舊源。後續須核版權頁與目標書名索引，再查原藏與訪歸的各子目。

## C. 2017普查登記目錄範圍與數字化入口
[國家圖書館出版社10247](https://www.nlcpress.com/ProductView.aspx?Id=10247) L73，2017.4前言：2013–2015逐冊普查，18163條古籍數據，舊《新編》僅限范氏原藏，普查涵蓋其後新增藏品。其藏書史前言與上述既有國圖頁同文，復用而不增加獨立見證；新價值在確認普查本入口及與舊目之範圍差。2017登記目錄全文目標行仍未取得。兩種目錄不得相互替代。
[東華理工大學圖書館2025-06-04公告](https://lib.ecut.edu.cn/00/c8/c2242a131272/page.htm) L46–59轉自天一閣公眾號，說明2025-05-18公開平台增圖及可免註冊檢索；[館方平台](https://gj.tianyige.com.cn/) 本次實際開啟只返回無可讀行的首頁，沒有執行有效書名查詢，不能聲稱零結果或藏本亡佚，不繞過登入或猜測物件ID。現代目錄中某書缺項也不能獨立證明亡佚。光緒見存目、民國內編檢索僅返回非目標書頁或其他館目，未完成全目核讀，不作陰性結論。

## D. 前置查重、研究取捨與續接
實查基線遞歸tree及兩史綱/atlas/根registry/state，文件名TIANYIGE等命中六既有相關路徑；核讀13ZX目錄相關段、ZIWEI-SHIQIE-TIANYIGE-HISTORICAL-HOLDING-LINEAGE、15FF-R11-GEFENGNIAN-TIANYIGE、TIANYIGE-SHAN2876、ZIPING-YUANYUAN等，已知館方入口受阻及鏡像身份不重計。BA30116518、7101015603、CADAL02091205、1mjgbyu0vqip2、579466、d8901320-5119-4f27-8076-2913106e314a、Id=10247、c2242a131272在上述三史綱/13ZX/根/state未命中；根有新編書目舊記載（已登記來源），待全庫查重，不稱新來源、不送准入。候選為現代館目定位及跨時段存續檢索路線，不是古代紫微術式。未新增獨立原葉、實際安星機械或日干操作證據。日干主線本輪公開查詢回到已知《三命通會》〈論年月日時〉與既有研究，不能作宋原證。避免再重複外圍探針；下一波轉實際可定位的早期安星或宋元日干術式。所有NEXT、五P0及未決保持，權威統計不變。本輪研究候選2項（現代書目具體定位、普查範圍對照），未達高複雜5–10參考下沿；例行CI與重查不計成果。


## E. 2026-12-15 前向回執：全庫查重完成，未作正式准入
精確基線 b0588e40113b2f391008b70b2e73a539570939a2 / tree 6bb390e792453f913af66bed25210dd520477c84（8559 entries，未截斷）。該HEAD actions API本次返回14 runs：13 success、clean-training-system 49511716425 in_progress，未宣稱全綠。continuity run 49511716445/job 152427902634 success；SHARDED重建logical ledger 3c89c03578a3ed38e2b004f0a58f225fed9937a7、5707902 bytes，匹配view；其餘五實體blob匹配tree。R2 view記錄2023來源、403分片、69 OPEN含五P0、222/222、819/581、core CLOSED；完整NEXT從state取出，未改動。

同一checkpoint TW-CHECKPOINT-15FF-R11-CHENZHU-YUSHI-ADMISSION-20261215；query 15ff-r11-tianyige-one-juan-survival-boundary-20261215；request blob 68c60731b7bab01fc1100c09929d2db2040710bc、manifest dffef72d73b181b142964a8f1ec773e82c332664。CI結果 PASS，ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，404 files / 2023 records，1 matching file，truncated=false。十二詞中僅「新編天一閣書目」在根registry命中；其餘十一詞（包括BA30116518、7101015603、CADAL02091205、1mjgbyu0vqip2、579466、d8901320-5119-4f27-8076-2913106e314a、Id=10247、c2242a131272及另三繁簡書名）未命中。實查根記錄 EXT-NLC-TIANYIGE-CATALOG-HISTORY（官方近現代書目史），原已載1995說及嘉慶、光緒書目整理史；不另立同一官方藏書史來源。字面零命中非語義零重複，既有D節語義查重保留。

候選處置：BA30116518僅為1996出版物著錄定位；2017出版社10247僅為普查範圍與前言；二者不證一卷本現藏或亡佚。台灣展覽PDF文字層不替代原頁，CADAL兩章同物件不作獨立古本，CText579466仍只見檢索摘要，東華理工公告屬轉載而非新增古代證據。本輪另以「新編/新编天一閣/阁書目＋紫微斗數/数」「天一閣＋見存書目」「普查登記目錄＋紫微斗數」公開檢索，返回舊嘉慶目CADAL兩入口及其他不相關內容，未取得1996或2017目標頁；不是對全目有效查詢，不據此裁亡佚。此前候選保持待准入，沒有重計兩項舊候選。

日干支線公開檢索回到《淵海子平》〈論日為主〉、珞琭子徐注及宋濂〈祿命辨〉等已研究材料；核tree既有15FF-R11-SONG-LIAN-LUMINARY-AND-COMBINATORIAL-BOUNDARIES、15FF-R11-LUOLUZI系列，不以同一文本新網站冒充宋元獨立術式，不新增來源。本輪為既有候選查重回執與邊界確認，實質新研究單元0，未達目標，不以啟動、查重、重試或提交湊數。未完成正式准入及主CI，全部NEXT、五P0及權威統計保留；下一波優先可定年獨立早期斗數安星和宋元日干操作，而非繼續重搜本館目。
