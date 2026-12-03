# 15FF-R11｜近期候选证据合批准入预审（2026-12-03）

精确基线 3e8774da51858b7711df991182b54cfe1452f713 / tree 2470d74d00dcc9eefde5a9107f7bfcbeb89f6efb；[continuity 47051517582](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47051517582) success，复核Actions {"success":20,"in_progress":1}，相关开放PR0；R2六权威binding 6/6，五P0逐项核读。现行1630来源（647+983）/314片、Matrix222/222、graph819/581、60 OPEN五P0、core CLOSED。

## 1. 候选分流（非已准入）

基于近期专题实际记录，优先处置如下五组，分别区分作品、物件、数字载体、受读与具体页证。不是对所有未归档研究的完整普查。

|组|既有记录|本轮预审结论|
|---|---|---|
|陶安《送刘仲彬序》|TAOAN-LIU-ZHONGBIN专题|重新实读识典SK2885 l11–12，固定维基oldid路径失败，检索全览与正文相容。可考虑作品层受读；两古印本扫描只为定位，原叶仍未取，不升级。|
|陈高《送刘仲彬序》|本轮发现|两篇同题、人物同名，但籍贯不同；分别保留作品证据，人物不得自动合并。|
|范文正公年谱|JINGJI-OFFICER专题|重新实读SBCK192_559 l7–16，四柱记载确在传文；可作为历史命例的反证受读，不能认证出生时刻或另两电子年谱的原字。|
|《寸金易鉴》与京台《渊海》|ZIPING-YUANYUAN专题|复用已有清目，京台对象待去重、版本同一性及页证；不接纳CTP自动生成归属。|
|朝鲜《深谷秘诀》《方书》|SIMGOK、FANGSHU专题|上、下册深谷Commons书目均重新实际打开，同CNTS号及馆目；两数字文件一个目录对象。方书复用已有登记，不新增独立古本票。其余原字和术式预览沿原报告，不宣称本轮重新验图。|

## 2. 新的交叉见证：陈高与陶安

