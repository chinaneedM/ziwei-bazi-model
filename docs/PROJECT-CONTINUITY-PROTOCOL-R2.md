# 当前生效｜先读R1顶部至 TW-ACTIVE-GOVERNANCE-END，正常考据恢复，治理与原规则继续有效。

# 项目连续性与上下文治理 R2（天问试点）

2026-11-26 用户授权。R2 只改变取数、检索、恢复和验证的实现，不改变 R1 的史料权威、原页证据、未决事项、排盘 CLOSED、双体系独立、零付费/免账号、远端唯一事实源及 forward-only 约束。现阶段为可回退试点，不声称已提高实际 Chat 上下文容量。先验收天问，再分别适配石器时代、大六壬。

## 当前生效的启动与交接规则

本节用于每次续接。先读至本节末尾的边界标记，再按任务进入后附的合同细节和历次回执。R1及权威政策继续决定史料等级、双体系独立、确定性排盘 CLOSED、未决事项与前向修订、研究范围、取材及发布权限。本节只收紧取数和输出方式。 **启动边界检查：** 首读1–48行只是初始窗口，必须实际读到独立的结束标记；没有标记就连续补读，不得按旧20行停止。每次恢复必须纳入本节的低产出执行门与三波次续接规则。

1. **定位同一个远端基线。** 从 GitHub 读取当时分支引用，按同一 HEAD 取 tree、最近提交的 SHA/标题、相关开放 PR 和精确 HEAD 的 Actions。使用分支或 Git 数据接口、短提交列表，避免默认读取含完整补丁的提交响应。所有路径、文档和证据固定到该 HEAD，工作单元写入前再复查分支。重复输入「继续」可复用同一会话中已核验的不可变对象，分支变动后补读变化文件及其依赖。
2. **判断哪些检查确实适用。** Actions 按 `head_sha` 读取，必要时分页，并核对返回提交、工作流名称及结论。提交状态接口、仅列 PR 触发的接口和前一提交的检查均不能代替这一查询。记录全部失败和未完成的必需项，先排查阻塞和未完成发布。只把成功的当前提交和对应 job 当作相应门禁通过。
3. **读取紧凑恢复视图及治理约束。** 同次读取 R1、宪章、研究权威、图谱规则和广度路线，工具内保留全文，向模型提取当前条款和必要原文。将派生视图的六个 binding 与精确树逐一比对，检查 schema、authority、12000 UTF-8 字节预算、全部开放 P0、当前任务、两个最新批次和检查点。精确 HEAD 的 `verify-research-omission-continuity`（含 R2 verifier）成功且无其他已知必需阻塞，才可用它替代常规六文件全量解析。
4. **快路径失效就读权威文件。** 缺检查、绑定变更、异常、缺字段或超预算时，按 R1 读取六个原始 Git blob，在工具层完整解析并逐项核对。WORK 可在可写临时位置尝试 `git fetch --depth=2 --filter=blob:none --no-tags origin <分支引用>`，核对 `FETCH_HEAD` 及树后，仅检出需要的脚本和文件。确认服务器实际支持过滤再继续，失败时改用精确 blob 路径。可运行 `python scripts/project-context-r2.py recover` 从六权威输入只读计算投影，输出是本地恢复结果，CI 仍以 GitHub 结论为准。缺文件、空正文或工具截断均不能当作已读。需要分页时包含所有 P0 并保留未核实部分，超出预算仍须走 R1 分批核对。
5. **进入实际工作。** 依据 focus、next_deliverable、两批次与检查点引用，对照近期实质提交，再定点读取当前 Matrix 行、来源、台账和证据。focus 被截断时取原字段全文。完整来源查重必须包含根和所有 manifest 分片，复用本地 `search`、现有精确 CI 请求/结果或 Chat 工具层小批扫描。请求/结果校验、同本异名及范围边界见 §§2、5、6；未完成或旧 checkpoint 不是零命中。只有查重和史料准入所需的结果进入正文。 2026-12-08 用户要求扩大连续工作单元：每次「继续」默认在实际可用的单轮执行范围内串联多个实质研究单元（初次扩大试点约8项，随后按复杂度分档：常规研究目标15个；低复杂度且确可批量处理的任务目标20—25个；高复杂度原页考据、异文裁决与算法验证目标5—10个。此为目标区间而非强制下限，按实际可用执行范围、证据门禁、依赖与研究价值动态选择），一个完成即进入下一项，每完成一组实质成果即按既有原子发布合同保存或形成可恢复的远端检查点，原则上统一汇报，不因完成单个工作单元而主动结束本轮；实际完成量按独立实质成果统计，启动恢复、例行查重/CI/提交等辅助步骤不单独充作研究成果；未完成项明确标记，不为凑数切碎同一研究问题；不得以检索次数、重复门禁或无效步骤凑数，不因目标数量而降低证据与发布门禁，不承诺平台实际时长、后台执行或必然达到数量。 2026-12-08 用户确认三项目统一弹性工作批次标准。按独立实质成果计数，每项仅计一次；区分已验证/验收、已形成成果待验收、受阻/未完成，不把工具调用、例行恢复、重复查重、重试、状态轮询、提交次数或无实质增量的报告计入。独立的实质验证或缺陷修复可计为单元，但不得重复计算同一成果。安全并行关联取数；等待远端检查时，可推进真正独立且不冲突的有效工作，不为凑数扩大范围。每完成一组成果即按本项目现行发布门禁保存可恢复的远端提交，保留证据、未决、精确提交及NEXT；仅构建未发布的tree不算远端保存。统一汇报实际有效单元数（不能精确统计则明确估计）、已验收与待验收成果、主要阻塞、远端位置及下一步；重要发现、风险或必要用户决策可及时沟通，不因单项完成而主动结束一轮。根据实际产出、错误返工、上下文压力、依赖复杂度和用户反馈持续自主优化可回退流程，发现问题及时处理并记录边界；不改变项目范围、证据等级、隐私、零付费、软件冻结及既有验收约束，不承诺固定时长或后台执行。
6. **保存可恢复成果。** 用现有批次、台账和状态保存证据、待查和 NEXT，必要时先做可验证检查点；六权威输入变化时同事务重建并验证视图，连接器生成遵循 §3。优先复用常规 Git 或已验证的最小受限事务。发布前检查受影响门禁，安全更新远端后复查实际文件和精确 HEAD Actions；未完成的结果明确标记。工程阻塞优先修复，台账迁移、历史依赖和发布合同见 §§8–24。
7. **控制输出并评估。** 先选字段再输出，常规目标每次 ≤3000 字符，必要原文、完整 P0 和故障证据按需展开或分页。完整启动语和「继续」保持原含义。用已完成工作单元、工具输出量、重复读取及可重现的恢复成本评估，用户显式反馈优先。会话轮数和耗时仅在有可靠关联时比较，平台实际上下文余量未知。

同会话用 §28 的 `startup` 或工具层比对，只有 Git blob 相同且所需正文当前仍可用的路径才可复用。工作树有改动或需跳过文件检出时，直接以 `recover --head <完整SHA>` 读对应权威 Git 对象。

**台账存储布局兼容（2026-12-03，正式切换待独立提交）**：按精确HEAD的Git树判定，若仅存在 `docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json`，继续旧单体规则；若存在 `docs/RESEARCH-OMISSION-RISK-LEDGER-STORAGE-R1.json` 或 `docs/RESEARCH-OMISSION-RISK-LEDGER-PARTS-R1/`，必须验证完整分片布局，不得回退单体，禁止双重权威。六逻辑绑定的五个非台账路径仍逐一比对真实Git blob；分片模式下旧ledger路径在view中表示**重建后的逻辑Git blob SHA**，不再要求该路径是跟踪文件。固定Git树的独立storage绑定、manifest及所有正规分片严格核对；可用 `recover --head <完整SHA>` 或 `startup --head <完整SHA>` 复核；仅当精确HEAD连续性CI成功、完整分片绑定核对及其余门禁均满足时使用恢复视图。Chat无checkout时，先核对storage绑定及manifest真实blob；逐片按manifest的顺序、数量、字节数、SHA256、Git对象身份读入并无损重建，核对逻辑Git SHA、SHA256及长度，不用工具截断/空正文冒充已读。旧脚本需在受控checkout先运行 `bootstrap-ledger --head <完整SHA>`；其旧路径只是未跟踪的临时投影，不可提交或作为第二权威。首次切换必须单独提交，只允许删除旧ledger并新增固定binding/manifest/parts，父原字节及其余五权威/view完全不变；后续研究变更继续同一原子事务及forward-only门禁。既有历史固定commit仍保留原布局及重放语义。详见近期候选回执§18。

**Chat分片回执路径（2026-12-03，R2取数优化）**：前段“逐片读入并无损重建”可由**同一精确HEAD的受控只读CI checkout**执行，而非必须在聊天连接器中重复传输19个大对象。仅当以下各项同时成立：①固定HEAD/tree、无双权威、五非ledger绑定、storage真实blob及manifest真实blob、正规分片目录身份与数量均核对；②实际读取该HEAD的continuity workflow和受影响重建实现，确认checkout精确HEAD、bootstrap-ledger确实经read_sharded_revision_ledger逐片核Git身份、字节、SHA256、顺序、计数和逻辑摘要，不跳过校验；③对应run/job成功，实际日志包含相同HEAD的SHARDED bootstrap PASS、逻辑ledger SHA及长度与storage/view一致、父提交forward-only检查PASS、registry及R2 view校验PASS；④五P0及必要任务证据已读，其他必需CI无失败或未完成。允许复用该实际执行结果，不将连接器未读原字节声称为本地重建。缺任何一项、执行代码或工作流变化未经审查、回执过时/截断、绑定不合，仍按R1原字节恢复或显式阻塞，不降低研究准入、父提交、来源查重或发布门禁。读具体台账事件仍需定点展开实际分片；恢复视图非权威。实证：HEAD 2c3526d27a6112a3ae5f10f76e66855a9647b787，tree 8cb82cd5fe6419f3ef8caf914130f730ddfe0157，run47105544282/job144250257188实际bootstrap PASS；逻辑blob fbfc6c827613ce70a88f64f0835d39449a33f307，SHA256 d09099846be4a90c36bd685dcb50fc8dacf06182926fbbf4fd6ec38995f146ae，4229906 bytes；19片、60 issues、899 history、1056 checkpoints，63风险+21上下文测试通过，21/21 Actions成功。本轮只是验证执行地点和取数规则优化，不改权威状态版本；新HEAD须重新实际验收。

**R2.2 待办容量预防性治理（2026-12-04，待CI验收）**：从权威state版本1.1639.0起，若 research_execution_strategy.next_deliverable 超过800 Unicode码点，派生view的同名字段仅为首320与末480码点的显式PREVIEW ONLY预览，并附 next_deliverable_projection（固定权威路径/字段、完整码点及UTF-8字节数、完整字符串SHA256、首尾及省略长度）。短字段和1.1638.0及以前的所有历史投影保持原样，避免破坏旧blob重放。不得把预览拼接后当作完整待办或据此删减权威任务；发现该元数据时须从绑定的精确HEAD state读取完整字段（工具层可分页、按任务定点输出），核对完整字符串UTF-8摘要及长度后决定任务；startup读路径包含state，保留内容仅在相同blob且实际可用时复用。recover仍输出派生视图而非完整待办。六权威绑定、P0、focus、checkpoint、批次、12000字节门禁及历史证据合同不变。首次真实新版本准入须验收该投影与权威完整字段对应、全套门禁及历史重放，不预报实际容量收益。

**2026-12-08｜低产出触发纠偏（用户确认，立即生效）**：批次目标是改进控制量，不是单纯汇报指标。每轮先明确任务类别、目标区间、若干独立同主线备用任务及各自可验收成果；高复杂度以5–10、常规15、低复杂度20–25为起始目标。实质边界及结束前复核实际单元数；低于区间下沿（常规低于15）即触发一次根因诊断、当轮能做的最小修复和剩余有效任务选择。可控原因须先纠正并尽量继续，不能仅记录不足然后照旧结束。执行动作：①恢复取数先投影后输出，禁止打印完整connector包装、历史数组、完整巨型state；只输出绑定、计数、全部P0、指定focus/next及必要原文（常规每次≤3000字符，必要证据可分页）；相同HEAD已核blob不重复读取，分支变动只复核变化及依赖，R1/R2门禁不减。②将可并行的独立取数合并；阻塞来源先保存访问边界、转同主线独立备用任务，不为凑数反复探针，不等远端CI时空转，也不越过实际必须门禁。③区分已验收、可恢复候选、受阻/未完成；声称本轮直接目验/计算/检查必须有本轮真实调用或明确引用的既有回执，不能以旧笔记、预期结果或无法访问的文件充当本轮实证。仅在平台执行预算、不可绕过的依赖或全部剩余高价值任务实际阻塞时允许未达标结束，明确未达原因及已做纠偏，不承诺固定时长。连续低产出时比较最近3–5个同类批次（样本不足注明），按实际任务复杂度、验收产出、重复读取、返工、等待与上下文压力调整；不得因单轮失败自动下调目标掩盖可修复问题。复用现有批次与NEXT记录，不新增权威数据库；不改史料准入、五P0、产品CLOSED、零付费和安全发布合同。独立项目分别校准，不干预其它在途工作。

