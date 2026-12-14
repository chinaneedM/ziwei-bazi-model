# 15FF-R11｜《玄藪》先後勇、勇將與現代火鈴參照差分（候選）

2026-12-14，主HEAD 99ffef87a6084694cffdead339f2111268976e50，tree 0c10639aea177219c0ec3c73a55f97b03f93671b，14/14 Actions成功；候選父 32549c8b5233adc5149621c93cc7dee1f0a1d95a / tree a7dad0b13255e0f1ef9b1443fd826d2947a97d9a。候選continuity run49295494459/job151673664014成功，兩項clean-training取數時仍運行。沿用同會話精確主HEAD恢復，不重新聲稱本地重建台帳。

## 1 上一批前向去重勘誤
實取日誌：query 15ff-r11-yeolha-wushan-hajae-transmission-20261214、request 7bfc1dcbd5fa651c7661e37cccc804e21e33692b（固定blob已核）、manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193；394 files/1992 records、24詞、2 matching files、truncated=false。
- 實讀JOSEON-OSAN-DIARY-CANDIDATE-SHARD-R1及其BOUNDED-ADMISSION：K3-631目標圖已在2026-12-11目驗，弟崇德、心地不明、火書均已記錄；EXT-TIANWEN-15FF-R11-JOSEON-AKS-K3631、EXT-TIANWEN-15FF-R11-JOSEON-SKKU-SEO-OSAN及EXT-TIANWEN-15FF-R11-JOSEON-AKS-OSAN-WORK復用。前批五山後文「新增」撤銷一個候選單元，不能以新轉載或新會話再計；不改正式舊記錄。
- XINGMING-HAJAE-ZHAODAN-COMBINED-CANDIDATE-SHARD-R1命中EXT-TIANWEN-15FF-R11-HAJAE-NATIONAL-ARCHIVE-CM00055930，原抄5冊/國譯4卷早已登記。前批導航也屬重複，原先未計單元，維持0。
- 熱河相關詞零命中；本輪確實再次讀成均館 [燕行錄](https://kcer.skku.edu/front/book/bookList01.do?bookId=YHR201312&recordId=2013120201_015) L375–380及維基卷12，確認所述術名與兩完整四柱，同作品不同入口不作獨立證人。保留前批一組晚期接受史候選，非早期安星、未准入。
- 另實際網搜回返《察微纂要》p6及4757目錄p59；核已存在CHAWEI-ZUANYAO-BUTIANGE-RETRIEVAL-NEGATIVE-CONTROL、14J及ZHAODAN-QINXING專題。4757頁[掃描替身](https://upload.wikimedia.org/wikipedia/commons/b/b7/CNTS-00047978965_4_%E5%8C%97%E4%BA%AC%E4%BA%BA%E6%96%87%E7%A7%91%E5%AD%B8%E7%A1%8F%E7%A9%B6%E6%89%80%E8%97%8F%E6%9B%B8%E7%9B%AE%E9%8C%84_-_%28%E5%B9%B7%29%E7%BA%8C%E7%B7%A8.pdf#page=59) L2612–2614同目，零基58截圖不可訪問；原頁已有14I證據，復用EXT-TIANWEN-14I-NLK-CNTS-47978965-ZHAODAN-P59，不重計或聲稱本次目驗。察微為既有星官歌誤分類反例，未見新原葉。此段勘誤/例行回執不計新增學術單元。根因：前置只讀舊候選而漏對應正式准入文件；以實際tree的BOUNDED-ADMISSION與來源ID交叉核，不以root零命中為排重。

## 2 先後勇與正馬：同一組年支起點未必同一最終安星
實際篩固定主線tree的XUANSOU、YONGJIANG、HUOLING、HUOXING、TIANMA、ZHENGMA等題名，讀14W及四個XUANSOU專題（方向、輔星、動態反射、六標籤），未見本組同一差分。14W原影EXT-TIANWEN-14W-NLK-XUANSOU-CNTS-00047968254-SCAN、目錄及乙亥字盤例全部復用。直接重開2015[中天太極紫微數秘訣](https://ekachai.pixnet.net/blog/posts/11365237316) L12–20、81–93，受讀給先後勇火鈴別名與年支四組：
寅午戌丑/卯/申；申子辰寅/戌/寅；巳酉丑卯/辰(戌)/亥；亥卯未酉/戌/巳（依次先勇、後勇、正馬）。原影PDF本次直接開啟失敗，括號戌是否編者校補、辰是否原字、此節是否另含時移，都未裁。電子受讀不獨立物理古本。
讀精確主HEAD src/fortune_training/ziwei_chart/auxiliary.py blob4166938ca10aea77455e645025b1a6d4fb5930f6 L62–99、236–245：當前已驗收文墨兼容天馬表及火鈴子時起位，兩曜各加時支序。年支正馬表12/12同值，先勇位置與現行火星子時起位12/12同，後勇取辰時9/12同、取括號戌12/12同。此只比較名義對應和子時起點，不能據此認定古法亦加時。
條件反控制將古表視為最終年支位置、現行表加時，枚舉12年支×12時支144組：後勇取辰時兩星皆合9、僅火3、僅鈴3、皆不合129；取戌時皆合12、皆不合132。兩個讀法都不能直接證明現行最終星位與古法一致；原表若實為起點、另有時移，則需具體古文或盤例驗證，不將條件模型當古法結論。正馬與火鈴作一組參照候選。

## 3 勇將月表與先勇火星：同名/別名的輸入類型控制
同一受讀L93另外列勇將（又稱火星、大殺）正戌二巳三午四未五寅六卯七辰八亥九子十丑十一申十二酉。12個月位置恰為12支置換。其與先勇的同名火星解說存在輸入參照不同；不能直接等同現行火星或以固定別名消除古法獨立項。實際JS遍歷年支×普通月×時支=1728組；假設勇將月表為最終位置，對比現行文墨火星(年支起點+時支)，相合144組（每月12組），相異1584組。這是兩個形式函數的差分，不是實際出生盤機率、不證同源或規則優劣。未確認原頁、是否別名重疊或同物異稱的上下文；不增星曜、不改算法。作第二項候選。

## 邊界
兩項新的條件差分候選（非原頁、非獨立早期原本），另上一批計數撤銷一項；晚期接受史候選僅存一組。本輪新24詞定向查重及本筆記同樹保存，尚待實際回執、語義審核、原葉及正式准入。既有乙亥字/玄藪物件及五P0、69 OPEN、完整NEXT、CLOSED、1992/393不變。未達5–10參考目標：主要因重複排除、獨立物件原頁受阻；本次不將重查目錄、勘誤、同一公式子步拆計。下一批優先獨立安星原頁和宋元日干運算，不再循環同源電子轉錄。TRANSMISSION_IMPACT=NONE_PENDING_ADMISSION。


### 2026-12-14｜定向查重完成回執（不新增實質成果）

候選HEAD c44ab5024b40bb9bf8774458dc72bc69e55d0cdf 3/3 CI success；實讀continuity run49299818524/job151688847641日誌，query 15ff-r11-xuansou-yongjiang-fire-bell-reference-20261214，request 6536e94d27ecdef70fd731f90da664a04da79665（固定blob一致）、manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193，394 files/1992 records，3 matching files、truncated=false、PASS。三分片實讀及命中ID：
- 14U fcf7a30bedafed3e485be2ab3618207f9f305313：EXT-TIANWEN-14U-NLK-XUANSOU-1131324-CATALOG。
- 14W ffca6fec24176fb6f53b4e7d1f6d7036c91b133c：EXT-TIANWEN-14W-NLK-XUANSOU-CNTS-00047968254-SCAN、EXT-TIANWEN-14W-NLK-XUANSOU-KOL000000354-ANNOTATED-CATALOG。
- 15P e6419982b8680ba5474cbbc88f3f4af7185c6b5a：EXT-TIANWEN-15P-AKS-JANGSEOGAK-C9A23-ZIWEI-BUYI（不同館藏補遺的相關文字，不把它與玄藪物件合併）。
全部既有物件復用，先後勇/勇將/正馬術名0字面命中不證全語義首見；原影仍未核此節。保留先前兩條條件差分為候選，不正式准入。舊query可按本commit、job及既有blob重放；切換下一獨立研究的定向請求，不在主線改動。此回執僅為例行驗收，不新增研究單元。
