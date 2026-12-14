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

## 6. 第四批：六个附加CLI链的等价复核、父验收及受控小批构建（2026-12-09）

正式父HEAD `0cb3c577936ff4a8d3b791b1ba3955614e443da4`，tree `c4629033536ed4656b052cc92e3899c1cff32242`。前一正式史料HEAD 42e3c75cb4ecb0e732433edc62dd868ca9bc34db 的278/278 push runs已成功，主CI job148052636809全量6317 tests、4 skipped；本次正式父HEAD的32/32 push runs已成功，主CI run48233121657/job148061598280实际日志为6317 tests in 526.786s、OK(skipped=4)。此前十五项自身变化触发成功；尚未以真实纯state/ledger准入事务证明十五项节省。

续接同一未变HEAD的逐项审查，13ML同一verify及真实输入由正向测试覆盖，13BJ依赖由主CI直接CLI及18项测试覆盖。13MP依赖13MO；13MQ依赖13MR、13MO、13MP；13MT依赖13MR、13MS；13MU依赖13MT；13MV依赖13MU。逐项比对实际CLI、正向测试数据与check/verify函数，复核精确父主CI日志中各本体和依赖的实际成功。13MO 10、13MR 6、13MS provenance 6均成功；13MP、13MQ、13MU的可选原始ZIP/PDF像素复验分别跳过1项，不把未供给原件的条件分支宣称为实际复验。专项既有CLI不传这些可选参数，故此处只认定原有默认元数据断言等价，不取消手动触发、来源重取工作流或原件复验义务。13MJ、13MK独立顶层断言未证明完整等价，继续保留；其他未逐项证明的专项保持原样。

| 专项 | 原blob | 新blob | 父主CI本体成功/跳过 |
|---|---|---|---:|
| 13ML | `6eeb1400410ef8a27923d3a80c8b2105b0abadf2` | `76f57b14a1e721ad9e923fe077e1bc9b4ffaf51c` | 6/0 |
| 13MP | `3aabde372411fe05516bd8f9f776871e01860b2f` | `0f84b784955cc609480ca5f9ca25c6eb5978d223` | 8/1 |
| 13MQ | `c8f70861c4886fa0aefdd8ff7216a5fbbb82cbbe` | `175bd4d0dabd6e22e86df93cb4d7c6f0988490ef` | 7/1 |
| 13MT | `d31f772dfb48d7cb44e6b6414a9878cae73a9b57` | `eb02577e2bf2b779e9dce56ebf443cf1826f74eb` | 6/0 |
| 13MU | `802884fb327bd5514c7c7b38efdd11ed03562108` | `eef0b57ed0240986fe766a6d60f754fac83541d3` | 6/1 |
| 13MV | `a19177dc3c9035d996b2c3f3b96c4cbf413c6e4c` | `ac5cdb5fd659630bfc7ad60af483d671ad126d50` | 9/0 |

实际按三项+三项拆分构建，精确树校验全部新增专题证据/依赖路径存在；各工作流仅移除4个通用state/ledger触发路径，新增直接证据、CLI与测试触发路径。workflow_dispatch及其后全部执行步骤/权限字符串逐字不变。中间tree 4bb36a40cbbade6466f29e8e0458e2888abc7514，六专项合并tree 39a26e507ed40b653d13cad85d3a0a546d48e112。累计21专项，既有测试覆盖153项成功、另3项条件跳过（仅本体计数，依赖不重复）。这是预计减少21次重复专项run的候选边界，而非已测得节约数；下一正式准入事务验证实际触发差异，不能由纯workflow变更的32项run与上一正式史料278项直接相减。父验收全部成功，复核分支后按非force和expected_sha发布，精确新HEAD须检查六专项自身触发、主CI，并按§3处理回退。未修改权威对象、算法、P0、史料与图谱，不声称历史研究新增。工具调用上限纠偏为受控小批次构建和紧凑结果，不因批量限制放宽门禁。下一步回归独立早期紫微及宋元日干实证，必要时在下一正式史料准入检查优化真实收益。有效工程候选六项，正式验收以新HEAD为准。


## 2026-12-14｜正式准入实际扇出收敛与13IU后续门禁