### 项目独立批次自适应校准（2026-12-08）

用户确认：三项目统一弹性工作管理框架，不统一实际批次数量。各项目工作内容、复杂度与单元尺度不同，由助手在每轮执行中自主监测与校准，无须用户逐轮决定。常规15、低复杂度20–25、高复杂度5–10仅为初始参考。

- 在既有批次汇报、成果回执及NEXT中紧凑记录有效单元（已验收、待验收、受阻分列）、任务类别与复杂度、可靠可得的单轮耗时、有效产出及验收率、上下文与中断、外部检查等待和重复返工成本。注明用户观察或其他实际计时来源；端到端耗时与有效执行耗时区分，缺可靠数据记未知。不另建权威台账，不把等待、调用、提交计为成果。
- 本项目独立比较最近3–5个同类可比批次（样本不足明确标注），逐轮和实质边界复评；稳定且有独立实质任务则逐步扩大，复杂度、错误、返工或上下文压力升高则缩小，优先修复问题。不以另一项目单元数或分钟数直接换算，不为凑数或延时重复劳动。目标是增加可靠成果、减少用户反复输入“继续”。
- 天问分别校准文献定位与批量查重、完整原叶/异文与传承考据、复杂算法差分及证据准入；关注实际来源读取、全分片查重、全部P0、精确HEAD和原子发布门禁。紫微/八字独立、确定性核心CLOSED及现有历史证据等级不变。
- 每组成果仍按原发布门禁及时保存，区分候选与验收，统一汇报实际结果、限制及下一轮建议目标。只在本项目新轮次/批次边界启用，不干预其他项目在途工作；不承诺对话外监控、后台执行或可控固定时长。原授权、零付费/隐私边界、启动语与实质断点不变。

**2026-12-08｜低产出纠偏的执行门（覆盖原先仅诊断的执行方式）**：连续三次自报5/5/6单元且未达常规15；不是下调目标的理由。默认按三个约5项的实质成果波次安排，第一组开始前从当前NEXT、已提交待验收材料及双体系独立缺口中选择不少于目标数量的不同可执行候选，并准备不依赖同一受阻对象的备用；高复杂度、批量类仍按原分档，不能事后改类别掩盖短缺。先读取最新全库查重回执与命中来源ID，已覆盖同对象同范围的材料直接复用，只有明确的新原页、异文、机械对照或实质验收差异才另计。每组保存后立即检查剩余候选并继续下一波，**Git提交、CI启动或完成单组不是本轮终点**；CI等待期间做下一组不改变权威输入的取证与候选准备，正式准入仍受精确门禁；合并互不冲突的公开检索、取数、查重请求与候选文档，保持请求最多24词、返回最多20项及截断再查约束。低于目标且未到不可绕过的执行边界时必须先尝试下一组或替代路径，不得只输出“不足”。回执在现有批次文件中列出已验收、候选、跳过/受阻与实际剩余，统一报告；不另造日志、权威数据库或人为拖延。首次恢复时读取最新实质提交的续接队列，按目标、实际产出、重复劳动和返工重新取舍；队列只是待办不是成果，不能假称全部完成。禁止把平台剩余预算、固定耗时或自动继续当作可控事实。此次不改变任何研究/准入门禁或三项目各自范围。

### 质量不退化的硬门（2026-12-08，用户确认）

工作单元扩大和耗时缩短必须服从准确度、研究深度、必要覆盖及可复核性，数量和时间不得反向支配证据标准。每波先明确成果的独立性、证据级别、反证与验收条件；末尾以实际证据逐项核对来源身份、文字/数字、依赖关系、史实与推断边界及现行实现（涉及机械规则时）。未充分完成者列候选或受阻，不能按完成计数。原页、转录、目录、现代回溯与算法验证不得相互替代；五P0、双体系独立、CLOSED及原有CI门禁全部保留。

在既有批次回执中抽查最近3–5个同类可比批次的证据链、异文/反证覆盖、复算、误归属、重复计数、验收率及实质返工；新发现的质量问题立即修复或保留未决，不靠CI全绿替代学术审查。样本不足、时间不可可靠取得或任务复杂度不同时明确标注，不据时间变化推断精度。可压缩重复恢复、重复检索、传输及等待，不能省略必要阅读、推演、反证和验证；发现准确度/深度下降即暂停扩大、纠正根因、必要时回退批次并复验受影响成果。只有质量证据稳定且存在独立有效任务，才逐步扩大；不以人为拖延证明思考深度。常规15、低复杂20–25、高复杂5–10仍为弹性参考，不作质量门的例外。该条与低产出执行门并行，出现冲突时质量门优先。无需用户逐轮提醒；不另建台账，不承诺平台计时、后台执行或固定成果量。

**2026-12-14｜专项A取数硬限幅试点**：Chat连接器先在工具层解析精确HEAD的响应，显式选择字段，再以 `JSON.stringify` 序列化并按 Unicode 码点核对常规3000字符预算，超限拒绝输出并分字段/分页，不自动截断；禁止直接 `text(response)`、`text(state)` 或输出整个commit diff/历史数组。完整NEXT、全部P0和必要证据单独保留并核对，不以预览替代权威值。实际例：`function bounded(o){if(!o||Array.isArray(o)||typeof o!=="object")throw Error("expected projection");const s=JSON.stringify(o);if([...s].length>3000)throw Error("page required");return s;}`；仅对明确白名单投影调用 `text(bounded(projection))`。本门可迁移到其他项目，不能约束工具宿主内部传输或证明平台容量增加。专项A/B回执见本文末；历史焦点迁移前须核全消费者、写入路径及回放，不先改权威状态。

<!-- TIANWEN-R2-STARTUP-END -->

以下保留 R2 的专题合同、试点过程和历史回执。续接只按已触发的事项调取对应章节，历次回执中的 HEAD、进度与待办均以其当时基线理解。

## 1. 新对话/继续：有限输出、完整验证

1. 每次新对话从真实远端分支读取 HEAD/tree，最近提交和相关PR、精确HEAD Actions（分页）。工具层仅输出 SHA、最新提交摘要、所需路径/Blob SHA、计数、失败或未完成项；禁止把完整 API 响应、整个树、历史焦点/检查点数组或所有 workflow 文件名送进模型。相同对话同一已核HEAD的不可变blob不重复展开；HEAD变化仅核对变化对象及依赖。
2. 读取本协议及R1 governing policies、宪章、研究权威、图谱与广度路线；以相关段落为主，保留全部适用约束。若新政策、冲突或不明依赖出现，展开核实。
3. 读取 `docs/PROJECT-RECOVERY-VIEW-R2.json`。这是**纯派生视图，不是第二状态数据库**。必须逐项将 bindings 与精确HEAD树中六个真实路径的blob SHA比对，检查 schema、authority、预算、全部P0条目数、当前任务和两个最新批次/检查点。只有 exact-HEAD `verify-research-omission-continuity` 成功（含R2 verifier），且其余必须门禁无已知失败或未完成阻塞时，才允许以此代替六个大型文件的例行全量解析；不将其它CI或前一HEAD的成功当作当前成功。没有成功检查、绑定不符、缺字段、预算超限或不一致时，回退R1：直接读取相应权威blob，在工具层完整解析，精确投影必要字段。所有P0保持可核阅，若超过单页预算分批，绝不悄悄裁减。没有完整读取就不能声称完成。
4. 根据 focus、next_deliverable、latest_matrix_batch、latest_breadth_batch、checkpoint.evidence_refs 打开当前相关文件。focus.truncated=true 时必须取权威current_focus指定项完整正文。只在任务实际需要或冲突时读取历史文件。R1当前源/图/Matrix/遗漏审计及全量来源查重门禁仍有效；无新研究证据不得改变语义状态。
5. 每次工作单元以原子提交保存结果、状态、风险、下一步；不依赖会话结束摘要。写入前重查远端，非破坏性 lease。六个权威输入任一变化，必须同一提交重新生成恢复视图，不用将新HEAD写入文件。运行脚本 `python scripts/project-context-r2.py build`，随后 `verify`。Chat connector-only 时使用下方等价投影合同生成，再由CI严格复验。
6. 工具输出常规目标每次≤3000字符、恢复视图≤12000 UTF-8字节。只在具体证据、异常、代码审查需要时扩大，明确原因；不能因预算拒绝必要的历史核实。分页输出只返回必要条目，绝不把截断/缺页当作完整。每轮记录有效成果而非以固定分钟/次数作为完成标准。上下文余量不可直接测量，采用输出字符数、重复调用数、完成工作单元作为代理指标。

## 2. 查重执行基线（完整索引尚未构建）

`python scripts/project-context-r2.py search "题名" "馆藏号" --limit 20`：在真实checkout内复用R1全库source verifier，随后遍历根及全部分片的实际字节、校验hash/计数，搜索原始JSON或解码后的单个字符串/键；输出完整匹配数、有限路径、分片hash和截断标志。精确字面检索≠语义消歧/版本同一。必须显式提供繁简异文、别名、编号；匹配后读原记录判断作品/版本/物件/数字替身。不可用局部未命中声称全库无重复。

Chat connector-only 无本地checkout时，用 `functions.exec` 工具层逐批读取精确manifest中的blob，分组约8–16片（实际工具限制优先），在每批中校验schema/count、原始JSON和递归字符串检索、累计已扫描编号、匹配路径、缺失/失败项和总数。工具层只输出少量计数与命中；完整232片当作一个调用已实测超出单次工具调用限制。根647条单独核查；不得凭文件清单判正文无命中。完整查重未完成须保持检查点OPEN。后续评估可校验、按blob增量更新的查询索引/分包；不提前加入复杂Bloom算法、全量重复数据库、额外CI工作流或未经证实的检索结果。优先在同一工具中一次扫描同时检查多个候选来源。

## 3. Chat端生成恢复视图（无checkout时）

从新提交拟纳入的六个权威输入原始JSON及实际blob SHA派生；以scripts/project-context-r2.py::project为精确合同。生成过程保留六个path→SHA绑定，状态schema_version/current_stage/invariants，Matrix行数和audited IDs数，根sources/manifest统计，graph nodes/edges，ledger open/P0（排除RESOLVED_WITH_EVIDENCE），research_execution_strategy.phase/next_deliverable/latest_breadth_batch_doc，historical_audit.latest_batch_doc，ledger最后checkpoint.id/evidence_refs，以及最后current_focus的零基索引、最多1600 Unicode codepoint的text、truncated布尔。全部P0包含id/title/status/next_action。字段名以现存视图为准，不复制完整历史对象。不修改权威状态来适配视图；生成blob和所有权威变更在一次tree/commit中发布；CI对六个原始文件重算并逐字段比对。生成或预算失败时不得伪造视图，改用R1恢复并修复门禁后继续。

## 4. 试点验收与复盘

基线HEAD 3a36af6bab030623c543a64bdfd30327cb78baa2。六个权威JSON工具返回合计7,609,276字符，派生视图4,594字符（99.94%字符量缩减；非实际token/总启动成本）。232分片，1286来源，32开放风险（P0五项），Matrix222/222，图468/375；15DN provisional仍为当前研究任务。不改变语义状态，原资料不删除。原先单次操作枚举1096个workflow或大量文件名会产生不必要返回，后续仅取相关统计/异常。当前直接git checkout因DNS不可用；真实数据上的Python测试由远端CI执行，未通过前保持试点，不使用快路径。后续用真实新会话对照启动输出、调用数、时长和有效完成量，检验索引方案及大量历史workflow触发成本；先统计触发条件和保留功能，不擅自停用旧门禁。确认稳定收益后才向另外两个项目推广。禁止承诺固定对话容量或固定运行时间。

## 5. R2.1：复用现有CI作精确全库查询（2026-11-26）

