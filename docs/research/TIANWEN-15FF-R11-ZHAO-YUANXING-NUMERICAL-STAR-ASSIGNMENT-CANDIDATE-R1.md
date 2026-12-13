# 15FF-R11｜元人赵元行星命转数、安命七曜编号与宋禧赠序（候选）
2026-12-13。固定正式父 87fb409ecde5e7b221aedb7dac9ad4ba3086b448 / a6aba59137f4f7ebd259cf822ebcabe8d1b356f2；state1.1701.0，1957来源/386分片，222/222，819/581，69 OPEN含五P0，core CLOSED。实际读取continuity run49122915388/job151108065103 success：逻辑ledger ad8028b092cfbf239900224ff86c729c61ad5a1c/5417728 bytes，registry1957、父69事项保留PASS；分页核验257项Actions中256 success、主CI最后仍in_progress。PR373/372仍open，未改其内容。上一准入后查重387文件1957记录、7命中、无截断，新分片ba64071b629ddb2a00e854c211cb95a2350fdf52六词准确命中；本批不重复计朝鲜四源。既有双史纲及路径名检索未见下列具体人名，但尚非全库语义查重。

## A. 地方志中的数值术式（新候选，明代回述元人）
实际读：
- https://www.shidianguji.com/book/NA02759/chapter/1m69w24f9yqkp l180–186；
- https://www.shidianguji.com/book/HY4707/chapter/1ksl736uaups9 l215–221；
- https://www.shidianguji.com/zh/book/HY4706/chapter/1kt8y16wu366h l341–343；
- https://www.shidianguji.com/zh/book/CADAL01034400/chapter/1l4bnbxmsxc7v l926–934；
- https://www.shidianguji.com/zh/book/NCL9910017268/chapter/1me2acvesb7s6 l12–22。
前两为嘉靖常熟县志卷九技学志传文，标元赵元行，出生年月日转数至时、五行之数、安命所属、以七曜中一星为用；第三为万历常熟县私志卷14星学赵氏转述。第四常昭合志稿卷32增总之、工作读数过七至五除/过九七除；第五民国袁树珊卜人传卷4读数残为生时得五、一火二木等，不能当作完整输入及独立古法，不因截短重建新规则。NA02759保存水一火二木三金四土五日六月七；HY4707有往/生、曰/日，HY4706大/火疑读，CADAL有至字及寿天。NGJ89241199901868425187章1lnlnuc0an4en及CTP594207仅搜索回显，后者直接find失败，不加独立全文核读。清康熙HY4708章1kslhh2vrytd2与HY0388章1k3t45ek8m61x亦仅搜索回显。上下文相似，可能同一方志传承而非多项独立事件。不能从题元证明该技术已有元代实物，更不能从安命一词认定紫微斗数。没有十四主星、五行局起紫微、日干财官映射、星盘原例；独立星命术式候选。

## B. 明刻目标卷实物定位（新候选）
- 台北国图03343，馆目 https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=c2daeb6683b844e58e3e9a669f8d4939fDYzMDQ00.ZNyK62nEyVh13vj8nmR7KLfI0FbQJbBg_4b3D03gzOs_&page=&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE1MzklJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNTM5JScgKSA1.Ngy98Rnx0J_GrSWmUtP3GZZwL8M4fiwqC_pfuyNIBC8_ 搜索回显1539嘉靖己亥、13卷6册、9行18字、翁同龢批本；实际打开 https://commons.wikimedia.org/wiki/File:NCL-03343_常熟縣志.pdf l101–143，712页185.33MB，馆目与镜像同物件，未核第九卷原字。
- 国图02293/14005，实际由类别链接打开 https://commons.wikimedia.org/wiki/File:NLC892-411999005124-14005_嘉靖常熟縣誌_第9冊.pdf l101–151，71页21.71MB、卷之九、嘉靖刻本、9行18字。实际点击原PDF https://upload.wikimedia.org/wikipedia/commons/d/d9/NLC892-411999005124-14005_%E5%98%89%E9%9D%96%E5%B8%B8%E7%86%9F%E7%B8%A3%E8%AA%8C_%E7%AC%AC9%E5%86%8A.pdf 返回Internal Error，未获PDF或目标截图；目录级定位，不以屏幕失败裁原字。
- Harvard T3205 9203.7a DRS50644610 v6卷八九112页90MB，Commons馆目搜索回显首册及卷一二抄配、卷十十一抄补；具体卷九尚未目验，后续先核馆方 IIIF https://iiif.lib.harvard.edu/manifests/view/drs:50644610 与具体叶。不能把三目录当三独立古本文字票。明刊1539馆目是目前可定位的回述层；原版本、叶面、此前常熟志及更早源待查。