实际正式父 a0828753946abf64ee571371e7813b2d72fec0e9 / tree 43fb58970ff105533e1f91843d2e32487e899bc7，与上一预检tree完全相同，state1.1707.0、1991来源/392分片、Matrix222/222、graph819/581、69 OPEN五P0、core CLOSED。林开准入独立[continuity run49216537651](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/49216537651) job151408169469 success，实际SHARDED bootstrap同HEAD，逻辑ledger ec0014d4b607a89f08d6da2f74ad7bfff4c6f17e /5520405 bytes，63风险、26上下文通过，view6748 bytes；实际post-admission query如下：

```json
{"query_id":"15ff-r11-linkai-mingwenhai-admission-20261214-post-admission","checkpoint_id":"TW-CHECKPOINT-15FF-R11-LINKAI-MINGWENHAI-ADMISSION-20261214","request_blob_sha":"49e273593052f96f8d7c53388e8e15d8069dc91b","registry_manifest_blob_sha":"14edbf5580ecc06c1b29fb32ff2ebea6826ac389","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":393,"records":1991,"matching_files":3,"per_term_matching_files":{"明文海":2,"SK3310":1,"1l9hk4ydpgykq":1,"905284":0,"宋劉太常":1,"宋刘太常":0,"郭萬程":1,"郭万程":0,"郭萬桯":0,"皇祐進士林開":0,"皇佑进士林开":0,"林開":1,"林开":1,"五命秘訣":0,"五命秘诀":1,"福清縣志":0,"福清县志":0,"312001082548":0,"52426":0,"NA05240":0,"1m76wgf15tvz8":0,"624247":0},"hits":[{"path":"docs/research/TIANWEN-15CO-SONG-ZHU-DOUNAN-OUYANG-SHOUDAO-SOURCE-SHARD-R1.json","blob_sha":"cfbe1147def38b2bd340d59611c34902b4a6f8c9","terms":["林開"]},{"path":"docs/research/TIANWEN-15FF-R11-TONGXUAN-TANMINGBIAN-SOURCE-SHARD-R1.json","blob_sha":"1dd15396bb5966fadee43df9e57f7a682ad718af","terms":["明文海"]},{"path":"docs/research/TIANWEN-15FF-R11-LINKAI-MINGWENHAI-CANDIDATE-SHARD-R1.json","blob_sha":"69f93e8a348d8c7a5950417eca742ff7882e0b77","terms":["明文海","SK3310","1l9hk4ydpgykq","宋劉太常","郭萬程","林开","五命秘诀"]}],"truncated":false}
```

**实际扇出对照，不重复计12月9日候选。** 同一repo、push事件、精确HEAD、100条/页分页1–3，按实际workflow path去重：42e3c75cb4ecb0e732433edc62dd868ca9bc34db 278，34cef6e1ff021a2599f441ff0e0e79edc59a2043 257（257 success），当前HEAD初见256后来257，末次检查246 success/11 in_progress/0 failure，主CI49216537688仍运行。当前与上一正式准入的257路径集合完全相等；对12月9日278集合差为以下21条，无新路径：

- `.github/workflows/verify-tianwen-13kq-daily-limit-rounding.yml`
- `.github/workflows/verify-tianwen-13mx-facsimile-crosswalk.yml`
- `.github/workflows/verify-tianwen-13ml-g893-original-folio-seam.yml`
- `.github/workflows/verify-tianwen-13le-naaj-original-p6.yml`
- `.github/workflows/verify-tianwen-13mu-three-lane-source-crosswalk.yml`
- `.github/workflows/verify-tianwen-13lc-siku-chronology.yml`
- `.github/workflows/verify-tianwen-13mp-g893-archive-pixel-replay.yml`
- `.github/workflows/verify-tianwen-13ln-naaj-p7-native-source.yml`
- `.github/workflows/verify-tianwen-13lb-cadal-siku-native.yml`
- `.github/workflows/verify-tianwen-13ms-zhou-original-provenance.yml`
- `.github/workflows/verify-tianwen-13mq-g893-zhou-d15-second-lane.yml`
- `.github/workflows/verify-tianwen-13mo-g893-paired-source-comparison.yml`
- `.github/workflows/verify-tianwen-13lg-naaj-book10-native.yml`
- `.github/workflows/verify-tianwen-13mn-g893-original-three-day-lane.yml`
- `.github/workflows/verify-tianwen-13ld-naaj-mingshi-juan35-source-route.yml`
- `.github/workflows/verify-tianwen-13mt-renderer-digest-closure.yml`
- `.github/workflows/verify-tianwen-13lq-bsb-firstparty-iiif.yml`
- `.github/workflows/verify-tianwen-13lf-naaj-2810037-scope.yml`
- `.github/workflows/verify-tianwen-13mm-goryeosa-d16-received-print-gate.yml`
- `.github/workflows/verify-tianwen-13mv-dayzero-recurrence.yml`
- `.github/workflows/verify-tianwen-13mw-naaj-2022-catalog.yml`

