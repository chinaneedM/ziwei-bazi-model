# 15FF-R11｜近期候选四来源限域预检回执与发布暂缓（2026-12-03）

## 1. 精确预检回执

候选基线HEAD `00550e5344f8c5a52076cc2095c23b36331a76a7`，branch `agent/fusion-chart-core-r1-20260822`。既有工作流 `verify-tianwen-r11-bounded-admission-replay` 的 current-preflight job：

- [workflow run 47055982629](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47055982629)
- job `144079338765`（current-preflight），结论 SUCCESS
- 输出：`TIANWEN_R11_BOUNDED_PREFLIGHT={"status":"PASS_PREPARED_NOT_PUBLISHED","version":"1.1625.0",...}`
- GitHub Actions token权限仅 `contents: read`；预检在checkout中临时写入五个候选文件、执行检查后恢复，未执行push。

检查结果：
- 连续性状态校验 PASS；source registry extension 校验 PASS。
- 风险台账父提交比较 PASS（为此将current-preflight checkout fetch-depth由默认1调整为2）。
- R2 context verify及request replay PASS。
- 风险台账专项测试63项 PASS；R2 context专项测试18项 PASS。
- 预检结论是候选文件可被准备器一致生成，不等于已发布。

## 2. 锁定的五个候选blob

以下为预检器在精确HEAD上实际生成的Git blob SHA-1；发布时须逐项完全一致：

| 文件 | candidate blob SHA-1 |
|---|---|
| `docs/PROJECT-CURRENT-STATE-R1.json` | `ebdbf1c68d11c01931243fe002fe2836a558df06` |
| `docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json` | `fbfc6c827613ce70a88f64f0835d39449a33f307` |
| `docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json` | `2cb254fccc5b01c3c0f6ec1d06451d4ea5a542cb` |
| `docs/PROJECT-RECOVERY-VIEW-R2.json` | `c542e1c2fa400fd18b86acec34ad1d31b26b5f60` |
| `docs/research/TIANWEN-15FF-R11-RECENT-CANDIDATE-ADMISSION-TRIAGE-R1.md` | `3e8dc79c1ddf5139a83fa9cba0b717739976dcbe` |

候选source shard `docs/research/TIANWEN-15FF-R11-RECENT-CANDIDATE-SOURCE-SHARD-R1.json` 的blob为 `9585232ab0ca78b43e7eb4d4aa0f01d97473b60a`；四条记录均physical_glyph_authority=false，其中三条RECEIVED_TEXT_VERIFIED、一条BIBLIOGRAPHIC_METADATA_ONLY。预检预期为state 1.1625.0、manifest 1.295.0、1634来源记录/315分片。

## 3. 正式发布暂缓原因

准备器已生成并锁定全部候选blob，但GitHub连接器直接Git Blob及Contents API路径无法承载本轮约3,849,506字节的完整canonical风险台账更新（请求传输失败）。没有任何单文件更新写入主分支，也没有把状态、manifest、ledger或recovery view部分发布。未尝试用多个非原子提交绕过限制，未新建contents:write工作流。

因此当前正式状态仍为：state 1.1624.0；647根来源+983扩展来源=1630条登记；314分片；Matrix222/222；图谱819/581；60 OPEN、5 P0；排盘核心CLOSED。新候选source shard及证据文档已在分支中保存，但尚未进入正式manifest，不能计入来源数。

## 4. 下一步发布条件

只允许通过已验证、范围锁定的Git checkout原子事务发布五个预检blob，并在提交前核验五个SHA与本回执一致；若当前执行环境无法运行该既有事务，则先完成ledger消费者依赖审计与获批存储迁移，再处理准入。不得引入任意路径/命令写入器，不得拆成逐文件主分支提交，不得以预检PASS冒充正式准入。

`staging/tianwen-r11-recent-candidates-ledger-20261203` 是本轮上传尝试建立的临时别名分支，目前只指向上述候选基线，不含额外文件变更；待获准的原子发布路径恢复后再决定其后续处理。

## 5. 现行台账消费者定向审计（2026-12-03，未迁移）

基线 `f3dd1cc1bb33871e765f9885d88cb9f510e30b26` / tree `a1b8b45db973af7d748177a536451c3a1ac9c0a6`。精确连续性 [run47058443735](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47058443735) success，六权威 Git tree binding 6/6；22个返回Actions中20成功、2个clean-training-system运行中（本轮读取时）。主CI run47058443839 的下列G893步骤均实际成功，完整CI尚未结束。无该工作分支相关开放PR。现行canonical ledger blob `67958b394cdc6d58f08a4d6c276f6c48e78f93dc` 4,221,497 bytes；state blob `ca31f3591e290d371cb3799d329f6f59439f7592` 1,834,096 bytes。候选约3,849,506 bytes是预检生成的新ledger大小，非当前单体大小。当前执行容器 git ls-remote 实际DNS失败，不能执行既有checkout原子发布；不重复大对象上传或增加写权限。

