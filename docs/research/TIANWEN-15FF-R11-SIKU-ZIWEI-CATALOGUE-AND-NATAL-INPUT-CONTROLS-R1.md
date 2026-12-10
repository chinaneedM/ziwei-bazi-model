# 15FF-R11｜四庫紫微收錄說、七星著錄與日時輸入控制（候選）

2026-12-11，UTC起始2026-12-10T17:24:23.507Z。固定HEAD 2a4d00c3a4bcaf2c4ba1f0c4b7e92bb5c9bb1db0／tree 8073c8a3f679965c1fb33ee9655f49d247ce20b4。同會話復用已核R1/R2治理，六綁定全合、23分片路徑/尺寸及storage manifest核對、五P0覆核；不宣稱連接器獨立重組。精確HEAD初查18 Actions中17 success、clean-training-system 48603285593 in_progress。continuity [48603285186/job149355207079](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48603285186/job/149355207079)實際日志SHARDED PASS，ledger 6a43f49099159086f92de3193c2e47b31051dab2／5151963 bytes，63 risk tests、26 R2 tests、parent_check PASS 68 preserved。state 1.1686.0；1854/371，222/222，819/581，68 OPEN五P0，core CLOSED。相關PR #367仍開啟、不合併。

## 一、上一輪精確HEAD查重結算（復用，不重計）

query 15ff-r11-jingji-sanming-reference-cycle-control-20261211；request a5dea2794db112656aa768f7af4bd999317128e6；manifest 9f628946a3e0c10ef5ee2a5489ff4b02aa34f3c5；checkpoint TW-CHECKPOINT-15FF-R11-HUANGYU-ZHUYI-RECEPTION-ADMISSION-20261211。實際日志PASS，372 files／1854 records，18 terms，1 matching file、無截斷。命中 docs/research/TIANWEN-15FF-R11-SANCHE-JINGJI-REFERENCE-SOURCE-SHARD-R1.json，blob a358a8d367b806adef5d79c921350d4e241ded2f；實際讀取記錄，復用 EXT-TIANWEN-15FF-R11-JINGJI-ZHUBEN-RECEIVED、EXT-TIANWEN-15FF-R11-SANMING-BENZHU-RECEIVED、EXT-TIANWEN-15FF-R11-JINGJI-ZHENGUAN-RECEIVED。上輪比較成果為已存候選，非新增獨立書證。全庫字面查重不能證明語義唯一。

## 二、2021現代論文的史料口徑