实际减少21/278=7.5539568%独立run数；不把路径集合差推成等比例耗时节省，也不把所有剩余专项视为可省略。当前workflow tree1120条目；样本12GY明确含state通用触发及三个中央验证器、内嵌专题断言，不能自动删掉。前一正式HEAD主CI [49210134138](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/49210134138) job151387671497实际全量6321项、4 skip、835.879秒，OK；日志13IU 10/10、13IR 4/4。当前13IU独立run49216535556、13IR run49216535753成功。不是当前主CI已通过的证据。

**下一有限试点保持未发布。** 复核12月11日既有13IU候选（不冒称首次发现）workflow6d5eb3aca7f4421588e1da2c780c5372be2f8552及13IU CLI c3e4bda65a8eed08389f01dc3b16ddfb98960031、13IR CLI e688493e02f7ed556d1329d6b2c6d925892c6538；测试b748f282589f4d85b121afca545a372f54a5bf35、a24e782920ce79f49186b4ba9ac95544254a8fa7，实际test_genuine/test_current_active_controls直接检查check(load())的当前数据。13IU读不可变前序 docs/research/TIANWEN-13IT-GK5553-5554-HERITAGE-COPY-CROSSWALK-R1.json（证据记录SHA1971191f8717bf6beaf5d26340e295d160c50df9），13IR读 docs/research/TIANWEN-13IR-P0-ACTIVE-FIELD-CONTROL-RECONCILIATION-R1.json，两者均读当前state/ledger并使用 scripts/_tianwen_historical_action_r1.py。若后续正式试点，保留原job、Python3.12、read权限、bootstrap、CLI、测试、workflow_dispatch和本体路径；另补13IT/13IR证据、13IR脚本和测试、helper、scripts/project-context-r2.py、主CI定义及必要运行配置的触发；只在当前主CI实证14项及必需检查合同核实后考虑缩减4个全局state/ledger触发。不取消P0检查，不碰其余未证等价工作流，双真实案例验证、失败前向恢复。未修改任何workflow。本轮以治理收据和确切未决门禁为新增，不复算或重登记既有《捷览》/林开材料。

**研究查重前置门执行。** 当前research tree 3c1d4e0f5423e4588152b3d72128c16945e9a92d（2860条目），按JIELAN/ANHUI/XINYITANG/SHIXINGJI筛选并核紫微史纲相关段落，15AN、15AO和既有R11馆藏/编辑层控制已覆盖子4051、安徽博物院、2020普查ISBN及现代转录相依性，不新增重复史料。实际尝试国家古籍普查入口 https://gjpc.nlc.cn/xlsworkbench/publish 仍无法访问；科学史所公开导航 https://ihns.cas.cn/njgsz/zcbm/lytsg/zydh/sjkdh/zwdj/202303/t20230322_6705925.html l104–120仅说明字段及公开入口，不提供目标登记项。未得新《捷览》馆号或古叶，不计研究增量，不新增来源。新宋元日干直接术式本轮未取得，保持独立研究主线。未达常规15单元；优先解决验收阻塞而非重复内容，当前不再发布新的权威变更。可靠耗时未知。全部正式统计及排盘CLOSED不变，TRANSMISSION_IMPACT=NONE。


## 2026-12-14｜无关文档触发四项专项与13IU有限路径优化

实际父HEAD 187d7993a35b08c8b02e552e15ec6f3b76430e43 / tree d820238adac4d10278d3f6026253fb26dbe6d578：精确17/17 push runs success；主CI run49217251912/job151410449824实际日志全量6321 tests in 530.157s、OK(skipped=4)。前一正式准入a0828753946abf64ee571371e7813b2d72fec0e9已独立continuity成功，主CI49216537688最后一次仍运行；不冒称其最终验收。当前父只改既有工程回执，六权威不变。分支protected=false、rulesets=[]，不修改任何保护/必需检查配置。