依据实际主CI .github/workflows/ci.yml blob 89fafeb3249fae0822a148cbdf9b6b60e54c6ca0，逐个完整读取12XX至12YK的14个生产校验脚本及14个对应测试。下表列出固定脚本blob与JSON读取行，均是活跃单体读者，非仅文献引用；14个对应测试通过importlib加载相应脚本，未直接字面引用canonical ledger。不是全库依赖穷尽证明。

| 实际脚本（scripts/） | blob | JSON读取行 |
|---|---|---:|
| verify-g893-l124-live-stage-r1.py | 5f3ee9612f28848c189adedf14c8ea2e2b0df73d | 16 |
| verify-g893-l101-d16-neighbor-scope-12xy.py | 5406aa8b58f1e3e69d40cf8f04467af554478b79 | 17 |
| verify-g893-l101-direct-field-12xz.py | 760cabb7ee83a49f6d9c81d2451399692aeaf3d6 | 17 |
| verify-g893-d16-solar-scope-12ya.py | 1dc2e5f0eb25671c21a4793e95860bb6c8ca544e | 18 |
| verify-g893-symmetric-polarity-12yb.py | 9531b4d8eb846c01f41095f3839f5e3ac3043863 | 8 |
| verify-g893-symmetric-original-pairs-12yc.py | 47173a2a43358894011f5e5e21dda53403da2e1a | 12 |
| verify-g893-solar-original-short-lane-12yd.py | ae1216e718bef78645e22cebdd724eaca2c330ea | 13 |
| verify-g893-solar-eight-place-12ye.py | 3a0bc7c7f2347d2c6628b8966ca0cb876f425bd3 | 14 |
| verify-g893-dual-column-erratum-12yf.py | 35a5d61870ccd9c3d76b2f5cbfa3b396aedbad6d | 16 |
| verify-g893-solar-seven-day-original-12yg.py | 776355f53c742f7095cb1a06825ff6e4600bb384 | 17 |
| verify-g893-solar-d21-d25-original-12yh.py | 4880d08ba0f6a2699c069b17c69806a05746c3d6 | 16 |
| verify-g893-solar-d26-d30-original-12yi.py | 4d2c3743fe797ee5e74ef939f671b233eab9833e | 17 |
| verify-g893-header-mingshi-received-arithmetic-12yj.py | 4b5960faa8833a56f8f700ce89d13182ade546f8 | 11 |
| verify-g893-mingshi-siku-dual-locus-12yk.py | dd62b8dfc9fb3a3ec76f4028e7c1cadb1072eea1 | 17 |

迁移边界：这些读取函数将当前ledger与state及专题证据同时解析，verify函数核对TW-OPEN-0005、证据引用、reviewed_state_version及未决/核心不变量。不得将其替换成旧快照或只取P0投影。与已验收的12XW shadow兼容入口分开记录；下一步优先为这些同型活跃读取入口建立共享、显式、默认行为不变的兼容读取合同及等价/故障测试，再审计其余主CI和历史回放消费者。历史路径 git show HEAD^:docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json（risk verifier）和R11固定31历史checkout的五blob重放必须单独保持旧提交语义；当前R11准备器通过R2 PATHS读取并写回五个限定对象，不得先单独切换写入者。现有shadow读取器需要原单体摘要，仅是只读等价证明，不可当成独立分片权威。另有continuity workflow路径触发需在真正迁移时纳入；未修改任何消费者/测试/工作流、未实施生产迁移、未批准或发布新权威结构。仍保持四候选待原子发布、正式1630/314、60 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。NEXT：延续R2 §20–24的消费者分组与独立历史读取合同；不重复已完成预检、不扩大写权限、不把本节审计视为准入。

## 6. 第一组活跃读取入口兼容实现（2026-12-03，验收待定）

基线 `d9e3197603f68b74ee1118a0d92c00ebfd55765e` / tree `d4ca8d564bc333b89b576fa3916728800ce74cbb`；[连续性run47059120447](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47059120447) SUCCESS；20/21 Actions成功，主CI运行中。六权威绑定6/6及五P0保持。当前容器实际 git ls-remote DNS失败（exit128），不重复无效发布。