## C. 七曜编号、跨术数共有数与算法歧义（新机械反控制）
《尚书·洪范》https://zh.wikisource.org/wiki/尚書/洪範 搜索回显五行水1火2木3金4土5，和地方志可辨前五号相同，非五行相生循环次序；六日七月作为日月曜编号，非农历六月七月、七曜星期序。此仅坐标相同，不证赵氏直取洪范，也不合并梅花取八卦数、六壬月将或紫微五行局。

实用JS对正整数1..60进行条件反控制，不把N认定为出生年月日时如何相加或历史合法范围。A：若N>9先减7，否则若N>7减5，循环至1..7；B：先用>7减5，循环（因此>9规则失效，仅作错误优先级反控制）；C：先>7减5再>9减7，各至多一次；D：标准七取余1..7。实际结果 {"domain":"arbitrary positive integers 1..60, not reconstructed birth inputs","highVsLow":44,"highVsMod7":16,"singlePassOutside1to7":43}。样本：
| N | A | B | C | D |
|---:|---:|---:|---:|---:|
|8|3|3|3|1|
|9|4|4|4|2|
|10|3|5|5|3|
|13|6|3|8|6|
|14|7|4|9|7|
|15|3|5|3|1|
|20|6|5|8|6|
|60|4|5|48|4|
A/B均收敛至七号，但44/60不相同；C有43/60超出编号范围；A与D有16/60不相同。N=10的A=3/B=5，可能分别落木/土。故即使原字确定，条件优先级、重复次数、初始数值和零值规则仍不足；不能补成标准模七或运行算法。尚无实际古例输入输出校验，未新增产品规则。

## D. 元末宋禧《赠程隐微序》（新独立接受史候选）
实际读 https://www.shidianguji.com/zh/book/SK2876/chapter/1m1ewzygr3d3d l5–6：金华程隐微晚年为术家，所见电子字绪形五星（疑字不改）；宋禧引韩愈李虚中墓志的名望、年时说与服食身故叙事，再对术者自身不能预知寿数提出质疑。韩集东雅堂卷28及别本韩文考异卷28搜索回显原句先处其年时及生年月日、学者传法卒然失之；宋禧不是唐人第二独立证据，省略原墓志出生字段，不可据年时概括裁为四柱。其程氏叙事与韩文引用应分开；作者不知程氏术是否比李氏高，百不失一二为修辞或传闻，非统计准确率。CTP提要248958搜索回显宋禧至正庚寅1350乡试、洪武修元史、四库馆臣从永乐大典辑文并称各题年月皆至正间；此是编纂者年代报告，未获该序具体日期（识典标题未显示）、原永乐大典叶或古抄本。不得把归属元、辑佚及实际成文年混同，不因五星等词归为紫微斗数。

## E. 范围及下一步
实质新候选四组（赵元行原传文/依存反控制、两具体藏本及哈佛路线、数字条件反控制、宋禧赠序）；本轮尚未正式准入，查重24词limit20；洪范等通用词可能多匹配，若截断按身份词细分，不误判零命中。查重后优先证实最早明刊卷九原字与独立方志源、宋禧序原辑年月，之后仅准入有明确新增范围的记录。五P0及所有旧风险保留；无核心、图谱、matrix、正式计数变动；TRANSMISSION_IMPACT=NONE。非历史终验。


