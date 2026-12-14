# 2026-12-14 当前生效｜两项专项最高优先（用户明确指令）

暂停新增实质考据及功能开发，保留研究NEXT、全部历史、P0、双体系独立、CLOSED及生产/权限边界；用户明确决定后恢复。优先A上下文治理、B长期持续优化机制。并发对话不能由协议自动停止，遇分支变化先复核、禁止覆盖。

A：精确HEAD、tree、适用CI、有界恢复、完整NEXT及P0；按本仓瓶颈做可回退优化，至少三个可比真实新对话观察稳定性。B：在既有记录保存问题、旧基线、方案、证据反例、对照结果、接受/拒绝/待证、复验及回退路径；至少一次真实改进闭环及跨项目适用性评估。共同原则共享，内部实现独立，质量门禁不变。

首读至本边界，再读R2至其原有 TIANWEN-R2-STARTUP-END 独立标记；按实际需要展开后附原约束，冲突、缺失时扩大读取。现有六权威绑定、派生视图及台账分片继续有效；优先审计 historical_audit.current_focus 的消费者和历史增长，不删除、改写历史或重建已有机制。共同验收合同见[两项专项](https://github.com/chinaneedM/daliuren-research/blob/cd161323f56ac02847d3be51ef22835708d5267e/docs/CROSS-PROJECT-CONTEXT-GOVERNANCE-R3.md)，不代替本仓权威。
<!-- TW-ACTIVE-GOVERNANCE-END -->

# Project Continuity Protocol R1

## Purpose

This protocol makes the repository, rather than chat memory, the durable handoff
mechanism for long-running Ziwei Dou Shu + Four Pillars development and research.

It exists because the project can span many conversations and a previous chat
may end because of context limits before a manual summary is written.

## Fixed new-chat entry point

A new conversation should begin with this instruction:

```text
继续项目。按仓库 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 启动，
以 GitHub 远端最新状态为唯一事实源。
```

No old SHA needs to be pasted.

## Mandatory startup sequence

Every new work session must perform these steps in order:

1. Read the live remote branch:
   `agent/fusion-chart-core-r1-20260822`.
2. Record the live HEAD and tree SHA.
3. Read recent commits and determine whether the branch moved after the last chat.
4. Read GitHub Actions for the exact live HEAD.
5. Read `docs/PROJECT-CURRENT-STATE-R1.json`.
6. Read `docs/FUSION-CHART-RESEARCH-AUTHORITY-POLICY-R1.md`.
7. Read `docs/TIANWEN-SYSTEM-CHARTER-R1.md`.
8. Read `docs/TRANSMISSION-GENEALOGY-PROTOCOL-R1.md`.
9. Read the historical provenance Matrix JSON/MD and external source registry.
10. Read `docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json`.
11. Read the latest batch document named by the current-state JSON.
12. Check recent commits for any batch/state changes newer than that document.
13. Only then open the source/tests/docs needed for the next rule family.

If live GitHub state and any chat summary disagree, **live GitHub wins**.

## 专题语义查重前置门（2026-12-14 纠错补充）

本门与现有 R2 有界恢复、注册表字面查询互补；不改正式准入或核心门禁。每次选择新史料或复算题目，**先**按当前 HEAD 的实际 docs/research tree 文件名（书名/别名的繁简、拼音缩写、卷回数、人物名、核心术语）筛选历史专题；同时查适用史纲/覆盖台账与已知 source ID。必须打开最可能命中的完整相关段落、既有来源分片和正式准入回执，不能只看根 registry、史纲开头、少数关键词或近期候选。发现已做过的工作，复用原定位、异文、结论及未决边界；只计新原页、新对象、新有辨别力模型或新反证，复算同一输入不计新增。只有实际前置查询和语义消歧后才可称新增；未查清则明确“可能重复候选”，不得送正式准入或宣称新发现。

前置执行留痕写入当轮既有研究批次文档：实际 tree/HEAD、筛选词、核读命中路径与既有证据、保留/重叠/新增范围。后续 CI 全库字面 query 仍必需（含可检索别名、物件、具体章ID），不得将零命中解释为所有历史报告均无相关研究。发现重复须前向勘误保留旧文、撤销待准入条目并关联原记录，不能改权威统计或删除正式旧来源。示例：[2026-12-14 两项重复研究纠错](research/TIANWEN-15FF-R11-SEMANTIC-DEDUP-ERRATUM-AND-LINKAI-SOURCE-CONTROL-R1.md)。


## Tianwen transmission-genealogy continuity rule

The project umbrella identity is `天问 / TIANWEN`. Every new historical-research session must preserve the separate layers defined by `docs/TIANWEN-SYSTEM-CHARTER-R1.md`:

```text
deterministic charting != historical provenance/philology != transmission genealogy != future empirical/prediction work
```

Transmission genealogy is an evidence-scoped graph, not a presumed single lineage tree. When a research batch materially changes historical lineage, it should record a `transmission_impact` containing nodes, supported/revised/rejected edges and remaining lineage questions. Existing batches are backfilled incrementally.

The following scope firewall is mandatory:

```text
work composition date != edition/impression date != physical-copy date != digital-surrogate date
same wording != proven direct copying
same numeric pair != proven same table
same title != proven same edition/copy
parallel coexistence != proven lineage
```

For a mistaken attribution introduced in a recent research ledger, publish a forward-only erratum preserving the earlier claim. Changing an issue title is permitted only with a documented evidence-scoped `TITLE_CORRECTION` transition that retains the previous title. A Romanized source name must be checked against original-script catalog identity before being expanded to a person.

Graph revisions are forward-only. New evidence may strengthen, weaken or disprove a lineage edge, but the earlier status and revision reason must remain auditable. A genealogy revision never automatically reopens a deterministic chart algorithm and never activates prediction/AI interpretation.

Machine graph: `docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json`.

## No self-referential HEAD in the handoff

The current-state file intentionally does not claim that an embedded commit SHA
is authoritative. A state file committed at SHA X would immediately make X
obsolete if it tried to update itself with the new commit.

Therefore:

```text
live HEAD = discovered at session start
project semantic state = read from PROJECT-CURRENT-STATE-R1.json
```

This avoids stale-SHA handoffs.

## What PROJECT-CURRENT-STATE-R1.json must contain

It must track at minimum:

- repository and development branch;
- current project stage;
- source-authority policy;
- non-negotiable invariants;
- current Historical Audit Matrix counts;
- completed research batches;
- latest batch document;
- current next-work focus;
- forward-only repository rules;
- fixed new-chat bootstrap order.

Whenever a research batch changes any of those fields, the current-state JSON
must be updated in the same work unit.

## CI synchronization gate

`scripts/verify-project-continuity-state-r1.py` compares the handoff state with
the live repository artifacts available in CI.

It fails when, for example:

- Matrix row/audited counts move but the handoff file does not;
- completed batch lists differ;
- provenance defect counts differ;
- the product CLOSED invariant changes unexpectedly;
- S00–S19 are again labeled infallible/canonical historical authority;
- the self/inward transformation rule is silently formalized;
- the continuity protocol or authority-policy files disappear.

This makes “forgot to update the handoff” a machine-detectable repository defect.

## Source-authority rule carried across chats

Every session must apply:

```text
S00-S19 = project research corpus, not infallible historical authority
sources/canonical/ = legacy storage/freeze path, not epistemic truth
modern software = compatibility witness, not classical authority
historical rules = edition/source/school scoped
disputed methods = preserve candidates unless explicitly governed
```

A future chat must not infer “S01 says X, therefore X is historically correct.”
It must inspect the underlying source identity and, when material, seek outside
bibliographic/textual corroboration.


## Philological continuity rule

Every new research session must preserve the project's 训诂 layer:

```text
surface wording != mechanical identity
different wording may encode the same rule
same wording may encode different concepts
philological ambiguity => preserve candidates, do not force a winner
```

When comparing historical passages, the session must normalize terminology only
after checking edition context, syntax, temporal layer and school usage. Any
normalization bridge that affects rule identity should be recorded in the
Matrix or batch document so a future chat can reproduce the interpretation.

## Historical audit continuation rule

For each batch:

1. identify the next over-broad or unresolved Matrix family;
2. decompose independent rules before judging them;
3. retrieve the strongest underlying historical witness available;
4. verify edition/date/title identity separately from rule text where possible;
5. compare exact mechanical rule with current implementation;
6. classify the result:
   - historically supported;
   - school-specific;
   - disputed candidates;
   - modern compatibility only;
   - source insufficient;
   - missing from product;
   - true implementation defect;
7. only a true scoped implementation defect may authorize local algorithm reopen;
8. write source/tests/docs/Matrix changes forward-only;
9. update `PROJECT-CURRENT-STATE-R1.json`;
10. run focused gates and inspect exact-HEAD CI.

## Research omission and interruption recovery gate (12XH)

Research completeness is **not** implied by matrix audited count or a successful CI. A research lead, opposing witness, unexplained variant or physical-copy access limit remains explicitly OPEN until it has edition-scoped, replayable closure evidence.

The machine-readable non-exhaustive recovery ledger is `docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json`, checked by `scripts/verify-research-omission-risk-ledger-r1.py`. On **every research session start**, after reading current state and source registries and **before starting the next source family**, read the ledger and identify all P0 unresolved leads. A new issue found during research must be registered in the same committed work unit as its new evidence or, if the task is interrupted, in an early durable checkpoint. Every material state revision must bump the ledger's reviewed state version and checkpoint log; skipping this review is a CI failure.

A source-page coverage snapshot is immutable after first registry entry: do not rewrite its grade, count, SHA, or historical source status even after a later positive original-page discovery. Store genuinely stronger evidence as a new source-specific `source_page_coverage_revisions` entry containing reviewer, dated provider/copy/folio/image binding, SHA and source evidence document, with append-only history. A previous bounded screen cannot automatically close a manuscript target, but must not permanently obstruct closure once true positive original folio or high-resolution exhaustive text evidence is independently verified. Strict tests must reject fabricated catalog-only upgrades and unscoped negative proof.

Recovered source availability must be reconciled to a previous open issue before repeating catalog searches or paid reproduction plans. Completing original-image acquisition is a different evidence grade from adjudicating named glyph, numeric row or six-item control targets. A source snapshot should cross-check the original registration and later acquisition source by immutable blob SHA, record every independently unresolved target, retain negative and inconclusive readings, and never multiply same-copy image pages into physical witnesses. New target decisions require separate forward append-only direct-original page evidence; do not rewrite the initial recovery snapshot.

Physical manuscript page review must distinguish **page/image captured**, **low-resolution bounded heading/topic screen**, **native-resolution glyph collation**, and **complete line-by-line textual collation**. A bounded firstpass of all images never proves passage absence or licenses closure; replay historical grade from its immutable, hash-bound evidence record. Do not count PDF fascicles from one holding as separate physical witnesses.

Never delete or silently close an issue; use an append-only status transition and exact supporting original/edition/physical-copy evidence. Each `MISSING_FROM_PRODUCT` historical Matrix row must have an explicit `matrix_rule_ids` reference in a durable unresolved/resolved ledger issue, checked against the live Matrix by CI. The issue ledger is non-exhaustive beyond this mandatory crosswalk. Previous issue source references and Matrix bindings may only grow; changes to priority, evidence boundary, missing evidence, next action or closure criteria require an append-only evidence-scoped revision event. A blocked remote reproduction route remains BLOCKED_SOURCE_ACCESS even if its publisher service page responds HTTP 200. A failed exact-HEAD action or dangling prior research batch is a recovery issue to inspect before proceeding. A previous chat's unsaved scratchpad is **not** reconstructible; cross-check recent commits, CI, the Matrix, genealogy graph, and the open ledger instead. The seed ledger is deliberately **non-exhaustive** and must be expanded through cross-edition, cross-region, school, philology, mechanical replay, contradicter and transmission coverage review.

The continuity CI additionally checks research issues across successive Git commits for forward-only preservation where the preceding ledger exists. Never use a sample/imaginary research lead to falsely inflate the historical source registry or genealogical graph.

## Interrupted-chat rule

If a conversation ends mid-batch, the next chat must not assume the last
assistant message reflects the repository. It should inspect recent commits and:

- continue from committed work if the batch advanced;
- repair a failing exact-HEAD CI if present;
- otherwise resume the first unfinished Matrix action named by the current state.

Partial chat reasoning that was never committed is not repository state.

## Handoff output at intentional session end

When a user asks for a manual handoff, generate it from:

1. live remote HEAD/tree/actions;
2. `PROJECT-CURRENT-STATE-R1.json`;
3. current Matrix;
4. recent commits.

The generated handoff is explanatory only. The fixed protocol remains the
authoritative startup mechanism.

## Current stage invariants

```text
DETERMINISTIC_FUSION_CHART_PRODUCT_R1=CLOSED
FUSION_CHART_HISTORICAL_PROVENANCE_AUDIT_R1=IN_PROGRESS
ZIWEI_SELF_INWARD_TRANSFORMATION_DIRECTION=NOT_YET_FORMALIZED
PREDICTION_AI_INTERPRETATION=CURRENTLY_OUT_OF_SCOPE
TIANWEN_TRANSMISSION_GENEALOGY_R1=ACTIVE_INCREMENTAL
```

## Source-registry sharding checkpoint (12QE)

When retrieving external provenance witnesses, read the original root registry and then `docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json` and every explicitly listed shard. Do not infer a source is absent merely because the root registry alone lacks it. Root and extension counts are separate; the union count and Git blob hashes are checked by `scripts/verify-historical-source-registry-extensions-r1.py` in CI. An extension entry marked `UNVERIFIED_TARGET_LOCATOR_QUARANTINED` or `ACCESS_BOUNDARY_UNVERIFIED` cannot attest a target historical glyph or provide stemmatic voting. Never silently rewrite older historical assertions when direct source recheck fails; publish a forward-only correction record.

## Historical provenance and transmission breadth-first priority — 2026-11-16

The user reconfirmed the overarching objective: reconstruct the **full historical and transmission frameworks of Ziwei Dou Shu and Four Pillars independently, from the earliest verifiable records to modern branches**, and only after those frameworks are laid out proceed to exhaustive single-variant/source-leaf research. Existing deep research remains valid and preserved.

**Read and follow `docs/TIANWEN-HISTORY-TRANSMISSION-BREADTH-FIRST-ROADMAP-R1.md` in every new session after the required source/Matrix/genealogy/omission-ledger checks.** The current active research execution phase is breadth-first historical framework construction. Every work unit should add material coverage to a historical period, major text/version, rule development, person/school, region or transmission relationship and produce navigable human-readable findings.

A P0 open research issue is still P0 and must be reviewed and preserved, but does not indefinitely block historical breadth when its next manuscript/source target is inaccessible and the uncertainty can be kept explicit. Never close, downgrade or invent a historical outcome to move on. In particular TW-OPEN-0005 and prior edition/source scans remain intact as later depth work. Critical provenance corrections, security/CI regressions and genuine chart defects retain their normal gates.

The completion target for breadth is **a source-cited, uncertainty-labelled double historical outline and coverage inventory**, not false claims of having resolved every historical controversy. Detailed philological and numerical adjudication follows, preserving forward-only history and the CLOSED chart core.

## Simplicity-first execution rule — 2026-10-31

The user explicitly requires avoiding needless complexity across all project work. **Choose the simplest correct, maintainable path that produces the required real outcome.** Before adding a step, ask whether omitting it would materially harm correctness, provenance, acceptance, or delivery; if not, omit it. Reuse already verified sources, tools and implementations before creating new abstractions, helpers, reports, checks or workflows. Do not expand a bounded task after its acceptance criteria are met merely because more detail can be explored; move to the next material priority. Treat unnecessary duplication, speculative engineering and process-for-process's-sake as execution defects to correct, not as progress.

This rule does **not** weaken historical-source fidelity, deterministic correctness, copyright/security boundaries, mandatory verification or remote-publication safety. The minimum effective work-unit duration, where applicable, means progressing to adjacent valuable work, never padding a task with irrelevant work.

## Autonomous, zero-cost historical-source acquisition — 2026-11-02

The user sets the research direction; the assistant owns execution and decides which historical-source acquisitions are worthwhile. **Publicly accessible original scans and legitimately available facsimiles come first.** Do not turn routine scholarship into a library correspondence campaign. Rare institutional outreach is allowed only when the exact needed source is materially important, no comparable public source is available, and a free remote digital-delivery path has been affirmatively verified. If price or download rights are unknown, check first; **never agree to fees, paid accounts, shipping, or purchases.**

The user explicitly authorizes the assistant to send narrowly scoped, verified-free source inquiries and review replies and supported digital attachments using connected Gmail, only when the entire process can be completed without requiring the user's intervention. **Registration, account login, account-dependent library applications and Work/browser-only paths remain UNDECIDED, are not authorized as the default acquisition route, and must never become a dependency of normal research**: Work availability is intermittent. Do not register accounts or claim that a fully autonomous account-based workflow is available on this standing authorization. Do not invent an identity, falsely attest to credentials or status, circumvent CAPTCHA/MFA or access controls, accept substantial binding legal obligations, expose credentials, or assume a login session persists. If a route requires registration, login, identity documents, phone/SMS, personal legal assent, payment, or hands-on user intervention, **defer that route and continue public-source research**; do not ask the user to operate a library account. Gmail access is usable per turn and does not imply unattended monitoring between turns.

Record only substantive source evidence, acquisition status and access limits in the historical audit; avoid recurring generic email requests, unnecessary workflow scaffolding, or uploading restricted images to a public repository. Keep unresolved provenance and original-glyph conclusions explicitly OPEN until authenticated original evidence supports them.

## 2026-11-24 — Compact restart and layered recovery (R1 compatible, user-authorized)

The repository remains the sole authoritative project state; a new chat, model upgrade or context cutoff does not alter it. The canonical short restart is sufficient. This section supersedes earlier startup wording **only for loading/presentation of context and redundant retrieval**, not project goals, evidence standards, verification gates, source access/copyright rules, scope, approval requirements or publication safety.

1. Resolve the named repository and its configured work branch from fresh remote metadata; pin reads to the newly discovered HEAD/tree. Inspect recent commits and relevant open PRs (including their base/head and unresolved status), exact-HEAD Actions with pagination when needed, and changes since the recorded substantive milestone. Do not confuse another branch's CI, queued checks, or chat recollection with accepted work. Recover failed/incomplete publication before proceeding where material. A stale or contradictory state is a reason to reconcile, not guess.
2. Read this protocol, the designated authoritative state and current governing policies. Recover objectives, invariants, active work, next deliverable, unresolved blockers and required source/acceptance gates. Large JSON/MD and archives may be read, parsed, searched and cross-checked **in the tool layer**, exposing only the exact fields/sections material to the current decision; a path listing, a truncated response, or an empty file read is not evidence that file content was read. Retrieve exact Git blobs or a clean exact-HEAD checkout when ordinary reads fail. Preserve provenance and verify completeness of any claim that requires exhaustive coverage. Never assume an omitted detail is absent.
3. Resolve all required current paths against the live tree; load the relevant current evidence, latest handoff, tests and dependencies. Historical completed files remain available and are opened on demand, not all injected into model context each restart. Expand to the full source or broader archive when a conflict, change, omission risk, unknown dependency or user request makes it necessary. Required risk/CI/evidence audits still apply; optimize execution and output, not truth criteria.
4. Execute the highest material unfinished task directly; don't spend the session re-summarizing history or creating duplicate handoff documents. Use compact status reporting. Respect current user priority and project scope. Reuse existing indices/tools and avoid speculative complexity.
5. At each meaningful work-unit boundary, preserve the actual result, source/evidence references, correction history, remaining gaps and concrete NEXT in existing canonical state/batch files, commit safely and verify remote publication/CI as required. A long task may use an early durable checkpoint; unfinished work must be explicitly marked. Keep summaries distinct from source evidence. Do not depend on a final chat summary being possible near the context limit. On interruption, reconstruct from the remote rather than asserting uncommitted chat work. Any optimization or model upgrade is permission to improve analysis, not to bypass rules or change previously accepted project scope.

Do not add a second competing state database or cache a claimed live HEAD in a committed state file. If access or verification is incomplete, state the precise boundary and continue only safe, non-conflicting work. Recheck the branch before writing; use non-destructive updates.

### Tianwen adaptation
Use the existing authoritative `docs/PROJECT-CURRENT-STATE-R1.json` as a structured source, not a full-context dump. Extract stage, invariants, source/continuity policies, historical audit counts/current focus, latest batch, latest breadth batch and next deliverable from `research_execution_strategy`; reconcile both latest-batch pointers with recent substantive commits. Read the charter, authority policy, genealogy protocol, breadth roadmap and current evidence; retain the independent Ziwei/Bazi and CLOSED deterministic core boundaries. Parse Matrix JSON, root registry, extension manifest, genealogy graph and omission ledger in the tool layer, verify counts/path/blob correspondence and review **all P0 unresolved leads** before research; open material Matrix MD rows and source/shard/graph entries, with complete traversal when making an exhaustive/absence claim or where existing verification requires it. A shard manifest/tree hash check is not a substitute for reading relevant source content. For external source retrieval, use the root and every explicitly listed shard (batch/tool-side scans and compact relevant results permitted); never declare absence from root-only or incomplete search. Keep omission-ledger and forward-only CI gates unchanged. Do not update semantic state version merely for a protocol-only clarification. No change to the product, source evidence or actual next research priority.

Canonical restart:
```text
继续《命运／天问》项目：chinaneedM/ziwei-bazi-model，agent/fusion-chart-core-r1-20260822。按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 的远端最新规范恢复并继续推进。
```

## 2026-11-26 — R2 context-governance pilot (user-authorized)

For every subsequent startup and work unit, read and apply the [active R2 startup and handoff rules](PROJECT-CONTINUITY-PROTOCOL-R2.md#当前生效的启动与交接规则). On a connector, read through the actual standalone `TIANWEN-R2-STARTUP-END` boundary, not a fixed line count. Start with lines 1–48; if the marker is absent, continue consecutive bounded reads until it is present. In the tool layer, validate that the entire active section has been retrieved and project its binding, work-batch and low-output rules, rather than dumping the complete protocol. A partial prefix is not a successful startup. Open the referenced topic sections and receipts on demand. R2 supersedes R1 only for bounded retrieval, validated derived recovery, redundant reads and tool output. All R1 historical evidence, complete registry search, P0/forward-only, exact-HEAD CI and publication gates remain unchanged. The derived view is never authoritative. Until its exact-HEAD verifier succeeds, or if stale/incomplete, use R1 compact tool-layer canonical recovery. Existing short restart remains valid; no user action is added.

## 2026-12-09｜跨学术项目的论文与著作准备（用户确认）

每次恢复继续执行 `docs/TIANWEN-SYSTEM-CHARTER-R1.md` 第9节及 `docs/FUSION-CHART-RESEARCH-AUTHORITY-POLICY-R1.md` 的学术成果准备条款。由助手在实际历史考据、规则复算、传承研究中主动识别具有独立学术价值的候选问题，核对既有学术史、证据与反证，沿既有研究批次、来源及风险记录保存候选，不新建重复权威数据库、不为凑论文数量增加研究单元，不阻塞广度优先主线。著作、论文、软件、预测实证按独立标准；正式研究写作按目标出版机构政策进行，用户实质参与及承担作者责任，不隐瞒或规避AI使用规范。此共同方法适用于《天问》《大六壬》和未来新增的学术项目，明确不适用于《石器时代》游戏项目；未来学术项目立项时纳入各自连续性协议。此为政策补充，不改语义状态版本、六权威绑定、派生恢复视图、现行NEXT、风险台账、P0、代码、软件CLOSED、费用或生产边界，不启动正式写稿、投稿或预测实验。

## 2026-12-09｜四项目持续复审与迭代 R1（用户确认）

- 在推进新成果的同时保留回头审视机制：每次续接识别新证据、已知缺陷或能力/方法实质变化；每完成章节、专题、模块或重要里程碑进行适用的阶段复审；阶段间利用既有批次审计按风险安排回查，出版、发表或发布前作范围内综合复审。模型升级是复审候选触发条件，而非自动证明旧结论错误、新结论正确或已完成复审；优先回查曾受能力、资料、工具限制及高风险、争议、反复返工的成果。不要承诺自动感知所有模型升级或对话外执行。
- 复审对象包括理论、原始证据与来源依赖、数据/计算、程序/功能、论证与文字、图表/设计、交互与工作方法。明确对象、旧版本/证据、触发理由、实际核查范围、差异、反证及验证方法，区分保持、纠正、补充、候选/受阻和无需改动；沿现有批次、问题及版本记录保存，不另建权威状态库。实质纠错须回查受影响依赖、独立验证并走原验收门禁；不静默改写历史，不以重绘美化替代实质证据，不按版本号或耗时推断正确性。保留原稿/原数据、历史版本、原失败记录及来源边界；不为复审计数而重复劳动，不无差别返工，不阻塞不依赖该问题的当前主线。
- 学术成果图文并重：采用清晰现代学术视觉为主、适度传统文化元素为辅，助手主导文字图解、配色/符号/字体/版式一致性及可编辑矢量资源；按内容需要使用结构图、流程图、时间轴与表格等，实际检查数值、爻位/方位、图文一致、图注、来源、版权、可读性及灰度/印刷辨识。原始图像和改绘分开；图表不得美化为虚假确定性。论文服从目标刊物和作者责任规范。随证据、知识和实际能力改进复审文字和图形，不为审美改写史实。具体资源在实际研究需要时增量形成，非本政策已完成设计或出版。
- 本规范适用于四个长期项目的通用复审思想；学术著作及发表条款仅适用于学术项目，游戏项目按原玩法、资产和工程验收约束独立适配。既有授权、隐私、零付费、各仓库独立、来源、原子发布/CI及质量门禁不减；不改变当前实质NEXT、软件冻结、状态版本或启动语。政策更新不计作新研究成果。

本项目适配：紫微与八字各自独立；历史考据可复审，已CLOSED的确定性排盘仅在可复现缺陷和既有授权/门禁满足时重开，不能借复审扩大至预测。

## 2026-12-12｜古法完整传承、现代适用性与理解导向教学（跨术数，用户确认）

统一适用于《梅花易数》《大六壬》《命运／天问》及未来术数研究项目，不适用于《石器时代》。完整保留所用传本的古法、异文与未明处，遵守版权及隐私；不得因现代适用性不足删除古法或把改法混作古法。逐规则标注古今兼容（仅输入/结构）、条件适用、需要现代化、历史参考、尚未确定，明确时代、地域、输入及环境条件、现代变化、替代候选、反例与验证状态。可执行性不等于预测效验，不因传统权威或现代流行默认正确。

教学目标为知其然、知其源、知其所以然、知其用、知其限、知其变、知其疑；依所解决问题、原规则、来源、形成背景、操作推导、适用条件、反例、古今差异与未决组织，区分可证原因、竞争解释、未知，不为解释完整性虚构因果。口诀仅作记忆和检索工具；学习检查重独立推导、识别何时用与不用、辨别变体和说明不确定性。教学演算、历史案例与前瞻效验分离。章节及出版复审检查可追溯、可理解、可推导及适用边界。未来立项纳入各自协议；不直接移植不同术数的具体规则，不提前启动正式出版或预测实验。

天问适配：紫微与八字独立研究源流、历法、宫位/星曜、十神、格局及社会价值类象，明确历史解释与现代应用候选；不得将古代官贵等价值直接作为现代普适判断。仅补充连续性协议，不改六权威绑定、状态版本、恢复视图、P0、NEXT、风险台账、代码或CLOSED门禁，不计研究批次。

## 2026-12-13｜跨术数文献关联机制 R1（用户确认）

按 [跨术数文献关联机制 R1](CROSS-TRADITION-LITERATURE-LINKING-R1.md) 执行：文献互通、理论互证、术法独立、效验分别验证。遇实际关联时定向查阅其他术数仓库现有公开记录，以固定提交、来源ID及章卷/页码定位；区分同作品、同版本/实物、术语或算法相似、直接引文及已证传承。关联按本地现有批次与问题记录保存，不重复计证，不把旧回执当本轮原页，不自动移植算法，不建立额外权威状态库。勘误时定向审查已知依赖；无关主线不受阻。适用于三个术数项目及未来独立术数学术项目，排除游戏项目。

天问：沿现有历史考据批次、来源登记、风险记录及传承谱协议落实；只有达到本项目传承证据门槛的边才进入传承谱，紫微与八字独立。六权威绑定、派生恢复视图、状态版本、查重、P0、NEXT、生产与CLOSED门禁不变。 本次仅政策与示范关联，不计实质研究批次，不修改现有权威状态、来源台账、问题台账、代码或算法，不新增后台监控、付费或公开私人资料。
