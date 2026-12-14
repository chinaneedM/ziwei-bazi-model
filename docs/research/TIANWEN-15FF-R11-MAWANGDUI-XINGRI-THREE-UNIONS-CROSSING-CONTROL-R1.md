# 15FF-R11｜馬王堆刑日、三合墓辰與對向換位的全枚舉控制（候選）
2026-12-14。主線固定 52d7a0505a747d07c4235b32ac2c6fb660e627d6 / tree 988e333928eda5412080a9720348cf5aa228ff4f；精確Actions 13/14 success、clean-training-system 49241404725仍in_progress；continuity49241404925 success。PR379 push49242048938 success（6321 tests），PR49242103906仍in_progress，專用查重回執未取得，既有珞琭子候選37c430ab916eb9e219817840d7726e9b03085ba4保留。此研究獨立於其查重與合併，不改主線、六權威、現行query或原候選分支。

## 前置語義查重
實際完整主線遞歸tree（未截斷）以MAWANGDUI/FANGMATAN/SHUIHUDI/KONGJIAPO/PUNISHMENT/UPSTREAM/QIN-HAN/WUXING-STRENGTH等篩選；實讀八字史綱1063e9e64ffbe2bb00ef5ec0dd168cd4a47b2601、雙史台賬8236618f8941fd363245aae98b5bbf944670b0ba、15FF-R上游報告f49a16252fa7ec4226173dc4ebaf98e6b062517b、15FF-R11-WUXING-STRENGTH-UPSTREAM-CANDIDATE-R1.md 016048f4ad0014a4871ef8d64732f1956c192fbd、其來源分片88dfdcad2eff659aabc05314cc6eb5ecada11b39、上游astral分片83308161f783b939d5d7e1192f9b98fd69bde1ad及根registry ea2ab50479450c39ce3fc7a00ea91cd713bf4a60；定點篩馬王堆/马王堆/刑日/Mawangdui/20240004/程少軒等。已研究放馬灘五音與納音、馬王堆出行占、淮南子生壯死及協紀辨方書土三合等，不再計新。候選限本篇現代刑日重建及對向換位算法差分。並非完成全部393分片字面查重或全庫語義排重；待正式查重，不宣稱首見。