实际复读[陶安四库本识典](https://www.shidianguji.com/zh/book/SK2885/chapter/1llxqdg7fiq7f) l11–12，记中山人、居姑塾，能辨出生坐标五行、七政四余并谈子平书，且称未从师学术。[全览检索](https://zh.wikisource.org/wiki/陶學士集_(四庫全書本)/全覽)可定位同篇；旧oldid=712295本轮打开失败，不能称重读固定版本。

另实际打开[陈高《不繫舟漁集》卷11识典](https://www.shidianguji.com/zh/book/NGJ8921698209453/chapter/1lnrpod0lfrwp) l6–12、170–182，题元庆元路录事平阳陈高著、明八世孙校；篇名亦为送刘仲彬序。正文所记对象为乐清人，作者自述在四明相识、后于永嘉真华玄馆再会，刘氏自述往来吴越七年，弃俗、侍奉年老母亲及玉环山梅屿养真道院。维基[同卷四库传文](https://zh.wikisource.org/wiki/不繫舟漁集_(四庫全書本)/卷11)实际打开，检索受读片段明列生年、月、日、时；识典该处提取残为生年、时，后文亦有漏损，保留文本层异读，不静默补字。未取得两物理原页，不定具体序文年月，不以相邻篇年数倒推。

两篇均是士人与术者交流的历史叙述，具同名及相关技术语境；中山与乐清之差可为身份歧义，不足以判定同人或一定不同人。陈篇没有日干统一取财官印食公式，也未具名子平氏书，不以陶篇的术语补到陈篇。不将两篇记述的命验当作经验证明。不新增确定人物关系、师承边、日主年代裁定。

## 3. 本轮核验与请求

[范氏年谱](https://www.shidianguji.com/zh/book/SBCK192/chapter/SBCK192_559)实际l16有端拱二年己丑八月癸酉二日丁丑辛丑时，并重复己丑秋八月丁丑生。只支持传文所记，不作历日全量复算或独立原刻。[深谷上册](https://commons.wikimedia.org/wiki/File:CNTS-00053735536_1_深谷秘訣.pdf)实际l123–142馆目字段CNTS-00053735536、KOL000030402、21685416、2册，另实际打开[下册](https://commons.wikimedia.org/wiki/File:CNTS-00053735536_2_深谷秘訣.pdf)。旧原图证据仅复用、不重新截图。无新PDF文件分析。

同一提交更新既有R2请求文件，24个唯一字面词，limit20，绑定现行checkpoint TW-CHECKPOINT-15FF-R11-XINGSHI-YINYUAN-EDITION-BOUNDED-ADMISSION-20261202 及manifest dff93cea9fb735e8369c8d2b32ca9cc028b51ce0。覆盖上述五组，不把查询提交本身当执行成功。旧深谷请求历史保留，原专题已有回执可复用；本请求重复少量深谷馆号作为跨组身份控制，并扩展陶陈、范氏、京台及目录识别字串。需从精确成功CI领取本次JSON回执；期待315个文件/1630条（仅预期），核对实际scope、checkpoint、request/manifest/程序blob、逐词计数及truncated。必要时拆分查询，不把未完成或截断当零重复。命中后逐项同本/异名判断，不仅凭零字面命中准入。若准备正式准入，复用现有范围锁定的准备器和只读预检，不授予任意写权限。

本轮新增候选分流及陈高对照，不修改六权威、正式来源数、图谱、Matrix、风险及排盘运行时；TW-OPEN-0059/0060和全部五P0保留。transmission_impact=NONE_PENDING_ADMISSION。NEXT：先领取本次全库回执，再依据可核受读及物件去重正式裁定，保留原叶阻碍，不另制造外围专题。


## 4. 第二轮别名／人物／馆目交叉查重请求

第一轮真实回执由精确HEAD f405af894e6ba94563d5010a6d8f290499bd0adc、连续性run47051912114/job144065681521取得：query 15FF-R11-tao-chen-fan-cunjin-korea-triage-20261203，request 1f346882252c1534f9d68c25edddb41793863b25，manifest dff93cea9fb735e8369c8d2b32ca9cc028b51ce0，PASS、315文件/1630记录、无截断。仅12637508命中现有文渊阁1935书目分片（catalog metadata only），CNTS-00047996572命中根登记既有韩国《紫微斗数方书》物件（既有直接物件记录），其余22项为0。故两项均复用既有记录，不重复入库。

特别复核此前SIMGOK专题§4已有独立的19词完整回执：CNTS-00053735536/KOL000030402/21685416/两册SHA1均零；题名“深谷秘訣”命中三个既有分片（15P、15AW、15BX），为已有朝鲜紫微标题/现代文献上下文，不是本次新发现的国图两册。15BX分片只含AKS百科与2018 KCI摘要两条，不含国图CNTS二册载体。国图两册作为一个馆目对象、一套两册的候选，仍未登记。

为补足第一轮遗漏的作者、作品别名和题名变体，本次再发24词完整根库及全部分片字面查询：query_id=15FF-R11-taoan-chen-fan-simgok-alias-control-20261203；绑定同一当前checkpoint及manifest，词表包括陶安/《陶学士集》、陈高/《不系舟渔集》别名、范仲淹/《范文正公年谱》、深谷两种韩汉书名及国图标识。第二轮结果尚待精确CI回执；不以第一轮结果替代，也不把零字面命中等同语义同本无重复。

目前预审判断：陶安、陈高两篇同题序须分立作品；范氏年谱为后出传文中的命例反证；深谷国图二册只拟作一条目录/数字载体来源，physical_glyph_authority=false。只有两轮查询、同名异题身份核验及物件角色限定均通过，才决定是否做小规模正式准入。原叶阻碍与TW-OPEN-0059、0060、五P0均不受影响。


## 5. 第二輪全庫回執、語義去重及限域來源候選（2026-12-03）

### 5.1 第一輪回執

精確HEAD `f405af894e6ba94563d5010a6d8f290499bd0adc`，[continuity run47051912114](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47051912114)，job144065681521 success；`scripts/project-context-r2.py` blob `88bbe93471eb1192063a7cf4e18c2e61a14ae40c`。query `15FF-R11-tao-chen-fan-cunjin-korea-triage-20261203`，request `1f346882252c1534f9d68c25edddb41793863b25`，manifest `dff93cea9fb735e8369c8d2b32ca9cc028b51ce0`。真实回执PASS / ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY / 315文件、1630记录 / 2命中文件 / truncated=false。仅`12637508`和`CNTS-00047996572`命中，其余22词0：
- `12637508` 命中 `docs/research/TIANWEN-15K-WENYUANGE-CATALOG-1935-1937-SOURCE-SHARD-R1.json`，blob `d54229af6ebcf3d2db12f322aae35f917f6a084f`，既有1935文渊阁书目记录，BIBLIOGRAPHIC_METADATA_ONLY；复用，不新增。
- `CNTS-00047996572` 命中根登记 `docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json`，blob `ea2ab50479450c39ce3fc7a00ea91cd713bf4a60`，既有韩国《紫微斗数方书》春冈藏本直接物件记录；复用，不新增。

### 5.2 第二轮别名与人物身份回执

精确HEAD `e6ac809d4301487cfd68adb7803570f20919f688`，[continuity run47053116397](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47053116397)，job144069729072 success；同一验证程序blob `88bbe93471eb1192063a7cf4e18c2e61a14ae40c`。query `15FF-R11-taoan-chen-fan-simgok-alias-control-20261203`，request `3659f749534dacd8795eb87cc52e03896acb957e`，manifest `dff93cea9fb735e8369c8d2b32ca9cc028b51ce0`。真实回执PASS / ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY / 315文件、1630记录 / 3命中文件 / truncated=false。陶安、陈高、范仲淹及年谱、两册NLK馆号与数字文件标识均零字面命中；唯一命中词`深谷秘訣`三文件：
- `docs/research/TIANWEN-15P-ZIWEI-JOSEON-EDO-SOURCE-SHARD-R1.json` blob `e6419982b8680ba5474cbbc88f3f4af7185c6b5a`；
- `docs/research/TIANWEN-15AW-JOSEON-TAESAN-ILGI-1739-GRID-AND-2026-SCHOLARLY-SOURCE-SHARD-R1.json` blob `50a3a0500ffac3769b524b838cbe662819e26f72`；
- `docs/research/TIANWEN-15BX-JOSEON-ZIWEI-FIRST-TITLE-AND-SIMGOK-SOURCE-SHARD-R1.json` blob `0e56be977844b7682e5500c46936083479438012`。

实际读取三片命中内容后发现，15P与15BX各自重复登记同一AKS百科URL `E0033728`，以及同一KCI论文URL `ART002431369`，各形成一对不同source_id的语义重复。15AW命中的是另一篇2026年学术文章，属于不同出版物。保留既有历史记录供审计；同一AKS条目与同一KCI论文各只算一个来源身份，不把两片重复记录当独立证言。此次不擅改历史分片或source_id，留待单独forward-only identity correction；记录计数仍是1630个登记record，不将其宣传为1630个独立古代证人。

复用此前《深谷秘訣》专题§4的19词全库回执：CNTS-00053735536、KOL000030402、21685416、两册站列SHA1均零；题名`深谷秘訣`命中15P/15AW/15BX三片。现可明确：题名命中仅为既有百科/学术/相关研究上下文，不是国图二册数字载体登记。NLK二册为一个目录对象，仍属新候选。旧的15P/15BX AKS/KCI重复身份已纳入本次语义审查。

### 5.3 四项限域来源裁定（拟准入）

1. **陶安《陶學士集》卷十一**：以识典四库本受读登记一个RECEIVED_TEXT_VERIFIED来源；维基四库同作品呈现仅交叉核对，不重复计票。作者卒年1368不是序文写作年；中山刘仲彬的出生五行、七政四余和子平书语境是作品受读证据，不证明其师承或完整日干取用规则。
2. **陈高《不繫舟漁集》卷十一**：以识典四库本受读登记一个RECEIVED_TEXT_VERIFIED来源；维基同卷是同作品受读，不另计。与陶安同题序分立；乐清/中山籍贯异文不合并人物。识典出生时段落提取缺损，维基更完整，保持文本层差异。
3. **《范文正公年譜》SBCK192**：以识典四部丛刊系数字受读登记一个RECEIVED_TEXT_VERIFIED来源。仅作为《五行精纪》具名范文正命例的后出年代反证，不是同时代出生记录，不确认辛丑时的真实性；其它两个数字年谱未核原叶，不计独立版本票。
4. **韩国国图《深谷秘訣》CNTS-00053735536**：上、下两个PDF段属于同一不分卷二册馆藏对象，合登记一个BIBLIOGRAPHIC_METADATA_ONLY来源。站列146+161幅与SHA1只作为载体元数据；14幅约500px预览不构成原始PDF字节或native glyph attestation。不得与奎章阁三卷五册抄本合并，也不建立与1430《紫微數》或明刊《全集》的直接谱系。

**复用不新增**：1935《文渊阁书目》SSID-12637508（既有15K）；韩国《紫微斗数方书》CNTS-00047996572（根登记已有）；AKS《深谷秘訣》百科与2018 KCI论文（15P/15BX既有且存在语义重复）；15AW为独立2026学术出版物。四条拟准入记录physical_glyph_authority均false，3条RECEIVED_TEXT_VERIFIED、1条BIBLIOGRAPHIC_METADATA_ONLY。无新原叶、无人物合并、无传承边、无格局算法裁定。

### 5.4 当前准备器与预检

新来源片 `TIANWEN-15FF-R11-RECENT-CANDIDATE-SOURCE-SHARD-R1.json`含4条来源记录；现有准备器只允许固定case列表，且当前分支没有可执行的current-checkout只读preflight入口。为避免绕过项目既有的限域预检，本轮先增加一个受限、只读的current-preflight job（仅当提交说明带`[preflight]`运行；预检工作流权限仍为contents:read；预检会在checkout内暂时改写五个规定文件、运行既有门禁并恢复，绝不push）。随后由其输出5个candidate blob，再原子发布；发布后历史回放使用预检提交作为固定baseline。此预检完成前，正式来源计数仍保持1630/314，不提前宣告准入。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped source records (Tao An and Chen Gao distinct Yuan received-text essays, Fan Zhongyan chronology received text, one NLK Simgok two-fascicle digital carrier); 1634 source records/315 shards, 60 OPEN five P0, Matrix222/222, graph819/581, deterministic core CLOSED; no native original glyph authority, identity merger, direct lineage, prediction claim or final breadth acceptance.