R2首版真实CI中全库控制检索与其余5项测试合计0.143秒；连接器单次32片读取亦已超调用限制。因此优先采用已存在的检查点与CI计算，不另建索引数据库、重复语料包或新workflow。对需要全库字面查重的研究，在**原本就需要提交的研究检查点**同一原子提交添加或替换 `docs/PROJECT-REGISTRY-QUERY-R2.json`（schema、query_id、当前checkpoint_id、registry manifest blob SHA、明确异文/编号terms、limit≤20），保持研究语义未结项。现有 `verify-research-omission-continuity` 调用 `request`，在真实checkout中重跑R1完整来源门禁并逐字搜索所有根及分片。禁止为查询任意外部命令、网络地址或路径；请求仅为固定字段的字面字符串。
 
领取结果：读取精确提交的成功workflow/job日志，在工具层只提取 query_id 对应JSON一行，核验 checkpoint_id、request_blob_sha、registry_manifest_blob_sha、全库files/records、per_term_matching_files、scope、status=PASS、truncated。不得把NO_REQUEST、STALE_CHECKPOINT、失败、排队或缺失输出当作零命中；活动请求manifest变更必须修正后再执行。旧请求不属当前checkpoint时明确跳过，无须删除历史提交。若truncated=true，不作完整候选判定，按需要补读匹配路径或细分查询。语义近似、异体字、同本/版本/物件/替身仍由研究者判断，不升级为原页证据。
 
结果若已满足且manifest/request/checkpoint/验证程序均未改变，可复用相应已验证结果作候选来源；新HEAD接受仍按R1/R2验收门禁，发生源登记变更立即失效。此方案利用现有阶段检查点，不增加用户操作；无需检查点或CI不可用时仍用本地全库命令/连接器小批扫描，不为了查询制造无意义提交或等待空转。试点15DN请求覆盖此前明确的八个查重词并补三个书名异体组合，保留TW-OPEN-0032，未据查询自行准入来源或改变历史状态。

## 6. R2.1 真实恢复复核与查询结果保全（2026-11-26）

在新的 Chat 会话以原 R1 启动语恢复成功：HEAD `b2782a5cc4d43de51e52f8adc53222371c00368c`、tree `51aebbc1a520b1b699f22733025d2930fb8d06c3`，六个恢复视图绑定与真实 docs tree 逐一吻合；[精确HEAD连续性CI](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/45765999635)通过，视图5108 UTF-8字节、全部五项P0保留、62项原遗漏风险测试及7项R2测试通过。复核时21项Actions中20成功、clean-training-system仍运行；不得记为全通过。常规 fetch_file 对大current-state返回空正文，证明不可将其当作已读；R2验证视图/必要时权威blob回退仍是正确路径。

查询日志有保留期限，不应成为唯一长期研究交接：已验证的字面查询结果应以最小记录附入现有对应检查点或后续正式批次，保留 exact-HEAD、run/job、request/manifest/验证程序blob、checkpoint、范围、逐词统计与截断标志。恢复时优先读该记录、验证当前绑定及适用门禁；有冲突、绑定变化或缺少可信验证时回到原日志/重算。不得新建第二查询数据库；不重复粘贴日志全文。15DN 的真实结果已追加于原检查点；旧段落为当时尚未完成的记录，不能忽略其后追加的验证。此次仅保存基础设施执行证据，不宣告研究批次完成、不准入来源、不修改历史语义状态或关闭风险。下一次研究单元在完成语义去重和证据准入裁决后按R1/R2原子更新权威状态与派生视图。

原启动语继续永久作为兼容入口；后续协议升级由 R1 指向当前生效协议，无需用户反复更换启动语。首次真实会话验证不等于已证明多轮上下文寿命提升，仍需后续有效工作单元对照。

## 7. 用户续接信号与上下文反馈（2026-11-26，用户明确确认）

默认解释：用户发送完整固定启动语表示上一大对话遇到上下文限制、开启新的大对话；发送「继续」表示当前大对话内进入下一小轮。用户明确表示主动换对话、切换任务、正常结束或其他原因时，以其说明为准。启动语是用户行为代理信号，不是平台遥测；不得宣称能直接观测实际上下文窗口、剩余token、截止时刻或上一轮未保存思考。无法看到前一会话完整记录时，不虚构精确轮数、耗时或消耗量，标记UNKNOWN。

用户提供的历史基线：早期每大对话约5–7个小轮、典型小轮约20分钟；近期约2个小轮、小轮不足5分钟。均为用户回顾性描述，不是平台测量。R2.1从2026-11-26试用，不以单次结果宣告长期收益。

每次实际续接时以已有记录核查可观察的工作单元完成量、远端检查点完整性、工具返回字符量、重复调用、恢复成本及可能的上下文浪费；能够可靠关联时才比较同一大对话内小轮次数。优先记载异常、可操作修复及阶段性实测，不新建逐轮日志、数据库、自动化或额外用户操作。完整启动语依旧兼容；不要求用户另报何时触发限制。每次会话以研究质量及有效成果为主，不用固定耗时或轮数填充任务。

实施层规则：工具输出一律先构造明确字段白名单，再限制长度，尤其禁止直接输出整个 research_execution_strategy、breadth_first_progress、current_focus历史或checkpoint_log。长正文仅在具体证据审查时分段读取；先统计并报告所需字段，保留完整原始权威数据和必要审计。15DN曾出现一次工具投影误将完整历史进度字段输出（工具报告截断），此为明确的执行缺陷，后续避免；不能把工具截断当作原始文件已完整呈现。不得因压缩而削弱来源、P0、forward-only或CI门禁。


## 8. 工程故障优先与原子发布补充门禁（2026-11-29）

R8六来源已在提交 `fc0c0d33cb180acd108c669d1c498017599a604f` 正式入库（1505来源/280分片，state 1.1588.0）。发布作业验证成功，但后续精确HEAD `dd6ab1654f72cb7e4d7a4e8a7fa1bb06b36f8962` 的21项Actions中10失败、11成功。逐项读取失败日志，9项独立旧门禁和主CI在G893/台账全局批次前缀比较处失败，均指向R8将global prefix从13ZZ改为13CU而未同步TW-OPEN-0005。非排盘算法、非古籍数字裁决错误，不得删除旧门禁或以专项成功掩盖全套失败。

修复事务 `11c3f1c856d0fce5d58847918108353ee7dd2c8c` 仅改权威ledger及派生view；保留旧action及新增可审计revision，反向还原验证完整ledger对象完全相等。来源、图谱、状态版本、1019检查点和59未决五P0不变。[修复作业](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46241963942) 的62风险测试、9 R2测试、13EH/13GH/13GG/13GI直接重放全部成功，远端ref等于实际测试提交。此记录不替代后续精确HEAD全套Actions结果。新增中央G893滚动action前缀校验和回归测试；已消费的一次性发布/修复write job撤除，现有连续性工作流恢复contents:read。保留两次request和历史提交，不开放任意命令/通用写入接口。

工程执行顺序：每次先检查精确HEAD失败、现行权威绑定及未完成发布事务；发现新增工程阻塞、状态漂移、候选积压、重复验证或容量风险，登记实际原因、影响范围、下一步及验收条件，工程P0先修复再扩大研究范围。发布前验证所有受影响的历史门禁，不以单个专项绿灯宣告全套验收；提交后核实真实远端文件及精确HEAD Actions。当前大对象正常Git原子发布已实证可行，但单一ledger 4MB和增长中的状态/研究日志依然是维护债务；在未完成所有读取者兼容审计、旧历史完整等价重建、故障注入和回归前不直接迁移为分片。优先评估复用现有正常Git执行路径、通用只读预检和边界明确的最小事务，避免为每个批次复制大量工作流。历史证据缺口与工程故障分别治理，不能因工程整改关闭历史问题。

R9朱思本候选的全库字面查重结果已实际领取：精确HEAD `dd6ab1654f72cb7e4d7a4e8a7fa1bb06b36f8962`、[连续性run46241177875](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46241177875)、job141278086673、request blob `20a3b270bfb88c2ce76c3d322e1e86533754b0de`、manifest `edb1a455670af504c42087d065743a28e3cbc7a9`、checkpoint TW-CHECKPOINT-15FF-R8-REGIONAL-CROSS-CIVILIZATION-ADMISSION-20261129、验证程序 `3387254ce53ec0a1f1a3b779291e0c40997bf190`。281文件/1505记录、24词各0字面命中、无截断。完整请求仍可从该提交恢复；这仅限字面查重，尚未完成版本与同底本语义去重，不计新增正式来源。前一次27词请求因超过24词门禁失败，已纠正，后续提交前校验请求数量及唯一性。R9候选及其他尚未准入研究不丢弃；先按现有研究日志逐批清理候选并正式归档，不继续无限追加临时检查点。


## 9. 工程债务：已消费的旧写入器与台账迁移边界（2026-11-29）

恢复基线 `780dc65fae49bcaff54bca033e2d2daf0b572b8c`，tree `b1dbb5c8e5c5816b65e6be541f81548379c35af6`，六权威绑定6/6，20项Actions成功、主CI尚运行至Full unittest，不能冒称全套通过。state 1.1588.0、1505来源/280分片、222/222、819/581、59 OPEN五P0、core CLOSED。

逐一核查旧sync-batch12at/au/av-state-once工作流，均含contents:write、修改state/根registry/连续性验证器并push开发分支；硬编码版本分别1.53.0、1.54.0、1.55.0。对应12AT/12AU/12AV批次在当前权威completed_batches均已正式登记（当前state blob 0941556eb2e9831152f827f18bc0a862b9e42778）。本次仅将三个已消费写入器改为手动触发、只读无操作的退役存根；旧内容留Git历史，新增R2测试守护上述三项及已退役12CP的无写入/无push边界。不触及历史证据、主CI或产品发布/其他分支工作流；不据名称一律删除工作流。

现有精确HEAD专项CI run46242168153/job141281200207 的 TIANWEN_LEDGER_DEPENDENCY_INVENTORY 是全tracked文本字面静态清单：路径/格式431文件（11资料、420其他，其中93工作流）；字段442文件（7资料、435其他）；验证器入口79文件（8资料、71其他，其中66工作流）。各组有重叠，非实际运行时调用数。真实树中ledger 4,077,382字节、state 1,804,755、graph 1,243,846、root registry 1,047,766、15FF研究检查点913,879；1096工作流文件共4,760,259字节。禁止将静态引用计数当作完全依赖图，禁止直接把R1 JSON替换为manifest导致旧消费者失效。

迁移顺序：先做只读分片与字节/对象等价重建的实验（历史checkpoint及issue history顺序完全保持，拒绝缺片/重复/篡改/错序）；再分类现有直接路径读者与历史快照验证器，确定统一兼容读取层及分支/工作流bootstrap，验证原始forward-only门禁和父提交比较仍有效；所有受影响消费者与完整CI通过后方可原子切换唯一权威存储。过渡期R1单文件为唯一权威，不提交第二份长期同步数据库、不宣称大对象存储债务已清除。不为统计重复触发新CI；优先复用已存在的精确HEAD日志。后续另行清点现行21个工作流触发范围及主CI重复步骤，按实际证据收窄触发或合并复用，不跳过有效的原页与数值门禁。



## 10. 大型台账只读无损分片实证（2026-11-29）

当前正式ledger blob `36b093fe46b718994b10790c93c4397a34f1519f`，4,077,382字节，SHA-256 `3557aeecfec7aaf4035fdcd879545d333b5a80ae73444de74ac11eff3b5b4d3e`。结构实测：issues 2,460,582字节，checkpoint_log 1,615,418字节；TW-OPEN-0005单项2,198,983字节、742条history，history字段2,021,001字节。59项issue共有895条history，最大单条history 52,618字节；去除history后最大单项177,971字节。单纯按issue分片不足以解除容量风险。

实验代码提交 `5daa256dff4f6a89f5807329b9b5c4c768ee1787`，精确HEAD [连续性run46242997893](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46242997893)，job141283790007，日志标识 TIANWEN_LEDGER_SHARD_PROBE。63项risk tests、11项context tests通过。真实checkout内用临时目录按256KiB上限切分，header 1片、issue 2片、history 9片、checkpoint 7片，共19片；最大262,077字节。记录1 header/59 issue/895 history/1019 checkpoint完整，重建字节及JSON对象均与原文件相同，原权威文件未修改。独立外部源摘要绑定、分片摘要、顺序/偏移/计数、key顺序、ID唯一性均校验；8项故障注入全部拒绝：tampered_part, missing_part, unexpected_part, duplicate_descriptor, reordered_parts, wrong_offset, wrong_source_digest, rehashed_checkpoint_reorder。保持唯一权威R1原文件，试验分片仅临时文件，不提交第二份数据，不声称生产迁移完成。当前probe限定exact compact JSON，若未来格式改变或单记录超限则fail closed，需另行审计，而非自动改写原文。

