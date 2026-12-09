# 天问 CI 触发等价审计 R1（2026-12-09）

## 1. 实际瓶颈与边界

父基线 42e3c75cb4ecb0e732433edc62dd868ca9bc34db / 38c604fb6776856b09ed174869f50abd054dc81d，正式史料准入 1.1673.0、1804条/360分片；63 OPEN含五P0、Matrix222/222、graph819/581、core CLOSED。精确HEAD累计278项push workflow，检查时277 success、主CI 48230443796仍执行中，不能宣告全部验收。此前只读预检HEAD324d81b01e52314c3b972b9a09a577b46859fd28为19/19 success；主CI run48228784320/job148047058918实际全量6317 tests、4 skipped，约568.835秒测试步骤。精确父HEAD continuity run48230441279/job148052628701实际SHARDED bootstrap PASS，逻辑ledger eee60cb2e6373d7e059a8c48b9a6bdd6323c2226/4958511 bytes，registry1804/360，63父事项保留，63风险+26上下文测试，view6998 bytes。GitHub分支返回protected=false，rulesets列表为空；详细branch protection接口未成功读取，不声称已取得所有规则配置。本次不修改保护、required checks、权限、算法、任何六权威对象或ledger layout。

## 2. 等价证据与最小修订

主CI .github/workflows/ci.yml 对所有push触发、Python3.12、精确HEAD checkout、先bootstrap-ledger，再执行verify-project-continuity-state-r1.py及全量 python -m unittest discover -s tests -v。独立continuity在state、legacy ledger、storage binding、parts路径变更时触发，实际执行bootstrap、registry、verify-research-omission-risk-ledger-r1.py --check-parent及其他连续性门禁。本次读取三个专题实际CLI、load/verify、测试和workflow。三个专题CLI无额外参数执行verify(*load())；主CI正向测试用同一模块load/verify真实当前数据，另完整保留故障注入测试。前一精确主CI日志确认13KQ 9/9、13LB 12/12、13LC 7/7实际成功。13KQ的可选PDF重放参数不在现有专项workflow调用范围，不宣称它已等价或原图重取成功。13LC原workflow同时调用13LB，主CI两组均执行。仅移除四个通用路径触发（state、旧ledger、storage binding、parts glob）；workflow执行内容、权限、脚本、测试、手动触发和既有专题/自身路径全部原样保留。补13LB读取13KY证据、13LC读取13LB/13KY证据并调用13LB脚本及测试的直接依赖触发。所选三条仍在各自证据改动时运行；通用state变化由主CI和continuity承担同一断言与父门禁。

| 专项 | 原blob | 新blob | 主CI实测用例 |
|---|---|---|---:|
| 13KQ | `b0acb3074ac49900d0c9f2666fb9d4519df28ec4` | `0438c981be7a00b1efedfcdf14f9bd459d4daff4` | 9 |
| 13LB | `7e90aa2f37a6e668939be6d1d837bb74b4ab7efa` | `d392cf464ba08d4c7f9eb43a9a3bceb623c58260` | 12 |
| 13LC | `33a2728120bb09460fd80224ac859854fd5b7b76` | `1e295b1a6f67218db6efb3aa42431934ee947c23` | 7 |

逐项排除13KY、13LE、13LI、13LM、13LN，因其附加其他CLI或py_compile，尚未完成全部等价链核验；排除12GX/12IT内嵌断言及12IT statuses:write；12VN虽然测试12VL在主CI出现，独立12VN CLI尚无完整等价证明。未审查的workflow不动，不把所有278项视为可取消。28是既有通过的测试覆盖数，不是新增科研工作单元。预计只在下一次无这些专题直接改动的state/ledger事务中减少3次专项run；实际收益待后续真实验收，不宣称整体CI耗时减少14倍。整个工作流集合1118个文件，并非全部在每次push运行。

## 3. 发布与验收合同

此候选仅变更三个workflow的触发条件及本文。父HEAD所有适用必需CI完成成功后才以非force+expected_sha原子发布；父有失败/移动则停止并复核。发布后核对精确新HEAD三个自身变更触发、主CI成功，下一次真实state/ledger准入事务核查三个专项未因通用状态触发且主CI原28项和continuity完整执行。若触发遗漏、主CI缺失、状态门禁受影响或必需检查配置不相容，前向恢复原四条触发，绝不绕过失败。保留整个项目高准确度要求与历史证据门槛。此前未完成的独立早期紫微及宋元日干实证继续，不将本工程优化计作历史证据增量。

## 4. 第二批：六个专项的逐项等价审计与合并候选

父HEAD仍为 42e3c75cb4ecb0e732433edc62dd868ca9bc34db，上一未发布候选 9ac27666cec74c5b52acf8ee08dabfa18108a1da 保留为历史Git对象；本次基于其tree合并九专项候选，父仍为同一正式HEAD，不提前移动分支。精确父HEAD共278 runs，分组104 batch、106 13-series、50 yehuobian、18 other；此前277项成功且主CI在Full unittest，最新单项状态 in_progress/null。实际逐个读取第二批六个workflow、各自CLI/load/verify或check和完整测试，核对前一正式主CI成功日志48228784320/job148047058918：六个模块全部42个用例成功，另13LM依赖模块6项成功。六个本体及第一批三个本体合计70项（不重复统计依赖；13LM单独专项仍保留）。CLI均使用与正向测试同一真实输入和函数，不移除任何步骤。13LD的附加13LC、13LB调用已有第一批完整覆盖；13LE附加13LD、13LC、13LB，13LG附加13LF，13LN附加13LM，均检查实际正向测试通过。直接依赖的专题证据、CLI、13LD探针及共享historical_action_view脚本加到触发路径；原有专题、测试、自身、手动触发与全部job/permissions字符串逐字保留。