按§5实际调用分类，先选12XX、12XY、12XZ三项同型读取入口：仅增加显式keyword-only ledger_shadow_parts参数，通过既有probe共享read_shadow_json_inputs；缺省读取表达式、数据位置、所有原有validator、CLI不变。共享函数要求路径中恰好一次canonical ledger，先由现行单体字节独立绑定重建分片，再按原顺序解析全部JSON；不提供替代权威、自动回退或写入。复用现有R2临时分片测试，三真实入口逐项比较完整输入及实际validator结果，保留零跨版数值裁决；每入口缺目录及损坏分片均必须拒绝，并核对canonical不变。连续性workflow补三脚本精确路径触发，权限仍只读。待本提交真实CI回执，未宣称新测试已通过。NEXT：通过后继续12YA–12YK其余11读者，再审计历史父提交读取；正式迁移、四项候选准入均未完成。六权威输入、五P0、60 OPEN、1630/314、222/222、819/581、CLOSED均无改动。

## 7. 第一组真实验收、第二组11项读取入口兼容实现（2026-12-03）

精确HEAD `d488714bbc154e165d9de395c22e7a582659039b` / tree `b6b56062041544207905280c7417500b9bd4679d`；[continuity run47059526663](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47059526663) job144091223660 SUCCESS，63风险专项+18 R2测试通过。实际日志 TIANWEN_LEDGER_G893_GROUP1_PROBE：三个真实validator均PASS，完整输入与结果等价，6项坏片/缺目录拒绝，零跨版数值裁决，canonical_unchanged=true。既有两中央入口及父提交检查PASS。当前ledger 4,221,497 bytes，SHA256 61e5ba83503e646d3950440221bb400ce8d9c4c98adf555271b47ec195a456b9，60 issue/899 history/1055 checkpoints，19片，最大262077 bytes，8项基础故障全部拒绝。此为只读实证，不是权威迁移。

余下12YA–12YK十一真实load入口复用同一read_shadow_json_inputs，只加显式keyword-only参数，保留原默认读取、validator及可选原始archive重放逻辑。复用既有测试分片，按各历史validator返回字段分别校验零跨版裁决或D16未决边界；新增22项入口级拒绝检查。连续性workflow补精确路径触发，权限不变。新提交仍需真实CI验收。十四个已审计入口均已实施兼容，但目前仅前三个已有新合同实证；12XW及中央入口为此前已验收独立组。未穷尽其他主CI和历史消费者，不宣称正式迁移或四候选准入。NEXT：验收第二组后审计历史父提交读取及剩余直接消费者，保留原子事务和六权威绑定。正式1630/314、60 OPEN五P0、222/222、819/581、core CLOSED不变。

## 8. 第二组实际验收及历史父提交分片兼容（2026-12-03）

基线 `88691c1457755439b7a62e1eb88e037714b32569` / tree `33be7dac27209b634c993956e28032ec14b46ed5`。[continuity run47059928567](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47059928567) job144092580242 SUCCESS；实际 TIANWEN_LEDGER_G893_GROUP2_PROBE 十一入口全部PASS，完整输入和validator结果等价、22项拒绝、原单体不变；63风险+18 R2专项通过，中央入口父提交比较PASS。此前14个已审计G893读者现均实际验收（不含其余未审计读者）。中间提交的括号生成缺陷已在本精确成功HEAD修复，不将中间提交当通过。

本轮复用R2固定提交/tree/regular blob读取，增加read_pinned_ledger与read_revision_ledger；历史shadow须由指定Git对象的原字节独立绑定并检查Git SHA，不能用当前工作树、分片自身摘要、浮动ref或缺失blob替代。现有probe字节校验共享，R2 recover_commit及risk parent_revision/verify只增加显式内部shadow参数，缺省路径、历史compare语义与CLI保持；没有写入权限、自动回退或新权威。真实父提交测试分别重建父片、比较完整历史recover及风险校验，拒绝缺目录、坏片、未要求父比较；另用两个不同台账提交、污染工作树及删除台账的隔离Git测试验证错版本拒绝。实际CI待验。NEXT：验收历史读取合同，继续实际消费者分类及迁移写入/存储方案，不得以只读shadow当作正式分片。四候选依旧未准入，正式1630/314、60 OPEN五P0、222/222、819/581、CLOSED不变。

## 9. 历史版本实证与低复杂度兼容路径验证（2026-12-03）

