# 15FF-R11｜三命通会卷二：遁月时的生克方向与本主、三限（候选检查点）

2026-12-11；基线 `56b501e785c4269e49d9a0b084d6ac1246ad0b53` / tree `a023ed944cf6692616ff845170e2130cb5c4f7ef`。state1.1685.0，1848来源/370分片，Matrix222/222，graph819/581，68 OPEN五P0，core CLOSED。精确HEAD continuity run48590047871/job149307118478实际日志确认ledger逻辑SHA a1911264d8bd941737a4db0c87b03b65f702d503、5134917 bytes，父保留68 issues、registry与R2 PASS；18个Actions中17成功、主CI48590047793运行中。前轮口头结论未入库，以下是重新取得实证后的候选校勘，不把口头引用当历史证据。

## A. 月取生、时取克：木/水异文与反向控制

实读[四库受读卷02](https://zh.wikisource.org/wiki/三命通會_(四庫全書本)/卷02) l217–226、[普通标点卷二](https://zh.wikisource.org/zh-hant/三命通會/卷二) l266–285、[识典NGJ89241199902970167139卷二](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvoreq7zrx9y) l273–314、[辰枢遁月时323](https://www.chenshupaipan.com/books/2/323.html) l4–20。古籍受读均说明起月从年、起时从日之体系（识典局部脱日字/断句错误，须结合口诀及其他受读，不能径改其转录）。四库及普通受读例作“水尅土/水克土”，识典及辰枢作“木尅土”；识典同卷l275–276明确常规木克土、土克水，提供内部反证。辰枢自述标点分段整理，底本页身份未核。木克土在常规五行下可推出甲子之甲木；水克土不能按相克定义成立。不能确定是古刻异文、转录、识别错误还是后人校正，不裁原字，不证明诸平台独立传承。

以阳干元素顺序木火土金水（0..4）、五组天干合化索引2,3,4,0,1，仅把合化作为口诀映射，不要求实际八字发生合化；生C者索引C-1，克C者C-2，模5。起干索引（甲=0）：月M=2*((C+4)%5)，时H=2*((C+3)%5)，顺十二位置各加k模10。实际JS复算如下：

|合组|C|生C|克C|寅起|子起|
|---|---|---|---|---|---|
|甲己|土|火|木|丙寅|甲子|
|乙庚|金|土|火|戊寅|丙子|
|丙辛|水|金|土|庚寅|戊子|
|丁壬|木|水|金|壬寅|庚子|
|戊癸|火|木|水|甲寅|壬子|

与HPA-BAZI-017/020明确口诀及年/日干参照（索引n）比较：月2n+2+k、时2n+k均120/120（10干×12位置），并检验逆向取被C克者C+2：0/120；H+2与M在同偏移k下120/120。相同偏移干阴阳一致120/120。不是240独立历史证言，亦非运行测试；两个函数各5组重复映射，且年日输入的真实历法坐标独立。月干起寅、时干起子；不能用同一实际年干代替日干，不能由形式同构统一换日/换月。HPA-ZT-007同起月干形式，仅流月自身作用域，不能把八字节气月或命宫规则强加紫微。

## B. 年本、日主、三主与三限

四库l226无标点连续字串，普通受读l281及[辰枢年月日時326](https://www.chenshupaipan.com/books/2/326.html) l6分别断作子平以日看/以日看本此。较合语法和上下文的是把子平作为术名并与古法对照；非原刻标点证明。识典l298–314另有日字脱落以及本/主互易的转录差别，不能据此认定两套术法。万民英追述李虚中日干参照不等于唐人原始操作证据；不同于《渊海子平》宋代归属说，后出史论仍需唐宋文献独立核验。

四库及识典、辰枢受读保留三主（年月、月日、日时）及三限（月25、日25、时50年）层，普通标点受读l281–282缺整段三主三限及衡器比喻。实算25+25+50=100，仅是此处模型时长；首岁及端点计法未明，不能硬推出0岁或1岁闭区间、现代大运起运或十年大运。三主是两柱重叠配对，三限是单柱及不同长度，两者不得混同；年本与日主并列、月取用、时重各有不同作用域。“古法”与子平的划分不代表四柱其余三柱自此不重要。“与星历家分三主同”是本书作者的相似性叙述，不建立星命到紫微或子平直接传承边。缺文只属数字载体，不推刻本有意删节。辰枢尚保留定真论前段，普通标点仅保留后段，待原页验证。

## C. 两个1578馆目与旧原页复用

实读台湾NCL[06589](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?SourceID=1&item=69577a07b3444caf9b20e35e84a103e0fDcyODE10.578_oDtdzxby6wX5_W8cCvt1j5rqk4Hzy3GeKFoIIHA_&page=2&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE1NzglJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNTc4JScgKSA1.IuMldaBSQarjxhBn_BeTs0yAImbyvOSAYg5y7FFSAGw_) l35–58、[06590](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?SourceID=1&item=a8776bf009664f7a8de67d697186e322fDcyODE20.HwkhFZvyoK_b_gt8uDb5Xa7Nh9LYxzj5HEj4uWEtX6g_&page=2&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE1NzglJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNTc4JScgKSA1.IuMldaBSQarjxhBn_BeTs0yAImbyvOSAYg5y7FFSAGw_) l34–57。均著录1578、12卷12册、10行22字、21.4×14.7cm、三命会通版心、刻工名单基本相同；06589另有李子藏印、季秋吉日长署，06590短署。06589明确复用root EXT-SANMING-NCL-1578-MAIN（既有p132–137日刻/时刻校勘），不可重登记为新古本。06590是不同馆号的物件线索，原页及版片/同底本关系未核，不能称独立文本证人。馆目有拼图验证，不操作。Commons[06589_1](https://commons.wikimedia.org/wiki/File:NCL-06589_1_三命通會.pdf) l104–129同号及1000页文件，旧SHA沿旧记录，不声称本轮重取。大陆NLC第3/4册复用EXT-NLC-CHINA-SANMING-TONGHUI-WANLI-JUAN2-BIRTH-TIME-BRIDGE；[第4册](https://commons.wikimedia.org/wiki/File:NLC892-411999029701-67187_三命通會_第4冊.pdf) l105–133、264–287说明卷二下、55页、万历间，provider列SHA1 790baba8f4b7abc2ab706db2ae8eff4651c270ff（未独立计算）。直接打开原PDF失败，备用下载亦失败，未获PDF对象/截图/目标叶；不反复下载，也不宣称目验。已知旧原件范围只包含既有计时靶点，本专题另待定位原页。

## D. 范围与NEXT

三项候选实质成果：生克方向及反向复算；本主/三主/三限传文作用域校勘；两馆号身份和旧原件复用。前轮无保存、引用不能复用之部分已实际重查； prior Lu Shen字面回执另附原checkpoint。全库新查询待当前精确HEAD CI；不把根定点读当全库查重。保留原页、异文、李虚中/子平史实、三限端点及五P0；待查重、原页后判断是否新增专题风险，不能自动合并至旧风险或正式来源。未新增历史规则、物理独立证人或谱系边；TRANSMISSION_IMPACT=NONE，排盘CLOSED。下一步优先独立早期紫微实际术式及宋元日干用法，避免同一明代外围连续扩展。高复杂度3项候选，目标5–10未达；实际转全表反向复算与已有原件复用，PDF两路失败后停止，可靠耗时未知，未完成正式准入。


## E. 2026-12-11｜本专题全库查询回执及较早注本的印页复核

精确HEAD `5ed3b55ba720fc1e2e4c565cd43392055cd3b494` / tree `8b5da04d10219d723ff8de14c0033adf19c90a50`，连续性[48592552798](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48592552798)/job149316174579 success，ledger重建及R2 PASS，18 Actions中17成功、主CI48592552951仍执行。查询 request blob c9945c8532b22428a702e58971e9961b6c4f0f11、manifest f4fd56f97899054148aea2e44a6ba3672424a78f，实际22词/371文件/1848记录、3命中文件、无截断。根命中06589、67187即本专题复用两ID；15CB和15CC仅命中《明史》艺文著录“三命會通”之EXT-TIANWEN-15CB-MINGSHI-V98-XINGXUE-18-WAN及EXT-TIANWEN-15CC-SHANGWU-CONGSHU-MINGSHI-YIWENZHI-P52-PRINTED-SCAN，与本卷目标段非同范围。06590与两受读定位字面未命中，未据此宣称完整书目不存在同名异项或新增正式来源。

### E1. 曇瑩題署《珞琭子賦註》1959补印本：有图纠正提取层错误

实际取得 [SSID-11199669 PDF](https://upload.wikimedia.org/wikipedia/commons/d/d2/SSID-11199669_%E7%8F%9E%E7%90%AD%E4%BA%88%E8%B3%A6%E6%B3%A8.pdf) 零基0、1、2、4、5、6、10页截图；11页截图失败，不宣称全文目验。零基1扉页題釋曇瑩撰，零基2版权页为叢書集成初編補印本，1939年12月初版、1959年10月补印、商务印书馆出版、上海市印刷四厂印刷。卷上印页1至3分别为零基4–6，印页7零基10。Commons对象页打开失败；没有下载原文件与独立计算SHA或原版叶图摘要，截图级证据非原字SHA绑定。复用既有 EXT-TIANWEN-15FF-R11-LUOLUZI-NLC416-20674（1939排印本）及13ZO、WEIZHAI、LUOLUZI三片；此为1959补印纸本扫描候选，是否与既有1939数字替身同印次/同一实际物件、底本及版面完全相同未核，不加宋代独立证言。

|位置|PDF截图直接核读|PDF提取层差异|含义|
|---|---|---|---|
|卷上印页1/零基4|甲日陽祿自亥長生中|l45自寅長生中|亥与寅分别为甲长生与临官；不能混同|
|卷上印页1/零基4|乙日陰祿自午死氣中|l45重复该句|不据提取层建立重句异本|
|卷上印页2/零基5，李同段|陽男陰女從生月順行|l56从生日顺行|月柱起运序列与生日时间折算分层|
|卷上印页3/零基6，李同段|從生月逆行|l70从生日逆行|顺逆起运的月参照一致|
|卷上印页3/零基6，王廷光段|三千六百日；百二十歲|l67三十六日；年二十岁|比例/周天OCR错误|

实算甲亥至寅顺行3步（若误读寅起寅则0步）、乙午至卯逆行3步；乙段“死氣”需在阴阳相反解释中理解，不直接将午指定为现代乙木死位。王注甲子阳男十二月24巳时至29申时为5日3时=63双时，按3日一年、每岁12月计算21月=1年9月，630日/360日=1.75年。此为文本模型复算，不推任一公历出生日期或现代回归年精度；起运距离按日时、顺逆运序按生月，两坐标分开。实际校对现代载体的提取错误非宋原刻异文；既有起运算法不重开。

### E2. 同卷印页7：本主参照及具备四柱的机械反例

零基10实见王廷光段年本、日主、遁月从年及遁时从日，紧接甲子年乙亥月戊子日庚申时实例。书页明确命甲子自死之金、乙亥绝火制、戊子日为本命之鬼，金火主本在亥子休囚。三层证据不可混同：
- 现代条件复算（甲=0，子=0）：甲年寅月丙起，亥月偏移9，得乙亥；戊日子时壬起，申时偏移8，得庚申。两项与印页相符；未校具体历日或独立出生史实。
- 甲子与戊子分别为海中金、霹雳火（今通行纳音对照），火克金与文中的鬼关系相容；若只用戊日天干土与甲年天干木，则是木克土、方向不同。足证此段不能单纯读作“日干为唯一十神坐标”；这里明确有年日纳音关系，非断命准确性测试。
- 此处有年本日主/年月日时、完整机械例及早期题署注家，但现见是1959补印，四库辑佚层、各注年代及宋元本原字仍待独立证据；不得把补印年、题署作者时代、原始术式出现年代混为一谈。

与三命通会E以前本主段术语可对照，但没有证明直接抄袭或特定文本依赖，不新增谱系边。两新增实质候选分别是有图纠错/顺逆与长生参照、四柱例及纳音锚点反例；与前波3项合计5项候选，均保存未正式准入。本轮原始历史物件图获取仍受限，使用可见后世补印页而不伪造古本；下一步领取SSID新查重后判断是否追加同系载体/靶点，不另计已知1939来源，继续独立早期紫微实际术式和宋元日干参照。68 OPEN五P0、Matrix222/222、graph819/581、1848/370、core CLOSED均不变；TRANSMISSION_IMPACT=NONE。


## F. 2026-12-11｜补印本专题精确HEAD查重及书页复核

精确HEAD `7aa87829bc319bf1a07ac9ea9892affa92f05186` / tree `24d54b2d6ca1a2a5db5609b9618fcf0c6f2e2f04`，连续性[48593151390](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48593151390)/job149318359935 success。请求blob 3c6f1a1b867bbbf70162aed7977e5d6cd1bf089b、manifest f4fd56f97899054148aea2e44a6ba3672424a78f；371文件1848记录、21词、3命中文件、无截断。命中13ZO的曇瑩折除受读、R11 EDITION的1939印本及R11 WEIZHAI的旧四家注馆目，已实际复核对应source IDs。SSID11199669等目标字面0命中，不等同无同本异名。原PDF直开失败后改由公开搜索精确命中打开同URL；本次重新取得零基2/4/5/6/10截图，确认1939十二月初版、1959十月补印、甲日亥长生、顺逆生月、三千六百日/一百二十岁、甲子乙亥戊子庚申及年本日主字形。旧证据复查不计新研究单元。新目标印页34–35、四家注卷3/5及五期复算见[新专题](TIANWEN-15FF-R11-LUOLUZI-FOUR-COMMENTARY-REFERENCE-CONTROLS-R1.md)，未正式准入。


## 2026-12-14：文明书局秦慎安校勘本94145的三主三限目标页定位（候选）

基线 0278f1b5ed5f1df41bd131ad8f2109f792b0640d、tree 5d5d1e1be96a58ffbe0c6436b510f8d7cb395336。精确HEAD 14 push runs中13 success、主CI clean-training-system 49228231123 in_progress（复查时）；连续性49228231049 success，未冒称全套验收。与同会话上轮已核R2 view/state及五非ledger权威绑定相同，五P0及69 OPEN保持。当前候选不改权威输入。前置语义查重：实际递归tree未截断，筛选94145、SANMING/TONGHUI、BENZHU、MONTH-HOUR、THREE-LIMIT、HENG等；实际读本篇及 SANMING-BENZHU-HUANJIA-NAYIN-CONTROL、SANMING-BENZHU-IMAGE-AND-STEM-COMPATIBILITY、SANMING-BENZHU-UNIQUE-NAYIN-STAGE-CONTROL、SANCHEN-ZHULUO-THREE-LIMIT-AGE-PALACE-REPLAY、15I及相关既有Matrix。既有三主三限结构、25/25/50年、日干历史归属分歧、NGJ识典脱字及本主互易均复用，不重算计新。另从同树实际复查 KOREA-FANGSHU-CHANGSHENG-CROSS-WITNESS、NANYANGTANG-FEMALE-CHANGSHENG-LOCATOR、JIELAN-MODERN-EDITORIAL-LAYER-AND-RULE-CONTROLS：拾星集八干生死/五局顺逆早已覆盖，HPA-ZIWEI-017天伤天使±5几何也有正式旧审计；全部跳过，不作为新增。

本次限于可能新增的1926物件定位和目标页提取层差异：
- [Commons物件目录](https://commons.wikimedia.org/wiki/File:NLC416-13jh000156-94145_三命通會.pdf) 著录NLC 13jh000156 / 94145、秦慎安校勘、文明书局发行、1926、2册、MG/B992.3/15/:1,:3；数字替身455页、18,622,972 bytes，供应方列SHA1 0585bf97a47dedbcadf78e657a896bfdd20c0550（未自行计算）。2023上传，不等于刊印年或明刊原书。根表实读秦慎安/文明書局命中 EXT-NTL-9900014379-YHZP-TEN-GOD-TABLE（同校勘者/发行机构/著录年而为《渊海子平子平真诠》v1，207页、NTL号不同），不是同一作品或同一物件，不能把旧本原页作为94145的目标页证据。根表未见94145完整物件标识，仍须执行根及全部392分片查重。
- [94145 PDF p111](https://upload.wikimedia.org/wikipedia/commons/2/23/NLC416-13jh000156-94145_%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83.pdf#page=111) 本次实际取得提取层l1928–1933：可定位年月、月日、日时三对及25/25/50，惟中限提取作“生日時”，与[四库卷二受读](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷02) 和[识典SK1610](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6ol1ufqd) l6 的生日有差别；后一识典NGJ l302则只剩生字。PDF还出现重复片段与缺漏；p111截图（零基110）、Commons页参数、852px页图及另一阅读器页均失败，容器DNS失败，未读图、未获字节。不称“生日時”是1926本原字异文，优先列提取层疑点，须独立目读目标页。比较对象为旧知三限的同段后出物件，非新规则、非唐宋原证。月/日/时单柱分限与三主两柱配对分立，任何中限字形变化亦不改变已知后出传文年数，端点未决；本轮不重复计算100年或作预测。
- 独立历史优先：该1926本仅为版本传播/电子提取质量控制候选；优先独立早期紫微原叶与宋元实际日干操作，不继续耗费外围重复截图探针。若找到可访问原图，核中限日/日時及同页本主、衡器文字，确认目标页与具体馆号后才讨论准入。不增加古代物理见证或谱系边。

保留1项待查重的范围候选，不计完成的新增历史证据。当前全库请求与此文原子保存于候选分支，未执行前不得声称全库零命中；1991来源/392分片、222/222、819/581、69 OPEN五P0、core CLOSED及NEXT不变。TRANSMISSION_IMPACT=NONE。


### 2026-12-14 重查边界
本轮实际重开Commons 94145馆目，l107、124–126、268、286–289、324再次确认455页、秦慎安校勘、文明书局、1926、2册及物件号。点击原PDF链接实际失败；未重现上一轮p111提取，故其「生日時」仍是待核候选，不能提高等级或作原叶异文。停止重复下载。PR377及主线clean-training-system实际均in_progress，未合并；既有查询请求保持不变，不冒称完成。另附钱大昕独立受读候选，另组查询待本组真实回执。


### 2026-12-14｜94145 全库字面检索实证及语义消歧（候选）
精确HEAD 33f9a0705fefb2c0f3bbcb4bd43b4eee38198682 / tree 5adc6c9f021afdab5a504e6e59c107586590757b；[continuity 49231828959](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/49231828959) job151457300630 success。日志实际返回 query_id 15ff-r11-sanming-qin-shenan-94145-20261214、request eed5d4315fa089d1139d81c66a46dc4919af35e4、manifest 14edbf5580ecc06c1b29fb32ff2ebea6826ac389、checkpoint TW-CHECKPOINT-15FF-R11-LINKAI-MINGWENHAI-ADMISSION-20261214；ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，393文件1991记录，14词4命中文件，未截断。94145=1、秦慎安=4、文明書局=3，其余0。逐一实读四命中文件：
- 根表ea2ab50479450c39ce3fc7a00ea91cd713bf4a60：94145只在EXT-SANCAI-HARVARD-1697-V8-LUMING的workflow run34559414507内；数字偶合，非馆号。秦慎安、文明書局命中EXT-NTL-9900014379-YHZP-TEN-GOD-TABLE，为1926《淵海子平子平真詮》v1，非目标。
- 14D 007e059e5199106545d0693595c63c81a5cfc869：EXT-TIANWEN-14D-NLC416-SHENFENG-1926、EXT-TIANWEN-14D-NLC511-SHENFENG-1929-V1，均《神峰通考》。
- HE-RUCHENG dda8ecaea2ac9c447fcef94e739a78d3de8b7bc1：EXT-TIANWEN-15FF-R11-NTL-9900014378-YAPAISHENSHU-1925，《牙牌神數》。
- REPUBLICAN-FU-WENSHAN 2ba8e544439df7338e75454b0434c89be83189a5：EXT-TIANWEN-15FF-R11-NLC416-99036-YUANHAI-COMPOSITE及EXT-TIANWEN-15FF-R11-NLC416-48929-SHENFENG-COMPANION，分别为《淵海子平子平真詮》与《神峰通考》。
在此命中范围无目标物件同一性证据，非全语义唯一证明。馆目候选可待限域准入，p111原字仍未见，不裁「生日時」。主CI49231829088读取时仍运行；仅保存查重回执及已有候选，不提前登记来源、不改变权威文件或算法。后续查询钱氏与上游纳音，保留本回执，不将全库字面未命中当作传承结论。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　94145 卷二三三影像复查

同一 PDF 现已读到整件，18,622,972 字节，实算 SHA1 0585bf97a47dedbcadf78e657a896bfdd20c0550 与上录一致。第111幅右起第四列作“生日為中限”，前次提取的“生日時”多一时字。年月、月日、日时三对与月、日、时三限并列，25、25、50年亦可见。此次提取定位 L1899，不以检索行号代替幅号。仅限该本，见[校读及整件 SHA256](TIANWEN-R1-JINGJI-TUPEI-RIXING-JIANFENG-20261230.md)第四、五节。保留旧查询及失败记录。