下一阶段不是立即删除ledger原路径，而是先建立兼容读取与历史父提交读取合同：区分直接Path.read_text/json.load、R1中央读取、脚本独立历史检查、git show HEAD^:ledger、恢复视图blob绑定、CI工作区读取及任何写入者；先从实际运行的主CI与19专项验证取代表性消费者，证明同一接口可在旧单体及临时分片重建输入上保持相同行为，再扩展完整静态清单。需要明确唯一权威、旧提交兼容、原子写入及回滚，任何门禁不可因新格式而变弱。19片为实测切分布局而非最终持久化格式裁决。

旧主CI run46242168151、46242529383在本轮复核时仍处于Full unittest或运行中；新实验提交20项成功、主CI仍运行。主CI目前push/pull_request无路径过滤且无concurrency，timeout20分钟；不将长耗时直接认定为测试卡死，待读取完成结果与实际步骤耗时。19专项工作流均无文件路径过滤，已核验其触发配置；后续先做依赖/执行覆盖比对再收窄或合并，保留现有有效校验。不要连续制造无意义提交消耗主CI；每个后续工作单元需要实际修复或可验证产出。

## 11. 主 CI 专项 unittest 重复执行治理（2026-11-29）

上轮精确提交 `f32bc800dff8133789eb0c31750f48d187e4e39e` 的连续性 run [46243525244](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46243525244) / job141285429272 成功：19片重建的字节与对象一致，63项风险测试及11项上下文治理测试通过，原中央风险验证、父提交完整性验证、R2恢复视图一致性及8项故障注入拦截均 PASS，原权威台账不变。此证据不等于所有旧读取者均已迁移；单文件仍是唯一权威。

主 CI 基准取实际成功的 `780dc65fae49bcaff54bca033e2d2daf0b572b8c` run [46242168151](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46242168151) / job141281200282。作业约705秒，其中 Full unittest 6287项、526.127秒、3项skip。按真实日志的 unittest 名称、完整限定标识与结果逐项比对：全量阶段之前234次专项 discover 共报告1913项执行，解析覆盖1913/1913项、1895个唯一标识；全量阶段日志可解析6282条结果（其余5条不纳入逐行对比），覆盖全部1895个先前标识，已解析结果差异为0。该比较是特定成功提交的实证，不保证未来运行一定通过。

当前同一主工作流中所有234条专项调用均为 `python -m unittest discover -s tests -p <pattern> -v`，无单独 env、工作目录或条件。去掉这些重复 discover 调用及仅含此类调用的10个空余步骤，保留末尾唯一全量 unittest、全部直接 verify/py_compile/其他命令及其相对顺序、原有触发范围、权限和超时；独立连续性及其他专项 Actions 不变。此次是受限性能整改，不改变测试代码、研究数据、规则、状态版本或失败标准。新 HEAD 主 CI 完整成功才可验收；若发现覆盖下降、状态依赖或结果异常，恢复对应隔离测试并调查，不以预估耗时代替验收。下一轮记录同口径实际耗时和测试总数。台账历史读取者/写入者兼容、正式分片迁移仍为待办。

## 12. 主 CI 去重试验失败与原样恢复（2026-11-29，前向更正）

第11节的实证重复覆盖统计仍有效，但删除234处专项调用的试验 **未通过验收**。精确HEAD `bb62e25a4efce37ca859f006d3f2b58fee07ea19` 的21项Actions中20成功、主CI失败。[失败run46243883473](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46243883473) / job141286546659 在第7步 Fusion Chart Product R1 machine gate 明确报错 `ci.yml: missing required R1 gate step 'Focused desktop acceptance tests'`，全量测试尚未运行。根因是优化前仅核对运行覆盖，未核对工作流文本/名称/路径/隔离执行合同；旧 `scripts/verify-fusion-chart-product-r1.py` 不仅要求该步骤名，还要求两个桌面测试文件名存在。不得以添加空步骤/注释、删除检查或改写产品闭合合同掩盖失败。

本次前向恢复主CI整个已知旧blob `89fafeb3249fae0822a148cbdf9b6b60e54c6ca0`（来自 `f32bc800dff8133789eb0c31750f48d187e4e39e`），不回滚分片实验、风险验证、来源或历史状态，不重写失败提交。新HEAD完整CI仍须验收。暂缓大范围测试去重；后续先从实际Git checkout清点所有读取ci.yml的程序、测试、工作流与显式合同，核对隔离运行和独立验证依赖，再做最小改动，预检受影响门禁及完整回归；无充分收益时保留原方案，不制造多轮重复失败。不得把基准耗时比较当作优化验收。当前优先恢复绿色门禁，其后继续台账兼容/候选研究。

## 13. 大对象传输实证与恢复研究主线（2026-11-29）

恢复基线 aa92f7f40e91ab9a0134c0dd33af7c7c8768c1ec。精确连续性run46244118092成功，原R1产品门禁在恢复后的主CI run46244118162第7步成功，主CI仍运行，不能声明全套验收。对现行精确Git blob作工具层读取：ledger `36b093fe46b718994b10790c93c4397a34f1519f` 完整JSON 3,744,134字符/4,077,382 UTF-8字节（59 issue、895 history、1019 checkpoint）；state `0941556eb2e9831152f827f18bc0a862b9e42778` 完整JSON 1,739,416字符（1.1588.0、3284 focus）。旧Contents读取为空不代表数据丢失。以同一原始ledger内容作幂等create_blob对照，连接器报h2 protocol error；213,839字节的既有JSON `cd3b63afaa5232e8332d2879a2de5136411a3a84` 同法返回完全相同SHA。未创建新树/提交或变更ref；不从两个观测点推断精确传输上限。当前容器直接git ls-remote仍DNS无法解析github.com。后续不再重复相同大对象写入探针。

裁决：大对象读取已有可用fallback；直接大对象发布受传输限制，但R8已证明受限Git checkout事务可以完成正常原子发布。暂不迁移大量直接路径/历史父提交消费者，保留已验证分片实验；不因连接器传输故障误认Git数据已损坏。正式研究准入时复用最小、范围锁定、预检后原子Git事务，不开放通用远端写入器。优先清理既有候选而非持续制造工程试验。此次新增候选补证 [15FF-R9朱思本馆藏物件](research/TIANWEN-15FF-R9-ZHU-SIBEN-COPY-CATALOG-ACCESSION-ADDENDUM-R1.md) 与现行查询请求同一提交，未更改六权威输入、未准入来源；下一轮领取新24词查重，合并旧查询结果，裁决馆目/受读层，原叶仍待证。

## 14. R9实际原子发布成功与一次性写入器退役（2026-11-29）

[预检run46244949724](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46244949724) job141289874895：63风险、12上下文测试成功，TIANWEN_R9_PREPARED_REPLAY=PASS_PREPARED_NOT_PUBLISHED。触发提交45cfa410a156b1564edcc10da7ed08297385a777的[发布run46245169709](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46245169709)，verify及publish-r9均success，job141290691742报R9_EXACT_PREFLIGHT_BLOBS_MATCH=7，63+12测试通过，R9_PUBLISHED_AND_VERIFIED_HEAD=0e98672b141a5f04f83e0921618406cb8880afda。真实远端ref及7文件逐项与预检SHA一致，六权威绑定与tree a657a497fb158b3276a3a7b3c534a9e769cf772f 一致。bot原子提交本身没有独立Actions，不能冒充exact-HEAD独立CI success；此次移除整个publish-r9 job（仅保留read-only verify，保留R9候选变更paths），新HEAD需独立连续性与主CI验收。R9正式1.1589.0、1510来源/281片、1020检查点、59 OPEN五P0、222/222、819/581、CLOSED，未新增谱系边。既有大对象发布障碍连续两次经实际限定原子事务解决，正式分片迁移保留工程待办；禁止把每次科研写入器永久留在workflow。

R10开始：[刘玉《已瘧編》日主及徐氏归属候选](research/TIANWEN-15FF-R10-LIU-YU-YINUEBIAN-DAY-MASTER-ATTRIBUTION-R1.md)，新24词query锚定R9现行checkpoint/manifest。既有清目/集成及候选须查重再分级；无新增正式来源、无算法或历史裁决变更。继续宋元机制研究，区别后世源流叙述、同期原证及具体术式。

## 15. R10合批预检及主CI恢复（2026-11-29）

恢复旧主CI run46244118162已完整success；不再做大范围去重。R10四轮真实全库回执（282文件/1510记录，0/0/1/3命中文件）及逐项身份消歧见[有限准入记录](research/TIANWEN-15FF-R10-BOUNDED-ADMISSION-RECEIPT-R1.md)。九候选固定分片，复用三条已登记馆目/韩译；预检不改六权威输入或正式计数，不新增古代证人或谱系边。下一轮读取真实预检receipt，再裁决原子发布。

## 16. R10正式原子发布与R11机械考据（2026-11-29）

[预检run46247178145](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46247178145) job141296836380成功，七候选哈希固定。触发6e253611a6610acc799767b5f0d82508ada34d15的[发布run46247468277](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46247468277) verify/publish-r10均success，job141297859786报R10_EXACT_PREFLIGHT_BLOBS_MATCH=7、63风险+13上下文通过、R10_PUBLISHED_AND_VERIFIED_HEAD=8d007e19c08ea59fc7e728f1f84bfec729c2f34f。实际远端七文件与预检hash一致，六绑定与tree efdedf53a1418d116a608e31b9e5b58733b7e727一致。bot提交未独立触发Actions；本次退役publish-r10，仅保留只读验证并触发新HEAD校验。R10正式1.1590.0、1519来源/282片、1021检查点、59 OPEN五P0、222/222、819/581、CLOSED。第三次实际原子大对象发布成功；原连接器限制/正式分片迁移仍待办，不再重复探针。

R11先补[玄藪动态对称轴机械研究](research/TIANWEN-15FF-R11-XUANSOU-DYNAMIC-REFLECTION-AXIS-R1.md)，复用14W原图及2015受读，146项条件对照工具侧已复算（5双星同，16仅一星同，125皆异），新独立Python重放待真实CI验收。四个水局歧义条件不补字，不把受传日表当原页已核；不增加来源、图谱或运行时规则。现行查询仍是已消费R10旧checkpoint，返回STALE_CHECKPOINT为预期；此次复用来源无需制造新查询。下轮领取重放结果后查变曜与四化技术区别，或回到宋元日干/月令取用。

## 17. R11复算测试的依赖修复（2026-11-29）

基线 f62004529c6cad33a7c4fe524c3a7cc4fdb62f72，exact [run46248009236](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46248009236) / job141299476717 failure：新增 `test_xuansou_reflection_axis_research_replay` 引用真实 MainStarGenerator，经 ziwei_chart/__init__.py → engine → calendar_foundation/astronomy.py，触发 ModuleNotFoundError: astronomy；63历史风险测试已通过，其余上下文测试未报错。不是已证机械结果错误。根因是本轮把运行时测试加入原先仅标准库的轻量workflow，未同步项目依赖。pyproject.toml已明确 astronomy-engine>=2.1.19,<3及其他运行时依赖，主CI使用项目安装且恢复原配置run46244118162实际success。此次只在既有只读workflow补充 `python -m pip install -e .`，不安装猜测的同名包、不伪造模块、不跳过测试、不修改生产算法；补齐复算脚本、main_stars.py、pyproject.toml触发路径。保持5分钟timeout及contents:read，待exact-HEAD验证安装与14项上下文测试，并观察耗时；若安装耗时影响轻量恢复，后续考虑将运行时复算分离到既有主CI测试组，但不为优化先破坏验收合同。当前不提升R11受读表原字证据、不新增来源或历史裁决。

## 18. R11依賴修復驗收與變曜分層（2026-11-29）

基線 1d3915393dfa6da09c00d1d7d35c996b2843ef02 exact [run46248205138](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46248205138) job141300095267 success，項目依賴安裝成功、63風險+14上下文通過，TIANWEN_XUANSOU_AXIS_REPLAY=PASS_RECEIVED_TEXT_CONDITIONAL_REPLAY，146項/5雙同/16單同/125皆異，水局26–29排除。原CI依賴故障閉合，主CI尚運行。新[六類化曜與十曜循環對照](research/TIANWEN-15FF-R11-XUANSOU-SIX-LABELS-TEN-STEM-YAO-CROSSWALK-R1.md)復用既有14W原頁定位與2015受讀；六欄暫讀，鳳/相未裁決，十干變曜100格循環另行保留。只讀腳本及觸發路徑已補，待exact CI；無正式來源/原字/傳承/運行時變更。保持五P0、59 OPEN、1519源、282片、CLOSED。