基线 `75f333c9ac7fcf52fc5ffb5df2308cd24d0da443` / tree `e1176945040f07761d55900e887c71aea07c5ac2`。[continuity run47060867792](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47060867792) job144095722591 SUCCESS；63风险+19 R2专项通过。实际 TIANWEN_LEDGER_HISTORICAL_PARENT_PROBE：父提交88691c1457755439b7a62e1eb88e037714b32569、ledger blob67958b394cdc6d58f08a4d6c276f6c48e78f93dc，父验证与历史recover等价，3项入口故障拒绝；两个不同台账版本隔离测试亦OK。依然不是正式分片权威。

同一精确日志的全库字面清单：ledger路径/schema命中440文件，非docs数据427（304脚本、93 workflows、30测试）。实际主ci.yml命令去重207个Python脚本，其中166个在路径/schema命中清单中；这是静态交集而非166个已证活跃读者。此前已验收14+12XW及两中央入口；逐个扩展全部脚本可能产生不必要的重复维护。实际核读12YL/12YM/12YN/12YO/12YP五个不同历史主题的直接读者及13IE的条件读者，前五均为简单JSON读取，13IE仍需单独分析执行分支。基于R2 §20兼容bootstrap边界，新增一个隔离Git fixture实验：将实际台账拆成已验证的临时分片并与真实state/五个证据及未改写校验脚本一起提交到临时仓库，旧台账路径不在其Git tree；从外部原台账SHA256重建旧路径，跑五个原脚本并比较完整结果，证明临时生成物未被跟踪、没有tracked修改，随后移除并确认fixture干净，正式原台账字节不变。实验待CI，不是生产bootstrap、更非权威切换。未向历史生产脚本新增重复适配，亦未加入任意写入或路径权限。

后续方案决策：若该实证通过，优先以单一权威分片+显式受校验的旧路径临时投影兼容同型直接读取者，而非逐个改300余脚本；必须先定义固定路径/manifest的独立Git绑定、旧commit兼容与生产bootstrap/触发、写入事务及无旧单体checkout完整回归，原有风险门禁不能依赖未经验证的生成物。正式迁移前仍以R1单体为唯一权威，四候选待发布，1630/314、60 OPEN五P0、222/222、819/581、CLOSED保持。NEXT：领取隔离投影真实测试结果，核查活跃workflow入口与写入者，决定正式迁移合同，不重复只读探针。

## 10. 统一兼容实证及独立Git绑定合同（2026-12-03）

基线 `d73e16291f34b6e711ff6070653614317259b2e6` / tree `65597aaeb6f551b44a9ca2e3d4030c8d54f23ba6`；[continuity run47061257645](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47061257645) job144097039547 SUCCESS；63风险+20 R2测试通过。实际 TIANWEN_LEDGER_LEGACY_PROJECTION_PROBE 五原校验入口全部PASS，临时Git fixture旧路径不跟踪、移除后干净，19片无损重建，正式单体不变。确认统一兼容方向可行，尚未证明全CI或正式迁移。

本轮在R2现有Git读取工具上新增仅实验使用的read_sharded_revision_ledger：固定分片目录docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1、独立绑定docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json（schema/manifest Git blob/逻辑ledger Git blob/SHA256/长度）；固定完整commit、同一tree的正规Git blob，拒绝旧路径双存储、缺失/额外文件、非正规对象及错误绑定。复用既有严格reconstruct，不从未验证工作树读取分片。独立绑定不能自行证明合法历史修改；正式首次切换必须另与父提交原字节比对，未来事务须继续forward-only。五旧脚本fixture改用此真实Git reader，在未跟踪旧路径投影前验证完整逻辑字节；另加入7种已提交坏布局、浮动ref及dirty worktree边界测试。未改变生产R2 recover/startup/verify或风险门禁，未在正式树添加分片或新权威文件，待CI。NEXT：领取实际回执后设计首次切换父提交等价门禁、统一bootstrap和写入合同，完整回归前不切换。四候选仍待准入，1630/314、60 OPEN五P0、222/222、819/581、CLOSED不变。

## 11. 独立Git绑定验收与首次迁移等价门禁（2026-12-03）

基线 `700839a066837684c2c81f44329790fd141dbbf0` / tree `88f6c4e4bc75d031f8f83ee74829c1f88d5789d0`；[continuity run47062048220](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47062048220) job144099683385 SUCCESS，63风险+20 R2通过。实际 TIANWEN_LEDGER_PINNED_STORAGE_PROBE：逻辑ledger blob67958b394cdc6d58f08a4d6c276f6c48e78f93dc、manifest blob542e0a104490317a74462db4d4621f65e4cfacde、7种已提交坏布局全部拒绝、浮动ref拒绝、dirty工作树隔离、fixture干净。独立读取合同在隔离环境实证，不是正式迁移。