## 文獻及作用域
Ting Zhang、Shaoxuan Cheng，2024-02-20，*A Study on the Punishment Day Calculation Method and Related Issues in the “Punishment Day” Section of the Mawangdui Manuscript Yinyang wuxing A*，Bamboo and Silk 7(1):114–153，DOI 10.1163/24689246-20240004。[出版平台摘要及注釋](https://www.sciencedirect.com/org/science/article/pii/S246892382400004X) l21–73；[Brill原刊PDF提取](https://brill.com/view/journals/bsms/7/1/article-p114_4.pdf) l541–628、666–716、869–1093、1186–1284、1763–1801。實際嘗試PDF零基3、19、24截圖，均返回不可訪問，故僅為原刊文本提取及表格轉錄，不聲稱目驗印頁/帛書照片。論文注2指2014《長沙馬王堆漢墓簡帛集成》卷1頁101、卷2頁11圖版與卷5頁99–101、138–139釋文，皆為待取得原件圖版導航。
該研究區分孟仲二元分類與通常孟仲季三分類，提出刑日所用孟仲各六位交替。作者自我修正早期9組起點抽樣造成的辰戌不遇假象，並以36組完整起點及60日周期論證。刑日、會日不因名同而等同；墓辰與用途的解釋是作者歷史詮釋候選，不當作獨立古人自述。相關出土文獻、三合與日辰術的存在，不等於後世四柱日主、三刑、紫微安星或師承已成立。

## 獨立復算（現代形式化）
令子至亥為0..11；甲與子為初始干支，時間 t=0..59。干起點 a∈{0,2,4,6,8,10}，支起點 b∈{1,3,5,7,9,11}。干位 X=(a+t) mod12，支位 Y=(b−t) mod12。依論文Table6注「相鄰數字逆置」及首例乙丑，復原交會取換位後 X−Y≡1 mod12，而非同宮相等；干支輸出取 t mod10 / t mod12。等價 2t≡b−a+1 mod12，t≡(b−a+1)/2 mod6（取差的奇數代表元）。
實際JS枚舉36×60=2160個狀態：同宮0，所定向換位每組10次，共360次；全60干支各出現6組。按有向步距d=b−a mod12：
| d | 中間隔位數 | 輸出日支對 | 起點組數 |
|---|---|---|---|
|1|0|丑、未|6|
|3|2|寅、申|6|
|5|4|卯、酉|6|
|7|6|辰、戌|6|
|9|8|巳、亥|6|
|11|10|子、午|6|
d1序列乙丑、辛未等，d7始戊辰、甲戌，與論文Table7及pp138–139的前後遇分類相容。此處d7是**有向差7步、中間6位**，非相差6步、同對宮；保留英譯“six branches apart”在計數上的歧義。對早期a={寅辰午}、b={卯巳未}九組，實際每一支命中組數依子至亥為2,3,2,1,0,1,2,3,2,1,0,1；補全後各6組。若錯將交會解同宮，全部2160狀態皆不命中；若反取換位前，命中時間提前一日，故不能把方向、步數、前後端點混同。完整枚舉的均勻6/36是對設定起點集合的組合頻率，不是史實中事件概率或術數效驗。論文作者已提出36組修正；本研究僅獨立重放、模同餘表述及錯誤同宮反控制，不主張學術首創。

## 邊界、查重與NEXT
一項限定現代學術史候選、一項可復算的交會模型/反控制，二者緊密相關；本批計一組研究候選，正式新增0。不得由四墓辰相同推導八字三刑源於刑日圖，或將本術式直接移植六壬、梅花或紫微。可在跨術數文獻關聯中作為日辰運算方法的有界參照，實際跨倉庫證據另查；未執行跨倉庫寫入。待現行PR379查重結束，另發≤24詞全庫查重（刑日/刑日圖/刑日图/大刑/小刑/馬王堆/马王堆/Mawangdui/Punishment Day/20240004/246892382400004X/程少軒/程少轩/孟仲/墓辰/陰陽五行甲/阴阳五行甲/陰陽五行乙/张婷/張婷/Shaoxuan Cheng/Ting Zhang等按屆時checkpoint/manifest實際綁定），命中後消歧；不把詞組當回執。優先獨立早期紫微安星、宋元日干實際術式；原葉未取得、五P0不變。1992來源/393片、222/222、819/581、69 OPEN五P0、core CLOSED。TRANSMISSION_IMPACT=NONE_PENDING_ADMISSION。


## 2026-12-14｜全庫查重實際回執與消歧
主線 cf7a36ebef0881eba2610b603efa3faf1eacfab8 / tree 68c6378f85942e8aae80dd8b537223a3a32243e6。精確SHA 16 runs（含候選兩次），15 success、主線clean-training-system 49250529568 in_progress。專項continuity 49250529362/job151519152868成功；實取日志09:06:01.3225051Z。query=15ff-r11-mawangdui-xingri-crossing-20261214；checkpoint=TW-CHECKPOINT-15FF-R11-CHUOGENG-V20-NAYIN-HUAQI-ADMISSION-20261214；request blob089ceb19735d67e1965af9dcfa498203696c5acf（已取實際文件核合）；manifest a124b7b2ccb0b84a36ddf9ff16ed546d4f96a193；PASS ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，394 files、1992 records、22 terms、1 matching file、truncated=false。63 risk+26 R2 tests通過。
唯一命中“墓辰”：WUXING-STRENGTH-UPSTREAM-SOURCE-SHARD-R1.json blob88dfdcad2eff659aabc05314cc6eb5ecada11b39，source EXT-TIANWEN-15FF-R11-LIUREN-V10-TEN-MIXED，內容《六壬大全》卷十土生申墓辰、四季餘氣和初傳作用域；實讀證據WUXING-STRENGTH-UPSTREAM-CANDIDATE-R1.md blob016048f4ad0014a4871ef8d64732f1956c192fbd，明示淮南子、五行大義及協紀辨方書相關三合已有研究，保持獨立。此非2024刑日論文，不能借同一術語構造傳承。其餘21詞均0，包括DOI尾碼、題名、作者及陰陽五行甲。結合前節語義查重，允許保留一條新的現代學術研究候選，尚非原帛書或正式來源准入。不能由字面零命中推出全庫無語義重複；前期上游研究已見馬王堆出行占，故不新增馬王堆物件或五音既有源。待適當預檢及批量准入，先合批保存既有研究與新query；不宣稱新增正式源，不改六權威。恢復視圖7a679b36dea91ee9ead95649c10a8f77b67a0e12，1992/393、222/222、819/581、69 OPEN五P0、CLOSED不變。TRANSMISSION_IMPACT=NONE_PENDING_ADMISSION。