## 19. 研究文档路径触发覆盖修复（2026-11-29）

基线 19d68dbfa942ea0aba83fa276c6aa34c5328fc11 / tree b3c81125ac8c11771785b12cb705127cee8b980f，20项Actions中19 success，主CI run46258832941运行，exact-HEAD连续性专项未触发。实际核既有workflow路径过滤：列举若干旧专题、紫微史纲及权威文件，但缺少一般docs/research增量和八字史纲；近期单独研究文档提交因此没有该检查，并非专项测试失败。上轮实际state/graph/ledger fetch_file空内容，当前tree分别为1806521/1243846/4088755字节，六权威哈希未变。本轮不宣称已重新全量解析、不借上轮成功替代exact-HEAD验收。

最小修复：在现有只读verify-research-omission-continuity工作流的push路径过滤增加 `docs/research/**` 与 `docs/TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md`，保留原全部触发条件、权限、命令、依赖、超时、检查及其他CI。无新workflow、无额外语义状态、更不以停用原门禁优化成本。覆盖后研究文件提交可直接触发专项；并非所有仓库非研究提交均自动触发，其他情况继续按R1/R2处理。此变更会增加此前漏触发的每个研究提交的专项运行次数；因此合并同一研究工作单元内的相关证据与史纲，观察真实耗时，不为触发而制造空提交。准确HEAD成功及日志仍待实际核验；若工作流变更权限不足，不绕过授权。

同一原子提交将已实见南阳堂5幅图的同件证据汇入紫微史纲，并按现有R2.1合同发送一次图像/物件身份查询，既有13ZZ源复用，不把同一馆藏多个镜像当作多件古物。未正式准入。专项若成功，将通过真实checkout重新验证权威状态、完整registry、ledger及派生视图，解决本类研究提交缺少快路径前提的问题；连接器直接读取大文件的容量问题并未消失，继续将ledger分片治理与CI路径修复分开。保持1519源、282片、59 OPEN五P0、222/222、819/581、core CLOSED及所有运行时不变。


## 20. 路径修复验收、台账迁移依赖现状（2026-11-29）

精确基线 bd80a5353a940b000fa4781cb3eb4c12765d2874 / tree 47a0204bf3cc4fe539b79ae81a749a516ee16a08，六权威binding 6/6，[run46259186342](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46259186342) job141334698365 success，63风险+15上下文通过，主CI run46259186345仍运行。§19路径修复的专项验证已通过；后续仅研究文档触发是否真实覆盖仍应由下一次exact-HEAD运行观察，不能以本次同时变更workflow的推送单独证明glob已通过独立触发。大文件直接读取障碍未根治，但真实checkout验证和R2恢复前提已恢复，无需反复探测同一空内容。

复用本次实际CI的 TIANWEN_LEDGER_SHARD_PROBE：正式ledger blob 40b95263cb4bf7d7e8d1ed1581eb744c8278ccb7，4088755字节，SHA256 4ce92033952feec28855233af840c6663bfb2777cb21ef26fcb1c4437b95138a；1 header/59 issues/897 history/1021 checkpoints，19片（1/2/9/7），最大262077字节，256KiB预算内，byte_equal/object_equal/canonical_unchanged=true，8故障注入全部拒绝。TIANWEN_LEDGER_CONSUMER_PROBE=PASS_REPRESENTATIVE_READ_ONLY_NOT_MIGRATED，risk_validation PASS、recovery_view_equal true、historical_parent_comparison PASS、canonical_unchanged true。已有实验足够，不重复开发分片工具或重做同测试。

复用同一精确HEAD TIANWEN_LEDGER_DEPENDENCY_INVENTORY（ALL_TRACKED_TEXT_STATIC_LITERAL_REFERENCES）实际JSON并分类：路径或schema433文件（docs证据11、workflow93、scripts299、tests30）；ledger字段445（docs7、scripts299、tests139）；verifier入口81（docs8、workflow66、scripts4、tests3）。三组交集不去重相加；这些是字面引用而非已证执行依赖，不能称422个活跃读取者。实际读取三个代表脚本：risk verifier第35–36行集中read，471–478行git show HEAD^:LEDGER；R2第73–76行按原始bytes计算真实Git blob绑定；probe以外部digest严格重建原字节。已有tests实际在临时片重建对象上调用前者validate/check_forward_only和R2 project，且原权威文件未改。当前无需再制造只读实验。

正式迁移必须分开：A. 活跃中央读取/父提交读取及真实blob绑定；B. 历史检查脚本及隔离回放，保留旧commit语义；C. 工作流路径触发与bootstrap，不能将仓库内生成旧单体文件误作权威；D. 写入者（R8/R9/R10有界prepare/publish及未来事务）；E. 证据引用不作为执行依赖自动替换。下一工作单元优先基于现有全库清单按实际read/write/git show/路径触发角色分类，选中央读取者做向后兼容合同和历史父提交边界测试，再扩大范围；不按299个脚本一次全改、不新建双权威数据库、不删除旧单体、不允许未经外部摘要/原始字节验证的分片输入。实际生产切换须所有活跃消费者和历史门禁在同一原子提交通过并具备回退，当前仍以R1单体为唯一权威。此次只记录实际验收/查询/存储风险和分工，不改变测试或权威数据。保留五P0、59 OPEN、1519来源/282片、core CLOSED。下一步不空转等待CI，按现行研究任务和迁移兼容门槛并行推进。


## 21. 台账中央入口显式shadow兼容合同（2026-11-29）

基线 0709fa203844bd11274fefc4055e359994fa62c4 / tree 8eb432fa75c6d589d75ae8a957e3779b47ba7fc9；exact [run46259521247](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46259521247) success，21项中20通过、主CI run46259521366运行，六权威绑定6/6。复用§20既有19片/8故障/依赖统计，不再次建立分片工具。实施最小中央入口兼容层：在既有ledger-storage-probe-r1.py增加read_shadow_ledger，由当前R1单体取得独立摘要，重建指定临时分片且逐字节相等才返回。不存在、损坏或未授权的shadow无自动回退；单体缺失不能使用shadow代替。无持久分片、无新的权威文件、无CLI开关、无写入者或生产切换。

risk.verify与R2 make_view各增仅关键字内部ledger_shadow_parts参数，缺省路径不变；显式测试才调用兼容读取器，父提交git show及check_forward_only原样保留，R2 blob绑定仍为原始单体字节的Git摘要。将既有read-only测试由纯函数直接投影升级为真实两个入口的单体/shadow结果等价验证；实际父提交可得时同时验证check_parent=True入口相等；保留原8个故障注入，另要求两入口分别拒绝坏片和缺目录（4项），不改变旧风险测试。兼容层需要真实CI验收，未声称当前已通过，也不代表历史分片独立读取或旧单体删除已可行。既有prepare脚本默认参数不变，未修改其隔离回放合同，仍须完整测试核验。

下一步领取精确HEAD回执，确认两入口和历史父提交通过后，对已知299脚本/93工作流/30测试的字面路径命中按实际读取、写入、历史快照、触发及仅引用分类，优先活跃门禁，不能用全局替换；独立历史版本读取及单一权威迁移合同仍未完成。阶段内继续正常历史考据，不为存储实验反复制造提交。权威状态、五P0、59 OPEN、1519源/282片、222/222、819/581、core CLOSED均未改变。


## 22. 中央入口shadow实际验收及G893活跃消费者（2026-11-29）

基线 610796687571bce965299bb27912c1cba1496044 / tree e7ed1cc5366cda334b31760e81a70205598b3026；exact [run46259897352](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46259897352) job141336953807 success，63风险+15上下文通过，20/21 Actions成功，主CI run46259897319运行，六权威绑定6/6。实际日志 TIANWEN_LEDGER_CONSUMER_PROBE=PASS_CENTRAL_ENTRYPOINT_SHADOW_NOT_MIGRATED，2中央入口、4入口故障拦截、父提交比较PASS、恢复视图相等、原文件未变；19片、8原故障注入亦仍通过。434路径或schema字面匹配非实际依赖数。

本轮实际读取三个有界历史prepare脚本（R8/R9/R10，各固定历史ledger blob、check_forward_only及compact replacement），属于历史事务重放/写入准备层，保留原始快照和默认读写合同，不做全局替换。另实际读取12XW G893 live verifier：read_inputs直接读取当前ledger、state及5件既有研究证据，verify校验历史variant ledger hash、当前OPEN风险、已定位六目标、三字段原字及零跨版裁决、状态同步。将其作为第三个明确读取消费者，增加内部显式shadow参数，复用§21原单体摘要校验器；默认read_inputs、verify、main与实际规则不变。既有context测试中加入该真实入口单体/分片数据和完整verify结果等价、零裁决约束、缺目录/损坏片拒绝两项；待真实CI验收，不宣称第三入口已通过。未写正式分片、未改变父提交路径或权威输入。下一步按实际执行与历史快照分类扩展消费者，但不重复已验证的中央实验。历史研究恢复见续道藏刻数专题新增节，保持五P0、59 OPEN、1519来源/282片、222/222、819/581、core CLOSED。


## 23. G893第三读取入口真实验收（2026-11-29）

基线 9e180b94ed5030ab5683bb977d049be9c4477147 / tree f3a391979fc37730c24ec50ffda665a1cf59cb3f，六权威绑定6/6，无目标分支开放PR。精确[连续性run46260452624](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46260452624) job141338669448成功，63风险及15上下文测试通过；21项Actions中20成功、主CI run46260452568仍运行。日志 TIANWEN_LEDGER_G893_CONSUMER_PROBE=PASS_READ_ONLY_NOT_MIGRATED：第三入口单体/显式shadow输出相等，缺目录及坏片两项拒绝，单体不变；original_day_pages=6、fully_collated_original_fields=3、missing_full_original_fields=3、cross_edition_numeric_decisions=0。两中央入口、父提交比较及4入口故障仍通过；当前ledger blob 40b95263cb4bf7d7e8d1ed1581eb744c8278ccb7，4088755字节，19片，59 issue/897 history/1021 checkpoint，字节和对象完全相等，8原故障全拒绝。此为三个消费者的只读兼容回执，不是独立历史分片读取或正式迁移。保持下一步为实际活跃读写者分类及历史读取合同；不重复运行已完成探针。未改六权威对象、未关闭历史风险，state1.1590.0、1519/282、222/222、819/581、59 OPEN五P0、core CLOSED。


## 24. 五项活跃原页验证器的读者边界（2026-11-29）

基线 d1beeca9f112b5ad4512e61783e6ee3ce7e64bc3，exact continuity run46260908111 success，20/21 Actions成功，主CI仍运行。实际读取 scripts/verify-tianwen-13gx-null-identity-erratum.py、13gy-header-numeric-overlap.py、13gz-native-segmentation.py、13ha-seasonal-day14-row-keys.py、13hb-photo4-day14-direct-glyph.py（均带同一前缀scripts/verify-tianwen-及.py）。各有精确HEAD成功workflow，run分别46260908347、46260908143、46260908190、46260908277、46260908236。五脚本没有直接LEDGER/RESEARCH-OMISSION路径字面、git show或本地项目模块导入；均通过证据JSON指明的file路径读原始快照/registry等并校验哈希，13GZ可写指定输出目录的派生tiles JSON，13HB另读本地影像并有明确获取路径。这是实际代码分类而不是全库依赖图：证据JSON的动态file路径仍须跟随实际输入核定，不能据零直接字面匹配宣布完全无间接依赖。暂不改这些现行原页验证器、不扩张shadow读取入口；优先真正直接读取权威ledger的活跃消费者，保留历史快照绑定及旧门禁。未实施生产迁移，无权威状态改变。


## 25. R11命例风险原子登记及一次性执行退役（2026-11-29）

实际发布run46265474827/job141354500068成功，四候选hash全同，远端 679a9b1627beddb5171a2ffc797e399be35a1553，state 1.1591.0，60 OPEN五P0；旧59项及1021 checkpoint完整保持。正式事项 TW-OPEN-0060 为明刊征太岁命例原字和机械一致性，非算法缺陷。详见[专题§8](research/TIANWEN-15FF-R11-YUANHAI-MONTH-COMMAND-PATTERN-CONSTRAINTS-R1.md)。恢复1a5ea2730ea803fca3a679142ff6f8ef065edd27的只读连续性workflow，退役一次性publish及preflight触发；prepare脚本保留用于历史回放而非活跃入口。未改变权威对象、P0、registry、graph、matrix及排盘输出。bot发布已通过本地候选门禁，独立新HEAD CI待验；正常Git checkout有限事务可行，连接器大对象写入和单体增长仍待治理。后续不针对已完成的同一风险重复构造发布器；通用受限事务和ledger兼容迁移须按实际读写消费者、父提交历史门禁与全回归实施。