本轮新增只读verify_first_ledger_migration：固定完整commit、恰一可用父提交、父仅单体、子仅分片，必须重建与父原字节完全一致；其余五权威输入及R2派生view的Git绑定6/6不变；全树diff只允许删除旧ledger并新增固定storage绑定及完整parts。研究准入、算法、工作流、代码及无关修改不得捆绑首次存储切换，兼容代码必须事先通过门禁。扩展已验收五消费者fixture为真实两提交迁移，另构造四项拒绝（自洽重算摘要但删除历史checkpoint、同步外的state改动、无关文件、后续分片提交冒充首次），保留原7坏布局及隔离测试。尚待实际CI。正式树单体权威及四候选状态不变；下一步验收首次迁移gate并实现受校验的bootstrap和后续写入合同，再进行无单体全量回归，不能把此fixture当生产切换。1630/314、60 OPEN五P0、222/222、819/581、CLOSED保持。

## 12. 首次迁移门禁验收与固定路径启动兼容（2026-12-03）

基线 `ceef2637908641d020cf9aa8fc5b885e26143673` / tree `a8fdf5e14638ffa4d74795b016747ec18651bd4a`；[continuity run47062346130](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47062346130) job144100694206 SUCCESS，63风险+20 R2通过。实际 TIANWEN_LEDGER_FIRST_MIGRATION_PROBE：4,221,497字节逻辑ledger blob67958b394cdc6d58f08a4d6c276f6c48e78f93dc，22 storage paths、其余5权威和view共6项不变、4种越界迁移拒绝，隔离fixture干净。非正式迁移。

新增固定路径bootstrap-ledger --head FULL_SHA（项目R2既有CLI；无命令执行参数、任意目标路径、stage/commit/push功能）。核对实际checkout HEAD、tracked clean、正规文件/目录；单体模式必须与固定Git字节一致，仅校验；分片模式严格由固定Git树及绑定恢复逻辑台账，拒绝index内旧路径、symlink或异字节现存文件，仅用xb创建未跟踪旧路径，同字节重复调用只校验。read_revision_ledger及pinned recover同时支持明确的单体/分片布局，startup绑定使用重建逻辑SHA而非不存在的旧路径；有任何分片路径时必须成功验证分片，禁止自动回退。复用真实五消费者fixture，实测前后恢复等价、旧/新bootstrap、重复调用及4项拒绝测试；尚待实际CI。生产checkout和workflow不自动调用新入口，未正式分片切换。NEXT：验收后适配父提交默认入口、R2 startup精确fixture、实际workflow启动/触发及后续写入合同，再做无旧单体全量回归；正式来源1630/314、60 OPEN五P0、222/222、819/581、CLOSED不变，四候选未准入。

## 13. 启动机制实际验收与主工作流适配（2026-12-03）

基线 `a60b67da80dbe52ad4b622f52d4e7b7065768e2e` / tree `e655cae591284d09c2b3049e6136d244e7ef50d6`；[continuity run47062833229](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47062833229) job144102302649 SUCCESS，63风险+20 R2通过。实际 TIANWEN_LEDGER_BOOTSTRAP_PROBE：旧单体VERIFIED_TRACKED_MONOLITH、新片CREATED_UNTRACKED_PROJECTION、pinned recovery等价、四项拒绝及隔离fixture干净。仍未迁移。

本轮将固定路径bootstrap接入两既有只读工作流ci.yml及verify-research-omission-continuity.yml（在任何研究读取前，精确checkout HEAD）；后者增加固定绑定及分片目录触发，不增写权限。risk parent_revision默认改用同一pinned Git reader（不把坏blob当首次安装），首次分片时强制storage-only gate、后续分片读历史父片并核对当前临时投影，拒绝无声恢复单体。保留真实首次单体安装判断及旧单体有界预检临时替换合同；未改风险正文校验或forward-only。扩展隔离fixture的实际R2 startup与真实parent_revision单体→分片及分片→分片验证，污染投影须失败；已更新真实父提交测试不硬编码git show旧路径。新代码及工作流尚待CI验收。其余workflow/历史重放/写入者仍需分类，不声称全量回归；正式数据仍为单体，四候选未准入。NEXT：验收真实CI及新门禁，审计其余实际工作流与后续原子事务；再做无旧单体全量回归，正式1630/314、60 OPEN五P0、222/222、819/581、CLOSED保持。

