# 天问15FF-R11｜本主还家十二核心与持印四墓的唯一纳音控制（2026-12-06）

## 1. 工程恢复及前向回执
f4a3cd1859d7872812af2c9cbcba124326cf81b5 的连续性 run47651645488/job146088818135 failure：request limit must be 1..20。上一轮将 limit 误写30，本轮仅改20，原20词不变，非放宽门禁。修复 HEAD c8a41cbf70db6ab6f4d1ec23bcfca97be3dcd570 / tree 7590b572f37c8e86255ecada837eacbd9a28e4e4 的[连续性47651895917](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47651895917) job146089618170 success；精确HEAD 20 runs，19 success，主CI47651896063仍运行（查询时）。同会话六权威未变，62 OPEN五P0，Matrix222/222，graph819/581，1728来源/340分片，core CLOSED。未独立重建分片台账，不宣称全部主CI已验收。

修复后原query 15ff-r11-sanming-benzhu-image-stem-control-20261206、request 422b0026cfe211aff1d5f12c524d72e85ee1c38a、manifest 73b5039f099ae2b1ae1409ea84c578802b4f47d3、checkpoint TW-CHECKPOINT-15FF-R11-YUANHAI-DAY-MASTER-ADMISSION-20261206，PASS 341 files/1728 records，4命中文件，未截断。实际读取全部命中：
* 根registry ea2ab50479450c39ce3fc7a00ea91cd713bf4a60 已有 EXT-SANMING-NCL-1578-MAIN（06589_1；1578本，12AT，1000页PDF SHA256 3de5c45efb1919965afae00a3c97121054aaabd0f38f9fd5ab8f0a28bb8e36dd）及 EXT-NLC-CHINA-SANMING-TONGHUI-WANLI-JUAN2-BIRTH-TIME-BRIDGE（411999029701，67186/67187）。复用两已登记物件，不增加物件票。06589_2只是拆分，非卷二；既有 SANMING-TONGHUI-1578-SHIKE-PAGE-LOCATOR-R1.json 定位135–139等是时刻专题，不自动定位本主目标。
* 15BB WENSHAN JOSEON shard 1e195a2c9ab21d482a5c3ca62d976b2e89c66a7b 命中 EXT-TIANWEN-15BB-GUJIN-472-P123-WENSHAN-QUOTE，系472图页123文山序，非470图页45目标。
* 15CB shard 83fc135b83b50efe51e265826216e05e9e8f0a35 命中 EXT-TIANWEN-15CB-MINGSHI-V98-XINGXUE-18-WAN；15CC shard 187ac72d8392323dad26ba7ea04fafe7d2bfd5fe 命中 EXT-TIANWEN-15CC-SHANGWU-CONGSHU-MINGSHI-YIWENZHI-P52-PRINTED-SCAN，两者是明史艺文志书目归属控制，并非本主目标术式。字面查重不证明其他同义材料不存在。

## 2. 本轮直接核读
实际打开[集成470图页45](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_470_(1700-1725).djvu/45)链接25的[1920图版](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/11/Gujin_Tushu_Jicheng%2C_Volume_470_%281700-1725%29.djvu/page45-1920px-Gujin_Tushu_Jicheng%2C_Volume_470_%281700-1725%29.djvu.jpg)，下栏右侧见甲寅庚寅、庚申壬申、壬戌癸亥、甲辰乙巳，右边栏见中华书局影印。网页未校对。另实际读[识典SK1610卷二论年月日時](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6ol1ufqd) l6，列表对应四异常，识典另作巳亥。此轮独立目验图版，未保存字节/hash，非明刊原叶，不能判具体传本依赖、原字或改订年代。

## 3. 新的有限术式反证
标准纳音按甲子起60枚举，索引i的五行为前批所载30组表的floor(i/2)。按五行长生、帝旺、临官、墓四支分别枚举该支且纳音同该行的全部甲子；16/16各恰有一个解：

|行|长生|帝旺|临官|墓（持印）|还家额外项|
|---|---|---|---|---|---|
|水|甲申|丙子|癸亥|壬辰|壬戌|
|火|丙寅|戊午|乙巳|甲戌|甲辰|
|木|己亥|辛卯|庚寅|癸未|甲寅|
|金|辛巳|癸酉|壬申|乙丑|庚申|

还家各组3项对应长生/帝旺/临官唯一解，合12/12；四个持印项对应墓唯一解，4/4。其余每组恰多一项：水火是相对本墓的冲支而纳音仍同（戌/辰、辰/戌）；木金重复临官支但纳音不同，且干支本五行同组名（甲寅木、庚申金）。按同临官支且同纳音直接改甲寅或庚申只会重复原已有庚寅或壬申，不能制造独立新项；水火若仅换墓支也与持印重合。不能凭整齐的16项结构删去这四个额外项，也不能把本主还家16项直接替换成生旺临官墓。前批还家14/16纳音、14/16支位、12/16交集及20/20起干可达并不矛盾。再核20项天干本五行相符7/20。独立机械控制提示可把12项核心、4项额外、4项持印分开设候选，而非整段按单一五行参照强释；尚不能区分历史混合术式与传抄/编纂异文。无预测有效性结论。

## 4. 下一步及范围
已完成当前字面查重并保留回执；PENDING_LEDGER_REVIEW 保持，继续对正式未决事项作交叉核对、明确应登记范围。明刊目标叶、图版实物身份、己/巳等原字及额外四项解释仍未裁。复用1578原件已登记物件及定位记录，禁止重复登记同本；先寻找更早平行术式，不重复试不可访问同一PDF。仅新增此非权威候选记录，不改state/registry/graph/matrix/ledger及运行时；TRANSMISSION_IMPACT=NONE，不作第一阶段终验。
