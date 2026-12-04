# 天问 CI 扇出治理 R1（2026-12-04）

## 正式准入收尾

固定 HEAD bfb9ddd3e3f3ce4228c5819eae6d15772193262e，tree a60f0c8f9bdf5169f13ae1afbb6fbc9012b5c7d6。实际分页285/285独立运行路径均 success，主CI run47226521894 job144682150885 全量6299项（4 skip），651.519秒；连续性 run47226518013 job144682137991，63+21通过、逻辑ledger 7f5a572948985bb2b49aa5b5f6fd323d668b2ff4，4257827字节，19片，60 issues/899 history/1059 checkpoints，byte/object equal。正式1644来源/318片、Matrix222/222、graph819/581、60未决五P0、state1.1628.0、core CLOSED。上一准入的配置wudaitimekeeping已经消费，不再重用旧receipt或再运行旧case；保留固定历史预检提交及精确回执。无临时write权限待撤，当前预检工作流contents:read。当前准入准备器已有旧authority/receipt拒绝机制，不改历史case语义；下一候选单独绑定新checkpoint。

## 实测基线

精确workflow tree b8e794dfa14c65dbd81b09e30643c323dd546d8b，1097个yml，285个push run全部success，逐path核对285/285，812个未触发。完整Git对象身份与运行ID索引见 docs/operations/TIANWEN-CI-FANOUT-BASELINE-R1.json。名称分组仅描述：verify-tianwen 109，verify-batch 104，other-verify 56，probe 2，close 13，other 1；不按前缀认定门禁重要性。已核两例：verify-tianwen-13gg-ncl-form-scope没有路径条件；verify-batch-12gk-exact-head含state文件路径，同时实际执行中央和专题检查。上一轮治理失败的产品R1工作流文本合同必须保留。不得直接删除旧工作流、关停检查、移除测试或改主CI。

## 本轮实际增量

新增只读静态依赖盘点工具及其限定路径CI，固定读取上述历史HEAD的1097个工作流定义，校验全部Git blob，提取实际事件、push paths/paths-ignore、分支、显式命令路径、reusable workflow、条件/矩阵与表达式提示，输出逐条明细和汇总。仅静态线索，无法自动确认脚本传递依赖、动态路径、分支保护、外部任务、产品文本合同或等价门禁；解析错误必须报告并阻塞优化。无执行被审计工作流、无远端写入权限、无生产依赖变更；工具自身新增PyYAML固定版本仅为盘点作业使用，不加入产品依赖。产物短留1天，后续只保留必要汇总、可再生索引。此提交不改变现有1097工作流的触发或门禁；新增盘点工作流使文件总数1098，后续评估合并或退役。

下一步：领取静态盘点结果，针对真实触发类别审查脚本传递依赖与显式合同、分支保护及中央门禁覆盖，选最小一组受控试验；无证据等价则不缩减触发。保留全部未决史料、P0及确定性排盘闭合。未做本地checkout或本地脚本执行，等待新提交CI。

## 2026-12-04 静态盘点实证与最小候选（仅治理回执）

固定审查HEAD e8477ad6f00c5b67e4cb74a21403695eceda1316，tree c623ae49c849606f7a77f155ced09a58720166bc；盘点run47254482298/job144778199901成功，日志实际输出：1097/1097解析、0错误、1064 PUSH_PATH_FILTER、21 PUSH_NO_PATH_FILTER、12 NO_PUSH；历史实触发285条中265条有路径过滤且全部明确列state路径，20条无路径过滤。artifact15802878439（86462字节，SHA256 f909965f65c2d0f1b608f6df5bc712548da158810154dbf279db4febcae2a1ef，短留1天）；本次读取实际job日志与artifact元数据，未下载解包逐条产物。新HEAD实际21条run中19条历史专项、1条静态盘点、1条主CI；19个历史专项定义均无push路径过滤且保留workflow_dispatch。主CI run47254482137/job144778200048观察到222/228步骤完成、Full unittest运行中，尚非全绿。

分支GET（未编码斜杠路径）返回 protected=false、protection.enabled=false、required_status_checks.enforcement_level=off、contexts/checks均空；仓库rulesets列表为空。详细protection端点403，连接器无管理权限；不得据此排除外部集成、组织策略、文本合同或独立运行需求。上一轮产品门禁失败仍是强制前置约束。

