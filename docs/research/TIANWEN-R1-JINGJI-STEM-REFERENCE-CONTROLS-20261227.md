# 《五行精纪》卷十六的三种参照与欧阳永叔生日异说

2026-12-27　天问八字史校读。**国图 2621 的书影上有“丁未月”。** 欧阳永叔例的月柱挤在两列小字里，电子文本没有收进来。另一个问题关乎日期。就书里写的丙辰日而言，飞马可以复算。若沿用年谱的六月二十一日，再采用乙未朔，连日支和实生时干都会改变。两件事应分别核查。

## 一、前置查重与本次范围

父 HEAD `fbb2fcb1ac43ffe570d35c48096bf00f719670ee`，根树 `8318ea84108d68eb57904c1e1e09b15affbde55a`，docs 树 `97bc2c189532339ff860f0ca3918615317f4dfb2` 共 4364 项，research 树 `ea03b5d6f5ed5c150ea4028638de3e9e96578026` 共 3675 项。依完整 R1 专题语义查重前置门先筛实际文件名，JING.JI、WU.XING、K3.437、20941、1144、DAY.STEM、YEAR.STEM、HOUR.STEM、REFERENCE、LUOLU、13ZM、14U、15CG、OFFICER、LU.SHEN、HISTORICAL.OUTLINE、DUAL.HISTORY 等，另补 HORSE、YIMA、CHEN、XIAO、OUYANG、OU.YANG、ZHOU.BI、V16、ZI.XU、JIN.SHU.MING、JINGDE、TIANYU、KOREAN.HOLDINGS 等，docs 452→573，research 428→526。检索树内 4190 件 md、txt、解码 JSON、csv、yml、yaml、py，逐条查根 647 及全部 408 片 1393 条，合计 2040 个不同来源 ID。下列为命中文件数／来源记录数，组间可重叠。

- 五行精紀、精記、鈎古集、廖中及异写等 387／84，馆号 20941、11440、11441、2621、CNTS-00047981911、06857 等 213／36，年日时干取用、主本、官禄等 269／14，卷十二至十六、十九、三十一等宽筛 287／69。
- 驛馬、飛馬、遁至午、JINGJI.HORSE、V16.HORSE、三人名号等 64／8。陳侍郎、歐陽永叔、蕭昭／注／固學士、壬申年甲辰月、丁未年丁未月、乙酉庚辰時及三章 ID 等 4／3。蕭昭诸候选、金書命訣、乙酉日庚辰、卷题、114453、209416 等 34／5。
- 选定传记对照后补查歐陽修／脩、景德四年、SK2370、1l9gnyp04xyco、六月二十一日寅時等 2／0。周必大、王瑞来、孙彦撝、于役志、文忠集、1llyhy8c4855w、1l46b277btq1f、續資治通鑑長編、乙未朔、戊申朔、104732、997417 等 22／4。补查勺湖志、KOL000021672、並紫虛句／局、上清飛馬、乙卯与戊寅并见等 14／1。恢复的遗漏风险台账另查，TW-OPEN-0062 的指迷赋与 0069 的午顺逆均保留。

