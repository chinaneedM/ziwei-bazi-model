# 15FF-R11｜《目前集》〈子平五星〉与《已瘧编》的文本依存及混合影印控制（候选）

2026-12-08。固定远端 HEAD 00305110dde29cd326023865552b3da7d75f4b7c，tree 888aedee6e77bc5903a102180a754bde9edff77f。20个精确HEAD Actions：19 success，clean-training-system仍in_progress；continuity 48000740252 success，实际日志 state1.1662.0、registry1752/349、222/222、63 OPEN、R2 view 6803 bytes PASS。前轮读取五非ledger binding、storage及manifest/tree并复核全部五P0投影；本会话未独立逐片重组4777543字节台账，不声称完整本地重放。只保存候选取证，不准入正式来源或修改权威状态。

## 1. 受读文本关系

- [目前集 JDLS0135 〈子平五星〉](https://www.shidianguji.com/zh/book/JDLS0135/chapter/1li0o8mgx6ucq) 实读 l6–8：四类术数排列、士大夫评价、徐居易五季隐居传闻、宋末徐彦昇的区别叙述，连续次序与[已瘧编 HY5912](https://www.shidianguji.com/zh/book/HY5912/chapter/1kuso97ilswf9) l14 高度一致。异文包括闻/问、暗合/谙；目前集在其后转述韩愈李虚中墓志，已瘧编则转入日主的历日解释。只证明受读层高度共享文字，方向、直接抄写与共同中介未定。不得算成两份独立创始人证据。
- [古今图书集成艺术典630](https://zh.wikisource.org/zh-hant/欽定古今圖書集成/博物彙編/藝術典/第630卷) l231–233 明标己瘧编，后段读日干，HY5912受读作日于。是后出摘引与电子受读异文，不是独立宋代证言。
- 目前集没有给出该段日干取用的实际计算步骤；不把传闻当生平确证，不把作者对命术评价视作效验实测。保留此前刘玉专题。

## 2. 版本与影印依存

- [北京市古籍保护中心名录237](https://www.bjgujibaohu.com/recommend/default/detail?id=237) 实读 l12–30：首图明刻二卷一函四册，九行十八字，版框20.6×13cm，第三批国家珍贵古籍名录08626；本身无作者题署，馆方据后世版本比勘归赵南星。目标叶未见。
- [中研院联合目录 PK_ID=101461](https://rarebookdl.ihp.sinica.edu.tw/rarebook/Search/Monograph/Basic/View.jsp?PK_ID=101461) 实读 l14–41：哈佛 T9117 4842，馆拟总题赵忠毅公全集二十一卷，七册，万历至清初赵悦学等递修本，内含目前集二卷。不能给该分册具体印次或直接归入首图本。未取得目标图像。
- [陈东辉《日本的汉语史研究之历史与现状》东华汉学4（2006）](https://rc019.ndhu.edu.tw/var/file/56/1056/img/2548/881858202.pdf#page=65) 实读 l952–957并实际查看PDF零基64（印277）截图：1974日本汲古书院影印集成所收匿名明刊与上海图书馆光绪高邑赵氏本的卷目和版本相合；1989上海古籍重印用后者补题词、残页及不清版面。学者报告推断重用明旧雕版。并非本轮亲核两套原书，不能把整套现代影印固定为单一实物，JDLS0135数字底本及目标叶具体来自哪一物件未绑定。馆方1997引文与2006论文也不得当成独立古本投票。

## 3. 结论及停止条件

本项仅为旧有刘玉传说链的来源依存反控制。未获得宋元新日干机械证据、古叶原字、直接传承或新独立古本票。18词全库请求随本候选保存；在收到精确HEAD全库查重并完成版本语义去重前，不称新来源已准入，不称查重零命中。无新增风险裁决、图谱边、Matrix或算法变动；所有63 OPEN与五P0保留。TRANSMISSION_IMPACT=NONE（仅候选依存问题）。NEXT：收取查询回执后归并旧刘玉研究，不扩大赵氏外围，转独立宋元实际日干术式与早期紫微安星；不终验。

## 4. 2026-12-08｜精确HEAD全库回执、旧刘玉来源归并与唐墓志转引反控制

基线 HEAD 6170451998c242265b846ee23fdac8cd9f38c8ec／tree 9424fa6c411e202e6eaee794ec5f919aabc17eb9。20 Actions 19 success、clean-training-system in_progress；[continuity 48002463449/job147260645375](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48002463449/job/147260645375) 实际日志同HEAD SHARDED PASS、逻辑ledger 820c0553cd6a046dabbf689712cd70753aa34225／4777543 bytes、父63/63保全、registry1752/349、view6803 bytes PASS、state1.1662.0。当前同会话已复核view全部五P0；未在连接器独立重组21片。无六权威输入更动。

### 4.1 完整字面查询回执

```json
{"query_id":"15ff-r11-muqianji-edition-dependence-20261208","checkpoint_id":"TW-CHECKPOINT-15FF-R11-TAOKAI-YEAR-DAY-ADMISSION-20261208","request_blob_sha":"b83981954fa23d8fa09a5975e20a862617599128","registry_manifest_blob_sha":"ff8bcfc57ddd9782cd11ccb1254fa8badc0d9441","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":350,"records":1752,"matching_files":2,"per_term_matching_files":{"目前集":0,"子平五星":0,"趙南星":0,"赵南星":0,"JDLS0135":0,"1li0o8mgx6ucq":0,"08626":0,"味檗齋遺書":0,"味檗斋遗书":0,"T9117":0,"101461":0,"明清俗語辭書集成":0,"明清俗语辞书集成":0,"881858202":0,"HY5912":1,"1kuso97ilswf9":1,"己瘧編":0,"已瘧編":2},"hits":[{"path":"docs/research/TIANWEN-15FF-R10-HISTORIOGRAPHY-AND-PATTERN-SOURCE-SHARD-R1.json","blob_sha":"7098d26c6f64b24cbb9e531905a1673ce0397285","terms":["HY5912","1kuso97ilswf9","已瘧編"]},{"path":"docs/research/TIANWEN-15FF-R11-LIU-YU-BAICHENG-HOLDINGS-SOURCE-SHARD-R1.json","blob_sha":"0d44f1686a119071a89adb9ea762702310a1c856","terms":["已瘧編"]}],"truncated":false}
```

两命中分片已全读：既有刘玉六个ID为 EXT-TIANWEN-15FF-R10-LIUYU-HY5912、LIUYU-1647-CATALOG、LIUYU-1939-CINII（同一EXT-TIANWEN-15FF-R10-前缀），EXT-TIANWEN-15FF-R11-LIUYU-NCL-1618-15295-0029、BAICHENG-NLC892-CBM1244-371132、LIUYU-SSID12905570-1939-SURROGATE（同一EXT-TIANWEN-15FF-R11-前缀）。旧ID与证据级别不变。赵氏物件识别词零命中只限此18词字面检索，不是全库语义唯一证明。归入[刘玉旧专题](TIANWEN-15FF-R10-LIU-YU-YINUEBIAN-DAY-MASTER-ATTRIBUTION-R1.md)作为依存反控制；不新增独立作者归属票，不再重复登记HY5912。

### 4.2 墓志引文的限定差异

实际重开 [JDLS0135](https://www.shidianguji.com/zh/book/JDLS0135/chapter/1li0o8mgx6ucq) l6–8、[HY5912](https://www.shidianguji.com/book/HY5912/chapter/1kuso97ilswf9) l14–16、[首图馆目](https://www.bjgujibaohu.com/recommend/default/detail?id=237) l12–30；另直接读取[全唐文系墓志](https://zh.wikisource.org/zh-hant/殿中侍御史李君墓誌銘) l109–113、[四库东雅堂集注卷28](https://zh.wikisource.org/zh/東雅堂韓昌黎集註_(四庫全書本)/卷28) l129。复用[13ZD唐代李虚中专题](TIANWEN-13ZD-TANG-LIXUZHONG-SIKU-CRITICAL-RECEIVED-WITNESSES-R1.md)的既有813纪年范围，不重计旧文献。

| 对校位置 | 韩集／全唐文受读 | 目前集数字受读 |
| --- | --- | --- |
| 出生参照句 | 年月日所直日辰 | 年月目辰（数字受读如是） |
| 评价范围 | 利不利 | 此三字未见 |
| 命中叙述 | 百不失一二 | 百不失一 |

前者两入口同见「所直日辰」、利不利、百不失一二。后者另有支千、年月目等疑似识读问题，故只作电子受读层文字差异，不裁赵氏原刻删字、异写或数字误提取环节；不能把“百不失”当作经验统计。韩文后续还称学习其法者后来失之，非普遍可重复验证。现有13ZE纪昀句读争议保留：无明确独立时干／时支字段，也无排除时参照的充分证据，不裁三／四柱、日主十神。唐墓志原作年代、后刻本、现代转录分别处理。

另检索到[哈佛DRS50366421第14册PDF第37幅](https://upload.wikimedia.org/wikipedia/commons/f/fd/Harvard_drs_50366421_%E6%98%8C%E9%BB%8E%E5%85%88%E7%94%9F%E9%9B%86_v.14.pdf#page=37)，工具提取可定位目标文字；实际尝试PDF截图零基36、37均不可访问，文件说明页亦未打开；[同套第11册说明](https://commons.wikimedia.org/wiki/File:Harvard_drs_50366421_昌黎先生集_v.11_書_序.pdf)载东雅堂翻刻宋世綵堂本、T5308 0295、明1465–1620区间、2014电子再制。仅同套候选定位；未核第14册目标字、馆方原件、独立底本、页hash或全库针对50366421查重。不据其日期把明本变为宋本，暂不扩大同一受阻取源路线。

### 4.3 收束

已完成本轮候选字面查重及旧专题交叉索引，仍非正式来源准入。赵氏转引、原刻字形、同底本关系及独立见证均待证；现有已登记刘玉六条保持原状。没有新增宋元日干操作或明前斗数实际安星证据。保持1752／349、222/222、819/581、63 OPEN五P0、core CLOSED，TRANSMISSION_IMPACT=NONE（未证明直接承袭）。NEXT：退出本次明代传说外围，优先宋元同时代实际日干操作与独立早期斗数术式；无终验。