| 专项 | 原blob | 新blob | 主CI已验证用例 |
|---|---|---|---:|
| 13LD | `9e836e8318e5a1cbd67cb33f145c97fa910d88a4` | `cc15f80ff0f308dbb095d0c2bc2a0d2e09ce843a` | 6 |
| 13LE | `ffb5ab215906e45cc6276412e852f4763d030bf2` | `747b1dd934171a3a2883af38d498b06e76622c43` | 7 |
| 13LF | `adaee8eddabb4511a9b160e4b2379a4cffd87a16` | `da329f7a82144fb25296cfdd95115c88c1fb5aca` | 6 |
| 13LG | `0bae412c89ea3ebc0b411797e4f85f7731a3da4e` | `8e5ef701fe2e51b977614f7338888326a72b590d` | 7 |
| 13LQ | `eb0862c46fcc765a3b317cb8c573c7148c1cc013` | `b0eb6278c4aefd62dbdd7ed84ca161b8f803ffb2` | 9 |
| 13LN | `9242ee93ab41b64ad62db6964c50b6226b37a661` | `324dfe9d2e6e845bb593aa4942fd3b84f41cc760` | 7 |

13LH、13LJ、13LL、13LM的py_compile，13LT的全13L通配测试及其他运行环境差异，保持原样，未以本体单元测试宣告全专项等价；13KY、13LI等前批未证等价者亦保留。第一批暂排除的13LE、13LN在本轮补齐附加CLI实际证据后转入候选。后续真实发布后预期九专项不再因纯通用state/ledger变更触发，仅为预期，不宣告已节省9次实际运行。尚未实现自动全仓筛选器，不声称106个13系或278个全部审核完成。此次实际新增六组等价审查，不把42/70测试数当科研单元，正式史料数量仍为1804。全部发布合同与回退门禁同§3，含精确父CI全部成功及新HEAD真实自触发、主CI、后续状态变化验证。

## 5. 第三批：同结构六专项，累计十五组

精确正式父HEAD 42e3c75cb4ecb0e732433edc62dd868ca9bc34db，上一候选 d118d71f558744d5a2a1dd6dfc2258e2fc486d2e 未发布。本轮按实际run清单批量读取14个13M系列workflow的权限、事件、全部run命令、路径条件及额外步骤。六个候选逐项读取CLI、check、真实数据入口和完整测试。前一主CI48228784320/job148047058918日志中六模块41/41成功，均有以同一当前数据执行相同check的正向测试，不涉及额外图像原件重取。13MS/13MN/13MW读取共同registry manifest，主CI直接及同一测试函数覆盖，continuity也覆盖manifest变更；不把此通用对象重新加入历史专项触发。13MW附加registry CLI已在主CI与continuity直接调用。13MS新增13MQ证据触发，13MM补13MJ前证路径，13MX原未含自身workflow路径本次补齐。各专项所有执行步骤和权限保持字节相等。13ML、13MJ、13MK没有在此批证明独立CLI完整覆盖，13MP、13MQ、13MT、13MU、13MV有附加CLI链、13MR附加模块或更多依赖，暂不动。14个实际审查对象中6组进入候选，8组保留；不因相同命令形态直接准入。

| 专项 | 原blob | 新blob | 主CI实测用例 |
|---|---|---|---:|
| 13MX | `0465a0abeb201688742ec185176f5e5d6fe0c1dc` | `449ddf64cff648621533c0abd1a535eb9e3983d6` | 4 |
| 13MS | `8d492bacc0e4ccbafe1dd7580a2b4a9b1d5fcd10` | `9ff52222f156e7b23f1bd65a7dd9ea8a52869fae` | 6 |
| 13MO | `7804774683b22b382fac69de371416e9804f7e12` | `0a6bbfb6de8b9460ebb5fc2335ab2a5cae65f309` | 10 |
| 13MN | `1095d206a6b6e6253fbed5500d8e7aae26f12d82` | `2b3257f477fdc7504b3542b8f37347c4ee0b42ba` | 8 |
| 13MM | `c3d2627f6c83a47e9722a939bcf3916ee2f14c52` | `f30dae4dbf5f9202833cfcff701c38f9d94c2a7e` | 7 |
| 13MW | `fd6530d265bf3c28292ca5d74b8500a4fbc55662` | `53f3f53528d34d0e8714fa33d17c2d2ba9b2bc2c` | 6 |

累计15个专项本体、111项测试，预期纯通用state/ledger更新时减少15次重复run（需真实验证），非当前实际节省数。现有read-only工具 scripts/audit-tianwen-workflow-dependencies-r1.py blob cb5dffc80b306347d47e52c79abdad1054a3a24f 已实现YAML全仓静态依赖盘点，固定历史baseline bfb9ddd3e3f3ce4228c5819eae6d15772193262e（1097 workflows/285 observed push runs），不能把该历史快照作为当前1118文件/278次run事实。复用其静态筛选思路，当前批实际已实现批量远端分类，不另造相同盘点器；全仓动态自动等价判定仍未完成，语义等价需审查代码及日志。父主CI最新 in_progress/null，尚未移动正式分支；不把候选Git对象当已发布。遵守§3验收/回退；无新增历史史料/风险/算法。工程优化仅为研究吞吐服务，不替代早期紫微及宋元日干主线。