趙翊吾〈紫微斗數之起源與發展〉，《雲科漢學學刊》22（2021.7），[原刊PDF](https://ghc.yuntech.edu.tw/images/Journal/Journal22.pdf)實際screenshot零基82、84、85（印79、81、82頁）。作者論及1581《捷覽》、1550題序及1607道藏三卷十八飛星，並認為乾隆四庫收錄紫微斗數與十八飛星，從名稱、宮位及星名等推論源流。此是現代研究主張，不自動成為明代原葉證據。既有15BN朝鮮1430/1485短題證據與1581完整題名的範圍不同，不以短題直接證成安法，也不以現代論文倒消早期已核記錄。具體引文限制在相應頁。

## 三、四庫正式著錄與存目邊界

[浙本卷109](https://zh.wikisource.org/wiki/四庫全書總目提要/卷109) l69–82、l284：命書相書類14部53卷。逐題核對：李虛中命書、玉照定真經、星命溯源、徐氏珞琭子賦注、珞琭子三命消息賦注、三命指迷賦、星命總括、演禽通纂、星學大成、三命通會、月波洞中記、玉管照神局、太清神鑒、人倫大統賦。[四庫全書受讀目錄](https://zh.wikisource.org/wiki/四庫全書)相應清單另作短題；不當成獨立古本。

[浙本卷111](https://zh.wikisource.org/wiki/四庫全書總目提要/卷111) l100–117、l553：命書相書類存目18部29卷內6部無卷數。[附存目錄卷五](https://www.shidianguji.com/zh/book/NGJ892001945402315949/chapter/1lulah7ky17vy) l1184–1218清單與計數核對，個別提取異讀如成數文定/大定保留，不冒稱校古字。

兩組限定類目逐題共32條，沒有以紫微斗數或十八飛星為題名的著錄。此結果只否定用這32條直接支持論文收錄說，不能證明整部四庫、其他類目、附錄、異名、引文中絕無相關材料。存目本身也不等於正式抄入全書。原總目與民國續修提要必須分離。論文具體底本仍待定位。

[國圖萬有文庫商務印書館掃描](https://commons.wikimedia.org/wiki/File:NLC511-027032013020028-15178_四庫全書總目提要_第21冊.pdf) 實際web PDF screenshot零基0、83、84、86、87（封面、印80、81、83、84）；零基85兩次失敗，不宣稱全頁重看。封面藏印可見，確切印年與檔案哈希未核。印84可見18部29卷及6部無卷數。印83五曜源流前輪已有原圖控制，不重計；復用13ZX已登四庫卷111及既有1307/1326子平三命淵源注、1384寸金易鑒，不重登同物件。此為近代總目印本之原頁見證，不是其所著錄每部古籍的原葉。

## 四、貴賤定格三世相書：七名與十二辰的低辨識力

印80／零基83實見總目著錄七星，浙本卷111 l461–465次序貪狼、巨門、廉貞、武曲、破軍、文曲、祿存，配十二辰，並論冠帶、臨官、帝旺圖。[文淵閣四庫本卷111](https://zh.wikisource.org/wiki/欽定四庫全書總目_(四庫全書本)/子部/卷111) l725–728受讀另為貪狼、巨門、廉貞、文曲、破車、武曲、祿存。保留破車提取，不宣稱古本原字；僅在候選校讀下七名集合可同。與趙文印82北斗配支表（子貪狼；丑亥巨門；寅戌祿存；卯酉文曲；辰申廉貞；巳未武曲；午破軍）相比，集合相似不是十二辰安星表相同；總目此條未給具體十二支映射、出生年/月/日/時輸入或命宮算法。冠帶等術語也不能證明與今日紫微長生十二神相同。大典本為館臣著錄，未取得對應永樂大典原卷、相書原葉、可靠作者與獨立傳承方向，鬼谷子題署不當成戰國原證。此為新候選、待全庫查重。

## 五、易衍：日時輸入與日干財官不可混同

同印80及浙本l466–470著錄易衍，館臣對東方朔題署有疑。目錄層描述日干支及時辰，不足以證明存在完整年月日時四柱或成熟日干財官。形式控制：60日干支×12時支＝720種理論輸入組合（本輪JS實算），不能推為720條原書實存規則。若附加後世通行五鼠遁，每一日干與時支可唯一推出時干，但目錄不證原書採此規則。李虛中等館臣史述不能作獨立唐代原證。原書圖表、歷史日期與輸入語義均待核。

## 六、五星考：度數分段及原圖/提取差異

印84／零基87實讀題五星考三卷、角初度至三度水、四至八木、九至十三金及角止十而演至十四。浙本l547、文淵閣受讀l700–710對照；[SSID-11564523](https://commons.wikimedia.org/wiki/File:SSID-11564523_四庫全書總目提要.pdf) 另一PDF提取另見14度火及題名異讀，實際screenshot失敗，提取差異不升格為印本異文。若初度視作1，三段各3/5/5共13位置；若視作0，4/5/5共14位置（JS計數），位置數與終點度數須分離；不能據此解決館臣十/十四度疑問，更不可將十四度火據提取寫入正文。未得五星考原書或歷史星度表，不裁日月宮度法，不影響紫微與八字排盤。

## 七、續修提要與照膽經（既有，僅作反控制）

復核[續修提要卷1122](https://www.shidianguji.com/zh/book/XXSK0000/chapter/1mm17nalgqucb) l50–53，著錄的是紫微照膽經一卷，禽星斷要別名屬提要推測。已有 TIANWEN-15FF-R11-ZHAODAN-QINXING-ANNOTATED-CATALOG-CONTROL-R1.md 完整考據，既有十八曜/四解曜、4757及保管鏈不重計。續修提要不等於乾隆四庫收錄，且不能證明趙文必然混淆二者，具體所據版本仍未知。保留TW-OPEN-0012。

## 八、結算

本輪四項獨立候選：現代收錄說的原刊及限定類目反核；七星與十二辰證據邊界；易衍日時形式控制；五星考度數與原圖/提取反控制。照膽復查、既有13ZX及上輪CI結算不計新工作單元。新18詞全庫查重請求待實際日志與語義去重；暫不准入、不新增權威來源、graph邊、不關閉任何風險，不改算法。TRANSMISSION_IMPACT=NONE；core CLOSED。NEXT：查重及受讀證據定位後，收束現代目錄支線，優先可直接核讀的早期安星及宋元日干用法。候選仍受原葉不足約束，不能把類目缺名視為全書不存在。提交構造前UTC 2026-12-10T17:31:05.882Z，未將工具時鐘換算為連續思考時間。


## 2026-12-11｜精確HEAD查重回執

固定 83f52c3687cfe8698a23f7471625fb59cde09a64 / 555fd9347521e6509379bd43529c48da0799dd88，[continuity 48605166097/job149361945815](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48605166097/job/149361945815) success；SHARDED bootstrap PASS，68歷史問題保持，63+26 tests。實際query 15ff-r11-siku-ziwei-catalogue-natal-input-20261211、request 2aa3fe273e4386e4e9a75a07dd7b3b8d7102a7a0、manifest 9f628946a3e0c10ef5ee2a5489ff4b02aa34f3c5；18詞、372文件1854記錄、1命中文件、無截斷。唯一分片 TIANWEN-15FF-R11-ACADEMIC-HISTORY-FOUR-WITNESSES-CANDIDATE-SHARD-R1.json (b866f675a7eca7957f4f9daecf7087f4d47714c0)，實際讀對應EXT-TIANWEN-15FF-R11-YUNTECH-ZHAO-2021-ZIWEI-ORIGIN，復用已登論文，不增來源數。其餘字面零命中不表示同本異名或語義未收。原候選仍待具體書目原葉與等級核驗；主線轉獨立術式，不延展目錄支線。
