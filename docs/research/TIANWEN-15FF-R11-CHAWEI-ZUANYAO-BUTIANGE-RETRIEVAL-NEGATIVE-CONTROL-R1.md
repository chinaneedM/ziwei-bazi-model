# 15FF-R11｜《察微纂要》星官页的检索误分类反例（2026-12-07）

基线 7ce04e5edaf91c9cc00d96895c127b66d0c4a954 / tree 59ecfc9563bd1d63fc20ae3e157beaf6d3157b69。精确HEAD Actions 20项19 success、主CI in_progress；[continuity47859305425](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47859305425) job146768755080 success，实际日志含同HEAD SHARDED PASS，逻辑ledger 94fad33c4cd9dc7d1c40731301d767bfab7d3ad9、4742778 bytes，21片byte_equal/object_equal、63及26测试。五非台账binding、storage、分片树、view与本会话已核前版相同。未独立重构全量台账，主CI未完，不宣告全门禁终验。正式1748来源/348片、63 OPEN五P0、222/222、819/581、core CLOSED。

## 1. 具体误分类与实图反证

新检索返回[Shanghai 察微纂要不分卷 PDF 第6幅](https://upload.wikimedia.org/wikipedia/commons/6/66/Shanghai_%E5%AF%9F%E5%BE%AE%E7%BA%82%E8%A6%81%E4%B8%8D%E5%88%86%E5%8D%B7.pdf#page=6)，网页提取l200–235的视觉描述标题将该幅归为紫微斗数，列十四主星候选名录；这不是原书正文转录。必须与实际图像核验，不能据机器生成标题、星名列表、语义搜索判定古书门类。

本轮实际成功取零基5的页面截图：右半叶空白，左半叶密写，有朱色框及圈点。右起正文可辨「中元北極紫微宮」及「北極五星在其中」等语，后续帝座、庶子、太子、后宫、天枢、左右四星等星官叙述。与[《步天歌》北极紫微宫受读](https://zh.wikisource.org/zh-hant/%E6%AD%A5%E5%A4%A9%E6%AD%8C_(%E7%8E%8B%E5%B8%8C%E6%98%8E%29))（维基转录）及[《三才发秘》三垣步天歌受读](https://www.shidianguji.com/zh/book/SDZJ0165/chapter/1k4pzvrdod6w6)的开头与星官序列相应。限于截图清晰度不逐字裁定后续注语或题名红框。此处是传统天文星官歌诀的文本识别，而非按出生月日时布十四主星的操作证据。不能由「紫微」「宮」「星」等共享词推为斗数。也不能从相似句证明抄本直接取自任一上述现代转录的底本。

## 2. 证据限域及后续检索控制

零基0、4、6、7截图失败；Commons物件页直接访问失败，未取得第一方书号、抄年、源PDF字节或图像hash。第1幅题签及其他星图仅网页提取层，不升级为亲核原影。全书是否另含命术未审，不能宣告全书没有紫微斗数。有限查找史纲、总检查点、根registry未命中察微纂要；未查询所有分片，不作全库查重或准入声明。该反例只作检索质量记录，不登记为新的早期紫微安星史料。

本轮另复核[拾星集捷览](https://shixingji.club/public/ziweidoushujielan)及[乾坤有数简介](https://qiankunyoushu.com/library/ziwei-doushu-jielan)，后者明确以拾星集为转录来源，前者说明后出清刊补入及2025再次修订。复用既有[15AK](TIANWEN-15AK-JIELAN-1581-FOUR-JUAN-VS-1607-PROCEDURE-R1.md)与[辅星预检](TIANWEN-15FF-R11-JIELAN-COMPOSITE-MINOR-STAR-SCOPE-PREFLIGHT-R1.md)，不重复计物件，不把二网站当独立明刻。未获得1581新原叶。

本轮自主停止该低收益检索路径，不对机器描述误分作全书排除。原图锚点与取源描述不一致时以所见图页为限，后续需同时检验术式输入（生年、月、日、时、局）、具体操作及输出宫位，再主张安星见证；单有名录仍不是安星证言。无正式来源、图谱、风险或运行时改变，transmission_impact=NONE。NEXT：优先已有明确独立古本书号、可定位操作原页的紫微早期版本；宋元日干实际术式并行，不因误分类扩展天文目录外围。第一阶段不终验。