## 续审：弘治名录提前、嘉靖术式页位、金松隐同期文献与除数语义（2026-12-13）

固定父 b300fb826d04bd1a86582f30015c880d1fa6d1ad / 23f021ef5282340e983a3a48e5312bcdb335c39f。continuity run49123797164/job151110859734 success；逻辑ledger ad8028b092cfbf239900224ff86c729c61ad5a1c/5417728 bytes，registry1957、69父项保留。18 Actions中17 success主CI最后in_progress。实际上一查询回执：
```json
{
  "query_id": "15ff-r11-zhao-yuanxing-numeric-stars-song-xi-20261213",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JOSEON-CURRICULUM-CATALOG-ADMISSION-20261213",
  "request_blob_sha": "0530715cdb0f4cd88b3c53e8585f2c62544a714b",
  "registry_manifest_blob_sha": "e6bd1d7b960bed97b8714448d963dd2ffffb293a",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 387,
  "records": 1957,
  "matching_files": 0,
  "per_term_matching_files": {
    "14005": 0,
    "248958": 0,
    "594207": 0,
    "50644610": 0,
    "趙元行": 0,
    "赵元行": 0,
    "過七五除": 0,
    "过七五除": 0,
    "過九七除": 0,
    "过九七除": 0,
    "1m69w24f9yqkp": 0,
    "1ksl736uaups9": 0,
    "1kt8y16wu366h": 0,
    "1l4bnbxmsxc7v": 0,
    "1lnlnuc0an4en": 0,
    "1me2acvesb7s6": 0,
    "NCL-03343": 0,
    "411999005124": 0,
    "程隱微": 0,
    "程隐微": 0,
    "1m1ewzygr3d3d": 0,
    "庸菴集": 0,
    "緒形五星": 0,
    "洪範": 0
  },
  "hits": [],
  "truncated": false
}
```
24词零命中、无截断，仅字面，不证明所有材料独立。再查两个历史史纲及路径名，未见金松隐、常熟志专题；语义查重仍须实际结果。旧PR372/373未改。

### 1. 更早的姓名著录（新增）
实读识典CADAL02050947卷四 https://www.shidianguji.com/zh/book/CADAL02050947/chapter/1l84cghwev38m l2116–2149：方技门元赵元行、国朝金松隐；现行该章星命一词find零，但转录明显缺句，不能断古本只载姓名或无技术正文。序/凡例 https://www.shidianguji.com/zh/book/CADAL02050947/chapter/1l84cd65ei2pa l6–16 明述元卢镇15卷、张洪8卷、弘治4卷的修志关系。苏州方志办 https://dfzb.suzhou.gov.cn/dfzb/zjdd/202510/1e42ffc6cc2346118d60950d35beab14.shtml l18–30 列1503刻本、常熟市图书馆及2025点校本，2019回顾 https://dfzb.suzhou.gov.cn/dfzb/fzxh/201907/5d547e47f2854816926eda802b908821.shtml 搜索回显1499成、1539成、1617成及1362《至正重修琴川志》。明嘉靖冯汝弼序 https://www.shidianguji.com/book/NGJ89241199900512413914/chapter/1lpvooor7cd2e l6–15 明述依据旧志修纂。故1499编纂层/1503存刻目录可比1539提前年名著录约40/36年（按不同时间层），并非1503目标原叶已经核字、元代技术成立或已证嘉靖该段直接抄弘治。更早1362是否含二人相关文，尚未取得，不虚报无文。北大CADAL02050950馆目 https://commons.wikimedia.org/wiki/File:CADAL02050950_弘治常熟縣志（四）.djvu l100–129,190–206：198页，3,729,775 bytes，平台SHA1 5499311852539abe889be336dc4b8f0be65d05cb非自行hash。上海图书馆 GJ2306709 https://commons.wikimedia.org/wiki/File:Shanghai_(弘治)常熟縣志四卷.pdf l107–146：430页清抄本，非1503刻。两原件点击失败；CADAL02050950未核目标图像，不添加实物票。

