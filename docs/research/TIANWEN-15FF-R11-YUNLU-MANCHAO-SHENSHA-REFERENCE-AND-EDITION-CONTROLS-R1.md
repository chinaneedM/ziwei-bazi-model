# 15FF-R11｜《雲麓漫鈔》卷十三神煞表、參照坐標與版本辨偽（候選，2026-12-15）

## 基線及重複邊界
HEAD 58c655f35ec54d1ca20ddbff989d75a2285faecd / tree ba05056db6dea0973fecc652f82b85fc24ef41e1；14 push runs中13 success，主CI 49497621898 in_progress，continuity 49497621811 success。沿用同對話權威、完整NEXT 2826字元、2015/401來源、222/222、819/581、69 OPEN五P0（0001/0002/0005/0006/0007），core CLOSED；未獨立重組ledger、不宣稱完整新會話驗收。前批張書閣查重已結算於原專題。GitHub兩次精確ref/tree讀取404，重新核對遠端同HEAD後讀取成功；不以錯誤當未命中。
實查research tree 955c691f444539f3dd99c15cbeb14c3b926（2917 entries），篩YUNLU/MANCHAO/ZHAOYAN/SHEWEN/SONG-SHENSHA等，未見相應文件名；兩史綱中八字史綱、coverage atlas、根registry及權威state查書名繁簡異體、作者、章ID，均未命中。已讀15CL洪邁專題開頭、沿用既有宋代術名與輸入層分立；食神及年日參照結構已有事林等研，勿重計。尚未完成全庫字面查重及全歷史語義消歧；以下只為候選，非新發現或獨立宋刊。

