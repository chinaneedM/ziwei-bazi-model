# 15FF-R11｜奎章閣明經閣本公開原文入口定點取證（TW-OPEN-0006）

2026-12-08 基線 6903e6661f23d10aa2052ee5dbaae49ddadcd86d / tree 0a737060f0ec7e905d945895ac2c6358b9c502b4；精確HEAD 19/20 push Actions success、主CI47985474716仍運行，無相關開放PR。[continuity 47985474714/job147204745832](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47985474714/job/147204745832)實際同HEAD SHARDED bootstrap PASS、ledger 22792e3e38c3756565ca3ef49f898511a3bb9a57/4761166 bytes、父63/63、registry1748/348、6848 bytes R2 view PASS；五非ledger bindings、storage及parts tree同1.1661.0，manifest 8ca135a7ce7ca976852c0aa3d329178620602071、21片、五P0保留。沿用精確CI重建而非本地重組，不宣稱主CI已完。222/222、819/581、63 OPEN五P0、core CLOSED。

## 先去重、後定位

先查根registry既有EXT-SNU-ILSA-MINGJINGGE-ZWDSQJ-DIGITIZATION-DERIVATIVE、EXT-HANYANG-MINGJINGGE-ZIWEI-QUANJI-V4-1870、EXT-AKS-SILLOKWIKI-HANYANG-MINGJINGGE-ZWDSQJ-HOLDING，實讀[原SNU證據JSON](ZIWEI-MINGJINGGE-SNU-PHYSICAL-COPY-PROVENANCE-R1.json)。既有v1明經閣1870牌記與v4 0001–0005目驗，**未得五凶神目標頁**；同館Pduola、Scribd、Shenjige等為同源掃描，不重計。原官方通用list入口GitHub runner34176383486 TLS reset，保留該限制。本次不再訪問CAPTCHA、付費預覽或同源鏡像。

真正具體的定點入口：[首爾大學奎章閣古圖書SIC0105](https://kyudb.snu.ac.kr/book/list.do?book_cate=SIC0105&mid=GDS)實際讀l319–327、356–369，館方列飛星策天紫微斗數全集、書號一簑古523.5-J562b-v.1-6、陳博(宋)著、木版本、1870；[SIC0206](https://kyudb.snu.ac.kr/book/list.do?book_cate=SIC0206&mid=GDS)搜索索引同一書號、原文影像標記。這是既有藏本的第一方定位，不增獨立古本。陳博為館目原錄，不自行改為陳摶或證真撰。實際開啟SIC0105網頁，詳細信息/中國本控件連結在文本層指向通用登錄項，圖像部分顯示Loading，沒有直接可讀目標葉或書件ID；不將該控件當已取得影像。容器直接curl該確切URL域名解析失敗。

## 只讀單頁取證

新增一次性workflow .github/workflows/research-snu-mingjingge-official-list-r1.yml，僅取已實見的固定公開分類URL一次，HTTP timeout18秒、上限1.5MB、job3分鐘，contents:read，不抓全書、不猜ID、不登入、不下載圖像或穿透訪問限制。保存HTTP/傳輸結果及HTML實際字節摘要；若目標書號/題名可見，只輸出最多12段目標行上下文，不保存整個頁面或會話資料。三日artifact，實際回執尚未領取，不能聲稱已獲影像。若公開HTML包含可確認的詳細書目/原文路徑，僅依官方已發出的鏈接續查；若傳輸失敗/動態壳/登錄要求，保留現有原頁未得結論並停止此路徑。

## 考據作用域

TW-OPEN-0006仍OPEN；優先核同治本卷四五凶神上五刻屬昨夜與南陽堂上五刻屬昨夜亥時是否同文，前者即使有前夜分派也不自動等於亥支。既有HPA-ZDATE-006候選、紫微與八字獨立換日、歷法政策及所有五P0保持。此次沒有新原頁、正式來源、譜系邊或算法改動；不以館目年份裁定宋明術式年代。TRANSMISSION_IMPACT=NONE。NEXT：讀精確取源run實際receipt與目標行片段，成功才續定點，不重試已知障礙。

## 實際取源回執及退役

固定HEAD 2f707acefefa35f00e7838920f0bb56f4d8822ce / tree c27d528cbcca9804fc44ba448e7ed7e137044869；[取源run47986202925/job147207154575](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47986202925/job/147207154575) completed/success，實際日誌JSON回執為 TRANSPORT_ACCESS_BOUNDARY，detail=<urlopen error [Errno 104] Connection reset by peer>。artifact16134404322（367 bytes，僅回執）已列出，未下載其ZIP，不宣稱獨立驗算artifact；回執來自實際job日誌。**工作流成功僅表示錯誤已受控記錄，並非取源成功。** HTTP回應、HTML目標片段、原頁圖像及其hash均未得到。此結果與此前通用list TLS reset相容，已具體排除本輪確切公開分類URL的取證可行性，不證館藏不存在、館方沒有圖像或所有讀者均不可訪問。此提交刪除已消費的只讀臨時workflow，保留Git歷史及上述回執，不重跑。

另實讀精確HEAD part-0001中TW-OPEN-0006的values：P0 OPEN、範圍ZIWEI_HOUR_BOUNDARY、缺獨立物理版本對讀/時刻坐標機械映射/流派範圍/可重現候選盤；closing criteria要求來源作用域、可重放規則及候選並列。舊字段原錄「海/子版本穩定性」不在此次靜默修改。南陽堂亥時字與《全集》昨夜受讀仍須分層，不將此館目作直接亥字旁證。正式權威、風險計數、產品及圖譜均不變。下一輪停止重複奎章閣URL及同源預覽，轉其他可公開取得的獨立原頁或早期子平實際術式。