### 2. 嘉靖原文路径及后出异文（新增定位）
实读NA02759 l182–186、HY4707 l217–221、HY4706 l341–343、CADAL01034400 l928–930；康熙HY4708新增实际受读l1571–1589，年月日与年日月、后出总之/至字等保留。嘉靖扫描 https://upload.wikimedia.org/wikipedia/commons/4/44/NLC892-GBZX0301013711-270513_%EF%BC%BB%E5%98%89%E9%9D%96%EF%BC%BD%E5%B8%B8%E7%86%9F%E7%B8%A3%E5%BF%97_%E5%8D%81%E4%B8%89%E5%8D%B7_%E7%AC%AC8%E5%86%8A.pdf#page=26 实际打开提取l330–336，编号与两除数可辨，但零基25、0、1截图全部失败。Commons分类元数据55.22MB、70页，未成功打开个别文件馆目；不把提取或visual描述当目验。NGJ89241199900512413914章1lpvoqovklibu l370丢字，非异术证据。台北国图03343实际馆目l35–56（见候选分片），确系1539刊本、翁同龢批；CiNii BN02157235 l10–28,249–268 为1965.11台湾学生书局据国立中央图书馆嘉靖本影印2册，不增独立古本。Harvard manifest仍未取。仅馆目及传文，不扩大原字级。

### 3. 除数而非单纯减数（新增可复算反控制）
原文“用零数”提示除后余数解释必须并存；上一轮仅循环减法不足。实际JS 1..60任意正整数（非古法出生输入范围）：A循环>9减7否则>7减5；B原始优先除余：>9取模7，否则>7取模5，否则不变；C同B但零余按相应除数计；D先>7取模5再>9取模7作为顺序遮蔽反例。结果 {"zero":[14,21,28,35,42,49,56],"wrapVsRepeat":14,"rawVsRepeat":21,"seqVsRaw":46}。B有7个零余输入无法配现有1..7号；C与A 14/60不同，D与B 46/60不同。N14：A7、B0、C7、D4；N10：A3、B3、C3、D0。除数阈值、初始转数方法、零余、重复条件未有古例，不能裁通用模七，亦不向梅花整八取坤、整六取上爻或六壬规则移植。测试非预测。

### 4. 金松隐两篇同时代作者文本（新增独立作品范围）
实际读王行《半軒集》卷五 https://zh.wikisource.org/wiki/半軒集_(四庫全書本)/卷05 l130–131；记海虞金氏以出生岁月日時起数，作者自述与其交往，记录金氏强调修身及慎行，不因所谓富贵寿夭而废人事。识典 https://www.shidianguji.com/zh/book/NGJ892411999030814154163/chapter/1lvp5ee3xq9ln l57–60 漏日、海户有鼓丈夫等，保留电子异读，不裁原字或三输入术式。王行序有今年春未见具体年款，不以卷五邻篇年份移植。高启《大全集》卷四 https://zh.wikisource.org/zh-hant/大全集_(髙啓,_四庫全書本)/卷04 l163–164 赠诗同题名金松隐、瞽师、虞山及金陵活动，明列鬼谷数，诗称异传；不同作者文本互补，不作两份实测或直接鬼谷传承。王行序不列鬼谷法完整算法，高诗不列出生各字段。后志将其归星卜是后出分类。与弘治列明代金氏相符，不与赵氏合并、无师承关系或同公式证据。