### 分类对照及最小试验候选
- 13GI含实时第一方CSV探测及90天产物；13HB含外部原图下载并对实际图像重放；13GS含输出几何产物及30天上传。中央单测覆盖不等于这些行为，暂不纳入试验。
- 13GG离线检查实际读13GG/13GF证据、state、逻辑ledger，涉及bootstrap及当前focus/issue历史绑定。上一个正式主CI job144682150885全量测试内七项均通过，当前独立job144778200058成功；不能把它当作纯固定史料门禁。
- 优先单一候选13GY：独立workflow blob e75e45b5813b09db9654e2b748d93357a544e747，独立job144778200080成功；中央ci.yml已明确执行相同验证器与test_tianwen_13gy*，均Python3.12。上一正式主CI job144682150885实见13GY_PASS_ORIGINAL_HEADER_NUMERIC_OVERLAP_NO_PROMOTION及8项专项测试全通过、全量再跑8项均通过。验证器blob c253db932857302d169f2a36b49301b9a96fa51a，仅stdlib；读取13GY JSON（blob cb0d177a9e46622491a9f471da823354fadfe991）及其动态列出的4个固定历史JSON（13GR、13GS、13GW、13GX，逐条校验Git blob），不读取当前state或ledger、不获取远端原图、不产生artifact。13GY证据中另列的13GQ PNG为来源引用，不能仅凭引用判定执行依赖。其无条件push触发可作为下一轮单一文件路径过滤试验的候选，不是已经批准缩减的门禁。
- 12GK有state和根registry真实依赖，另有内嵌断言与三个中央验证器；未完成内嵌断言等价核查，不纳入第一轮。

下一步：先收齐本审查HEAD主CI实际结论，逐项核对13GY单测源码、四个依赖快照及其固定blob、全库读取该workflow路径/名称/检查名的显式合同；确认无外部运行合同后仅设计并验收一个路径过滤试验，保留原步骤、手动触发、中央门禁、原文件和历史回放。任何条件不明或失败不得缩减。当前只追加此回执，未改变任何工作流、脚本、研究证据、语义state或排盘；1644来源/318片、222/222、819/581、60 OPEN五P0、core CLOSED仍不变。本次为只读工程治理，未使用缺少当前连续性CI的派生view作为权威，未进行新的史料准入。

## 2026-12-04 13GY 单项触发范围试验（未完成验收）

合同扫描执行HEAD b553f1e34068431d0df32f1d4fb39e8d8d01fd70，run47257148286/job144787191128 success；扫描目标为f8bb5bfc70b0bf85f5556b23d21807babae0a34e/tree601f02afa667adcbe27c20490b75b731d18153e1。artifact15805720886已下载解包并复算SHA256 f3a42b2b9d69a59e538c027bd5f3128871fdbe4b94ea9ac9346e00200d3429d2一致。7829 tracked blobs（git grep -I只搜索文本）；7个字面命中路径：中央CI、13GY专项、验证器、单测、基线索引、治理记录、13GY证据MD。1116通用候选中1085为workflow、31为其他程序/测试；已读31文件相关合同位置，未见13GY必须每push独立运行的约束；历史1097 workflow盘点无job-level reusable调用。动态构造、外部集成和组织级要求仍无法绝对排除；不宣称全局等价。

前两次主CI job144778200048、144781930852均success；后者实见6299项（4 skip），881.560秒，13GY八项专项及全量回归均pass。当前盘点提交主CI job144787192150仍Full unittest进行中，未提前认定通过。四快照SHA全部匹配；13GY独立复算交集4212/9324=117/259，机械同一性与古单位身份仍null。

本试验只在13GY原workflow的push增加paths，包含自身、中央CI、验证器、单测通配、主证据及四个当前固定快照，另保守包含证据MD/关联PNG/pyproject.toml。原名称、job、命令、权限、Python版本、workflow_dispatch均不改变；中央CI仍无push路径过滤并执行原验证器+专项+全量。若主证据未来改变快照清单，必须同步审查过滤路径；GitHub推送差异过滤限制不能替代无条件中央门禁。未改其他专项、未改state/ledger/registry/图谱/算法。

验收：本次变更因自身路径应触发13GY且验证成功，中央完整回归必须success；下一次真实不相关push应无13GY独立run但中央仍通过并实际执行其八项测试。任一失败、发现外部合同或遗漏依赖，前向恢复原无条件push。未取得双案例实证不得扩大到其他专项，不另造空提交只为制造第二案例；后续正常实质研究提交可用于验证。仅节省潜在一次独立run/不相关push，未测得时长或额度收益。历史考据1644来源/318片、60 OPEN五P0、222/222、819/581、core CLOSED均不变。

## 2026-12-04 13GY 单项试验真实双案例验收（仅本项）

相关变更提交3c03d8b8791bfd1a61d40c07e642dbfdba3e29cf：13GY独立run47258969840 success，中央run47258969763/job144793383667 success。无关研究提交3e5312d曾因R2请求limit=40失败，已保留记录并前向修复，未算作试验通过。正式来源准入提交fbb8087b0c10fc039c6b54c25848d1970db91405：三页284/284唯一run全部success，无13GY独立run；中央run47268258530/job144824201715实见13GY_PASS_ORIGINAL_HEADER_NUMERIC_OVERLAP_NO_PROMOTION、6299项（4 skip）、823.372s、OK。连续性run47268258125 success。相关路径触发和无关路径不重复触发、中央覆盖均有实际回执，本单项试验通过；不由此推断其他工作流可裁减，不宣称节省时间/额度实测值。仍保留原步骤、手动入口、中央门禁及未来快照列表变更审查；不再单独制造治理空提交。本次随实质研究补记，仅审查13GY，不改工作流。