## 26. R11明刊命例证据修订已发布，临时写入退役（2026-11-29）

实际远端 adee61bb768e373a5e8a00f4eaf140b6b216ce2e / tree 862ae76cbdc9402282582c14cb42203da1486921，父1bed4dce4db226ba8cc3e20be8f21cfcbb0cfd84。预检[run46268686491](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46268686491) job141364414888成功；限定发布[run46268841691](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46268841691) verify job141364899994及publish job141365077566均成功，逐步确认候选三blob完全匹配、既有全历史门禁通过、无force推送并核远端HEAD。实际树中state 03aab7097bebf63858f0067b5bef1af918cfefb8、ledger e9a7437c8d51961ed76f127c88a994e6791333c4、view b5656e7335b1ff3e542ecfdb98c2fe1f94911397，与预检完全一致；六权威绑定6/6。实际读取新ledger TW-OPEN-0060仍P1 OPEN，原登记事件和旧证据字段值保留，新增SCOPE_REVISION及专题§9–10固定blob，明刊有限原影、80单字条件穷举及未解木局均已同步，不冒称影像hash级登记。state1.1592.0，checkpoint TW-CHECKPOINT-15FF-R11-MING-CASE-EVIDENCE-REVISION-20261129，60 OPEN五P0，1519/282、222/222、819/581、core CLOSED。bot写入提交无独立push Actions可见，依据实际本地候选门禁及远端哈希核验，不冒称该HEAD单独CI通过。

本次恢复46be22e1bdcec08788698ddc50c3e76bc2f74a6f的原只读workflow blob 220a7636d6bb88ba4af9047567b8583d2e92b305，移除临时发布器及固定预检触发，历史prepare保留但不作为活跃入口；退役提交将产生正常独立CI。已修复TW-OPEN-0060证据不同步这一工程事项，不等于关闭该历史研究风险或完成大型ledger迁移。既有请求1d5c8f89f2b9c6a835732019d03199e058dd197a在新checkpoint按设计STALE_CHECKPOINT，不是失败，不重复旧请求。后续优先采用一次合批证据修订和可审查的通用受限事务，停止重复为该已同步事项搭建临时发布器；正式分片迁移仍需实际消费者、历史父提交及全回归合同，不改生产算法，不终验。


### 15FF-R11《玉照》有限准入已发布及一次性权限退役（2026-12-01）

实际发布基线 `7eba8a2cbc23207b2856d2c8268c9c2cc9731b63`，tree `94e360e11a438885297775c079f12b2a1c04139e`，父 `b59c00274ba3ad27a22ac55d95f67e0f8907cda7`。只读预检run46280815284/job141402326952成功，发布run[46472378300](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46472378300)/job142037720797成功，日志明确五个预检blob一致、63+15专项测试OK、无force推送并核远端HEAD。通过API逐项比对实际发布commit的五个文件SHA，5/5一致；六权威binding与真实docs树6/6，state 1.1593.0、1519→1523来源（647+876）、282→283分片，Matrix222/222、graph819/581、60 OPEN五P0、core CLOSED，无古本独立票/谱系边/算法变更。具体回执见[有限准入](research/TIANWEN-15FF-R11-YUZHAO-BOUNDED-ADMISSION-RECEIPT-R1.md)；原全库检索283文件1519记录，24词、4匹配文件，旧请求在新checkpoint下STALE_CHECKPOINT属于预期，不是当前全库结果。由Actions自身令牌产生的发布HEAD未触发新CI（实际查询0 runs）；已执行发布job本地历史门禁，不把0 runs当作精确HEAD CI通过。

本次同一原子提交删除已消费的 `.github/workflows/preflight-tianwen-r11-yuzhao-admission.yml`，保留只读prepare脚本、原始查询、预检与发布历史提交供审计，不保留可执行临时写权限；仅改本协议及删除该workflow，不改六权威对象和正式回执。退役后以新HEAD实际continuity CI及binding重核，下一工作单元按已积累宋元明证据合批去重，优先补有明确新物件、可定位原页的候选，不重复研究已入库《玉照》四条。五P0、TW-OPEN-0059/0060、原叶及作者/年代未决仍保留；大型ledger分片正式迁移尚未执行，继续采用已验证的范围锁定原子事务，不终验。

## 27. WORK 恢复路径实测（2026-12-01）

本次基线 `f51e5fc162677c3455873ecacc1b29801d74347c`，tree `f616db7659edab1545d62f3c3b42277b1aeb0e3b`。[精确连续性检查](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46472885107)成功。只列 PR 事件的连接器返回空列表，按精确 SHA 的 Actions 查询实际找到 21 项。普通 Contents 对 1,808,173 字节的 current-state 返回空正文；完整 Git 拉取在工作盘遇到空间不足。随后在可写临时目录以 depth 2 和 blob:none 取得 HEAD/tree（首包 293.48 KiB），按需要检出并读取六份权威输入，共 8,996,265 字节。相同 SHA 由 Git 和连接器交叉确认。本机无 GitHub 推送凭据，日常工作可复用此 Git 读取路径，小体积变更可经已授权的连接器原子发布。

新的只读 `recover` 命令从六文件重算 4,103 字节的视图，与基线已存视图逐字节相等，6/6 blob 匹配，60 项 OPEN 中的 5 项 P0 全部保留。专项测试以无效正文模拟陈旧视图，证明恢复输出仍来自权威文件，原视图未写入。启动只读取文首至固定边界，原约 49 KB 的专题合同和回执完整可追溯。上述字节对照衡量单次取数和呈现成本，长期对话效果仍按同口径续接记录复核。此次没有改动权威研究状态或 CI 门禁，下一研究任务仍是 R11 宋元引文和独立明刊原叶的候选合批去重。

## 28. 按 Git 对象制定续接读取清单（2026-12-01）

WORK 可在已取得分支最新 HEAD 的仓库运行 `python scripts/project-context-r2.py startup --head <完整SHA>`。它只从该提交的 Git 对象读取小视图并比对六项权威绑定，输出 HEAD/tree、完整 P0、当前检查点及须读取的规章和证据路径。结果先保存在工具层，例行反馈只投影当前变化、焦点和仍需处理的事项，完整 P0 可分批读。比较另一个 HEAD 时加 `--previous-head <本会话已读的完整SHA>`。对前序提交中当前仍可调取所需正文的文件，逐项传入 `--retained-path <路径>`。执行 `read_paths`，只复用 `reusable_paths`。单独的 `unchanged_paths` 只记录 Git blob 相同。仅保留摘要、前序 tree 无法读取或未提供可复用路径时，相应路径进入待读。命令不依赖工作树清洁度，不写入文件，也不证明当前远端或 Actions 已被核验。

Chat 在工具层按同一规则，取精确 tree 中 blob 相同且正文当前可调取的交集，其余路径读取必要原文。未列入清单的文件须依近期变更及当前任务判断，外部引文保留在视图内，按实际需要打开。没有当前 HEAD 的精确门禁、视图缺失或不一致时，运行 `python scripts/project-context-r2.py recover --head <完整SHA>` 或按 R1 工具层读取六权威 blob。若得到 `BLOB_UNAVAILABLE`，按回报的路径和 blob SHA 定点补取同一对象后重试。若得到 `SNAPSHOT_PATH_MISSING`，核对远端精确提交的树并查明文件为何缺失。未补齐时不得从其他提交代用，也不得把不完整结果当作快照。预算超限仍走分批恢复，完整 P0 优先。

在真实基线 `95d564a2e4b6417b61f344e72cf8cb8e9ad1af49` 对照上一提交，冷启动列出 11 个规章/证据路径。同会话比较准确识别 R1、R2 两处变化和 9 个内容相同的路径，完整保留 5 项 P0。自动测试覆盖脏工作树、缺失上一提交、变动证据和陈旧视图。两条本地路线均保留独立的精确 HEAD CI 要求。


### R11《珞琭子赋注》限域准入与临时发布退役（2026-12-01）

已由[实际发布run46491579847](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46491579847) job142105546805成功发布 `5d85a03115caac78e6846f60618646e247b0e576` / tree ba645b401d95ef0475d753daf601ab09c3259b07；预检run46491343384/job142104454020成功，五候选文件blob完全匹配，远端ref实际核实，R2六权威绑定6/6，state1.1594.0、1526来源/284片（根647+扩展879）、60 OPEN五P0、222/222、819/581、core CLOSED。实际发布日志63风险+18上下文测试及现有历史/产品门禁通过；消费后的旧查询按设计STALE_CHECKPOINT，不是零命中或故障。两清刊馆目、1939印本限定传文共三条，均非古代原字裁决及独立传承证人；详见[三注家专题](research/TIANWEN-15FF-R11-LUOLUZI-THREE-COMMENTATORS-IMPLICIT-HE-AND-LU-R1.md)及[来源分片](research/TIANWEN-15FF-R11-LUOLUZI-EDITION-SOURCE-SHARD-R1.json)。

本次删除已消费临时workflow `.github/workflows/preflight-tianwen-r11-luoluzi-admission.yml`，保留只读prepare脚本、既有query及原始Git历史。该变更不涉及六权威对象，独立新HEAD连续性验收另取实际结果。不得重新执行消费后的发布器。保留原叶、喬山堂己丑条件、0059/0060及五P0。下一工作单元转宋元实际术式或可用独立明刊原页，不继续单书重复查证；已登记南阳堂1078787及替身复用旧ID，不把不同镜像当新古本。工程改进候选：将重复的准入准备逻辑抽取为无远端写权限、固定输入及严格输出集合的可测通用组件，仍需先证明与R8/R9/R10/R11历史回放等价，不开放任意写入、脚本、URL或路径；当前尚未实现通用发布器，不宣称单体台账迁移完成。第一阶段不终验。


### R11洪迈三条限域准入、通用准备器复用及临时权限退役（2026-12-01）

实际[发布run46495435131](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46495435131) preflight job142118946335、publish job142119337025均成功。正式HEAD `79d053141faf0ea666a2b9b96860da00e868db9a` / tree `0a976377a1bed06bdc046aac777db053a410a434`，父 `2a08a9f4b1622ada153b4e2c97225b494b508a75`；逐项比对预检与正式树五blob完全一致，六权威binding 6/6，state1.1595.0，1529来源/285片（647+882），60 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。实际日志63风险+18 R2测试通过、发布无force且远端HEAD一致；bot产生的正式HEAD独立Actions查询0条，依据发布job本地全套适用门禁，不冒称该HEAD独立CI成功。旧查询因checkpoint变化STALE_CHECKPOINT属设计预期。两件1212目录和334影印50–51限域证据已正式登记，均非宋原字裁决或独立传承票；保留目标原叶、0059/0060及五P0，详见[洪迈专题](research/TIANWEN-15CL-HONGMAI-SONG-ZIWEI-SANMING-RECEPTION-R1.md)。

本次删除已消费的临时workflow，并在既有cases配置中为hongmai保存实际五blob预期值，使已消费案例仅可走historical-root只读回放分支；新配置的历史回放尚需实际执行，不能将珞琭子已通过的等价测试冒称洪迈新配置已跑。保留原始预检与发布Git历史、只读prepare脚本，不再增加同类一次性写权限。此次仅治理文件/配置及临时workflow，不改六权威文件。R11通用准备器已实证两案（珞琭子历史等价、洪迈实际准入），其他R8–R10未证明等价，不扩大为任意通用发布器；大型ledger迁移仍未完成。下一步按既有NEXT开展可复核宋元术式与独立早期紫微文献，先复用13ZX及15FF-R的已考《文献通考》卷220（林开五命、紫堂诀、曹东野等），不得把再次取得电子受读视为新的历史证人。第一阶段不终验。


### R11宋代四柱命例五条限域准入与权限退役（2026-12-01）

[只读预检46575400503](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46575400503) job142396501412成功，[实际发布46576065804](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46576065804) 四job均成功，publish job142399007200。正式HEAD `e0ec41fc920f5a5147f82eea0712aec59989ebed` / tree ad1b0f20f5a262eda5d73ae27dd8be2b68efe99a，父8e87c0e8034ad84558b173c0bce9c821e7d38d0a。实际正式树五blob与预检完全一致，六权威binding 6/6，state1.1596.0、1534来源/286片（647+887），60 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。实际日志63风险+18 R2专项和发布job既有产品/历史门禁通过，非force推送、远端HEAD一致。正式bot HEAD独立Actions查询0条，不冒称该HEAD独立CI成功；旧query为预期STALE_CHECKPOINT。详见[专题](research/TIANWEN-15FF-R11-SONG-NENGGAIZHAI-FOUR-PILLAR-REPLAY-R1.md)及[来源分片](research/TIANWEN-15FF-R11-SONG-FOUR-PILLAR-SOURCE-SHARD-R1.json)。三限定传文、两明刊馆目不作宋原字、独立古本、命例真实性、直接传承或命理预测效力证明。