### 5. 冻结十条待准入候选
新增候选分片 docs/research/TIANWEN-15FF-R11-CHANGSHU-NATAL-NUMBER-AND-JIN-SONGYIN-CANDIDATE-SHARD-R1.json：8条受读（弘治/嘉靖/万历/康熙/常昭五个不同文本范围、宋禧、王行、高启），2条机构馆目（1503/2025及03343）；后出方志依存、数字镜像、影印本不增加古代独立证人。实际复读宋禧SK2876 l5–6，仍是韩文依存＋程氏五星术叙事。新24词query 15ff-r11-changshu-hongzhi-jin-songyin-ten-bounded-20261213（历史归一词可能命中，须以回执为准）。尚未正式准入；此次五组实际研究增量：弘治前名录、嘉靖物件页位和康熙传文、余数反控制、王行序、高启诗（馆目与候选冻结不另计）。非历史终验，无新传承边、风险关闭、算法或六权威变化。下一轮完成查重后限域预检十条（按命中结果缩减）；不再重复寻找相同原PDF，转独立早期证据，保留更早琴川志和目标古叶缺口。state1.1701.0、1957/386、69 OPEN五P0、222/222、819/581、core CLOSED，TRANSMISSION_IMPACT=NONE。


## 限域准入预检（2026-12-13）

实际恢复固定HEAD 9be4238ccdf1bac4645fe1827e9c33fc45b46e94 / tree 005984cefd2ccff23f6a835c45d9db8ac4816478；continuity run49124407467/job151112775293 success，实际SHARDED逻辑ledger ad8028b092cfbf239900224ff86c729c61ad5a1c/5417728 bytes，六binding、storage与manifest相符，24正规分片，1957/386、69 OPEN五P0、222/222、819/581、CLOSED。主CI最后查询仍in_progress。24词全库查重回执如下，仅字面查重，非独立性裁决：
```json
{
  "query_id": "15ff-r11-changshu-hongzhi-jin-songyin-ten-bounded-20261213",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JOSEON-CURRICULUM-CATALOG-ADMISSION-20261213",
  "request_blob_sha": "62b4a2cb3b965aab3cd3bed885001990fb19a0c6",
  "registry_manifest_blob_sha": "e6bd1d7b960bed97b8714448d963dd2ffffb293a",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 387,
  "records": 1957,
  "matching_files": 0,
  "per_term_matching_files": {
    "270513": 0,
    "趙元行": 0,
    "赵元行": 0,
    "金松隱": 0,
    "金松隐": 0,
    "金松隠": 0,
    "1l84cghwev38m": 0,
    "CADAL02050947": 0,
    "CADAL02050950": 0,
    "GJ2306709": 0,
    "GBZX0301013711": 0,
    "1m69w24f9yqkp": 0,
    "1kt8y16wu366h": 0,
    "1kslhh2vrytd2": 0,
    "1l4bnbxmsxc7v": 0,
    "1m1ewzygr3d3d": 0,
    "程隱微": 0,
    "程隐微": 0,
    "半軒集": 0,
    "半轩集": 0,
    "1lvp5ee3xq9ln": 0,
    "1e42ffc6cc2346118d60950d35beab14": 0,
    "03343": 0,
    "鬼谷數": 0
  },
  "hits": [],
  "truncated": false
}
```
十项预检资格复核：八项受读、两项馆目；五个时代层方志均为各自限定段落而非五个元代独立证人；宋禧转引韩文非独立唐证；王行、高启不同作者文本只证各自叙述；两馆目非原字票。原初数、除法和余零规则无古例；原叶与传承未证。所有既有风险含五P0保持。沿用13CU族标识，预检目标1967/387，正式计数仍1957/386，未获只读预检及正式原子发布回执前不加计。TRANSMISSION_IMPACT=NONE。下一步独立早期紫微与宋元日干术式。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: ten bounded Changshu, Song Xi, Wang Xing and Gao Qi records (eight received texts, two bibliographic controls); 1967 sources/387 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve Hongzhi name versus Jiajing technique, dependent local retellings, zero remainder and divisor priority alternatives, original glyphs and precise composition dates, Guigu attribution versus direct lineage; no independent ancient copy, prediction or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