## 14. 主工作流首轮回执与锁定候选分片事务实证准备（2026-12-03）

基线 `e870c7f30562c8172b4e5c965bd68294e8efeb03` / tree `7cb3bd5c314deb28b2ed2e9f239e4093c0675132`；[continuity run47063903298](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47063903298) job144105882230 SUCCESS，实际bootstrap MONOLITHIC PASS、63风险+20 R2通过；WORKFLOW_COMPATIBILITY_PROBE 单体父/分片父、startup等价和污染投影拒绝均PASS。主CI run47063903323启动步骤成功，其余主CI尚运行，不冒称全量验收。

新增prepare_ledger_storage_payload(raw)仅由已验证逻辑bytes准备固定路径分片及独立绑定；复用现有split/reconstruct及256KiB上限，临时目录自动清理，返回bytes映射，不写正式checkout、不stage/commit/push、无任意目标路径。新增实际recentcandidates锁定事务测试：复用既有有界prepare，精确比较§2五候选SHA；隔离Git先原单体→纯存储迁移，再同一提交替换所有分片（含过期片删除）、state、manifest、view、证据文档；不跟踪旧单体，重建逻辑台账、五SHA、父读取和forward-only、R2恢复一致，预期1634/315且60 OPEN五P0保留。仅在精确六权威baseline存在时运行此当前case，baseline已变则明确skip（固定历史重放另保留），同baseline证据或候选漂移必须失败。本轮仍为待CI的隔离测试，不是真实候选发布或全量回归。正式1630/314、222/222、819/581、60 OPEN五P0、CLOSED保持。NEXT：取得锁定事务实际回执，确认主CI及其他活跃workflow/旧路径git对象依赖，推进无旧单体全量回归；未新建写权限workflow。

## 15. 锁定候选事务实际验收及全仓库回归演练（2026-12-03）

基线 `c3dac658a0690c464be5546a5d8f45f084786e7a` / tree `24229f07ae44d5aa410b43b040289b988f9f2728`；[continuity run47064570407](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47064570407) job144108147833 SUCCESS，63风险+21 R2测试通过。实际 TIANWEN_LEDGER_LOCKED_CANDIDATE_PROBE：§2五候选SHA完全一致，21存储blob（最大262077 bytes），forward-only PASS、fixture干净，候选1634/315、60 OPEN五P0、222/222、819/581不变。正式分支仍1630/314，非实际发布。main run47064570386观测220/226 steps completed、无失败、Verify运行中，尚未全量验收。

本轮不复制数百条CI命令，既有ci.yml增加显式[ledger-storage-rehearsal]提交标识下的额外矩阵isolated-sharded，原current照常（fail-fast false），其他推送仍仅current。checkout persist-credentials=false，权限原contents:read不变。新增固定路径CI-only rehearsal脚本：要求GITHUB_ACTIONS、GITHUB_SHA精确、detached clean checkout及原单体，使用已验收prepare_ledger_storage_payload生成固定文件，在一次本地commit中纯存储变更，立即验证首次迁移门禁与完整R2恢复相等，随后原主CI全部既有检查（包括Full unittest与smoke）在此隔离本地commit运行；最后再校验旧临时投影未被跟踪且风险父比较成功。脚本无任意路径/命令输入、不执行push或改远端ref；此为只读权限的完整回归演练，不是新发布器，不在正式树添加数据分片。其余活跃19个专项workflow仍需核实实际依赖，不以主CI回归代替。待矩阵真实回执，遇失败修复后再演练，不提前迁移。NEXT：核对两矩阵、其余实际workflow及旧路径对象读取；若完整通过再准备正式存储切换和锁定候选单独原子准入。正式1630/314、60 OPEN五P0、CLOSED保持。

## 16. 全仓库演练首轮启动故障修复（2026-12-03）

基线 `d50745135c401b3c58b1a3ab8df02abc06bd12fe` / tree `7e95a7d20dc8070233bb2e212c295015518d5df6`，[main run47065128116](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47065128116) 的 isolated-sharded job144110055037 FAILURE：真实日志 ValueError: detached checkout required，停于rehearsal脚本第30行，早于任何台账写入；原current job144110055376观测221/228 steps completed、无失败、Verify运行中；continuity run47065128270/job144110056308 SUCCESS。原因是checkout默认按push分支名创建本地分支，非台账或研究数据错误。保留detached检查及所有安全限制，仅将主CI checkout ref显式固定为github.sha，继续persist-credentials=false、contents:read；精确commit checkout应形成detached HEAD，重新以[ledger-storage-rehearsal]标识触发双矩阵。未改变台账、状态、分片、候选或权限；待第二次真实回执，不声称全量通过。正式1630/314、60 OPEN五P0、CLOSED不变。NEXT：确认rehearsal真正启动后继续独立专项workflow实际依赖检查及主CI结果，修复出现的真实兼容缺陷。