当前纯工程文档提交实际触发16个无路径过滤的旧专项和主CI。对四项GS/GV/GW/GZ核对主CI直接CLI、测试、当前原图绑定JSON及其显式依赖；实际成功测试分别6、7、7、9，共29项。13GS/GW/GZ独立job额外产物、输出参数及GZ日志面板仍完整保留，非同一输出合同；仅将其自动触发限于专题、依赖、脚本、测试、主CI定义、运行配置及自身变化，非相关提交不再自动重复生成图像。13HB含官方原图重新下载及像素复验，保持原触发；其余11项未证明可缩减，保持原样。四项原始blob与触发如下：

- 13GS `01e1352cc14ee635ab48e9e865d131d441224a2c`，主CI 6/0；`docs/research/TIANWEN-13GS-*`、`docs/research/TIANWEN-13GR-*`、`docs/research/TIANWEN-13GQ-*`、`scripts/verify-tianwen-13gs-original-column-geometry.py`、`tests/test_tianwen_13gs*`、`.github/workflows/verify-tianwen-13gs-original-geometry.yml`、`.github/workflows/ci.yml`、`pyproject.toml`。
- 13GV `b0904e129bd3e2ec994a51eac7ce7aa7b93d11ec`，主CI 7/0；`docs/research/TIANWEN-13GV-*`、`docs/research/TIANWEN-13GS-*`、`docs/research/TIANWEN-13GR-*`、`docs/research/TIANWEN-13GQ-*`、`scripts/verify-tianwen-13gv-day14-heading-scope.py`、`tests/test_tianwen_13gv*`、`.github/workflows/verify-tianwen-13gv-dayheading.yml`、`.github/workflows/ci.yml`、`pyproject.toml`。
- 13GW `abd10712dfaf8750c875ac2455f51fa820ba811c`，主CI 7/0；`docs/research/TIANWEN-13GW-*`、`docs/research/TIANWEN-13GV-*`、`docs/research/TIANWEN-13GS-*`、`docs/research/TIANWEN-13GQ-*`、`scripts/verify-tianwen-13gw-paired-column-headings.py`、`tests/test_tianwen_13gw*`、`.github/workflows/verify-tianwen-13gw-paired-headings.yml`、`.github/workflows/ci.yml`、`pyproject.toml`。
- 13GZ `bafb880df2c3415391df4a96d293b820d21dcab4`，主CI 9/0；`docs/research/TIANWEN-13GZ-*`、`docs/research/TIANWEN-13GQ-*`、`docs/research/TIANWEN-13GR-*`、`docs/research/TIANWEN-13GS-*`、`docs/research/TIANWEN-13GW-*`、`docs/research/TIANWEN-13GY-*`、`scripts/verify-tianwen-13gz-native-segmentation.py`、`tests/test_tianwen_13gz*`、`.github/workflows/verify-tianwen-13gz-d14-original-tiles.yml`、`.github/workflows/ci.yml`、`pyproject.toml`。

13IU此前候选本轮核对实际父主CI全量13IU 10/10与13IR 4/4真实正向及反例通过；该专项原blob `6d5eb3aca7f4421588e1da2c780c5372be2f8552`，原脚本c3e4bda65a8eed08389f01dc3b16ddfb98960031、依赖13IR e688493e02f7ed556d1329d6b2c6d925892c6538、共享helper及13IT/13IR固定证据。移除四条通用state/ledger自动触发，新增`docs/research/TIANWEN-13IT-*`、`docs/research/TIANWEN-13IR-*`、`scripts/verify-tianwen-13ir-active-field-control.py`、`tests/test_tianwen_13ir_active_field_control.py`、`scripts/_tianwen_historical_action_r1.py`、`scripts/project-context-r2.py`、`.github/workflows/ci.yml`、`pyproject.toml`。state/ledger变更仍由无路径过滤的主CI全量同函数及既有独立连续性检查约束；不是取消P0检查。所有五项workflow_dispatch及其后完整权限、job、安装、CLI、artifact步骤字节不变。仅五个workflow与本说明变化，不改权威状态、视图、源注册表、图谱、未决事项、算法或预测。五项工程优化，不计新史料。按§3原子发布，真实新HEAD自身触发与主CI必须验收，后续真实无关文档或正式state/ledger变化验证各项减少次数；失败或遗漏前向恢复原触发。现阶段只预计减少4个无关文档触发和5个正式无关state/ledger触发（与已有21项不重计），不宣称已实测。后续回到独立早期紫微与宋元日干研究主线。