[早期记录](./TIANWEN-15FF-R-UPSTREAM-CROSS-CIVILIZATION-ORIGIN-COVERAGE-CHECKPOINT-R1.md) 原按马库计重，已列两章定位。[卷十六旧报告](./TIANWEN-15FF-R11-JINGJI-HORSE-BOUNDED-ADMISSION-R1.md)与[三条登记](./TIANWEN-15FF-R11-JINGJI-HORSE-CANDIDATE-SHARD-R1.json)已区分陈、欧阳两例的虚拟午柱和实生时柱。复核 [PR373 首次试算](https://github.com/chinaneedM/ziwei-bazi-model/pull/373#issuecomment-7659866615)、[受读](https://github.com/chinaneedM/ziwei-bazi-model/pull/373#issuecomment-7670888489)、[查重回执](https://github.com/chinaneedM/ziwei-bazi-model/pull/373#issuecomment-7671192974)，这些试算及电子异文均复用。[韩国藏本登记](./TIANWEN-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-SOURCE-SHARD-R1.json)及[年日主本专题](./TIANWEN-15FF-R11-WUXING-JINGJI-NIAN-RI-ZHUBEN-MECHANICAL-CONTROL-R1.md)已收 CNTS 馆目。[正式回执](../operations/TIANWEN-R11-BOUNDED-SOURCE-ADMISSION-CASES-R1.json)核到 `15ff-r11-liyan-jingji-horse-20261213` 与 `15FF-R11-wuxing-jingji-kyujanggak-holding-control-20261202`。

另核[八字史纲](../TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md)卷十八食神年干例、[阅读稿](../TIANWEN-BAZI-HISTORY-READING-DRAFT-R1.md)及[卷十一专题](./TIANWEN-R1-JINGJI-V11-YAN-AND-FOUR-JIA-20261227.md)欧阳修撰晏殊碑、[覆盖台账](../TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md)、[四注](./TIANWEN-15FF-R11-LUOLUZI-FOUR-COMMENTARY-REFERENCE-CONTROLS-R1.md)五子元遁、[卷二十八驿马例](./TIANWEN-R1-JINGJI-TWELVE-HORSE-GODS-JIANGQIAN-CROSSWALK-20261224.md)及[续校](./TIANWEN-R1-JINGJI-TWELVE-HORSE-GODS-RECENSION-ERRATUM-20261224.md)。本次补卷十六书影、蕭例第二组同位解、四干换位及欧阳生日异说对该格的影响。不重计旧来源，不用本地检索代替承载提交的全库查询。

## 二、三路书影的前向勘误

数字幅从 1 起，左右依显示方向。下列为实际目验的公开缩图。N 是[国图 2621 第三册 209416](https://commons.wikimedia.org/wiki/File:NLC892-2621-209416_五行精紀_第3冊.pdf)，抄本，出版年不详。Q 是[国图 06857 第三册 114453](https://commons.wikimedia.org/wiki/File:NLC892-411999013122-114453_五行精紀_第3冊.pdf)，馆目题海虞瞿氏恬裕斋清抄本。K 是[韩国国立中央图书馆 CNTS-00047981911 第三册](https://commons.wikimedia.org/wiki/File:CNTS-00047981911_3_五行精紀.pdf)，KOL000021672 木板本，34 卷 6 册、11 行 20 字。本次不据作者栏、题署或例中宋人给三件抄印本定年。K 与藏书阁 K3-437 分列。

| 段落 | 图幅及观察 | 可以修正的范围 |
|---|---|---|
| 飞马日表与陈例 | [N70](https://commons.wikimedia.org/w/index.php?page=70&title=File:NLC892-2621-209416_五行精紀_第3冊.pdf) 左列四季日午时，下题作“飛馬各干格”，诗中用“共干”。[K117](https://commons.wikimedia.org/w/index.php?page=117&title=File:CNTS-00047981911_3_五行精紀.pdf) 下标印页 116，表后多一天干得用句及神白經小字，题作“飛馬共干格”。[N71](https://commons.wikimedia.org/w/index.php?page=71&title=File:NLC892-2621-209416_五行精紀_第3冊.pdf) 右起第二、三栏见陈例四柱、庚起遁午、与生年同干 | 陈例以 N71 为底。K117 左边日干首现笔画不清，不据后文反填首字。各、共两题并存 |
| 欧阳例与上清 | N71 右起第四栏另起“上清飛馬食祿格”，第六栏“丁未年”后、丙辰日之前有小字两行，右丁未、左月。[K118](https://commons.wikimedia.org/w/index.php?page=118&title=File:CNTS-00047981911_3_五行精紀.pdf) 印页 117，紧接陈例末，第二栏同题，第五栏同一行大字连写丁未年、丁未月。末见並紫虛等小字，再起驿马同贵神位 | 2621 抄页存月柱，排字层级有别。上清在两幅都与下题连排。保留原电子标点作受读记录，不把上清移作陈例尾署，亦不由此认定独立古书或作者 |
| 萧例的日字、合与段尾 | N71 最左末“蕭”接 [N72](https://commons.wikimedia.org/w/index.php?page=72&title=File:NLC892-2621-209416_五行精紀_第3冊.pdf) 右起“昭學士”。[Q10](https://commons.wikimedia.org/w/index.php?page=10&title=File:NLC892-411999013122-114453_五行精紀_第3冊.pdf) 右起第三栏起人名。[K119](https://commons.wikimedia.org/w/index.php?page=119&title=File:CNTS-00047981911_3_五行精紀.pdf) 低清只作接缝，[K120](https://commons.wikimedia.org/w/index.php?page=120&title=File:CNTS-00047981911_3_五行精紀.pdf) 第一栏续乙酉日 | N72、Q10、K120 都可见“乙酉日庚辰時”。庚禄在申之后 N72 多一寅再接與乙合，Q10、K120 无这个寅。三幅在經略廣西后均有金書命訣小字，接玉門關集云。保留 N 字面，以下以 Q、K 的合句复算。段末所署之书、引文起点和成书年分别待考 |

电子对照采用 [N 卷十六](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvlvwqz36) L249–305、[Q 卷十六](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyja9vsz2mz) L135–164、[恬裕斋另一入口](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoajbh2kaa) L8–32。前两入口在萧例乙酉后都没有日字，另一入口有。旧报告的“2621 缺月”限于 N 的电子文本。此处所取丁未月据本册自己的小字，不是从别本移来。未判小字是不是后补、谁补、何时补。Q 第 9 幅仅取得 330 像素宽缩图，不据它断小字。

为便于识别实际受读图，下列 SHA-256 只对应本轮返回的缩图字节。网站可能重新编码，不能拿它们校验整册 PDF。位置以馆号、幅号和栏文为准。

| 幅 | 实收像素 | SHA-256 |
|---|---|---|
| N70 | 960×845 | `b691b1596d4f583f0e4c8c0b158650d335bc16f27182e3356c31ae97995bac27` |
| N71 | 960×845 | `d8d8c8a1ab9850a234aece46860a2ae62e85d4f75429a1052151998382cccec0` |
| N72 | 1000×880 | `6e9b6c9b58e4968d9e3773f347e73f83ad518ac9d38e7b5e5cc7c019d898ba71` |
| Q10 | 960×836 | `e255e40c2940c9fe925509739800819e2acd1ba6a7cd7dd307b88ee688e6cf1d` |
| K117 | 500×709 | `7a9e1421be95253832fe6286d5b76a2c42371834bd3618893dd91ddaaf19ab87` |
| K118 | 500×709 | `42279c711d9851c688f5ef258379b1fe266de9611290e2dfa617e8d1af06cedf` |
| K119 | 250×354 | `1890d499a013bc3de9dbf7da3f6985b782e6ba340c7edb86e02edcc632d6b2ba` |
| K120 | 500×709 | `4c37235d57b32335e2b6ddce1aa6f5bb2b9f0b16d9c325abdaca55b5487b9d01` |

## 三、先问哪一柱在起算，再问结果落在哪一柱

[复算脚本](./TIANWEN-R1-JINGJI-STEM-REFERENCE-CONTROLS-20261227.py) 以手录四柱为输入，依次检查六十甲子、年起月及日起时。三例在这些局部条件下均合，不以此保证历史上有那一日。陈、欧阳例同为辰日。先用各家表中的四季日取午，再将四个明干逐一作为起干，按甲己日甲子起，乙庚日丙子起，余组每组加二。甲子均以零编号时，目标干序为起干序的二倍加目标支序，取十的余数。

| 例 | 年、月、日、时 | 四干分别遁午 | 文内的区分条件 |
|---|---|---|---|
| 陈侍郎 | 壬申、甲辰、庚辰、丁亥 | 丙、庚、壬、丙 | 以庚遁午，午上得壬，再与年干壬比同。若误从年干起，反得丙。实生时为丁亥 |
| 欧阳永叔 | 丁未、丁未、丙辰、庚寅 | 丙、丙、甲、壬 | 午上得甲，甲禄在寅，落到实生时支。若从时干庚起，得壬，禄在亥。实生时庚寅和所推甲午各有用途 |

两例各自限定在所列四干内，日干都是唯一重现原文结果的起点。换一组候选，唯一性就变了。

- 只看四季支，陈例月、日都合，欧阳例年、月、日都合。何以知道从日算，要看文中点出的日柱和推得的干。
- 十干全试，乙、庚都能遁出壬午，丙、辛都能遁出甲午。仅凭推得的午柱不能倒推出唯一日干。
- 固定同一个起干，比较甲己起甲子和甲己起丙寅两套顺排，十干乘十二支的 120 格中，寅至亥 100 格同值，子丑 20 格不同。这里选的午恰在重合区。能判断起干角色，不能凭午上一字裁定作者用哪张遁表。这个试验固定了输入干，不把年起月与日起时当成同一个问题。

### 萧昭学士一例为什么还要读到“申”字

Q10 右半列壬寅、六月丁未、乙酉日、庚辰时。干支各按年月日时排列，四支取普通三合驿马，依次为申、巳、亥、寅。四干取禄，依次为亥、午、卯、申。原例没有把庚辰当成虚推的马柱。

| 马从哪里来 | 禄从哪里来 | 同位 | 另有何干相合 |
|---|---|---|---|
| 年寅 | 时庚 | 申 | 庚与日乙合，乙又合前列鼠猴句的乙字 |
| 日酉 | 年壬 | 亥 | 壬也可与月丁合 |

把四处马位和四处禄位交叉，允许同柱，共 16 种配法。只要求马禄同位有两解，即使再泛说有天干合，仍不能排掉第二解。原文写明庚禄在申，又说寅取申，点出乙。三处合读，分别指向时干、年支、日干。表中第二行只为反证，书中没有用它另立一格。这里没有裁定各家天乙昼夜分宫，未将“大败”“退神”或降黜叙事当作可验证的结果。人名按书影保留，尚未凭独立职官材料同定本人。

## 四、欧阳永叔的四柱能算通，生日能否同时成立

此处沿用[王瑞来《欧阳脩生日考辨》](https://www.aisixiang.com/data/104732.html)指出的一日矛盾，补做其对飞马格的影响及两种月长的逐日反证。生日异说本身归原研究。文献层次如下。

1. [《文忠集年谱》](https://www.shidianguji.com/zh/book/SK2370/chapter/1l9gnyp04xyco)开头载景德四年丁未六月二十一日寅时。年谱这两行没有写丙辰日、庚寅时干或丁未月干。
2. [周必大《文忠集》卷一八八](https://zh.wikisource.org/zh-hant/文忠集_%28周必大%2C_四庫全書本%29/卷188) 绍熙五年、孙彦撝条后“又”函，起首“某拜啟秋冷”。先述旧谱二十六日丙辰，再引《于役志》及《实录》《长编》，把丙辰、二十一日和已入戊申月节气连在一起。[《书稿》卷三另一受读](https://www.shidianguji.com/zh/book/CADAL01024810/chapter/1l46b277btq1f) L22 中间断作“乃六日。二十一日”，[《周益文忠公集》入口](https://www.shidianguji.com/zh/book/NGJ892411999015185116489/chapter/1llyhy8c4855w) L806–818 有明显缺损。此处依卷一八八连读，未用两种残断转写校定底本。函中节气月的戊申与命书丁未月也须分列，尚未复原当年交节时刻和命书定月法。
3. [《续资治通鉴长编》卷一一八](https://zh.wikisource.org/zh-hant/續資治通鑑長編/卷118) 景祐三年六月明确写戊申朔。以王文所引欧阳舟中生日戊辰为条件，朔后 20 日确为戊辰，合二十一日。这是景祐三年庆生。生年景德四年见[同书卷六五](https://zh.wikisource.org/zh-hant/續資治通鑑長編/卷065)，六月首条是丙申，未书朔。若首条就是朔，二十一日才会是丙辰。不能把首条直接升为朔日。
4. 生年六月取王文所列乙未朔。[中国哲学书电子化计划景德丁未六月表](https://ctext.org/date.pl?day=+15&entityid=997417&if=gb&month=6&remap=gb&year=g44)公开检索所返表列初一乙未、初二丙申、二十一乙卯、二十二丙辰，完整网页重开未获，表只作旁校。此次未独立校验北宋原历、已佚实录或当时地域时差。以下全部以乙未朔为条件，初一计入第 1 日。

| 六月日序 | 日柱 | 寅时应得 | 四季日条件 | 即使固定午再遁 | 该干禄支 |
|---|---|---|---|---|---|
| 二十一 | 乙卯 | 戊寅 | 不合 | 壬午 | 亥 |
| 二十二 | 丙辰 | 庚寅 | 合 | 甲午 | 寅 |
| 二十六 | 庚申 | 戊寅 | 不合 | 壬午 | 亥 |

若保留二十一日，命例要改的不止一个字。辰变卯，庚寅要换为戊寅，四季日不再成立，强留午位也得不到禄在寅。反过来，若只保留四季日、庚寅时和午上干禄在寅，分别枚举 29、30 天，**初七辛丑和二十二丙辰都能通过**。再加原文点明的辰日，才只余二十二。这里求的是哪一天能复现命书的取法，不据此给欧阳修改生日，也不能据周必大函倒推命书的编年或直接传抄关系。

## 五、保留边界

脚本仅用标准库，正常模式与 `python3 -O` 均显式比较预期结果，输出一致。手录、图像和引文须按幅或章节复看，脚本不鉴别字形。后续优先核《于役志》本集原页及景德四年六月朔、交节的独立历证，另寻萧例的职官材料。HPA-SHENSHA-004 的年日候选不变，紫微 HPA-ZIWEI-026 另案处理。此为史料校读候选，不更新来源计数、谱系边、算法或未决状态。

TRANSMISSION_IMPACT=NONE。