## 17. 第二次演练启动成功与专项实际读取依赖适配（2026-12-03）

基线 `4d99231871e5ec49850448cf14d58490671363d7` / tree `01baa053df29976113339acfd0e4ca948a027e12`，R2六绑定与树6/6匹配；[main run47065664961](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47065664961) isolated-sharded job144111892716真实rehearse、bootstrap均SUCCESS，观测215/228步骤completed、无失败；current job144111893268观测221/228、无失败，仍未完成。continuity run47065664907/job144111891385 SUCCESS，另19项专项在现有单体布局均SUCCESS，不算分片验收。

逐个读取19个实际触发专项workflow及其命令，并交叉同HEAD真实CI的全仓库字面依赖清单：13FY/FZ/GA/GB/GC/GD/GE/GF/GG/GH/GI共11个实际校验脚本明确引用旧ledger并有直接JSON read/load；各workflow在setup Python后、任何消费者前接入固定路径bootstrap，保留原测试、条件、权限、触发规则。其余GS/GV/GW/GX/GY/GZ/HA/HB八个及其命名测试未命中该清单，不做无依据批量修改（动态依赖仍需实际回归/后续观察，非证明绝对无依赖）。11个改造须实际CI验证，尚未正式迁移；不再次强制触发双矩阵，保留既有精确演练回执用于判断。NEXT：领取第二次完整双环境结论及11个专项结果，处理实际故障；在全部门禁满足前不删除正式旧台账或准入四候选。正式1630/314、60 OPEN五P0、CLOSED保持。

## 18. 全量双环境验收与正式迁移对象锁定（2026-12-03）

精确当前基线 `2c70c9caafd15a756deff64dd33df9f6528a6bcd` / tree `c986284aa6ad586b39a9acc233261dd76038dee9`，[main run47066102550](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47066102550) job144113382575 SUCCESS，21/21实际工作流成功（含11项已改专项）；[双矩阵run47065664961](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47065664961) isolated-sharded job144111892716及current job144111893268均最终SUCCESS、229/229 steps完成无失败。分片环境Full unittest实际Ran 6299 tests in 639.009s，最后VERIFIED_EXISTING_PROJECTION及风险父比较通过。前轮启动缺陷关闭。精确continuity run47066102474实际63风险+21 R2通过；原字节4221497、SHA256 61e5ba83503e646d3950440221bb400ce8d9c4c98adf555271b47ec195a456b9、逻辑blob67958b394cdc6d58f08a4d6c276f6c48e78f93dc。完整原blob已由连接器fetch_blob读取，JS compact roundtrip逐字符一致、UTF8长度、SHA256及Git SHA1均核对，独立重建的19片manifest SHA与Python真实CI锁定542e0a104490317a74462db4d4621f65e4cfacde完全一致。先试上传最大262077字节片成功，单次批量调用超工具次数上限，改分批；前12片通过远端fetch_blob读取重算真实Git SHA/长度，后7片、manifest及binding实际create_blob返回SHA全部吻合。共21个Git对象已准备但未进入正式树。

锁定固定路径 `docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/`，各片如下（Git blob SHA-1/字节）：

| 文件 | SHA | bytes |
|---|---|---:|
| part-0000.json | 7513e02dba95fd369a8473a9af5bd33bf171c1e5 | 1511 |
| part-0001.json | 4eeb8bf5bc153fd55e047b9e076f02d0f9d6d0b9 | 261473 |
| part-0002.json | 7838cf36081545a83bd5240686875cc07600d93d | 36981 |
| part-0003.json | 1cd07fc55c34b43d6d89617e8856f95375a6f92b | 261938 |
| part-0004.json | 71a1e3b93461c01c97608a783666cbe700ed3b64 | 258293 |
| part-0005.json | f9de8a1fa5e24f35c59a0cbdf81c5284d5009c59 | 242378 |
| part-0006.json | 84b1943ac426b4d5d4ce7ea2bcca6dee73427ceb | 240015 |
| part-0007.json | 66809d307e3e9a50987e3089702a1ac8652f3459 | 243503 |
| part-0008.json | 4f06714ae30be8b64a20bbb22c8ad6116bfda1a2 | 261467 |
| part-0009.json | 954d1ae39fba8ed3106b8298c0b2fe02c2dbc201 | 261839 |
| part-0010.json | 86efb282536177811a138a064113965d5b48f9b0 | 261916 |
| part-0011.json | f52a664ef762d00cc1c036336294590a6e44608e | 173920 |
| part-0012.json | 83432d498910d6243a60f850bb9d88d9a4a98acb | 261903 |
| part-0013.json | 2b572ae14360b05f33e5f11aec2c75e632308f9f | 262077 |
| part-0014.json | 8410c1c5dc159d81bdddf6babe7be4fddb5aabc9 | 261783 |
| part-0015.json | 7388ef92ee0baf14f344c0d869618509cdefb6bf | 261643 |
| part-0016.json | bc9d52c8e3024a5515d61401442a18df9fe3443b | 261038 |
| part-0017.json | 72cce66f1c6b503c669c61041aa4fdd528c7dd57 | 258114 |
| part-0018.json | c6f9deb84601e4730c25f0d40e4137b71eea370a | 182745 |
| manifest.json | 542e0a104490317a74462db4d4621f65e4cfacde | 3230 |