本次从既有回放workflow移除已消费的publish-songcases写权限job及pending-songcases-preflight临时job；保存songcases五expected_blobs并追加同一只读历史回放matrix（固定0fae618182d5c8fac3a8ad06173b01f03a33a4b5），不再引入重复工作流。仅改治理及配置，六权威对象不变。新三案例独立回放及精确HEAD CI待实际验证。通用准备器第三案实证发布，仍未覆盖R8–R10历史等价及大型ledger分片迁移，不开放通用任意写入。保留吴曾目标原叶、蔡氏1586原叶、洪迈1212原叶、珞琭子两清刊原叶、喬山堂己丑、0012/0059/0060及五P0。下一步直接转宋元实际术式与早期紫微独立文献，停止重复本组已准入物件、书目和起干复算；第一阶段不终验。


### R11东轩／南圃五项限域准入与权限退役（2026-12-01）

[只读预检46584147157](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46584147157) job142425779276 success；[实际发布46584397895](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46584397895) 三历史回放、本批预检及publish job142426937114全部成功。实际正式HEAD `57b8ac157d38c6bbcf3d16657f23237a1486c8e6` / tree `ee9513207347db8240e3d0c908b0c3651280af17`，父96a2d99f82a9038110360c425c0d8c0fdf4dc253；API核实五个正式blob与预检完全一致，六权威binding 6/6。日志R11_DONGXUANNAMPO_EXACT_PREFLIGHT_BLOBS_MATCH=5、63风险及18 R2专项通过、原产品/历史适用门禁通过、非force推送、远端HEAD一致。正式state1.1597.0、1539来源/287片（647根+892扩展）、60 OPEN五P0、222/222、819/581、CLOSED。bot正式HEAD独立Actions查询0条，不冒称独立CI成功；旧query在新checkpoint按设计STALE_CHECKPOINT。详[五项准入专题](research/TIANWEN-15FF-R11-DONGXUAN-NAMPO-BOUNDED-ADMISSION-R1.md)、[来源分片](research/TIANWEN-15FF-R11-DONGXUAN-NAMPO-SOURCE-SHARD-R1.json)。两件限定原叶预览、一份现代日记排印、两项书目/版本描述，均不授权古代原字终裁、独立传承、确切命理算法或效验。

本次删除已消费的publish-dongxuannampo写权限job和pending-dongxuannampo-preflight临时job及两临时路径触发，保存该案五expected_blobs，加入同一只读历史回放matrix（固定6166a21246d0a6f4e4e8a7a347747695ebb0749a）。保留原预检/发布Git历史与准备器；不重放已消费发布器，不扩大任意路径权限。只变治理/配置三文件，六权威输入未变；第四案只读历史回放及退役HEAD精确CI尚需实际验收。R11通用准备器第四案实际发布成功；R8–R10历史等价及大型ledger正式迁移仍未完成。保留CBM1252争议字、CBM0565刊年、南圃1831目标原叶、乙亥字十二变曜、吴曾及蔡氏原叶、洪迈1212、珞琭子清刊、0012/0059/0060及五P0。下一步继续早期紫微实际术式及宋元源流，不重复已正式登记物件和字面查询；不终验。


### 12XB 专题触发范围试点（2026-12-04）

基线 `f58e310f223d459bb0f154ecc675f302b743e062` / tree `2069790d588dd64a863466f9535f529620919371`，精确HEAD 284项push Actions（前一已完成20项，额外264项中104历史批次、90天问专题、54野获编、13闭合、3其他）。[连续性run47273758027](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47273758027)实际成功，19片逻辑ledger 4278505字节、63风险测试+21 R2测试（1 skip），父提交与registry PASS。12XB 专项[run47273750554](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47273750554)成功。此前全绿HEAD 2602d5a03d0cab6aa183e4a6787c07bc9dc57124 的主CI [run47271188978](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47271188978) job144833922680 实际日志明确 SourceSnapshotGrowth 六项逐一ok、6299全量测试（641.391秒，4 skip），主CI另直接执行项目连续性和来源扩展完整性验证。12XB六项测试仍保留，无新增/删除测试；现行主CI push/PR无路径过滤、无条件Full unittest，连续性workflow保留权威状态路径。不得把其他含独立内嵌断言、原页探针或不同执行环境的旧专题直接视为同类。

最小候选仅删除12XB独立workflow的通用state单路径触发，保留专题证据/脚本/测试/自身修改触发、workflow_dispatch、全部job命令、只读权限及历史Git对象；主CI、连续性、权威state、registry、ledger、Matrix、graph和算法均不改。候选静态差分通过（唯一触发删除、jobs段字节相等、主CI三项覆盖命令存在）；原基线主CI仍执行时先保存候选，不宣称发布或性能验收。正式更新前核实原HEAD主CI成功及远端未移动；发布后验证新HEAD主CI、连续性与12XB自身触发均成功，之后用真实通用state更新观测12XB不再单独触发且主CI六项仍执行。任一覆盖或回归异常则前向恢复原触发；不批量修改其余263项。若试点收益不足，停止扩大治理，回归R11独立早期紫微及宋元日主研究。state1.1630.0，1650来源/320片、60 OPEN五P0、222/222、819/581、core CLOSED，未作历史终验。

### 12XB真实后续回执及12XA/XC/XD有限扩展（2026-12-04）

精确基线 `7d5ad42cfac63cd7589d415574f82a0c53115895` / tree `b01ece465af651d8397a929e93faba85c6c60403`，三页283个独立run全部success；[主CI 47287333943](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47287333943) / job144887076168实际日志6299全量测试通过（834.266s，4 skip），12XB SourceSnapshotGrowth六项均ok且12XB专项未触发，实证此前试点在真实状态变更时保持主CI覆盖。[连续性47287328304](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47287328304) / job144887057383，SHARDED逻辑blob `51acfcbe9923e3ba939493adf039df62691ee2c5` 4300765字节，63+21测试及前向父检查、registry、8871字节view成功；60 OPEN五P0、1656来源322分片、222/222、819/581、core CLOSED保持。

12XA、12XC、12XD三项独立workflow实际只读、Python3.12；其无参数CLI分别执行同一verify()，主CI全量测试实际对应ImageButtonBoundaries 12、TokyoReproDossier 12、OfficialFormAndIntake 17项ok（含直接m.verify()的真实当前ledger测试），两项通用continuity/registry脚本由主CI直接执行。12XA带artifact选项、12XD带receipt选项并未被原专项调用，不声称额外模式已由本次等价验证；保留专项、所有job、全部现有专题/脚本/测试/自身触发及workflow_dispatch。三项只移除通用state触发（补注释），不动其他工作流或测试、权威对象、算法或证据。旧带内嵌断言和statuses:write的12HR/12IC、无路径限定的13GA以及额外独立脚本未证明完整等价的工作流不纳入。rulesets接口为空，branch protection接口403，不能宣称已查明所有分支保护设置；不修改保护或必需检查配置。本次发布后需实际验证三项修改自身触发成功、主CI及适用门禁成功；下一次真实state更新再核专项不触发与41项主CI测试仍运行，才算扩展收益实证。发现异常前向恢复触发，不停用任何workflow。当前只改触发与治理记录，不动史料语义状态；首阶段不终验。


## R2.2｜待办长字段预防性容量治理（2026-12-04）

基线HEAD `554d674b935c702b24bbccee0ef1be342e4354fc` / tree `31d316c4e77180c71c40eae4e703a3bcd667ce74`，连续性47331954322/job145037562447实际成功：view10163/12000 UTF-8字节、ledger4394036字节、62旧事项、63风险测试、21 R2测试含1跳过、1686/328、Matrix222/222、graph819/581、五P0。280项工作流分页实查279成功、主CI运行。恢复视图中next_deliverable字符串JSON长度2288码点且持续追加；并非平台实际上下文剩余容量。此次仅改project-context-r2.py、对应回归测试及本协议；不改六权威文件、现存view或历史版本、规则、史料及风险。新版本门槛1.1639.0，早于门槛的project等价输出不变；800码点预算含首320末480，分隔标记及元数据明确非完整文本。全量待办仍由原state及历史checkpoint承载，无新数据库，无任务删除。测试覆盖版本界限、短字段、长Unicode字段、完整摘要、原对象不变、P0和计数不变及预算失败保留；本次为预防性实现与待验收回归，不宣称已真实降低当前view大小。下次真实准入必须用权威完整next字段追加，不准把预览当配置next；首个新版本经预检实际复算后才正式启用。若门禁失败前向修复，不跳过原测试。下一阶段继续独立宋元术式及早期紫微史料。


### R2.2 首次验收故障与前向修复（2026-12-04）
精确HEAD d0dfc61f485ad245ce779bd9d41135f9acb0730e / tree d3357e9b161180c8e172edd3870d2974e9d44da6，连续性run47333766049/job145043780370实际失败：63风险测试PASS；23 R2 tests中21通过、1既有跳过、1 ERROR，test_future_view_bounds_next_without_mutating_authorities_or_p0 在project的root registry binding处被拒。独立next_projection版本边界测试PASS。原因：测试把全部未改JSON重新序列化构造假定blob，违反真实根registry字节绑定；不是放宽生产校验的理由。仅修复测试：保留未变root/manifest/matrix/graph原始字节绑定，仅为state/ledger两个实际修改的测试对象重新计算blob，并新增错误root绑定必拒断言。未改生产投影代码、现行view、六权威、风险、容量门禁。新HEAD需独立CI；首次真实1.1639.0准入仍待，当前不可宣称R2.2已终验。此前陆文圭正式发布主CI在该轮查询仍运行，不冒称全验。


### 查重请求的提交前绑定校验（2026-12-09）

连接器写入 query 时，直接从固定HEAD的 manifest 实际blob SHA和 recovery view 的对应 binding 取值并核对（不手抄SHA）；用程序构造JSON并再次解析待写正文，验证 SHA 为40位小写十六进制、checkpoint 与 view 一致、字段集合、query_id 长度、terms 唯一且1–24项、每项长度、limit 1–20、8192字节预算，再复查分支并提交。CI仍执行原 validate_request/全库扫描，不以本地预检代替。此条源于 f72c9d68 的真实漏字故障；不增设独立状态库，不改研究门禁。


## 2026-12-11｜长轮次执行复现实验与跨项目推广（用户要求）

用户观察《大六壬》上一轮超过30分钟；远端相邻提交066dab3→8d0c615间隔39分25秒，后段工具墙钟记录847139ms（14分07秒）。前段未完整采时，平台调度、预算、终止机制不可见；这不是单轮纯思考时长证明，也不证明已突破平台限制。只推广已知可执行的工作组织方式，不宣称原因已确定。

- 在各项目下一合法工作边界，先采真实UTC t0，再恢复精确HEAD、范围、质量门禁及独立任务队列。按依赖顺序完成一组实质成果，及时留下可恢复的证据和NEXT；在当前轮仍可有效推进时，从已核准的队列继续下一组，发现有实质影响的缺陷优先纠错及验证；不以单元数或一个提交完成为主动结束条件，也不以凑够30分钟为目标。互不冲突的取数并行、独立验证、阶段性保存、适量上下文输出；禁止人为延时、无效轮询、扩大授权范围、绕过门禁或后台承诺。
- 记录首工具t0、恢复结束、实质检查点、研究封存及远端读回时间；注明缺测、跨环境时钟限制、网络/等待/重试，用户端观察与提交间隔单列，不能冒充纯推理时间。记录真实独立单元、验收/待验收/受阻、证据和返工。近期至少3个同类批次比较，只有质量稳定且有效产出改善才采用扩量；对比时不把各项目单位或复杂度强行等同。若无法延长、遇限制或材料不足，保存成果、如实汇报原因置信度；未知仍记未知。不保证每轮30分钟。
- 保持各仓库、研究/工程边界和既有质量、隐私、来源、零付费及验收门禁；不修改实质NEXT，不计政策文字为研究或功能成果。此次是可回退的复现实验，不是已验证的运行时长解决方案。


## 2026-12-14 专项A/B｜历史焦点消费者与有界取数首轮回执