## 一、宋人受傳文本的命術史觀與表格身份
[四庫系維基卷十三](https://zh.wikisource.org/zh-hans/雲麓漫抄_(四庫全書本)/卷13) L112–134、156–175、186–214；[識典四庫 SK1872](https://www.shidianguji.com/book/SK1872/chapter/1k01rravdqgpn) L6–89；[識典清涉聞梓舊卷109](https://www.shidianguji.com/book/NGJ892412000005271134920/chapter/1lqy7dvhlz2gm) L6–77、137–176、212–267，內題卷十三。作者傳文引李虛中墓志，批評後出托名，將命書神名製成圖表。這是文本中的歷史判斷，不據此裁定唐以前所有祿命術不存在或珞琭子確切成書年。四庫兩入口為同系受讀；清刊另一路也未核版心、原影及底本。CTP126362直接開啟失敗不作已讀。
朝元祿（日時與本命）、三合帶本家（日時）、將星（論年逢月）等註證參照不全等同；官、財、食神表的干名輸入仍不可憑配對結果直接指定日干。涉聞梓舊轉錄遺失部分格註，不能把轉錄缺行當古本删法。

## 二、三組有限機械對照
1. 官/偏官與食神：依四庫L156–165、173，暫將內/已等明確干名工作歸一為丙/己。以甲至癸索引0–9，五行索引floor(i/2)，官干為克我之五行異陰陽，偏官同陰陽，食神為(i+2) mod10。實際JS逐干枚舉，三表各10/10吻合（官、偏官清系L143、176亦可辨，食神清系L156只餘丙丁）。此為同一配對結構，不證日主獨占或宋代完整現代十神。財表四庫作末位丙子，且20項擠成一行；清系財行10字，不裁原字或表欄合併。
2. 羊刃及空亡：四庫L160禄位、187羊刃，清系L147、216對讀；十干禄位依順行加一支，10/10與羊刃表一致（陰干亦順加一）。此為該傳文的羊刃候選，非所有流派共識。四庫L190明示不同於逐旬空亡，10干依次午午申申巳巳寅寅丑丑。清系L222首字疑年，其餘可辨。按六十甲子逐柱，旬首支=(10*floor(k/10)) mod12，兩空支=(旬首支+10,+11) mod12；該固定單支落在對應旬空二支內僅10/60，50/60不在其中。甲子：單支午、旬空戌亥；甲申：單支午、旬空午未。即使某柱局部命中，輸出基數和輸入座標均異；不得以旬空覆寫此候選或開啟runtime。清系倒食與四庫倒日名稱差、OCR及古頁待核。
3. 五行長生：四庫L192–204，木亥、火寅、土申、金巳、水申；清系L228–248仍可辨長生起點但若干欄缺。按五行順行十二階段，土水全12/12一致，土火0/12一致。此處為五行表，不是現代十天干陰陽順逆長生表；不能把土隨水直接標作戊己干之長生，也不宣稱本表起源或唯一性。與既有八字長生候選分層，不改核心。

## 三、兩個版本風險控制
[海寧圖書館陳鱣跋資料](https://chenzhan.hnlib.com/info/Detail.aspx?id=119) L18–39：載1780吳騫家抄本、校跋及湖南省圖書館收藏，並轉引1807陳鱣跋與所借本缺圖數頁的說法。抄本具體缺圖是否為卷十三仍未知；不推神煞表缺失。為後續原圖目標定位及反例提示，不等同古葉。
[廈門大學圖書館2025-09-24館方辨偽記錄](https://library.xmu.edu.cn/info/7992/14628025.htm) L209–247：同題舊抄22卷，至晚1934入藏；1941谷霽光從紙張、筆跡、藏印及類目等辨為說郛改竄本。只轉述館方與1941研究結論，未讀1941全文或親核物件。故該22卷物件不能依題名與藏印充作趙氏獨立證人。另四庫提要所載《通考》卷數矛盾不因此自動解決。未獲目標古影，未分析PDF。

## 結算
本輪三組表格機械控制（官偏官食神配對僅新文本範圍、羊刃與固定干空亡、五行長生）及兩組版本風險控制，最多五組待審候選；其中舊規則結構不是新術式，完成量不充正式成果。全庫query 15ff-r11-yunlu-manchao-v13-shensha-20261215 已提，待精確HEAD回執；0正式准入、0古籍原葉、0新圖譜關係。常規15目標未達：讀表及版本核對成本、舊源復用與暫時404，已採限定對照、非破壞保存。NEXT保留，下一輪先結算命中及檢查是否已有同源圖表，再回可定位獨立早期紫微安星及宋元日干實際取用。TRANSMISSION_IMPACT=NONE；六權威、風險、排盤、預測不變。


## 四、2026-12-15 續查：物件作用域、影印依賴及神名對照

### 4.1 精確回執和前置
父HEAD d4663ee8f329360397ed0cd500511f2eee39c347 / tree 0019af564c1d6c91f374f706e9f61a260e91b1bb，14 push runs 13 success，主CI 49498233233仍運行；continuity 49498233112/job152381707926實際日誌，query 15ff-r11-yunlu-manchao-v13-shensha-20261215 PASS，402 files/2015 records/0 matching files/truncated false。完整NEXT 2826字元未變，五P0保留；同對話沿用未變權威，不聲稱獨立完整重建ledger。實查research tree 9211cdcb4610fe0d577072c3d3a492a780f355e5（2918 entries），YUNLU/MANCHAO/NAYIN-HORSE等命中本專題；根registry、八字史綱、coverage atlas、本專題查08226/37043/15226-0156及三CiNii ID均未命中，非全歷史語義零。舊官、食神、羊刃、空亡、長生復算不重計。

### 4.2 三組物件和影印範圍
- [國圖08226明抄數字替身37043](https://commons.wikimedia.org/wiki/File:NLC892-411999014922-37043_雲麓漫抄.pdf) 實讀L101–152、180：館目載王氏鬱岡齋明抄、11行22字、傅增湘跋、58幅、卷一至四。此公開物件的元數據範圍不含卷十三，不能作神煞表目標葉。未讀PDF或目驗原圖，不把館目所列明代區間當精確抄寫年；也不證全書原只四卷。
- [台灣數位典藏521242](https://catalog.digitalarchives.tw/item/00/07/f4/1a.html) L39–62：國家圖書館書號15226-0156、1647順治丁亥李際期刊、線裝。原始資料連結實際點擊僅到[古籍影像檢索首頁](https://rbook.ncl.edu.tw/NCLSearch/Search/Index/1)，未見專屬書頁、卷十三原影或卷數；不能由同題或順治刊年認定其神煞表完整。保留具體館號。
- [CiNii BA6268930X](https://ci.nii.ac.jp/ncid/BA6268930X) L118–132、238–259：1936年12月商務印書館《叢書集成初編》297–298，1冊卷1–7、2冊卷8–15，據涉聞梓舊本影印。[BA49251257](https://ci.nii.ac.jp/ncid/BA49251257) L118–127、209–230：1985中華書局同編號與卷冊範圍，同樣注明據涉聞梓舊本。僅書目所述版本家族關係，不證1985直接重印1936具體副本或版片逐字相同；兩現代影印不充兩獨立古本。卷十三定位298（第2冊），未見目標影印頁。此兩館目合為一組依賴控制。

### 4.3 兩組術式及術語控制（同一傳文新增對照範圍，待查重）
實讀[四庫系卷十三](https://zh.wikisource.org/zh-hant/雲麓漫抄_(四庫全書本)/卷13) L115–155、158–170及[涉聞梓舊卷109](https://www.shidianguji.com/book/NGJ892412000005271134920/chapter/1lqy7dvhlz2gm) L30–107、137–162。四庫L119馬別名文曲、L137劫殺別名右弼、L143破官符別名破軍與亡神、L160祿別名貪狼，不能據同名星曜將八字/祿命神煞套入紫微十四主星或輔星機械。原先八字與紫微獨立邊界不變。
- 暗祿：L164明示與祿支六合，甲至癸暗祿亥戌申未申未巳辰寅丑；清系L154相合（已/巳依支名工作歸一），以子=0、六合映射(1-b) mod12逐干枚舉10/10吻合。這只驗該書表及註內部相容，未確定應以年干或日干為錨，既有暗祿如已研不重計新術式。
- 驛馬、劫殺、咸池：L119、137、144及清系L42、85、107，按子至亥十二輸入，三表分別寅亥申巳重複三次、巳寅亥申重複三次、酉午卯子重複三次。JS枚舉驛馬與劫殺同位0/12，劫殺相對驛馬順移3支12/12；咸池與劫殺對宮0/12（例如子欄劫殺巳，對宮亥，咸池酉）。四庫L144附註似稱劫殺對宮，與可辨扁平表不相容；保留表欄或註位錯接、電子錄入或版本異文等競爭解釋，未核原表，不以此宣布古書錯誤。兩傳文均為文本層，不是獨立原葉。紫微星名同形不具傳承證明。
CTP126362直接開啟不可達，892519僅搜索回顯，未計新已讀正文。無PDF分析或目驗圖像。

### 4.4 結算
三組書目範圍/依賴候選、兩組可復算文本對照，最多5組待審，既有機械結構不充新發現。0正式准入、0古籍目標原葉、0圖譜新增；提交新query 15ff-r11-yunlu-holding-reprint-and-shensha-alias-20261215，待精確HEAD回執再核全命中。常規15目標未達，原葉不可達與同題版本消歧成本為瓶頸；明抄公開分冊範圍已明，停止重複試探。保留全部NEXT、2015/401、222/222、819/581、69 OPEN五P0、core CLOSED及雙體系獨立。TRANSMISSION_IMPACT=NONE。


## 五、2026-12-15｜咸池與破官符註文錯接假說的交叉復核

### 5.1 前批精確回執與去重
父HEAD 9b8c4262e935e7477f2b4e5a99d543a58da7002b / tree 7898079586eccfc3edef12bcf5d782978917753a；14 push runs中13 success，主CI 49498781633仍在運行；continuity 49498781952/job152383596922實際日誌，query 15ff-r11-yunlu-holding-reprint-and-shensha-alias-20261215 PASS，402 files/2015 records/1 matching file/truncated false。實際讀命中15FF-R10-HISTORIOGRAPHY-AND-PATTERN-SOURCE-SHARD-R1.json的 EXT-TIANWEN-15FF-R10-LIUYU-1647-CATALOG：是《已瘧編》1647李際期刊本，非《雲麓漫抄》，只共刊者名，不能合為同一物件。保留三組書目候選，不以查重PASS作古葉裁決或正式准入。完整NEXT 2826字元未改；同對話沿用六權威與五P0，未獨立重組ledger，不宣稱新會話完整驗收。
實查research tree a0e5dfa2e8b7331f5800e839af6e2e55a79a9b91（2918 entries）以XIANCHI/JIESHA/WANGSHEN/SHENSHA/JINGJI-V26/YUNLU篩選；命中本專題與JINGJI-V24-V26-V28-V29-V30-RELATIVE-ANCHOR-CANDIDATE。讀其卷26既有研究為父母十干表及白虎時柱，復用06857物件及章ID，不新增物件；本輪只查同章L59–67咸池段。八字史綱、coverage atlas及根registry的兩個具體章ID與前四辰等字面詞未命中，不當全歷史語義零。原有4.3三表不重算作新增成果；新增為有辨別力的破官符/咸池兩種註義比較及平行文字控制。

### 5.2 兩處附註的作用域
[維基四庫系卷13](https://zh.wikisource.org/zh-hans/雲麓漫抄_(四庫全書本)/卷13) L137、143–144實讀：破官符附註末尾停在「與」，咸池附註開首作「劫殺對宮在子午」。此一斷裂本身提示欄位錯接的可能；不能把單行夾註認定為獨立完整古句。[CTP 892519](https://ctext.org/wiki.pl?chapter=892519&if=en) 本輪搜索回顯第23段，破官符後連作「與刼殺對宫」；僅搜索回顯，不作已讀全文或原影。[識典SK1872支凶神](https://www.shidianguji.com/zh/book/SK1872/chapter/1m1elmwipiyia) L7、19、21及[清涉聞梓舊卷109](https://www.shidianguji.com/book/NGJ892412000005271134920/chapter/1lqy7dvhlz2gm) L107均可辨表值，前者無相應附註，不因抽取遺失注字否定注在原本。四庫、清系電子來源身份沿用，未核其具體底本原表，不能裁定哪一抄刻層造成錯接。

### 5.3 平行文本與實際機械重放
[五行精紀06857卷26](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjajth96vu) L59–67、[恬裕齋同題分章](https://www.shidianguji.com/book/7533808921945833506/chapter/1l9qoaskderlf) L28–35均明言咸池位於劫殺前四辰，並稱沐浴。兩入口底本關係未裁，不作兩個獨立古本。[三命通會四庫卷2](https://zh.wikisource.org/zh-hans/三命通会_(四库全书本)/卷02)搜索回顯以四三合局的沐浴位取咸池，作既有後出文字控制，不證直接承傳。試讀[2621第五冊209455 PDF第43幅](https://upload.wikimedia.org/wikipedia/commons/3/36/NLC892-2621-209455_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80_%E7%AC%AC5%E5%86%8A.pdf#page=43)直接不可訪問，零基42 screenshot失敗，不計原葉或原字，亦不據搜索回顯定具體葉號。
實際JS枚舉子至亥十二輸入，固定子=0、順移n支=(i+n) mod12。劫殺E=巳寅亥申×3；破官符W=亥申巳寅×3；咸池P=酉午卯子×3；三合水金火木局長生B=申巳寅亥×3。結果：
- W=E+6：12/12；P=E+6：0/12（舊4.3反例復用）。
- P=E+4：12/12；P=E−4：0/12。前四辰在這一組表的操作含義為順移四支，不推所有古籍「前」一律順行。
- P=B+1：12/12；E=B+9：12/12。按五行順行十二階段，前者是沐浴，後者是絕。僅四三合局五行參照，不涉及陰干逆行長生或現代日支/年支取用範圍。
|三合局|長生|劫殺|破官符（亡神）|咸池|
|---|---|---|---|---|
|申子辰|申|巳|亥|酉|
|巳酉丑|巳|寅|申|午|
|寅午戌|寅|亥|巳|卯|
|亥卯未|亥|申|寅|子|

證據權衡：表值與兩部受傳命書的可辨取法，強支持將「與劫殺對宮」理解為破官符之說而非咸池；先前4.3所列競爭解釋中，註文錯接假說取得較強支持。保留舊報告及本前向補證，不將原始轉錄靜默改字，不裁明/清本原刻註位、錯接時間或直接傳承。不增新runtime候選，不將亡神別名破軍解作紫微星曜。

### 5.4 結算
一組實質對照候選（包含兩種互斥註義及共同坐標驗證，不拆為多項），前批查重結算不計研究單元。新query 15ff-r11-yunlu-jingji-xianchi-annotation-adjudication-20261215 待精確HEAD回執及命中語義消歧，0正式准入、0原葉、0圖譜新增。常規15目標仍未達；瓶頸為原影不可用及既有同源需去重，本輪最小改進是用平行文與12支反例縮小歧義，不反覆檢索同一書目。下一輪結算後收束本專題，優先將已符合准入門禁的受讀/書目候選分級審查，另回早期獨立紫微安星與宋元日干實際術式。完整NEXT、2015/401、222/222、819/581、69 OPEN五P0、core CLOSED與雙體系獨立不變。TRANSMISSION_IMPACT=NONE。

## 六、2026-12-15｜專題收束及五條限域准入候選準備

父HEAD f22fe2846a414fe4c2a85b1373a47546cb065226 / tree f981da34cbbda156cfb25e75aae7f4c2274092c9，精確continuity 49499973535/job152387650169，query 15ff-r11-yunlu-jingji-xianchi-annotation-adjudication-20261215 PASS，402 files/2015 records/1 matching file/truncated false；實際解析 JINGJI-KINSHIP-CROSS-TEXT-CANDIDATE-SHARD 中 EXT-TIANWEN-15FF-R11-JINGJI-06857-V24-BLADE、EXT-TIANWEN-15FF-R11-JINGJI-06857-V26-PARENT-TABLE：章ID已登，先前範圍為羊刃飛刃與父母表，復用同一物件，咸池比較不另申請新《五行精紀》來源。查重不代表原頁校勘完成。

精確HEAD初見 verify-tianwen-13hb-source-photo-d14 49499973540/job152387649979 failure，失敗步 Verify previously source-declared official photo4 pixels，日誌 urllib.error.URLError: timed out。只重跑該失敗workflow（GitHub返回success），後續精確HEAD 14 runs中13 success，clean-training-system 49499973537仍in_progress。沒有改門禁、停檢或修改舊照片證據；不以重跑成功視為全部CI通過。依R2快路徑限制不宣稱新會話完整恢復，未獨立重建ledger；同會話完整NEXT 2826字元、六權威未改。精確舊門禁未全驗前不改權威或啟正式發佈。

重讀R1完整專題語義查重條、R2啟動段、權威政策及現有118例限域准入合同。實際重新打開本專題兩個卷十三受讀入口、台灣1647館目、Commons 08226元數據、CiNii兩影印館目與06857卷26咸池段，與§§1–5核對（不是新術式成果）。本批形成 docs/research/TIANWEN-15FF-R11-YUNLU-MANCHAO-BOUNDED-CANDIDATE-SHARD-R1.json 五條非權威候選：2 RECEIVED_TEXT_VERIFIED、3 BIBLIOGRAPHIC_METADATA_ONLY。兩受讀文本保留同書不同後出文本身份，不作獨立宋原本；兩現代影印合一條依賴控制；明抄分冊缺卷13不充原葉。舊表的注接假說保留，不追加新的獨立《五行精紀》來源。沒有原影、字形、精確成書年、日干錨點或傳承裁決。尚未完成所有歷史語義排除，不送正式發佈。合併專用query 15ff-r11-yunlu-bounded-candidate-preflight-20261215（18詞）以實際新HEAD CI驗證，需核全部命中再決定正式准入。既有五P0、2015/401、222/222、819/581、69 OPEN、core CLOSED不變。

實質工作為一組候選准入分級與依賴合併；另處理一項外部照片取證CI超時復驗（非新研究成果）。5條候選不是5項新發現或已入庫。先前各輪待定證據不因本批而丟失；下一波先審張書閣 C9A18/23及紫微現代校改來源，已登物件不重計，未讀原影不充古葉。未達常規15目標，正式發佈門禁及精確查重尚未結束；不要為湊數繼續重算本書。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: five bounded Yunlu Manchao received-text and edition metadata records only upon admission; 2020 sources/402 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve original table, year/day anchor, annotation scope, physical edition, Song attribution, reprint dependence and transmission uncertainty. No predictive or runtime change. Preserve all NEXT.