独立binding `docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json` blob0d816d8db28686a9993eaf4d3a77423ff666eccf（276 bytes）。本轮先更新R2启动规则为双布局兼容，独立文档提交不改变任何权威数据；实际迁移必须另作storage-only commit，原单体删除+21固定对象新增（22 paths），父提交必须为已验收精确HEAD；旧ledger逻辑字节、其余五权威与view不改。后续可先创建不指向正式分支的候选树及commit、核对diff/全部绑定，待本协议准备提交精确CI成功且远端HEAD lease未变，再正式切换；迁移后独立CI成功方可发布锁定候选。不得以准备对象当实际发布。四来源仍未准入，正式1630/314、60 OPEN五P0、222/222、819/581、CLOSED不变。

## 19. 正式存储切换与遗留专项启动故障修复（2026-12-03）

准备基线c8f871b4ee0ce7140c8cd75f7d4fb640e08438ab精确21/21 Actions SUCCESS（主run47083350867/job144172780700）；已用非强制lease将正式ref从该基线切换到a301f9aa567593256076790cfd4b4be9097533e7/tree de4d19b6cbf2667c46d64c0ed0f83d4cfe5e91ed，回读确认。仅22个存储路径：删除单体并新增19片+manifest+binding，逻辑blob67958b394cdc6d58f08a4d6c276f6c48e78f93dc、4221497 bytes不变，其余五权威及view全不变。迁移实际continuity run47086391453/job144183484704 SUCCESS。旧单体保留在历史commit，不再为当前tracked权威。

真实迁移触发113项（REST两页，不止默认100）。当前结果 {"failure":92,"success":20,"in_progress":1}；92项失败与精确旧路径依赖交集完全相等；抽查13LI/13LB/13KS/13LD四个真实日志，均FileNotFoundError旧ledger路径，而非原文或算法判定失败。此前主CI全量回归未覆盖独立workflow各自启动，是明确的迁移验收遗漏，不将存储切换写成全门禁成功。逐一核对92个单checkout、单setup-python、单旧ledger路径触发的workflow，统一添加已验收固定bootstrap及新binding/parts触发，另11个无自身路径触发的workflow补自身路径，保证本次修复推送真正运行所有受影响入口。保持原有命令、条件、权限、历史证据及旧路径触发；一次原子修复提交，修改范围92 workflows+本回执，正式权威内容不变。该修复须新精确CI验收。

四候选锁定事务已在暂存分支staging/tianwen-r11-recent-candidates-ledger-20261203（8754abdd421178eaadd44ebba81a66ebc865dbd3/tree4a9b2d9cf7a2c88fe6468e55271825fe3db1645b）主run47084530366/job144176910490 SUCCESS，尚未正式准入。其逻辑五SHA与§2全匹配，分片候选manifest25a854e7b594e865153593c7f8b0d968df7fb1fc、binding47511215af85fd26818fc4257c522fcfd186cb82、part0000 06f0331bf95299668e0b7e027e984f06a0db0558、part0018 ef8e1ec632326e47b9ccb19d647d8e8556ffb7f7，余17片复用。修复后原候选父提交已不再是最新正式HEAD，禁止直接覆盖/强推；必须将这8个锁定变更在新基线重新构造原子候选并核对精确门禁。正式1630/314、60 OPEN五P0、222/222、819/581、CLOSED不变。NEXT：领取92修复后的完整分页Actions及精确continuity/main；若失败查日志修复；全门禁通过后才重新构造并发布四来源事务。
