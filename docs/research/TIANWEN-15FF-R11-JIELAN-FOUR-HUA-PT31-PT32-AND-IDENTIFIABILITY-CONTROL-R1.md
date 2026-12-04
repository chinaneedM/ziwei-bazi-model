# 天问15FF-R11：1581《捷览》安星／四化原页定位线索与化禄数理重建可识别性控制

2026-12-04。历史广度主线的限定核查，现代模型不是古法。非正式新增来源或历史裁决。

## 一、古本、版本和新定位线索

- 复用既有[15AM](TIANWEN-15AM-JIELAN-FIVE-BUREAU-BIRTHDAY-VS-XUDAOZANG-YEAR-BRANCH-ZIWEI-R1.md)、[15BZ/15CA](TIANWEN-15CA-XINGXUE-TEN-THIRTY-JUAN-SIKU-PREFACE-R1.md)、上海图书馆子4051及2016心一堂彩色影印，既有《捷览》受读与1607《续道藏》原图异函数结论不变。此前南阳堂84/85幅图像获取受阻及TW-OPEN-0061原字风险保留，不重复镜像探针。
- [紫微衡观总览](https://ziweihengguan-coder.github.io/ziweihengguan-research/index.html) 实读l208–212、324–340：现代项目报告2016原色影印预览PT31/32含紫微天机逆行和四化、天梁下安化权；这是其定位报告，非天问直接读古页。[Google Play出版著录](https://play.google.com/store/books/details?id=rZRcCwAAQBAJ) 可读2016电子版、462页及影印与点校两册的说明，复用现有出版来源；不购买、不登录、不将现代462页当1581原册数。[PT31](https://books.google.com/books?id=rZRcCwAAQBAJ&pg=PT31)及[PT32](https://books.google.com/books?id=rZRcCwAAQBAJ&pg=PT32)直接打开均返回不可访问，未取得图像、版心、页序或SHA256。保留两个精确定位候选，非原页实证；仅有目录、定位及第三方报告，不提高《捷览》古字证据等级。
- 该现代项目另称乙亥字《紫微數》七栏与成熟化禄一致，尚须逐干定位原叶，复用14U/14W和15AV同件馆目；不得据此填补早期残本印年或四化直接传承。菉竹堂、韩国国图2021解题、南阳堂七卷公开镜像均有已登记控制，不重复计源。

## 二、独立计算：现代化禄模型不是唯一的历史解释

[成熟化禄V1.0](https://ziweihengguan-coder.github.io/ziweihengguan-research/mature-hua-lu.html) 实读l15–25、60–78、95–125、130–143，作者2026-11-11明示初始配干已知成熟表背景，甲壬交换为公设，区分数学重建和历史生成。这里只复核其公开限定模型，不采用其他现代规则或观点。基准与目标仅以星名序列代号表示：以通行甲至癸化禄序列为T，L0为T交换索引0与8。现行十四主星实现 main_stars.py blob704471632b4d91a0c7a54a9c9e313d220ae5cfd7，Ziwei offsets 0,-1,-3,-4,-5,-8；Tianfu anchor=(4-Z) mod12、offsets 0,1,2,3,4,5,6,10。五组配对i和i+5，条件为宫位同奇偶。

实际工具枚举（不是运行时修改）：
- L0与目标8/10；交换甲壬为10/10。任意两干交换45种，跨12个紫微起点同奇偶条件全部成立的仅甲壬、丁己；后者与通行表仅6/10。固定阴干只排列阳干5!=120种，12种全起点通过。同一目标十星池的10!=3628800种排列中，满足同奇偶条件有172800种（在紫府同寅时4颗偶宫、6颗奇宫，选5组中2组为偶宫，共 C(5,2)×4!×6!=172800；两星系随锚点以±1步变化，奇偶相对关系不变，因此适用12种锚点）。目标12/12起点通过，不能计为12份独立历史证据。
- 五组位置例在寅锚：廉贞午、武曲戌；天机丑、太阳亥；天同酉、巨门巳；太阴卯、天梁未；贪狼辰、破军子。现代结果与现行计算一致，不是古人采用该模型的证明，更非预测效验。
- 现代作者已列反模型，本项目贡献为依据自身固定主星实现独立重放及全十星排列数控制，不冒称首次发现甲壬交换或丁己反例。不扩大到完整四化生成拟合，不新增谱系边或算法。若未来1581原页取得，则区分书中输出表值与编表生成机制，并优先核早期独立七栏表。

## 三、工程回执及下一步

精确基线 2f27fb48aa6d6fafcea73a04ea9eff53e30cd534 / tree 4036a317c75ebbc66141508baa362cfb9f764f08。连续性47341891282/job145071591348实际成功：1692来源/330分片、63风险测试、23 R2测试、6745字节视图、62旧事项及5 P0保留、旧query按设计STALE_CHECKPOINT；主CI47341883827状态in_progress/pending，不冒称全绿。新16词查询绑定当前checkpoint和manifest，待实际330片加根查重，尤其短词PT31/PT32/M02可能有无关命中，必须消歧；不将现代研究计为古本或正式来源。仅保存新定位和独立负控。后续公开零成本取得目标原页才提高等级，否则转独立早期术式/宋元日干机制，不反复探同一失败路径。Matrix222/222、graph819/581、62 OPEN五P0、core CLOSED；transmission_impact=NONE，不终验。

## 四、全库回执及收束（2026-12-04）

精确HEAD 13773101fdb004f05acfb7079ea4c119c6101c18 / tree b37ac00139e6183597bcef94121f099e74311ae8，[连续性47343695902](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47343695902)/job145077765628 success；上一HEAD2dab42d的run47343188221/job145076032409因query limit=40违反1..20而失败，修复提交仅改limit=20，16词不变，不削弱门禁。新query blob03ce616ce4c245305c014e78878662a985e1f6db，manifest ef396308ac0528ec2ddc0ff0324fa0227126b898，checkpoint TW-CHECKPOINT-15FF-R11-ZHANGXUAN-CAOZIYE-ADMISSION-20261204，331文件1692条、1匹配文件、无截断；仅rZRcCwAAQBAJ、子4051、l611spx62774srpb命中根registry ea2ab50479450c39ce3fc7a00ea91cd713bf4a60，实际解析6条：EXT-ZIWEI-JIELAN-1581、EXT-SHANGHAI-LIB-JIELAN-1581、EXT-GOOGLE-BOOKS-JIELAN-WENCHENGTANG-COLLATION-INDEX、EXT-GOOGLE-BOOKS-JIELAN-LIANYUANGE-QUANJI-INDEX、EXT-GOOGLE-BOOKS-JIELAN-PT49-INCLEMENT-BIRTH-TIME-INDEX、EXT-GOOGLE-PLAY-JIELAN-PT49-PREVIEW-BOUNDARY。既有Google reader PT49证据边界不得当作PT31/32已取得，复用同件物品记录。现代模型入口无字面命中，但仅现代研究及定位，无新增古证；本轮不正式计源，不再次探相同失败入口。63风险、23 R2测试、6745字节view通过，主CI尚运行。保留原页目标、五P0及全部未决，转独立史料。