- 基线HEAD `62050d81a76ee4cbda51b73945697ea76c257f21`，tree `447f1709f366e753c99264b8d7d4ad7274cd6de5`，state 1.1708.0。14/14 exact-HEAD Actions成功；continuity run 49254265602/job 151531814680，真实SHARDED bootstrap PASS，逻辑ledger a4165ef905127ce01b1907bda149692e47aa2af1（5537433 bytes，24片），registry 1992/393 PASS，63风险及26上下文测试通过。五个非ledger binding与tree一致；storage/manifest及逻辑ledger与view一致；全部五P0读回。权威state及其研究NEXT不动。
- 问题与旧基线：实际工具层首次将完整巨型状态和commit响应混入输出，发生截断（工具警告约492833 token原输出，非平台实际上下文余量）。精确state 1847127 Unicode码点；historical_audit.current_focus 3404项，其紧凑JSON 1603656码点（约86.8%，序列化口径不同，不是精确文件字节占比）；最新焦点440码点，完整NEXT 2826码点。现有view 5090码点。不能以文件体积直接推断平台故障因果。
- 消费者初审：project-context-r2.py project() 用len(current_focus)及最后一项；verify-research-omission-risk-ledger-r1.py 304–305行校验数量与最新family；verify-project-continuity-state-r1.py 6347行起拼接全部历史并断言早期证据marker（Batch 12DU等）。因此拒绝只留最后一项、按前缀或分隔符删旧项。沿用既有CI静态依赖清单，增加focus/history精确字面grep组及全state形态指标；它只盘点，不能证明动态消费者无遗漏。迁移暂不实施，待逐一审计读/写、CI和历史回放，选择可逆兼容方案。
- 最小纠偏/真实对照：工具层在同一HEAD用对象投影序列化硬限幅，焦点投影486码点，完整NEXT独立输出2837码点；实测拒绝全state、整个focus数组、3000个汉字加包装和未知字符串；view最新焦点等于state最后项。继续保留原义务，拒绝截断替代完整NEXT。采用该操作门；新CI库存报告待验收，未声称状态迁移完成或3次新CHAT稳定验收通过。
- 专项B闭环：本次发现实际误回显→测量同一基线→执行最小限幅并以反例验证→接受操作层防护、拒绝历史裁剪→把方法及库存试验保存于现有协议/测试。其他项目可独立复用白名单序列化和硬预算；不复用本仓3404项数组或六binding语义。回退时只前向撤回本新增操作条款/库存试验，禁止重置远端或改历史state、ledger、P0和核心。后续复验新HEAD CI并读完整静态库存，按需审计生产写入/动态引用；另记录至少3个可比真实新对话结果。研究与功能仍暂停，全部实质NEXT保留，治理成果不充作研究单元。


## 2026-12-14 专项A/B｜首次工具输出复发与入口前置纠偏

- 当前新启动样本：HEAD `8f2186783c5bced2c55fcbacdb8fe5022bbbdc0c`，tree `3ef7be5b09acd48004a9981a7f8ce920e04088e7`。首次工具批次错误并行读R1和巨型state并原样输出，宿主警告原输出485703 tokens、截断；非平台剩余上下文指标。随后静态库存输出完整路径又复发。故不能计为稳定新对话通过；用户实际触限原因未单独确认。已知失败是读取顺序和输出执行，不是文件字节数等同上下文。
- 同一基线纠偏：先只读分支SHA/tree、固定R1，再取R2及必要证据；工具层白名单对象先序列化、超3000码点拒绝并分字段分页。禁止输出原始包装及完整路径库存；库存按计数、分类、必要路径定向分页。新入口把英文FIRST TOOL约束置于生效段之前，测试拒绝移除该门，4096字节上限及原档摘要门不变。此为可回退操作层措施，不是宿主强制限流，也不能保证模型始终遵守。
- 本轮精确HEAD实际14/14 push Actions成功；continuity run 49259585998/job 151549883904日志含SHARDED bootstrap PASS、逻辑ledger a4165ef905127ce01b1907bda149692e47aa2af1/5537433 bytes、registry 1992/393 PASS、63风险测试及26 R2测试（1既有跳过），entry 2测试通过；五非ledger绑定及storage/manifest、24分片路径和字节数一致，无双权威。完整NEXT已取2826码点，五P0保留；未在本轮独立计算NEXT摘要，不冒称快路径全部手续终验。静态库存565路径（26 docs/data），仍需动态写入/读取审计。PR #382 的旧基线焦点历史只读试点仅clean-training-system的push/PR成功，未合入、未迁移，不能替代精确主分支continuity验收。
- 专项B：复发→同基线测量→前置限幅并加回归拒绝测试→新HEAD CI待验收；拒绝删除3404项历史或将静态引用等同完整消费者清单。其他项目可采用先分支摘要、后入口、再定向解析的顺序，不强制共享天问实现。回退只前向撤回本次入口/测试与操作增量，不动权威状态、原档、NEXT、P0、生产CLOSED。至少三个可比真实新对话无超额输出并完成同等门禁才认定稳定；本样本失败，不重置既有证据。研究与功能继续暂停。


## 2026-12-14 专项A/B｜只读历史焦点分页试点修订

- 原候选PR #382（d71552e）基于旧HEAD，直接使用其测试文件会丢失主分支静态库存新增断言；其16,000字节预算也不等于常规3000码点硬门。基于当前 098e26a4bb886daae877a3ef181b93548400d86a 精确树移植独立新增命令和测试，不替换现有测试、不删除历史。此次发布目标为既有草稿PR分支（原HEAD clean-training-system尚未全部通过，主分支保持）。
- `python scripts/project-context-r2.py focus-history --head <完整SHA> [--term <literal> --start <index> --limit 1..10 | --entry <index> --offset <codepoint>]` 从精确Git blob读取完整焦点，仅返回有界预览/完整条目的分页，带state blob、历史摘要、条目摘要、游标及总数；每页JSON连换行≤3000码点，并保留原字节预算。JSON转义导致超额时自动缩页，游标基于实际返回长度，拒绝无进展。搜索是区分大小写的字面匹配，不是全库语义查重，不替代完整NEXT/P0/六绑定和continuity。仅本地Git对象可用时运行，Chat无checkout仍执行前置白名单取数。
- 新增隔离Git固定快照及真实仓库HEAD绑定测试，含工作树污染、多页重建、零命中、错误参数、控制字符转义及游标完整性；待精确候选CI实测。保留全部既有库存、风险、权威状态、历史回放及生产门禁。反例修正仅优化读路径；不宣称缩减了仓库历史、平台实际容量或稳定性已终验。回退可前向撤销新增命令、测试及该回执，旧读路径不变；其他项目可独立借鉴有界JSON游标，不共享本仓历史结构。


## 2026-12-14 专项A/B｜正式集成只读焦点分页

- 主基线 098e26a4bb886daae877a3ef181b93548400d86a 14/14 Actions成功，含 clean-training-system run 49265392443/job 151569689158 Full unittest success；候选 d125e988b67a87b180fdb6e2137e8ded32dcffcb 2/2 Actions成功，含 clean-training-system run 49266199753/job 151572475641 Full unittest success 与continuity run 49266199677/job 151572475153。候选连续性日志entry 2、risk 63、R2 28 tests（27通过1既有跳过），新增两个分页测试均通过；逻辑ledger a4165ef905127ce01b1907bda149692e47aa2af1 / 5537433 bytes，registry1992/393。完整NEXT 2826码点/7486字节，独立复算SHA256与view一致（PR#382回执7695883126）。
- 同一state真实3404条工具层独立分页模拟：索引341页最大2714码点，条目重建4168页最大1327码点，全部顺序及内容一致；非原生CLI全量运行，摘要以等长占位，仅验证结构与预算。九写入脚本、三核心读者定点审计，旧标记完整13/13、仅最后项0/13；不声称565路径全部审计（PR#382回执7695943725）。采纳只读分页，拒绝删除或物理迁移权威历史。
- 从候选仅移植脚本、测试、本文三文件至主基线；草稿CI触发范围不带入，主分支workflow、全部六权威、原档、view、台账分片、NEXT、P0、生产边界均保持原树。发布后仍须按新HEAD核验全部适用CI。旧候选留作可追溯证据，不据其通过声称新HEAD已通过。若集成失败前向撤回三文件增量；不改研究状态，不重置分支。当前连续对话不计独立新对话样本；专项A仍须至少三可比新对话，专项B仍须跨项目独立适用性复核，未获用户明确恢复指令前不恢复实质考据及功能。


## 2026-12-14｜用户明确解除专项临时研究暂停

用户明确提出“我觉得应该差不多了 我们可以恢复正常项目研究工作了”。自本次起恢复独立早期紫微实际安星与宋元日干术式考据，按原完整NEXT、两批次及检查点、五P0与全部未决事项继续；不解除确定性排盘CLOSED、预测/AI解盘范围、证据准入、专题及全分片查重、质量与发布门禁。治理A/B已建立且继续随实质研究观测，真实新对话至少三可比样本尚待；研究与治理负载分开，不虚填同一对话的终局。已正式集成历史分页的基线 ed2591f56d9073521e28d2cc11f324865f7af9e7 16/16 Actions成功；R2精简候选 PR #383 尚需精确全量CI及与本次恢复指令重新对齐，旧候选的暂停措辞不得覆盖新指令。后续若采纳精简入口，归档完整原文，按前向事务与新HEAD门禁验证。此次仅改变治理入口及相应测试，不改六权威、研究NEXT、P0或生产状态，不计实质研究单元。


## 2026-12-21｜专项B候选回执：古籍名称扩展检索的真实登记对照

非生效规则；待主分支验收。问题由[太平清话既有专题补证](research/TIANWEN-15FF-R11-TAIPING-QINGHUA-ZIWEI-EXTERNAL-QUOTATION-R1.md)四书逸笺受读“紫㣲斗數”漏检触发。实际查看scripts/project-context-r2.py matching_terms/scan_registry，当前明确区分大小写的精确字面查询；NFKC实测不把U+38F2㣲转换为U+5FAE微。保持原字、旧查询结果及历史回放，不修改既有精确搜索语义。6个正反例中单一繁体词命中1/4正例，扩展词命中4/4，二者均排除“紫微垣”“斗數”；仅构造测试。实际登记检索的证据层另列如下。

精确基线496266aa5ccb08c080560a6346cf430a5a8fe853（tree29b9daa7e9d34988b2aa1258bd3ec70e51ae13f1），manifest cd019f1247841ab7867f98e9eba302dd13787bfe。按manifest顺序筛路径（转大写）包含ZIWEI/JOSEON/TAIPING/ZHAODAN/JIELAN/WENYUANGE，共57个分片；四批读取，每片实核返回blob SHA与manifest及sources数量一致，JSON解析成功，按每条source序列化字符串作字面includes，每条最多计一次。基线词紫微斗數；扩展词共12：紫微斗數、紫微斗数、紫㣲斗數、紫㣲斗数、紫微數、紫微数、紫㣲數、紫㣲数、紫微鬥數、紫微鬥数、紫㣲鬥數、紫㣲鬥数。查询对照不是正式scan_registry全库回执。

| 0基分片筛选序号 | 分片 | 登记记录 | 单词命中 | 扩展词命中 |
|---|---:|---:|---:|---:|
| 0–7 | 8 | 51 | 12 | 15 |
| 8–24 | 17 | 56 | 12 | 17 |
| 25–41 | 17 | 50 | 10 | 12 |
| 42–56 | 15 | 83 | 8 | 15 |
| 合计 | 57 | 240 | 42 | 59 |

增17条（40.48%），并非召回率、准确率、独立史料数或新增准入。文件名筛选存在选择偏差；尤其未按字面搜索全408分片及根647记录，未核全部扩展命中的语义相关性。此前15片中异体字专门词0命中，实际增量来自繁简与简称，不能将真实登记增量全部归功异体字。㣲实例来自电子受读，仍待原叶。接受“按明确、有限、可审计的词组扩展查询并保持人工身份审查”作为可复用候选方法；不采纳默默改变底层匹配或把模糊命中当同物件。实际采用已有24词查询接口即可，不需要新建权威数据库；以后按具体课题设词并核返回截断。跨项目可独立采用（梅花、六壬、紫微、八字等历史异名），未写其他仓库。回退：前向撤销此附录，不影响任何既有精确查询或数据。未改六权威、完整NEXT、P0、CLOSED、来源计数；不计新增学术来源。候选原提交7fe8f039aee0e1b1b0e5e7c9db95bce326ffb29f的50738546294 success，现有主完整50739025788及孤虚补订50739345140仍在运行；此次仅在原候选分支保存回执，不宣称当前主分支或新候选CI已通过，也不增加候选分支。待有界归档，停止重复扩大同一检索试验，回到早期安星与宋元日干证据。
