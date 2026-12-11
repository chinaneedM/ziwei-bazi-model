# 15FF-R11｜車軾、辨惑編、春樹齋及袁充十四項限域准入候選（未正式入庫）

基線 d54497985a547d781d6dda068bde7bf5879147bd/tree 553b0ef8cbbffde0fb4e559b150116ded21dbf57，18/18 Actions success；continuity run48763772934/job149910127451，SHARDED bootstrap PASS，ledger57d6c094f5e8cc73c48948994f3ade9c53efa620/5237160 bytes。復用同一不可變view與六權威綁定。state1.1691.0、1884/376、222/222、819/581、68 OPEN五P0、core CLOSED。上一輪生成候選未更新遠端ref，本輪重建，禁止重計。

## 1. 查重及來源裁決
當前query 15ff-r11-chunshuzhai-yuanchong-postscript-20261211，request f25e97c7eaffdbfd7d79618c4eb58e8903f84977，manifest75c1cd4bdac2fa7b714c9864924fa482683b075f；377文件1884記錄，24詞、1匹配、未截斷；BB18432221既登EXT-TIANWEN-15FF-R11-WU-KYUSHU-BB18432221復用。前批同manifest/checkpoint run48760165860/job149897722683 查車軾辨惑編，唯一匹配EXT-TIANWEN-15FF-R11-JOSEON-AKS-CHA-BIO亦復用。參見[前回執](TIANWEN-15FF-R11-CHA-BIANHUOBIAN-DEDUP-POSTSCRIPT-CONTROL-R1.md)及四原候選。字面查重非語義全唯一。
- EXT-TIANWEN-15FF-R11-CHA-ANNALS-1575：[來源](https://sillok.history.go.kr/search/inspectionDayList.do?did=kna_10802028&id=kna_108020)；次日二月29條題奏報車軾卒，奏報日非卒日，非原葉或傳術見證。
- EXT-TIANWEN-15FF-R11-CHA-RENWU-V30：[來源](https://zh.wikisource.org/wiki/國朝人物考/卷三十)；l480–483：丁丑生、甲辰求補、翌年卒59歲，與1575卒訊不相容；同柳夢寅碑傳家族，不證紫微傳術。
- EXT-TIANWEN-15FF-R11-CHA-GENEALOGY：[來源](https://zh.wikisource.org/wiki/五山集/車氏世系圖)；編者明示與碑文不合，兩存傳疑；丁丑生、乙亥卒相容1575奏報，非原碑校字。
- EXT-TIANWEN-15FF-R11-CHA-AKS-K46292：[來源](https://jsg.aks.ac.kr/dir/view?catePath=유형분류&dataId=LIB_114028)；1791木活字、8卷4冊、附車氏三世文章錄；原PDF受阻，不認定碑文原字。
- EXT-TIANWEN-15FF-R11-BIAN-SIKU-PREFACES：[來源](https://zh.wikisource.org/wiki/辨惑編_(四庫全書本))；l118–119：俞希魯至正戊子1348及李桓甲午1354，分離成書、序、刊印、物件年代。
- EXT-TIANWEN-15FF-R11-BIAN-SIKU-V3：[來源](https://zh.wikisource.org/wiki/辨惑編_(四庫全書本)/卷3)；明引却掃篇，復用徐度化成故事；年月輸入不證僅兩柱，不增獨立命例。
- EXT-TIANWEN-15FF-R11-BIAN-SHIDIAN-V3：[來源](https://www.shidianguji.com/zh/book/NGJ89241199900858075929/chapter/1luue7l3nrtah)；l40–51：蔡无長、旬丹等異讀；底本原字未裁，非獨立古本。
- EXT-TIANWEN-15FF-R11-BIAN-SIKU-POSTSCRIPT：[來源](https://zh.wikisource.org/zh-hans/辨惑編_(四庫全書本)/附錄)；後二十五年三官捐俸鏤板；1373/1379及包含起年1372/1378均條件候選；識典CSSG049/1kxra03q4b31h混入太白陰經序，非古本異文。
- EXT-TIANWEN-15FF-R11-BIAN-CINII-1922：[來源](https://ci.nii.ac.jp/ncid/BA86967178)；錢熙祚校、博古齋1922；多館藏非多古本，未核目標葉。
- EXT-TIANWEN-15FF-R11-BIAN-CINII-1968：[來源](https://ci.nii.ac.jp/ncid/BA57220554)；1968藝文印書館、同守山閣叢書系，異體題弁惑編；不證直接自1922本影印。
- EXT-TIANWEN-15FF-R11-CHUNSHU-CADAL02031739：[來源](https://www.shidianguji.com/book/CADAL02031739/chapter/1l6uzvocet5p6)；l21–34、51：兩出生事件、250里、十四箭、調鐘、經度立春、赤黃道及夜子；作者與底本歸屬未裁，非紫微或子平直接機械證據。
- EXT-TIANWEN-15FF-R11-CHUNSHU-CHENG-ANMING：[來源](https://www.shidianguji.com/zh/mid-page/7530387640169644041)；l8–9：赤道十二位與黃道宮、日出時刻及固定東位分層；十一宮等疑錄字保留。
- EXT-TIANWEN-15FF-R11-YUANCHONG-BEISHI-LS0015：[來源](https://www.shidianguji.com/zh/book/LS0015/chapter/LS0015_587)；l6：本命律呂六十餘條、歲月日子、604甲子與己丑六合；六十條未見，隋書同文非獨立證人，不推日主。
- EXT-TIANWEN-15FF-R11-YUANCHONG-WANG-CALENDAR：[來源](https://www.shidianguji.com/zh/book/NGJ89241200000289765846/chapter/1lqqtlvalzeau)；l10–14、742–746：出生十三日、詔文轉錄三日矛盾；601六月癸丑朔，非隋原歷。
十四條（10受讀、4目錄）；前輪已讀的車軾/辨惑編沿原檔案，不冒稱本輪再次目驗；本輪實讀識典春樹齋、程氏附錄、北史及汪氏朔表四入口。未查全別名、原葉、董尚方志、作者歸屬、天文志HY2504不作新增登記。沒有新獨立古本票。

## 2. 計時復算及座標問題（本輪新實質成果）
(a) 春樹齋l29兩調鐘例：14m30s−4m19s=611s=10m11s；16m18s−8m20s=478s=7m58s，算術相容。若定義E=地方視太陽時−地方平太陽時，固定地點連續兩日同一視時刻的均時差影響為−[E2−E1]，不是−E2；E1=E2=14m30s則間隔24h，E增加30s則23h59m30s。現代反控制非古文術語定義，原表、分杪制度與觀測誤差未核，不判古人必錯。
(b) l22–26箭法條件：令右數為正、示意A=40°、日10°、土130°，父箭晝A+mod(土−日,360)=160°、夜A+mod(日−土,360)=280°。母箭亦依晝夜切換，婚姻箭依性別，福德箭無晝夜切換；禁止全盤一律反向。合成角度非歷史實盤，未核原星學正傳、西域歸屬或天球符號。
(c) l33明言地域經度相差1°、節氣地方時差4分，並以立春前後化曜不同作例。現代同一節氣物理瞬間在東經差−3/0/+3/+15°地方平太陽時偏移=-12/0/12/60分鐘；如基準地方時14:00，+3°為14:12，並非節氣天文事件在東方晚12分鐘發生。區分統一時間標準、地方鐘面、地方視時差、曆表節氣及按歲陽改化曜的條件；原書以舊制刻分與地方經度換算，不能直接套用現代分鐘單位；需原表核定。其所述日出入分晝夜與節氣分年是兩種機制，不得等同八字年柱或紫微換年。
(d) l34赤道每三十度不保證黃道每宮三十度；以現代球面示意黃赤交角23.44°，固定赤經區間[0°,30°]的黃道交點經度差atan(tan30°/cos23.44°)約32.18°，[60°,90°]約27.91°（僅赤道/黃道的理想投影，不是原書斜球宮位演算法）；赤道等分、黃道等分、地方地平升度各自獨立，不能把固定卯位解釋為全年日出時刻。程氏附錄仍有十一宮等受讀異文，不升格原葉。
(e) 受讀北史袁充l6與汪氏表l742–746再次確認：541/601相隔60年而年月日序不必同；601六月癸丑為朔，六月十三為乙丑（加12日），不可從同干支日推同農曆日序。原六十餘條仍未見，王朝年命六合不證日干十神。此為前輪復算重核，不計新單元。

## 3. 門禁
四項新實質候選(a–d)；十四條限域候選主要是既有成果准入準備，非十四項新研究。待既有R11只讀預檢、精確回執與逐blob原子發布。預計1898/377及state1.1692.0，非正式計數。保留全部P0及未決，不改圖、矩陣、排盤或預測；下一步早期紫微獨立安星、宋元日干機械證據。可靠整輪耗時未知；高複雜目標5–10，未達下沿，已利用原始受讀新增四個不同機制反控制，未以復算重核及查重湊數。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: fourteen bounded Cha Sik, Bianhuobian, Chunshuzhai and Yuan Chong records (ten received texts, four bibliographic controls); 1898 sources/377 shards, 68 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse previously registered Cha and Wu holdings and Xu Du narrative; preserve chronology, electronic contamination, original-glyph, local-time and astronomical-coordinate uncertainties. No independent ancient technical witness, direct transmission, prediction or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
