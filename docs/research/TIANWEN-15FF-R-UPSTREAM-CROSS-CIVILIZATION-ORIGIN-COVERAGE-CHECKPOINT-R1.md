# 天问15FF-R｜第一阶段验收前的上游跨文明源流覆盖复核（2026-11-27，未结项）

## 1. 恢复及边界

精确基线 HEAD c23b7ababd3b81eeb05a0e140d47f9462db813da，tree 5a8d17547ebe0792ca823220f6d0f81120d33c3d。20项已触发 Actions 均 success，未见 verify-research-omission-continuity，不能使用 R2 快路径；逐一解析六个权威 Git blob（树中合计8,925,344字节），绑定6/6，复核五P0及58未决，Matrix222/222，647+841=1488来源/276分片，图819/581。R2视图紧凑JSON 3567字符；不是平台上下文余量测量。执行瑕疵：R1/R2正文、issue history一度未经足够字段限制输出并遭截断；后续仅投影必要字段，不把截断作原文已读。没有新的来源登记或历史结论。

用户确认初衷为追溯核心技术的源头，不是以某祖师/书名/国境为终点；宽度优先与独立双系统不变。上轮[15FF-Q](TIANWEN-15FF-Q-CORE-RULE-PASSAGE-CROSSWALK-CHECKPOINT-R1.md)为非终验的第三/第四门槛复评，已有11 SOURCE_INSUFFICIENT缺口索引仍有效。本轮新增一个独立P1而非覆盖其他未决事项。

## 2. 既有证据与结构性盲区

复读双史纲和图册：紫微史纲前史已有杜牧、《百中经》、P.4071和1430/1441题名、1581《捷览》；四柱史纲已有隋《五行大义》、唐吕才/李虚中、宋命书和四柱实例。13ZW的P.4071馆目列f.2r五星行度宫宿、f.2v十一曜见生及《聿廝經》《五星經》征引；14S直接影像定位 f.1r出生字段、f.1v–2v 星曜/宫宿、f.8r开宝题记。不能把十一曜黄道宫同十四主星斗数、三组干支加时支同完整子平时柱混同。既有赵江红2023星平合参摘要及15T机械证据表是候选路径而非祖源裁决。现代南亚传播单元15FD/15FE与古代输入方向不同。图谱全体819节点中以有限字面词检索发现P.4071及日本宿曜等导航；不据关键词结果断言全库没有其他古代文献。根源库单独搜索不代表全库，待R2.1真实全量查重。

| 上游轴 | 紫微待证 | 子平待证 | 入手顺序 |
|---|---|---|---|
| 中国本土历法、星官、干支五行、禄命 | 北斗/南斗、五行局、月时安命、四化形成 | 年本/纳音至日主/月令、十神及起运 | 复用既有隋唐宋明原证，逐机制而非术名 |
| 南亚、印度及南印度 | Jyotiṣa十二宫、宫义/宫序、强弱、运期、方盘图式；南印度特异性须独立证明 | 仅在有日期及技术输入链时记录可能借用，不能将出生时间共用当四柱同源 | 梵文/地域版本、年代、图形与算法；Yavanajātaka、Bṛhajjātaka为待核线索 |
| 希腊化星学 | 宫位、星体状态、角宫与三角结构是否经其他文明进入中国 | 只追有具体机制的跨术关系 | 原文及版本、区别共同祖源与直接借用 |
| 伊朗、中亚及佛教译经网络 | 十二宫、十一曜、术语翻译及实际命例 | 星命与禄命并用及影响边界 | 先追P.4071所引《聿廝經》及候选《宿曜經》《七曜攘災訣》，比较载体、语种与传播方向 |
| 唐宋至明的中国中介 | 宿曜、七政四余、十八飞星、星平合参、明刊十四主星之间的关系 | 宋元子平与相邻星命实践分立 | 区别原页、后出传文、现代解释，逐项找同机制及反例 |

以上候选仅为检索/覆盖框架，未直接取得或校核新的梵文、希腊文、波斯文古籍，不声称其确定年代、作者或传承。比较须区别宫位数/宫义排列/宫位输入、真实天体位置/符号安星、行星周期/十年大限、三角几何/实际推算法、方形绘图/布局历史；这些相似不得单独建强边。南印度来源需要排除广泛印度传统、希腊化共同来源、伊朗中介及独立发展等替代解释。若证据指向更早地区/体系再拓展，不预设传播链。

## 3. 后续与上下文验证

新增 TW-OPEN-0059 OPEN P1；保持原58事项及全部五P0不变。当前 checkpoint TW-CHECKPOINT-15FF-R-UPSTREAM-ORIGIN-20261127，同提交设置R2.1查询；查重仅字面匹配，需读取成功日志并核对请求、manifest、范围、逐词计数和truncated，语义去重另行判断。若无成功日志不得视为零命中。未完成广度第一阶段验收；下一步先完成上游证据导航与已有Q缺口风险交叉复核，再决定四门槛是否满足。独立双纲、CLOSED确定性排盘、零算法重开/候选坍缩/AI预测不变。无新增来源/节点/边，transmission_impact=NONE。新HEAD CI待验证。


## 4. 15FF-R2｜上游原文定位及真实查询验收（2026-11-27，候选未准入）

恢复基线 47b36fbbbe7dd218744f94968bb66d95061e1bdd；tree 0a093a9362b174f440525305fb139069effc1b35；R2六绑定吻合，4943字节，五P0均保留。精确HEAD连续性检查 [45998779815](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/45998779815)，job140504808241成功；59风险及前一58项历史保留、62遗漏测试与7上下文测试成功。全库查询实际结果见下（日志留存期不作唯一交接）。Actions动态分页初次总数282、返回283，期间仍有运行中和排队项，不能据此宣称全检查通过。协议未变化，当前操作复用本对话已读约束；大状态与ledger仅在原子更新时读取。未测实际对话token余量。

验证程序 blob 3387254ce53ec0a1f1a3b779291e0c40997bf190；query结果（原始JSON字段保留）：

```json
{
  "query_id": "15FF-R-upstream-origin-coverage",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R-UPSTREAM-ORIGIN-20261127",
  "request_blob_sha": "eb6e9c50b413fbd064793c5fccd069f351077c68",
  "registry_manifest_blob_sha": "d5081119bedd4afa0324a7eec36bc5b1ce4372c3",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 277,
  "records": 1488,
  "matching_files": 3,
  "per_term_matching_files": {
    "宿曜": 1,
    "聿廝": 0,
    "聿斯": 1,
    "都利": 0,
    "七曜攘災": 0,
    "七曜攘灾": 0,
    "Yavanajataka": 0,
    "Yavanajātaka": 0,
    "Bṛhajjātaka": 0,
    "Brihat Jataka": 0,
    "Jyotiṣa": 0,
    "Jyotisha": 0,
    "Kotyk": 1,
    "Hellenistic": 0,
    "Indo-Iranian": 0,
    "印度占星": 0,
    "波斯占星": 0,
    "南印度": 0,
    "Mak 2014": 1,
    "星平合参": 1
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-13ZW-TANG-SONG-NATAL-SOURCE-SHARD-R1.json",
      "blob_sha": "35ba14024d22fd90c948bb5daf37c4dbc2710773",
      "terms": [
        "聿斯",
        "Mak 2014"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15I-SONG-BREADTH-SECONDARY-SCHOLARSHIP-SOURCE-SHARD-R1.json",
      "blob_sha": "eb40a0d6fc9608b0e0bdd896d18d2f4170e67247",
      "terms": [
        "星平合参"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CW-JAPAN-SUKUYO-SOURCE-SHARD-R1.json",
      "blob_sha": "0053175920498a025e5cfa90856bd061151620f3",
      "terms": [
        "宿曜",
        "Kotyk"
      ]
    }
  ],
  "truncated": false
}
```

三命中分片均实际读取：13ZW复用 Mak 2014《聿斯经》及P.4071馆目/研究；15I复用赵江红2023星平合参摘要；15CW复用 Kotyk 2018 **日本佛教宿曜研究**，并非另文2018 Sino-Platonic Papers 282。宿曜等并不意味着已经登记全部T1299/T1308；最初检索对书名末字「訣／決」、经号、刊名和异体仍需补充，不能以零命中准入。

### 唐代传本文献与后世斗数十二宫比较

SAT电子大藏经 T21n1308 p0427c08–p0428a15（[正文](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1308_%2C01)）实际可见《七曜攘災決》七曜旁通表。按传文表的相对顺序提取标签（词义概括，不复制判断正文）：命、财、兄弟、田宅、男女、僮仆、妻妾、疾病、迁移、官位、福相、困穷；下段妻妾→夫妻、疾病→病厄、困穷→祸害，须保留同文语词差别。此为大正藏电子传文C，非唐原叶；不得直接断定所有段落同一年代。CBETA T1308_002直开未见检索所示本命宫句（动态加载），不作重复独立见证。T1299 SAT检索能定位黄道十二宫的说法，直开未复得目标句，保留候选。

| 比较维度 | T1308七曜表 | 通行紫微斗数（现有史纲/产品导航，非所有古本） |
|---|---|---|
| 起始与顺序 | 1命、2财、3兄弟、4田宅、5男女 | 1命、2兄弟、3夫妻、4子女、5财帛 |
| 疾病、迁移、官位 | 8、9、10 | 6、7、9 |
| 福相与末位 | 11福相、12困穷/祸害 | 11福德、12父母 |
| 星曜输入 | 日月五星、九执/七曜临宫表 | 十四主星及辅曜依出生历法字段安置 |

宫义部分重合而排列与输入机制不同；不能由相似语词断定抄传。亦不能把黄道十二星座、相对命宫十二人生领域和中国十二地支直接等同。

Kotyk 2018《The Sinicization of Indo-Iranian Astrology in Medieval China》（[原刊PDF](https://sino-platonic.org/complete/spp282_Indo-Iranian_Astrology_China.pdf)）文字检索与印页26–28截图实核：图3把宿、黄道与节气对照；图4为作者依据T1308重绘的圆盘，图内列星座、宫义、七曜和地支；印页28论中国星命以太阳与时辰排定宫位，与依纬度/升度计算的古典上升点区别。作者印页25将T1308编纂置806–865，另述都利聿斯经译785–805及不同伊朗路线；均是现代学术论证C，不能当作唐代实物年或紫微祖源裁决。图4是现代重绘、非唐原图。由此可设可检验中间机制，而非假定南印度直传。Mak 2015印度佛教星学传播论文与2013 Yavanajātaka年代修订论文暂仅机构书目/摘要线索，DOAJ直开403、期刊robots阻挡；不固定该梵文作品首作年代。新增候选均待精确二轮全库查重及语义核对，未注册新来源，未建边。

后续优先对T1308卷下 p0452b、T1299 p0387a26–b02原页/版本及既有Mak 2014全文页核；并补梵文及南印度特异图式，比较宫序与安命输入而非外形。四柱仅记录同场禄命/星命的知识环境，不因宫位证据更改四柱源流。TW-OPEN-0059 OPEN，五P0不变；保持第一阶段未验收、Matrix222/222、1488来源/276片、819/581图谱、59未决、核心CLOSED。transmission_impact=NONE。


## 5. 15FF-R3｜全库别名查询回收、传文年代分层及梵文宫序对读（2026-11-27，未结项）

本轮重新恢复 HEAD `a6348ba4ab4c48f50ff2504cb9323e8b52d3e652`、tree `649f68713198673afe5c23d0e31334befcd8a88d`，R2六绑定一致；精确HEAD连续性CI [45999562246](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/45999562246) job 140507425917 success，62遗漏测试与7 R2测试通过。完整分页观察285个不同run，275 success、10 in_progress、无已知失败；非全绿。R2恢复文件4594字节（tree报告），全部五P0复阅，未改语义权威文件。启动阶段输出曾过量展开R1/R2正文及首100条Actions，属可避免的上下文开销，后续应仅输出白名单、分页聚合；不据此推断实际token窗口。

### 已回收的精确第二轮查询（取自上述job日志）

验证程序 blob 3387254ce53ec0a1f1a3b779291e0c40997bf190；查询请求、manifest、checkpoint均核对；如下为完整结果，不把字面未命中当作语义缺席。

```json
{
  "query_id": "15FF-R2-ancient-astrology-exact-aliases",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R-SINO-IRANIAN-HOUSES-20261127",
  "request_blob_sha": "15f76a4c2578f9e0ba7b0a5f5452fc85f2e7dc14",
  "registry_manifest_blob_sha": "d5081119bedd4afa0324a7eec36bc5b1ce4372c3",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 277,
  "records": 1488,
  "matching_files": 3,
  "per_term_matching_files": {
    "T1308": 0,
    "T21n1308": 0,
    "七曜攘災決": 0,
    "七曜攘灾决": 0,
    "七曜攘災訣": 0,
    "七曜攘灾诀": 0,
    "T1299": 0,
    "宿曜經": 0,
    "宿曜经": 0,
    "spp282": 0,
    "Sinicization of Indo-Iranian Astrology": 0,
    "Kotyk": 1,
    "Transmission of Buddhist Astral Science": 0,
    "Yavanajātaka": 0,
    "Yavanajataka": 0,
    "金俱吒": 0,
    "Dorotheus": 0,
    "都利聿斯": 0,
    "都利聿廝": 0,
    "P.4071": 2
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-13ZW-TANG-SONG-NATAL-SOURCE-SHARD-R1.json",
      "blob_sha": "35ba14024d22fd90c948bb5daf37c4dbc2710773",
      "terms": [
        "P.4071"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14S-NCL-08346-TINGSHI-SOURCE-SHARD-R1.json",
      "blob_sha": "7ab6201cc48ea8a78bca04f62e593c08d85a8c5d",
      "terms": [
        "P.4071"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CW-JAPAN-SUKUYO-SOURCE-SHARD-R1.json",
      "blob_sha": "0053175920498a025e5cfa90856bd061151620f3",
      "terms": [
        "Kotyk"
      ]
    }
  ],
  "truncated": false
}
```

三命中分片已读取：13ZW的P.4071、Mak 2014已有登记；14S仅《桯史》对象及对照引用，不能重复登记P.4071；15CW的Kotyk为2018日本宿曜道论文，与SPP282作品题名/刊物不同。T1308/T1299和SPP282字面查重已完成，准入仍须核对同物异名与具体来源级别；不得把两处电子转录视为两个古代实物。

### 三组传文的技术区别与年代警戒

1. **T1308**：[SAT传文](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1308_%2C01) p0452b03–09 实读（不是原叶）：图包括十二宫及二十八宿分度，白羊为初；以出生时所在宫移充卯时上宫，建立本命宫，其余十一位随人变化；句读与具体运算仍待版本/注疏核定。关键：p0452a29明载日本「長保元年三月五日」（999年为该年号首年，不换算具体日），b10–21另有日本校勘跋语与不同卷题。**不可把卷末这段直接标为806–865年唐代原文**，应先划分正文、附记、校勘及传抄层。p0452a25–26紧邻另一项重要中介证据：破军/午/日、武曲/未巳/土、廉贞/申辰/金、文曲/酉卯/木、禄存/戌寅/水、巨门/丑亥/火、贪狼/子/月；[CBETA同传文](https://cbetaonline.dila.edu.tw/zh/T21n1308_002) 可检索相同位置，非独立古本。七星与七曜和地支配对，既非斗数十四主星安星公式，亦不能径称纯印度原制。日期相邻不等于前段表也可精确定年为999。T1311 p0462a12、26附近北斗本命生年支配对为新增候选对照（[SAT入口](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?key=%E6%9C%AC%E5%91%BD%E6%98%9F&mode=detail&useid=1311_%2C21%2C0462)），暂只定位，不登记原页或强边；并入既有TW-OPEN-0059上游机制查核。
2. **T1299《宿曜经》**：SAT搜索定位p0387a26–b02，但精确页直开失败；[识典K1367卷上](https://www.shidianguji.com/zh/book/K1367/chapter/1kkt2w6oj73fo) 实读电子传文：十二宫为七曜运行分区，十二宫名从狮子开始，分别分配星宿九足，日/月各统六宫，宫与星曜有所属。这里的宫位是黄道星座分区，不能和T1308以本命宫为起点的十二人生领域合并。暂不升级为独立版本物证。
3. **Varāhamihira《Bṛhajjātaka》**：[哥廷根GRETIL梵文电子语料](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhajjAtaka.htm) BJ_01.15–19 实读，2020-07-31 TEI转换，不是古抄本影像。1.15十二领域依次概括身体、家财/家族、兄弟、亲属/居处、子、敌、妻、死、善业/福、地位/职业、所得、损失（译义暂定，需核古注）。1.16明确以lagna为参照，1.17–18区分角宫等位置；与T1308上卷十二领域在相对顺序上大体接近，而通行斗数第2兄弟、第3夫妻、第4子女、第5财帛及父母/福德结构显著不同。宫序的相似支持跨文化比较价值，不证明直接借用或独有南印度起源。现有南北印度图式现代说明只能作为候选导航，未取得可定年南印度早期方盘原件；不据现代排版倒推祖源。

**本次研究裁决（暂定）**：将候选证据明确分为黄道分区、从命宫起的十二领域、七曜与北斗本命的配对、出生时移宫算法、十四主星排布五种独立机制。最值得继续的是T1308卷末层次及T1311/道教北斗文献、P.4071与《聿斯经》对照的具体机制；梵文文献与区域方盘须独立取证。下一步：在既有开放检查点内核对新增候选别名（Bṛhajjātaka/Brihat Jataka/GRETIL/Varāhamihira/T1311/北斗七星等），完成版本身份与来源准入，随后按同一提交更新登记、风险/纲要/图谱与R2视图。上一节待领取查询事项已完成，此节为追加证据 checkpoint，不宣告语义批次结项；当前状态文件原焦点的准入工作仍未完成。TW-OPEN-0059 OPEN，全部五P0保留，1488来源/276片、222/222 Matrix、819/581图谱、59未决、确定性核心CLOSED；transmission_impact=NONE（无新边）。第一阶段不终验，不变更排盘。新HEAD CI尚待核查。


## 6. 15FF-R4｜隋代七星本命对应与晚唐外来星学的分轴（2026-11-27，未结项）

恢复基线 `b7d6dcf198918c8bfd2ac93f47dc4fa73962702a`、tree `2bee170e60961d03f314222b1f5d01588c24ddc9`；20个Actions中19 success、1 in_progress，无已知失败；本HEAD无连续性专项验证，按R2回退R1。六权威blob实际取回并JSON解析，绑定6/6；五P0复阅。R3第二轮查询已保存，不重复领取。本轮将待办写回语义状态及台账，纠正旧指针仍显示待领取的情况。大型台账上传因将原有紧凑JSON误展开为4,247,414字符，两次连接中断；分支未移动，恢复原有紧凑编码后成功建立blob，未删历史。该为上下文/传输开销缺陷，非平台token容量测量。

### A. 本土七星本命机制

京都大学人文科学研究所[《五行大義》卷四电子正文](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_04_g.html)北斗七政段引《黃帝斗圖》，实读七星与生年地支；[识典AMNL0019卷四](https://www.shidianguji.com/zh/book/AMNL0019/chapter/1m9z0i479abzn)同样见此对应。两个电子正文不能自动视为两个古代物理见证。作品传统归隋萧吉，所引书名不证明黄帝时代成书。与[CBETA T1308卷二](https://cbetaonline.dila.edu.tw/zh/T21n1308_002) p0452a25–26、[SAT T1308](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1308_%2C01)对读：

| 星名 | 五行大义生年支 | T1308地支/七曜 |
|---|---|---|
| 贪狼 | 子 | 子/月 |
| 巨门 | 丑亥 | 丑亥/火 |
| 禄存 | 寅戌 | 寅戌/水 |
| 文曲 | 卯酉 | 卯酉/木 |
| 廉贞 | 辰申 | 辰申/金 |
| 武曲 | 巳未 | 巳未/土 |
| 破军 | 午 | 午/日 |

7/7对应一致。五行大义后文以天地经、斗魁刚及建指解释子午独属、其余两支共属，并记六十甲子配法与斗领二十八宿；紧接遁甲经的五行分配不能误作T1308七曜表。T1308卷末含长保纪年及后世跋语，不把相邻七星表定年999或806–865。此证本土星名/支属同构与七曜组合，不证直接抄传或斗数安星法同一。斗数七同名星中贪狼、巨门、廉贞、武曲、破军属十四主星，禄存、文曲另属其他星曜。下一步查[CiNii BA71079398](https://ge.nii.ac.jp/ncid/BA71079398)高野山三寶院钞本影印、[NDL古写本影印解题馆目](https://ndlsearch.ndl.go.jp/books/R100000136-I1971149384758468106)，当前未取得原叶。[T1311 梵天火羅九曜](https://cbetaonline.dila.edu.tw/zh-tw/T1311) p0462a祭本命星及图形定位，以及[太上玄靈北斗本命延生經](https://www.shidianguji.com/zh/book/NGJ892411999011335136272/chapter/1lo6unspuqi37)生年支，均为候选导航，非完整原本核校。

### B. 外来星学的具体机制

Kotyk 2017, “Iranian Elements in Late-Tang Buddhist Astrology,” Asia Major 30(1),25–58，[中研院原刊PDF](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf)、[NTU书目](https://dlbs.liberal.ntu.edu.tw/DLMBS/en/search/search_detail.jsp?seq=673625)。不同于SPP282与15CW日本宿曜论文。印页37–39提取文本：据罗睺历表806与宗叡865请来目录论证T1308编纂范围，认为金俱吒署名可疑，并述中国北斗延命信仰与外来星学共存。印页40(PDF index15)截图实核：论《宿曜经》与T1308身体/星宿图、朔望宿配及印度历法转换；区分大正藏28宿与日本所传27宿版本。印页37–38截图超时，限文字证据。[CBC T1308](https://cbc.dila.edu.tw/cbc/text/1045/)为现代归属数据库，不是独立古本。印页41提取文本区分中国365.25度与印度/希腊化360度，仍须原文核校。上述支持分机制研究本土、印度及伊朗成分，不证明紫微直接来自南印度。

### C. 语义状态与下一步

R3第二轮完整查询已回收；根647记录单独查询五行大义相关词命中EXT-WIKISOURCE-WUXING-DAYI-GANHE（卷二干合），不是卷四证据，但作品已登记；manifest路径未命中不作全库无重复。第三轮R2.1请求覆盖24个书名/编号/异名（北斗、五行大义、T1311、Kotyk 2017、梵文、版本馆目）；待全库277文件验证后语义去重，按作品/版次/物件/数字替身分级。未准入新来源，未建图谱边，TW-OPEN-0059仍OPEN，保留全部59事项/五P0、15FF-Q缺口；Matrix222/222，1488来源/276片，819/581图谱，CLOSED排盘核心与紫微/子平独立。transmission_impact=NONE。语义状态1.1584.0，下一步按新查询与原页边界开展来源准入并更新双史纲，第一阶段不终验。新HEAD CI待验。


## 7. 15FF-R5｜卷四图像验证与五项传文准入（2026-11-27，未结项）

恢复 HEAD cc775dfbe4a4667b324679c351b8a8184b4e3fea，tree 6f4abc9778284bdb0ed0ee965cc1bf2fafaa8b84；R2六绑定一致。精确连续性CI [46001197225](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46001197225) job140512969216 success，62遗漏与7R2测试成功；285 Actions 284 success、1 in_progress。五P0复阅。第三轮查询实际记录（验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190）：

```json
{
  "query_id": "15FF-R4-dipper-and-astral-transmission",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R4-DIPPER-NATAL-20261127",
  "request_blob_sha": "cdfd380083c31c9c3fe6b6acfba4006090c46159",
  "registry_manifest_blob_sha": "d5081119bedd4afa0324a7eec36bc5b1ce4372c3",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 277,
  "records": 1488,
  "matching_files": 4,
  "per_term_matching_files": {
    "26571274": 0,
    "五行大義": 3,
    "五行大义": 0,
    "Wuxing dayi": 0,
    "gogyou": 1,
    "黃帝斗圖": 0,
    "黄帝斗图": 0,
    "北斗七星": 0,
    "本命星": 0,
    "T1311": 0,
    "梵天火羅九曜": 0,
    "梵天火罗九曜": 0,
    "北斗本命延生": 0,
    "T1307": 0,
    "延命經": 0,
    "Iranian Elements in Late-Tang Buddhist Astrology": 0,
    "Kotyk": 1,
    "Zokushōsai": 0,
    "Bṛhajjātaka": 0,
    "Brihat Jataka": 0,
    "Varāhamihira": 0,
    "GRETIL": 0,
    "BA71079398": 1,
    "紙背穂久邇": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "五行大義"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json",
      "blob_sha": "06ad0517fc9be40c786cd36ace7d4c14e1add404",
      "terms": [
        "五行大義",
        "gogyou"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CV-JAPAN-WUXING-DAYI-SOURCE-SHARD-R1.json",
      "blob_sha": "b3b3caae930255fc63d814b1469a41a1198f8a89",
      "terms": [
        "五行大義",
        "BA71079398"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CW-JAPAN-SUKUYO-SOURCE-SHARD-R1.json",
      "blob_sha": "0053175920498a025e5cfa90856bd061151620f3",
      "terms": [
        "Kotyk"
      ]
    }
  ],
  "truncated": false
}
```

四命中文件：根卷二干合此前已核；15CU卷五京都传文、1989影印馆目及刊本导航；15CV三宝院卷五、1932影印；15CW Kotyk日本宿曜论文。三分片实际逐条读取。作品相同不重复建作品，卷四独立段落与已登卷二/卷五证据不同。R2第二轮全库别名查询及R4均完整，SPP282与日本宿曜论文不是同篇。依据本轮直接复核及前轮留证，新增五项有限来源，见[分片](TIANWEN-15FF-R-UPSTREAM-ASTRAL-SOURCE-SHARD-R1.json)：京都卷四、SAT T1308、识典K1367宿曜经、GRETIL梵文、Kotyk SPP282。前四为传文、末项现代研究，均不授古物字形权威、不新增传承边。GRETIL表头明确2020-07-31转换及1979第二版，BJ_01.15–16实际复得，印度地域特异性未证。SAT p0427c08及p0452a25–b21实际复得，后者明列长保纪年与享和、文政跋；K1367序分定宿直品实际复得27宿、12黄道分区及每宫九足；SPP282印页28（PDF index29）重新截图，明确作者所述以太阳时辰定升宫与经典升度运算不同；这是现代学说，不是古图。

### 版本范围纠偏与近代印本图像

复用[15CV](TIANWEN-15CV-JAPAN-757-YINYANG-CURRICULUM-1248-WUXING-DAYI-MANUSCRIPT-R1.md)：757日本阴阳生书目、约891书目、三宝院1248校点为已有证据，不能倒推具体段落。和歌山县[正式物件目录](https://wakayama-bunkazai.jp/bunkazai/bunkazai-spot-1201/)重新打开，确认三宝院仅卷五、一帖64丁，早镰仓写本的估计及1248校点；**卷五不能证明卷四北斗段落**。1932影印同为卷五，不是全五卷。日本文化厅[201/8362 指定01763](https://kunishitei.bunka.go.jp/heritage/detail/201/8362)另列五帖、镰仓、元弘三年闰二月智圆相传奥书、1956指定、音羽产业所有；与三宝院一帖不同物。与穂久邇文库1989–90影印的同物关系须查解题及历史所有者，不从相似奥书自动合并。新物件先查重。

[公开扫描 NLC511-023031404016947-25263 第二册](https://upload.wikimedia.org/wikipedia/commons/9/9a/NLC511-023031404016947-25263_%E4%BA%94%E8%A1%8C%E5%A4%A7%E7%BE%A9_%E4%BA%8C.pdf) 实际截图：PDF零基index2版权页，1939年12月初版、1959年10月补印、商务印书馆；index12印页74卷四，第十六论七政，人工辨读从右数第四至第六栏黃帝斗圖引文及相邻文字，贪狼子、巨门丑亥、禄存寅戌、文曲卯酉、廉贞辰申、武曲巳未、破军午可辨，均与京都受读相合。网页提取误把生读作牛、亥作女、辰申间夹巳等，不采用；以所见印页为该近代印本读字证据，不是隋代或镰仓原件；底本、馆藏实物精确绑定和图像字节SHA尚未取得，不准入物理字形权威。index14、15印页76–77为邻段控制。本轮两项目标页截图成功，未保存原PDF或SHA，NLC及五帖目录等待第四轮精确物件查询，不另计来源。CiNii BA71079398直开超时；不将超时记为无书。

已更新紫微史纲/双史图册及语义状态，当前1.1585.0；647+846=1493来源、277分片，819/581图谱、222/222 Matrix、59未决含五P0，核心CLOSED。保留Q不足项与TW-OPEN-0059 OPEN。下一步第四轮物件查询覆盖新manifest；不得以广义1959/出版社命中多寡当语义裁决。未获南印度可定年早期方盘或直传证据，T1311/Kotyk 2017仍候选。第一阶段不终验，transmission_impact=NONE。

## 8. 15FF-R5续｜第四轮全库查重回收、元弘相传本与九曜传文候选复核（2026-11-27，未结项）

基线 HEAD `416ae62354b5a083f24a7dbf48020e19d05ffcba`，tree `aeb7aae09370792670bf44ecb907ac6992cec73f`。R2派生视图六项绑定一致，但初始 exact-HEAD continuity queued，故实际读取、解析六权威blob回退R1，核对222/222、647+846/277、819/581、59未决五P0，均一致；随后[本HEAD连续性CI](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46002841826) job140518585502 success，62遗漏与7 R2测试通过。首次全页Actions复核285个（231 success、37 queued、17 in_progress，无已知失败），不称全绿。R1大state普通读取为空，精确blob恢复成功。此次仍有全库命中语义核对和候选资料获取任务，未将运行状态误认成验收。

第四轮查询结果，验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190：

```json
{
  "query_id": "15FF-R5-wuxing-edition-and-object",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R5-PASSAGE-ADMISSION-20261127",
  "request_blob_sha": "ed4e3188c46e49d6582cfc03a623dce042707a48",
  "registry_manifest_blob_sha": "318b3f3beb9da3590d9656cd17929e303857a551",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 278,
  "records": 1493,
  "matching_files": 13,
  "per_term_matching_files": {
    "1959": 7,
    "NLC511-023031404016947-25263": 0,
    "023031404016947": 0,
    "叢書集成初編": 2,
    "丛书集成初编": 0,
    "商務印書館": 6,
    "201/8362": 0,
    "01763": 0,
    "元弘三年": 0,
    "元弘相伝": 0,
    "穂久邇": 1,
    "穗久邇": 0,
    "音羽産業": 0,
    "BN04262897": 1,
    "000002057459": 0,
    "T1311": 0,
    "梵天火羅九曜": 0,
    "Iranian Elements in Late-Tang Buddhist Astrology": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "商務印書館",
        "1959"
      ]
    },
    {
      "path": "docs/research/MING-DATONG-YEHUOBIAN-12QE-EXTERNAL-SOURCE-REGISTRY-DELTA-R1.json",
      "blob_sha": "498ec4b80bfd7eca14b98b5642d8547ca32038d6",
      "terms": [
        "1959"
      ]
    },
    {
      "path": "docs/research/MING-DATONG-YEHUOBIAN-12TN-MODERN-1959-2012-SOURCE-SHARD-R1.json",
      "blob_sha": "98e868d66dc054f17eb7ac62ee353073fb33a5c7",
      "terms": [
        "1959"
      ]
    },
    {
      "path": "docs/research/MING-DATONG-YEHUOBIAN-12TP-JOURNAL-NDL-SOURCE-SHARD-R1.json",
      "blob_sha": "deca7555ebe14c27c202f26dff45fc33be4f5f70",
      "terms": [
        "1959"
      ]
    },
    {
      "path": "docs/research/MING-DATONG-YEHUOBIAN-12VA-PANG1959-SCHOLARLY-SOURCE-SHARD-R1.json",
      "blob_sha": "1933aedc64503732750d18a64c424d07d65fdd07",
      "terms": [
        "1959"
      ]
    },
    {
      "path": "docs/research/MING-DATONG-YEHUOBIAN-12VQ-MODERN-EDITION-DESCRIPTOR-FIREWALL-SOURCE-SHARD-R1.json",
      "blob_sha": "48d80ebc1f12d5dd3e78e05bd4a07b7c97368291",
      "terms": [
        "1959"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13YZ-NLC511-1936-XING-J45-SOURCE-SHARD-R1.json",
      "blob_sha": "ab2841b5c92634e21a7adbd6bc4b1390c953bd7d",
      "terms": [
        "商務印書館"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15K-WENYUANGE-CATALOG-1935-1937-SOURCE-SHARD-R1.json",
      "blob_sha": "d54229af6ebcf3d2db12f322aae35f917f6a084f",
      "terms": [
        "叢書集成初編",
        "商務印書館"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CC-MINGSHI-YIWENZHI-NLC-SCAN-SOURCE-SHARD-R1.json",
      "blob_sha": "187ac72d8392323dad26ba7ea04fafe7d2bfd5fe",
      "terms": [
        "叢書集成初編",
        "商務印書館"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CH-XINGMING-ZONGKUO-PALACE-DEGREE-AND-ATTRIBUTION-SOURCE-SHARD-R1.json",
      "blob_sha": "a14ec0c934d29c0edd8b2993feb24ea870ce14da",
      "terms": [
        "商務印書館"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CN-SONG-DONG-ZIPING-TAIYIN-SANMING-SOURCE-SHARD-R1.json",
      "blob_sha": "b300d94c60032cfba9b9b9fdd6fce1e16d8c9e1d",
      "terms": [
        "商務印書館"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json",
      "blob_sha": "06ad0517fc9be40c786cd36ace7d4c14e1add404",
      "terms": [
        "穂久邇",
        "BN04262897"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15DJ-TAIWAN-JAPAN-NISHIKAWA-SOURCE-SHARD-R1.json",
      "blob_sha": "d9b1a34c5da42e2888b24bca46781bb190c8e381",
      "terms": [
        "1959"
      ]
    }
  ],
  "truncated": false
}
```

实际读取并解析全部13命中文件（根647条及12个分片）。唯一相关的既有版本馆目为15CU的 EXT-TIANWEN-15CU-NDL-CINII-BN04262897-1989，复用而不重复登记；广义1959、出版社、丛书名命中不指向新增NLC卷四物件，根内卷二亦非卷四。字面查询结果不等于语义全库穷尽，新增异名、馆藏变迁仍需核实。

- [日本国会图书馆联合目录 BN04262897](https://ndlsearch.ndl.go.jp/books/R100000136-I1971149384758468106)实读：1989.12–1990.7汲古书院两册，第一册正文、第二册纸背，穂久邇文库所藏古写本影印；已登记15CU，复用。[NDL本馆第2册](https://ndlsearch.ndl.go.jp/books/R100000002-I000002057459)实读：1990.7、HR511-E143、pid13275615，馆内限定公开，不获得原页、不提出付费或登录申请。书店[ISBN 4762910929](https://www.toho-shoten.co.jp/toho-web/search/detail?bookType=jp&id=4762910929)记穂久邇文库五帖、元弘三年知円相传奥书，与[文化厅01763](https://kunishitei.bunka.go.jp/heritage/detail/201/8362)五帖、镰仓、元弘三年闰二月智円相传奥书、音羽产业所有描述高度相合；书店标第2册1989.12，与NDL 1990.7有差异，日期以对应馆目分层保留。现有证据加强同物候选，仍缺直接所有权/实物连续证据及卷四目标叶，不能合并为已确认同一物；亦不将1333奥书直接当正文抄写年代。1959近代印本与该古写本的底本关系仍未证。
- [SAT T1311 梵天火羅九曜](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&nonum=1&useid=1311_,00,0462)实读首段：一行修述署名与咸通十五年甲午（874）历年记载并存，不能把现存传文整体直接定年一行生前。又见罗睺年龄序列1、10、19等九年间隔，土星2、11、20等，属于另一类岁数九曜分配和攘灾机制，不能混作北斗七星地支本命或斗数十四主星安星。CBETA/SAT为传文校验，不计为两古本；段落年代与原刊图形待核。
- Kotyk 2017 [Asia Major 原刊](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf)实际截图index0/14（印页25/39）：作者明确将T1308视为多源合编，并以罗睺历表806起点及宗叡865请来目录作编纂区间的论证；书在中国实际运用范围不明，日本宿曜道使用的证据不能倒推紫微直接传承。这是现代研究论证，不是古物证据；T1308与T1311的署名及内在年代各自审查。

本节仅在已登记TW-OPEN-0059下追加实读候选与可复验查询结果，尚未准入新source、未新增图节点/边、未作语义状态结项；旧state/ledger当前检查点仍指本文件，前节“第四轮待领取”由本节成功查询回收事实补正。保留全部59未决/五P0、Q不足项及紫微/子平独立、CLOSED产品。下一步从本节直接进行已有候选的准入裁决（T1311、Kotyk 2017、NLC1959印本证据、文化厅物件和NDL特定影印册），核南北印度方盘历史见证与希腊化/伊朗中介具体机制；若有新词/编号，按现有R2.1查询规则执行，不重复领取已保全查询。原页身份未绑定及第一阶段不终验均不变。transmission_impact=NONE。

## 9. 15FF-R6｜九曜行年與北斗本命分離、版本系統新線索（2026-11-27）

基線 HEAD `e76078458de6142f7dec51727b1b36625fb95e55`、tree `9859a5650c38fe354a713257910126d0e32bf42a`。20 Actions（19 success、1 in_progress）；本HEAD無 continuity workflow，按R2回退R1，六原始JSON解析、6/6绑定，五P0及59未决核对。R5 exact 416ae62 continuity成功及第四轮全库278文件/1493来源/13命中已在§8保存；重用不重新查询。新增四来源见[分片](TIANWEN-15FF-R6-UPSTREAM-VERSION-AND-NAVAGRAHA-SOURCE-SHARD-R1.json)，非四件古物。

**T1311机制对读。** [SAT T1311](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&nonum=1&useid=1311_,00,0462) 本轮实际重读首段、行年段、葛仙公礼北斗段及跋：罗睺1/10/19、土2/11/20等九年间隔；另有贪狼子、巨门亥丑、禄存寅戌、文曲卯酉、廉贞辰申、武曲巳未、破军午，七组与《五行大义》卷四及T1308生年支表7/7相合。两套机制在现存传文中共存，却分别按岁数循环和出生年支归属。T1311另引《聿斯经》论罗睺计都及葛仙公礼北斗法；同书共存不证明同一技术、直接抄录、或同一时代。首段874纪年和一行署名并存，末有文治五年（1189）及后世书写校记；不得把整体、个别表、印本年代混同。未核原图与早期独立物证，不引入斗数运行时。

**外来传播研究复核。** [中研院原刊目录](https://www1.ihp.sinica.edu.tw/Publications/AsiaMajor/1047) 的全文链接实际可达 [原刊PDF](https://www1.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf)，截图index0、14（pp25、39）本轮成功。Kotyk 2017 主张T1308多源编纂约806–865，依据罗睺历表起点与宗叡请来目录（注68 T2174A），中国实际使用范围尚不清楚。属现代研究而非独立原件，后续需核目录正文与伊朗术语/天文机制，不推导斗数直传。

**《五行大义》两条版本线。** 新发现中村璋八《日本の仏典に引用された五行大義に就いて》，《密教文化》1960 48–50，[J-STAGE原刊PDF](https://www.jstage.jst.go.jp/article/jeb1947/1960/48-50/1960_48-50_31/_pdf/-char/en)，实际截图index0/1（印页31/32）。p32作者论1699元禄刊本、1799《佚存丛书》、1804许宗彦校刊、1813知不足斋、1897盛氏、1939丛书集成的关系；又区分穂久邇文库元弘五帖、神宫文库模写本，与高野山卷五、天理图书馆1540–41天文钞本、阳明文库转写本的另一候选系谱。此为现代版本学判断；p32原刊图像可见卷五46处异同的作者统计，不是本项目独立重算。1959补印所据1939本与上述刊本链有明确研究入口，但未核实具体近代底本或卷四古写本异文。1958《日本中国学会报》第十集[PDF](https://spc.jst.go.jp/cad/literatures/download/1730) 可检索到同主题正文和奥书图版定位，尚未定位截图页、未准入、不将转写当古本；与1960文的同源关系需核。二文及其他版本名进入第五轮精确查重。日本文化厅01763与NDL本馆第二册馆目本轮再次实读，分别为物件和近代影印册书目证据；既有BN04262897复用。历史所藏与当前所有者连续性仍未证，原页仍未取得。

结论：新增4有限来源，1497总来源/278分片；图819/581，Matrix222/222；59未决含五P0。保留TW-OPEN-0059及15FF-Q缺口；本轮无新图谱边（transmission_impact=NONE），无历史直接祖源裁决，无排盘算法重开。下一步核第五轮查询、中村版本研究及天理/神宫卷四原页，继而南北印度地域证据和伊朗中亚具体中介。不作第一阶段终验。

## 10. 15FF-R7｜版本学复核与南印度方盘的可定年证据入口（2026-11-27）

基线 HEAD `f24c01c50fb88585e74a8fc4e21e81c66d8d379d`、tree `8178f78f15ccffe36730fb74640dd706cf20df69`。R2恢复视图六绑定与真实树一致；精确HEAD[连续性CI](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46004260627) job140523331888 success，62风险测试、7 R2测试通过；首轮分页查询285 Actions中未见已完成失败，但有未完成项，不作全绿宣告。五P0保留。第五轮实际查询（验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190）：

```json
{
  "query_id": "15FF-R6-nakamura-manuscript-lanes",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R6-NAVAGRAHA-AND-EDITION-LANES-20261127",
  "request_blob_sha": "dec398cec5394a85b89b2049ab55e14747219687",
  "registry_manifest_blob_sha": "aa62b2c746e4a6e34a13e4deeb9782f06a305b96",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 279,
  "records": 1497,
  "matching_files": 2,
  "per_term_matching_files": {
    "1699": 2,
    "1799": 1,
    "1960_48-50_31": 0,
    "日本の仏典に引用された": 0,
    "日本の佛典に引用された": 0,
    "中村璋八": 0,
    "Nakamura Shohachi": 0,
    "spc.jst.go.jp/cad/literatures/download/1730": 0,
    "天文鈔本": 0,
    "天文写本": 0,
    "天理図書館": 0,
    "天理圖書館": 0,
    "卜部兼右": 0,
    "神宮文庫": 0,
    "陽明文庫": 0,
    "元弘相傳本": 0,
    "元弘相伝本": 0,
    "佚存叢書": 1
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "1699",
        "1799"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json",
      "blob_sha": "06ad0517fc9be40c786cd36ace7d4c14e1add404",
      "terms": [
        "1699",
        "佚存叢書"
      ]
    }
  ],
  "truncated": false
}
```

全部两命中文件实读并语义核查：根647条中命中为Fozhu编号或《文渊阁书目》1799见证，与《五行大义》版本学论文无关；15CU七项中复用1699元禄馆目及盛氏重雕馆目。新增两篇现代研究，不计为独立古物、亦不将同一作者的两篇文章计为两个独立校勘证据。见[来源分片](TIANWEN-15FF-R7-NAKAMURA-EDITION-STUDIES-SOURCE-SHARD-R1.json)。

**A. 1958版本研究与1960引文研究。** [JST正式论文目录](https://spc.jst.go.jp/cad/literatures/1730)确定中村璋八1958年《五行大義鈔本・版本の傳流とその資料的價値》；[全文PDF](https://spc.jst.go.jp/cad/literatures/download/1730)14页，本轮截图index0–4、12–13（印77–81、89–90）成功，index11超时，文字提取大量乱码，采用人工图像核读。p80作者比较1699元禄校刊本与元弘相传本，区分1799佚存丛书本，论后者较接近元禄刊本而非直接钞古本；p81区分清代许宗彦改订、知不足斋、常州先哲遗书等再刊与1939丛书集成初编，不能当作彼此独立的古代文本投票。pp89–90提到钞本批校、异本夹注以及从日本其他引文判别其可能归属，作者对材料不足的推断明确保留。该版本学分析比简单二分支更复杂，尤其不能把共享异文等同直接父子本。[1960密教文化原刊](https://www.jstage.jst.go.jp/article/jeb1947/1960/48-50/1960_48-50_31/_pdf/-char/ja)截图index0、1（31、32）本轮重新成功：p31记757阴阳生书目及日本历代引用，p32记版本回传、卷五异文46处及1540–41天文钞本。46为作者统计，尚非本项目复算，卷五不能替代卷四目标叶。未获取天理、神宫文库古叶，不将现代文献中的书目转述升级成原件核读。

**B. 南印度方盘分离“图式”“历法输入”“安星”。** [1885 Iyer英译本 Wellcome 馆藏扫描替身](https://upload.wikimedia.org/wikipedia/commons/a/a9/The_Brihat_jataka_of_Varaha_Mihira_%28IA_b2488442x%29.pdf)网页提取题名页为Madras Foster Press 1885、N. Chidambaram Iyer，印页6章一第6颂后的译者注说明南印度使用归于Jaimini的Rasi Chakra，并列十二固定黄道格：顶行双鱼、白羊、金牛、双子；右侧巨蟹、狮子；底行从右往左处女、天秤、天蝎、射手；左侧从下往上摩羯、水瓶。此为译者时代的地域见证候选，不是六世纪梵文原作所画图，也不能因归于Jaimini就认定古代年代。另一[Google扫描替身](https://www.wilbourhall.org/pdfs/the_brihat_jataka_of_varaha_mihira.pdf)同段可提取但顶行首格OCR错写Mesha，提示不能依网页文本定稿；Wellcome PDF截图请求因16MB大小限制失败，另一PDF截图超时。本轮**未实见图像**、未核馆藏号，不准入原页证据。其格固定黄道星座及行星守护，与紫微地支固定宫格的表现相似不等于相同坐标、命宫算法或星曜排布。下一步取得可复核页面及更早地域物证。

**C. 南印度地方文献检索。** [英国图书馆临时目录](https://searcharchives.bl.uk/?f%5Blevel_ssi%5D%5B%5D=%5B40%5D+File&f%5Bmaterial_type_ssi%5D%5B%5D=Archives+and+Manuscripts&f%5Bproject_collections_ssim%5D%5B%5D=Private+Collections+of+Palm-Leaf+Manuscripts+from+the+Tamil+Country&f%5Brelated_places_ssim%5D%5B%5D=India%2C+Asia&f%5Brelated_subjects_ssim%5D%5B%5D=Astrology&per_page=100)实际目录EAP1294/2/33 Stotrapāṭhaṃ，梵文及泰米尔文，1750–1900，27叶、33 TIFF，目录仅称可能包含命盘；EAP1294/2/55 Deśaporuttaṃ 同期、19叶加封叶、23 TIFF，婚配术候选。未见原叶或年代自证，不登记为实见方盘。已开第六轮精确查重，前两项目录、1885英译及中村1976专著等仅候选。继续查实际图像及较早文献，不从晚近形制倒推传入中国时间。

1499总来源/279分片；图819/581、Matrix222/222、59未决五P0。未新增传承边（transmission_impact=NONE），未裁决南印度独有祖源，不重开核心，不终验。保留Q不足项、TW-OPEN-0059及版本未绑定。新HEAD CI待复核。


### 10a. 15FF-R7 延续检查点｜方盘传播方向的反向假说与实物定位（2026-11-27）

基线 HEAD `cf579d12def723403ee9c5639d1b10258308a2af`、tree `f3b6674062df267366bc65f04c0529dc80b8dc9e`。六个权威blob绑定逐项吻合；exact-HEAD continuity run 46005276026 尚 queued，故没有启用R2派生快路径，直接解析六原始JSON，核59 OPEN、五P0、Matrix222/222、根647/扩展852/279分片及图819/581。第六轮全库查询尚未领取，不作未命中断言、不准入来源。本节为既有TW-OPEN-0059的研究候选保全，非新语义状态或结项。

- **Iyer版次物件绑定增强（馆目，不是目标原页）**：[Wellcome第一方目录](https://works.www.wellcomecollection.org/works/afmgm695) 实读 Madras: Foster Press, 1885、N. Chidambaram Iyer、236 pages, x、21 cm、Aryan miscellany、馆内位置 Closed stores AJA.23、Public Domain Mark。可读数字入口存在但工具未返回图像；IA b2488442x 的印页6目标仍未实见，馆目不能替代方盘原图，也不证明与其他扫描为同一实物。EAP1294/2/33 仍目录候选。
- **反向传播候选**：Johannes Thomann 2008, “Square Horoscope Diagrams in Middle Eastern Astrology and Chinese Cosmological Diagrams: Were These Designs Transmitted through the Silk Road?”, pp97–118, [Smithsonian书目](https://www.si.edu/object/siris_sil_922621)，[作者章节网页文本替身](https://www.academia.edu/24379875/The_Journey_of_Maps_and_Images_on_the_Silk_Road)。研究提出西亚方盘可能源于东亚其他占卜图式，并以敦煌Pelliot 2964r十二神运转图、西亚/希腊方盘作比较；目前为网页文本/书目核读，非全部原件复核。BnF[官方专题入口](https://heritage.bnf.fr/france-chine/manuscrits-dunhuang-relatifs-aux-mathematiques-et-lastronomie)列Pelliot chinois 2964，候选[数字对象](https://gallica.bnf.fr/ark:/12148/btv1b8302295m/f3.image.r=pelliot%20chinois%202964)仍待实际原图定位，不能据此判定其就是紫微命盘或定向传播。
- **2026现代论文实际图页核读**：Alexander Jones, “The Horoscope of AD 497 Attributed to Eutocius: Text, Translation, and Commentary”, Occasional Notes on the Ancient Astral Sciences 1, DOI 10.5281/zenodo.18852314，[NYU公开PDF](https://archive.nyu.edu/bitstream/2451/75616/2/Jones%202026%20Horoscope%20of%20AD%20497%20Attributed%20to%20Eutocius.pdf)，实际截图 index0,18,34,35（印pp1,19,35,36）。p1区分497命盘所指日期与传世11世纪 Laur. Plut.28.34 ff141v–143v、14世纪 Par.gr.2425 ff216v–219v；p19为现代英文重绘而非古叶照片；p35十二开放区域以地平/子午圈为参照，升点与中天等四角分出的不等黄道弧再三等分成宫界，不是固定星座格或地支格；p36讨论Thomann的东亚起源假说，认为即便该假说未证，此图仍可能后加。故不能把497事件日期作方图现存物证年代，也不能将图式共性升格为中国/印度/西亚直接传承。p36另提同抄本后文历表例为855而非796，这是作者判断，未重算。
- **希腊实物定位**：[佛罗伦萨Laurenziana第一方数字馆](https://tecabml.contentdm.oclc.org/digital/collection/plutei/id/567885)列 IT:FI0100_Plutei_28.34，1001–1100、羊皮纸、170 cc.、图像目录369项及目标143v；提供 [IIIF manifest](https://tecabml.contentdm.oclc.org/iiif/info/plutei/567885/manifest.json)。本轮未实见143v，不能把现代图19当古叶；原图、巴黎对本及二者具体版式异同待核。

机械比较独立四层：图框/分格几何、宫位坐标与命宫输入、天体或符号赋值、运限机制；每层均需独立年代与传播证据。反向传播、平行发展、多源汇流均为待检假说。下一步先保全原R7第六轮查询日志并核验所有命中，继而同一次全库查询加 Thomann、Eutocius、Jones、18852314、Plut.28.34、Par.gr.2425、Pelliot chinois 2964、btv1b8302295m、afmgm695、AJA.23 等明确异文与馆号，按实际字面命中及语义去重裁决；再取Iyer印页6、Laur.143v、P.2964及Tamil原叶。没有完成这些门禁之前，不新增登记或传承边，不做终验。transmission_impact=NONE；核心CLOSED及59 OPEN/五P0不变。


### 10b. 15FF-R7 延续｜第六轮全库查询保全与古代纸草对照（2026-11-27）

基线 HEAD `870d4653cd9d650506f3323032f6e61aed0abcf0`、tree `0f1d4249a6019450c188d0dcfcf8d1ff1689835f`。六权威输入blob与同对话上次已完整解析者完全一致；无需重复展开。精确HEAD Actions 20项（19 success、1 clean-training-system in_progress），无 continuity workflow，未冒用前一HEAD验收当前HEAD。相关PR #364 base为工作分支、head为12nk政策独立性分支，本次不合并或改动；另两PR base main。第六轮全库请求绑定未变，原请求提交 `cf579d12def723403ee9c5639d1b10258308a2af` 的 [continuity run 46005276026](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46005276026) job 140526757928 success，实取日志，62遗漏风险测试及7 R2测试通过；验证脚本blob 3387254ce53ec0a1f1a3b779291e0c40997bf190。以下为日志实际JSON字段保全：

```json
{
  "query_id": "15FF-R7-regional-chart-witnesses",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127",
  "request_blob_sha": "a9ade5d54a8db04d9692d9cba735342079574825",
  "registry_manifest_blob_sha": "46a75cadb4940cf265fb302f0e911fa646d50253",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 280,
  "records": 1499,
  "matching_files": 0,
  "per_term_matching_files": {
    "Chidambaram Iyer": 0,
    "Chidambaram Aiyar": 0,
    "b2488442x": 0,
    "22501499401": 0,
    "brihatjatakavar00iyergoog": 0,
    "Tiruvadi": 0,
    "Rasi Chakra": 0,
    "Rāśi Cakra": 0,
    "EAP1294/2/33": 0,
    "EAP1294/2/55": 0,
    "EAP1294": 0,
    "Stotrapāṭhaṃ": 0,
    "Stotrapatham": 0,
    "Deśaporuttaṃ": 0,
    "Tamil Country": 0,
    "Jaimini": 0,
    "南印度": 0,
    "五行大義の基礎的研究": 0,
    "000001242501": 0,
    "000007719927": 0
  },
  "hits": [],
  "truncated": false
}
```

无命中仅指原请求20个字面词，非语义无重复结论；旧请求结果已保全，可更新同检查点的查询合同。

**古代实物对照 P.Berl.9825。** Dorian Greenbaum & Alexander Jones, 2017, ISAW Papers 12, PDF印题页所示持久链接 http://doi.org/2333.1/brv15m2（规范引用以 [NYU原刊目录](https://dlib.nyu.edu/awdl/isaw/isaw-papers/) 的[文章](https://dlib.nyu.edu/awdl/isaw/isaw-papers/12/) 与[存档记录](https://archive.nyu.edu/jspui/handle/2451/49543)为准，原刊xhtml在本工具中不支持）。[作者存档PDF](https://archive.nyu.edu/jspui/bitstream/2451/49543/4/Greenbaum%20and%20Jones%202017%20PBerl%209825%20ISAW%20Papers.pdf)实见截图index0,4,6,7,28（页1/5/7/8/29），index5超时。图2、4、5为柏林埃及博物馆纸草馆Sandra Steiß摄影的同一纸草不同装框，实见残损希腊文字及分栏网格，不是三件独立文物；限发表照片的布局级核阅，未获馆方原始高分辨率对象图像，未逐字校勘。p8正文称现存四段分表，以红线框分；字迹符合由内容推算的四世纪年代，出生地纬度近Syene而出土地/编制地点不明；开端残缺，319是作者根据天文资料复算的事件日期，不是保存完整的抄写纪年。p29表7把此纸草与四种详细希腊命盘比较，包括黄道位置、宫主/界主、擢升、月交点、分点及命主等；仅用作独立技术比较。保留文物残损及未见装框B限制，不能由三幅照片断言原文完整地绝无其他图形。论文现代重绘图不等于古代纸草原图。此证据有助区分早期星占表格和后代方形十二宫，不能证明后代方盘已于319出现，更不证明紫微直接源于希腊。

**版本独立性与反证。** 2026 Jones论文另实读pp2–3（截图index1–2）：Vind. phil. gr. 179 ff80v–83r为节本，图式另见ff38v–39（作者叙述，未核原叶）；作者认为P与V经失传中介有共同祖本、L与该祖本又上溯非作者原稿的祖型。L删去历表引介、P保存相关文字及后章；图和正文传承可能不同步。原页待核，不能把三抄本视作三独立源头或把497事件日期作图式年代。 [Pinakes目录16215](https://pinakes.irht.cnrs.fr/notices/cote/16215/) 对Plut.28.34馆藏及11世纪后半作另一目录定位；其中Eutocius条目140v–142*，与论文141v–143v范围不完全同，仍以具体原叶验证。此处需更正10a中对该佛罗伦萨抄本11世纪的宽定年不能变成精确叶面日期。

**获取障碍及冲突。** Wellcome单页viewer入口出现JS反机器人检查，Florence IIIF manifest工具无法获取；[巴黎对本Gallica](https://gallica.bnf.fr/ark:/12148/btv1b107240960)返回403；BL EAP1294/2/33目录继续仅可能包含出生盘，未核图。Deborah Houlding的[现代图式讨论](https://www.skyscript.co.uk/greek_horoscope.html)指向1959 Neugebauer/Van Hoesen摄影翻印，主张497图可能保有早期内容，且将Laurentianus描述为10世纪；与第一方11世纪目录及Jones后加可能性形成待核对意见，不能据该网站裁决年代或独立见证。保留两种解释，不重复把现代转绘当原叶。

**下一步**：同一既有检查点发布第七轮全库字面请求，检索上述反向传播研究、古代纸草、抄本编号及Wellcome对象，待CI实际成功并核读命中后准入。Iyer、EAP的第六轮查询有效，仍待图页/语义消歧。保持TW-OPEN-0059、59 OPEN/五P0、Q不足项、Matrix222/222、来源1499/279、图819/581、双体系独立、核心CLOSED；本轮不改变语义状态、不新增source/edge、transmission_impact=NONE，不终验。


### 10c. 15FF-R7 延续｜梵文星占文本的年代校勘与传播机制（2026-11-27）

基线 HEAD `30ff4181102fd64f1ef59446c5efd41f1fc6a20a`、tree `6ce77ced38c1d79b5cf808b06a15120824e0934f`。六权威输入哈希仍与真实树一致。精确HEAD Actions 21项：20 success、clean-training-system in_progress；[continuity run 46006580879](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46006580879) job 140531138166 实际成功，62+7测试。第七轮查询日志按实际JSON保全（验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190）：

```json
{
  "query_id": "15FF-R7-counterdirection-and-papyrus-witnesses",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127",
  "request_blob_sha": "5f80dd4260d4be7dacb41019818c1aae17221da3",
  "registry_manifest_blob_sha": "46a75cadb4940cf265fb302f0e911fa646d50253",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 280,
  "records": 1499,
  "matching_files": 0,
  "per_term_matching_files": {
    "18852314": 0,
    "Thomann": 0,
    "Eutocius": 0,
    "Jones": 0,
    "Plut.28.34": 0,
    "Plut. 28.34": 0,
    "Par. gr. 2425": 0,
    "Vind. phil. gr. 179": 0,
    "Pelliot chinois 2964": 0,
    "Pelliot 2964": 0,
    "btv1b8302295m": 0,
    "afmgm695": 0,
    "AJA.23": 0,
    "P.Berl. 9825": 0,
    "P.Berol. inv. 9825": 0,
    "P.Berl.9825": 0,
    "brv15m2": 0,
    "Greenbaum": 0,
    "btv1b107240960": 0,
    "Houlding": 0
  },
  "hits": [],
  "truncated": false
}
```

零字面命中不是语义无重复。上一轮候选仍需入库裁决，尤其原件/现代论文/目录身份各自独立，禁止直接祖源边。不要因本节继续另一条研究支线而遗忘已完成的两轮查重和待准入来源。

**希腊—印度：Yavanajātaka 断代不是定论。** 本轮实读 Bill M. Mak, “The Date and Nature of Sphujidhvaja’s Yavanajātaka Reconsidered in the Light of Some Newly Discovered Materials”, HSSA 1 (2013), 1–20, [DOI](https://doi.org/10.18732/H2RP4T)，[大学期刊原刊PDF](https://journals.library.ualberta.ca/hssa/index.php/hssa/article/download/7/7/13)，[Érudit替身](https://www.erudit.org/en/journals/hssa/2013-v1-hssa09872/1116424ar.pdf)，印pp2–4、10–16、18的提取文本。截图尝试被反机器人或限制阻断，不能宣称实际核读其梵文原叶图1、2。另读同作者 [SCIAMVS 14 (2013) 59–148原刊](https://www.sciamvs.org/files/SCIAMVS_14_059-148_Mak.pdf) pp59、63–64、83校勘本提取文本；截图因13.8MB尺寸受阻。两篇不同论文、同一研究者和重叠手稿材料，不作独立古证投票。

- Pingree 1978的149/150及269/270 CE两日期是对末章第60–62颂的数字词（bhūtasaṃkhyā）及文字复原所得，不是明确抄本纪年。Mak HSSA pp13–14依据新抄本Q90v与N103r的异文，反对将相应词组解成71、191；p16指出希腊技术借词与印度本地材料并存，反对把现传本简化为希腊原典翻译。这里只记录作者的校勘论证与反驳，尚无独立梵文逐字重校，不能将新作者定为绝对权威。p10第14颂56/66及Śaka历元前后之争，亦说明追算历元不等于作品年代。Mak指出22 CE至多为相关章的年代下限候选，不能直接作为抄本或全书成书年。
- 抄本N：NGMPP A31/16，SCIAMVS列NAK 1/1180，HSSA缩写表另作NAK 1180/vi.jyaut.45，约12世纪为字形推定而非自署纪年。1954 Tucci摄影、1970缩微和2011彩色数字照片是N不同替身，不是独立古本。Q：NGMPP A1122/3 = NAK 6/2397，约18世纪纸本，新尼瓦尔文字，目录曾误题Bṛhadyavanajātaka；Q的独特异文可帮助弥补N损坏，并非较晚即无价值。HSSA p4称现有78页、编号至90；SCIAMVS p63则列81 folios (8–87,90)，数字与计量对象需原目录/实物核对，保留差异而不强行统一。Q把Pingree章77–79合为一章，报告104颂、N为101颂；另有章题和总颂数之争。
- 技术层：Mak p16列horā（希腊语对应）、drekkāṇa（三分/旬区）、liptā（角分）等借词与业力、阿育吠陀、印度诸神及165年yuga并存；这些是可分解的比较目标，不是对紫微星曜或安星算法的直接见证。p18指出与Sārāvalī、Mīnarāja的Vṛddhayavanajātaka共享段落的方向需要重新审查，不能把有共同文字预设为后书抄前书。
- 与天问相关的研究方法：先给跨文明文献的具体见证建立年代区间、原词与运算语义，再与中国本命北斗、十二宫/星宫、日月行星历表和后世斗数安星逐条比对。希腊—印度技术接触不等于印度—中国全部传承，更不能直接推出南印度—紫微单向复制。前两节的方盘图式反向传播候选独立保留。
- 未获取N、Q馆方完整原图，未确认现代论文中所用替身与馆藏在线物件的一一绑定。本轮第八轮查询加入梵文题名异体、作者、稿本号、两篇论文的稳定标识和相关反证著作。上轮第七轮查重与第六轮查重均已经保全；在新增登记使manifest变更之前，复用其现有结果，先完成前批候选语义消歧及准入，不无限延长查询循环。当前研究是既有TW-OPEN-0059支线，未新增风险类别、未改状态版本；59 OPEN五P0、1499来源/279分片、Matrix222/222、图819/581不变，transmission_impact=NONE，核心CLOSED，不终验。


## 11. 15FF-R8｜六来源裁决完成，原子发布待恢复（2026-11-27）

**状态：PENDING_ATOMIC_PUBLICATION，非正式准入。** 基线 HEAD `8ac248dcf70649cff9a732832bb49546b46ec5a8`、tree `dcbc81f60c96990d30e69c12774ba6b820a20cbd`。该HEAD [continuity run 46007149769](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46007149769) job140533070997 success，62+7 tests；21 Actions中20 success、1 clean-training-system in_progress。第八轮实际日志如下，验证脚本blob 3387254ce53ec0a1f1a3b779291e0c40997bf190：

```json
{
  "query_id": "15FF-R7-yavanajataka-dating-and-textual-witnesses",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127",
  "request_blob_sha": "e26b9fc5901b4e44f64ace37fe4d1ab2bc2c802f",
  "registry_manifest_blob_sha": "46a75cadb4940cf265fb302f0e911fa646d50253",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 280,
  "records": 1499,
  "matching_files": 0,
  "per_term_matching_files": {
    "Yavanajātaka": 0,
    "Yavanajataka": 0,
    "Yavanajātaka": 0,
    "Sphujidhvaja": 0,
    "Yavaneśvara": 0,
    "Bill M. Mak": 0,
    "Bill Mak": 0,
    "H2RP4T": 0,
    "h2rp4t": 0,
    "1116424ar": 0,
    "SCIAMVS_14_059-148_Mak": 0,
    "A31/16": 0,
    "A1122/3": 0,
    "NAK 6/2397": 0,
    "NAK 1/1180": 0,
    "vi.jyaut.45": 0,
    "Bṛhadyavanajātaka": 0,
    "Vṛddhayavanajātaka": 0,
    "Mīnarāja": 0,
    "Sārāvalī": 0
  },
  "hits": [],
  "truncated": false
}
```

第六、七轮结果见§10b/c。三轮均280文件/1499来源/20词零字面命中；仅对具体候选身份及字面检索范围作判断，不作普遍语义无重复断言。本轮六项有限准入裁决已完成，具体条目见[待登记分片](TIANWEN-15FF-R8-REGIONAL-AND-CROSS-CIVILIZATION-SOURCE-SHARD-R1.json)。该文件暂不在manifest中，不能计入正式来源总数，不能据其增加图谱节点/边。

Wellcome 1885 Iyer、BL EAP1294/2/33仅馆目；Thomann 2008限书目及反向假说归属；Greenbaum/Jones 2017为现代研究及同一P.Berl.9825四装框发表照片（本轮补读Fig3 frame B cols v–vii，版式级核阅）；Jones 2026 pp35–36复核为现代批判校勘及图式年代讨论；Mak HSSA 2013 pp13–18提取文本，截图受阻，非独立梵文原字裁决。EAP1294/2/44另有个人命盘的目录线索尚未查重、未取得原图。以上为上一工作单元的研究记录；本恢复轮不声称新增原图实读。保留Iyer印页6、Florence/BnF原叶、Mak SCIAMVS、天理/神宫卷四、1959底本、伊朗中亚中介等未决。不增加物理字形权威。

### 11a. 发布阻塞的精确复现与恢复合同

- 远端正式 state=1.1587.0，1499来源/279分片、Matrix222/222、图819/581、59 OPEN含五P0；core CLOSED。不得提前宣告1.1588.0或1505来源。
- 拟提交分片 Git blob `9c11f0d0b4229ca899526b9e8b9dd9b21e6a5e9d` 已生成并回读六条完整记录，本次仅将其作为未登记候选附在既有研究检查点。
- 拟提交manifest blob `a3931ce82103490efb1ef6f6cda740cc5f839be1` 已回读，六条新增、总1505/280分片。拟提交state blob `c4e1d8f81d75f764c10ddb335f27c851cacd6e1c` 已回读，schema1.1588.0、focus3284。二者仍未挂接权威路径，不是live state；若对象未来不可读则从当前权威文件和候选分片重建，不依赖孤立对象长期存续。
- 原台账blob `5453fef89e6e3173337043381b9d5e35010fc1c1`，实际紧凑UTF-8 4,070,463字节、3,737,867字符、1018 checkpoints，JSON parse及重序列化字节数一致。按原规则追加后的紧凑内容3,743,131字符。多次 create_blob（含紧凑编码）及 create_tree inline content 均失败，报 h2 protocol error: error reading a body from connection。不能确认具体服务端限额；不是可通过去掉缩进解决的问题。容器 curl/git ls-remote 无法解析github.com，无本地checkout发布路线。**未削弱校验、未删除任何历史数据、未修改工作流权限。**

恢复时先重新发现HEAD并验证canonical bindings/最新检查点/最新CI；若仍为1.1587.0及相同三权威blob，六条候选查重仍可复用。用具备真实checkout与Git写权限的执行路径（或后续可承载大blob的正常连接）完成：
1. 在同一工作树中保留候选分片，按已回读拟manifest/state的具体差异更新，核旧分片及来源计数完整、状态版本1.1588.0。
2. 读取原ledger全量JSON；保留旧对象、旧历史与1018个checkpoint原值。更新binding.reviewed_state_version=1.1588.0、source_focus_count=3284、latest_research_focus_prefix=13ZZ。对TW-OPEN-0059追加下述evidence_boundary（保留原文），next_action用拟state.research_execution_strategy.next_deliverable；source_refs只增不删，增加本分片路径；append EVIDENCE_SCOPE_REVISION，changed_fields=[evidence_boundary,next_action]、previous_fields为旧字段原值、reason为“Complete exact-HEAD registry rounds and bounded evidence admission, not historical closure.”、evidence_refs为本检查点及分片路径。追加checkpoint（复制上一个checkpoint中全部reviewed_issue_ids与discovery_mode，覆盖id为TW-CHECKPOINT-15FF-R8-REGIONAL-CROSS-CIVILIZATION-ADMISSION-20261127、date=2026-11-27、state_version=1.1588.0、result为拟state最后focus；evidence_refs为本检查点、双历史覆盖atlas、紫微outline、分片及现有query合同；unresolved_breadth_leads保留TW-OPEN-0059 OPEN，next_evidence为next_action）。evidence_boundary追加：
```text
 R8: rounds 6–8 full 280-file/1499-record literal queries passed; six scoped bibliographic/secondary sources admitted. P.Berl.9825 frame B photograph recovered (four frames one artifact), Jones pp35–36 rechecked, Mak HSSA received text only. No ancient square chart, original Sanskrit glyph or direct lineage adjudication.
```
3. 更新紫微历史纲及双史atlas的有限准入导航；将本节追加完成状态（不得重写本失败记录），运行 scripts/project-context-r2.py build/verify，现有来源和遗漏/forward-only gates；旧query checkpoint变更后应为STALE_CHECKPOINT，不是新manifest零命中。所有权威变更及派生view同一原子提交，非破坏性lease，回读远端及精确HEAD CI。新HEAD若已经推进则重新语义合并，不盲用拟blob。
4. 如果当前执行通道仍无法写入4MB台账，不得反复提交同一失败尝试。保留本checkpoint，转向不改变权威状态且可合规完成的原始资料调查；长期可评估保留全部历史、兼容全部调用者及CI门禁的台账分片方案，但未经过完整依赖审计和验证不实施迁移。

transmission_impact=NONE；本次仅保全未完成研究工作及恢复合同，不更改正式语义状态、计数或历史裁决。当前研究保持广度优先、不终验。


### 11b. 大台账存储治理：实际分布与依赖审计（2026-11-27）

基线 HEAD `22955d20275975654eac5cf0be7324ed59ea79f8`、tree `b83665851b199814f89a63f81d9492bbb486e652`。6个canonical binding核对一致；20 Actions中19成功、clean-training-system未完成；未把无触发的continuity当作当前成功。实际本地 git ls-remote 再试，github.com DNS不可解析。保留§11的六条候选和正式1499来源；不重试已证实失败的大blob写入。

原ledger完整解析（实际UTF-8 4,070,463字节），issues数组2,456,296字节、checkpoint_log数组1,612,785字节。TW-OPEN-0005一条2,198,111字节，其中history 741条、2,020,129字节，source_refs 1089条/91,331字节；TW-OPEN-0058 63,218字节。检查点按既有顺序每100条的大小分别为69,500/72,203/70,731/80,958/82,887/97,538/97,813/133,679/196,816/568,735字节，末18条141,935。单按issue分片仍会保留一个2.2MB的大热点；单按条数分组亦不能约束UTF-8字节。优先评估基于真实字节上限的不可变历史块+小型活动头/清单，不删除或重写任何既有语义记录，不把衍生视图改为权威。

已实际读取主要代码：scripts/verify-research-omission-risk-ledger-r1.py 的 read(LEDGER)与parent_revision直接从HEAD^同路径json反序列化，check_forward_only比较完整history/checkpoint前缀；scripts/project-context-r2.py 的make_view和SHA绑定直接使用六权威原始文件；tests/test_research_omission_risk_ledger_r1.py使用verifier.read(m.LEDGER)，tests/test_project_context_r2.py还直接从PATHS读取原始ledger并构造投影。现有workflow的路径过滤与父提交fetch-depth=2也需兼容。已检查verify-project-continuity-state-r1.py及两图谱脚本，没有发现该路径直接引用；不是全库无其它依赖的证明。

**本提交仅在现有R2测试文件追加只读静态依赖清点，不增加workflow、不改权限、不改变任何原有断言。** CI在实际checkout对全部Git tracked text执行git grep，输出HEAD及三类精确字面命中（ledger路径/Schema、字段、verifier入口），docs中的JSON/MD/TXT仅计数，其他文件路径完整输出。需要领取精确HEAD成功日志中 TIANWEN_LEDGER_DEPENDENCY_INVENTORY，逐一检查实际调用语义，尤其历史工作流的直接读取、父版本对比、测试fixtures及脚本动态路径。静态字面清单不是动态调用图；迁移必须额外复核间接导入及路径拼装。不得把无匹配或未领取CI结果称作完成审计。

候选迁移验收原则：①使用唯一权威manifest绑定各原始块，复原完整旧JSON并逐对象与基线完全相等（含所有历史、顺序、未知字段）；②所有活跃读取者和Git父版本对比同时支持旧格式与分片格式，历史workflow按实际兼容需要处理，不降级已有校验；③R2绑定必须覆盖全部权威块，不能只哈希未绑定的索引；④按UTF-8上限分块，旧块不可改写，任何新增变更经过原有validate及check_forward_only；⑤现有测试全通过并增加缺块/篡改/重复/顺序/错误parent/状态失配的负向测试；⑥迁移与六条史料正式准入可独立验证，不把迁移成功等同历史裁决。无完整依赖审计及兼容验证前不实施迁移。当前任务仍为TW-OPEN-0059，59未决五P0、核心CLOSED、不终验。


### 11d. 全库依赖实测后的低风险发布路线（2026-11-27）

基线 HEAD `9ff598487b5f32ae539d3cdb5996dffae314d490`、tree `95740bebf533d618e2987dc4e53bf82c0ebaf43f`。六绑定一致；21 Actions中20 success、clean-training-system in_progress；[continuity run 46008937761](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46008937761) job140539151184实际62+8 tests成功。日志 TIANWEN_LEDGER_DEPENDENCY_INVENTORY 是精确HEAD全Git tracked text字面扫描；path/schema 428命中（93 workflow、296 scripts、30 tests、9 docs数据），field 441（295 scripts、139 tests、7 docs），verifier入口78（66 workflow、1 script、3 tests、8 docs）。三组相互重叠，不得相加为独立调用者。全清单仍在该job日志，未逐一动态审计。实读13MX脚本等直接JSON读取、12XW读取台账并检查历史事件和版本，主CI及历史workflows大量调用。另有旧sync-project-state-batch-12cp workflow具contents:write但写入过时1.102.0状态，不得触发、改用或绕过权限。当前真实容器git ls-remote测试DNS失败。

**取舍：现阶段优先保持所有旧格式直接读取者兼容，验证小型确定性增量程序在具备checkout的执行通道重建完整文件；不是立即切换分片格式。** 新增固定范围 scripts/prepare-tianwen-r8-admission.py，8个已核blob pins、限定R8六来源、原check_forward_only；输出仅到checkout外新目录，无远端写、无权限改变。测试在临时本地硬链接镜像中先unlink再写替换文件，核原始台账字节未变，运行既有state/来源/遗漏/forward-only/R2 view及query门禁，核1018个旧checkpoint完整保留和1019新计数。该测试复用现有R2 CI，未改既有workflow和权威文件。需要领取 TIANWEN_R8_PREPARED_REPLAY 精确HEAD实际成功日志；若失败先检查原验证错误、资源或兼容问题。即便PASS也仅是预发布重放，不是远端正式准入或对传承争议裁决；不得提前更新语义计数。现有1.1587.0、1499/279、59 OPEN五P0及CLOSED保留。正常具备Git checkout和写权限的发布路线仍是独立依赖；未授权或不可用时不声称完成，不改变工作流权限。避免因为一个大文件就未经审计地改动数百历史校验器。


### 11e. R8增量重放首次CI的接口纠正（2026-11-27）

基线HEAD `1e35cf3094072a5b7a6ba96dbbae1e7e9be799b6`、tree `acfd18e90b72c1df9317bfe27e00722c27990f0d`。六权威绑定一致；21 Actions中19 success、1 in_progress、1 failure。精确HEAD [continuity run 46009495893](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46009495893) job140541075419实读日志：62原遗漏风险测试通过，当前权威视图与全库查询PASS；9项R2测试中8项成功、新增R8重放测试在line162因KeyError 'status'失败。该测试依次执行候选state、来源登记、遗漏风险等旧门禁，已到达遗漏风险输出解析；原verifier实际返回 {"result":"PASS",...} 而非 {"status":"PASS",...}，其进程退出码已通过检查。不能将此前失败记作完整候选验收，后续R2及全历史前缀断言未走完。本提交仅在新测试按特定verifier原合同读取result字段，并增加明确错误诊断；其余门禁、权威文件、prepare程序与权限不变。新HEAD须领取精确CI TIANWEN_R8_PREPARED_REPLAY成功结果，不以旧失败推断成功。当前仍1499/279、1.1587.0、59 OPEN五P0、CLOSED；正式发布路径仍未解决。


### 11f. 增量重放通过，待独立发布（2026-11-27）

精确HEAD `77e9c3823448362ad43eed20982c9fecf74ddcd3`、tree `46bab244503a13a45be0153006f37a0c1728d899`，六绑定一致。21 Actions中20 success、1 clean-training-system in_progress。[continuity run 46009705352](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46009705352) job140541786156成功，62+9 tests，实取候选重放日志如下：

```json
{
  "status": "PASS_PREPARED_NOT_PUBLISHED",
  "gates": {
    "scripts/verify-project-continuity-state-r1.py ": "PASS",
    "scripts/verify-historical-source-registry-extensions-r1.py ": "PASS",
    "scripts/verify-research-omission-risk-ledger-r1.py ": "PASS",
    "scripts/project-context-r2.py verify": "PASS",
    "scripts/project-context-r2.py request": "STALE_CHECKPOINT"
  },
  "replacement_bytes": {
    "docs/PROJECT-CURRENT-STATE-R1.json": 1804737,
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": 4076303,
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": 183859,
    "docs/PROJECT-RECOVERY-VIEW-R2.json": 4907,
    "docs/research/TIANWEN-15FF-R-UPSTREAM-CROSS-CIVILIZATION-ORIGIN-COVERAGE-CHECKPOINT-R1.md": 75267,
    "docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md": 152535,
    "docs/TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md": 238794
  },
  "candidate_blob_sha": {
    "docs/PROJECT-CURRENT-STATE-R1.json": "c4e1d8f81d75f764c10ddb335f27c851cacd6e1c",
    "docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json": "7f9799d56bfe3e3f5265ae55fc7488b0c4b622bb",
    "docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json": "a3931ce82103490efb1ef6f6cda740cc5f839be1",
    "docs/PROJECT-RECOVERY-VIEW-R2.json": "33a4235957bc1edc6a255c2c691e78bfa3b7f4d1",
    "docs/research/TIANWEN-15FF-R-UPSTREAM-CROSS-CIVILIZATION-ORIGIN-COVERAGE-CHECKPOINT-R1.md": "8b59b012ae6968cef72c9c6887dd5c4746831b0e",
    "docs/TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md": "322e63f69d51e04f868b826ddcb9829cf9519091",
    "docs/TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md": "488aced24cc74b37651bd0ea7377b6a3e6fc1846"
  }
}
```

实际隔离重建、既有状态/来源/遗漏/前向历史/R2验证均成功，1018旧checkpoint完整保留，候选1019；旧query正确返回STALE_CHECKPOINT。原始台账未改。候选台账4,076,303字节；远端fetch_blob对候选ledger及view均404，故本地重放成功不等于Git远端对象已写入。后续doc追加会改变候选BATCH摘要，prepare需对当前checkout重新生成；不要把上述整套候选hash当作永久固定包。保持无远端写权限的测试通道，既有发布阻塞未解除；无需重复同一4MB上传失败，也不改旧工作流权限。当前1499正式来源、六候选、1.1587.0、59 OPEN五P0不变。

## 12. 15FF-R9候选｜伊朗与中亚技术中介的独立证据路线（2026-11-27）

本节不是新准入；无重复全库查询结果、无古代字形裁决。避免工程发布阻塞全部源流研究。继续保留南印度实际方盘、Iyer印页6、希腊及敦煌原叶、Mak SCIAMVS和五P0。与前面R8准入程序的QUERY pin保持一致，本轮不改现行query合同；待发布或重新设计兼容的查重路线后统一检索以下候选。

**伊朗技术层。** 实读 David Pingree, [HOROSCOPE, Encyclopaedia Iranica XII/5, 477–478](https://www.iranicaonline.org/articles/horoscope/)（2004-12-15，2015-07-15更新）网页。作者把281-10-20与381-02-26两个星占事件定位在Dorotheus希腊作品的巴列维语翻译插入层，主要经约800年Umar ibn al-Farrukhan al-Tabari阿拉伯译文保存；书中事件日期不等同现存抄本纪年，未直接读取原译文或图。星占十二宫第一宫以出生时东方地平交黄道定升点（tale），宫界按不同数学分宫法；黄道等分星座不是同一坐标。技术比较候选：四角宫、三分/九分/十二分细分、月球两交点与七行星组成九曜。作者将九曜的额外两点归于印度实践，仍需原文本和中国中间载体核证；与紫微生年支、月时、十四主星排布没有直接同源证明。不得以四元素三合组类比中国五行三合即认定规则传承。

**中亚实物与佛经翻译。** Pingree 1963 [Isis 54:229–246](https://www.journals.uchicago.edu/doi/10.1086/349703)（DOI 10.1086/349703），[公开文本转录](https://penelope.uchicago.edu/Thayer/E/Journals/ISIS/54/2/Astronomy_and_Astrology_in_India_and_Iran%2A.html) pp240–243提出经佛教传播的nakshatra宿占路线及萨珊/阿拉伯技术汇合。与2004条目同研究者，不作两份独立古证。较有价值的版本学核验入口为创价大学国际佛教学高等研究所2015 [Buddhist Manuscripts from Central Asia: The St. Petersburg Sanskrit Fragments I](https://iriab.soka.ac.jp/content/pdf/stpsf/StPSF%20I%202015%28final%29.pdf)，实际读提取文本前言viii–ix及正文pp1–5（截图index10超时，未核图）。Miyazaki/Nagashima/Tamai/Zhou Liqun, “The Śārdūlakarṇāvadāna from Central Asia”：

- SI 1942圣彼得堡馆藏纸本：作者以字形定为约4世纪，22叶、18cm，前后部分笔迹不同；正文抄录由folio16起，残损及缺字明确标识。Bodleian MS. Sansk.e.23(P), part one 1091(1-8) 的Weber藏片folio7–15来自新疆南缘Kugiār（柯克亚附近），作者依据尺寸、连续叶码和前代校勘提出同一抄本的分藏关系；不是两独立古本投票。BL Or.15010/6,20为另一已刊残片线索，未核实物。抄本时代估计与1963 Pingree所述约500年需并列核验，不武断统一。
- SI 1942 folio16r转录l1–8含二十八宿分类、月与宿相对运行及其他天文词，现仅现代编辑转录；叶36v题记的编辑读法指月与行星占验。此为宿占/历法前史，不能等同后世十二宫命盘或斗数。编辑对梵、藏、汉文本逐行对照，指出部分读法接近竺法护《舍頭諫太子二十八宿經》(T1301)，另列《摩登伽經》(T1300)、T551、T552；需区分短本、天文增广本和后世尼泊尔历法增补。已明确作者及馆号，后续应实查T1300/T1301具体28宿顺序、分类与时间机制，不能用共同故事推断全部术数译传。
- 周利群2013北大博士论文《〈虎耳譬喻经〉与早期来华的印度星占术——基于中亚梵文残本与其他梵藏汉文本的对勘研究》是直接相关研究入口，本轮仅书目线索，未获全文。不得算独立于同作者2015导言的投票。

**11世纪伊朗星学著作与15世纪实物分层。** [Iranica KETĀB AL-TAFHIM](https://www.iranicaonline.org/articles/ketab-al-tafhim/) 已读网页：比鲁尼问答体兼算学、几何、天文学及占星，阿拉伯与波斯文版本具有内容差异，不用任一后世译本代替全体。第一方QDL/BL [Or 8349 馆目PDF](https://www.qdl.qa/download/pdf/81055_vdc_100022596633.0x000001_en.pdf) 提取文本：ff.i+159+ii，最早藏家题记Rajab 839/1436年1–2月，馆方推定抄写不迟于该时间附近；不是作者1029年亲笔本。馆目网页403，94,996,480字节PDF截图index0超限，未实际核阅图像。优先取单叶和具体分宫/星曜段。1920s以前版本及现代译本仍待核。

候选后续查重词（尚未发送）：Pingree、349703、Dorotheus、al-Farrukhan、Thabari/Tabari、al-Biruni/Bīrūnī、Ketab al-tafhim、Or 8349、SI 1942、Sansk.e.23、Or.15010、Śārdūlakarṇāvadāna/Sardulakarnavadana、虎耳譬喻经、摩登伽經、舍頭諫太子二十八宿經、周利群、StPSF。若后续查重命中旧T1300/T1301等记录，复用而非重建，仍需逐条核读。保留TW-OPEN-0059，transmission_impact=NONE，历史广度不终验。


### 12a. 汉译宿占的机制与版本分层：T1300/T1301、初雕高丽藏（2026-11-27）

恢复基线 HEAD `43ca27227951e4983287fd1622d4e62249f46342`、tree `aa1f13801000883392b5b0f0134f47d851533d5a`。六个权威blob均与R2绑定一致；exact-HEAD 20 Actions中19 success、clean-training-system in_progress（首次检查），未触发连续性CI，故依R2回退：实际fetch_blob完整解析六权威JSON，59 OPEN及五P0逐项复核，state 1.1587.0、1499/279、Matrix222、graph819/581，core CLOSED。上一轮R8六候选仍待正式发布。本次未重试已知4MB写入失败，不变动权威数据、query或门禁。完整查询尚未完成；仅根647条及图谱对 T1300/T1301/摩登伽/舍頭諫/舍头谏/虎耳經/K0764/E0069776/1121115280000 作字面检查未命中，分片未查，不得宣告全库去重或新准入。

**文本机制（传世电子转录，不是古叶字形）：** CBETA直连本次仅返回加载界面；实际核阅[《摩登伽經》卷1第五品](https://tripitaka.zensoul.org/T/T1300/1)（CBETA转录，网页75行）、[卷2](https://tripitaka.zensoul.org/T/T1300/2)（37行）与[《舍頭諫經》乾隆藏电子文本](https://www.shidianguji.com/zh/book/QLZ0642/chapter/1k5bafeh6a4nd)（网页82–89、167行，版叶未核）。将月站序位作为暂时对齐工具，并非每一译名/机械值已经确证同一。T1300用中国宿名、以昴为首；另一译本使用名稱、長育、鹿首等译名，同样以28为总数。两文都保留四方各七宿的组织。示例：首宿均记六星，次宿均五星，但第三宿虽同为三星，祭品、主神有差异；第5宿（井/增財）星数2/3；第7宿（柳/不覲）1/5。第20宿牛/無容在各自叙述中为短时月行条目，T1300分条一时、总结半日，T1301六须臾；不能把这些数据先统一再论同源。T1300六宿总结为二日一夜，部分分条只记一日半，存在内部不一致；T1301北德分条35须臾而总结45，悦可在总目但本段未独立描述；须核原叶、校记及梵藏对应，不补写缺文。T1300卷上九曜组合为七曜加罗睺与彗星，绝不直接归并为现代印度罗睺/计都两交点；卷下另有19年7闰、昼夜30分、十二寸表影与月会诸宿，以及七曜运行周期。T1301后段将宿与古国、行业、灾祥相联。两者都可作为宿占及历法知识译传的证据候选，不足以证明以出生时刻安置紫微命宫、十四主星、四化或四柱十神的直接来源；也不因前文使用“六亲”即认定术数六亲。

**译者与实物年代：** [法鼓经录CA0002930](https://authority.dila.edu.tw/catalog/search.php?code=CA0002930) 明列T1301竺法护；大正/CBETA年代范围266–313，高丽目录307–313，原底丽本、宋元明校本，高丽再雕目录板刻1243（思函284），不得混同翻译年代与现存物件。T1300传统题吴竺律炎、支谦；[Kotyk, Astrological Determinism in Indian Buddhism](https://www.academia.edu/38875166/Astrological_Determinism_in_Indian_Buddhism) 检索摘要提出后鸠摩罗什译风及《大唐内典录》求那跋陀罗另一归属，传统230与刘宋候选应并存，本文尚未完整核阅，待核原经录条及论文。不能将T1300传统题署用作230年的技术时间下限。

**东亚版本实物新线索：** 韩国学中央研究院[初雕本舍頭諫晉日太子二十八宿經 E0069776](https://encykorea.aks.ac.kr/Article/E0069776)，金成洙2011撰、2026-03-27更新，明确延世大学中央图书馆藏一轴38张，11世纪初雕版板刻、首张22行其余23行、每行14字，卷首长题及思函、2007-10-24指定宝物；板刻时代不是已独立确认的印刷时间。[韩国国家遗产门户 1121115280000](https://www.heritage.go.kr/heri/cul/culSelectDetail.do?ccbaCpno=1121115280000) 初开返回馆目，复查403，未获原图；[东国大学K0764](https://kabc.dongguk.edu/content/view?dataId=ABC_IT_K0764_T_001&rt=T) 搜索摘要见经号及译者，实开502。初雕/再雕与后世大正转录分别建候选身份，不把馆目、电子经文、同本数字图当成三票。**下一证据**：先追延世初雕卷的公开全幅或再雕对应宿占叶；并行敦煌P.334（馆号待核正，暂仅搜索摘要线索，不作实物认定）、T2149译者目录、T1301梵藏对勘。R9统一查重词增：虎耳經/虎耳经/捨頭諫經/舍頭諫晉日太子二十八宿經/CA0002930/K0764/E0069776/1121115280000/求那跋陀羅/Guṇabhadra/羅睺彗星/摩登伽經說星圖品。继续保留南印度实际方盘、古代十二宫图与技术中介缺环。

本段为受既有发布障碍约束的证据候选保全；无独立古叶实读、未完成全库查重、无新增正式来源或谱系边、无历史裁决。transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12b. 译者归属反证：T2149目录条目边界与梵汉词义对勘（2026-11-27）

基线 HEAD `c48aaad8648d7aa444659a2e1f27404df6ad150c`、tree `771a89e91f4a56db9efebc7f35f8fa2804e1cd85`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity触发。此为同一大对话内“继续”：六权威blob及R1/R2协议SHA均未改变，复用上轮实际完整解析与五P0核阅，不重复注入不可变正文；新HEAD树六绑定一致、最新12a检查点已核。1499/279、1.1587.0、222/222、819/581、59 OPEN五P0、core CLOSED。R8重放已通过但4MB台账发布未解，不再重试；本轮仅候选保全。

**前向修正12a的译者线索，不能以现代论文互引替代经录条目。** 实核 Jeffrey Kotyk, “Iranian Elements in Late-Tang Buddhist Astrology,” Asia Major 30.1 (2017), [中研院史语所PDF](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf) 印页27–28（PDF index2–3截图成功）。p28 n17将传统230年归至T2154.55.487c20–24；n18引林屋友次郎1945 p541的译风论；n19引T2149.55.298a18–20为刘宋求那跋陀罗归属。该作者另一篇 [Astrological Determinism in Indian Buddhism](https://www.academia.edu/38875166/Astrological_Determinism_in_Indian_Buddhism) pp152–153提取文本（非原刊页图）再陈述此归属，不能算独立古证。并列林屋“后5世纪末”与求那394–468的实际生年卒年存在时间张力，两者不能互证一个精确译年。

本轮直接核阅[《大唐内典录》卷七乾隆藏K1057电子转录](https://www.shidianguji.com/zh/book/K1057/chapter/1kkt1amtamhir)网页255–267行，以及[台湾大学佛学数位图书馆T2149重排PDF](https://dlbs.liberal.ntu.edu.tw/FULLTEXT/sutra/T/T55n2149.pdf)印页166（PDF index166实际截图，非大正藏原印刷页/古刻），两者都显示条目顺序：舍頭諫經—西晉永嘉竺法護譯；摩登伽經（上二經同本別出）；過去現在因果經—宋時求那跋陀羅於楊都譯。随后太子本起瑞應經另列支謙。此结构下求那归属首先指紧邻《过去现在因果经》，并非明显指《摩登伽经》；现代文献n19存在误读相邻条目的**实质反证**。本轮未取得大正55.298a原版栏图（SAT直链不可访问），尚不得把误引确认为跨版本终审；将求那候选保留为“现代解释受条目反证挑战”，不是古录明确见证。T2149两经同本别出与竺法护永嘉著录仍成立，不受此疑问否定。后续核T2149各版本原图、其它卷独立译者条以及林屋原书、原语词统计。 传统归属亦实查[《开元释教录》卷二QLZ1538转录](https://www.shidianguji.com/zh/book/QLZ1538/chapter/1k5fiypfmv8rp)第14行，记录黄龙二年庚戌及竺律炎四部；同段承认译者名异文。作品原始编成、译本形成、经录编纂、实物版刻与数字转录分别记载。另有T2034/安世高名下同名经候选，当前只见DDB摘要，未核目录原段，不能用作二世纪技术见证。

**可重放的三语义项对照：** 2025 [Translating Medicine Across Cultures: The Divergent Strategies of An Shigao and Dharmarakṣa in Introducing Indian Medical Concepts to China](https://www.mdpi.com/2077-1444/16/7/844)，DOI 10.3390/rel16070844，HTML表6、7及注（实际读取865–881行），以Mukhopadhyaya 1954校本和CBETA T21 1301 p415c26–27 / 1300 p405a20–22比对 pūrvabhādrapadā：梵校本记二星足迹形、30 muhūrta、肉血、Ahirbudhnya神、Jātūkarṇya姓；T1301前賢迹宿记二星相对、30須臾、餅肉、天、生耳；T1300室宿记二星步形、一日一夜、血肉、富單那神、闍罽那。仅就该段，T1300保留步形/血肉，T1301保留30单位且用意译姓氏；在该文所用30 muhūrta=一日的单位合同下，时间值可能等价。不可先把“須臾”视为中国各朝固定48分钟，不可把富單那与Ahirbudhnya自动归同一神，不可因两译本一处更贴近校本就选定整部最古。需要实际梵本/藏译、汉译原叶及译本全篇独立对勘。这提供比“都讲28宿”更严格的同机制、异译与本土化的比较法。该2025论文称T1300匿名并援林屋；与其1945依据不算独立定年。原梵文校本非本轮独立实读。

**下一证据路线：** 扩展R9待查重词至Kotyk/林屋友次郎/異譯經類の研究/善波/摩登伽經の天文暦數について/T2149/大唐內典錄/T2154/開元釋教錄/10.3390/rel16070844/前賢迹宿/闍罽那/Jātūkarṇya。优先核林屋1945 p541、善波1952 pp171–214、T2149大正298a原栏、初雕高丽卷实物；并沿Kotyk p29及后段的T397/T848/T1796/T1299查早期不等宿向等分27宿及12宫并用的实际规则（需与现有已登记材料查重，不能先设传播链）。T1300传统230仍为争议题署，不能作九曜/七曜周制已在230入华的时间下限。保留两体系独立，未获紫微直接来源证明。全库分片查重与正式准入均未完成；transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12c. 唐代宿曜的28/27宿双轨、十二宫分足与日本古写本候选（2026-11-27）

基线HEAD `b6283700b6107a24a7c507a7276d17514d432274`、tree `074170c360cacf9acbd25fcb0af87a378f80fc39`，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六canonical绑定与两协议blob均未改变，同一大对话复用此前完整权威解析及五P0核阅；1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。根647条本次对T1299/宿曜經/宿曜经/宿曜経/Sukuyō/Xiuyao/9789004527256_032/300139069/MD00000266/1881703/IB00060059字面检索零命中，279分片仍待查，不称全库去重。4MB台账发布阻塞依11f保留，六条R8候选已重放未正式准入。

**双轨规则的实际反例（传世CBETA电子转录，非原版栏图）。** [T1299卷上](https://tripitaka.zensoul.org/T/T1299/1) l25–27、39–74、78–141、144–157与[卷下](https://tripitaka.zensoul.org/T/T1299/2) l75–95：卷上序署759史瑶初编、764扬景风修注。上卷宫宿划分用每宿四足，每宫九足，列狮子至蟹十二宫，日月分掌两组六宫，水金火木土依次对称配宫。狮子=星4+张4+翼1，女=翼3+轸4+角2；弓=尾4+箕4+斗1、磨竭=斗3+女4+虚2，牛宿不入这套分足。逐项12宫均9足，合计108=27×4，保留同名“牛宫”与被省略的“牛宿”的不同概念，绝不混为一项。按现代等分几何解释，一足为360/108度=3°20′，一宫30°，但转录原文未在该段写角度值；又明确实际宿有宽狭及前合/并合/随合三种月宿关系，不能把理论分配等同每一实际天区或观测算法。

同一卷上“大唐月建图”月日表却有牛宿，正月初一虚、二十七牛、二十八女、二十九又虚，呈28日周期；二月十五对应翼、十七对应角。卷下明确唐28、西国除牛为27；二月望宿角，十六亢、十七氐；其本命宿简算法对十七日加13=30，27取余3，自角含首顺数第三为氐，且与同卷逐日法一致。**同为二月十七，卷上表角，卷下本命宿氐；** 此为当前电子传本的可复算差异，不等于已证明二者原本均作为同类本命规则，也不直接归责杨景风本人；需核两卷日本/中国实体、表头和用途，保留候选。卷上同样声明天竺二月角月、望宿命名，正月翼月；表内二月十五为翼的冲突需独立检查，不擅改表格或把它套入现代宿曜产品。卷上昴宿正文六星、注中国七星，毕正文五与注八，说明有意保留外来星数与中国星官区别。与紫微的十二地支宫/命身宫及四柱十神不同，不能凭12宫、出生日期或宫主共同结构直接建立传承边。

**版本传承研究的两条互补路线（现代学术，不计原件票）。** Bill M. Mak 2023 [Two 8th-Century CE Recensions of Amoghavajra's Buddhist Astral Compendium](https://brill.com/display/book/9789004527256/BP000031.pdf), DOI 10.1163/9789004527256_032，pp363–368提取正文（PDF index1–3截图403）。作者区分史初稿/杨修订与日本/中国传本的2×2层次；后世合为下/上卷。日本觉胜本序明载两本并存，并用甲辰；大正传本相应段落缺该说明且作玄枵；版本范围限该校勘，未核古叶。作者指出下卷七曜有粟特、中古波斯及梵语音译，上卷修订简化，日月五星可能丢失星期次序；日本本又保有引用718《九执历》的星期计算段落，唐官方历算至佛教术数的具体传递候选。未直接核该公式、唐原本或外语音译原叶。无已知梵文整部底本，不能预设纯印度单源翻译。矢野道雄2016 [《宿曜経》的大蔵経本与和本比较（改正版）](https://icabs.repo.nii.ac.jp/records/367)，刊1:1–11，提取文本pp7–10（截图index8–9报429）：日本写本保存天竺十二宫图/新修十二宫图/二十七宿十二宫图的不同组合，部分图天地朝向相反；现有OCR抽取年代与次序明显不稳定，暂不用作抄本断代或图形实读。两作者引用关系及共同写本须消重；既有现代图像描述不等同古代方盘证据。

**可定位实物候选。** [NDL协作馆目 R000000025-I074640005344994](https://ndlsearch.ndl.go.jp/books/R000000025-I074640005344994) 明载同志社大学藏性然1322年（元亨2）抄《宿曜经》上下两册、23.9×15.5cm、7行17字、朱墨校记和虫损修补；1121宽理训点与1386道快校合识语是不同历史层，不称1121现存抄本。国书DB作品4370388搜索摘要对应DIG-DSSH-50141/BID300139069（正文JS未展开）；[同志社馆方数字入口 MD00000266](https://dgcl.doshisha.ac.jp/digital/collections/MD00000266)实开403，未获图或目标页。与矢野论文抽取文本的1333存在日期冲突，先采用明确馆目1322作为馆目级断代，待核原识语及原刊图，不默改旧论文。[名古屋大学觉胜本 n004-20230901-00308](https://da.adm.thers.ac.jp/item/n004-20230901-00308)馆目摘要含1736年序、无量寿院旧抄本及空海传写推测；不可把1736刊本与传称旧写本视同物件。林屋1945 [NDL pid1881703](https://ndlsearch.ndl.go.jp/books/R100000039-I1881703)核到1945.3、东洋文库论丛30、578页正文；馆方明确注册登录及境外限制，未得p541，不重复账户路线。[INBUDS IB00060059A](https://asvin.dhii.jp/INBUDS/search.php?a=&ekey1=schall&m=sch&uekey=%E6%91%A9%E7%99%BB%E4%BC%BD%E7%B5%8C)核善波周1952-02-01、171–214，仅书目，另有其1956《佛典の天文暦法について》DOI线索待查。

NEXT：优先公开获取同志社1322本卷上月日表及上下卷图、觉胜刊本及七寺/无量寿院原图；核各版本望宿与28/27算法差异、七曜原语/《九执历》实际算例、十二宫图形与功能。R9统一查重增加T1299/宿曜經/宿曜经/宿曜経/Sukuyō/Xiuyao/史瑤/揚景風/楊景風/矢野道雄/9789004527256_032/300139069/MD00000266/DIG-DSSH-50141/1881703/IB00060059/覺勝/九執曆/天竺十二宮圖/新修十二宮圖。图谱及Matrix不改，不声称全文查重、原图实读、完整历史源流或直接紫微传承。transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12d. 九执历的积日算法、算曜直章及日本配本身份纠偏（2026-11-27）

基线HEAD `3f506f03c111eb36eef577e559f03a335f110a47`、tree `939f06efa8d67022d0026119f4e7373f294f273b`。20 Actions中19 success、clean-training-system in_progress，未触发exact-HEAD continuity。六权威blob及两连续性协议未变，同一大对话复用此前完整权威解析及五P0审核；正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。R8六条仍待发布，4MB台账阻塞未解除。本次无全库查重及新准入，不再重复无效上传。

**具体技术传递候选。** 实读[四库本《唐开元占经》卷104电子转录 SK1586](https://www.shidianguji.com/zh/book/SK1586/chapter/1kg3naij1gylk) l13–23，与[另一馆藏转录 NGJ892411999012282111706](https://www.shidianguji.com/zh/book/NGJ892411999012282111706/chapter/1lo8sk7hwibsj) l44–101、205–209。以明庆二年丁巳（657）二月朔为历首，积日及小余算法由年、月、闰月、小月等组成；六十取余从庚申命干支，七取余从荧惑命曜。其后另有中日、中月、高月、定日定月、昼夜刻及宿刻等不同层。两转录可核共同的228、703及60、7除数、每相30度、12相一周及60分一度、十进位空位用点；不是两已核物理原叶。第二转录有“开元二十年甲寅”与甲寅/57年不合，第一转录作开元二年甲寅（714），657至714相差57年；另两转录均将429与169并列而未清楚标出校注层，积日/积月字样也混乱。不擅定完整历算重放，以原叶核对历元、常数、注文字段及从首命数的余0约定为下一步。数学上若沿同一绝对积日、同一起算边界连续推进，两个余数联合重复周期为lcm(60,7)=420日，这是推导，不是该古籍明载七元或证明其他术数同源。紫微出生历日、四柱干支的历史规则仍独立。

矢野道雄2016改正版[原刊PDF](https://icabs.repo.nii.ac.jp/record/367/files/%E7%9F%A2%E9%87%8E%E9%81%93%E9%9B%84%28%E8%A8%82%E6%AD%A3%E7%89%88%29.pdf) l109–119，明确认为杨景风附《算曜直章》大量引自《九执历》，和本保留、传世大陆本早期删去，并提出逆推历元精度可能为删章理由。PDF index4/5截图均429，现为正文提取而非纸页图。删章理由为作者推测，不作确定历史因果。806空海传入说亦需核其请来目录。立命馆ARC [arcBK01-0086 转录](https://www.dh-jac.net/db1/books/alltext.php?enter=berkeley&f1=arcBK01-0086&lang=en) l12–35的目录确有算曜直章条目及附录性质说明，但转录讹字甚多，未定位目标算式原叶。[ARC书志](https://www.dh-jac.net/db1/books/results-detail.php?enter=berkeley&f1=arcBK01-0086&lang=en)明确1736觉胜序、无量寿院藏版，现持有/图像提供字段为立命馆ARC；虽属Berkeley项目界面，不能仅据界面推定原件必在UC Berkeley。未实读原图，不建立直接引用的已验证谱系边。

**12c版本身份纠偏。** [名古屋大学j92完整馆目](https://da.adm.thers.ac.jp/item/n004-20230901-00308) l69–86、96–114、131–160，WB03054425/BB04263873、资料ID10050941/10050942、BID100436698，明确是上下卷不同版的配本：上为享保21年（1736）觉胜序、无量寿院藏版，10行；下为清顺治18年（1661）刊本系统之延宝9年（1681）和刻，8行、有朱笔校勘。馆目出版年统一列1681不能覆盖上卷，1736序不能覆盖下卷，也不能把两册共同视作1736单版见证。原刻及后印具体年代待核，公开manifest为 https://kokusho.nijl.ac.jp/biblio/100436698/manifest 。

[东北大学狩野文库10010000006572](https://touda.tohoku.ac.jp/collection/en/database/library/10010000006572) 为2/3846/2、TT21246837、78幅2021年黑白数字图、注延宝9年；另一馆目[10010000025726](https://touda.tohoku.ac.jp/collection/en/database/library/10010000025726) 同藏号同部门ID，标安政3（1856）无图。两条很可能同物不同记录，须先核刊记，不能作为两件独立见证；1681可为底版而1856为后印候选，不提前定论。[林文库10020000010521](https://touda.tohoku.ac.jp/collection/en/database/library/10020000010521) 林文/659、TT22199835，1681、78幅、地点著录江户（与其他京都记录有别）；[平山文库10020000000226](https://touda.tohoku.ac.jp/collection/en/database/library/10020000000226) MA/162、TT21625577、62幅，未核刊年。均有第一方IIIF入口，狩野manifest打开返回JSON类型但工具未展开canvas，未获图。另[东京大学T30107](https://da.dl.itc.u-tokyo.ac.jp/portal/assets/1cf6a35f-73cd-8598-57ce-f0706cd68972) 四写本合册，首件为宿曜算曜直章相关再计算，另有文化13年（1816）历草稿；后者年代不可直接用于首件写本或唐译断代。公开manifest入口供下一轮核算式，未读原图。

下一步优先目标是100436698配本上卷的算曜直章原叶、林文/659及狩野同号本的原刊记，继而T30107再计算具体算例、九执历原叶常数层。善波周1968《宿曜経の研究》NDL书目I938176、INBUDS IB00016703及网络OCR线索；非此前1952另一篇，暂未完整核读。R9统一查重追加：九執曆/九執歷/九执历/算曜直章/瞿曇悉達/NGJ892411999012282111706/SK1586/100436698/WB03054425/BB04263873/arcBK01-0086/10010000006572/10010000025726/TT21246837/10020000010521/TT22199835/10020000000226/T30107/IB00016703/I938176；全库279分片仍未扫描，不能断言新来源。保留跨文明中介及南印度方盘未决，transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12e. 敦煌P.4071命宫日/身宫机制及《大集经》宿直候选：复用已登记来源（2026-11-27）

基线HEAD `f4d49373187d92f1db07e3f2e03d0e89208d272e`、tree `1b565c3c118f2e83ae0cef191d482d720eb721bc`；20 Actions中19 success、clean-training-system in_progress，未触发exact-HEAD continuity。六权威blob及R1/R2未变，同一大对话复用此前完整解析及五P0核阅。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。R8六候选已通过重放但4MB台账发布仍未解决。T30107馆目[东京大学](https://da.dl.itc.u-tokyo.ac.jp/portal/assets/1cf6a35f-73cd-8598-57ce-f0706cd68972)本轮复核，IIIF返回JSON但未展开canvas；未得算曜直章目标叶，转向高收益且已有实物证据的中间机制，不重复无效获取。

**先纠偏重复登记风险。** 实读既有13ZW研究报告、来源分片（blob 35ba14024d22fd90c948bb5daf37c4dbc2710773）及14S报告/原叶证据JSON（blob 774a44f20abcaa611f6f21fd1401208983d13073）。P.4071并非新发现，原有来源 EXT-TIANWEN-13ZW-BNF-P4071-CATALOG、-GAL-P4071-SUBSTITUTE、-ISAHAYA-LIN-2017、-MAK-2014、-P4071-2025-ABSTRACT 共五条已经登记。14S有四幅替代件图像SHA-256及已核文字。此次根647条对P4071词零命中与分片真实命中并存，明确说明root-only查询不能判新。无新增独立写卷，不重新计数、未升级正式source_page_coverage。

**增加可定位的影印核读。** Mak 2014 [SCIAMVS 15, pp156–163](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf)，实际截图 index51/53/58（印页156/158/163）。p156篇题误作Pelliot 4701，但影印顶部标4071及图注P4071r1，纠正为同一P.4071而非新馆藏。r1见三组出生干支及申时、房日兔、三方主金火月、昼夜48/52刻及月宿行度条目。r3左幅可见“命宫日”小题，紧接氐房宿与天蝎宫的关联；右幅见命宫、天秤宫及十一曜见生图题、覆墨与图/圈疑字。r8左幅题记与馆目所列开宝七年十二月十一日相符。BnF目录经[Biblissima](https://iiif.biblissima.fr/collections/manifest/9517a9fc7bade82688ecdb4a2546a4c287933a88)复核为十世纪14叶，星占f1r–8r，始端残，馆目题记换算975-01-25。Gallica直接入口403，使用已有论文印刷影像作局部复核，不声称取得原件native-resolution、全叶逐字校勘或新数字图SHA；保留14S疑字。

**两项现代研究的机制重构（不是原写卷自带完整算法）。** Isahaya & Lin 2017 [Historia Scientiarum 26(3),153–170](https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_pdf/-char/en)，实截图pp157–158,168–169（index4,5,15,16）。作者p168表2按既有Kalinowski研究列28日宿/曜/禽循环，第22项为房日兔；联合60干支日重复周期420日（lcm(28,60)=420）。与12d独立数学推导lcm(7,60)=420数值恰同，但7曜与28宿组合、历元、锚点不完全等同，不能用同周期直接建立算法同一。pp168–169援孔庆典的西夏1047历书和1094积日材料推及符天历660历元，仍为二手研究而非本轮原历书核读。p169根据命宫日段及日值推定天蝎，而按作者软件回算的传统地平升点在双鱼；这是特定历史算例的现代对照，不是我方独立天文重算。论文另区分《聿斯经》的升点义与写卷的命宫日，保留二者不同。

葛业静2025《敦煌遗书开宝七年星命书(P.4071)新探》[作者上传文本](https://www.academia.edu/145350781/)，DOI 10.13584/j.cnki.issn1000-4106.2025.05.006，实际取得HTML正文pp101–102段，不再只是旧摘要；原刊版面尚未取得。作者以房宿直日落天蝎为命宫，对宫金牛为身宫，区别于逢卯安命及太阳宫定命。把卷内数种月位置区分为宿直/天文行度/经文查表候选，指出积日22073和实泛日15873差6200，并以近点月常数解释其可能的运算尝试；原字及单位未完成独立数值复算，不能确认此解释。作者提出翼宿行度可能取自《大集经》、不同年龄运年属于同一盘主及曹延恭身份等，均为论证假说，不作事实升级。其采用的宿—宫边界与《七曜攘灾决》图不同，所举斗宿/井宿映射不宜视为普遍对应。2017与2025重构有相容之处，但依同一写卷及部分前人研究，非两个独立古证。

**实际回查经文的边界。** [CBETA T0397卷42转录](https://deerpark.app/cbeta/T0397/42)与[乾隆藏K0056卷42转录](https://www.shidianguji.com/zh/book/K0056/chapter/1kksgbomhn4lm)检索结果均见九月黑月第九日与翼宿对应；[别行《大乘大方等日藏经》卷8](https://www.shidianguji.com/zh/book/QLZ0058/chapter/1k57oq60x3okl)同段可供比较。只是电子转录同文线索；中国农历九月初九与经文黑月九日的历法转换必须另证，不能仅数字相同即认定康遵直接抄经。另有P.4058v（2025论文引陈于柱）、ИHB.No.5722《谨算》、ИHB.No.8085历书及日本《宿曜御运勘录》对照候选，待核原馆目、具体叶位与作品身份；不把2025复原十一曜图当作写卷保存的原图。

NEXT：优先检查七曜攘灾决各写本宿宫表和聿斯经命宫机制，追查P.4058v、黑水城历书及《宿曜御运勘录》具体原叶；核宿直/实际月位/升点/日月安命/紫微月时安命、身宫对宫/独立安置的区别。R9待查重补T0397/大方等大集經/大乘大方等日藏經/K0056/QLZ0058/日藏分/葛业静/葛業靜/10.13584/j.cnki.issn1000-4106.2025.05.006/P.4058/P4058/ИHB.No.5722/ИHB.No.8085/宿曜御運勘録/符天曆/七元法。既有P4071五条复用，其他词尚未全库核查。本轮仅证据候选追加，不变更源登记/图谱/矩阵，不以现代重构证明紫微或子平祖源，不声称命理预测有效。transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12f. 七曜攘灾决的本命宿双算法、北斗星名映射与宫序差异（2026-11-27）

基线HEAD `74a55aa2ab1415b29a2d626116994e16cb9054a0`、tree `000df9c5f882eda6823625633bed1c922d3a7a7a`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity触发。六权威blob及R1/R2未变，复用同一对话先前完整权威解析及五P0审核；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。R8六候选重放成功但4MB台账发布受阻。实读13ZW、15CW报告/分片及15FF-R第一分片（blob 83308161f783b939d5d7e1192f9b98fd69bde1ad），复用已登记 EXT-TIANWEN-15FF-R-SAT-T1308、-K1367-XIUYAO、EXT-TIANWEN-13ZW-MAK-2014、EXT-TIANWEN-15CW-KOTYK-2018-JJRS-45-1 等，不把T1308/T1299或日本旧命例重登记；279分片全量查询未完成。

**本命宿的两个传文算法及可执行歧义。** [T1308卷上大正藏p428b电子转录](https://hermit.place/zh-TW/canon/t/t21n1308/juan-01/) l322–330，和[CBETA](https://cbetaonline.dila.edu.tw/T1308)：举十一月二十八日，倍月加日法（已过十月×2+28=48，从室数至心），另一法（13+28=41，从十一月望宿鬼数至斗）；作者自身对两法有保留。实际用标准角至轸宿序（27宿候选排牛）、含首/不含首四组合重算：
```json
[{"n":28,"inclusive":true,"methodA":"房","methodB":"箕"},{"n":28,"inclusive":false,"methodA":"心","methodB":"斗"},{"n":27,"inclusive":true,"methodA":"心","methodB":"斗"},{"n":27,"inclusive":false,"methodA":"尾","methodB":"女"}]
```
两个不同计数合同均能同时重现原例：28宿不含首，或27宿含首。此结果只说明该例不足以判别周长和计数起点；不能用一个示例拟合成唯一古法，不默选现代通行规则。另需闰月处理、其他月份起点、第二例、实际宿名顺序及原叶校记。两法本命宿为心/斗，不是命宫。与12c的T1299上下卷二月十七例互补，证明应保留源文本内多算法，不以宿曜之一式覆盖斗数或子平。

**命宫、十二位和北斗七星的输入与传本层次。** [T1308卷中传世大正转录](https://suttaworld.com/Collection_of_Buddhist/Taisho_Tripitaka/kgin/kgin21/1308-2.htm) l411–438，T21 p452b：先见破军—午日天、武曲—未巳土、廉贞—申辰金、文曲—酉卯木、禄存—戌寅水、巨门—丑亥火、贪狼—子月天；此是十二地支与七曜/北斗星名的对应记载，不是紫微十四主星安星公式。其后另记长保元年三月五日（999）、春分奎三度及重作十二宫图，又述卯时上宫为本命宫的方式。末附1802快道校刊说明、1803慈顺校笔、1820龙肝校写题记，并明言诸本讹误且对考仁和寺本。必须分开唐代作品题署、日本增补/校注、后世版本；相邻长保题记不直接给七星表或安命段定年。该转录两处同名并不证明该技术在865传日时即如此，亦未获仁和寺古本原叶。

卷上l227–271的十二位依序为命、财、兄弟、田宅、男女、僮仆、夫妻、病厄、迁移、官位、福相、祸害；和15CW所核日本天永例十二位主题顺序大体一致（部分名异）。与紫微常见逆布十二宫命、兄弟、夫妻、子女、财帛、疾厄、迁移、交友、官禄、田宅、福德、父母相比，宫名主题多有交集，但宫序、对宫及第十二主题均不同；反向环读仍不相同。不可因“命/夫妻/福德”等名称相似自动建立相同宫位机制。暂不据此改变产品宫序。

**《聿斯经》具体对读。** 实际核 Mak 2014 [SCIAMVS 15 p140](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf) screenshot index35。万民英《星学大成》所收《西天聿斯经》首段以生时太阳所在黄道宫及出生时辰向东方回推命宫；同书《三辰论十二位高下歌》有相近文字；论文另列Dorotheus I.5平行及《明译天文书》1.21直接以东方出地平为命宫。现见为现代校勘与明代传文，不能回填为已获唐译全文，亦不把后出《星学大成》篇章当成独立唐代古证。文中以卯为第一位并逆布地支的解释不同于紫微以生月/时支安命。此为可检验机制比较，不能仅依译名把所有宫/位/黄道星座/地支方位强行同义。

**日本既有见证的复用。** 15CW（blob 826848e042b09b835b5c227411d452996eb33bbf）早已核宫内厅453・2/东大卷908第51号模写本00002468–00002471/00002481–82；出生1113、约1152作勘的命例记廉贞为本命星（生年壬辰），与T1308辰/申对应廉贞的局部映射吻合。1268生约1312作勘者实际题名为《宿曜御運録》，与前检查点推测《宿曜御運勘録》有异，先按既有机构著录题名，后者保留异称候选不另计。实读 Kotyk 2018 [JJRS45/1 pp62–65](https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download) l811–917，PDF index26/27截图因51.75MB超限；只使用提取文本及15CW已有原页记录，不声称本轮重新获取原页。作者指出天永例取升点为本命宫，文永例取月所在宫；两例使用的命宫定义不同。天永例积日165428、文永例222245均被研究者联系至660符天历历元，和12e敦煌个案形成比较候选；并非单凭相同历元证明直接师承。15CW已核九曜行年规则，不重复登记。

NEXT：追早期T1308写本卷末层次（仁和寺本、宗叡请来目录及早期写本），寻找北斗七星命名与生年支/七曜映射之更早原文、紫微十四星首次明确安法之间的中间证据；比较《宿曜御運録》实际原图与《聿斯经》所载宫位/运限。待查重词追加七曜攘災決/七曜攘災訣/七曜攘灾决/七曜攘灾诀/T1308/宗叡/快道/慈順/龍肝/長保元年/仁和寺/倍月加日/三辰論十二位高下歌/明譯天文書/宿曜運命勘録/宿曜御運録/453・2。已有来源复用，不增加史料计数；新证据未全量查重、原写本未核；transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12g. 北斗七名的隋代地支映射与紫微命主输入转换：12/12精确结构对照（2026-11-27）

基线HEAD `be2f4878f583a23d34c293b835a40a26e187e266`、tree `a92b79236315877c0cf6f2ef259494f85eab5e95`。20 Actions中19成功、clean-training-system in_progress，未触发exact-HEAD continuity。六权威blob和R1/R2未变，复用同一对话先前完整权威解析及五P0核阅。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。R8预发布通过但4MB ledger发布仍受阻。复用已登记 EXT-TIANWEN-15FF-R-KYOTO-WUXING-DAYI-V4（15FF-R首分片blob 83308161f783b939d5d7e1192f9b98fd69bde1ad）、15CV 757书目及1248卷五馆藏研究、15CW日本命例、15AM/14I/15AT明代安星规则。无全库查重、无新增登记。

**隋代受读层**：实际核[京都大学人文科学研究所《五行大義》卷四](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_04_g.html) l64，另核[识典对应段](https://www.shidianguji.com/zh/mid-page/7557107645703454758) l8–12。第十六论七政并引四组名称：《合诚图》星官名、《黄帝斗图》七星名及生年属星、《孔子元辰经》阳明等名、《遁甲经》星名；同一北斗星体可以有多组名号，七政也有日月五星、北斗、四方七宿三义。黄帝斗图映射：子贪狼、丑亥巨门、寅戌禄存、卯酉文曲、辰申廉贞、巳未武曲、午破军。作品编成时代、被引佚书时代及现存传本时代分开。15CV古抄本是卷五而非此卷目标段，1248校点题记不可充作卷四原字证明；此次未验卷四古叶。京都转录同段《遁甲经》列水/水土/木土/金木/金土/火土/火，邻接引用层次和复合五行不能直接化约成现代七曜五行。

**精确而不同输入的传承候选**：核[《紫微斗數全書》现代受读全览](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) l1251–1259 的安命主/安身主、l1082–1135安身命及南北斗诸星/昌曲/禄存。将廉真规范为廉贞仅用于比对，不抹去原文异写。安命主使用命宫地支，七组顺序及12地支逐一与黄帝斗图完全吻合（12/12）；前者输出命主星名，后者输出生年属星名，不能视为同一输入函数。最小反例：辰年生且命宫子，古生年属星为廉贞、斗数命主为贪狼；若辰年且命宫辰才两者同名。用12×12的纯组合输入遍历，命名匹配数=2×1²+5×2²=22/144（非统计出生分布、非历史概率）。现代十四主星中仅有贪狼、巨门、廉贞、武曲、破军五项；禄存按年干、文曲按时支独立安置。十四主星家族的其他九主星、左辅右弼须另追。不要把命主选择与该星在盘内的落宫混为一谈；以安命主段的午宫例和子宫例核实其需另查该星落宫。明确此为较强结构连续性候选，尚无跨代引用或改造过程证据，不宣告直传。15AM/14I/15AT已证明1581捷览家族现代受读五局生日安紫微与1607续道藏年支安紫微不同；本轮不重复发现、不将受读全览的安命主段提前认定为1581实物文字，需核具体明版目标叶。

**宗教语境的并行见证**：[SAT T1307 425c6–426a14、426b15–16](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1307_,01) 与[CBETA转录](https://deerpark.app/cbeta/T1307) 见相同生年分组、七星按序对应七佛，另有星符和禄食；是宗教本命星体系，不是十四主星盘。[法鼓经录CA0000283](https://authority.dila.edu.tw/catalog/search.php?code=CA0000283) 明列底本长谷寺本享和二年刊（1802）；目录907时代标记与传本题“唐朝受持”不能合成精确唐代首证，卷末快道序与慈顺校笔须另分层。[《雲笈七籤》卷二十五受读](https://www.shidianguji.com/zh/book/HY1734/chapter/1mbco01ze21wp) l114–134见七名及辅弼、对应阳明至天关的宗教名号，反映另一用途，未核早刻原页。[邱博舜2006《貪狼諸詞來歷初探》](https://libap.nhu.edu.tw/citesys/jnPaperDetail.aspx?pID=5965)仅实读机构摘要，作者提出词语早见而七星组在汉后隋前形成、后应用于风水等；不能把作者推断当已独立证明的首次年代。

**新的跨地域调查入口**：Chenxue Liang 2025, Religions 16(12):1555, DOI 10.3390/rel16121555，[机构保存原刊PDF](https://lib.shnu.edu.cn/_upload/article/files/eb/14/617c576647a4a9887b83540f0970/f5e09516-303a-43a0-9407-1450f4b7d606.pdf)，实际截图index0和10（印页1、11），提取pp15–16。作者将日本属星祭的年支映射与隋代引文联系，分层考察P.2675V（861）/P.2675bis（924）食物礼俗、S.2404与S.612、T1311《梵天火羅九曜》之葛仙公礼北斗法、九至十世纪日本本命祭。T1311传统一行题署被学者质疑，文中转述Kotyk九世纪中叶候选，非本轮独立定年。pp15–16记村上天皇本命供论议：阴阳道按生年干支丙戌、宿曜道按生日干支丁亥，另有947年仪文保存在T2473与T2409，既取属星也取本命宿。均为现代学术导航，未取上述敦煌实物/仪文原页。后续应检查仪文日期、两种本命日算法和具体北斗星名是否确证；不要把祭祀信仰当预测效力证据。15CW已有1113出生例壬辰属廉贞，同本命年支映射可对读但不是新原图核读。

NEXT：优先取得早期明刻命主段原页及更早的可断代中介文本，分开七星宗教名号、七曜映射、命主及盘内主星/辅星安置，再沿十四主星其他九项追查紫微/天府等来源；R9查重补黃帝斗圖/黄帝斗图/孔子元辰經/五行大義/貪狼諸詞來歷初探/邱博舜/T1307/CA0000283/雲笈七籤/10.3390/rel16121555/Chenxue Liang/属星祭/屬星祭/P.2675V/P.2675bis/S.2404/S.612/T1311/梵天火羅九曜/T2473/T2409。既有相关来源应复用，全库279分片查重仍待完成；不增正式计数，不建立确证谱系边、不变Matrix及排盘。transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12h. 南斗星官、六司神名与十四主星分组：五名重合及断代反证（2026-11-27）

基线HEAD `86930c23638fab799948031c9bf16e3e620a726d`、tree `b69786fda9d6913352a6dc5eb53bb7bc6bf171d0`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六权威blob及R1/R2不变，同一对话复用此前完整解析及五P0复核。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。R8六候选已预发布重放，4MB台账远端写入受阻。实读15AM、14I、15AT、15CV及15FF-R首分片，复用已有斗数原页证据及五行大义材料，不重复登记。根647条针对南斗六司/南斗經/南斗经/施秦生/DAO14_05/中書000059/1kg3n86pw58v6/五斗經的字面命中数 0；命中ID []；279分片未全查，不能断言新来源。

**天文名称层。** [《晋书斠注》卷11](https://zh.wikisource.org/wiki/晉書斠注/卷011)及[CTEXT对应段](https://ctext.org/wiki.pl?chapter=861218&if=gb)传文：南斗六星按南二/中二/北二分三组，分别天梁/天相/天府庭；南斗又称天机，注引《太平御览》有天厨庭异读。实际核[四库本《开元占经》卷61](https://www.shidianguji.com/zh/book/SK1586/chapter/1kg3n86pw58v6) l14，引《北官候》以天府、天关、天机、天同为南斗相关别名，并将二星组称天府廷、相、天梁；又引多家军国占、爵禄、寿命、分野义。北二为庭/廷、相/天相等异文、别名与组名均分别保留。古代作者引书或唐修晋史的时间不能直接下推至晋代或更早特定星名原页；未取目标原刊。天文中的二星组、整个星官的别称与命盘独立星位不是同一对象。

**南斗六司层与可定位实物。** [道教文化中心书目](https://zh.daoinfo.org/index.php?title=太上說南斗六司延壽度人妙經)注明正统道藏洞神部本文类伤字号、涵芬楼341、提要618；[台北故宫实物目录1578](https://digitalarchive.npm.gov.tw/Collection/Detail/1578?dep=P) l15–51，物号中書000059N000000000、王道化康熙52年1713楷书册、十六开三十幅，官方释文明确六司顺序：天府/天相/天梁/天同/天枢/天机；相应主司为司命、司录、延寿、益算、度厄、上生。馆方提供CC0低阶图、CC BY4.0中阶图与IIIF入口，本轮只实读馆目及释文，未核特定图页。天枢尊号含文昌，不能径作斗数文昌安星规则。南斗六司名单与斗数常见南斗六星集合（天府、天机、天同、天相、天梁、七杀）交集五项；六司无七杀，斗数南斗六星集合不含天枢。五名共同不足以说明天枢被七杀直接取代。北斗七名与此六司也不是十四主星的两个布列序列。

**断代反证**：施秦生2022《五斗經》成書年代及作者新考，[香港中文大学期刊PDF](https://dao.crs.cuhk.edu.hk/Main/wp-content/uploads/2022/09/DAO14_05_%E6%96%BD%E7%A7%A6%E7%94%9F.pdf)，实读印页181及183截图（index36、38）并读正文末段。作者指出南宋吕元素《道门定制》卷三的六司位号紧接小字说明出于南斗经、其余依旧例；据其校订体例提出这些神名是吕氏补入王钦若大中祥符年间《罗天醮仪》旧材料的解释。故不可直接以旧仪年代定六司经文年代。论文也辨析《皇宋通鉴长编纪事本末》南斗经与《宋史》星经异文，认为不足支持太宗朝已有此南斗经。其整组五斗经形成假说为1015–1074，或进一步限1067–1074，成都玉局观李垂英等道士候选；属现代研究判断，不是已核宋原本或独立确定首证。需核《道门定制》31册680中、653下及赵抃《成都古今集记》、贾善翔《猶龍傳》对应原页。1713册不是宋初原物。

**十四主星的实际机械分组。** 实读[《紫微斗數全書》现代受读卷二](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) l1082–1134、1251–1259。按地支顺行为正方向，紫微系偏移[0,-1,-3,-4,-5,-8]对应紫微/天机/太阳/武曲/天同/廉贞；天府系偏移[0,1,2,3,4,5,6,10]对应天府/太阴/贪狼/巨门/天相/天梁/七杀/破军。该受读文本呈6+8计算结构，不可把宗教的北斗七、南斗六或天文实际星体视作排盘直接分组。依既有15AM金四局初三例紫微丑、天府卯，重放：紫微丑/天机子/太阳戌/武曲酉/天同申/廉贞巳；天府卯/太阴辰/贪狼巳/巨门午/天相未/天梁申/七杀酉/破军丑。按古诀组合推得，不代表新核1581古叶或全盘。补身主原文：子午火铃星（保留传文疑异，不能直接纠成现代火星或铃星）、丑未天相、寅申天梁、卯酉天同、辰戌文昌、巳亥天机，输入生年支，与命主命宫支及南斗六司排序不同。此为下轮核原刻异文的独立任务，不改现有确定性实现。

紫微名称层以[《史记·天官书》传文](https://ja.wikisource.org/wiki/史記/卷027)中宫天极及紫宫作更早背景候选，不将紫宫整体等同斗数紫微单星；太阳/太阴为日月名称背景，具体斗数定位从星系偏移、非实测黄经，仍需追形成中介。七杀名称未在本轮南斗古文中获得独立前史证据，八字偏官七杀/其他神煞同名也不可自动并入。余九星目前五项南斗名号比较、三项紫微/日月背景及一项七杀待查，不等于九星来源已定。

NEXT：核早期《道门定制》《南斗经》及故宫1713册目标图页，追天枢/七杀差别和北斗、南斗、十四主星分组中介；紫微垣与帝星、日月虚拟落位、七杀在早期星命/禄命中的不同义项；早期明刻〈安南北斗诸星〉及〈安身主〉原页。R9待查重追加南斗六司/南斗經/南斗经/道門定制/羅天醮儀/施秦生/DAO14_05/五斗經/中書000059/中书000059/1kg3n86pw58v6/天府庭/天府廷/天廚庭/李垂英/成都古今集記/猶龍傳/玉局觀/天樞度厄/安身主。全库查重未完、无新正式登记、无确证直传边、无Matrix或产品改变。transmission_impact=NONE，TW-OPEN-0059保持OPEN，不终验。


### 12i. 七杀同名异义、日月虚拟布位及三命/五星并存的中间证据（2026-11-27）

基线HEAD `ec34490fcef41723b7677312a8f9ba531b72d3d7`、tree `76c6e9f5739bf02090b7da1e2d91588e9ed6e4bb`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity触发。六权威blob及R1/R2未变，同一对话复用此前完整权威解析及五P0核阅。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。R8六候选已重放而4MB台账发布仍受阻。本轮根647条对濟度金書/济度金书/DZ0466/S.3326/S3326/Bonnet-Bidaud/洞微大限/bcb3335f94e0a0edc5f492f08e2c4a83字面检索命中 0 条（[]）；279分片未全查，不宣告无重复。复用15AM/14I/15AT、15FF-R及13ZW/14S已登记受读、原页及P4071证据。

**七杀三义，不擅定祖源。** [《紫微斗數全書》卷一受读](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷一)及[识典《新鋟希夷陳先生紫微斗數全書》对应段7356346219947458598](https://www.shidianguji.com/zh/mid-page/7356346219947458598) l9，七杀为南斗第六、火金、斗中上将；后者为另一电子转录，未见影像及书志，不能独立确定明版刊年或最早出现。对照[《三命通會》四库本卷5](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷05) l177，七煞/偏官以甲庚、乙辛的隔七相克及制伏区别为义；与斗数天府系固定偏移的计算类型不同。[《靈寶領教濟度金書》卷320](https://www.shidianguji.com/zh/book/DZ0466/chapter/1lp2905ukcu80) l51另列七杀于安宅凶方神杀名目，与岁破、劫杀等并列，本段没有七杀单项定位公式，不从名目推断具体规则。三种语境分别登记候选；12h的南斗六司名单无七杀，当前搜索尚无足以确认更早南斗第六星名为七杀的独立证据。不是证明早期不存在，也不以共同武职、权威语义证明命理借用。四柱七杀不改动，紫微七杀亦不重开。

**三命与五星同卷并存的具体技术桥（受读层，非宋元原叶）。** 上述DZ0466卷320 l51将三命和五星分别列操作程序，又要求法师二者兼备。三命：阳男阴女至未来节、阴男阳女至过去节；三日一岁、三时一月，原例七日三时折二岁五月（7×4+1=29月），生月甲戌顺行乙亥→丙子→丁丑、逆行癸酉→壬申→辛未，分别二岁五月、十二岁五月、二十二岁五月。小运男一岁丙寅顺、女一岁壬申逆。此为传统三命规则可复算例，时为传统时辰，非现代小时；七日令三时等转录异字待核，不以该例决定所有分秒边界。五星：官历查出生太阳宿度/宫，自此宫按生时顺数至卯安命，官历查出生太阴宿度/宫安身；十二黄道宫按日月五星配属，洞微大限与小限/飞限、竹罗限等九种限法并列。其中洞微大限以命宫起，16、26、37、52、60、67、78为文中不同过宫年龄节点；不能与斗数每宫十年的大限等同。五星安身以太阴宫定位，与12e敦煌对宫说、12f日本命宫定义及15AT斗数月时安身均须分开。此为同卷两技术并用的直接受读证据，而非紫微由三命/五星混成的定论。[道教文化中心书目](https://zh.daoinfo.org/index.php?title=靈寶領教濟度金書&variant=zh-hant)明确南宋甯全真授、宋末元初林灵真编，原书据考仅12卷、正统道藏扩至320卷及目录，含元明增修；故卷320术文不能不经版本分层就标为南宋或林氏原作。下一步定位涵芬楼第263册及正统道藏邇字号目标叶、早期十二卷本与周思得后编对应段。

**紫微、日月的天文层反证。** [《晋书斠注》卷11](https://zh.wikisource.org/zh-hant/晉書斠注/卷011)传文区分紫宫垣十五星（又称紫微，帝座/宫垣意象）、北极五星、钩陈与天皇大帝；不是紫微单一恒星的坐标。实查英国图书馆[IDP S.3326馆目](https://idp.bl.uk/collection/7861395E5F814419BA05483EAB254832/) l27–67，日期字段649–684、说明文字又称可能8世纪初，保留其内在断代张力。Bonnet-Bidaud等2009[原刊PDF](https://www.epfl.ch/labs/lastro/wp-content/uploads/2018/07/Annexe-05-Bonnet-Bidaud_et_al_2009_DunhuangStarAtlas.pdf) 实截图index6/7/9（印页45、46、48），p46 Fig4为同一敦煌星图第13幅北极投影的论文印刷图，图中实际星点、线及星官题字可见，p48 Table3为现代拟合，非原图数字替身。p50–51正文作者以避讳字、书写与天文等证据提出649–684，未做碳14测年，星图天象时代与月令文本时代分离；未获取native图或逐字核校，不把论文印刷图当新物理见证。实际星图的极区坐标和星群结构不等于斗数十二地支环。古代紫微垣、北极星、帝星及现代极星不能互换。

**机械检验：固定安日月不等同天文黄经。** 实读[《捷覽》现代受读](https://shixingji.club/public/ziweidoushujielan) l279–311，复用15AM已登记金四局初三/初八及紫府斜对例、12h布星序列。取子=0至亥=11，紫微宫z，天府f=(4-z) mod12，太阳s=(z-3) mod12，太阴m=(f+1) mod12，则(m-s) mod12=(8-2z) mod12。实际枚举12个z仅得六种偶数宫差0/2/4/6/8/10（每种2次），而不是天文黄经连续变化；这里的宫差不是角度观测，不能将0当真实朔、6当真实望。初三金四局紫微丑、天府卯、太阳戌、太阴辰；初八同局紫微卯、天府丑、太阳子、太阴寅。两例机械差由6变2，非真实日月相位复算。对应原文按局生日安紫微及固定相对位置，不输入官历日月宿度；对照DZ0466五星术以官历定太阳太阴，存在实质计算差异。此为当前传文函数的可证数学性质，不是断定何时发生历史改造；1581《捷览》原刻目标图尚未获取，不以现代点校确定首证。

补充候选：2019《中国科技史杂志》40(2):146–160 [《传世著作〈星命溯源〉与五代至明中国星命术的发展》摘要](https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/bcb3335f94e0a0edc5f492f08e2c4a83)，作者区分托名张果五卷的多时期编者，研究十二宫、二十八宿五行化及神煞交融，只有公开摘要，待查既有登记及公开原刊；不由张果题署断唐代。NEXT：核DZ0466卷320旧本、洞微限具体历代文本、子平大运原例及五星命身宫中介；沿七杀早期同名义项与十四主星明刻原图继续，补星曜从天文坐标到固定布位的实际历史缺环。待查重追加濟度金書/济度金书/DZ0466/甯全真/林靈真/洞微大限/竹羅限/七煞/七殺南斗第六/7356346219947458598/S.3326/Or.8210/S.3326/Bonnet-Bidaud/Praderie/Whitfield/星命溯源/bcb3335f94e0a0edc5f492f08e2c4a83。全库查重和新证据正式准入仍待完成，transmission_impact=NONE，TW-OPEN-0059保持OPEN，不改正式来源/Matrix/graph/排盘，不终验。


### 12j. 星命溯源的编纂层与洞微百六限的实数重放（2026-11-27）

基线HEAD `a27b4e84d6995283960c827b5b92320d409e7525`、tree `1547c8a7a98c17a282f56ccc25033d559d6b6ffc`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六权威blob及R1/R2未变，同一大对话复用此前完整解析及五P0核阅；1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。R8预发布重放成功但4MB台账发布受阻；本轮未找到已经验证、合规且不改变工作流权限的新发布通道，不重复上传或宣称完成。根647条对星命溯源/宋神秘/洞微百六/645726/BA54006682/1206554/bcb3335f94e0a0edc5f492f08e2c4a83字面检索命中 0（[]），279分片未完成全量查询；不据根检索认定新增。

**编纂史分层。** 实读[《星命溯源》四库提要](https://zh.wikisource.org/zh-hant/星命溯源_(四庫全書本)) l110–123，提要署乾隆46年十二月（1781纪年）。卷1《通元遗书》杂录托名张果，卷2《果憕问答》称明李憕嘉靖2年九月遇张果，卷3《元妙经解》题张果撰、郑希诚注，卷4《观星要诀》及卷5《观星心传口诀补遗》不明作者；提要自身推断郑氏编卷4、后人增卷5。不能把卷2神异叙事作唐代成书证据，也不能把提要编者对李虚中不取时的理解当作已终裁的八字史实。宋神秘2019《中国科技史杂志》40(2):146–160，[期刊摘要](https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/bcb3335f94e0a0edc5f492f08e2c4a83)及[转载引言](https://m.fx361.com/news/2019/1111/15517744.html) l14–24：作者提出五代至宋术士、元末明初郑希诚及明李澄等多层编纂，宫宿五行化及三阶段/流派、神煞与八字交融。摘要作李澄、提要传文作李憕，需核原卷自署及现代作者的具体辨证；不预先等同或拆为两人。转载全文需登录APP，未取得原刊全篇，不能以摘要复述为三个阶段的具体技术史结论。新增可定位[台北国图联合馆目](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=baf8bbe2f2144cd582796ceccfd8d8d3fDE0MDAxOA2.6xAL1H0xrIma1pYP47x8vmVpgmAWbp9ZE5r39F8H6bs_)、[数字典藏联合目录1206554](https://catalog.digitalarchives.tw/item/00/12/69/1a.html)同指故宫藏乾隆间写文渊阁本候选；非两件独立物。CiNii BA54006682为1930年代商务《四库全书珍本》另载体，CTEXT library res6840为影印入口；仅检索馆目/入口，未核影印原叶身份。已有13ZW提要引用应先复用。

**洞微大限：起年年龄节点与时长分开。** 实读[《星學大成》四库本卷7](https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷07) l111–163，题明万民英撰，〈洞微百六限起例〉总100年6月。按命15、相貌10、福德11、官禄15、迁移8、疾厄7、妻妾11、奴仆/田宅/男女各4.5、财帛/兄弟各5相加=100.5年。前七宫若以一岁为起点、半开边界，实际重放：
```json
[{"n":"命","d":15,"start":1,"next":16},{"n":"相貌","d":10,"start":16,"next":26},{"n":"福德","d":11,"start":26,"next":37},{"n":"官禄","d":15,"start":37,"next":52},{"n":"迁移","d":8,"start":52,"next":60},{"n":"疾厄","d":7,"start":60,"next":67},{"n":"妻妾","d":11,"start":67,"next":78}]
```
与[《灵宝领教济度金书》卷320](https://www.shidianguji.com/zh/book/DZ0466/chapter/1lp2905ukcu80) l51所列16、26、37、52、60、67、78节点完全一致。这里16等为进入下一宫年龄标签，非前宫年数；星学大成的逐宫正文还明确官禄37入51出、迁移52入59出、疾厄60入66出。尚未核清奴仆、田宅、男女、兄弟、财帛的精确布宫顺序、半岁单位和真实生日/虚岁换界，不以总数吻合补全未知。两书受读规则的前七宫数值匹配是具体结构关联候选；不自动认定直接抄袭、同一版本或历史最早年代。五代至明作者归属与卷320后增风险继续保留。CTEXT卷7 chapter645726检索片段相符但直接打开403，不能算独立原本。

**独立运限算法的比较。** 洞微小限按一岁命宫逆行一年一宫；洞微飞限进入大限宫后前两年本宫、第三四年对宫、再按阴阳宫取三合等（原文后段与例需另重放）；洞微大限不是均匀十年。四柱大运由生月干支、节距及顺逆控制，紫微十四主星家族大限由命宫/局数/方向控制、每宫十年，均不同于此。比较范围只限规则输入、宫序及年龄边界，不主张预测有效。12i中同卷三命五星并用支持技术共存但不能单凭十年、神煞或术语证明同源。下一步追万民英〈星家源流〉、〈洞微百六限〉及《果老星宗》相应原刻，继续考证宫宿五行化和命身宫变化，并核独立运限体系的边界。R9待查重补宋神秘/星命溯源/果憕問答/李憕/李澄/通元遺書/元妙經解/鄭希誠/觀星要訣/BA54006682/1206554/res=6840/645726/洞微百六限/星學大成/星学大成/百六限/相貌宮。未取得原刊/古叶、未完成全库查重与正式准入；transmission_impact=NONE，TW-OPEN-0059保持OPEN，正式统计、Matrix、图谱与产品不变，不终验。


### 12k. 晚明星平汇编的数字载体定位、宫度双主及十干官星映射（2026-11-27）

基线HEAD `836c2f0305c81c9ebec6c05cbb0bf49262dbc132`、tree `977475a24c62973aeb42630812eb0f040fc52b94`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六权威blob及两协议不变，同一大对话复用此前完整解析及五P0核阅；正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。R8六候选已重放而4MB台账发布受阻，未找到经验证的替代发布路径。实读14R/15I/15BZ/15CH旧报告及14R来源分片，复用 EXT-TIANWEN-14R-NCL-HARVARD-XINGPING-ZONGHUI-1611 等既有来源。不将原已登记馆目、宫度分判、十干变曜作为新发现或重计。

**1611本数字载体已定位，不等于已读目标叶。** [台湾国图联合馆目](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=ec7c6e87db3e450682730b956929836cfDkzNzYy0.iNUyTPtdmCRvYQ3Zuup7vvP8dhcjbhMJtIukIkRL8uc_)与[Commons六册入口](https://commons.wikimedia.org/wiki/Category:新刻星平總會命海全編)、[首册元数据](https://commons.wikimedia.org/wiki/File:Harvard_drs_53263996_新刻星平總會命海全編_v.1序、卷之首.pdf)相互定位：十卷首一卷，明万历辛亥1611积善堂陈奇泉刊，薛承爱遗稿、夏从仁编汇。数字对象DRS53263996、Alma990077551100203941；六册PDF共80+61+60+68+54+114=437个数字页（非437古叶），首册92,160,969字节，Commons公布SHA-1 c82b096e658b031b3a0e195cf3875cd25dc116e5（非本轮自行计算）。元数据记15行31字、白口单鱼尾、四周单边、框高21.8×12.4cm、2000年35mm缩微胶片，故数字图可能源于胶片而非直接彩色拍摄。Harvard [manifest](https://iiif.lib.harvard.edu/manifests/view/drs:53263996)及[Alma馆目](https://id.lib.harvard.edu/alma/990077551100203941/catalog)直开403；本轮未得目标原叶，不授原字权威。六册是同一馆藏书的数字分件，非六件独立古证。14R区分1877《增补星平会海》与1611《星平总会》，继续保持。

**编汇的明确自述与实际技术混合。** [识典HY1442卷首转录](https://www.shidianguji.com/zh/book/HY1442/chapter/1koboy2q7bbws) l6–7署万历辛亥冬、武夷夏青山、积善堂陈奇泉，序列三辰通载、五星子平、琴堂、果老、灵台等多家，并列子平、景纯、鬼谷等，说明删繁订讹及重增秘旨。可确认受读文本的编汇意图，不能从书目串自动划分每个标题、师承或实际引用祖本。l24–28同一卷首中，星命术既有宫主科甲星，也以生年十干配科名星（甲乙木、丙丁火、戊己土、庚辛金、壬癸水）；人马宫之对宫取水曜为科甲星，说明科名与科甲两个不同输入，勿与斗数化科等同。官星段解释甲干取辛为官，再从辛所属禄曜取紫炁；结合15BZ十干变曜表（甲火乙孛丙木丁金戊土己月庚水辛炁壬计癸罗）可作明确的复合映射候选：甲→辛→炁、乙→庚→水、丙→癸→罗、丁→壬→计。与卷首歌诀前四项一致；其余六项及原版讹字未校，暂不补成全表。此处借用干克/阴阳的官关系再投射到星曜，是术语与操作并用的证据，不等于子平十神直接来源或两术成为同一计算函数。星命星曜须另有位置输入，紫微四化使用另一组星曜与分类，复用15BZ反证。

**宫度双主的不同优先级，及四时五行。** [《古今图书集成》艺术典574卷](https://zh.wikisource.org/zh/欽定古今圖書集成/博物彙編/藝術典/第574卷) l155–215《张果星宗八》〈观星要诀〉以宫主、度主、身主为三主，并以春木、夏火、秋金、冬水、四季月土及节气分时；另分昼夜及五星迟留伏逆。 [576卷《张果星宗十》](https://zh.wikisource.org/zh-hans/欽定古今图书集成/博物汇编/艺术典/第576卷) l146–183具体例子宫虚日度：土为宫主、日为度主，三主优先序为身/度/宫，昼生重命度主、夜生重身度主；生我为恩、克我为难，仍须看季节与其他曜的制约。与15CH旧登记丑宫牛度、寅宫尾度双主相反作用对读，新增的是另一文本的优先序候选和季节输入，不假定跨著作统一优先级。四库总目卷111 [《吕氏摘金歌》《五曜源流》《五星考》《星平会海》相邻条目](https://zh.wikisource.org/zh-hant/四庫全書總目提要/卷111) l532–553则称立命宫所躔度最重、命主次、度主再次、身主又次；与张果星宗明确不一致，须保留批评者与原作者语境，不合成新诀。《五曜源流》虽以五曜命名却专论子平，以日干为主；《五星考》则为宫度及星曜神煞，另有单宿内分段五行异例；清提要认为星平会海取多家且有不合。此为后世目录评价，不作为预测有效性统计或早期作者定论。

NLC892-411999021002-92857《古今图书集成》第3153册[PDF](https://upload.wikimedia.org/wikipedia/commons/e/e8/NLC892-411999021002-92857_%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90_%E7%AC%AC3153%E5%86%8A.pdf)提取文本632–650含目标段，截图index10因20737671字节超限失败；OCR作月日行十二度等与维基十三度异，不能视为原页校勘，不更正或选定。优先取得单页高清图，核三主次序及月行数值。此后出汇编并非张果亲著唐本或原始果老星宗独立原刊。

NEXT：哈佛DRS53263996首册序及官星、科名、科甲目标叶；卷六/七子平段与五星段的具体对照；《五曜源流》《五星考》独立书目与目标原页；十干映射的剩余六干及紫微化科语义对照。R9查重补DRS53263996/990077551100203941/新刻星平總會命海全編/HY1442/積善堂/陳奇泉/夏青山/薛承愛/五曜源流/五星考/呂氏摘金歌/宮度主論/觀星要訣/科甲星/科名星/藝術典574/藝術典576/411999021002-92857；既有14R馆目等继续复用，未全库查重、未正式准入，不增计数。transmission_impact=NONE，TW-OPEN-0059保持OPEN，正式Matrix/graph/产品不变，不终验。


### 12l. 星平官星十干全映射重放与集成单页影像复核（2026-11-27）

新大对话独立恢复HEAD `e53bb7eb8df8c5b687124c2582589396e8863bb3`、tree `9f4789d9f2f075e74ea8d4a180e37787f0e6c983`。20 Actions中19 success、clean-training-system in_progress、无exact-HEAD continuity；R2六绑定吻合但未启用快路径，直接读取并解析六权威blob（普通state读取为空），复核五P0及TW-OPEN-0059，state 1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。279分片manifest与tree blob逐项比对零不符、source_count合计852，根647条相关词命中4条（含既有EXT-WIKISOURCE-XINGXUE-DACHENG-TIANCHU）；未遍历所有分片正文，不作无重复声明。实读15BZ及14R来源分片、12QD最新Matrix报告，复用已登记卷568/卷一和1611馆目，不增计数。R8台账发布阻塞未解除，本段仅追加现有研究检查点，不改权威JSON。

**十干正官到星曜的复合规则。** 实读[《星學大成》四库本卷一〈論官星〉](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷01)及[《古今圖書集成》艺术典568卷数字页31](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/31) l179–183，均以甲之官辛、辛之禄炁解释对禄。以15BZ十干天元禄序为映射L、阴阳相异的克我干为G，官星F=L(G)，工具层实际枚举十项：
```json
[["甲","辛","炁"],["乙","庚","水"],["丙","癸","羅"],["丁","壬","計"],["戊","乙","孛"],["己","甲","火"],["庚","丁","金"],["辛","丙","木"],["壬","己","月"],["癸","戊","土"]]
```
与星学大成受读官星歌十项10/10一致，集成受读以月代阴，属语境可解释的名称差异。识典[HY1442卷首](https://www.shidianguji.com/zh/book/HY1442/chapter/1koboy2q7bbws) l25–26戊项作攙倉且壬癸末句缺失、注文炁转录为无，不能据其他版本补写成1611原刻已证；本表验证的是明确受读规则，不是该原叶的十项字形。全表完成为12k四项机械重放的扩展。官星、催官、科名、科甲与十变曜天元禄为不同函数；例如甲的官星炁、催官金、科名木、天元禄火，科甲另需命宫对宫。不能合称紫微化科或子平正官星。

**已有扫描索引的正面影像复核。** 实开[卷568数字页31的单页图](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/97/Gujin_Tushu_Jicheng%2C_Volume_468_%281700-1725%29.djvu/page31-1920px-Gujin_Tushu_Jicheng%2C_Volume_468_%281700-1725%29.djvu.jpg)，返回可见三栏版面及中栏左侧官星段，能辨官星标题、首对甲炁乙水、末部壬月癸土及甲辛取炁的注文结构。限显示分辨率的目标段目视，未做native逐字校勘或图像哈希；不强判戊句末字及全部小字。[Commons数字文件元数据](https://commons.wikimedia.org/wiki/File:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu)注明123页、18.21MB、2016-10-17上传、来源为百度网盘而非明确馆藏原件。作品1700–1725编纂日期不能视为该扫描物理印本年代。15BZ已登记这一数字载体及卷次对应，故此为原有候选入口的目标段视觉复核，不是新增独立古本。清代汇编所收文本关系仍待明本校勘。

**同书两种参照系。** [HY1442卷七子平取格段（网页题卷八）](https://www.shidianguji.com/zh/book/HY1442/chapter/1kobozbi23jms) l5–9以日干、月令、财官印伤食煞取格，甲日酉月取官格，乙日申月取官格；卷首官星则以生年干经G及L选曜，再结合星曜宫度与运行状态。甲日酉月和甲年炁为不同条件/输出，不能互换。网页标题与正文卷次分歧保留，不改成已核原版。此为具体的星平技术并存及复合关系证据，而非紫微斗数直接来源、两术预测效度或子平正官首证。

NEXT：继续1611 DRS53263996卷首目标原叶，核戊句、壬癸缺句和《星學大成》明刻原表；沿《琴堂》对禄追更早有日期的操作实例，区分天元禄/官星/禄神/科名/科甲、星曜位置与紫微四化。保持南印度方盘、古籍卷四等原有上游未决路线。R9查重补Volume 468/卷568/官星/對祿/对禄/琴堂/1kobozbi23jms/論官星/十干官星之祿星；既有15BZ两来源复用，未完成全库查询，不正式登记新来源。transmission_impact=NONE，TW-OPEN-0059继续OPEN，正式统计不变，不终验。


### 12m. 琴堂妙曦的1282人物见证、1379序文层次与明刻《新刻琴堂五星》定位（2026-11-27）

同一大对话基线HEAD `c02e32931a243d38efaf95ad14918096dced6624`、tree `29a8e084a460460de7452d97940773111e33c311`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity；六权威blob逐项核对不变，复用上一轮已完整解析及五P0核阅，正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。根647条对琴堂/妙曦/季董宗舒/黃秋山/黄秋山/17008/411999028759/文山集/宋明时期黄道十二宫/ee3455be9d91293f66d896f31145a013/從域外秘辛/从域外秘辛/韋兵/韦兵命中0；实读15BB、15BC及15BB分片，证明根无命中不等于全库无相关文山集条目（已有卷13/四部丛刊卷9而非本轮卷21）。279分片正文尚未全查，不正式准入，既有R8大台账写入阻塞仍在。

**人物与术法年代分开。** [《文山集》四库本卷21〈纪年录〉](https://zh.wikisource.org/zh-hant/文山集_(四庫全書本)/卷21) l195–197，壬午（至元十九年1282）下的鄧傳雲段确见“初閩僧妙曦號琴堂以談星見”，并叙其进言土星犯帝座。这是后传纪年录的明确人物/活动纪年线索，并非琴堂出生日期、文天祥亲笔证言、对禄术法或预测验证。卷首l115说明正文和注释来源不同，注杂取鄧光薦丞相传等； l198–200并及1323、1341后事，不能把整卷定为文天祥生前原作。CTEXT chapter142364 行82检索返回同段，但直接打开403；不算另一个独立物理见证。韦兵《从域外秘辛到本土知识：《星学大成》所见10～13世纪的星命术及其中国化》（《唐宋历史评论》第十一辑，当前[转载](https://www.astro-read.com/arcview/252) l22及[书目](https://www.sanmin.com.tw/product/index/012069537) 可定位，未核原刊页码）将辛未授业纪年解为1271，并推测妙曦即琴堂文本作者、吕逸斋为师；六十年循环纪年及注释脱字须另核，不能据1282人物活动单独确定1271授业或全部琴堂篇作者。

**1379自署序与多层编纂。** [《星學大成》四库本卷8](https://zh.wikisource.org/zh-hans/星學大成_(四庫全書本)/卷08) l115–123：卷首先为易水育吾子的编者序，称虚实五星结合四柱与星曜、搜集并改编六十四条，认为可与子平互参；后接虚实五星源流序，明注经编者笔削润色，洪武十二年正月十九日署括苍龙泉季董宗舒，追述1373受蒲庵来复授书及灵椿、普澄、慧月等传递，又叙1378后与叶季原、杨文叔校订。保留“季董宗舒”自署与其他篇题“季宗舒”的异称，待人名消歧。黄秋山前言自称学琴堂二十余年，并称吕逸斋玉板歌经过琴堂摘编。三层署名、序文纪年和先前传说不能合并为一条已证唐一行至元明师承；原刻目标页未核。 [卷24识典受读](https://www.shidianguji.com/book/SK1609/chapter/1m1elftaz71uj)与[CTEXT索引](https://ctext.org/wiki.pl?chapter=604962&if=gb) l106,109将琴堂与耶律、子平等取用分开，并述年/月/日/时及胎元的虚实处理。传文“傳授呂逸齋”存在方向歧义，现代韦兵补“於”为解释候选，不静默修字。原先对禄的十干完整公式仍只核到明清受读，不能直接移到1271或1282。

**具体复合规则，而非纯粹名词相似。** 卷8 l123的坐实例以命宫子取土为命主，火/罗为生我曜；再检用曜所居地支是否见于出生四柱的四个支。抽象为两个独立条件：生我关系 E 与地支集合成员关系 S；用例四支卯戌午未，若用曜在午则S=true、在申则S=false。此为受读文字明确的可重放成员判定，不将其推广为完整琴堂断法、真实预测或紫微地支宫规则。与十二宫主、实际星曜位置及四柱共同使用，构成比同名官禄更具体的本土化机制。卷24年/月/日/时虚实与年龄区段（25/26–50/50至末等边界）须继续原页核对，暂不补足不明确的50岁交界。

**独立明刻定位。** Commons所载中国国家图书馆《格致丛书》善本号17008、胡文焕编、文会堂明刻、郑振铎跋，[第9册141225](https://commons.wikimedia.org/wiki/File:NLC892-411999028759-141225_格致叢書_第9冊.pdf) 48个数字页，收《新刻琴堂五星》卷一二；[第10册141226](https://commons.wikimedia.org/wiki/File:NLC892-411999028759-141226_格致叢書_第10冊.pdf) 41个数字页，收卷三四、附录及总断法例，另列《传授源流》一卷，是否同书组成部分待核实际叶。元数据指明同一馆藏套书，不算两件独立明本。第10册原PDF因10,756,359字节超过网页工具限额无法打开；第9册单页1封面影像可见，2–4页960px直接取图失败，未核目标正文或明确刊年，不授原字权限。明代胡氏活动年段不能充作本物件的精确刊年。此载体比清代集成汇录提供独立早期刻本追索入口，尚未确认目标对禄段。

**现代研究的具体下一步。** 宋神秘《宋明时期黄道十二宫与二十八宿的竞争》，《中国科技史杂志》2025,46(4):614–627，[期刊摘要及注3](https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/ee3455be9d91293f66d896f31145a013) 明列宫度主三种优先候选，且指琴堂卷4/8/24/25与集成卷589/590可比；仅公开摘要、注释，不冒充已核全文。中研院网站[《中国星命学中案例的运用》](https://www.ihp.sinica.edu.tw/~medicine/active/years/astro.PDF) 提取文字l426–445区分琴堂格局示例与个案；截图index13/14中文字渲染为空，故保留为提取文字候选，不能称原刊视觉核读。卷589/590对禄字面检索未命中，有限检索不是全书不存在的证据。

NEXT：优先找17008卷一至四的可用目标页和季董宗舒、蒲庵来复、吕逸斋、黄秋山的独立记载，核辛未及对禄原句；再循韦兵指出的《秤星灵台秘要经》洞微大数/限歌与《星學大成》卷7、通志梁嗣真书目做独立年代和算法对照，继续南印度方盘和希腊化、伊朗中亚等上游路线。R9查重追加妙曦/琴堂和尚/呂逸齋/吕逸斋/季董宗舒/季宗舒/蒲庵/來復/灵椿/靈椿/普澄/慧月/黃秋山/黄秋山/指金虛實五星/17008/411999028759/141225/141226/文山集卷21/142364/韋兵/韦兵/從域外秘辛/从域外秘辛/ee3455be9d91293f66d896f31145a013/astro.PDF/秤星靈台秘要經/梁嗣真。全库查重和R8正式准入未完；transmission_impact=NONE，TW-OPEN-0059保持OPEN，不改变正式来源、Matrix、图谱、算法或终验状态。


### 12n. 秤星经书目分层、洞微大数十二宫全量重放及年龄异文（2026-11-27）

同一大对话基线HEAD `5856254437e959e3252cf7d3c2065e4634100187`、tree `903ac05d64766b4892b0895dd441059acd7bd11b`。20 Actions中19 success、clean-training-system in_progress、无exact-HEAD continuity；六权威绑定不变，复用本大对话完整权威解析及五P0核阅，正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。根647条针对秤星/洞微/梁嗣真/郡齋讀書志/郡斋读书志/靈臺經/灵台经/DZ0289/DZ0288/Kalinowski/Kotyk字面命中0，非279分片全库查重，已有12i/j及15FF-R上游记录继续复用。R8台账写入阻塞未解除，本段仅追加既有检查点，不增加正式来源。

**宋代目录明确记录域外来源假说。** 实读[晁公武《郡齋讀書志》卷14](https://zh.wikisource.org/zh-hant/郡齋讀書志/卷十四) l164–165，三卷《秤星經》不署撰人，以日月五星及罗计炁孛十一曜演十二宫宿度；对来源明言不知、或云天竺梵学，继而引中国古代星占文献为背景，对交初交中及炁孛也分别评价。此为宋代目录传文中的技术描述和当时的印度起源意见，不是确定南印度路线的记载，更非紫微斗数直接抄袭印度的证据。另据[道教文化中心索引](https://zh.daoinfo.org/wiki/秤星靈臺祕要經) l4–6，现存《秤星靈臺秘要經》一卷，与《靈臺經》同卷、正统道藏洞真部众术类薑字号、涵芬楼136、新文丰8、三家本5、提要288。不同书名、卷数与目录年代不得视为同一传本；该索引另提出窦子通及扶风隐者相关题名候选，未作实物校勘。编号体系不一：[识典众术类入口](https://www.shidianguji.com/zh/library/30078) l23分别列靈臺經/秤星靈臺祕要經、涵芬楼影印明正统道藏底本；点击DZ0289实际404，不将目录链接当成目标原页已读。

**断代层。** [《秤星靈臺秘要經》受读](https://zh.wikisource.org/zh-hant/秤星靈臺秘要經) l139第一人称叙乾宁中删节某禳法；索引据此推唐末撰人，乾宁纪年本身不为两首附录歌诀精确断代，也不据叙述认证郭璞、一行或李筌为作者。韦兵[转载研究](https://www.astro-read.com/arcview/252) l13提出晚唐五代洞微古书及梁氏归属，为现代学术假说。清代[《古今圖書集成》經籍典451卷](https://zh.wikisource.org/zh/欽定古今圖書集成/理學彙編/經籍典/第451卷) l1490–1515行年类确列道士梁嗣真《洞微歌》一卷及相邻注《洞微限》一卷，且另列人元百六限；l1460三命类又列《秤星經》一卷。该后出目录是鄭樵条目的可查旁证，未作宋版原叶核查；CTEXT通志略 chapter72736 的检索片段OCR紊乱且直开403，维基通志卷068虽见五行类开头、梁嗣真/洞微未检出，不据此否定原载。书目中相邻题名也不能证明现存文本即梁氏著作。

**十二宫全量机械重放及例证异文。** 实读秤星受读 l186–194，对地支列基础年数：卯15、辰10、巳11、午15、未8、申7、酉11、戌亥子各4.5、丑寅各5；依顺序累积，以虚拟第一岁为标签起点（半开区间仅为研究重放约定），工具层实算十二项：
```json
[["卯",15,1,16],["辰",10,16,26],["巳",11,26,37],["午",15,37,52],["未",8,52,60],["申",7,60,67],["酉",11,67,78],["戌",4.5,78,82.5],["亥",4.5,82.5,87],["子",4.5,87,91.5],["丑",5,91.5,96.5],["寅",5,96.5,101.5]]
```
总100.5年，与[《星學大成》卷7](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷07) l116–121十二宫按宫名配给的时长多重集合完全吻合，且按卯起命可复用12j前七宫节点16/26/37/52/60/67/78与濟度金書对应。此为卯宫示范下的对位，不能误将绝对地支位置或虚岁标记认定为所有出生盘唯一执行政策；末五宫名称仍待独立核实。两书受读昼生火在巳例，一处写25，另一处写26/27且注26；累积前两宫25年，首岁标签进入巳为26，因此25和26可能为经过年数与年龄标签差，但27无法由此直接解释，保留异文，未见早刊不得纠字。秤星称百为准、遇善恶增减半，星学大成称百六为100年6月；固定时长基础模型和依据星曜的调整层分开，不把100.5解释为寿命预测或一律100岁。以卯宫15年为例，若仅作单项半数加减算术候选，则增半22.5、减半7.5；适用条件、多个调整顺序及边界未核，不运行断命。

**对应歌诀不是字字相同。** 秤星l176与星学大成l193–206开头同句，均按昼夜及三方主判火土作用，且均以本宫、对照、三合无曜定义空限；但前者计都注出现双鱼壁宿及室奎次等，后者写白羊奎娄，另有歌句差异。按结构记录平行/异文，不断定单向抄传或后见证可无条件补残本。现有[道教组织扫描PDF](https://www.daoist.org/BookSearch%28test%29/list010/a8-019.pdf)题录二经同卷，实际截图index7/印页0190显示的是《靈臺經》十五、十六段及星曜力分，而非目标洞微歌；index11/12截图失败；文本尾部至0193亦未核目标图，不能赋予《秤星》原字权限。保留误命中/访问边界，继续找涵芬楼136或可靠同物件分件。

NEXT：核《通志》原条及一卷/三卷秤星书目关系，核洞微歌原页、白羊/双鱼与宿度的异文，比较七强五弱、三方主、宫度力量分数与希腊化及印度 horoscopic astrology 技术。沿韦兵文中《三辰通載》三十四卷与日本静嘉堂三十卷影抄本开展可访问性核查；与此前南印度方盘、1581古叶及琴堂源流工作保持并行未决。R9查重追加秤星經/秤星经/秤星靈臺祕要經/秤星灵台秘要经/靈臺經/DZ0288/DZ0289/洞微大數休咎歌/洞微限歌/百六吉凶歌/梁嗣真/郡齋讀書志/郡斋读书志/薑字号/涵芬樓136/Kalinowski/Kotyk/三辰通載/三辰通载/錢如璧/钱如璧/静嘉堂/靜嘉堂。未完成全库查重、新证据正式准入或R8台账发布；transmission_impact=NONE，TW-OPEN-0059保持OPEN，正式统计、Matrix、图谱与排盘不变，不终验。


### 12o. 《三辰通載》34/30卷书目、紫炁异文与十变曜差异重放（2026-11-27）

同一大对话基线HEAD `0375be50231964b701b13babd19c28fdd6a0a627`、tree `bbf2bf96f63f2b93d45e286f405d0adf1644b6bc`；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity；六权威blob不变，复用本大对话完整解析及五P0核阅。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。根647条针对三辰通載/三辰通载/錢如璧/钱如璧/趙江紅/赵江红/250431513/7461522579262537769/7568279811106275371/皕宋樓藏書志/皕宋楼藏书志/聿斯經/聿斯经字面命中0；非279分片全库结果，复用15BZ及12k–n。R8大型台账发布阻塞尚未解除，本段追加已有检查点，不改正式权威JSON。

**书目与实物分层。** [《文獻通考》四库本卷220](https://zh.wikisource.org/zh-hant/文獻通考_(四庫全書本)/卷220) 引陈氏著录嘉禾钱如璧编《三辰通载》34卷。清陆心源[《皕宋樓藏書志》卷51受读](https://www.shidianguji.com/zh/book/CADAL02091390/chapter/1lb03jo5xvbc4)及[CTEXT对应条](https://ctext.org/wiki.pl?chapter=718738&if=gb&remap=gb) l72–75标影写宋刊本30卷，记录卷1–3星宫局格、4–25各曜、26–28清台120格、29洞微百六限、30竹罗三限，推测首尾具备而无缺。两平台同一著作转录非独立实体。赵江红2020《静嘉堂藏孤本〈三辰通载〉考略》（《中国典籍与文化》2020(2):131–144，[期刊平台摘要](https://ccj.pku.edu.cn/Article/info?aid=250431513)）反认为末四卷亡佚、部分文本可在明《星学大成》找回，并判南宋中期成书、清人影宋抄、陆氏旧藏。仅核公开摘要，未读原刊全文或静嘉堂馆藏原叶，后四卷具体篇章、传抄谱系保留待证。日本[1930静嘉堂汉籍分类目录NDL1787678](https://lab.ndl.go.jp/dl/book/1787678?page=331)可定位术数类起于0243.jp2；本轮只核目录导航，未定位书名目标图。国书数据库泛搜索误命中日本著作，不计来源。

**可查正文与载体边界。** [识典《三辰通载》目录7461522579262537769](https://www.shidianguji.com/book/7461522579262537769/chapter/1loio46bnc3kq)及另一书号7568279811106275371目录，前者可访问章节正文、后者目录OCR串列严重；书级直开失败，未确认两数字载体底本是否相同及与静嘉堂影抄本的原件绑定。故以可查转录为候选受读证据，不称原本已核。前者明确卷1含命身宫、十二宫、胎元，卷2七强五弱、昼夜、三方、科名/科甲、官星/催官、十变曜等；卷3强弱、宫曜及格局；书名目录与正文对照优于只据现代术语猜测古法。

**紫微/紫炁的具体异文。** CTEXT上述陆氏藏书志转录卷18–19作天乙紫微星；识典目录及[卷18紫气论](https://www.shidianguji.com/book/7461522579262537769/chapter/1loio4iowrx1m) l8–13明确天乙紫气，称木之余、28个月一宫（原转录句首有讹疑）、28年一周天。12乘28个月=336个月=28年，算术吻合。该定位机制不同于斗数按局数/生日定位紫微；既有18星受读同名紫气线索不得替代具体传承证据。现阶段优先核陆氏目录原图及静嘉堂卷18/19物理字形，不能先判目录原著误字、OCR错误或真正异名，更不能据紫微二字将南宋五星术当作现代十四主星斗数。紫微名称线索与紫炁计算机制分开。

**十干变曜：同结构但不可直接复制。** 复用15BZ《星學大成》[卷1〈变曜歌诀〉](https://zh.wikisource.org/zh-hans/星學大成_(四庫全書本)/卷01) l183–185（十曜次序火孛木金土月水炁计罗、十类禄暗福耗荫贵刑印囚权），按已验证的轮转法，比较《三辰通载》[卷16水星论](https://www.shidianguji.com/book/7461522579262537769/chapter/1lomxidf239cf) 与卷18紫气论显式十干赋值。工具层实际计算按甲乙丙丁戊己庚辛壬癸顺序：
- 水曜：星学轮转[刑,贵,荫,耗,福,暗,禄,权,囚,印]；三辰[刑,贵,印,耗,权,暗,禄,福,囚,荫]；6/10字面一致，丙戊辛癸四干不同。
- 炁曜：星学轮转[印,刑,贵,荫,耗,福,暗,禄,权,囚]；三辰[阴,刑,贵,印,耗,权,暗,禄,福,囚]；6/10字面一致，甲丁己壬四干不同。其中甲阴是否荫/蔭、乙魁刑是否两标签、己权兼催官及壬福兼正魁均属待核语义/原字，不将额外角色合并为十变类别。两曜合计12/20字面一致，不宣告其余八曜的规则。
- [三辰〈定官星／定推官星〉](https://www.shidianguji.com/book/7461522579262537769/chapter/1loio48ilcnqr) l80–94，官星取第十宫主，推官另按十干给定曜，非12l的正官干→天元禄映射。例甲推官金，后者为炁；不把两个不同标题直接判为版本讹误。同页l53–66科名按干五行、科甲按命宫对宫主，与12k的具体输入一致；仍非紫微化科。按角色、输入、输出分别登记候选，勿用后世表默默修正宋书转录。

**洞微规则第三见证。** [三辰卷29起限](https://www.shidianguji.com/book/7461522579262537769/chapter/1lomxizhdeqrz) l10–16给全十二宫时长，15/10/11/15/8/7/11/4.5×3/5×2合100.5年，和12n基础时长同集合；卯命巳火例保留26/27及注文26，与《秤星》25不统一。另[卷29增减及行年小限](https://www.shidianguji.com/book/7461522579262537769/chapter/1lomxizl62kun) l8–18,55–61及后段列不同星曜状态加4/2/1年或减半、交限须考虑出生月日时；小限由1岁命宫起，逆行每年一宫，男女同向，生日交接。以卯命为候选示例，1–4岁卯寅丑子，13岁回卯；不将其当作斗数小限（需独立起法及方向）或四柱小运。增减仅列单状态候选，不推断多曜叠加或采用生日/虚岁统一政策。与12n的统一半数调节候选形成具体差异，后者不可代替此分层法。

NEXT：优先取得赵江红原刊公开全文与静嘉堂原件目录书号/授权公开影像，核陆氏藏书志紫微/紫气原字；逐曜建立10×10表但先定位各曜正文与版本，查《三辰》卷1的聿斯经、琅玕经及旺宫星度、七强五弱宫来源，再对照希腊化/印度技术原典。R9待查重补三辰通載/三辰通载/錢如璧/钱如璧/趙江紅/赵江红/250431513/7461522579262537769/7568279811106275371/皕宋樓藏書志/皕宋楼藏书志/718738/1787678/天乙紫氣/天乙紫微/聿斯經/聿斯经/琅玕經/定推官星/1loio48ilcnqr/1lomxizhdeqrz/1lomxizl62kun。继续保留南印度方盘及其他上游未决事项；未全库查重、未完成R8写入及正式证据准入，transmission_impact=NONE，TW-OPEN-0059保持OPEN，不变正式来源、Matrix、graph或排盘，不终验。


### 12p. 聿斯经—Dorotheus的具体技术平行及《琅玕经》引文边界（2026-11-27）

同一大对话基线HEAD `46d84523f81d76da20467324f0591cdb9d92a0c1`、tree `668dd07a5f7dfa4df244955cb582fd3bf87fba1b`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity；六权威绑定未变，复用本对话完整权威解析及五P0核阅。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。根647条对聿斯/琅玕/Dorotheus/SCIAMVS_15_105/Mak/Kotyk/李彌乾/李弥乾命中0，但13ZW已登记Mak 2014及P4071，实读13ZW报告和其分片复用，不重复登记。279分片全库检索未完成，R8大型台账发布阻塞未解除，本段只追加原检查点。

**书目与译传假说。** 实际核读 Bill M. Mak, *Yusi jing: A Treatise of “Western” Astral Science in Chinese and Its Versified Version Xitian yusi jing*, SCIAMVS 15 (2014), 105–169，[期刊原刊PDF](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf)截图index1/23/24（印页106/128/129）。p106引《新唐书》59（中华书局p1548）贞元785–805李弥乾传自西天竺及译者条、陈辅四门经；另引《通志》68（p801）五卷梵书、汉译二卷及陈辅重修、徐氏续歌、安修睦撰歌诀等相关书目。作品首次著录、译传事件时间与今传版本分开。维基《新唐书》卷59受读对李彌乾/都利的字面find未命中，本轮所核为Mak论文中引录的目录，未见中华书局目标书页或古刻。题名聿/韋/吠/車等转录、译者字形异读待核，不自行补全。Mak p128 Table2对十二宫、三分性与昼夜、旺度、出生第三日月位、Lots及行年比较；p129提出Dorotheus作品经西亚/中亚语言与东方基督教群体传入的模型，特别中古波斯语为候选，非存世汉译底本身份已证。另读 Jeffrey Kotyk [Iranian Elements in Late-Tang Buddhist Astrology](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf)提取文本pp35–36，截图index11超时；其结论援引Mak，不能作两次独立原文校勘。Li Su李素与译者身份联系为现代候选，不据此消去目录译者异读。史料的“西天竺”传来地点与著作希腊化知识来源、传递语种、经行路线、南印度盘式各为独立问题。

**七曜旺度的三组精细比较。** Mak p143实际截图（index38）列校订文及校记；p144实际截图（index39）列P4071引句和《瑯玕經》引句。对照[《三辰通載》卷1受读](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1loio4766bv2h) l104–106，日白羊19、月金牛3、土天秤21与Mak所列Dorotheus I.2三个星座内度数3/3相符。水星双女的二五/三五、金星室/奎为Mak明确标注的校订，不能把其修订文字当原叶；《三辰》水三五为另一传文旁证。火星磨蝎四与七，Mak用中国宿度换算联系28°，该解释不等于四或七直接等于28；木星鬼宿、金星室宿度并非相同坐标表达，需具体宿界及度制。原始360°黄道与365余中国周天度、宿内度、整数星座序须分开。不能未经换算说七项全部精确等同，更不能把星曜旺度等同斗数庙旺表。P4071原有证据为同一写卷（13ZW/14S已定位），Mak p144引P4071r3col5–6的水居双女与XXDC17.2b所署《瑯玕經》平行，后一文另列官职、宫宿条件，非全篇相同；未取得《琅玕经》独立原本，不断定两经为同书。复用[《三辰》另一目录](https://www.shidianguji.com/zh/book/7568279811106275371/chapter/1li0jioc3iux6)的多曜琅玕节要线索，OCR串列不可作校勘。

**行年与Lots的机械重放。** Mak p151截图（index46）XIII的年行由东出命宫、每年一宫、生日交接；同页XXDC7.20b洞微小限明确逆移及不分阴阳，注区别天轮顺行与地盘逆行。与12o三辰小限是具体技术结构平行，不能只比较“顺逆”二字而忽略坐标。取示范命宫卯、地盘逆序，以已满周岁t为非负整数，实际工具层重放t=0,1,2,11,12,13 → 卯寅丑辰卯寅，12年循环；此为受读规则示例，出生时刻交界与岁标签须按具体版本保留，不移植紫微小限。Mak p146截图（index41）VII及注21另列相貌/福德变格：日生从日数至月、夜生反向，再从升起宫计相同距离。以抽象同向索引A、S、M in Z12及零起距离为测试约定，L_day=(A+M-S) mod12, L_night=(A+S-M) mod12。实际三个候选例(A,S,M)=(2,4,8)→6/10，(10,11,1)→0/8，(5,3,3)→5/5；只重放相对距离和昼夜互换，不裁定古文起数含首/含尾、福德宫与相貌名义的全部变体。它依赖日月实际星座及升点，与斗数福德宫/相貌或身宫定位输入不同。Mak的希腊化对读指向技术渊源，仍需独立读Dorotheus校本；本轮未取得希腊语、巴列维语原本或唐代全译本。

NEXT：核《聿斯经》不同引文系统、《琅玕经》在三辰各卷的实际引文题署，核Mak原刊其余校勘及P4071对应原叶的逐字校读，核Dorotheus I.2/IV.1可访问的阿拉伯译文及批判校本；继续印度及伊朗中介、南印度方盘等平行路线。R9待查重追加SCIAMVS_15_105-169_Mak/聿斯經/韋斯經/吠斯經/聿廝經/都利聿斯/西天聿斯/琅玕經/瑯玕經/李彌乾/李弥乾/李素/陳輔/Dorotheus/Carmen Astrologicum/Pahlavi/東方景教/2754DfNUyFU/年度profection/相貌福德/1loio4766bv2h。已有13ZW相关登记优先复用，未完成全库查重、未正式准入或恢复R8台账发布；transmission_impact=NONE，TW-OPEN-0059保持OPEN，不改变正式计数、Matrix、graph或排盘，不终验。


### 12q. 多罗透斯英译本实核与P4071星曜坐标、文本异义反证（2026-11-27）

同一大对话基线HEAD `60aaffa60a240759aa62c689366b50d54186decb`、tree `91b307baf0633991863a841f2f1bbda9c1c67e8a`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity；六权威绑定未变，复用本大对话完整权威解析与五P0核阅。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。实读13ZW来源分片、14S早期命例报告，复用EXT-TIANWEN-13ZW-ISAHAYA-LIN-2017及EXT-TIANWEN-13ZW-MAK-2014、P4071馆目，非新增独立实物。279分片查重及R8大型台账发布仍未完成，本段只追加既有检查点。

**独立于Mak比较表的校译见证。** [Perseus目录](https://catalog.perseus.org/catalog/urn:cts:greekLit:tlg1337.tlg001.opp-ara2)定位Pingree编1976 Leipzig Teubner初版，阿拉伯文本目录页323–330、332–427（非古抄本纪年）。实际核[Skyscript获许可重刊Book I](https://www.skyscript.co.uk/dorotheus1.pdf) index1/显示p2（Teubner pp161–162），I.1日夜三方主与I.2七曜旺度，七项对应太阳白羊19、月金牛3、土天秤21、木巨蟹15、火摩羯28、金双鱼27、水处女15，反向180°为落陷；三项12p对应数字已独立于Mak二手表核实。I.1例白羊三分组日生首日次木末土，夜生首木次日末土；未把三分主序视为中国地支三合或五行局。此是现代英译及重刊影像，非希腊文原卷、巴列维文本或阿拉伯古抄本实读。未复制整段受版权约束的译文。

**P4071数值反证与坐标边界。** 实核Isahaya/Lin 2017 [J-STAGE原刊PDF](https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_pdf/-char/en) index9/11/13/14即pp162/164/166/167。Table1所列古代宿度转换后的现代黄经范围、Stella Navigator 10复算范围，均为论文数据而非本轮星历独立复算。实际工具层算术重放：月亮古区间157.21–174.10°与现代294.30–295.07°最小间隔`120.2`°、最大`137.86`°；计都289.29°与候选升交点285.34°相差`3.95`°；紫炁130.63–139.64°覆盖作者近地点137.8°，但独立28年周期模型约123°距区间下界`7.63`°。区间比较只检验数值，不解决历法、坐标、岁差或候选模型真伪。p167作者明确保留紫炁计算不确定，并在注78记载第78、84、96行罗计定义并不始终一致。日本宿曜及七曜攘灾决罗睺升交点、计都远地点的规则与P4071该组罗睺降交点、计都升交点候选不同；月孛远地点候选不与紫微斗数虚拟星安法混同。不以单一位置命中定夺全部行年或统一星曜本体。

**训诂与几何纠偏。** p162注54作者将命宫译作身宫是依据《星学大成》卷6的编辑解释，不能视为古卷原字已纠正；注57将处女与摩羯之间三个中间宫称90°，但两宫起点150°/270°、相距`120`°，标准三合为120°，中间三个整宫共90°与两宫起点间隔120°不可混用；两个行星实际经度仍需原数。注58指出木星宝瓶而火星处女，并非同宫；水火同处女的读法为候选，不直接修原卷。注59保留康遵挪用同一三合关系和失传《聿斯经》异本两种解释。P4071的命图本身缺失，论文表与后世复原均不是存世古代命盘图像。

**2025年研究进展的证据边界。** [葛业静研究转载](https://www.astro-read.com/arcview/241) l11–32,42–52,124–126提供月宿直与佛经宿直、二十八宿—十二宫对应、天运行年复原以及曹延恭身份候选；与13ZW已登记的2025摘要核对，不新增独立出版物。转载有明显文字异常（摘要太阳张与正文太阴张/翼、佛经所引序列不完整），不作原刊校勘或终裁；作者假说包括查《大集经》得月亮位置、单一命例、廿八/卅八讹字、星历表粗略及行年多月覆盖，均保留待原刊与原叶复核。不得据现代天象不符就认定造假或推断预测准确率。

NEXT：优先定位并核校P4071第78/84/96行原叶与《郑氏星案》对应星曜定义，核葛业静2025原刊与《大集经》卷42目标字句，按相同历法/坐标比较星曜实算；追Perseus所列阿拉伯校本及希腊残文、印度旺度和罗计独立定义。继续R8台账发布、R9全库查重、南印度方盘与其他原有上游路线。R9补Perseus URN tlg1337.tlg001.opp-ara2/dorotheus1.pdf/Isahaya/Lin/Entangled Representation/葛業靜/葛业静/astro-read.com/arcview/241/鄭氏星案/郑氏星案/曹延恭。未全库查重及正式准入，transmission_impact=NONE，TW-OPEN-0059保持OPEN，不变正式计数、Matrix、graph、排盘，不终验。


### 12r. 郑氏星案传承归属、存世圆盘影像与子时中分实例（2026-11-27）

同一大对话基线HEAD `b669ec7dfbb28061b519db3a821689797926c73a`、tree `6471b2ff4a36207c20bac9a537e31ec952c820b7`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity；六权威绑定不变，复用同一对话完整权威解析及五P0核阅。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。根647条对郑氏星案、温州经籍志、陆位、古今律历考、天经或问、子时中分繁简组合字面命中 `[{"id":"EXT-WIKISOURCE-GUJIN-LULIKAO-V49-DATONG","title":"《古今律历考》卷四十九·万历二十四年丙申岁闰八月朔日食历〈大统〉"},{"id":"EXT-WIKISOURCE-GUJIN-LULIKAO-V50-SHOUSHI-PRECISION","title":"《古今律曆考》卷五十·萬曆三十三年乙巳歲二月望月食曆〈授時〉"},{"id":"EXT-ZIWEI-ZHANGGUO-NIJL-1594","title":"《新編評註通玄先生張果星宗大全》"},{"id":"EXT-ZIWEI-ZHANGGUO-TOHOKU-HIRAYAMA-GUANGXU7","title":"《新編評註通玄先生張果星宗大全》卷之7-8"},{"id":"EXT-ZIWEI-ZHANGGUO-NLC-PRINCETON-NJPX95-B1857","title":"《新編評註通玄先生張果星宗大全》NJPX95-B1857"},{"id":"EXT-WIKISOURCE-XINGYUNLU-V1-SHOUSHI-YING-REVISION","title":"邢雲路《古今律曆考》卷一·授時諸應隨時改革與至元三十一年三應改定說"}]`，279分片全库查重未完。大型台账R8发布阻塞仍未解除，本轮无新正式来源，仅追加既有检查点。

**人物、案例及编纂并非同一时间。** [《古今图书集成》艺术典584](https://zh.wikisource.org/zh-hant/欽定古今圖書集成/博物彙編/藝術典/第584卷) l138陆位序称郑希诚为至元时温州安固人，星案为后人收集批辞；不以序文神异师承为历史事实。清《温州经籍志》[CTEXT chapter157396](https://ctext.org/wiki.pl?chapter=157396&if=gb) 检索片段l41/43转引陆位序，著录《果老星宗》卷十40条、地方志另称占词72张，并明确质疑术家辗转托名及羼窜；直开403，未校原页，不能把72张当存世40案的原全集。复用此前《星命溯源》四库提要的瑞安主簿、沧洲自署，人物生卒与案例归属待证。[《中国星命学中案例的运用》](https://www.ihp.sinica.edu.tw/~medicine/active/years/astro.PDF) l263–314，提取文字称40案、转引李光浦1998 pp301–302复原15案的出生时间从1312-12-27（案32）至1376-02-02（案8），并讨论星案的案例教学功能；截图index8/9中文缺字、仅显示数字及少量西文，非目标正文视觉校勘。该跨度是复原的出生时间、不是著书或施占日期，不断定皆为一人亲批、真实反馈或预测验证。

**实见后世星盘影像及日界证据。** [同一《集成》数字册469页57](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_469_(1700-1725).djvu/57)、[页63](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_469_(1700-1725).djvu/63)、[页65](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_469_(1700-1725).djvu/65) 分别实际打开网页图像链接（1920px请求、工具显示缩图），可见卷584首、陆位序、圆形多层宫度盘及各案干支栏，页57两盘、63及65各三盘，合八个版面图位，不称完整40案或八个独立物理见证。三页均为同一扫描册，边栏中华书局影印；不是元代原图，未核物理底本版次/扫描SHA。页65第一案正文目视可辨子时中分、壬辰癸巳、前四刻等关键字句，与未校电子转录l116相符；完整小字仍未native校勘。关键句为“但子時中分有昨今之異，雖星宿不差，日則有壬辰癸巳之別”，随后明确取前四刻作该案推断；仅证该星案对两种日干支输入的区分，不证现代23/00点时区、100/96刻制、紫微/八字统一换日或全天子时日干政策。工具层六十甲子枚举壬辰index28→癸巳index29；若另按现代通用五鼠遁候选，各自子时为庚子、壬子（研究者条件演算、并非本案原文时柱，也不裁定晚子时另起时干候选）。星曜宿位近似不变与干支标签突变属于不同坐标/运算层；连接既有TW-OPEN-0006作为后出相关术式的旁证候选，保持其原叶和独立换日待证状态，不改Matrix/运行时。页63另见酉末戌初备选，说明不是仅有子时的输入歧义；不得据事后解释推断预测有效。

**四余的历算/占命独立性。** [《古今律历考》四库本卷64](https://zh.wikisource.org/zh-hant/古今律厯考_(四庫全書本)/卷64) 可查检索传文（全页打开成功但目标find未命中，CTEXT对应648365直开403）称罗天首计天尾、孛月行迟点、炁起闰法，炁孛顺行罗计逆行。炁28年一周、孛62日7度、罗计约18年一周为古度制和近似周期，不能当现代360°常数；360/28、360×7/62分别只是条件单位演算，古文本另称62年七周，需核历元、周天365余及岁长。清《天经或问》四库受读检索段解释罗计为对置交点、孛为月行极高点、炁为闰余等候选，并强调非实物，直开可见全览但目标find未命中，不作逐字校勘。该后出历算解释不能倒推P4071或全部郑氏星案定义。星案页63/65文本中确有罗计、月孛、紫炁及宫宿、限路等组合判断，但当前图像小字不足以核完整坐标，未完成单案四余独立星历重算；不宣称验证任何占断应验。

NEXT：优先对页65目标案取native图、转录出生干支和时刻、盘内四余坐标及局部批语，核《温州经籍志》原图、独立明刊《果老星宗》卷十、古今律历考目标叶，分别比较历算节点与占命曜。R9查重补鄭氏星案/郑氏星案/陸位/陆位/溫州經籍志/温州经籍志/157396/Volume 469/子時中分/前四刻/壬辰癸巳/李光浦/古今律厯考/古今律历考/648365/天經或問/天经或问；若新增原叶证据须依R1/R2更新现有风险及权威视图，不以本段取代正式入库。继续保留P4071原字、南印度方盘、R8正式发布与R9全库查重。transmission_impact=NONE，TW-OPEN-0059及0006保持OPEN，正式计数、Matrix、graph、排盘状态不变，不终验。


### 12s. 《張果星宗》卷十独立物件导航与三层夜子规则的证据隔离（2026-11-27）

同一大对话基线HEAD `47e9629c69a4ee0d311ed0bdfefa062dd077ea8e`、tree `1f364ed008acc74df6a91b05ad31034cb98f5eb0`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六权威绑定不变，复用本对话完整解析及五P0核阅，正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。复读12AW/AX/BA及既存NIJL manifest记录；根647条对BD05337528/10020000001145/BD05367609/100238879/01793919655命中EXT-ZIWEI-ZHANGGUO-NIJL-1594，279分片正文未全查，不作新增来源断言。

**分册与不同物件的可执行定位。** [CiNii BD05367609](https://ci.nii.ac.jp/ncid/BD05367609?l=ja) l114–186明确万历甲午1594周氏文光新梓，1593为序年，五册中卷9–10资料号01793921865；卷十内题《新編校正評註通玄先生張果星宗》，与卷九“命格大全”不同。该本已在12AW/BA考据，不重复登记。[CiNii BD05337528](https://ci.nii.ac.jp/ncid/BD05337528) l114–202另列东​​北大学十册本、卷十01793919655、刊年不明、万历21序刊后印、虫损托补；不同尺寸及册数、不同资料号，不将同序年的后印直接等同1594物件。其与NIJL或藤原文库具体映射待馆号核对。[平山文库卷9–10官方记录10020000001145](https://touda.tohoku.ac.jp/collection/database/library/10020000001145) l28–101明确MA/591、MF q06506、资料号00070308498、94幅黑白图，[IIIF manifest](https://touda.tohoku.ac.jp/collection/iiif/metadata/10020000001145/manifest.json) 实际返回JSON及卷9–10元数据，Mirador正文未返回图页；page=55访问失败。此是12AX所核平山同书另一分册，不能视为1594原刊或独立同代证人；该分册网页未给刊年，不把相邻卷的序年自动移作本册实物年。[韩国藏书阁169178](https://jsg.aks.ac.kr/dir/view?dataId=LIB_169178) l45–53万历22、中国木板本、十卷十册、四周双边、上黑鱼尾、25.7×15.5cm，明显不同于BD05367609的四周单边白口单鱼尾、五册24.4×15.4cm；复用12AY旧对象而非新证人，不能据同年断同一雕版。目标叶本轮未获。NIJL既存manifest记录439幅、无structures；实取其中已登记canvas400/420的IIIF服务请求1600px均失败，未建立卷十精确canvas边界，不以失败判缺文。

**重新核读目标例且防止三类命题合并。** [《古今圖書集成》数字册469第65页](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_469_(1700-1725).djvu/65) l113–116明确标未校对；本轮实际打开其1920px请求的页面图（工具显示缩图），三幅圆形盘及第一案子时中分、壬辰癸巳、前四刻关键文字可辨。整卷584的网页find对目标语句无命中，但精确单页正面证据存在；不能据整卷网页搜索未命中判原书缺文。区分：
1. 12AW 1594 canvas195经直接物理原页核读，子亥互误的正文和七政历夜子上下四刻注释，是出生时刻辨误与分段机制，未明示上四刻改亥。
2. 12r/本轮《鄭氏星案》后出集成页65，前四刻选昨今不同日干支，是日界机制，并未给出改亥支的普遍规则。未定位1594卷十同案原叶，不提前把后出见证倒填元代或明代。
3. 12AU/AV的1697《三才發秘》反对夜子作亥，及后世紫微全书南洋堂上五刻属昨夜亥时，属于明确但相互竞争的时支分类候选。四刻与五刻亦必须分别核对应刻制。日干变更、时支分类、依日干起时干与星曜位置是四个独立输入/输出层，不把日界证据当作时支亥化的新增票数。TW-OPEN-0006仍OPEN，HPA-ZDATE-006仍MISSING_FROM_PRODUCT，禁止重开排盘或合并候选。

**入库阻塞复审。** 复读11a/b/d/e/f：R8六来源的隔离重放门禁已成功，但候选4,076,303字节ledger blob不在远端，原台账发布未完成；全库直接读取依赖规模庞大，保持旧格式兼容。此轮未找到经验证的正常大blob发布渠道，不重复此前失败的上传，不借用旧CI写权限，不迁移格式。新增检查点仍只能作为待准入研究材料；正式状态不得跟随候选推高。

NEXT：从已定位卷十独立物件取得星案目标原叶；若正常图像路线暂不可用，转入可访问的《大集经》月宿直与P4071具体坐标比较，避免重复目录检索。R9查重补BD05337528/01793919655/BD05367609/01793921865/10020000001145/00070308498/q06506/MA/591/新編校正評註通玄先生張果星宗/PC9A-20/169178/Volume 469；优先复用12AW/AX/AY/BA既有登记。南印度方盘、R8正式发布及R9完整查重继续未决；transmission_impact=NONE，TW-OPEN-0059及0006保持OPEN，正式计数、Matrix、graph及core不变，不终验。


### 12t. 《大集经》黑白月宿直重放与P4071翼宿来源的历法反证（2026-11-27）

同一大对话基线HEAD `1ae0a25d2d775b4869b9e582b456c5b3364c94f1`、tree `1b4b8f4b9e36d48708d0e6cecabc185ca7a100bf`。20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity。六权威绑定不变，复用本对话完整解析及五P0核阅；正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0、core CLOSED。根647条对T0397/大方等大集/日藏分/大集經/大集经/T1299/大唐月建/黑月/葛业静/葛業靜字面命中0；既有12c与13ZW、14S、12q的T1299及P4071研究复用，279分片未全查，不能据根未命中正式准入。R8大型台账发布阻塞未解除，本轮仅追加检查点。

**取得2025论文更完整的公开文字，修正此前转载局限。** 葛业静《敦煌遗书开宝七年星命书（P.4071）新探》，《敦煌研究》2025(5):100–109，[期刊目录](https://www.qikan.com.cn/article/dhyj20250509.html)、[Academia全文提取](https://www.academia.edu/145350781/) l7、[ResearchGate全文提取](https://www.researchgate.net/publication/398421805_dunhuangyishukaibaoqinianxingmingshuP4071xintanA_New_Exploration_into_Dunhuang_Manuscript_P_4071_a_Horoscope_Text_Dating_to_the_Seventh_Year_of_the_Kaibao_Era) l195–299（p101–102）。两处同一论文数字替身，非独立见证，未取得可截图原刊PDF。原摘要为太阴在翌，而转载astro-read/arcview/241误作太阳在张；原正文经文引用是毕、觜、参、井、鬼、柳、星、张、翼，转载作牛、娄、七日翼等讹。纠正先前仅能依转载之边界，不改旧记录。论文明确将中国后唐长兴元年九月初九与T0397卷42九月黑月九日合翼相联系，但可读p101–102未说明两种月份/黑白分的对应转换；保留为作者可能来源假说而非确证抄用。论文另列积日22073、实泛日15873，差6200；6200/225=27.555555...日，与近点月长度数量级接近，须核《大衍历》单位和真实历元，不能仅据商数认证康遵使用该算法。

**直接核到可复查经文。** [东京大学SAT T0397 p0280b08–17](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&useid=0397_,13,0280) l401–410、[维基文库卷42](https://zh.wikisource.org/wiki/大方等大集經/卷42) l116,132–153及[CBETA衍生Deerpark](https://deerpark.app/cbeta/T0397/42) l63–66相符；同一大正藏/电子传文体系，不计三份独立实物。K0056识典[日藏分具体章](https://www.shidianguji.com/zh/book/K0056/chapter/1kksgbomhnh8q)检索亦同，未核高丽藏原叶。CBETA官网动态页面未加载正文，镜像403不作缺文证据。卷首署那连提耶舍译（传文署“隋”，与北齐翻译年代需书目分层）；此处不据后出电子署名确定物件年代。实际28宿环按昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗牛女虛危室辟奎婁胃，明确起昴终胃，黑白月分列。工具层用从一计数和28取模重放：
```json
{"九月黑":{"8":"張","9":"翼","14":"房","15":"心"},"九月白":{"8":"室","9":"辟","14":"畢","15":"觜"},"八月白":{"8":"虛","9":"危","14":"胃","15":"昴"}}
```
其中八月白依据卷42 l132–150逐宿用事，辟/壁、七星/星、觜/嘴异体保留。九月黑14为房也不等于中国九月9日；九月白9为辟而非翼。此为确定性传文查表，不是实际月球黄经复算。

**历法映射反证。** 中研院[2017学术报告纪要](https://mingqing.sinica.edu.tw/mingchingadminweb/SysModule/mvc/friendly_print.aspx?id=565) l34 说明理想年360日与28宿、四个双宿日形成364个宿标签=13×28，且北印度黑先白后、南印度白先黑后，译经适配中国朔望月时须处理月份错位；纪要非完整论证论文。卷42明确十月白3女虛、五月黑2牛女、六月白12牛女、七月白9牛女等四处双宿（SAT0280b27、维基l187/195/200），保留各处字序和原页待核。按此纪要所述月标映射候选，中国九月上半月对应八月白（九日危）；若仅改变同名月份黑白分则九月白九日辟；若直接以中国月日索引黑分才得翼。三种输入映射结果不同。第一种还须核该会议论述具体适用经本、月份起算及康遵实际习惯；不能用现代黑白月定义自动否决古代人为查表，亦不能据翼结果推定康遵故意误读。暂记 CALENDAR_MAPPING_UNRESOLVED；需要原刊、古历法实例、P4071原叶及同体系第二命例作交叉支持。

**T1299独立表的再检验。** [SAT T1299 p0388a19–b23](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1299_,01) l139–185实际列大唐月建图。九日行12列为畢參鬼星翼角氐心箕牛虚室，按正月至十二月表头取第九列=箕（工具实际索引）；与12c已记录上卷28日周期和下卷27宿算法不一并行保留，不用流行现代宿曜表覆盖古表。经文紧邻讨论宿宽狭、前/并/随合，说明表值与观测天象之间还存在解释层。此处是另一条历日规则，并非P4071房宿或翼宿已证源头；若后续要解释房宿须继续查卷下本命宿算法及实物版本。紫微命身宫、八字历日及天文实测月宿四者不互相替代。

NEXT：核T1299卷下九月初九本命宿算法、日藏分的真实月份换算论证及张姓学者原文，找P4071原叶翌/翼、房日、太阴星等字段与独立同类命例（黑水城ИHB.No.5722《谨算》及日本《宿曜运命勘录》），继续验证域外知识如何被本土改造。R9补T0397/T397/大方等大集經/大方等大集经/日藏分/星宿品/0280b08/0280b15/九月黑月/九日合翼/黑白月/大唐月建圖/0388b02/葛業靜/葛业静/398421805/145350781/5722/謹算/谨算/宿曜運命勘錄/宿曜运命勘录/藏经考/565。保留南印度方盘、明本原叶、R8发布与R9完整查重未决。transmission_impact=NONE，TW-OPEN-0059及0006保持OPEN，正式计数、Matrix、graph和排盘不变，不终验。


### 12u. 《宿曜经》卷下两算法等价重放、P4071宿位分层及日本独立馆藏导航（2026-11-27）

新会话基线HEAD `2d3ca6da8ea87615d55fea2471cbbfc057bd1e11`、tree `27db014bf2dc29f1c2a40d73b5ebaee31c20e7b0`，远端5次提交确认12q–t后续；无指定分支open PR；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功，故未使用R2快路径。通过fetch_blob直接解析原current-state、ledger、graph（普通fetch_file空正文），完整解析Matrix、根registry、manifest，docs tree六绑定吻合，复核正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；逐项读全部P0和TW-OPEN-0059，最新Matrix 12QD不冲突。根647条对T1299/宿曜經/宿曜经/0395b/T21n1299/宿曜運命勘錄/5722/謹算/谨算字面命中0，279分片未全查，不作全库新增断言。R8正式发布仍受阻，继续既有待准入检查点，不改正式状态及六绑定。

**精确复现T1299卷下两算法。** [SAT T1299 0394c17–0395a04、0395b01–08](https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?kaeri=&mode=detail&nonum=&useid=1299_,00,0397) 和[台大数字佛典PDF](https://dlbs.liberal.ntu.edu.tw/FULLTEXT/sutra/T/T21n1299.pdf)实际截图index19/20/21（印刷页19/20/21）核得两幅圆形十二宫宿图、九月望宿昴、27宿排除牛以及顺逆数法、生日数加十三的简算法。图为后出数字传本所载图，不声称唐代物理原图；SAT与台大同传文体系，不计独立物件。图与正文均须分层，西国月名与中国月日之映射另行核实。PDF文字有氏/氐等差异，以SAT及上下文归一作算术重放，保留异文不做古本校定。

27宿环（研究者规范化）昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗女虛危室壁奎婁胃。设望宿零基索引 a、日数 d，顺逆算法索引 (a+d-15) mod 27；简算法含起点计一，索引 (a+d+12) mod 27，两式差27。工具实际枚举27个起点×30日=810组，差异0。经文二月13/14/15/16/17日依次翼/軫/角/亢/氐，五项与原例相符；九月初九昴逆六为危；若以八月婁为望宿的另一条件输入，初九为女（仅映射敏感性对照，不认定适用P4071）。两算法等价不证明古历真实月球黄经、宿宽度或占断有效。

**与P4071对照，区分日期术与天文坐标。** 名义九月初九输入：T0397黑月翼、白月辟、T1299卷上月建箕、卷下27宿望宿法危；P4071另载房日兔、太阴翌（翼）及命宫天蝎。葛业静2025 p101–102[公开论文文字](https://www.researchgate.net/publication/398421805_dunhuangyishukaibaoqinianxingmingshuP4071xintanA_New_Exploration_into_Dunhuang_Manuscript_P_4071_a_Horoscope_Text_Dating_to_the_Seventh_Year_of_the_Kaibao_Era) l164–218、303–307区分查表的房宿和另一月位记载；转引钮卫星算女宿1度，非本轮实际星历重算。房日兔属于待追的历日宿直，不能自动等同27宿本命算法或实际太阴经度。P4071命宫取天蝎、对宫金牛为身宫是论文依据该案的解释，不与紫微安命身算法混为一谈。未获写本原叶，不据一值相同认证直接传承。保留CALENDAR_MAPPING_UNRESOLVED。

**可复查第二命例路线。** 葛文参考17为靳志佳《俄藏黑水城文书5722中的十一曜位置探析》，《中国科技史杂志》2021(2):215–224；[2019国家社科项目中期报告](https://www.nopss.gov.cn/n1/2019/1210/c417187-31499412.html)明确该研究前期报告涉及5722坐标、月位来源及西夏历日，仅会议概要，不是原文或原叶。参考18为《宿曜運命勘録》，《続群書類従》第31辑上（1999，葛文引用p436、月位p429）。本轮找到[宫内厅图书寮文库453・2/0695卷908](https://shoryobu.kunaicho.go.jp/Toshoryo/Detail/1000168440695?start=21)，明确收宿曜運命勘録、本命抄、建天全書，宿曜条为模写；文化13年只标本命抄，不倒填整册或宿曜成书日期。馆方直接链接[东大史料编纂所manifest51](https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/51/manifest)、[52](https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/52/manifest)、[53](https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/53/manifest)对应Mirador页面已打开但正文0行，尚未获取目标原叶或manifest正文。图书馆明确出版/翻刻利用需申请，未下载或上传图像。暂作定位证据，不计三本独立实物。

NEXT：先核宫内厅三manifest实际图页、宿曜運命勘録出生日期/本命宿及尾宿4度93分，核5722论文合法公开正文与实物，再比较历日宿直和实际天文坐标。继续原有南印度方盘、明本原叶、R8大blob发布及R9全库查重；R9补T1299/T21n1299/0394c17/0395b04/宿曜經/宿曜经/宿曜運命勘録/宿曜运命勘录/宿曜御運勘錄/1000168440695/453・2/0695/zokugun0851-0921/5722/靳志佳/靳志佳俄藏黑水城文書。transmission_impact=NONE，TW-OPEN-0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 12v. 865年目录直接见证、唐宋西夏四案例技术迁移与洞微百六独立重放（2026-11-27）

同对话基线HEAD `bc16572616b35e0754edd445b1ee8b8b07c08288`、tree `9c6a32d8b79785d69430052d806201f05ec4cf44`，最近3提交及docs tree六权威blob与12u完全一致；20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。沿用本对话12u已完成权威原blob解析、五P0及0059检查，不宣称R2快路径通过。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；根647条对1078038/6382/5722/T2174A/都利聿斯/都利華斯/三辰通載/三辰通载/秦光永/洞微百六/宿曜御運録/f19736ada27e31239555cf90e2e402ff仅命中中華古籍聯合書目综合查询记录，279分片未全查，不能断定新来源。R8发布阻塞未解除，仅保全待准入检查点。

**日本可定年书目及版本纠偏。** 宗叡《新書寫請來法門等目錄》[CBETA转录 T55n2174A p1111b20–24,c01–06](https://deerpark.app/cbeta/T2174A) 实际读得“都利聿斯經一部五卷”，紧接七曜禳災決、七躍二十八宿曆、七曜曆日；末署唐咸通六年六月至十月长安西明寺求写、日本贞观七年十一月十二日归东寺重勘定（865年，原历日未换现代日期）。这是目录文本的直接证据，未见865年实物；Mak 2014 p108注15作都利華斯經，本次CBETA2026.R2传文为聿，保留异文，待大正藏图像/底本而非径改。传入文献题名和五卷数可证，不等于该批书今存全本或五卷与四门/宋代歌诀同版。复核Mak原刊[SCIAMVS 15 pp114–115](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf)截图index9–10：日本《宿曜運命勘録》对《聿斯经》引文存在改写；原作者保留宗叡五卷与日本引文关联假说，且指出《梵天火罗九曜》题署一行及罗计材料有可疑后入成分。不得将同一论文重复计作独立来源或认为罗计必为原《聿斯经》内容。宫内厅51/52 manifest仍不可读；另定位[NDL 1927年续群书类从第31辑上](https://ndlsearch.ndl.go.jp/books/R100000039-I1078038)，PID1078038、DOI10.11501/1078038、80-221、2010数字化，馆内限定且不属个人/图书馆送信对象，明确BLOCKED_SOURCE_ACCESS；不绕过限制，不据目录find未命中断言无宿曜文本。与宫内厅卷908模写物件、1958/1999引用刊本区别。1927版目标叶尚未读。

**独立现代比较研究与黑水城文本身份。** [秦光永《9—14世纪星命知识在中国的传播与本土化》](https://lwbi.cbpt.cnki.net/portal/journal/portal/client/paper/f19736ada27e31239555cf90e2e402ff)《史林》2025(2):32–42+217，期刊页面实际核摘要及注(43)(44)(68)(73)(75)–(82)，原刊正文未开放；[公开转载](https://www.astro-read.com/zh-hans/arcview/208) l39–78有文体、表1及推运比较，但未核原刊表或西夏原叶。四对象：宿曜運命勘録、宿曜御運録（九曜、出生与行年星位，后者引“本文”不明引聿斯）、康遵974批命课（十一曜、行年与禄马）、谨算5722（十一曜图、星禽术、三方主、三元、洞微大/飞限、行年与大小运）。据秦文，后者主要使用出生盘而非逐年星历；这是四例的二手结构归纳，非整个宋代全部术式已转变。秦注68给出俄藏Инв.№6382《重刻聿斯歌并注》原件线索，照片据作者尚未出版；不得将6382、5722混同，亦不得把同册另一《天险桑星大镜》（转载作大曜）当作独立物理见证。注82指韦兵、秦光永2017《谨算》星命解读 pp249–264；注81英藏359洞微残叶、2018 pp223–227。靳志佳2021 5722十一曜研究仅得目录及2019报告/综述，未获正文/坐标表；原定尾宿4度93分未核。陕西师大[2021学术会议报道](https://his.snnu.edu.cn/info/1511/598871.htm)记录余欣以6382类新材料与谨算、灵台经、静嘉堂三辰通载、希腊波斯星学互证，是独立研究线索但非原叶裁决。秦文提出行年数据可能由翻查/错误星历引起（注80），与钮卫星多命例窜入、葛2025部分行年重放不同；保留三候选，不把某篇作者归因当作已验证历史事实。秦文所述出生盘化不等于紫微/子平由此直接派生。

**《三辰通载》独立传文检验与定年隔离。** [山东大学《子海珍本编·日本卷》目录](https://zhyhb.sdu.edu.cn/info/1116/2247.htm)列据静嘉堂影宋刊本影印；秦注73指现代影印pp479–747；余欣报告称清人影宋抄本，[皕宋楼藏书志卷51](https://www.shidianguji.com/zh/book/CADAL02091390/chapter/1lb03jo5xvbc4) l198–223明确旧目录34卷、此本30卷并推测首尾完具，[文献通考卷220](https://zh.wikisource.org/wiki/文獻通考_(四庫全書本)/卷220)亦34卷。此为卷帙差别而非自动缺失四卷；影宋不等于实物宋刊，具体copy、年代及是否同一版未定。[识典电子传文目录](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1loio46bnc3kq) l288–321直接显示卷29洞微百六、卷30竹罗三限及西天聿斯经；[卷29起限](https://www.shidianguji.com/book/7461522579262537769/chapter/1lomxizhdeqrz) l10–16与[卷29后段](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1lomxizl62kun) l8–18、53–61、89–97。未核识典电子传文底本与静嘉堂原物对应，暂不把其转录当宋原叶。按传文起限命15、貌10、福11、官15、迁8、疾7，工具求和66；妻11、财兄各5（“五年强”候选）、田宅子孙奴仆各4.5，合12宫100.5年，与后段“百年六月”一致；“百六”不可自动当106年。原文另有五星增减、生日月时交限、小限从命宫一岁按天轮顺/地盘逆、生日交限、男女同向。区分基本数、星曜增减、宫位移动、交限历日，不用紫微十年大限/八字十年运代入。非实测预测验证。[卷30竹罗三限](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1lomxj13kcjz7) l17–24,34–72同时记出没昼夜、三方主、七政年数及年纳音沐浴死墓绝，提供同一收本内部多种推限机制并存的传文证据。该章有大观二年戊子岁十二月初八卯时例，未据后出传文将物件断为1108年；部分OCR明显错乱，不强定完整三限算法。

NEXT：按实际底本核静嘉堂三辰通载卷29/30原叶，比较四库星学大成西天聿斯经对应字句与洞微限数；查6382/英藏359合法公开影像与5722相关2017/2021正文，继续南印度方盘及上游跨文明路径。R9查重补1078038/10.11501/1078038/T2174A/1111b20/都利聿斯/都利華斯/6382/5722/359/重刻聿斯歌并注/重刻聿斯經並注/三辰通載/三辰通载/7461522579262537769/1lomxizhdeqrz/1lomxizl62kun/1lomxj13kcjz7/秦光永/韋兵/韦兵/f19736ada27e31239555cf90e2e402ff/皕宋樓/皕宋楼/宿曜御運録/宿曜御運錄/六条有康/余欣/子海珍本編。R8正式发布、R9全库查重、原叶未决；transmission_impact=NONE，0059与0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 12w. 三方主序列跨文明逐项重放、昼夜输入差异及两类运限的并行证据（2026-11-27）

同对话基线HEAD `ea2ded665ad1a2e1cb8561e8432b3b147ffba580`、tree `8e463d57a26c8361e19cf9acfc92de148a9af7c1`，最近3提交与docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，尚无exact-HEAD continuity成功。复用12u已完整解析的权威原blob及五P0/0059核阅，不宣称R2快路径通过。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647对SK1609/1m1qpug7z7qcu/1m1qpugc4h9uj/7568279811106275371/1loio4scflycm/Gansten/Hāyanaratna/851bd22f-55d6-4c20-a2df-5f482875ee69/2020023517/SCIAMVS_15_105-169_Mak/三辰通載/三辰通载/星學大成/星学大成命中既有EXT-WIKISOURCE-XINGXUE-DACHENG-TIANCHU（卷一天厨，非本轮运限正文）。279分片尚未完整查重，不能认定正式新来源。R8发布阻塞未解除，仍追加待准入检查点。

**洞微基本数在两种传文中的对应与年龄口径。** [《三辰通載》卷28识典](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1loio4scflycm) l467–479、533–584与[《星學大成》总论诸限](https://www.shidianguji.com/zh/book/SK1609/chapter/1m1qpug7z7qcu) l8–16核读，二者同列命15、貌10、福/妻11、官15、迁8、疾7、财兄各5（歌称五年强）、田子奴各4.5，总计100.5。卷28 l578明说财帛兄弟各五年，故12v暂定数获此传文内部直接支持。条件演算：按命貌福官迁疾妻奴子田兄财的读取顺序，连续经过年数边界0,15,25,36,51,59,66,77,81.5,86,90.5,95.5,100.5。这个数组只是基础年数累计，非最终交限日算法，不能把半开年龄区间直接等同传文所称岁数；如正文迁移52–59、疾厄60–66、妻67–78及后段奴仆78岁交前限，涉及岁数起点/边界歧义，保留候选。原文总论中庙度增4年、旺乐增2年，歌中又见四五年、一二年，不能自动归一为唯一修正函数。卷28与前12v所称卷29分节位置有差别，本轮直接引卷28实际文本，不静默改前记录。两电子传文不等于两件已验原物，静嘉堂卷29/30原叶未取。[另一个识典书ID7568279811106275371](https://www.shidianguji.com/zh/book/7568279811106275371/chapter/1li0jioc3iux6)确有三辰通载目录，但尚未核定两个书ID的底本/实物关系，不新增独立票。

**四组昼夜次序的高特异性对照。** [《星學大成》四库传文卷七](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/全覽) l1334–1342、[《三辰通載》卷30](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1lomxj13kcjz7) l9–24、64–72及[CTEXT卷七](https://ctext.org/wiki.pl?chapter=645726&if=en&remap=gb) l81–82相互定位；后两传文有错字，按可读歌例保留校勘范围。条件采用传统地支与黄道宫对应（戌白羊、酉金牛、申双子、未巨蟹、午狮子、巳双女、辰天秤、卯天蝎、寅人马、丑磨蝎、子宝瓶、亥双鱼），火象寅午戌昼日木土夜木日土，水象亥卯未昼金火月夜火金月，风象申子辰昼土水木夜水土木，土象巳酉丑昼金月火夜月金火。对照Dorotheus Carmen astrologicum I.1（Pingree英译公开转载[卷一](https://unifiedastrology.wordpress.com/sources/hellenistic-sources/carmen-astrologicum-of-dorotheus-book-one/)及[图书目录](https://books.google.com/books/about/Carmen_astrologicum.html?id=XiZhP1MiUbEC)；英译公开传文，未取得阿拉伯原校本目标叶），工具逐组比较8序列/24槽，全部相同。这是比12宫数量/三合名称更强的机械结构对应，但映射、源版本与历史中介仍是独立假设；不新增直接传承边。尤其须区分选择哪个宫组：Dorotheus在不同问题取上升宫、日月所在宫等，竹罗例以丑安命后取巳酉丑组、按实际日出没区分昼夜，卯时因小寒后仍属夜生候选取月金火。此输入选择并非所有技术一律等同。卷30土星起巳的25年丑、26年回寅例及每步5年、奇偶宫跳转为原例待细分，不依据局部例强定全算法。

**直接对照后世合用说明及混融。** 四库传文l1334明确编者赞成同时使用竹罗、洞微及飞限，冲突时竹罗优先、飞限其次且容权衡；该句说明同一编纂系统内并存不同技术，不证明前代已有完全相同的优先顺序或效果验证。卷30与四库卷七一致的另一个星曜年数表水24木30土26金26火28、日月取水火，与局部步长水1火2木3金4土5是两张不同参数表；不混同。另明确将生年纳音沐浴死墓绝四杀作为交限判别条件，直接见证域外星曜规则与本土干支纳音要素在同一传文中合用；不能由此推出四柱十二长生或紫微大限即源于竹罗。

**原刊影像重读及异文约束。** Bill Mak 2014 [SCIAMVS 15 pp141–143](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf)实际截图index36–38，p141并列《西天聿斯经》与《星学大成》卷二三方主歌及Dorotheus I.1/Tetrabiblos I.18；p142注7明确Dorotheus I.6昼夜火土判法与该中文段相反，但I.10/I.26又有相反说，不能据三方表一致推广到所有吉凶规则。p143明确区分原文二五/室与作者校改三五/奎；[识典卷七西天聿斯经](https://www.shidianguji.com/book/SK1609/chapter/1m1qpugc4h9uj) l6仍作二五、室。Mak英译火旺摩羯28度与中文四与七不应直接覆盖，截图中注13另列斗18/21度映射丑宫4/7度；需另核坐标换算及作者解释，保留既有上游旺度争议。此次复用既有Mak论文，不重复登记。

**印度Tājika作为传播方向反例。** [Martin Gansten 2018，隆德大学机构记录](https://lup.lub.lu.se/search/publication/851bd22f-55d6-4c20-a2df-5f482875ee69)，History of Science in South Asia 6:162–199，摘要明确考察13世纪Samarasiṃha与1649年Balabhadra汇编，认为重要上游可能是9世纪阿拉伯语Sahl ibn Bishr。此轮仅摘要，未分析PDF正文。[Gansten 2020《Hāyanaratna》英译公开分节](https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500935.html) l60–103，[LOC目录2020023517](https://www.loc.gov/item/2020023517/)确认梵英校订本、1649年作品年代。该节Tejaḥsiṃha将四组第1/2/3宫分别分昼夜倒置与恒主，Samarasiṃha另将昼或夜主与恒主两者按强弱取其一，所列四组主星与上述希腊/中国三方表同组。相同主星组合不等于同一实际选主算法。这是印度传统内部另一路有年代证据的波斯—阿拉伯语知识适应案例，不等于南印度古吠陀术的全部，亦不能倒推其13–17世纪文本是唐宋中国星命术上游。此处明确不同传播候选并行、非单线印度抄入，不作紫微直接传承结论。

NEXT：优先检索可公开静嘉堂《三辰通載》卷28–30底本及两识典数字对象元数据、黑水城6382/359/5722原叶；进一步比较日月选组三方与紫微三方四正及地支三合的对象/作用域，避免把几何结构等同同一机械规则。补查Gansten 2018原刊及更早梵语/中古波斯和阿拉伯语文本，保留南印度方盘原图优先事项。R9补SK1609/1m1qpug7z7qcu/1m1qpugc4h9uj/7568279811106275371/1loio4scflycm/645726/ Gansten/Hāyanaratna/Hayanaratna/Tājika/Tajika/851bd22f-55d6-4c20-a2df-5f482875ee69/2020023517/Samarasiṃha/Sahl ibn Bishr。R8正式发布与R9全库查重尚未完成，transmission_impact=NONE，0059与0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 12x. 五行三辰与黄道三分的同形异义、紫微三方四正术语范围（2026-11-27）

同对话基线HEAD `325c9715956cf7ab2c97cc4ff468a5435d3b71c3`、tree `bd06931447623e8a6cfcd2458e6d74b5571486c0`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用同对话12u已完整权威解析与五P0/0059核阅，不冒称R2快路径通过。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条对淮南子/淮南鴻烈/五行大義/五行大义/三命通會/三命通会/1078787/4468520/SDZJ0170/7356346222958870579/1jvzootg40y05/1jvzootg431ut命中15条，含既有EXT-NAJ-ZWDSQS-MING-1078787、EXT-SHIDIAN-ZWDSQS-LATE-ZI、EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS、EXT-WIKISOURCE-WUXING-DAYI-GANHE；复用对象，279分片未全查，不断言正式新来源。R8大型台账正式发布仍阻塞，只追加待准入材料。

**本土早期五行三辰与后世三合局并非全同。** [《淮南子》天文训电子传文](https://zh.wikisource.org/zh/淮南子/天文訓) l199–209及[CTEXT段18平行文](https://ctext.org/text.pl?if=gb&node=3072&show=parallel)，西汉作品层，未核西汉实物或目标原叶。按生/壮/死记木亥卯未、火寅午戌、土午戌寅、金巳酉丑、水申子辰。土与火共用同一三元集合但起点顺移四位。原文上下文有刑德、历日与八徙，不得据此断汉代已有成熟子平三合化局、完整十二长生或紫微四正。[京都大学人文科学研究所《五行大義》卷二](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_02_g.html) l13–16、20–22记录土寄旺火乡、四季土各具生死（辰土生子、未土生卯、戌土生午、丑土生酉）、四季各18日及定位旺未墓辰的不同论述；土的生旺死不能自动合为一张唯一表。第八论合l54–55主述干合及日月会次与斗建的六合，不能仅因章节题为论合就把现代三合表归为该段原文。该网页是电子转录而非经验证古本。后世[《三命通會》卷二论支元三合](https://wk.100ke.info/zh-hant/三命通會/卷二) l407–413以申子辰水生旺库为例，要求三字齐备方以三合化局论，四行皆赖土成局，另列辰戌丑未全作土局。此为该收本明确条件，不推广为所有后世流派的唯一半合/合化政策；文本将生日支关系应用于命局、财官印等，需另核该例取丙丁的参照层，勿默认为已严格区分年干/日干。

**结构与语义分离重放。** 十二支按子至亥零基i，三合集合T(i)={i,i+4,i+8} mod12，对宫O(i)=(i+6) mod12，四宫集合T∪O。工具枚举12基点，12/12所属三合正确且四宫各异。以寅为命例，三合寅午戌、对宫申，名义等分黄道映射为人马/狮子/白羊/双子。采用12w传统宫支映射时，四组中国五行与西方四元素依次寅午戌火/火、亥卯未木/水、申子辰水/风、巳酉丑金/土，仅1/4名称相同。元素名称也非物理概念同一证据；空间同形不意味着星曜主宰、成局条件、体用、断法、历史来源同一。120°/180°只表示名义等分宫的角距离，不是中国不等宿宽或实际天体相位的必然数值。

**紫微古籍中‘三方’有不同指称语境。** [识典SDZJ0170卷二骨髓赋注解](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzootg40y05) l9分别讨论对宫体用、三合源流；l97寅命午戌朝拱及酉命丑巳朝拱；l107列迁移官禄财帛为会命的外三宫。[定富贵贫贱十等论](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzootg431ut) l9–23同时见三合拱照、三方、三方四正和守照拱冲用语。[卷五谭星要论](https://www.shidianguji.com/zh/mid-page/7356346222958870579) l11明确把迁移、财帛、官禄称三方，另看本命及身、福德；与今天常称本宫加两个三合宫为三方、再加对宫的记法，其最终四宫集合可以一致，但三方一词外延不必相同。另该段把身命迁财官福六宫名八座，身宫可重叠，不能按数字名称擅自补两宫。现代通用定义仅作结构规范化，不以此强改古文。既有[日本国立公文书馆子060-0001/1078787](https://www.digital.archives.go.jp/file/1078787)目录搜索命中，但直开403；本轮未取目标原叶，未证识典转录与公文书馆具体扫描逐页绑定，不把陈摶题署当北宋实物年代、不把同一收本的不同段落计独立版本。维基全览/卷三find出现无命中但检索片段及识典有正面读法，不据搜索失败判原书缺词。

**七政三方主与紫微四宫会照需分开。** [《星學大成》卷七](https://zh.wikisource.org/zh/星學大成_(四庫全書本)/卷07)及[CTEXT](https://ctext.org/wiki.pl?chapter=645726&if=en&remap=gb)明确竹罗三方主为昼夜分组的星曜主宰，并参与推限；紫微上述传文则考宫位已有星曜的守照拱冲，不以三方主序列确定主宰；四柱三合则检测命局实际出现的地支是否构成局，不能因数学上每个支有三合伙伴就当命局已成局。注意[同书卷26](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷26)传文另列洞微、小限、竹罗、黄泉急脚优先顺序，与卷七偏重竹罗/飞限的叙述需分章节、体裁和适用任务核查；不得简单确立全书统一排序。卷26检索可见三方俱吉与四正逢凶相对句，但该句未定义四正的精确索引，暂不等同紫微四宫集合。未检验任何预测效力。

NEXT：从术语同形转向十二宫功能名称、排列与命宫定位的比较，追敦煌P4071及西夏5722、唐宿曜文献、七政与紫微的父母/相貌、福德/官禄、兄弟/财帛实际次序。继续核南印度方盘、静嘉堂原叶及独立紫微早本。R9补淮南子/淮南鴻烈/天文訓/天文训/三辰皆木/土生於午/五行大義/五行大义/gogyo_gogyo_02_g/三命通會/三命通会/論支元三合/SDZJ0170/1jvzootg40y05/1jvzootg431ut/7356346222958870579/譚星要論/談星要論/三方四正/1078787/4468520/星學大成卷26。R8发布、R9全库查重与原叶未决；transmission_impact=NONE，0059、0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 12y. 十二人事宫顺序的跨体系对照、命身分离算法及1905印度方盘定位（2026-11-27）

同对话基线HEAD `89786f1de73cf287ccbbc830ea199287ffa8f45e`、tree `85ef2aa1697c2161ea22b9648d410fb5e0cb47f3`；最近3提交与docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话原blob完整解析和五P0/0059核阅，不冒称R2快路径通过。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647对brihatjataka00varaiala/brihatjatakavar00iyergoog/doc1501578/Chidambaram/通命十二宮/通命十二宫/P.4071/P4071/星學大成/星学大成/安身命例/4468520/1078787命中既有EXT-WIKISOURCE-ZWDSQS-V2、EXT-NAJ-ZWDSQS-MING-1078787、EXT-WIKISOURCE-XINGXUE-DACHENG-TIANCHU；279分片未完整查重，不认定新正式来源。R8大型台账发布仍阻塞，只追加待准入材料。

**四种人事宫顺序、方向及同义归一。** [Bṛhat Jātaka I.15梵英传文](https://www.wisdomlib.org/hinduism/book/brihat-jataka-by-varahamihira-sanskrit-english/d/doc1501578.html)列从上升宫开始身体、家庭、手足、亲族、子女、敌人、妻、死亡、吉祥、事业、收益、支出；这是第十五偈的主要词义，不代替各宫其他同义及后代印度学派，未核梵文古叶。[葛业静2025论文转载表1](https://www.astro-read.com/arcview/241) l42–51将P4071已失《十一曜见生图》复原为命、财帛、兄弟、田宅、男女、僮仆、夫妻/身、疾厄、迁移、官禄、福德、困穷；支序卯寅丑子亥戌酉申未午巳辰，对应天蝎、人马、摩羯、宝瓶、双鱼、白羊、金牛、双子、巨蟹、狮子、双女、天秤。这个表是研究者复原，不是存世原图；本轮ResearchGate原文地址DisabledError，未核原刊表或写本原叶，且表中太阴等星位存在与早先正文不一致，故不据表定星位。 [《星學大成》四库传文卷04](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷04) l117明确命、财帛、兄弟、田宅、男女、奴仆、妻妾、疾厄、迁移、官禄、福德、相貌，并以家庭生活关系、东升西没、天上地下等解释宫序。并不证明相貌一定由困穷改名。 [《紫微斗數全書》卷二](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二) l137–145直接见命、兄弟、妻妾、子女、财帛、疾厄、迁移、奴仆、官禄、田宅、福德、父母，男女俱逆布。归一男女/子女、僮/奴仆、夫妻/妻妾后，P4071复原与七政传文11/12同序，末宫异；七政与紫微2/12同序（命、福德），逆转且固定命宫也只有4/12（命、妻、疾、迁），实际枚举任意12旋转及两方向最大4/12。后一结果仅反证简单旋转/镜像即可重合，不是统计历史证据或相似概率。四体系均须区别黄道十二宫/支位与从命宫起的功能十二宫，不把印度敌人/奴仆等词强判同义。P4071复原与紫微的功能宫序均可用逆支步长表达，但起点与功能位置不同。

**命身计算是强区分项。** 卷04 l117作者记录其他星家常以太阴为身，同时明确提出以命对宫为身，称其独得；太阳立命、东升/西没解释与实际天文上升度、古代简化推算规则仍需分别建模。不把卷04作者一说推广至七政所有派别。P4071复原卯命酉身相对，仅单例对应，无法证明其每例固定对宫或倒推明代作者规则。紫微卷二安身命例令正月寅起月，生月基点p（子零基，p=(2+m-1) mod12），时支h（子零基），命=(p-h) mod12，身=(p+h) mod12。工具枚举12月×12时=144组：身相对命的顺支差仅0/2/4/6/8/10，各24组；以逆布功能宫定位依次命/福德/官禄/迁移/财帛/夫妻各24组。只有卯酉时身在命对宫，共24/144；子午时同宫，24/144。该枚举是形式空间非实际出生概率，不处理闰月、节气、晚子时或真实天文度数，不是预测检验。两算法不等价，即便存在共同命名亦不能判定直承。紫微全书传文自有闰月政策，历史变体保持独立，不重开排盘。**前一轮聊天示意图校正**（原12x仓库四宫集合正确）：按卷二逆布，寅命时戌为财帛、午为官禄、申为迁移；前轮图中午戌财官标签颠倒，明确纠正，不改12x既有记录。

**南印度方盘延伸证据。** [1905马德拉斯修订增订二版英译本](https://upload.wikimedia.org/wikipedia/commons/c/c2/The_Brihat_jataka_%28IA_brihatjataka00varaiala%29.pdf)电子提取l15–36、60–70可辨N. Chidambaram Aiyar、Thompson & Co.及1905版序，区别1885初版（译者1892年去世，兄弟整理二版）。PDF提取l2159–2161描述方形Rasi Chakra；l2700–2723印页100描述Rasi Chakra及Ashtakavarga方形十二外围格。实际截图请求index0返回25,869,114字节过大，未见目标图像，提取的visual_element不是原页目验；不得称1905实见方盘或倒推6世纪作者原图。 [Commons物件元数据](https://commons.wikimedia.org/wiki/File:The_Brihat_jataka_(IA_brihatjataka00varaiala).pdf)为306页/IA同一数字替身，不计新物件。l1105–1132印页13–14还列Kendra第1/4/7/10、Panapara第2/5/8/11、Apoklima第3/6/9/12，译注标后两项为希腊术语；注意此为译者注非古文断言。与紫微命财官迁第1/5/9/7集合不同，不混同三方四正和印度四角组。下一轮优先从可直接展示的单页图或独立合法影印取1905和1885目标图，并核定南印度地域与最早物件，不能用1905复刻冒认1885或古贝叶。 

NEXT：继续比较早期印度/希腊化十二功能宫文献的术语及次序，寻找有定年中国十二宫结构、命宫规则的实际中间版本，并核1905/1885印度方盘目标原页及EAP贝叶原图。R9补Bṛhat Jātaka/Brihat Jataka/Brihat Jatakā/Varāhamihira/Varaha Mihira/Chidambaram Aiyar/Chidambaram Iyer/brihatjataka00varaiala/brihatjatakavar00iyergoog/doc1501578/Rasi Chakra/Ashtakavarga/通命十二宮/通命十二宫/十一曜見生圖/星學大成卷04/星学大成卷四/命對宮之度為身/安身命例/安十二宮例。R8发布、R9全库查重及古本原叶未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 12z. 《七曜攘災決》十二人事宫、日本1113命例与印度早期文献断代复核（2026-11-27）

同对话基线HEAD `1a7e77be15f9b75b52a6b9ae73c32e75838df1e0`、tree `7dca612f2005328b2afd3b06a60a8a60de68a6df`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威blob解析和五P0/0059核阅，不冒称R2快路径。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条本轮实际字面查询{"terms":["EAP1320/1/38","EAP1320-1-38","040-004318756","KP46","T1308","七曜攘災決","七曜攘灾决","Yavanajātaka","Yavanajataka","10.18732/H2RP4T","A1122/3","A31/16","Kotyk","宿曜運命勘録"],"count":0,"hits":[]}，279分片仍未全查，不作新增来源断言。R8大型台账发布仍阻塞，仅追加待准入材料。

**十二宫完整顺序的独立传文见证。** [T1308《七曜攘災決》卷中五星臨十二宮吉凶法](https://tripitaka.zensoul.org/T/T1308/2) l423–445逐段按命、困穷、福德、官禄、迁移、疾病、夫妻、僮仆、男女、田宅、兄弟、财物列五星临位。将末11段倒序而保留命首，得到命、财物、兄弟、田宅、男女、僮仆、夫妻、疾病、迁移、官禄、福德、困穷，与12y的P4071复原顺序在功能标签归一后对应。这里逆转是研究者按比较口径所作，不证明原图的几何绘制方向；原图标记l422仅〔圖〕，未取得大正藏451b05原图。卷末l453–456有长保元年（999）纪年语及白日取日宫、夜取月宫的三方主法，并讨论个人本命宫和余十一宫随时而定。注意999纪年段、卷中历表元和元年806历元、865宗叡目录、享和/文政校写跋为不同时间层，不统一作806原文，也不认定999实物。卷末明确传本题额一卷与上中两卷分歧、多处写误及仁和寺对校；保留版本异同。l449所列破军、武曲、廉贞、文曲、禄存、巨门、贪狼和日月五星的对应为七星名称的独立比较线索，不能直接证明紫微十四主星或相同安星法。

**日本案例二手研究的精确证据边界。** Jeffrey Kotyk 2018 [Buddhist Astrology and Astral Magic in Japan, JJRS 45(1):37–86](https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download) pp62–65、电子l811–898：宿曜運命勘録命主出生1113-01-15、制作约1152（作者据41岁推），另宿曜御運録出生1268、制作约1312。图14明确是研究者采用现代符号重制，不是存世古图；原PDF截图index26/27均因51,750,130字节上限失败，本轮仅文字提取。1113命例十二位寿命、财库、兄弟、田宅、男女、奴仆、夫妻、疾病、迁移、官禄、福德、祸害，与T1308及P4071功能顺序高度对应，困穷/祸害非严格同义。论文转引伊藤义教1980及MacKenzie 1964提出伊朗术语中介，尚未核中古波斯原文，不直接认证传播链。该案本命宿尾4.93度、蝎虫上升、本命星廉贞（北斗Alioth，与辰年关联）及本命曜水曜（星期三）是不同标签层，不能把尾宿4.93当四度九十三古分或认定紫微廉贞安法。积日165428、另一案例222245与660符天历历元关联系作者解释，不作实测重算；两命例不同本命宫定义仍需原文验证。

**Yavanajātaka断代直接核原刊图版。** Bill M. Mak 2013 [HSSA 1:1–20, DOI 10.18732/H2RP4T](https://doi.org/10.18732/H2RP4T)，[合法CC BY-SA原刊PDF](https://www.wisdomlib.org/uploads/journals/hssa/1_7_7.pdf)实际截图index18/19（印页17/18），见N末叶103r图3及Q末叶90v图4，附N=NGMPP A31/16=NAK1180/vi.jyaut.45、Q=NGMPP A1122/3；N的1970缩微和2011彩色图同一实物不同替身，Q为另一实物。作者指出Pingree 1978所提149/150希腊文原作、269/270韵文化并非已证，提出22CE以后至7世纪初的可能区间；这不是确证成书日，也不否定希腊星学影响。印页6截图index7实核第79章偈6修订为61230 tithi（60000+1000+200+6×5），偈7为60272日，旧译60265日。区分阴历日和自然日及校本读法；不据该数断定具体传播年份。仅见论文所载末叶局部图像，未校梵文原叶、馆藏完整性或原稿物件日期，不将论文图片等同全文校勘。

**南印度独立可定世纪物件线索。** British Library [EAP1320/1/38 馆藏040-004318756](https://searcharchives.bl.uk/catalog/040-004318756) l14–42,59–96及[项目数字页](https://eap.bl.uk/archive-file/EAP1320-1-38) l28–89：Kerala Thrissur Cherppu的Kunnathur Padijaredathmana所藏ज/മലയാളം题名ജാതകം（Jātaka），梵语、Malayalam字形，目录赋18世纪（1700–1799），11页贝叶、23幅TIFF、2021数字化，MRPC KP46，MDARK ark:/81055/vdc_100160187404.0x000001。馆方明确描述星曜/黄道位置图，但未说明方形或圆形；目录及项目网页为同一物件两个入口，不能计两个物证。点击Universal Viewer跳转manifest返回JSON摘要4行、未获得可目验canvas；未获取图叶，不得称18世纪方盘已证。馆方研究用途CC BY-NC，未下载上传图像。该路线与EAP1294/2/33不同地区/物件，保持待查重。 

NEXT：核T1308 451b05原图、七斗曜名对应与本命星原文（独立于紫微安十四主星）；继续取EAP1320/1/38、EAP1294/2/33及1885/1905方盘实际图叶，核中古波斯十二位词汇和早期汉译的对应。R9补EAP1320/1/38/EAP1320-1-38/040-004318756/KP46/vdc_100160187404/ജാതകം/T1308/七曜攘災決/七曜攘灾决/五星臨十二宮/451b05/長保元年/Kotyk/JJRS45/1472/宿曜運命勘録/宿曜御運録/Yavanajātaka/Yavanajataka/Sphujidhvaja/10.18732/H2RP4T/A31/16/A1122/3/NAK1180。保留R8发布、R9全库查重、原叶和传播路径未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13a. 北斗七名、十二支本命星、七曜配属及紫微星曜的四层分离（2026-11-27）

同对话基线HEAD `57d83a7d5d801a0aa90f0fef5f05d408adc336bf`、tree `6c5e700b1c08baaffdb639b21f88399bf36e31d2`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威原blob解析、五P0/0059核阅，不冒称R2快路径。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条对T1307/T1308/T1305/北斗本命延生/北斗七星延命/貪狼諸詞/邱博舜/蕭登福/萧登福/易斗中/開元占經/开元占经/1jvzooy7dkbhh/7356346222820753458命中1条既有EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS；279分片未全查，不断言新正式来源。R8大型台账发布仍阻塞，仅追加待准入材料。

**《开元占经》同段多层异名与编号。** [识典《大唐開元占經》卷67北斗星占58](https://www.shidianguji.com/zh/book/NGJ892411999012282111706/chapter/1lo8sj5i1t6or) l251–271引《洛書》天枢、璇、玑、权、玉衡、开阳、摇光，而引《易斗中》依第一至七为破军、武曲、廉贞、文曲、禄存、巨门、贪狼。另[CTEXT章715125](https://ctext.org/wiki.pl?chapter=715125&if=en&remap=gb)为第三曰廉，与识典廉贞异，保留脱字候选。该书是唐代编纂作品层，不把引题自动定为汉代实物或唐初原叶；本轮未校版本及目标影像，不能判两个编号顺逆必为同一几何星体的简单镜像。卷67 l290–301、327–338另分别列《詩含神務》天/地/火/水/土/木/金与石氏日/月/火/水/土/木/金、皇甫谧太白/镇/第三处文字不全/辰/岁/日/月等配属。不同引用层不可合为一张权威七政表，更不能用石氏序覆盖其他来源。

**道佛本命七星配属及影像校正。** [道教文化中心《太上玄靈北斗本命延生真經》索引](https://zh.daoinfo.org/index.php?title=太上玄靈北斗本命延生真經&variant=zh-hant) l4–9，正统道藏洞神部本文类伤字号、涵芬楼341册、三家本11册、提要617；所引1995辞典推测北宋初蜀中撰成，文内永寿元年降授属宗教叙事，不视为155年成书证据。[道藏影印PDF](https://www.daoist.org/BookSearch%28test%29/list016/11-346.pdf)实际截图index0/1（印页11-346/347），目验标题及第二页各名和生人属支，贪狼、巨门、禄存、文曲、廉贞、武曲、破军次序，外辅/内弼8/9无同列生支；原物版次未核，不称北宋原物。[维基收本](https://zh.wikisource.org/zh-hant/北斗本命延生真經) l287–303、329–334平行转录，廉贞字异体保留，非独立实物票。
[台大T1307 CBETA 2023.Q4 PDF](https://dlbs.liberal.ntu.edu.tw/FULLTEXT/sutra/T/T21n1307.pdf)实际截图index3（印页3）目验图中文字与连线：左至右破军、武曲、廉贞、文曲、禄存、巨门、贪狼，各附片假名标记与符，图中武曲邻近小像。注意自动图像提取摘要误将中间数名调换，依截图正面证据纠正，不以机器摘要作校勘。标题下婆罗门僧唐朝受持仅传本题署，图中日文标记不证唐代原图或印度梵本。[Deerpark T1307](https://deerpark.app/cbeta/T1307) l19–60按片假名/各生支及七佛对应，图文可对齐；末段拜数现CBETA2026.R2七与2023.Q4 PDF十不同，尚待底本校勘（本题不影响生支）；不计两个独立古本。[T1308卷2](https://deerpark.app/cbeta/T1308/2) l604直接复核12z七曜配属无误。三种传文的支组一致：子贪狼、丑亥巨门、寅戌禄存、卯酉文曲、辰申廉贞、巳未武曲、午破军。工具按子为0、顺支i，索引min(i,12-i)枚举12/12对应一致；仅是该表重放，不强断生人必为出生时辰，须核年命和时命上下文。

**紫微同名星曜分布及五行重组。** [识典SDZJ0170卷3](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l192–230列七名五行及星曜职能，贪狼水木、巨门水、禄存土、文曲水、廉贞火、武曲金、破军水。对照T1308月/火/水/木/金/土/日，以常用日火月水、五星本名五行为比较桥，七项中仅贪狼含水，另6不合；这是有明示前提的属性比较，不证明作者历史上刻意重赋或五行来自七曜。七名均在卷3星系中，但现代14主星中仅贪狼巨门廉贞武曲破军5名，禄存文曲并非14主星；卷3又有十八正曜统称，文字实列条目与十八之数另待核，不能将正曜等同现代14主星。[识典安星诀页7356346222820753458](https://www.shidianguji.com/zh/mid-page/7356346222820753458)与[紫微斗數全書卷2](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二)明确廉贞武曲依紫微星系、贪狼巨门破军依天府星系，文曲从辰随生时顺数，禄存按年干。三者输入机制并非T1307/T1308的单支查表；不因同名合并星体、物理位置、象征属性或安星算法。

**现代研究与敦煌实物路线。** 邱博舜2006《貪狼諸詞來歷初探》[期刊摘要](https://lawdata.com.tw/tw/detail.aspx?no=242566)和[南华期刊记录](https://libap.nhu.edu.tw/citesys/jnPaperDetail.aspx?pID=5965)提出汉后隋前七名集成及道佛传播、风水扩散的假说，未读完整论文证据链，不认作断代终裁。蕭登福《從敦煌寫卷中看道教星斗崇拜對佛經之影響》[国家图书馆PDF](https://ccsndb.ncl.edu.tw/nclccs/pdf/001162510_0317.pdf)实际截图index6印页323，列敦煌佛经中南北斗星名、外辅内弼及天府天同天相天枢天机；这是现代论文汇总，尚未定位每个星名对应写本原叶。其关于道教对佛经影响的方向属于作者解释，须与具体文本、原始梵/汉版本及年代分层检验，不能推广为一切佛教占星皆来自中国。保留T1305/T1306、敦煌诸星母及道教南斗六司原文待核。

NEXT：优先核南斗六司星君的具体名称与次序（尤其天枢/天梁/天同/天机）、北斗辅弼与紫微左右昌曲的独立安法，寻找敦煌真实原叶及《開元占經》目标版刻；继续南印度方盘原图与跨文明中介。R9补T1305/T1306/T1307/T1308/北斗七星延命經/北斗七星念誦儀軌/北斗七星護摩祕要儀軌/太上玄靈北斗本命延生真經/道藏617/11-346/開元占經卷67/易斗中/715125/邱博舜/貪狼諸詞來歷初探/242566/5965/蕭登福/001162510_0317/7356346222820753458/1jvzooy7dkbhh/NGJ892411999012282111706。保留R8发布、R9全库查重、古本与传播方向未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13b. 南斗六司1713年具款原件、星曜归属与安星序列分离（2026-11-27）

同对话基线HEAD `b49bfa76c0f7da3acad5d56f43b1e9b4aa17184a`、tree `57ab1f4da88c93bc19a736c8f10545fe319bfc4d`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威原blob解析、五P0/0059核阅，不冒称R2快路径。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条对中書000059/中书000059/460282/460283/460288/南斗六司/南斗六星/DZ0624/云笈七签/雲笈七籤/1lp3hj6pj7y9f/245617/1kg3n86pw58v6/永樂宮/永乐宫/1jvzoopnqo0t6/7356346219641471002字面命中0；279分片未全查，不能断言新增正式来源。R8大型台账发布仍阻塞，本次只保存待准入检查点。

**南斗六司具款物件直接图像证据。** [国立故宫博物院馆藏1578](https://digitalarchive.npm.gov.tw/Collection/Detail/1578?dep=P) l41–51、65：中書000059N000000000，作品号中書00005900000，王道化楷书，一册16开30幅，馆方定1713年。实际打开馆方[图10](https://digitalarchive.npm.gov.tw/Image/GetImage?imageId=460282&randomCode=48971600836)、[图11](https://digitalarchive.npm.gov.tw/Image/GetImage?imageId=460283&randomCode=72710407805)、[图14](https://digitalarchive.npm.gov.tw/Image/GetImage?imageId=460288&randomCode=46829867617)并目验600×450显示图。图10可辨第一天府司命上相镇国、第二天相司录上相镇岳、第三天梁延寿保命、第四天同益算保生、第五天枢度厄文昌炼魂；图11第六天机上生监簿大理，续有六星童子、火铃将军；图14康熙五十二年癸巳三月十八日款与馆方释文相符。图12亦实际打开，图13超时，与目标六名无关。三张目标影像属于同册，非三个独立实物；尚未下载原尺寸字节或计算图像SHA256，不冒称达到hash绑定全文校勘。馆方低阶CC0、中阶CC BY 4.0；无付费，无上传图片。对照[识典DZ0624_2](https://www.shidianguji.com/book/DZ0624/chapter/DZ0624_2)第一司“上将”异于1713手书“上相”，第二司录非一律规范成司禄；保存原字。道教文化中心[目录618](https://zh.daoinfo.org/index.php?title=太上说南斗六司延寿度人妙经&variant=zh-hans)列正统道藏伤字号、涵芬楼341册、三家本11册，宗教叙事永寿元年不能作为成书纪年。1713见证的是清代具体物件，不倒推为汉代或宋代实物。另[永乐宫壁画保护研究院2023解读](https://www.sxrcylg.cn/a/zuixindongtai/811.html) l24–65据王逊1963年题材研究辨识朝元图六司同名；是研究者图像识别，不等于壁画题签实证，暂不以现代名称反向证明元代六星全部题名。

**从天文星官到宗教分职的范围差别。** [《晋书》卷11天文志](https://www.shidianguji.com/book/HY2499/chapter/1kpb3jjwt7twb)、[隋书卷20](https://ctext.org/wiki.pl?chapter=258068&if=gb&remap=gb)与[《开元占经》卷61](https://www.shidianguji.com/zh/book/SK1586/chapter/1kg3n86pw58v6) l13–14、《开元占经》[CTEXT245617](https://ctext.org/wiki.pl?chapter=245617&if=gb)段6：南斗北二星称天府庭，中央二星称相/天相，南二星称天梁；另有天机、天同等南斗别名及上将、相、妃、太子、天子等职位。此处三组各两星，与六司逐星命名不同；不把“相”自动校作天相，不把天关和天枢当同义，也不因旧引题即断具体古文年代。各电子转录尚未校原叶。文献先后为作品层比较，不能直接构造单线演化链。

**北斗辅弼与命盘辅弼的输入不同。** [《云笈七签》卷24](https://www.shidianguji.com/book/DZ1032/chapter/1lp3hj6pj7y9f)、[北斗九星职位总主](https://www.shidianguji.com/book/HY1734/chapter/1mbco00crwf8k)记斗七见二隐、洞明与隐元/弼等不同名称层，并分别叙内辅在第三星不可见、外辅在第六星下；不将内辅强制等同内弼或固定现代物理星。原文内部“辅”见与隐的不同语境待校。紫微全书识典[卷3](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l27–34明确左辅辰起正月顺行、右弼戌起正月逆行，昌曲按时辰从戌逆/辰顺。以子=0，月m=1..12，左=(4+m-1) mod12、右=(10-m+1) mod12，工具枚举12个月，两者索引和模12恒2，同宫四月未、十月丑；相对正月辰戌、七月戌辰。两曜随月移动，不等于天文斗旁固定辅星。该形式重放不涉及闰月政策，未作现实预测验证。

**宗教名集、斗属标签、排盘星系三者不能互换。** 南斗六司天府天相天梁天同天枢天机，与现代十四主星名集交集5，北斗七名交集5，两组交集不重叠，共10/14，其余紫微、太阳、太阴、七杀；这是字符串层比较，天枢全号含文昌但不是独立星名同一的证明。卷3 l192–230把天机天同天府天相天梁七杀归南斗，紫微中天、日月及文昌为南北斗等；[卷一诸星问答传文](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzoopnqo0t6)检索片段及[具体页7356346219641471002](https://www.shidianguji.com/zh/mid-page/7356346219641471002)见天机为南斗第三益算，与道教第六上生及第四天同益算不同。卷一全章find未命中不作负证，未核其余各星编号的原叶，不强定完整编号。卷3 l23–25实际安星诀天机天同在紫微逆行组，天府组另含太阴、贪狼、巨门、破军等北斗或南北斗标签星；因此算法上宜称紫微星系、天府星系，不应直接叫北斗六/南斗八而抹消古籍另列的斗属。此前18正曜计数仍需原页复核（该段还列禄存）；天同水金、七杀火金也须保留传文口径。未改排盘。另l242–243化忌属水即计都星是下一轮七曜四余术语迁移的直接文本线索，不据一处即判物理计都与四化算法相同。

NEXT：优先核紫微帝座/天府司令、太阳太阴、七杀、文昌的早期星官与宗教名义，以及“化忌即计都”与七曜四余之间是否只是象征对应；继续南印度方盘和唐宋原叶。R9补中書000059N000000000/中書00005900000/1578/460282/460283/460288/王道化/南斗六司/南斗六星/太上說南斗六司延壽度人妙經/DZ0624/DZ0624_2/618/永樂宮/永乐宫/朝元圖/王遜/1kg3n86pw58v6/245617/HY2499/1kpb3jjwt7twb/258068/雲笈七籤/云笈七签/1lp3hj6pj7y9f/1mbco00crwf8k/7356346219641471002/化忌即計都。保留R8发布、R9完整查重及古本未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13c. 北斗本命星与紫微命主同表异输入、竹罗三限及计都语义迁移（2026-11-27）

同对话基线HEAD `2019beb64461bfe34ae52eea10f43b48de7cb737`、tree `816acb50e1da6deaac1348cafc06104536a58bfc`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威原blob解析与五P0/0059核阅，不冒称R2快路径。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条实查7356346222862483466/1jvzooy7dkbhh/T1308/T1307/計都/化忌/竹羅/竹蘿/圖書編/图书编/天官書/天官书，命中3条：EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS、EXT-TUSHUBIAN-HARVARD-1613-V32（条目内部卷次需另核，非本轮卷21）、EXT-AHPU-CNMARC-905B-LOGIN-NUMBER-CONTROL（无关命中）。279分片未全查，不作正式新增来源断言。R8大型台账发布仍阻塞，继续待准入检查点。

**重要正面证据：命主与北斗本命配属完整重合。** [识典SDZJ0170卷3《安命主》](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l156–160明确子贪狼、丑亥巨门、寅戌禄存、卯酉文曲、辰申廉贞、巳未武曲、午破军，并以午宫、子宫安命为例。对照[《七曜攘災決》T1308卷2](https://deerpark.app/cbeta/T1308/2) l604和[《佛說北斗七星延命經》T1307](https://deerpark.app/cbeta/T1307) l19–58、13a既核图文，7组12支完全相同。T1307星名在后文，生支按片假名图标定位；T1308一行直接并列名称/支/曜，较明确。两佛典与前轮道经证据不能假定互不相依。紫微表取命宫支，不取固定星的实际坐标；该命主另须寻找相应星在盘中的宫位。传统北斗表生人支的年/日/时语境尚需核定；若条件假设取生年支，则对12年支×12月×12时的1728种形式组合，与紫微命宫支查表仅264组合相同、1464不同（非实际人口概率，也不是传统表取年支的证明），清晰显示同表不等于同输入函数。已知文献相似属高特异性机制传承候选，仍需早期物件、可定年中间文本与原始语境，不能立即建立已证直接传承边。卷3《安身主》l162–164另见子午火铃等读法，与今常见子午火星尚需辨析；不把命主表套身主，不改运行时。

**竹罗三限同名而作用改变。** 同卷l172–174《定男女竹羅三限》正面记按帝星局例逆行、以七杀破军及三方四正为条件，再论巨暗及二限相遇；[《星學大成》卷07](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷07)则采用日月出没、四组三方主的昼夜次序与年数、纳音四煞等。两者不应因共同名称而合并为同一算法，紫微该段“此二數”“佳作”等仍有传文/指代疑点，未校目标古本原页，不建立完整可执行规则或将传统吉凶叙述当实证。与12w比较可形成术语借用、机制改造的候选，而非已证单线传承。

**四化与四余的类型区别。** 同卷l242–243及[具体页7356346222862483466](https://www.shidianguji.com/zh/mid-page/7356346222862483466)直接读得化禄土、化权木、化科水、化忌水，化忌另称计都星；其余三项仅明列配合星曜，不提供紫炁/月孛/罗睺逐项对应。该书l59–63四化歌明按年干给已有星曜赋禄权科忌，工具抄表10干40槽，每行四个不同星曜；例如甲廉破武阳、庚日武同相、壬梁紫府武，以本版字面为准，不覆盖其他四化候选。甲化忌为太阳、乙为太阴，已表明化忌承载星曜不固定，不可取历算计都所在宫作为紫微化忌位置。另l236陀罗亦称化忌，是属性谓词/别名层，与四化表中年干触发的化忌不能自动合一。卷3电子传文题署陈摶不作北宋成书证据，具体页可定位但尚未目验原书图像。
[《圖書編》四库传文卷21](https://zh.wikisource.org/zh-hant/圖書編_(四庫全書本)/卷021) l145明确木余紫炁、水余月孛、火余罗睺、土余计都，称四者有行度无形象；[《古今律厯考》卷64](https://zh.wikisource.org/zh-hant/古今律厯考_(四庫全書本)/卷64)列罗计为交道首尾、炁起闰法、孛月行迟处等，复用既有12r相关待核。与紫微四化土木水水明显不同，尤其本版化忌水与图书编计都土；不以五行重合或数目相同强造一一映射。不能从一条别名直接推出四化起源于四余，也不能用现代天文交点意义覆盖所有古代罗计文本，保留P4071、T1308不同定义。

**紫微帝座及日月名义的早期旁证。** [《史記集解》四库本卷27](https://zh.wikisource.org/zh-hant/史記集解_(司馬遷,_四庫全書本)/卷027)所收天官书正文将中宫天极、太一与紫宫藩卫联系；索隐、正义又有紫微大帝及北斗帝车、文昌宫六星、辅星等解说。严格区别西汉作品正文、三家注时代与四库后出传本，未见目标早期原叶。它支持早期天文政治象征比较，但不证明紫微斗数的虚拟帝星即某一恒星或计算法源自天官书。[识典SDZJ0170卷3](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l194–228称紫微土中天帝座、太阳火化贵、太阴水化富、七杀火金南斗将星，l10/25/282的纳音五局生日定位、星系固定宫步及天府对称规则并非实时观测太阳、月亮和北极星的坐标。七杀早期独立星官名的精确原文尚未取得；不得据八字七杀同名或后世泛称认定来源。保持未决。

NEXT：优先寻找日本公文书馆及其他可定年紫微全书古本的安命主、竹罗三限、化忌即计都目标原叶，继续北斗命主规则的早期用法与身主异文；追七杀术语及四化歌独立版本，补早期天官书/斗星具体见证。R9补安命主/安身主/命主星/生人本命/定男女竹羅三限/竹蘿三限/化忌即計都/陀羅化忌/7356346222862483466/圖書編卷021/图书编卷21/史記集解卷027/天官書/中宮天極/紫宮/文昌宮/七殺南斗將星。南印度方盘、R8发布、R9完整查重及古本未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13d. 万历捷览命主输入的既有证据衔接、子午身主分取及四化传本对勘（2026-11-27）

同对话基线HEAD `a05c7f2b1de38299d591cc80580007393a5d5fe5`、tree `e7dab108c0e0107c6810e5725daab70716e7bfde`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。沿用12u本对话完整权威blob解析与五P0/0059核阅；本轮再解析Matrix及ledger，核HPA-ZIWEI-012、014、022、023，未找到标题直接含命主/身主/四化的风险条目（仅标题检索，不证明全ledger无绑定）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647条对changxianyi/nanyang-ming-seven-volumes/1078787/SDZJ0170/cc.cust.edu.tw/翁彩瓊/火鈴星/火玲星/庚日武同相/庚日武陰同命中既有EXT-SHIDIAN-ZWDSQS-LATE-ZI、EXT-NAJ-ZWDSQS-MING-1078787、EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS，279分片未全查，不作新正式来源断言。

**与已登记1581早本衔接，而非重新发现。** Matrix HPA-ZIWEI-012、022明列EXT-ZIWEI-JIELAN-1581:CH31为出生年支命主，QS为命宫支，12OI已有只读历史候选API，不是本轮才发现或需要重开产品。根registry条目确认1581金陵书坊王洛川刻本的书目旁证为EXT-SHANGHAI-LIB-JIELAN-1581及EXT-CHINESE-RARE-BOOKS-CATALOG-JIELAN-4051；此前已核书目p40并纠正OCR。Tianji [原登记转录入口](https://tianjihq.com/zh-TW/learn/books/ziwei-jielan)本轮直开失败、搜索无结果；仅复用既有章级转录/版本定位，未获CH31/32古叶，不升级原页等级。与13c传统北斗本命支表相比，捷览年支输入尤其值得追踪；传统佛道表的生人支具体时间语义仍未完全证实，故不声称捷览必然直承。13c条件枚举仍成立，但须纳入既有捷览候选作为更早的明刻作品证据。

**新增现代解释候选：子火午铃。** [识典卷三](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l162–164为火鈴，[维基卷二](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二) l312–314为火玲，HPA-ZIWEI-023既有1581捷览CH32铃火复合、现代全火/全铃/复合未决。此次实际目验[中華科技大學网域公开讲义《室內風水與環境評析——紫微斗數命盤步驟》](https://cc.cust.edu.tw/~wtcbee/index.files/teaching/98-1/Geomancy2/lesson/21) PDF截图index0（标题、翁彩瓊老师讲授）及index12（印页13，四十一安身主），正文明确子年火星、午年铃星，年支输入。路径98-1为学期线索而非出版款识，封面摄影2007亦非讲义日期；未确认正式课程年月或师承。现代教材的可操作分取法仅限该讲义见证，不是明本字义裁决；追加候选Zi Fire/Wu Bell，不能把它自动等同既有全火或全铃。其他五组仍与全书复合表一致；与现行Wenmo兼容全火比较仅午一支不同，与全铃仅子一支不同；不得自动更改严格QS fail-closed、既有候选运行时或宣称新真实缺陷。后续正式准入须在既有HPA-ZIWEI-023及风险台账做证据绑定，不以本段代替正式入库。

**精确四化传文对勘。** [识典卷三l59–63](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh)庚日武同相；[维基卷二l201–208](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二)庚日武陰同，其他9干按字面和同义简称归一相同。1581捷览表依已核Matrix HPA-ZIWEI-014，庚日武陰同、壬梁紫左武；实际工具三表40槽差异={"shidian_vs_received":["庚科:同/陰","庚忌:相/同"],"jielan_vs_received":["壬科:左/府"],"jielan_vs_shidian":["庚科:陰/同","庚忌:同/相","壬科:左/府"]}。既有Matrix已明确识典全书来源作用域、捷览全表与S08生产40/40一致，且来源候选可同时输出。新增的维基传文庚读法支持不能笼统称所有全书同表；未确认维基所据版次和实物，不新增历史独立票。识典l59庚科天同/忌天相与维基庚科太阴/忌天同为同一行的两槽差异，不是两个版本完整互异。壬科左辅/天府差异另存，不混淆庚与壬。无算法重开。

**新增同一内阁文库物件的可执行影像导航。** [书格](https://www.shuge.org/view/zi_wei_dou_shu_quan_shu/) l74、92、98–123注明明南阳堂（或葆和堂）刊本、日本内阁文库、2册PDF替身；[常先易古籍书库来源页](https://changxianyi.com/guji/ziwei/) l151–165明确子060-0001，采集2026-11-12，266幅原刻影印、跨卷重复为271展示页。[卷三导航](https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-03/) l26–30实际返回第73–129幅，84–89为星曜图集中段。网页文本工具仅显示图页标题与查看原图文字，未返回实际图像或可验证独立图链；未目验安命主/身主/庚四化目标叶，不能宣称影像校勘已完成。与既有EXT-NAJ-ZWDSQS-MING-1078787、12t lineage bridge同物件路线，严禁镜像重复计独立本。

**发布阻塞复审。** 实际复读11a/b/d/e/f，R8隔离重放62+9成功但4,076,303字节候选ledger仍未发布；原格式有大量直接读取依赖。未取得新的可靠Git写通道，不重复失败的大blob请求、不变更旧workflow权限、不迁移格式。此轮新现代分取候选先保全在此待准入检查点，尚未进入正式Matrix/ledger，不得误报新增正式证据。继续保留五P0。

NEXT：利用新增影像导航定位73–129中的安命主/安身主、庚四化歌及图表目标叶，核1581捷览CH31/32/23古本，追早期子午分取法与作者可核师承；继续北斗传统年支证据、南印度方盘及R8正式发布。R9补changxianyi/nanyang-ming-seven-volumes-20261112/juan-03/子060-0001/1078787/翁彩瓊/翁彩琼/cc.cust.edu.tw/Geomancy2/lesson/21/子年火星/午年鈴星/子午人火鈴星/子午生人鈴火宿/庚日武同相/庚日武陰同/壬梁紫左武/壬梁紫府武。保留R9全库查重、古本原叶、R8发布未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13e. 晚清年支命主独立作品见证、十八正曜计数与明刊命图交叉检验路线（2026-11-27）

同对话基线HEAD `98c03c89961c752e95dfae845d3d9cf8351fed23`、tree `c5a8936d3ecccd30abead52dbc859874c920d6d8`；最近3提交与docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威原blob解析、五P0/0059核阅；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647对sndmp.com/chenshupaipan.com/3212.html/3229.html/3238.html/十八正曜/一十八星/15856/子060-0001命中既有EXT-NDL-NAIKAKU-KANSEKI-BUNRUI-MOKUROKU-1971；对游藝錄/遊藝錄/游艺录/俞樾/CADAL01025514/12392926/252714/dsh-metaphysics/ziweidoushujingcheng命中0。279分片未全查，不断言新正式来源。R8大型台账发布仍阻塞，只保存待准入检查点。

**影像入口实见封面，目标页未取。** [紫微研习266幅阅读页](https://sndmp.com/library/quanshu/scan) l5–21明确区分明刊七卷两册与三卷电子转录，上册129幅；实际点击站方[2000px封面图](https://sndmp.com/classics/facsimile/quanshu/book-1/0001.jpg)返回可视影像，见题签紫微斗數全書上、内阁文库15856/子60-1及国立公文书馆水印。该数字替身与既有EXT-NAJ-ZWDSQS-MING-1078787、12t/13d路线一致，不增独立物件。馆方img/4468520仍403；按公开编号尝试0075–0079.jpg及阅读页page=78/81/89均不可访问，不判目标缺文。另[辰枢转录目录](https://www.chenshupaipan.com/books/1.html)自述南阳堂七卷，实际读[四化](https://www.chenshupaipan.com/books/1/3212.html) l6、[命身主](https://www.chenshupaipan.com/books/1/3229.html) l7、[竹罗及星曜](https://www.chenshupaipan.com/books/1/3238.html) l6、[五局图诀](https://www.chenshupaipan.com/books/1/3244.html) l7。庚日武同相、壬梁紫府武、命宫支命主、子午火鈴、化忌即計都均与识典对应，甚至共享可疑“卯命主星也”“佳作”等字，不能视为独立转录校验或原叶证据；站方明确允许有整理讹误。本轮纠正上一轮进展口头描述中将南阳堂与维基卷二异文直接当作已核原叶的潜在误解：仅证转录间差异，版本实物读法尚待目标原图。

**十八正曜数量疑点的限定枚举。** 对照识典[卷三具体页7356346222862483466](https://www.shidianguji.com/zh/mid-page/7356346222862483466)与上述转录，紫微至辅弼实际列现代14主星、禄存、昌曲、辅弼=19个单星，原文称一十八星，另明确魁钺天马不入正曜。工具展开名单计19；若禄存另计则18；若辅弼作为一组计则18；另有传本增减可能，均不选胜。Matrix标题/文字检索只命中既有现代十四主星借宫相关HPA-STRUCT-009/010/011，不表示所有Matrix均无此议题；不能因此改变运行时借星范围或把18正曜等同十八飞星。现代[白话命理来源说明](https://baihuamingli.com/ziwei/sources/)也指出19/18疑点，仅现代旁证，不计古本。 

**晚清俞樾《游艺录》卷五——年支命主持续使用的强候选。** [识典CADAL01025514](https://www.shidianguji.com/book/CADAL01025514/chapter/1l47nq0uupv6u) l28–29明确命主与身主均取生年支，以子年贪狼、丑年巨门为例，火铃仍复合；[国家图书馆影印NLC892-GBZX0301010898-252714第97册PDF](https://upload.wikimedia.org/wikipedia/commons/5/57/NLC892-GBZX0301010898-252714_%E6%98%A5%E5%9C%A8%E5%A0%82%E5%85%A8%E6%9B%B8_%E4%B8%89%E4%B8%89%E4%BA%8C%E5%8D%B7_%E7%AC%AC97%E5%86%8A.pdf)电子提取l2102–2112及[SSID12392926 PDF](https://upload.wikimedia.org/wikipedia/commons/b/b0/SSID-12392926_%E6%98%A5%E5%9C%A8%E5%A0%82%E5%85%A8%E6%9B%B8_%E9%81%8A%E8%97%9D%E9%8C%84_%E8%97%9D%E4%B8%80-%E5%85%AD.pdf) l2726–2734同样明确年支及例。后者12命主表完整提取与13c同；前者机器提取把寅戌禄存疑作廉贞、身主寅申/巳亥天机天梁颠倒等，不作原字异文裁决。两PDF截图分别因59,303,996与43,189,253字节超限失败，目标叶尚未实见；两个数字对象是否独立刻本待证。[CiNii BB19945538](https://ci.nii.ac.jp/ncid/BB19945538)著录俞樾《游藝録》6卷、春在堂全书第78册、推定光绪九年1883；[国学大师转录目录1010155oi](https://www.guoxuedashi.com/shumu/1010155oi.html)亦指NLC藏1883本包括游艺录六卷，但未绑定上述两扫描具体版次，不把1883目录自动填到每个扫描物件。与既有1581捷览CH31的年支输入相比，晚清另一作品保留相同取法的证据价值较高，仍不能断定俞樾直接抄捷览。另识典l30、33–35载巨门土、七杀金、化禄权科均水、正照对宫/合照三合/拱照四正（子午卯酉等），与全书语义及五行分类不同，须核原叶与图表；不覆盖既有星曜属性及合照定义。

**反向子午分取的现代证据。** [《紫微斗数精成》公开转录](https://www.ziweicn.com/s/ziweidoushujingcheng/007.html) l303–314表末列子贪铃、午破火，注释明确身主取生年支；[开源项目xuanfu-web/dsh-metaphysics README](https://github.com/xuanfu-web/dsh-metaphysics)公开说明另一选项verse按铃火字序子铃午火，默认子午皆火。此为现代书籍转录/软件自述，未核版权版次、源码及实际执行，不是独立古籍票，也未确定软件与书籍的依赖。与13d讲义子火午铃构成相反分取见证，故候选至少区分复合、双火、双铃、子火午铃、子铃午火，禁止强定唯一古法。

**新的原图反推规则研究路线。** [农历的天文计算·紫微斗数](https://lhttjdr.github.io/calendar/docs/folk/ziwei) l209–215,321,324–326,376–386,405–409，自述南阳堂卷六114命图、15幅庚年图支持天同科天相忌、95幅非子时火铃图位仍为起宫，并称韩国藏《紫微斗數方書》153页写本子午令、辰戌文曲。此是外部研究者自述的可检验数目和结论，不是本项目已重放的数据；需获取原始图号、转录表、代码版本和韩国馆藏确切ID，并独立复核。其正文称1607续道藏十八飞星为现存有确切年代最早刻本，若泛指全部紫微斗数即与项目已登记1581捷览书目冲突；须区分派别，不整体接受其断代。其将火鈴三字解释为五行火+铃星、以韩国令字作证，是新增可验证训诂假说，而非已确定全书原意。继续区分十八正曜与十八飞星两套结构，比较后者十二宫人事顺序、紫微起法与七政的联系，不预设直接谱系。

NEXT：优先核韩国方书馆藏、页9/10子午令与辰戌文曲、南阳堂卷六原命图及俞樾原叶；核114图/15庚/95火铃计数及图内可辨字段，不照搬外部结论。R9补sndmp.com/classics/facsimile/quanshu/15856/chenshupaipan.com/3212.html/3229.html/3238.html/3244.html/十八正曜/一十八星/俞樾/兪樾/游藝錄/遊藝錄/游艺录/CADAL01025514/12392926/252714/BB19945538/1010155oi/子年生則貪狼/ziweidoushujingcheng/子鈴午火/dsh-metaphysics/lhttjdr/紫微斗數方書/子午令/辰戌文曲。R8正式发布及R9完整查重、南印度方盘与原叶未决；transmission_impact=NONE，0059及0006保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13f. 韩国方书既有证据复用与《古今命星圖》实际方盘四例、独立区域复算路线（2026-11-27）

同对话基线HEAD `4f90c42029400a87ea1e27e68783db39a14639c7`、tree `bd13c8967298a0ab3bda7b8c85fbb57462cb59bd`，最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress，无exact-HEAD continuity成功。复用12u本对话权威原blob解析、五P0/0059核阅；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。根647对CNTS-00047981909/KOL000021670/21785733/古今命星圖/古今命星图/E0003348/고금명성도命中0；实读manifest与13ZU/14H/14U/14W/15BX/15BY六片，核blob一致，均无古今命星图的标题命中，279分片尚未全查（尤其须检古今命星圖与命字异写），不宣称新正式来源。R8发布阻塞未解除，仅追加待准入检查点。

**韩国方书已在根登记，不能重复登记。** EXT-KOREA-NLK-CNTS-00047996572-ZIWEIDOUSHUFANGSHU绑定两卷一册、34.2×23.3 cm，master_bib_no21581878、KOL200100663、UCI G701:B-00047996572，既有PDF SHA256 b21bbf3e2c7cdada4153f847ff9f359dbb29e71998e1f931417d108b571b23c3（75,687,209字节），原影p124–126已经用于晚子时核验，原校勘记录保持。本轮复核[Commons文件](https://commons.wikimedia.org/wiki/File:CNTS-00047996572_紫微斗數方書.pdf) l123–142、196–216，实际点开馆方来源数字替身[封面缩图](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/98/CNTS-00047996572_紫微斗數方書.pdf/page1-500px-CNTS-00047996572_紫微斗數方書.pdf.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=commons.wikimedia.org)，目验秘傳紫微、春岡藏、古1490 52（贴签）。Commons声明SHA1 0ecf0cdc7ae9a2e0d427501bb0fdef901a851a0a，非本轮重算。目标p9/p10页面及缩图均未返回；原PDF请求被工具75687209字节限制拒绝，馆方旧数字入口417，新目录跳至通用检索，未获得目标叶，不能升级子午令、辰戌文曲、丙丁猪鸡、巳酉丑戌火卯令等外部转述为目验。现有p124–126原页证据不自动覆盖p9–10。

**既有朝鲜《紫微數》与《方書》不是同一物件。** [韩国国图2021专题](https://www.nl.go.kr/NL/contents/N20103000000.do?schIdSub=CO20211102161426612100&schM=contView) l546–587复读，14U、14W及15AV已有同物件归档，古7300-10乙亥字残本、KOL200200680，失书首、作者及刊年未详。机构解题列外局十二位从星及巽震两宫中太极北斗、天库南斗、天雷罗睺、天暴计都、白衣月孛、进神紫气、天相火星、暗金火宿七杀等。此为机构现代释读，显示七曜四余名称与其他星曜并见的比较入口，不证明其为《方書》、十四主星或十八飞星同一体系。复用既有14U/14W原盘起数重放及TW-OPEN-0013，未新增该馆藏证据等级。

**发现另一大型区域命盘集合《古今命星圖》。** [韩国学中央研究院学术百科 E0003348](https://encykorea.aks.ac.kr/Article/E0003348) l113–128著录两册未分卷写本，作者、刊行未详，甲至癸十组图数76/69/72/70/60/56/84/63/67/70，工具实际求和687，上册347、下册340，与百科总数一致；非本轮逐盘计数。校正书名为古今**命**星圖，不采用同音检索误写名星圖。[Commons上册](https://commons.wikimedia.org/wiki/File:CNTS-00047981909_1_古今命星圖.pdf)与[下册](https://commons.wikimedia.org/wiki/File:CNTS-00047981909_2_古今命星圖.pdf) l123–140、199–219均绑定韩国国图CNTS-00047981909、master_bib_no21785733、KOL000021670、UCI G701:B-00047981909，两册25.7×19.5cm，各175 PDF页；分别34,467,826和28,266,362字节，声明SHA1 b6de3891fa6ab15bbe2d7ee7a0add135b11bd0be/f426489bab5fdb6c4627b47871362041c55c09d0，未自行哈希。175+175是影像页数，不是命图总数；两册同一馆藏组合，非两个独立书系。百科列中朝人物各组，仅证明其编排线索，不认定这些出生资料真实、预测有效或与南阳堂命例完全独立。

**直接目验四个方形命图。** 依Commons页面发出的实际链接打开[上册封面](https://commons.wikimedia.org/wiki/File:CNTS-00047981909_1_古今命星圖.pdf)、[上册PDF第2页](https://commons.wikimedia.org/w/index.php?page=2&title=File%3ACNTS-00047981909_1_古今命星圖.pdf)、[第3页](https://commons.wikimedia.org/w/index.php?page=3&title=File%3ACNTS-00047981909_1_古今命星圖.pdf)、[下册封面](https://commons.wikimedia.org/wiki/File:CNTS-00047981909_2_古今命星圖.pdf)对应500×707图。封面均题古今命星圖，下册有坤字及右上墨记（未校纪年）。上册PDF第2、3页印/扫描底标1、2，每页2个方形十二宫外围格，共4个实际目验图位。第2页上图由右上命宫向左沿外围可辨命、兄、妻、子、财、厄、迁、奴、官、田、福、相；第3页上图从左下命宫逆沿同序，其中末宫相的具体全称尚待文本。两图可见中央干支月日时与阳金/阳火、盘内紫、府、武、曲等简称；属于功能序列近于十四主星本而末宫“相”不同于现代父母的强比较入口，不能仅据“相”扩写相貌或判某派。p2上图中央九月初五日、寅时候选，p3上图三月初七日、寅时候选；低分辨率未确认每一字、支位或局数，不作为已验证命身/四化数值，下一轮需原尺寸目标图。实见4图不等于687全阅，亦不能据方形确认南印度祖源或给抄本定年。

**外部114图研究内部边界。** 复读[农历的天文计算·紫微斗数](https://lhttjdr.github.io/calendar/docs/folk/ziwei) l376–387、405–448。l381报告15庚图支持同科相忌，但l438明确叶华图同时圈天同和太阴为科，整体表l423科112图中111合、忌111图中110合，故不得简化成所有15图无冲突。研究还报告96/114全合，18图至少一处不合，作者对其归因（刻错、误日、闰月等）待独立验证，不自动当古籍错误。外部代码、原始转录矩阵与古本图仍未核，不以其现代选铃规则关闭HPA-ZIWEI-023。区域图比较须记录命例来源、年月日时、宫名、星曜、化标、异读、缺项、复算候选，不把相同名人生辰当独立样本。 

NEXT：优先读取《古今命星圖》原尺寸连续目标页、特别下册庚组84图（起始页须实际定位，不凭图数猜页），提取可辨生辰、宫位、四化标记；并继续核方书p9–10与南阳堂卷六114图。R9补CNTS-00047981909/KOL000021670/21785733/G701:B-00047981909/古今命星圖/古今命星图/古今名星圖/고금명성도/E0003348/CNTS-00047996572/KOL200100663/21581878/秘傳紫微/春岡藏/古1490 52/子午令/辰戌文曲/巳酉丑生戌火卯令/丙丁猪鷄位/葉華/叶华。R8发布、R9完整查重、方书与南阳堂原叶及南印度方盘未决；transmission_impact=NONE，0059、0006保持OPEN，0013既有未决不变，正式计数、Matrix、graph、core不变，不终验。


### 13g. 《古今命星圖》下冊兩頁四圖目驗、兩例五行局條件重放與庚組取圖阻塞（2026-11-27）

同对话基线HEAD `ee2a36193386fed6af56aef110db8c8b6f72f8ef`、tree `96a55daf65b50c5764b38fb73d460aef005c8d4b`；最近3提交及docs tree六权威blob未变，20 Actions中19 success、clean-training-system in_progress（46026030454），无exact-HEAD continuity成功。复用同对话12u权威原blob解析、五P0/0059核阅及13f根与六片查重；本轮未新增物件，不重复计票，不冒称R2快路径或全库查询。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。R8发布仍阻塞。

**来源与实见图位。** [下册Commons物件](https://commons.wikimedia.org/wiki/File:CNTS-00047981909_2_古今命星圖.pdf)明确175 PDF页、28,266,362字节，CNTS-00047981909、KOL000021670、21785733；与13f同一藏本。[下册第2页](https://commons.wikimedia.org/w/index.php?page=2&title=File%3ACNTS-00047981909_2_古今命星圖.pdf)及[第3页](https://commons.wikimedia.org/w/index.php?page=3&title=File%3ACNTS-00047981909_2_古今命星圖.pdf)均通过站方所发500×707图链直接目验，上/下各一盘，底标1/2；本次新增4图，合13f上册4图累计8个明确图位，不是8例完整复盘。另直接打开[AKS百科 E0003348](https://encykorea.aks.ac.kr/Article/E0003348)所发[封面照片](https://devin.aks.ac.kr/image/480c683b-1985-4507-8aa2-ddd4ffaef975?preset=page)及[命图照片](https://devin.aks.ac.kr/image/ee7d0e97-58e3-4baf-8446-221478586bb2?preset=page)，两册有乾坤标识，命图照片350×350左右、朱印覆盖部分；未绑定照片与PDF具体图号，不新增累计图位，不把同物件拍摄当独立古本。百科作者权五镐1995撰、2023修订，文献总数与分组仍为现代解题，不是逐图清点结果。

**原图限定录入与条件重放（人工读缩图，未OCR）。** 下册PDF p2上图中心候选读己酉三月二十二日辰时、陰水；下图己亥九月二十八日辰时、陰土。两图沿人事宫顺序可辨命兄妻子財厄遷奴官田福相，与13f相同；缩图上地支小字、宫格物理朝向和全部星名/化标不足以确定，禁止先假定现代方盘方位再当作图中实见。p3上下图亦实见而中心字与支位未达到独立判读门槛，本轮不录数值。工具用子=0，m=月数、h=时支，p=(2+m-1)%12，命=(p-h+12)%12、身=(p+h)%12；年干序甲0，寅宫干=(年干序%5*2+2)%10，命宫干=(寅宫干+(命支序-2+12)%12)%10。己年丙寅起：上图条件命子、身申、丙子澗下水→水二局；下图条件命午、身寅、庚午路旁土→土五局。两个计算五行与中心陰水/陰土的末字相符（2/2限定字段），阴与己年同属阴亦相符，但中心标记具体术语定义未由本书独立说明，二/五局数不是直接目验；不能称已独立验证原图命宫支、身宫、全星或四化。记录状态 CENTER_INPUT_TENTATIVE / ELEMENT_CONSISTENT / PALACE_BRANCH_UNVERIFIED / FULL_REPLAY_NOT_RUN。对两例生日不作公历转换、闰月与晚子时推定或人物实际生辰认证。

**庚组实图取得失败的可复查边界。** 复查下册馆目己56、庚84，尝试Commons page=29/30/31及相应29、30号500px缩图，均返回不可访问；这些数字只是依据每页约两图的侦察索引，封面、空白、实际每页图数和组界未经目验，不能将29/30当庚组起页。1000px第2/3页亦不可访问；原PDF公开链接返回28,266,362字节超限，实际容器curl请求upload.wikimedia.org DNS解析失败，故无本地原PDF、无hash重算、无原分辨率裁图或PDF截图可用。官网图号和当前合法公开路线保留；不重复失败请求、无绕过访问限制。尚未目验任何庚组确定命图，庚化科忌样本为0，不借百科84或外部15图代替。若取得文件，按PDF页序、上/下图ID、原字与候选读法、中心输入/宫支/宫名/星曜/化标、同源命例、可辨率、每槽差异分别录入，再盲比已登记三种四化候选；缺字及同时标科不强归胜。

NEXT：优先取得可合法下载的下册PDF或独立馆方高分图（保持物件绑定），确定己/庚分界与庚组可读图并独立比较；并行保留南阳堂114图、方书p9–10、南印度方盘、早期北斗年支输入等未决。无新物件、仅扩13f同物件图位，R9查询补AKS两张照片UUID 480c683b-1985-4507-8aa2-ddd4ffaef975/ee7d0e97-58e3-4baf-8446-221478586bb2/己酉三月二十二日/己亥九月二十八日。R8正式发布及R9全库查重尚未完成；transmission_impact=NONE，0059、0006及0013保持OPEN，正式计数、Matrix、graph、core不变，不终验。


### 13h. 泰米尔贝叶命图定位与 Jammu 2882 梵文注本十幅角分图实见（2026-11-27）

新对话基线HEAD `01716383e429abe52172056d2f9cb3828f531c4a`、tree `3e317c579a0da7dc3d38838ff166e8e1187d38d9`，最近5提交及3个开放PR已核（#364为独立换日审计，未合并）。R2视图六绑定逐一与docs tree相符，但精确HEAD无连续性成功；普通fetch_file取current-state返回空，已按R1回退逐一fetch_blob并完整JSON解析六权威输入（字符数1710830/3737867/182391/976889/593186/1185033），核state 1.1587.0、Matrix222行、root647、extension852/279片、graph819/581、全部五P0及0059现行动作、最后checkpoint与最新Matrix/广度批次。精确HEAD Actions复检：{"total":20,"success":19,"other":[["clean-training-system","in_progress",null]],"continuity":[]}。未将视图当权威。R8大型台账发布和R9全库查重仍未解除；本轮仅在原检查点追加原图/目录证据，不改变权威语义状态。

**南印度目标叶准确缩小。** [British Library EAP1294/2/33 直接馆目](https://searcharchives.bl.uk/catalog/040-004311567) l14–62、71–113明确总件VP033、MDARK ark:/81055/vdc_100158870959.0x000001，Villiampākkam collection，原件在Madhurantakam，相关地Mēlamānpaṭṭu (?)，目录日期1750–1900，复合、残损。子项VP033a EAP1294/2/33/1为颂文images1–10；VP033b EAP1294/2/33/2为可能属于物主的出生图、9叶、images10–33，边界10重合照录，不推定24个独立命图；作者未详、抄手Veṅkiṭācalu?。馆目总件27叶33 TIFF不等于子项数量；地名及抄手疑问保留。实际点击[数字阅读页](https://eap.bl.uk/archive-file/EAP1294-2-33)返回JS机器人校验，未取得任何目标影像；馆方CC BY-NC仅研究用途，不上传图像、不绕过访问限制。旧R7宽泛目录线索细化为可定位图叶，但非直接方盘证据。

**另一种四角分格的印度图形实际目验。** [Source Library书目](https://sourcelibrary.org/book/brihat-jataka-vivritti-bhattotpala-comm) l186–210记 Brihat Jataka Vivritti (Bhattotpala)，Jammu，目录1800，472扫描页，梵文，来源Internet Archive；实际来源链接指向[IA BrihatJatakVivrittiBhattotpal2882Alm13Shlf2DevanagariJyotish](https://archive.org/details/BrihatJatakVivrittiBhattotpal2882Alm13Shlf2DevanagariJyotish)，打开超时。另[数字化团队eGangotri 2015-11-10公开记录](https://egangotri.org/2015/11/10/egangotri-xv-diwali-issue-manuscripts-from-srinagar-ashram-some-more-kashmirian-manuscipts/) 明列Bhattotpal 2882 Alm 13 shlf 2 Devanagari Jyotish Part1，支持同一馆藏号候选，不把2015链接/2017数字化/2026镜像计独立抄本。书目1800是目录给定，未见抄本纪年、题跋及完整原页，不能倒推为十世纪注者亲笔、六世纪原作或南印度起源。仍需查Jammu/Raghunath馆方目录确认抄本身份和来源。

实际打开[扫描p248图像裁片](https://images.sourcelibrary.org/gallery/69907c3e5f855ec553e72637/69907c3e5f855ec553e72730-0.jpg)与[p250图像裁片](https://images.sourcelibrary.org/gallery/69907c3e5f855ec553e72637/69907c3e5f855ec553e72732-0.jpg)，p248为3×3排列九幅红线图，p250另1幅。十幅均基本为3×3格，中格留空，四角方格各被斜线分成二个三角区，外围四边中格+八三角=12分区。p248多图可见点、短划与天城体字符，p250可见分区内字符；不把点划当星曜、不判全部图为十张出生盘、不把数字或缩写当已核读算法。p248右下图中心有字形，其余中心留白，仅外围分区计数一致；中心留空描述指主要几何非均无字。与现代紫微常用4×4外环、中央2×2留空、12矩形分区，及Iyer译注所述固定黄道格，在几何上并不相同。Source Library [p250图注](https://sourcelibrary.org/gallery/image/69907c3e5f855ec553e72732-0?gcollection=collection-jyotisha-indian-astrology) 将它称South Indian Rasi Chakra，但图注为AI生成；书页自身报告2026-11-26抽十页AI复查全部有严重错误（l73–75），不是本轮十页质量测量。拒绝用自动图注判地域或算法；本轮仅可复核裁片形制，未获p248/p250全页上下文、原始字形判读与独立年代证明。禁止由十二分区相同推断直传；应分别对照格形、坐标、宫序、入参、安星机制、年代、传播中介。

**1885译本补检。** 既有Wellcome [afmgm695](https://works.www.wellcomecollection.org/works/afmgm695) 与[Commons数字替身b2488442x](https://commons.wikimedia.org/wiki/File:The_Brihat_jataka_of_Varaha_Mihira_(IA_b2488442x).pdf) l101–136、192–210核为1885 Madras Foster Press，292扫描页、16,472,556字节，声明SHA1 d041b8205250e14bc2fc0437dbee2e2d2f4f0ea5，未重算；PDF超限，Wellcome viewer JS检查，IA page/6不可访问。新增[泰米尔数字图书馆同版目录](https://tamildigitallibrary.in/Articles/நூல்-47215-The%20Brihat%20Jataka%20of%20Varaha%20Mihira) 的关联阅读页列TVA_BOK_0047215、两PDF、2023-05-22上传，1885 Foster Press Madras；未见印页6、不证与Wellcome同物件/独立物件。沿用R7已提取译注，不提升为原图实见。

查重：完整解析root647对 EAP1294/2/33、EAP1294-2-33、040-004311567、VP033、b2488442x、afmgm695、TVA_BOK_0047215、BrihatJatakVivrittiBhattotpal2882Alm13Shlf2DevanagariJyotish、69907c3e5f855ec553e72637、Brihat Jataka Vivritti、Stotrapāṭhaṃ 均无命中；同样实读manifest指定15FF-R/R6/R7三片均无命中。其余276片未查，不能宣告全库无重复。R9补上述词及VP033a/VP033b/vdc_100158870959/2882Alm13Shlf2/69907c3e5f855ec553e72730/69907c3e5f855ec553e72732/286819807/Madhurantakam/Veṅkiṭācalu。未新增正式来源或谱系边。NEXT：核Jammu 2882原馆目录、全页p248/p250与实际年代，继续南印度VP033b images10–33、Kerala EAP1320/1/38和1885印页6的公开原图；韩国庚组及方书原叶仍待证。保留R8发布、R9全库查重及0059、0006、0013五P0等既有风险，transmission_impact=NONE，core CLOSED，不终验。


### 13i. 南印度 Nāḍī 命例年代与 Tājika 版本图式混用、跨语机制校验（2026-11-27）

同对话基线HEAD `52f1b2f205ceab4c02d33653ab8c7fb345aec9c7`、tree `d6c0212d53a8d50267127859005972cd2057af48`，最近3提交、13h已回读，仅原检查点修改；六权威绑定不变，复用上一轮R1完整原blob解析与五P0、0059。精确HEAD Actions复查 {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}。R2快路径未准入，R8大ledger发布及R9全库查重保留OPEN。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0。

**南印度命例文本年代，不等于方盘年代。** [Gansten 2003 博士论文隆德大学正式条目](https://portal.research.lu.se/en/publications/patterns-of-destiny-hindu-n%C4%81%E1%B8%8D%C4%AB-astrology/) l15–39，221页、ISBN 91-22-02031-4，摘要称 Gurunāḍi、Aṃśanāḍi、Dhruvanāḍi 三部可据天文信息约定至18–19世纪，属德拉维达语区域 devakerala 传统，每黄道星座150细分的命例解释机制为其研究对象，不是紫微星曜或地支局数同一机制。实际目验[2011作者公开稿](https://www.martingansten.com/pdf/NadiDivinationAndIndianAstrology2011.pdf) PDF index1（印页2）：作者将其命例区间扩为17世纪晚期至19世纪中期，判断可能源于Kerala及附近，三书作者与具体传承仍不明，指出与Candrakalanāḍi等交文。脚注3明确使用从Grantha原本转为天城体的抄件，前两书在Mysore Oriental Research Institute，后一书在Chennai Government Oriental Manuscripts Library。保留2003与2011表述差异，同一学者同一研究系列不计独立历史票；天文可回推命例日期≠现存抄本日期≠方盘制作日期。未取得三书原页或具体馆藏号，不断言格形或古代起源。遵守作者私人非商业阅览条款，不上传论文影像。

**盘形可以随版本传播改变——可定年传本比较。** [Gansten 2020 Hāyanaratna 梵英校订本 LOC 2020023517](https://www.loc.gov/item/2020023517/) 及[Brill导言](https://brill.com/display/book/9789004433717/BP000001.pdf)印页57–63、l2590–2657、2681–2740、2778–2839；另一[同书网页分节](https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500875.html) l53–65。作者校勘14见证中的6份较完整者：B Berlin Chambers 182（1777-06-06，226叶）、N NGMPP B 345-02（1771-04-18，242叶、1972微缩）、G Koba 19–187（1833–34，219叶）、K Kashi石印（1867–68）、T Varanasi石印（1886）、M Mumbai排印（1894，1905后印非新增独立原作）。B/G用北式，N预留图空未绘，K/T/M三处东式图位一致；未校勘的Bodleian Chandra Shum Shere d.801混合东/北式，Wellcome Indic γ566甚至并列两式，均未定年。这是同一作品图式分支与混用的文献校勘报告，不是本项目直接目验上述抄本。Brill两个PDF入口截图均403，网页文本可复核；未见原图，不能把1771空白图位当作实际命图。作者的传本分组与祖本关系为暂定，三处相同图位不能自动证明K直接传M。该例显示图式自身可能沿传播链改造；用于天问的比较方法应逐层检验图形、坐标、入参、机制和文本亲缘，而非盘式视觉相似即立谱系。没有证据表明这一Tājika版本系通向紫微。

**跨语传播的具体控制样本，复用此前Tājika候选而非重复入库。** 实际目验[Gansten 2018 HSSA原刊](https://hssa-journal.org/index.php/hssa/article/download/34/91/401) PDF index2–3（印页162–163），补足前次仅机构摘要的证据；印页164 Table1网页文本l132–180列合0、对180、三分120、四分90、六分60度与阿拉伯语—梵语音译对应（该表未截图）。作者指出早期印度希腊化来源层与后期阿拉伯语传入层不同，追Sahl ibn Bishr九世纪两部作品、十三世纪Samarasiṃha梵语节译及Balabhadra 1649汇编，Tājikaśāstra已佚主要靠引文，Karmaprakāśa另存。十二宫均分下，120度对应差4格、180度差6格；紫微本宫/三合/对宫相对差0/4/8/6可作集合比较，但Tājika还有差2/10、3/9，且以黄道经度、行星及角距为对象，不是紫微安星/四化；相同间距不能建立直传。另[Gansten 2014 HSSA](https://journals.library.ualberta.ca/hssa/index.php/hssa/article/download/5/5/9) l42–64、441与[大学记录](https://portal.research.lu.se/en/publications/the-sanskrit-and-arabic-sources-of-the-pra%C5%9Bnatantra-attributed-to/)显示Praśnatantra传统归名Nīlakaṇṭha而作者归属有争议、混入本土与阿拉伯术法，PDF截图受限；[Gansten 2019 论文机构记录](https://portal.research.lu.se/en/publications/samarasi%E1%B9%83ha-and-the-early-transmission-of-t%C4%81jika-astrology/)补列Karmaprakāśa别名，仍仅摘要。三篇同一研究者的相关论证不得冒充独立见证。需继续原文节译逐段核查及中亚/中国时间方向。

**公开原图入口进展。** [1885 Iyer Wellcome阅读器](https://wellcomecollection.org/works/afmgm695/items) l28–38真实链接[封面图](https://iiif.wellcomecollection.org/image/b2488442x_0001.jp2/full/800,/0/default.jpg)已实际返回，贴签(2)AJA.23可见，绑定馆藏afmgm695/b2488442x，不新增独立物件。manifest与试探0020/0022号单图不可访问，目标印页6未定位，不把试探号当作实际页号。另[BL Kerala项目目录](https://searcharchives.bl.uk/?f%5Bcollection_area_ssi%5D%5B%5D=Endangered+Archives+Programme&f%5Bproject_collections_ssim%5D%5B%5D=Manuscripts+Belonging+to+16th+to+20th+Century+of+Central+Kerala&f%5Brelated_subjects_ssim%5D%5B%5D=Astrology&per_page=50&sort=title_for_sort_si+asc%2C+scope_and_content_for_sort_si+asc%2C+reference_for_sort_si+asc)列EAP1320/1/2十七世纪占星数学127有字叶3空叶、/1/17十六世纪244页占星混合束、/1/10与/1/45及/2/22十六世纪混合束；仅目录候选，不证其内含方盘或精确年代。Cleveland [1933.500.1](https://www.clevelandart.org/art/1933.500.1)馆方1500s西印度占星文本页，仅目录及描述无目标盘式；与另一[1933.503](https://www.clevelandart.org/art/1933.503)约1700s条目不混同。未获取上述实际图像，不新增原页统计。

查重：root647与15FF-R/R6/R7三片完整读取，对Gansten/Hāyanaratna/Hayanaratna/Chambers 182/B 345-02/Gurunāḍi/Gurunadi/Dhruvanadi/NadiDivinationAndIndianAstrology2011/Samarasiṃha/Samarasimha/Sahl ibn Bishr/EAP1320/1/2/EAP1320/1/17/EAP1320/1/45/EAP1320/2/22/1933.500.1/afmgm695/b2488442x均未命中；原检查点已包含Gansten 2018/2020及Iyer候选，应复用而非再次登记。其余276片未全查，不作全库无重复断言。R9补上述及Patterns of Destiny/91-22-02031-4/Aṃśanāḍi/Devakerala/Candrakalanāḍi/Koba Gyan Tirth 19–187/Chandra Shum Shere d.801/Indic γ566/Karmaprakāśa/Praśnatantra/10.1163/25425552-12340005/EAP1320/1/10/1933.503。NEXT：公开原图优先，追1885印页6及EAP1294/2/33、Kerala早期命图；按已明确图式异本定位B/G/K/T/M目标图和更早Tājika抄本，按语词、原例及时间方向对勘，不将印度后期文献倒推为唐宋中国祖源。韩国庚组及方书原页、R8发布、R9全库查重、五P0及0059/0013保持未决；transmission_impact=NONE，正式计数不变，core CLOSED，不终验。


### 13j. Wellcome Hindi 319 十二人事宫具名原图与十七世纪命书馆目（2026-11-27）

同对话基线HEAD `bde2d5ee9ae0e428c851a254ce900528bf464c5d`、tree `ab4466f4f215c86d68754f829881f45d1aa3dfd1`，最近3提交，上一轮仅改现有检查点；复用13h六权威原blob完整解析与五P0/0059复核，精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}。R2快路径未准入，正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，R8大ledger发布及R9全库查重未解除。

**具名编号的十二人事宫原页。** Wellcome第一方 [hqaj4es7](https://wellcomecollection.org/works/hqaj4es7) l0–24，题Hindi Manuscript 240, folio 6a，未识别具体作者的Jatikalankara，janma kundali出生图；[Commons馆藏绑定](https://commons.wikimedia.org/wiki/File:Hindi_Manuscript_240,_folio_6a_Wellcome_L0024474.jpg) l101–131，Or Hindi MS 240（架号Hindi 319）、照片L0024474、1506×1224 JPEG、CC BY 4.0。实际目验[Wellcome全尺寸入口](https://iiif.wellcomecollection.org/image/L0024474/full/full/0/default.jpg)（工具渲染1000×813）与Commons所发960px替身；同一照片不计两份实物。页面右上6，题行可辨 जन्मकुंडली 相关字样，横长矩形四角斜线与内菱形相交，十二编号人事分区非紫微四乘四外环。依图内天城体编号1–12人工读（保留正字化与原字差异、非OCR、非完整梵文校勘）：1 तन(tanu,身/体)、2 धन(dhana,财)、3 भ्रात?（兄弟候选，字形待核）、4 बंधु(bandhu,亲族)、5 पुत्र(putra,子)、6 शत्रु(śatru,敌)、7 कलित्र?（kalatra/配偶候选，元音待核）、8 मृत्यु(mṛtyu,死)、9 धर्म(dharma,法/义)、10 कर्म(karma,行为/事业)、11 आयु?（图字近似此形，可能आय一类收入义或寿命义，**未裁决**，不得按常见十一宫名称补字）、12 व्यय(vyaya,支出)。该图的1在上中央、4左中、7下中央、10右中，编号方向与本图几何绑定，不默认固定黄道星座坐标。它是十二宫功能图，不一定是具体个人命盘；未见星位和生辰，不做安星复算。与12y所核Bṛhat Jātaka I.15传文的财/兄弟/亲族/子/敌/配偶/死亡/事业/支出位置接近，其中第三、第七、第十一字形未定；第九dharma与传文“吉祥”也不直接强归同义。对比T1308、P4071复原及《紫微斗數全書》：财在2而紫微5，兄弟3而紫微2，子5而紫微4，配偶7而紫微3，事业10而紫微9；敌6与奴仆、死亡8与疾厄不自动归一。由原页支持的是另一种有编号的人事宫图式存在，不支持紫微直接抄录或同一安星机制。作品、抄本、拍摄日期未核；2014 Commons上传不是抄本年份。保留未知年代与来源地域，不能当南印度早期方盘。

**同本异类图形控制。** [folio4a目录](https://commons.wikimedia.org/wiki/File:Hindi_Manuscript_240,_folio_4a_Wellcome_L0024473.jpg) l101–131与[馆方gdxnay6n](https://wellcomecollection.org/works/gdxnay6n)同架号Hindi 319、L0024473；实际点击Commons发出的960×754图，见右上4、左侧斜交不规则编号图、右侧咒文，馆目亦为diagram and mantra；并非6a十二宫图，不作命盘计数。其余[Commons Hindi manuscript分类](https://commons.wikimedia.org/wiki/Category:Hindi_manuscript,_Wellcome_Collection)列同本2a L0024472、37a L0024475、37b L0024476，试开2a/37a文件页失败；仍可为后续抄本上下文入口。不能把同物件的符图、数表、命图混为一种术式，亦不得按不同摄影页增加独立本计数。

**较早实物目录候选与区域对照。** [BL Add MS 18717](https://searcharchives.bl.uk/catalog/032-002095310)为17世纪梵文纸卷命书，1600–1699、1件、King捐赠，目录无在线数字内容，不能确认图形或原产地，不启动有账号/付费请求。[NLS Adv.MS.81.1.6](https://manuscripts.nls.uk/repositories/2/resources/16326)为生于1788年者的梵文纸卷命书，抄本目录为after1788，天城体、间隔成对黄道符号与图形、William Erskine旧藏、1925入国家图书馆；未见原图，不能将出生日期作卷制作日。[Smithsonian 2020卷轴研究](https://asia-archive.si.edu/astrologys-reveal-fragments-of-a-scroll/)以NLS卷与Freer F1968.1a等18世纪Rajasthan绘画作比较，讨论原卷碎片推定，非直接同一卷证明；不把西印度绘画当南印度盘。[BL EAP208/2集合目录](https://searcharchives.bl.uk/?f%5Bcollection_area_ssi%5D%5B%5D=Endangered+Archives+Programme&f%5Blanguage_ssim%5D%5B%5D=Sanskrit&f%5Blevel_ssi%5D%5B%5D=%5B32%5D+Fonds&page=1&per_page=100&sort=relevance)记Kerala Saraswathi Andharjanam Jyothishanilayam Silpamandiram藏17世纪20贝叶本、4764 TIFF，马拉雅拉姆及梵文、家族占星教习；集合日期不能替代单件日期，未逐子项定位命图。新增[IFP数学实践档案占星集合](https://echoes.ifpindia.org/s/shmp_landing/hierarchy/17)58条馆目，三件东北印度对照：[Rashi Chakra ASS_KKHLGU_ASTR_MANU_004](https://echoes.ifpindia.org/s/shmp_landing/document/ASS_KKHLGU_ASTR_MANU_004) l133–188，Gauhati University 1720号、未定年纸本；[Jyotisha ASS_KAS_ASTR_MANU_004](https://echoes.ifpindia.org/s/shmp_landing/document/ASS_KAS_ASTR_MANU_004) l133–194，Assam Research Society KAS-170(E)、目录1879、4件/6号字段照录、不推定图数；[Janma Patrika ASS_ASM_ASTR_MANU_001](https://echoes.ifpindia.org/s/shmp_landing/document/ASS_ASM_ASTR_MANU_001) l133–196，Assam State Museum ASM 6761、Śaka1833(1911)、树皮卷9×98cm。三件目录均未实见目标图，Deep Zoom链接未返回有效图像；不升级证据等级，CC BY-SA-NC不上传。另[Kerala Digital Archive 1961书PDF](https://artifacts.keraladigitalarchive.org/public/1961-thudikkunna-thalukal/1961-thudikkunna-thalukal.pdf) l201–229机器提取显示24/2/1087及矩形外环命图，截图因22,303,670字节超限失败；不将机器图说当实见、不自动换算历法或认定日期为图绘制日。 

查重：完整解析root647及15FF-R/R6/R7三片11条，对hqaj4es7/L0024474/Hindi MS 240/Hindi 319/Add MS 18717/032-002095310/Adv.MS.81.1.6/EAP208/2/ASS_KKHLGU_ASTR_MANU_004/ASS_ASM_ASTR_MANU_001/ASS_KAS_ASTR_MANU_004/1933.500.2/1961-thudikkunna-thalukal均无命中；原检查点亦无这些字面词。其余276片未查，不判正式新源。R9补上述及L0024472/L0024473/L0024475/L0024476/gdxnay6n/Janma Patrikā/KAS-170(E)/ASM 6761/F1968.1a/Janma Kundali/Jatikalankara/Jātikalaṅkāra。NEXT：优先明确Hindi 319目录年代及完整原文，复核3/7/11字；继续EAP208/2子项、EAP1294/2/33、EAP1320/1/38与1885印页6南印度原图，以及中国/中亚中介与韩国方书庚组。保留0059、0006、0013、五P0及R8/R9，transmission_impact=NONE；正式统计不变，core CLOSED，不终验。


### 13k. 中古波斯《Bundahišn》TD2 方图影印及十二位术语、东传证据对照（2026-11-27）

同对话基线HEAD `6f138b128d1837a8ef0172795aefceb8632397e2`、tree `3170e7273e57b3dbea7520206a575d1c037f5e97`，最近3提交及13j回读确认；仅原检查点变化，复用13h六权威原blob核阅及五P0/0059，不声称R2快路径成功。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}。R8大ledger发布/R9全库查重保留OPEN；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**中古波斯十二位校勘原刊实见。** [Cambridge正式书目](https://www.cambridge.org/core/journals/bulletin-of-the-school-of-oriental-and-african-studies/article/abs/zoroastrian-astrology-in-the-bundahisn/DD6D6FD71B35FEE961C1D82BBB364740) D. N. MacKenzie 1964, BSOAS 27(3):511–529, DOI 10.1017/S0041977X0011835X；2009上线非发表年。[公开原刊替身](https://heritageinstitute.com/zoroastrianism/pdf/astrology.pdf) 实际截图index3/14/15/16/17（印页514/525–528）。印页526 Appendix B逐列校勘十二位，本文用中文归纳以免把现代英文译名当中古原字：1生命、2钱袋/财富、3兄弟、4住处候选兼亲族财产义（存疑）、5后代、6病患（存疑）、7婚姻、8死亡、9旅行者、10天中位置/荣誉活动、11幸运者、12不幸者。原刊明确第四、第六读法仍有疑问。第九与旅行相关尤具区分力；第十原名并非汉语官禄直译。[Iranica ZĀYČA](https://www.iranicaonline.org/articles/zayca/) l30–55指出该世界命图仅见Iranian长本Bd.5§2，系宗教创世图而非真实个人生辰；原图无宫名或度数，本文描述的是校勘文字所载宫义，不误称从抄本图直接逐宫读出。作者指出0°整座宫与从巨蟹19°起每30°宫的两个解释不兼容，原刊525–528亦保留15°/19°等疑点；不强选。伊朗龙首尾对应交点不自动等同中国计都（月孛/交点等不同见证仍保持独立）。

**取得可定年实物的局部方图影印，而非现代重绘。** [Michio Yano 2016公开论文](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_2016_page457-474.pdf) 实见PDF index2/12（印页459 Fig.3、469 Fig.5）。Fig.3作者注明截自Anklesaria 1908影印TD2印页51，图为手写方形3×3格、四角各斜分成两区、中央另有字，外围12分区；图外围及旁侧可见巴列维字，未独立逐字释读。不同于紫微4×4外围12矩形格。[MacKenzie 1989 Iranica BUNDAHIŠN](https://www.iranicaonline.org/articles/bundahisn-primal-creation/) l37–44列长本TD1约1530（亦有1550或更迟可能）、DH1597、TD2 Yazd 1626，并说明日期依有争议的纪元换算；1908影印据TD2较完整而未必较可靠。[1908版馆目](https://www.nli.org.il/en/books/NNL_ALEPH990017520280205171/NLI)及[Open Library OL52448023M](https://openlibrary.org/works/OL38543211W/The_B%C3%BBndahishn)为版本绑定候选。故实见证据为1626目录推定抄本经1908影印再经2016论文局部复制的图像，不是原藏全叶直接读取，更不是9世纪现存物。1964 p514 Fig.1明确为加注翻译/重绘，不能和2016 Fig.3计作两古图。p527报告TD2/DH图漏金星、水星位置有异、龙头尾不明等图文冲突；Yano 459–461认为此图可能受印度形制影响，同时引Raffaelli认为上方东方的图式可能源自萨珊制图；保留相反解释，不据图形裁定传播方向。目标：取得1908全页51与TD1/DH原影印、Raffaelli 1999三本对校，核对原图、正文、重绘区别。Yano Fig.5实见天永命图同心圆12扇区（论文复制图；1113是出生年而非当然绘图年），与TD2方形不同，表明同样十二人事领域可用不同图形表示；不是独立抄本身份核验，亦不改既有15CW/12y研究证据。

**中日术语对照与传播范围。** 复用R6已登记Kotyk [Iranian Elements in Buddhist Astrology原刊](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf) l315–345，实际截图index14印页39，表2印页44截图两次超时，仅文本提取。作者提出《七曜攘災決》编于806–865之间，806历表起点、865宗叡携至日本并非现存抄本年代；759《宿曜经》卷二虽有粟特行星称名而无该十二人事位系统，不能由译名判整部术法。表2明确中古波斯/印度/汉语对照，与前12y、13j传文对照相互校验：第4波斯住处（疑读）/印度亲族/汉田宅；第6波斯病患（疑读）/印度敌人/汉僮仆；第8波斯与印度死亡/汉病厄；第9波斯旅行/印度dharma/汉迁移；第10波斯天中/印度行为事业/汉官禄；第11波斯幸运/印度收益/汉福德；第12波斯不幸/印度支出/汉困穷祸害。因此“伊朗词义比印度对应更近”只对若干有区分力项构成现代语言史假说支持，并非全部12位同义、亦非一条已证直接抄传边；同时保留印度与中亚双向交流、汉译语义重组、不同传本的可能。Yano 2016 l314–329也称该书为印度、中亚、中国知识混合，文献依赖Ito 1980，不计独立原始证据。Yano对作者金俱吒沿传统归名，Kotyk p39提出虚构人物可能性，不能据任一现代解释封死。Yano p472另论1383《明译天文书》三合/二弦/六合/冲及旧译词复用，为后续可查汉语桥梁，不推定与紫微三合四正同一算法。原书/译者原文、具体伊朗中介佚本仍待追。

**查重与限制。** 完整解析root647与15FF-R/R6/R7三片11条，Bundahišn/Bundahishn/Bundahisn/Bûndahishn/S0041977X0011835X/2754DfNUyFU/Yano_2016_page457-474/990017520280205171/OL52448023M/zayca/Raffaelli/Zoroastrian Astrology/Iranian Elements in Buddhist Astrology仅R6命中2754DfNUyFU，已有来源复用。其余276片未全查，不声称新正式来源。R9补上述及502635696/TD1/TD2/Tahmuras Dinshaji Anklesaria/Anklesaria/伊藤義教/ペルシア文化渡来考/ZĀYČA/Thema Mundi/gyānān/kīsagān/kārdāgān/waštagān/明譯天文書/明译天文书。NEXT：优先获取TD2印页51全图及TD1/DH三本目标影印、Raffaelli原文、伊藤1980 pp187–190/224、宗叡原目录和明译天文书具体文本；继续南印度早期方盘、韩国庚组及明刻紫微原叶。R8/R9、0059/0006/0013、五P0均保留，transmission_impact=NONE（尚待正式准入），正式计数不变，不终验。


### 13l. 波斯三传本命图的转写对校、纪元差20年与抄本亲缘反证（2026-11-27）

同对话基线HEAD `85622f4480e361a138145c9196f6a91c66dac415`、tree `f5e2ab58ef2ad31974e0720f9343e87933bf49d6`，最近3提交与13k回读确认；仅现有检查点变动，复用13h六权威原blob完整核阅与五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，R2快路径未准入。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，R8大ledger发布及R9全库查重未解除。

**取得1908全本候选的第一方书目与实际数字地址。** [印度IGNCA公开PDF](https://ignca.gov.in/Asi_data/11995.pdf) 搜索提取题名页明确TD manuscript No.2、1908 Bombay British India Press，配套[ASI数字书目](https://ignca.gov.in/PDF_data/ASI_Library_digitized_books.pdf) 编号11995；实际打开PDF因15,283,671字节超限，container.download同地址失败，未获得全页51、页数及hash，绝不把13k的局部影印写成此次全页实见。[CiNii BA6241064X](https://ci.nii.ac.jp/ncid/BA6241064X)、[以色列国图990017520280205171](https://www.nli.org.il/en/books/NNL_ALEPH990017520280205171/NLI) 绑定同一1908影印版，后者公共领域说明不等于本轮有可取影像；另明确定位[TD1 1970影印 BA60680574](https://ci.nii.ac.jp/ncid/BA60680574)和[DH 1970影印 BA6187833X](https://ci.nii.ac.jp/ncid/BA6187833X)。未获取后二者目标原叶，不把三个目录算作三个新增古图。Raffaelli 1999原刊确切[JSTOR 29757432](https://www.jstor.org/stable/29757432)（East and West 49:285–291），原页仅返回一行，未读全文；[多伦多大学作者书目](https://www.utm.utoronto.ca/historical-studies/people/enrico-raffaelli) l60、81分列1999原刊和2001专著，不采用Giordano参考文献所写2000当成另一独立论文。

**三图机械比较取得可重放的二手转写。** [Giordano公开PDF](https://monographs.4science.ge/index.php/ss/catalog/download/25/27/113?inline=1) 实际截图index0/15/20/27（印页1/16/21/28）。p16标TAV.I TD1、II TD2、III DH，明确来自Raffaelli 2001 pp72–74的转写而非手写抄本照片；[Raffaelli 2001公开网页提取](https://www.academia.edu/35474621/Oroscopo_del_mondo_pdf) l477–497、印页96–99正文可核，PDF原页未取得。三图同为3×3四角斜分12外区，巨蟹/木星在顶中央；正文明确水星在双鱼，图TD1双鱼、DH水瓶（旁有处女座字样）、TD2处女；截图p16直接可核三者转写标签tyl及m'hyk/dwl/hwšk相对位置。TD2与DH图缺金星名，TD1亦不能靠此现代图认定所有古字，Raffaelli认为前二图有抄误。中心TD2/DH转写水/地，TD1空；三图皆无宫界角度和行星度数。节点名/位置图文异：TD1分区有头尾省略字样，TD2/DH仅单名；网页提取l488称其在第九区Dol，但p16转写单名近m'hyk所在三角区、dwl在相邻三角，疑为网页提取、原版用语或读图差，未核原文版面及古图，不强裁节点座位。对照[作者Iranica ZĀYČA](https://www.iranicaonline.org/articles/zayca/) l33–46的正文解释：巨蟹19°上升与整座宫两种分宫候选不等价，日月节点亦有印度因素；该作者网页与专著同研究线，非独立原始票。只有TD1转写的水星位与正文一致，亦不因此宣布TD1所有字段最佳。该例明确同一盘式并不能保证安星数值相同；对天问仅为历史比较，不重开排盘。

**抄本独立性和年代修订，保留相反解释。** 13k及前轮口头NEXT中“三个独立抄本”应改为“三个有名传本，谱系独立性待证”，不删除旧表述。Giordano p21图实见Belardi方案：TD1/K20同一支祖本，DH/TD2可能共享另一支及多个未知抄传环节；p28文字明确与Cereti“TD2据DH、部分TD1修订”的说法不同。Giordano不是1977原刊，仍须查Belardi/Cereti各自文本；禁止3票独立投票。p21年代列表DH1577、TD2 1606，与本书p18/28所用1597/1626及[MacKenzie Iranica](https://www.iranicaonline.org/articles/bundahisn-primal-creation/) l41–45,49–52相差20年。后者明确通常Yazdegerd纪元631与另一从651年起的纪元假设，恰解释两套绝对年差的可能原因；不把Giordano内部两套年份当确证冲突已结。TD1约1530、亦可能1550或更迟，缺自署跋；1908[导言转录](https://www.avesta.org/pahlavi/grb.htm) l230–235、237–263、294–316载DH抄手Marzpan、祖本Erdashir及Spendyat，TD2卷后跋所列TD1/DH传承指向Vajiriha等另一部分，Bundahišn自身跋未注明所据本。该1908导言再现于1956版，电子转录非跋原图。谨记抄手家族关系不等于每篇文本亲缘；K43两叶仅长本末章残文，不自动推定保存目标命图。作品初次编纂时间也不可精确定年，Iranica l49区分晚萨珊核心假说与后续编修；保留约9世纪编纂层候选而不以此断定图式起年。

**跨语传播继续分层。** [Pingree Iranica HOROSCOPE](https://www.iranicaonline.org/articles/horoscope/) l32–40区分后世阿拉伯译本保存的中古波斯Dorotheus译本插入命例（日期281及381，文本经约800年阿译传存）与可定年图像实物；不能把命例时间当图样制作时间。此条曾在原检查点提及，复用；与Raffaelli世界命图的宗教理想配置不同，不作真实天象或紫微规则同一性裁决。两套图式、图文差异及抄本亲缘提供可检验历史方法，仍无波斯到紫微直接谱系新证据。

查重：完整解析root647与15FF-R/R6/R7三片11条，29757432/Oroscopo del mondo/Giordano/Stemma Codicum/11995.pdf/BA6241064X/BA6187833X/BA60680574/OL44962425W/S0041977X0011835X/Bundahišn/Bundahishn/iranicaonline.org/articles/horoscope/35474621/monographs.4science.ge/index.php/ss/catalog/book/25均未命中；检查点已有Bundahišn、MacKenzie DOI及Pingree网页，沿用。其余276片未全查，不作正式新源认定。R9补上述及BA6241064X/ASI_Library_digitized_books/11995/Alessio Giordano/Belardi 1977/Studi mithraici e mazdei/Cereti 2001/Vičīrīhā/Vajiriha/TD2 fo.122r/TD2 fo.354r/TD1 1970/DH 1970。NEXT：本组三传本直接全叶受阻，先保留未决并转向可访问的早期汉语/日本实物技术桥梁（明译天文书的具体规则、唐宋中介术语），继续印度原图及韩国庚组的公开入口；不循环访问已失败的PDF，不支付、不注册。R8/R9、0059/0006/0013及五P0保持OPEN；transmission_impact=NONE（未正式准入），计数和core不变，不终验。


### 13m. 洪武《明譯天文書》阿汉对勘：五度归宫、福德箭与三合关系（2026-11-27）

同对话基线HEAD `40a3f2f53836b4d7e2574a2442f07eb694a3bf1b`、tree `8cbec09c3f8b42086826089b265b8aedd05b6166`，最近3提交、上一检查点回读确认，仅原MD更新；复用13h六权威原blob核阅、五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，R2快路径未准入。R8大ledger发布、R9全库查重未解除；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**有明确历史译事的技术中介。** [Yano 1997 Kūšyār Ibn Labbān’s Introduction to Astrology](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_1997.pdf) 东京外国语大学ILCAA，Studia Culturae Islamicae 62，阿拉伯文校订/英文对译，Appendix 1 pp263–296汉文；l8632–8658说明汉文底本为台湾商务四部丛刊三编影印与北京天华馆《天文宝书》乙亥刊，后者具体绝对年未据此裁定；以台湾本为主，北京本异文注B。阿拉伯校本的B是阿文见证代号，不与附录汉本B混同。附录序及[CADAL02094435识典序](https://www.shidianguji.com/book/CADAL02094435/chapter/1laxx6djkag4o)说明洪武十五年秋九月下令、次年二月译毕，即1382–1383，西域官员口授、李翀吴伯宗等编译；序中文字在机器提取有误，姓名应再核原叶。Yano 2016 [p472原刊截图index15](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_2016_page457-474.pdf)直接目验，指两部1383年译书的功能不同：《回回历》为数理天文，《明译天文书》为占星论著；提及佛教汉译术语复用。[郑诚等2021出版说明](https://files.sciengine.com/pdfs/2096-4226/BC1AFF70BADD4DEB9D0D7B796C15810F.pdf) 提取文本另称据十四世纪末敕刻本影印；[CiNii BN09117421](https://ci.nii.ac.jp/ncid/BN09117421)著录明内府本影印，[国学大师gj-852468lb](https://www.guoxuedashi.com/shumu/gj-852468lb.html)称NLC洪武十六年内府刻本，后二者目录/转载尚不能确定同一物件；[CTEXT下卷5798661](https://ctext.org/wiki.pl?chapter=5798661&if=gb)所录孙毓修跋为OCR待校。1997校本PDF截图index280因15,274,282字节上限失败，本轮阿汉文本均为可复核网页提取，未目验校本目标版面或明刊原叶；2016截图不可代替之。复用13k和前12系列所列《聿斯经》候选，明确1383译书并非唐代传播起点。

**十二宫功能与五度归宫的翻译立场差。** [识典卷一](https://www.shidianguji.com/book/CADAL02094435/chapter/1laxx6rrtmihb) l74–76与Yano 1997 Appendix1 p271 l8924–8949对读，汉卷一第21门对应阿文I.20（门次错一，非同号），初生东方出地平为命宫；二财、三兄弟近行、四父田宅、五男女、六疾病兼奴仆、七配偶婚姻、八死亡兼妻财、九远行才识、十官禄兼母、十一福禄友人、十二争竞牢狱大畜。阿文I.20英文pp59/61 l2755–2768,2822–2830的相应主题大体一致，但四兼祖父、六损害与奴仆、八遗产、九宗教等未必逐字对应；不是一对一宫名转换。与13k的《七曜攘災決》第六僮仆、第八疾病不同，这里第六同时含疾病奴仆、第八死亡；与紫微独立疾厄、交友及父母合宫不同。阿文I.20.14原文p60及英文p61（l2784,2830）对距下一宫界不足5度归下一宫、大于5度归前宫之说提出理论依据疑问，视为经验规则；汉文却以先贤体验强调该法，省去作者的质疑（校订者标[1.20.13–14*]）。同一规则翻译可能改变权威语气；不推断译者动机。形式重放距界4.99/5/5.01度分别为NEXT/BOUNDARY_UNRESOLVED/PREVIOUS，恰5度因汉文“以下/以上”可能重叠、阿文严格大小均不覆盖，保留未定，不引入紫微运行时。阿文及汉文原页尚待复核。

**福德之箭的两种例值实际计算。** 汉第22门l78–84、Yano附录p271 l8951–8958对应阿文I.21 pp62–63 l2835–2837,2890–2899。将白羊0°设为0，A为上升度、S日黄经、M月黄经，昼F=(A+M-S) mod360，夜F=(A+S-M) mod360。工具实际重放两组：汉文及阿文B异文（A10,S狮子20=140,M天秤15=195），昼65=双子5°、夜315=宝瓶15°，后者与汉文示例一致；阿文校本主例（A10,S人马15=255,M宝瓶10=310），昼65=双子5°符合主例，条件夜315=宝瓶15°。两组原始天体位置不同而相对角距同55°，不可从结果相同推断同一数值表或物件；F/J另有不同度数异文，不据本轮枚举裁定。此为纯机械等价测试非实际天象、预测效果或紫微福德宫计算；福德箭是黄道算点，绝非福德宫本身。识典卷一标题“箭”与Yano网页提取多作“前”，未见原版字形，保留字形问题，不擅判刻误。

**三合/六合同名不同运算。** 识典卷一第12门 l38–45明确黄道相冲180°、三合120°、二弦90°、六合60°及火土风水四组三合主星（昼夜不同）；第19门l58–68列相会、相冲、双向二弦、双向六合、双向三合，另有日月五星光度、相会过程、纬度与传光规则。实际工具按理想30°均分环计算八个有向角距0/60/90/120/180/240/270/300；紫微本宫与三方四正的几何对应集合0/120/180/240仅四项相交，多出的60/90/270/300不属于同一四宫集合。角距类比不等于紫微固定地支宫位作用，也不将八字地支六合等同60°。中国地支三合既有自身历史证据，不能从1383译名倒推出唯一外来源。Yano 2016 p472认为佛经技术词复用，严格限定为星命术角距语义，不误读成古汉语从未使用三合或六合。识典第14门另列七曜及罗计庙旺的具体黄道度数，第23门赋宫主星强度分数（Yano p272 l8984–8990），与紫微以星曜/宫支作庙旺判断并非同法；作为下一轮可证机械比较，不重开排盘。

查重：完整解析root647及15FF-R/R6/R7三片11条，对Yano_1997.pdf/CADAL02094435/明譯天文書/明译天文书/天文寶書/Kūšyār/Kushyar/BN09117421/BC1AFF70BADD4DEB9D0D7B796C15810F/3200859/5798661均未命中；原检查点已有明译天文书及Yano2016线索，继续复用，剩余276片未查，不认定新正式来源。R9补上述及1laxx6rrtmihb/1laxx6djkag4o/1mikebbxzmckk/1laxx6vo0asrm/Studia Culturae Islamicae 62/闊識牙耳/阔识牙耳/李翀/吴伯宗/海達兒/阿答兀丁/福德之箭/福德之前/洪武十六年內府刻本/gj-852468lb/7021k。NEXT：优先取得洪武明刊或涵芬楼影印具体目标叶、阿文I.11/I.14/I.20/I.21校本版面与阿文见证目录；随后对比七曜庙旺/三合主星及第三卷年运和紫微星曜、限法，保留南印度方盘、唐宋早期中介、波斯原叶、韩国庚组及明刊紫微原叶。R8/R9、0059/0006/0013、五P0保持未决，transmission_impact=NONE（待正式准入），计数与core不变，不终验。


### 13n. 《明譯天文書》庙旺量化、罗计旺度异文与三类行限重放（2026-11-27）

同对话基线HEAD `78d8ad28c4ff1e1f81e13ed15dc57802462aedb2`、tree `647c6449a176d62b3465c11856654240b100c678`，最近3提交与13m回读确认，仅原检查点更新；复用13h六权威原blob核阅与五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，R2快路径未准入。R8大ledger发布/R9全库查重未解除；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**庙旺不是同名即可归一的规则。** [识典卷一第13–16门](https://www.shidianguji.com/zh/book/CADAL02094435/chapter/1laxx6rrtmihb) l41–51与[Yano 1997校本](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_1997.pdf) p35公开搜索提取（I.13–14）对勘，九项旺位依日/月/土/木/火/金/水/龙首/龙尾：白羊19、金牛3、天称21、巨蟹15、磨羯28、双鱼27、双女15、阴阳3、人马3（汉）；阿文主校本英译末项人马2，校勘脚注BFJ见证为人马3，余八组一致（工具数组比较8/9）；汉计都对应本段龙首，罗睺对应龙尾，不据此把古今所有同名星曜都归为同一交点。此为译文对应范围内的版本读法差，并非证明汉译底本就是BFJ某一实物。汉太阳19–25、太阴3–23、木15–26、火28–30、金双鱼27至白羊12、水15–21等旺度范围；阿文p35称整座为旺宫、特定度段才有力，脚注4引I.18.1星体光度定义并说明汉译给出详细例值。金星跨座范围与“整座”及度段关系仍需I.18原文，不能默认整段对称或自动外推土星/罗计范围。文本自身区分本宫、庙旺、相对弱位、三合主、度主；紫微十四主星庙旺表以星曜及宫支为输入，不等同真实黄道度数和行星守护。此处无紫微规则胜选、无排盘改动。

**三合主星与量化气力重放。** 汉卷一l45–47依火/土/风/水四组各三座，昼主顺序分别日木、金月、土水、火金；夜反置，各组日夜辅助分别土、火、木、月。此与此前Tājika/波斯相关三方研究作独立技术对象，不把火土风水等同中国五行或三合化局。汉第23门与[Yano I.21–22 p67、I.22 p69英文校勘提取](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_1997.pdf) 对应：本宫主4、庙旺主3、第一三合主2、第二三合主1、度主1；同分优先宫主；另有倍分规则及实际行星落宫对主权的影响。昼白羊10度原例：火4、日3+2=5、木1、金1，日优先、火辅助，工具实际求和吻合汉/阿英两版本；汉“术星”按组及对应英文Jupiter理解为木星候选（原字待校）。单独假设火星自身落白羊且仅按该项4×2=8，与汉明示算例相符，但不能把所有条件合并倍加的顺序未经核定即写成通用规则，也不据此建立紫微星曜统一数值评分。阿文原页未取得；13m PDF大小阻塞保留。 

**三种个人推运算法与一次内部疑点。** [识典第三类第19–20门](https://www.shidianguji.com/book/CADAL02094435/chapter/1lw9pe8le2g4b) l110–131：A周年太阳回到出生黄经的时刻，以当时东方出地平位置另立流年命宫（需实际天体、时地，不是简单地支移宫）；B从出生安命宫按命财兄弟等功能序每年一宫，一岁从命，另称生日后交限；C从黄道对应赤道度数计算距离，每度折一年。B以白羊为0、巨蟹为3，原例十一岁=(3+10) mod12=1金牛，保持10度，与原文一致。按每度12又1/6日，30度=365日，6度=73日，与原例从金牛10度至16度用时73日相符；这仅核算术，不能当作现代真实回归年365.2422日或完整生日交限。尤其原例10–16度称金星，卷一第16门金牛9–14度水、15–22度木；可能指本宫主而非细分度主，或存在不同规则/传抄，须核阿文对应段及原图，不能静默修正为水木，也不称已确认整套小限。巨蟹18–19度水、20度木例与卷一度主相合，属另一局部控制。第19门七曜主年龄阶段依月、水、金、日、火、木、土，前六段标示4/10/8/19/15/12年，合68，69岁起土；4岁交界的“至/以后”及虚实岁仍未裁定。这是七曜分龄，不是紫微五行局起大限；只记录历史文本，不评估断事或寿命预测。

**本土后续见证与反证。** [《星学大成》起小限](https://www.shidianguji.com/book/SK1609/chapter/1m1qpu3vtgt2r) 文本明确从生年支在命宫起、按流年支逆数、生日后换宫，并有月限从小限宫逆转的变体，不能仅凭“一年一宫”和“生日后”就证明直接抄《明譯天文書》。[《春树斋丛说》](https://www.shidianguji.com/zh/book/CADAL02031739/chapter/1mduqehfmpmhw) 将西法黄道年移宫与该书小限联系，并区分卷二太阳春分时刻所起世运年命与个人命盘；这是后世解释而非1383原始谱系证据，作品/版本日期尚待核。[识典卷二第1门](https://www.shidianguji.com/zh/book/CADAL02094435/chapter/1laxx6vo0asrm) 确认世运定宫一年、二体半岁、转宫季度的三类方案，独立于个人周年回归，不移入紫微/八字岁运。上述均为网页文本，未获取古籍原叶。 

**恢复与查重边界。** 本轮复用13m已经在同对话核过的root647及15FF-R/R6/R7三片相关源（明译天文书、Yano_1997及CADAL02094435），未新增物件；新涉及的后世书目尚未查全库，R9补1lw9pe8le2g4b/7555251473955143718/1m1qpu3vtgt2r/CADAL02031739/1mduqehfmpmhw/春樹齋叢説/春树斋丛说/流年並小限/七曜廟旺/各宮度主星強旺/人馬二度/人馬三度/Yano I.22/Yano III.19–20。上一轮累计全库未完成的276片继续保留，不宣称正式新源。NEXT：定位明刻及阿文校本I.14/I.18/I.22、III相关推运页与小限星图，对比唐宋星命术及明代七政运限的先后证据；继续早期南印度方盘、韩国庚组及紫微古本原叶。R8/R9及0059/0006/0013、五P0保持OPEN，transmission_impact=NONE（待准入），正式计数不变，不终验。


### 13o. 宋代竹罗书目上限、洞微飞限77槽重放与紫微小限非等价证明（2026-11-27）

同对话基线HEAD `26f595a32da41ea71fc7a54422b13bcb17ec718a`、tree `f60f277ca210295f22eaebb575008c02ab95b697`，最近3提交、13n回读确认，仅原检查点变动；复用13h六权威原blob核阅与五P0/0059；本轮另完整解析精确Matrix原blob 5919e1b6bbc3c4b150507c41a13ccc9e13d20f17，确认HPA-ZT-008既有1581捷览CH52小限支持与生产四组起点/男顺女逆一致。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，无R2快路径准入。R8大ledger发布、R9全库查重未解除，正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**宋代竹罗书名的限定早期证据。** [文渊阁四库全书0374册扫描第430幅的维基文库转录](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0374冊.djvu/430) l103–107明列《竹羅三限幽妙集》一卷，位于行年类24部34卷之末，旁有《氣元運本》《大小運行年要決》。[该文件索引](https://zh.wikisource.org/wiki/Index:文淵閣四庫全書_0374冊.djvu) l110–119明确为郑樵《通志（三）》；[福建地方志出版史](https://data.fjdsfzw.org.cn/upload/Annals/2011/出版志/epub/ops/42.htm) 载1161年成书。实际点击站方发出的3840px第430幅影像超时，转录未校对；另[《古今圖書集成》經籍典451卷](https://zh.wikisource.org/wiki/欽定古今圖書集成/理學彙編/經籍典/第451卷) 搜索提取亦作一卷，find未命中目标行，不把搜索结果当已核全页或另一独立宋代见证。Commons韩国《通志》CNTS-00047969266_15搜索提取为一卷，NLC892-411999021002-93523《古今图书集成》提取另作二卷，均未实际获得PDF页面或截图，不裁定真实卷数字形。书目证据支持1161作品层已著录竹罗三限相关书名的候选，并不证明书的全部规则存世、明代《星学大成》竹罗算法来自此具体书、李袁传说属实，或1161已有紫微斗数。后续核《通志》艺文略早本目标叶、卷次及《国史经籍志》《千顷堂书目》不同著录；不据后出书目直接定先秦唐宋术法。

**洞微飞限逐槽重放：此前仅有粗略周期，本轮完整核对前77个年龄位置。** [识典《星学大成》洞微飞限详说](https://www.shidianguji.com/book/SK1609/chapter/1m1qpug7zeejy) l7–28逐年表、[四库传文卷7](https://zh.wikisource.org/zh/星學大成_(四庫全書本)/卷07) 检索及[CTEXT 645726](https://ctext.org/wiki.pl?chapter=645726&if=en) 检索歌诀，实际CTEXT直接开403。取七政功能环=命财兄田子奴妻疾迁官福貌，索引0..11；六年周期为相对大限宫偏移[0,0,6,6,4d,-4d] mod12，d∈{+1,-1}。逐段转录原详说而非从公式反推目标：命15、貌10、福11、官15、迁8、疾7、妻11，共77个整数年龄位置。按每段两种三合先后分别重放，最优d依次+,+,-,+,-,-,+，各段命中15/15、10/10、11/11、15/15、8/8、7/7、11/11，合77/77。逆布/顺布是坐标约定，原歌要求阳阴宫三合顺序不同；本次从详说选择方向，尚未凭独立真实地支定位验证全盘阴阳起法，不能称独立验证每一方向。后五段详说标时长4.5/4/4.5/5/4，加前77共99年；基础大限表4.5/4.5/4.5/5/5共100.5年，相差1.5。半岁边界与整数年龄标签错位，可能涉及简表省略、抄传或规则；目前仅标DURATION_MISMATCH_UNRESOLVED，不将99岁、100岁标签或100.5基础时长静默统一。洞微飞限以大限宫为局部起点反复取本/对/三合宫，紫微小限逐岁一宫，四宫结构相似而时间运算不同。仅重放文本机械表，不检验断事或寿命。

**小限非等价的形式空间穷举。** 《星学大成》卷7小限从命宫一岁起、地支逆移、男女同向、生日交接；[《紫微斗數全書》卷二全览](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) l1239–1249与现有Matrix HPA-ZT-008所绑定1581捷览CH52小限为生年支三合组起辰戌未丑，男女异向。定义子=0，年支b，命宫m，年龄t=标称岁数减1；洞微D=(m-t) mod12，紫微Z=(s(b)+sexSign*t) mod12，s按b%4映射[10,7,4,1]，男+1女-1；暂按同一岁标比较，排除生日/虚岁边界差。实际枚举12年支×12命宫×2性别×12岁相位=3456格，同位置288、不同3168，男女各144同位；不能把8.333%当历史概率或预测准确率。形式上女命仅当m=s(b)两轨全同，否则始终不同；男命需2t≡m-s(b) mod12，差为奇数时无解、偶数时每12相位两次重合。证明逐岁移动形式相似但规则非等价，不能用七政小限代替紫微。未变更任何排盘算法，也不推翻历史同源可能。

**研究复用及不足。** [宋神秘2019原刊摘要](https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/bcb3335f94e0a0edc5f492f08e2c4a83) 与[参考网公开部分](https://m.fx361.com/news/2019/1111/15517744.html) l14–24同一论文，后者仅引言，全文需登录，不推进该获取路线；沿用12系列《星命溯源》编纂层问题，不由题署张果定唐。13c既已比较紫微竹罗术语/七政机制，不重复计算新增证据；[识典全书卷3](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) 与维基全览l1266–1268再次提供不同传文，古叶仍未目验。本轮新书目及新增页面未完成全库查重，R9补通志/通志藝文略/通志艺文略/竹羅三限幽妙集/竹罗三限幽妙集/0374冊.djvu/430/CNTS-00047969266_15/NLC892-411999021002-93523/1m1qpug7zeejy/洞微飛限詳說/洞微飞限详说/洞微飛限歌/星命溯源/15517744；不宣称新正式来源。NEXT：优先核宋代书目原页与独立早本、洞微后五段99/100.5差及紫微捷览CH57原图，后回到早期南印度方盘、韩国庚组及唐宋中介；保持0059/0006/0013、五P0及R8/R9未决，transmission_impact=NONE（待准入），正式统计不变，不终验。


### 13p. 《通志》竹羅／竹維三限双版本目标原页实见（2026-11-27）

同对话基线HEAD `55b3cb0466129cb9791633e8bc05c6cc7b5f417b`、tree `5e12bfbc501bc2580167196295262e62b180a37e`，最近3提交与13o回读确认；复用13h六权威原blob核阅与五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}。R2快路径未准入；R8大ledger发布/R9全库查重尚未解除；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**关键原页升级：两种书名字形真实可见，均一卷。** 13o仅据未校对四库转录，本轮实际打开[文渊阁四库全书0374册第430幅1280px图](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/62/%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0374%E5%86%8A.djvu/page430-1280px-%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0374%E5%86%8A.djvu.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=zh.wikisource.org)，工具渲染701×1000，图下374-425，上半右起首栏下部“竹羅三限幽妙”，次栏顶部“集一卷”，第三栏右行年二十四部三十四卷。人工字形目验，非OCR；3840px路线仍超时，不称native全页哈希已核。对应[维基页面固定版本13222786](https://zh.wikisource.org/w/index.php?title=Page:文淵閣四庫全書_0374冊.djvu/430&oldid=13222786) l105–107转录现有目标字得影像支持。另实际截图[商务印书馆万有文库《通志略》NLC511-023031404017784-22952 PDF](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC511-023031404017784-22952_%E9%80%9A%E5%BF%97%E7%95%A5%EF%BC%88%E4%BA%8C%E5%8D%81%EF%BC%89.pdf) index0、104、105。封面明确万有文库第一集一千种、王云五主编、郑樵著、商务印书馆发行，封面标（十二）而文件名（二十），内部版心通志略二十、艺文略第六；三者层级不同，不擅自改书名编号或断定封面错配。index104印103见人元百六限、三运大运歌；index105印104实见“道士梁嗣真洞微歌一卷”、“注洞微限一卷”，第五栏下段“竹維三限幽妙集一卷”，相邻气元运本、大小运行年要诀，结计行年二十四部三十四卷。字形維的糸旁和隹清楚可辨，与四库羅并非简繁关系。NLC本的实际刊年、底本、物件目录及文件SHA仍未取得；Commons文件说明页未打开，不将万有文库常见1933/1935日期直接赋给它。两路线各自的原页可核，但谱系独立性未知，商务本不可作为宋刊证据。

**跨转录确认与限制。** [识典SK0801《通志》卷68](https://www.shidianguji.com/zh/book/SK0801/chapter/1la1t22l7ak96) l244–252再次明确洞微经、洞微飞宫法属三命类，行年类有梁嗣真洞微歌、注洞微限、人元百六限和竹羅三限幽妙集一卷；该传文不另计独立古物件。[识典通志略NGJ892411999017503220419卷6](https://www.shidianguji.com/zh/book/NGJ892411999017503220419/chapter/1lmgezoie31gz) 搜索索引作竹維三限幽妙集一卷，正文find未命中，物件身份及页未核；NGJ89241199902322944243卷6仅检索到气元运本，未取得目标行。不能将识典搜索未命中当作版本缺文。13o的《古今图书集成》二卷机器提取尚未目验，保留一/二卷争议。结论限于已目验的两个后出版本：均一卷，标题异文羅/維，所在行年类及前后书名一致；这增强南宋目录作品层的早期术语线索，但不证明宋代原稿用字、两字原本同义、竹罗具体算法或紫微形成时间。行年与三命类别并列为宋目录的知识分类证据，不能直接推出子平和紫微二者当时独立成型。

**1581捷览现有证据复用及不足。** 完整读取root source条目EXT-ZIWEI-JIELAN-1581，既有12AO–12AR、12AQ已核书目子4051、万历九年金陵书坊王洛川刻本及公开影印阻塞；[上海图书馆Work b5gopekewcrxfgxz](https://data.library.sh.cn/gj/resource/work/b5gopekewcrxfgxz.html) 本次返回的是Work层，不冒称此次新增馆藏物件。Tianji既有转录入口本轮不可访问，不重做已失败付费预览；未取得CH57目标字，不声称捷览竹罗原页实见；Matrix实际解析未见CH57或竹羅字面行，不能据此断定全书不含竹罗。保持HPA-ZT-008和产品CLOSED。

查重：root647及15FF-R/R6/R7三片11条对NLC511-023031404017784-22952/竹維三限幽妙集/竹羅三限幽妙集/NGJ892411999017503220419/NGJ89241199902322944243/1la1t22l7ak96/0374冊.djvu/430/b5gopekewcrxfgxz无字面命中；既有Jielan及SHL登记按语义复用，不因URL未命中重复登记。剩余276片未全查，不宣布新正式源。R9补上述及竹维三限幽妙集/通志略二十/藝文略第六/人元百六限/梁嗣真洞微歌/注洞微限/洞微飛宫法/13222786/374-425/22952/通志卷六十八/SK0801/1lmgezoie31gz/1lq8cqcs5v50y。NEXT：寻明陈宗奎本或更早《通志》独立目标原页，核《古今图书集成》一/二卷及宋目录其他著录；优先查实际可访问的早期洞微正文、捷览CH57及南印度/韩国原图，避免阻塞路线循环。R8/R9、0059/0006/0013、五P0仍未决；transmission_impact=NONE（待正式准入），正式统计不变，不终验。


### 13q. 《洞微歌》无名氏原页、宋代秤星书目归属差与五星禄命并存（2026-11-28）

同对话基线HEAD `4c71ed18eb075a23b9e937f92022b9d4a713155a`、tree `2d986065a11eeea9f3fae878a2754d2cea254772`，最近3提交与13p回读确认；本轮重查完整tree，六权威原blob绑定均保持不变：["docs/PROJECT-CURRENT-STATE-R1.json","docs/RESEARCH-OMISSION-RISK-LEDGER-R1.json","docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json","docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-MATRIX-R1.json","docs/TRANSMISSION-GENEALOGY-GRAPH-R1.json"]。复用13h权威原blob核阅及五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}；R2快路径未准入，R8大ledger发布、R9全库查重未解除；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**实际核得《洞微歌》另一个宋代目录归属。** [陈振孙《直斋书录解题》卷十二](https://zh.wikisource.org/zh-hans/直齋書錄解題/卷十二) l1194–1236明列五星六曜约法、洞微歌、紫宙经各一卷，三者无名氏；本轮实际截图[国家图书馆数字替身NLC511-023031404017511-22947](https://upload.wikimedia.org/wikipedia/commons/a/a9/NLC511-023031404017511-22947_%E7%9B%B4%E9%BD%8B%E6%9B%B8%E9%8C%84%E8%A7%A3%E9%A1%8C_%E4%B8%89.pdf) index100（印页359），目验三书名及“以上三種皆無名氏”，同页又载四门经、青罗立成历、罗计二隐曜立成历。数字替身具体出版日期及底本待核，不当宋刊实物。[马端临《文献通考》卷220](https://zh.wikisource.org/zh/文獻通考/卷二百二十) l252–256明标陈氏并增述来历不明；实际点击[文渊阁四库0614册第608幅影像](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0614%E5%86%8A.djvu/page608-1280px-%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0614%E5%86%8A.djvu.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=zh.wikisource.org) 返回709×1000可视原页，图下614-603，第二半页中缝右侧三书、左侧陈氏引文清楚。两影像均实际人工核字，非OCR；后者明引陈氏，不能作独立原始见证累加。与13p《通志》道士梁嗣真洞微歌一卷并列，登记“同题同卷数、作者归属不同或书本不同，尚未判定同一物件”。陈振孙不署作者不是否定梁氏的反证，但足以阻止未经内容校勘的归属裁定；现存《秤星靈臺秘要經》附录及《星學大成》平行歌诀沿用12系列研究，未证明是梁嗣真原作。另《宋史》卷206题梁嗣真《荆山杂编》四卷（[识典CADAL04201270](https://www.shidianguji.com/zh/book/CADAL04201270/chapter/1l1xwxfumtuz3)搜索索引），未证明同一梁氏身份，保留同名候选。 

**秤星书目作者与卷数的独立差别。** [《郡斋读书志》卷14](https://zh.wikisource.org/zh-hant/郡齋讀書志/卷十四) l164–165及[四部丛刊SBCK425分节](https://www.shidianguji.com/zh/book/SBCK425/chapter/1kmbcfinmfj1i) l6–8明确三卷、不署作者、以十一曜演十二宫宿度，并对来源仅列印度学说候选，同时质疑紫炁月孛的依据；不能把宋人存疑陈述转成确定印度起源，更不能扩大为紫微斗数的源流判断。《文献通考》卷220 l166–167引晁氏，非另一个独立阅读原书的作者证言。[《宋史》卷206传文](https://zh.wikisource.org/zh-hant/宋史/卷206)与[四库本传文](https://zh.wikisource.org/zh-hant/宋史_(四庫全書本)/卷206)检索作唐昧秤星经三卷；[古今图书集成592册70幅转录](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_592_(1700-1725).djvu/70) l229–249另作唐昧一卷，并列都利聿斯经二卷与梵本五卷的题记（不可混同译本实物）。后两项仅电子传文/搜索，未取得目标原图；NCL-01592_31 PDF截图因50,691,255字节限制失败；NAJDA-297-0056截图因17,954,290字节失败；NAJDA-294-0006《文献通考》截图因17,241,373字节失败，不称实际原页已核。卷数差不自动证明删节/残本，作者题署不证明战国天文学家实际写作。现存DZ0288/0289编号在道藏提要与现代研究不同（[道教文化中心条目](https://zh.daoinfo.org/wiki/秤星靈臺祕要經)称提要288，[Kotyk论文公开文字](https://www.academia.edu/35484261/Buddhist_Astrology_and_Astral_Magic_in_the_Tang_Dynasty_PhD_Dissertation_)称DZ289），应区分编号体系、两经同卷及作品题名，未查完整原目不强行统一编号。

**八字与星命并存的具体书目证据。** 同一0614册608原页上半右部实际核“年、月、日支干”加“時、胎”为林开五命；左部紫堂诀实际核紫垣十二星至隐曜、三百六十位、二十八舍、五星配十二辰。此为南宋著录所报告的技术对象，不是现存原算法；紫堂诀的360位不自动换作360现代角度，紫垣十二星亦不等同紫微十四主星。下半右部陈氏所述五星三命指南十四卷与无名归属、商业编纂批评一并实见；与前文《郡斋读书志》卷14 l131、172、186–188、[《文献通考》卷220](https://zh.wikisource.org/zh/文獻通考/卷二百二十) l175–229交叉核对，证明两类方法在宋代目录知识框架内并存，不证明一方起源于另一方。另[陈氏《怡斋百中经》条](https://zh.wikisource.org/zh-hans/直齋書錄解題/卷十二) l1255–1271记曹东野主张不用旧显庆历而采用当时历法，陈氏仍保留未验证态度；为历法版本选择影响星命计算的历史争议线索，非紫微或八字直接算法。复用前序三辰通载、五行精纪卷帙证据，不增重复原始来源。

**边界及NEXT。** 本轮未新增全库查重结果；R9补NLC511-023031404017511-22947/0614冊.djvu/608/13403444/SBCK425/1kmbcfinmfj1i/CADAL04201270/1l1xwxfumtuz3/NCL-01592_31/NAJDA-297-0056/NAJDA-294-0006/洞微歌/紫宙經/五星六曜約法/唐昧/秤星經/紫堂訣/五命秘訣/林開/五星三命指南/怡齋百中經/曹東野/顯慶歷/荆山雜編/青羅立成歷/羅計二隱曜立成歷。新物件不正式准入，R8/R9未决。优先追林开五命及紫堂诀是否有真实传本或明确引文、早期星命术是否形成历法更正机制；平行保留宋洞微原作与后世歌诀、紫微捷览CH57、南印度与韩国原图缺口。0059/0006/0013、五P0保持OPEN，transmission_impact=NONE（未正式准入），计数与core不变，不终验。


### 13r. 林开五命辑佚引文、主本层级及华盖金舆跨体系对照（2026-11-28）

同对话基线HEAD `1f89973d83fee20088d88477eb581ba05bf0383b`、tree `05d71349f58f9e0cfff67b97837696933c92d660`，最近3提交、13q回读、完整tree六权威绑定不变；复用13h原blob解析及五P0/0059，另实际解析Matrix及root。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，R2未准入，R8/R9仍未解除。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**书目与辑佚分层。** [郡斋读书志四库后志卷2](https://zh.wikisource.org/wiki/郡齋讀書志_(四庫全書本)/後志卷2) 明载林开五命秘诀一卷，三命年月日加时胎为五命；[通志卷68](https://www.shidianguji.com/zh/book/SK0801/chapter/1la1t22l7ak96)亦一卷；[宋史艺文志卷5](https://www.shidianguji.com/zh/book/CADAL04201270/chapter/1l1xwxfumtuz3)及[宋史卷206另一转录](https://www.shidianguji.com/zh/book/NGJ8924119990125431003/chapter/1lq38wzuo9tzu)作五卷。均为书目传文，本轮未再取原页，不裁定一卷本/五卷本实际关系。13q已核文献通考原页，引晁氏非新独立见证。未找到完整独立《五命秘诀》公开本；但《五行精纪》多卷明确署林开五命，可作辑佚候选，不把全卷或同邻段归林开。

**五命的内部结构。** [五行精纪卷10](https://zh.wikisource.org/zh-hant/五行精紀) l3109–3150，林开引文l3124按主本、月、时、胎分层评价生旺死绝，原举年日、月时情形；紧邻阎冬叟书l3134明确年为主、日为本。后者归属不同，不把定义句直接署林开。由此仅可提出年日双核心与五位共参模型；尚需核不同版本、例外及纳音/干支计算对象，不把该句当完整执行算法，也不认定近代子平日主独尊。卷3[另一识典版本](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyv01dpw5c) l47–64两段分别署林开五命，后邻神藏杀没格他家解释有不同条件：林开需考福神、死绝、冲破、空亡，阎东叟引文则不以刑害冲破作相同限制；林开五位句转录疑脱日字，保留原读，不补写。卷9、19、20、24及30有进一步林开标署，需逐条确认引文起讫及底本，不以网页断事作为预测验证。

**可验证规则与同名异义。** 五行精纪卷20 l5358–5364华盖四组三合墓支：寅午戌戌、巳酉丑丑、申子辰辰、亥卯未未；l5385–5395林开金舆三种起点为禄、命、马前二辰，后接他家具体例。实际解析Matrix HPA-ZMINOR-015（1581捷览CH45）与HPA-SHENSHA-005（渊海子平华盖）、015（金舆禄）三项。以子0、年支b，林开华盖表和捷览的四组安华盖表均为[4,1,10,7][b mod4]；枚举12支输出4,1,10,7重复3次，12/12位置相同。此为限定输入下确定性规则共同结构，不证明直接抄传；八字现有规则还有锚点选择与候选约束，未声称全行为等同。林开金舆三种锚点不可合并为现代禄前二辰单一路径；保留命金舆/马金舆历史候选，不改产品。卷24 l6370–6378出现林开署名与右弼、亡神属破军星等相邻文字；网页断句及字形（如三命鎢）有明显疑点，仅把亡神/破军同名关联列为原叶待核，不据右弼邻文归属或直接等同紫微星曜定位。

**后出引用与年代反证。** [李虚中命书四库卷上](https://zh.wikisource.org/zh-hant/李虛中命書_(四庫全書本)/卷上) l164–166明确林开五命标署，叙贵神干合、支合、无合等级，甲子己未、戊子己丑、辛未庚寅三例。既有宋代作者著录与该引文并置，足以阻止把现传卷上所有文字归唐代李虚中亲撰；不据此否认唐代核心，也未取得五行精纪对应贵神段的逐字同文，暂不判断抄录方向。现代[书目说明](https://www.xinyi.hk/goods-8573.html)有五行精纪卷14为后出抄录来源的主张，仅作待检线索，不依销售页断代、不购买。

**紫堂诀。** [郡斋读书志SBCK425](https://www.shidianguji.com/zh/book/SBCK425/chapter/1kmbcfinmkso6)及[文献通考卷220](https://zh.wikisource.org/zh/文獻通考/卷二百二十)复核三卷、紫堂先生题署及紫垣十二星至隐曜、360位、28舍、五星配十二辰的目录描述；未取得独立正文或具体安星例，不把360位解释为黄道度数，不把紫垣十二星等同十四主星。已核后世目录转引晁氏非独立见证。

**查重与下一步。** root647按题名复用既有五行精纪V28、V23-BREAK、V33-DAYUN三条，不因此认定本轮其他卷为新源；未完成279分片查重。R9补林開五命/林开五命/五命秘訣/五命祕訣/1lq38wzuo9tzu/NGJ8922621209348/1lnvyv01dpw5c/1lnvyvabnek2r/1lmyjaopdfvvf/紫堂訣/1kmbcfinmkso6/主本兩勝/神藏殺没/金輿/華蓋/亡神屬破軍星/李虛中命書卷上/786934。NEXT：按卷10、14、19、20、24、30逐条抽取林开引文并以两个可得版本核对，引文边界、主本定义、胎元定位及神煞锚点优先；核李虚中命书与五行精纪贵神段直接平行，另追紫堂诀原本、南印度与韩国原图。0059/0006/0013、五P0、R8/R9保持OPEN；transmission_impact=NONE（待正式准入），计数、排盘及终验不变。


### 13s. 林开五命三书平行引文、贵神三等重放及辑佚归属边界（2026-11-28）

同对话基线HEAD `7a623aa554d052de7b42c12fd8d8edc8e3be4253`、tree `6e25001c9141c01d36da7d9b401dec1ccc79e890`，最近3提交及13r回读确认，完整tree六权威原blob绑定不变；复用13h权威核阅与五P0/0059。精确HEAD Actions {"total":20,"success":19,"others":[["clean-training-system","in_progress",null]],"continuity":[]}，R2未准入，R8/R9未解除。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**首次锁定13r未完成的三书平行引文。** [五行精纪卷14 CTEXT 104095](https://ctext.org/wiki.pl?chapter=104095&if=en&remap=gb) 搜索提取第40行附近确有林开五命署名及辛未庚寅第三等，[另一电子转录](https://www.yiology.mobi/books/命/八字命理/五行精纪/21) 同见第三等及后邻紫虚局；CTEXT正文直开403，不称独立全页校勘。[李虚中命书四库卷上固定版786934](https://zh.wikisource.org/w/index.php?title=李虛中命書_(四庫全書本)/卷上&oldid=786934) l165实际全文，贵神三等段以甲子己未、戊子己丑、辛未庚寅依次为例，句末署林开五命；前段贵神优劣为金书命诀，后段紫虚局及贵合贵食分别另署，不吞并邻文。[三命通会四库卷03](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷03) 与[另一通行传文](https://zh.wikisource.org/zh-hant/三命通會/卷三) 检索均有林开论天乙相合，同例同序，后者及前者对官阶措辞有删节差异。三书平行关系成立于目前可核的电子文本范围；五行精纪卷14仅搜索提取支持第三例，另外二例尚需定位全段，不冒称三书逐字对校完成。明确现传李虚中命书含宋代著作引文，不能全归唐代作者；五行精纪→李虚中命书、共同来源或后期重编均为候选，未证具体方向。未核对应古叶。

**三种贵神组合的机械检验。** 以甲戊庚丑未、乙己子申、丙丁酉亥、辛寅午、壬癸卯巳的古表为限定候选，取首柱干、后柱支作贵神定位，以干五合与支六合判断附加关系；程序实际结果 [{"s":"甲子己未","noble":true,"stem":true,"branch":false},{"s":"戊子己丑","noble":true,"stem":false,"branch":true},{"s":"辛未庚寅","noble":true,"stem":false,"branch":false}]。三例均满足贵神定位，第一干合而非支合，第二支合而非干合，第三两者皆无，恰对应李虚中命书三等结构。原文另要求生旺、福神、无死绝冲破空亡等，未建立完整等级预测引擎；本次只重放组合，不验证仕途或吉凶。保留其他天乙表、昼夜贵人与阴阳贵人、起点等流派差异，不改变八字或紫微实现。注意同书后邻贵合贵食段中丁得壬寅壬辰等与常用贵支表不一致，属阎东叟引文另案，不据林开三例修补该段。 

**辑佚索引分层（非全文复原）。** [五行精纪卷10 l3116–3150](https://zh.wikisource.org/zh-hant/五行精紀) 实际重读，林开五命主本优先及年日生旺段l3124明确；l3134阎冬叟主本两胜以年主、日本，所举主水月申子等同时涉及纳音和地支，不把两段合并署林开。相邻李虚中书三主（年/月、月/日、日/时成组）、金书命诀三限（25/25/50年后至终年）、天元变化书用神，各为独立标署，不能推为林开体系。卷7[天机五行足格](https://tianjihq.com/zh-CN/learn/books/wuxing-jingji/127) 检索明确林开三命署名，后邻壶中子及注讨论用本年真气补足四柱五行与胎元纳音五位法，并质疑胎期固定日数；署名“三命”不自行改“五命”，邻注不归林开。卷19[识典](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvqxghstk) 已定位及打开，仍待逐段锚定；卷20 l5358–5395实际重读：华盖四组表后署林开五命，三合入墓的理论解释另署三命论，金舆三种前二辰明确署林开。卷24[识典l8–34、129–149](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvy0aswzk) 劫杀条及亡神条各有林开署名，右弼歌之前是三命铃署名，之后亡神条；三命纂局以破军称亡神，而[CTEXT卷24搜索](https://ctext.org/wiki.pl?chapter=336893&if=en&remap=gb) 题头另保留林开云属破军星，识典题头缺此串。属转录差，须原叶确认，不能把右弼歌归林开，也不能等同紫微破军。卷30[识典l393–456](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyjaopdfvvf) 在推人性行末出现林开署名l421，紧随五行得地/失地新题，归属边界须版面，后续张白先生五命另有明确署名。海虞瞿氏藏本见[该本目录](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyj9stv90yj) l46、128、211；两识典对象ID不同不代表独立祖本。卷9及其他卷完整辑佚仍未完成，明确避免把传统性格或疾病描述当现代事实。

查重未完成，R9补104095/336893/1lmyja469rqk3/1lnvyvc5tli5f/1lnvyvqxghstk/1lnvyvy0aswzk/1lmyjaopdfvvf/1lmyj9stv90yj/NGJ892411999013122114408/甲子己未/戊子己丑/辛未庚寅/林開論天乙相合/林開三命/五行足格/主本兩勝/定三限/三主論/海虞瞿氏藏本/三命纂局。NEXT：五行精纪卷14三例全文和古叶、卷9/19引文边界、卷24题头原字、明代三命通会对应古叶；逐项厘清胎元与用神的历史异义，并继续紫堂诀、南印度及韩国原图路线。0059/0006/0013、五P0及R8/R9保持OPEN；transmission_impact=NONE（待正式准入），正式计数与core不变，不终验。


### 13t. 林开五命卷十四三例全文补证、卷九纳音制衡及卷十九财印术语分层（2026-11-28）

新大对话恢复基线HEAD `9501d5875c0241b5f97c40f71a8eb7a3c245fadd`、tree `a4184794438f67a0e0ca347dfdae1995a56029d8`。实际读取R1/R2、各 governing policy、路线、最近5提交、最新Matrix批及13s续接点；PR364仍为开放的独立换日政策审计，不与本轮混并。R2六绑定与完整tree相符，但exact-HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，故回退R1：实际fetch_blob完整解析六权威JSON（普通current-state fetch_file返回空）；全部59 issues、五P0状态和next_action复核，279/279分片manifest路径/blob绑定匹配、登记计数852+647=1499。Matrix222/222、graph819/581、1.1587.0、CLOSED。分片正文查重仍未完成，不能以绑定检查取代检索。一次工具投影输出过长发生截断，后续改为字段白名单；不把截断当成完整阅读。R8大ledger发布阻塞及R9查询未解决，本轮不擅改CI权限、台账格式或正式语义状态。

**补足13s贵神三例全文。** [维基文库《五行精纪》卷14](https://zh.wikisource.org/zh-hant/五行精紀) l4154–4157实际取得完整天乙贵神相还格，三例甲子己未、戊子己丑、辛未庚寅同序且段末明确署林开五命；与13s李虚中命书卷上及三命通会卷3平行引文相符。另实际对照识典[NGJ8922621209348卷14 l161–188](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvimrcpov)和[NGJ892411999013122114408卷14 l175–204](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja80qosh2)，两者均保留三例和三等级次序，前者末段截脱/错字较多，后者保留第三例的冲破空亡限制；二识典转录在该段均未清楚保留完整林开署名，不据此断言底本无署名。仍为网页转录对读，并非三古本独立原叶校勘。引用关系方向未决；贵人组合3/3重放沿用13s，不当预测验证。邻文贵神优劣署金书命诀、贵人交互署紫虚局、岁不带不贵署寸珠尺璧，禁止并归林开。

**卷9：纳音制衡不是现代日主旺衰的直接同义。** 维基l2976与[CTEXT卷9 chapter359580](https://ctext.org/wiki.pl?chapter=359580&if=gb&remap=gb)搜索提取均载五位纳音皆木、时上木败反可制过旺、金运不必有害，金为福却仅一金且无气则难发挥；金受火土所战。识典[瞿氏本对象卷9 l18–24](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja2v41elu)转录为火木所战，且年月时胎疑脱日；[另一对象卷9](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvabnek2r)搜索亦见火木。土/木有字形与理论异义，保留两读，原叶未见，不凭五行常识选定。与卷8 l2877–2888、2908林开引文对照：生克作用需结合福聚位置与三合六合刑害冲破，死绝有救另有还魂层级。只支持宋代辑录所保存的纳音五位、作用方向与条件化制衡观念；不直接等同后世日干用神、旺衰量化。相邻广信集、太乙统纪、天元变化书各有归属，不混入林开。

**卷19：财、印、库墓三类概念不能按后世十神名称机械归并。** 维基l5234–5236及[识典卷19 l255–265](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvqxghstk)均见五位相库墓段，署林开，含破与不破、福神辅助及分层条件；递/遁及具体句读待原叶。前邻库中有财例署壶中子，后邻轩车杀另立条目，不归林开。维基l5271–5275天财按五组干五行取所克之两干，l5286生成财明确署林开，甲乙取戊申/戊子/戊辰并举自生自旺财；真财、又天财及邻文归属不同或待证，不能全部合成林开规则。工具实际枚举10天干，所得戊己/戊己/庚辛/庚辛/壬癸/壬癸/甲乙/甲乙/丙丁/丙丁，与现代以指定天干所克五行为财的集合10/10相同（不区分正偏）；输入锚点、纳音参与、阴阳正偏、成格与否均未证明相同。l5333另有祿/命/身分别取财库的三重锚点，未明归属，不纳为林开定法。卷19正印表亦是固定干支印，与现代日主十神正印非天然同义。保留历史规则候选，不开算法，不作人生预测。

**复核与NEXT。** 根647记录实际检索五行精纪及本轮6个页面ID，仅命中既有V28/V23-BREAK/V33-DAYUN作品层相关条目，未完成全279片正文查重。R9候选补1lnvyvimrcpov/1lmyja80qosh2/1lmyja2v41elu/1lmyjad4zcsvn/1lnvyvqxghstk/359580/天乙貴神相還格/天乙贵神相还格/火土所戰/火木所戰/五位遁相庫墓/五位遞相庫墓/生成財/天財/真財/祿命身三等財庫；无正式新来源准入。NEXT：优先取得卷9火土/火木、卷14署名及卷24亡神题头的可定位实际古叶；若仍受阻则推进宋代禄命至明子平的财印锚点演化，并继续紫堂诀、南印度与韩国原图路径。0059/0006/0013、五P0、R8/R9保持未决；transmission_impact=NONE（待正式准入），正式计数不变，不终验。


### 13u. 五行正库与子平印绶双机制并存、朝鲜传本三车一览交叉见证（2026-11-28）

同一大对话基线HEAD `be24b488c649a9a198b1d4af0cf4cfd175ad4cd3`、tree `c19f55bb5521da78efb9b2457b66d0ccd8f58ce4`，最新3提交及13t回读，完整tree六权威blob绑定未变；复用本对话13t原始JSON全量解析及全部五P0核阅。exact-HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow；R2快路径未准入，R8大ledger发布及R9全库查重未解除。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0，core CLOSED。

**原叶获取路线及证据边界。** [国图无刊年抄本第二册 NLC892-2621-209380](https://commons.wikimedia.org/wiki/File:NLC892-2621-209380_五行精紀_第2冊.pdf)目录卷5–10、84页，实际目验page1缩图为卷第五起始；[清海虞瞿氏恬裕斋抄本第二册 NLC892-411999013122-114407](https://commons.wikimedia.org/wiki/File:NLC892-411999013122-114407_五行精紀_第2冊.pdf)目录卷8–15、106页、善本06857；实际page1为封皮而非正文。两个馆目对象不同，未证明独立祖本。识典[7533808921945833506卷九一](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoabuon6dm) l9–18保留年月日时胎及火木所战；作为同一瞿氏抄本的另一转录候选，不新增古本票数。另[明崇祯七年(1634)余氏善成堂《新刊合併官板音義評注淵海子平》NLC892-411999032112-149610](https://commons.wikimedia.org/wiki/File:NLC892-411999032112-149610_新刊合併官板音義評注淵海子平_第1冊.pdf)目录卷首与卷1，37页，点击PDF因10,752,340字节限制失败；page1实见封皮。目标page14/15(瞿氏)及page12(渊海)缩图请求失败。尚未目验卷9火木/火土、卷14署名及卷24题头原叶，保留两读；不把目录或封皮升级为目标原字。不将1634版刻日期当作宋代作品原文日期。

**同一明代汇编中存在两套同名不同机制。** [《三命通会》卷2](https://zh.wikisource.org/zh-hant/三命通會/卷二)明确区分古法以年看、子平以日看，并保存三主三限及四位纳音等旧法；遁月从年、遁时从日只是计算锚点，不能证明所有古法只看年或所有子平规则只看日。[四库本卷3论正印](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷03)与[识典SK1610](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6v49s7xh)保留五行正库体系，乙丑金、癸未木、甲戌火、壬辰水、丙辰土，仍参本主、胎月、纳音及其他条件；与[五行精纪卷19](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjad4zcsvn)和[卷19正印转录](https://asklingxi.com/zh-tw/books/wuxing-jingji/19-jinshen/02-zhengyin)对照。同书[识典HY1521论印绶](https://www.shidianguji.com/zh/book/HY1521/chapter/1mgq6imhffvh7)则按生我、生日干、月令与财官制化论印；[SK1610相关段](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v79fbe9t1)同。不同数字目录分卷号有5/6差异，暂以篇名和对象ID绑定，不凭现代转录强定原刻卷次。[渊海子平大全](https://zh.wikisource.org/zh-hant/淵海子平大全)的日干为主及财官印等阴阳分化亦可作为收到文本证据，不能以其自述宋代历史替代宋代实物。Matrix HPA-BAZI-003已覆盖现代十神，不重开算法。

**另一传承地域的同表见证。** [《三车一览命书详论》CNTS-00109637789第一分册](https://commons.wikimedia.org/wiki/File:CNTS-00109637789_1_三車一覽命書詳論.pdf)馆目为乙亥字金属活字本、原本藏英国图书馆、韩国国立数字图书馆提供、UCI G701:B-00109637789；原三册后合装为一册，三个PDF不可算三实物。[PDF网页文本提取](https://upload.wikimedia.org/wikipedia/commons/7/7c/CNTS-00109637789_1_三%E8%BB%8A%E4%B8%80%E8%A6%BD%E5%91%BD%E6%9B%B8%E8%A9%B3%E8%AB%96.pdf) l1013–1031（提取标页71–72）正印段保留同一五项正库，并举甲子乙亥己丑乙丑为本家正印例。截图index70/71均因63,882,820字节限制失败，不称该例原页目验。乙亥字版式、实际印年、方谦之归属及与宋本亲缘需独立馆目考核，不以字体名直接定年。此为跨地域存本中的技术平行线索，非已证五行精纪直接传入朝鲜的链条。

**机械反例。** 以古表五印柱干为输入，按现代十神异阴阳生我规则反推能将该干认作正印的日干，实际枚举10干：乙丑→丙、癸未→甲、甲戌→丁、壬辰→乙、丙辰→己。古法按指定纳音命五行选固定干支，现代按日干和他干选关系，取值域和锚点不同。上述三车一览例年甲子纳音金、末柱乙丑纳音金符合古表金印候选；日干己土见乙木同阴克我，按现代十神为七杀而非正印，构成一例结构性反例（仅机械分类，不判断命例吉凶）。因此古正库、子平印绶、现代十神正印分别记录，不能凭共用“印”字合并规则。同书保留两套技术也不证明二者同时创制或传承方向。

根647实际检索：渊海received及NTL十神表已登记，五行精纪V28/V23/V33复用；CNTS-00109637789、三车一览及15074052根未命中，279分片正文尚未全查，不能宣告全库新源。R9补209380/114407/114453/114503/06857/149610/7533808921945833506/1l9qoabuon6dm/CNTS-00109637789/15074052/G701:B-00109637789/三車一覽命書詳論/三车一览/嚴陵方氏/方謙之/방겸지/乙亥字/1mgq6imhffvh7/五行正印/正庫/甲子乙亥己丑乙丑。NEXT：优先核三车一览BL原物号与乙亥字年代、林开引文和正印例原页；追两套国图五行精纪抄本目标原叶，明刊渊海十神和三命通会两机制原页，沿宋元明及朝鲜双线扩充；紫堂诀、南印度原图仍保留。0059/0006/0013、五P0及R8/R9不结项。transmission_impact=NONE（待正式准入），不改正式计数或core。


### 13v. 三车一览同题异书、1261序与1430朝鲜取才书目、1518子平注本的年代防火墙（2026-11-28）

同一大对话基线HEAD `67bf72efd2b56ba46736c9468a5f1278577d706b`、tree `30b74ed5a87307647dd78b7428a4bbc2eec1c9be`，最新3提交及13u回读确认；完整tree六权威blob绑定未变，复用13t本对话完整原始JSON解析及五P0审阅。exact-HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow；R2快路径未准入，R8大ledger发布与R9全库正文查重仍未解除。正式1.1587.0、1499/279、Matrix222/222、graph819/581、59 OPEN五P0，core CLOSED。

**作品层：严陵方氏十卷本的自序与编纂结构。** [识典SDZJ0478序1lp5m2izb13qe](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lp5m2izb13qe) l7–10序末署景定二祀辛酉、后学乐天野人，即1261年序的传文，说明汇编69章、五行甲子、神杀、纳音象三类内容，列林开、李虚中、阎东叟等前贤，尚不能由序中名单确认各具体段落的来源；“乐天野人”与方谦之同一人的认定仍依赖题署及旁证，不伪造作者生平。卷三[1lcpfzw4zqxpn](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzw4zqxpn)题严陵方氏，并见干合、禄及官印例；卷九[1lcpg02a24if3](https://www.shidianguji.com/book/SDZJ0478/chapter/1lcpg02a24if3)为六十甲子纳音象。与前轮十卷乙亥字本不同于三卷子平注本的候选判断一致。BL数字替身第一分册[CNTS-00109637789_1](https://upload.wikimedia.org/wikipedia/commons/7/7c/CNTS-00109637789_1_%E4%B8%89%E8%BB%8A%E4%B8%80%E8%A6%BD%E5%91%BD%E6%9B%B8%E8%A9%B3%E8%AB%96.pdf)文本提取l34–48有序题与林开名单，但转录多讹；实际截图index2因63,882,820字节失败，未获得序末或林开具体引文原叶。不把识典与PDF文字提取算作独立古本。

**朝鲜官方书目证据复用。** [国史编纂委员会《世宗实录》kda_11203018_002](https://sillok.history.go.kr/id/kda_11203018_002) 世宗12年3月18日(1430)汉文l134–136，星命卜课列三车一览，亦列紫微数、五行精纪、兰台妙选、应天歌、三辰通载等，奏准从之。已经正式登记的EXT-TIANWEN-15BN-NTUL-TAEBAEK-1430-EXAM-FOLIOS及[15BN原叶记录](TIANWEN-15BN-JOSEON-1430-1485-ZIWEI-EXAM-FOLIOS-R1.md)实见1930太白山本影印卷47叶28b（三车一览、紫微数），本轮复用，不称新原叶。袁天纲五行精纪连写的断句问题继续依15BN/14Z保留。此为1430年国家取才书目题名证据，不能独立确定当时实际应试的书身、版次或机械规则。

**高丽大学第一方馆目与同题异书。** [高丽大学天册000000134095](https://dcollection.korea.ac.kr/srch/srchDetail/000000134095)与[人册000000134097](https://dcollection.korea.ac.kr/srch/srchDetail/000000134097)为同一书目控制号000000724230，分别花山贵135 1/3、登记461225367/461225369，乙亥字、3卷3册、9行17字、半廓22.1×14.9cm。题《新编三车一览子平渊源注解》，署徐大升撰次、逸人集解、熊上恩订刊，馆目1518，同时原字段“中宗15(1518)”有纪年矛盾（中宗元年1506，通常中宗13=1518、中宗15=1520）；原字段保留待核，不据数字元数据决定实际印刷年。天册目录有天干五阳/五阴通变图、月律分野、阴阳顺逆生旺死绝图、定真论、正官格、印绶格等；人册继善篇。与严陵方氏十卷本的题署、结构不同，不能仅因题名共有“三车一览”、同为乙亥字及近似行款判为同作品。书目未提供本轮可目验的完整目标页，故只作馆目与目录级证据。两册不算两个独立传承版本。

**制度二手资料的年代冲突。** [AKS Sillokwiki 三车一览](https://dh.aks.ac.kr/sillokwiki/index.php/삼거일람(三車一覽)) l44–51将1430取才题名与徐大升三卷注本相接，并记1517序、1518熊上恩再刊。该现存注本晚于1430书目88年，不能是1430直接使用的这部1518年版；是否早期子平渊源本已用相同短题、是否1430实际指严陵方氏本，均为候选，不凭百科归属强定。必要时对已有15BN证据作前向说明，而非修改原记录。BL十卷馆目亦不提供可证的实际印年；[AKS乙亥字 E0042982](https://encykorea.aks.ac.kr/Article/E0042982) l124–143说明1455年铸造，持续使用至壬辰战争前，1603另有补刻记录。若该BL本活字鉴定成立，1455只是原始活字技术的下限，不是此书出版年，更不是作品年代；不以1455–1592强行封闭实际印刷区间。[Commons馆目](https://commons.wikimedia.org/wiki/File:CNTS-00109637789_1_三車一覽命書詳論.pdf) l125–140原藏BL、原三册合装一册、十卷一册、半廓22.0×14.9cm、9行17字、UCI G701:B-00109637789，尚未取得BL自身架号/第一方馆目，不编造馆藏号。

**明代传承分类的独立文字线索。** [古今图书集成艺术典601卷子平说辨](https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第601卷) l633把五行精纪、兰台妙选、三车一览、应天歌列作与渊源渊海不同的书群，同时提出珞琭以年、虚中以日、徐子平专五行不立纳音的叙述。是后出汇编转录的明代命理史叙述候选，非唐宋直接事实；[三命通会四库提要](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/全覽)亦警告坊刻插入晚明命例及伪托珞琭文本，须核初刻子平说辨原叶再论作者和完整年代链。此书群划分支持不同知识传统应分开考察，不自动证明BL现本就是该引文底本，亦不否定两系间的技术借鉴。

**查重及NEXT。** 实际读取root647与8个朝鲜相关分片正文；复用15BN原页来源（含1485法典两印本）和既有紫微书目，不再把1430条登记为新增来源；其他271片未完整搜索，R9保留。新增查重词SDZJ0478/1lp5m2izb13qe/1lcpfzw4zqxpn/1lcpg02a24if3/樂天野人/景定二祀/景定二年/三車一覽五行紀源/新編三車一覽子平淵源註解/新刊三車一覽子平淵源/000000134095/000000134097/000000724230/461225367/461225369/花山貴135/熊上恩/E0042982/kda_11203018_002/子平說辨/藝術典601。NEXT：追高丽大学地册和可公开原页及1517/1518序跋；BL架号与十卷本序末、林开确切引文；比对明初刻子平说辨与清汇编异文。若原叶受限转向宋明命书直接可读的机械规则，不循环付费路径。紫堂诀、南印度原图继续保留。0059/0006/0013、五P0、R8/R9不结项；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13w. 子平渊源序刊年代复核、纳音与通变同册并存、1578两馆藏版本辨识（2026-11-28）

同一大对话基线HEAD `774d2f511a940a21c26e52ce3bd812b6fcd5e280`、tree `a15d60369139bd3d0d18a8b965ae878063dcc496`，最新3提交、13v回读及完整tree六权威blob绑定未变。复用13t完整权威原blob解析及五P0审阅；精确HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，R2快路径仍未准入。R8大ledger发布与R9全库正文查重未解除；正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**补充原始研究的实际版面及前向限定。** 已登记EXT-TIANWEN-14F-WONKWANG-LEE-YINYANG-EXAMINATION原有覆盖印页125、147–148、173。本轮打开[李洙銅《조선시대 陰陽科에 관한 연구》PDF](https://files-scs.pstatic.net/2025/09/25/WxS4FR5Fwy/%EC%A1%B0%EC%84%A0%EC%8B%9C%EB%8C%80%20%EC%9D%8C%EC%96%91%EA%B3%BC%EC%97%90%20%EA%B4%80%ED%95%9C%20%EC%97%B0%EA%B5%AC.pdf) 实际截图index1题名、作者、2012学年度，index159=印页141，人工核对该页上段：高丽大学金属活字三卷三册，作者报告实际刊写地、刊写者、刊写年未知，同时转述序记正德十二年冬(1517)，原本刊记正德十三年七月(1518)熊氏厚德堂新刊。这是现有登记论文新增页的有界阅读，非古书序跋原页，不改变既存source-page snapshot；此轮未取得独立图像hash，故不正式升级。更正13v的年代措辞：1518优先理解为论文报告底刊题记，而非经确认的现存朝鲜印本实际刷印年份；馆目中宗15(1518)矛盾保留，不能以现代馆目覆盖论文所述未知实际刊年。1430考试短题在1518底刊之前，仍不识别实际应试版本。论文CC BY-NC-ND，仓库仅存书目、页号和研究摘要，不上传图像。高丽大学[天册](https://dcollection.korea.ac.kr/srch/srchDetail/000000134095)及[人册](https://dcollection.korea.ac.kr/srch/srchDetail/000000134097)馆目重新核对，地册000000134096访问失败，不称已读。

**同一子平注本的知识结构不支持“完全消灭纳音”。** 天册目录明确列天干五阳/五阴通变图(13–14)、月律分野(15)、阳顺阴逆生旺死绝图(16)、定真论(17)，其后仍有五行真假纳音歌(55)及天地真数说(56)，再到正官格(63)、杂气财官格(65)、印绶格(88)、杂气印绶格(89)。人册卷下为继善篇。与已经登记[14U](TIANWEN-14U-YEAR-DAY-MONTH-COMMAND-AND-JOSEON-ZIWEISHU-R1.md)所核现代排字本及韩国国图《通变渊源》图10/11互证，目录证明栏目共存，不证明其权重、作用、文字或具体纳音算法。明确分四层：出生四柱字段、日干作为关系锚点、月令作为取格提纲、年纳音等历史附加规则。日主成为主轴并不逻辑蕴含后者被删除；也不从一个目录推定所有现代子平流派均用纳音。既有14U王氏注年本日主与纳音共存原叶已核，本次引用而非重复新发现。下步需对照注本真假纳音歌正文、使用场景及继善篇注释，而非以题名裁决。

**历史传承叙述的版本约束。** [国图大陆藏明万历本卷三转录](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvorewczyu5y) l515–525和[四库本卷七](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷07)分别保留子平说辩末段，均见子平不主纳音、冲虚子/道洪/徐大升以及两组命书划分。前者多明显电子错字与脱文，不能据之重构万历本确切字形；后者已登记EXT-TIANWEN-15BV-SIKU-SANMING-V7-ZIPINGSHUOBIAN-RECEIVED。分卷差提示编排不同，不据此证明篇章插入时间或师承真实性。大陆国图善本17605第6册[公开影像馆目](https://commons.wikimedia.org/wiki/File:NLC892-411999029701-67184_三命通會_第6冊.pdf)为卷三下、47页、馆目万历1573–1620，实际点击PDF失败16,222,902字节限制；尝试第46/47幅缩图均失败；未目验目标原叶，不宣称确切1578。台湾国图第一方馆目明确区分[06589](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?SourceID=1&item=69577a07b3444caf9b20e35e84a103e0fDcyODE10.578_oDtdzxby6wX5_W8cCvt1j5rqk4Hzy3GeKFoIIHA_&page=2)和[06590](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?SourceID=1&item=a8776bf009664f7a8de67d697186e322fDcyODE20.HwkhFZvyoK_b_gt8uDb5Xa7Nh9LYxzj5HEj4uWEtX6g_&page=2)两馆藏登记号，同标1578十二卷十二册、10行22字、双栏白口，序记及收藏印描述有所差异；不是两个独立作者证言，06589早已正式登记EXT-SANMING-NCL-1578-MAIN。Commons 06589_2为187页数字分册，馆目复用，未完成全页核验，06589_3路径访问失败，未定位子平说辩的实际页。馆方影像入口含拼图验证，不绕过。

**查重与前向恢复。** 实际解析root647及graph819，确认李钦夫1307跋/1326序为13ZX已登记的后出目录报告、徐子平三命通变渊源藏板13ZY、韩国国图及奎章阁/高丽大学/全南大学四物件14H、2023韩译14G已登记。实读14F/14G/15BV三分片共8条，复用原登记；未做279片全查，不声称新来源唯一。补R9词：李洙銅/조선시대 陰陽科에 관한 연구/印頁141/五行眞假納音歌/五行真假納音歌/天地眞數說/厚德書堂/厚德堂/06589/06590/67184/17605/NGJ89241199902970167139/1lvorewczyu5y/三命會通。NEXT：优先查真假纳音歌具体内容及子平说辩明刊原页；如果公开原叶仍受阻，转向不同已可读早期命书具体格局取用比较，避免重复同一馆目搜寻。BL架号、高丽大学序跋与地册、紫堂诀、南印度原图未决，0059/0006/0013、五P0、R8/R9不关闭。transmission_impact=NONE（待正式准入），不改变正式计数、core或终验。


### 13x. 五行真假纳音、大衍余数与律吕隔八的四路径全域重放（2026-11-28）

同一大对话基线HEAD `dbb31775c398c737c89f91475c022a3b9c3162bc`、tree `641a837304324e28468e1a63e07ebc6b2fe5ec6b`，最新3提交及13w回读，完整tree六权威blob绑定不变。复用13t完整权威原blob解析及五P0审阅；精确HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，R2快路径未准入。R8大ledger发布及R9全库正文查重未解除；1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**从目录证据推进到同题相关正文，但不冒认同一篇。** 高丽大学[天册000000134095](https://dcollection.korea.ac.kr/srch/srchDetail/000000134095)第55页栏目仍仅目录级。《刻京台增补渊海子平大全》[识典SDZJ0626卷二1lctusy1u8lcr](https://www.shidianguji.com/zh/book/SDZJ0626/chapter/1lctusy1u8lcr) l85–91实际保留理愚歌相关段落：以五行真假指纳音，先布大衍49，减四干支赋值，以余数相生定五行；紧接不用胎元、小运纳音、日干和藏干为主的子平判断。转录有己亥/巳亥、戍/戌、二六/二十六及五行数缺字；[东里书斋详解定真论](https://huamuchengxi.com/chapter/12821.html)收到文本另见不用胎元小运、不用纳音及大衍歌，不能将两个数字转录当两个独立古本。该段直接证实至少某些收到子平文本一边讲述纳音推法一边限制其判断用途；修正13w仅据目录提出的宽泛假说：知识保存不等于该派实际取用；不能以纳音存在断定其仍为子平断命核心。高丽大学55页具体正文尚未取得，不能认定是此歌的同文同本。

**早期算法证据分层。** [五行精纪卷1](https://zh.wikisource.org/zh-hant/五行精紀) l365–432列表及《六微指论》/《三历会同》所记按支选择终止天干、顺数起始干的方法，并非49余数算法表面形式；同一转录的庚子/庚午例及辛未/辛丑等顺序保持原读。 [梦溪笔谈四库卷5](https://zh.wikisource.org/wiki/夢溪筆談_(四庫全書本)/卷05) l360–382保留六十律、五音、同类配对、隔八及两组循环，明确区分律吕和三元；这里的“隔八”只按该文例重建甲子至壬申的干支序号+8，不把实际音高关系简化成模运算结论。 [荆川稗编SK1989](https://www.shidianguji.com/zh/book/SK1989/chapter/1l9o0xpjauip3) l6大衍法、l7沈括引文分段，篇题含沈括不等于前段理愚歌也由沈括创作。日本国立公文书馆[NAJDA-366-0065卷60–61 PDF](https://upload.wikimedia.org/wikipedia/commons/9/9e/NAJDA-366-0065_%E6%96%B0%E5%88%8A%E5%94%90%E8%8D%8A%E5%B7%9D%E5%85%88%E7%94%9F%E7%A8%97%E7%B7%A8_%E5%8D%B760-61.pdf) l86–107文本提取有两段；截图index5/6均超时，未核真实页码与原字。 [南村辍耕录卷20 HY1347](https://www.shidianguji.com/zh/book/HY1347/chapter/1kkxj40ox8lkj) l7–9明引笔谈和瑞桂堂暇录，后者以四字和之余数取音，非独立发明证明。[四部丛刊SBCK438卷20](https://www.shidianguji.com/zh/book/SBCK438/chapter/SBCK438_25)及[CTEXT466438](https://ctext.org/wiki.pl?chapter=466438&if=gb)的戊子己丑和为31，而HY1347作33；按赋值应31。HY1347戊辰己巳作28，应23，两者余数相同仍不能掩盖总数异文。保留23/28、31/33的转录差，不无原叶归责于具体古本或作者。已登记13ZX台湾国图08360等辍耕录物件，本次新篇章不另计物件。

**全域机械重放（不作命运预测验证）。** 使用五行精纪卷1所列30配对的五行序列为控制。定义天干零基索引g、地支零基索引z；赋值A(g)=9-(g mod5)，B(z)=9-(z mod6)，其中巳亥4；同一配对四字总和S。A路径：49-S取正余1..5（整除以5表示），映射1木2土3火4水5金；B路径：S mod5，映射0水1火2土3木4金（对应瑞桂堂暇录数音转化）；C路径：单柱按子午庚、丑未辛、寅申戊、卯酉己、辰戌丙、巳亥丁选终止干t，含首尾顺数N=((t-g+10)mod10)+1，映射7金3火9木1土5水；D路径：30配对零基序号从0和15两起点各走15步，每步+4模30（干支序号+8），每3步依金火木水土赋值。工具实际枚举：A/B 30/30，C 60/60，D 30/30且无重复/缺位。例甲子乙丑S34、49-S=15，余5金；丙寅丁卯S26、余3火；戊辰己巳S23、余1木；庚午辛未S32、余2土；戊子己丑S31、余3火。A/B因49 mod5=4且映射匹配是数学同构；C/D同输出不证明直接抄传。四法只在60干支/30配对的五行类别相等，不验证30纳音意象名称、音高、律吕物理模型、术数效验或历史创制人。

**产品及跨体系边界。** 实际核Matrix HPA-BAZI-006 NaYin annotation为60甲子纳音注记、HPA-ZIWEI-005 五行局为主星/首大限计算输入，均HISTORICALLY_SUPPORTED。新增重放支持元素映射的多个历史表达，不构成实现缺陷；不能由八字注记取用争议否定紫微局数，也不能将本轮五行等价扩大为古代紫微五行局直接来自某一本书。后续需把局数锚点(命宫干支)及其五行映射、起数与安星机制分别考据，保留两门独立。

**查重与NEXT。** 实际解析root647、graph819、Matrix222及13ZW/13ZX/15CK/15CP四个相关分片共32来源；13ZX已有辍耕录卷29、08360，图谱另有08361及NAJDA-308-0188，不重复登记。其余275片未全查，不声称新源唯一。R9补SDZJ0626/1lctusy1u8lcr/理愚歌/六微指論/三曆會同/三歷會同/瑞桂堂暇録/瑞桂堂暇錄/大衍四十九/同類娶妻/隔八生子/夢溪筆談/荊川稗編/荆川稗編/SK1989/1l9o0xpjauip3/NAJDA-366-0065/HY1347/1kkxj40ox8lkj/SBCK438/SBCK438_25/466438/戊子己丑三十一/五行真假納音歌。NEXT：优先取得现有08360/08361辍耕录卷20与五行精纪卷1原叶校核数值及归属；追战国秦汉纳音实证与后出六十律解释间的技术断层，避免把近代纳音图表反投先秦；紫微五行局/安星的独立早期见证及南印度原图继续保留。0059/0006/0013、五P0、R8/R9不关闭。transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13y. 秦汉出土日书纳音五音的早期实证、释文校补分层与紫微局数的独立锚点（2026-11-28）

同一大对话基线HEAD `76a742a29c40155ff0ad7a142745e0828662bc88`、tree `17c6069eafa69ffaa5a05249db46d6ff049528ff`，最近3提交及13x回读，完整tree六权威blob绑定未变；复用13t完整权威原blob解析与五P0审阅。精确HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，R2快路径仍未准入。R8大ledger发布与R9全库正文查重未解除；1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**秦汉材料，优先核真实学术版面，不把释文当竹简照片。** 王强[《睡虎地秦简〈日书〉乙种所见纳音五行说——兼谈224–237号简的编联问题》](https://www.global-sci.com/jas/article/view/17330)，2018《饶宗颐国学院院刊》5，251–270，全文PDF文本可读而截图返回404。论文pp256–261比较睡虎地甲种97–101背、乙种224–237、放马滩乙种78–82A、马王堆出行占028A等、香港中文大学藏简及肩水金关汉简。其核心证据是日期干支的五类分组用于选择出行时段，甲种及其他材料有喜数，乙种224–237旧题干支篇的重新编联是学者提出的方案。马王堆出行占还明确标音，王文表2给出规范化五音与干支对应；表3保留乙种残缺及异写，不能将表2的整齐六十项冒称乙种原简完整实见。暂不声称已目验王文表格原版或目标简照片。

**放马滩乙种201a–205a版面核对。** 程少轩[《放马滩简所见式占古佚书的初步研究》](https://www11.ihp.sinica.edu.tw/storage/w2_file/2782PwiazXc.pdf)《中央研究院历史语言研究所集刊》83(2)，2012年6月，243–342。实际截图PDF索引0题页、19–20（印页262–263），人工读出195a奇数与五音、196a–200a方位配五音、201a–205a五类干支。201a宫类12项中有8项放在学者补文括号内，仅4项不带补文标记；202a徵类在印页原样有乙丑（校为乙巳）、己巳（本页未标改）、丁酉/丁卯互换校记（不改变集合）。对照[程少轩、蒋文2009复旦大学《放马滩简〈式图〉初探（稿）》](https://www.fdgwz.org.cn/Web/Show/964) l680–701作者后续更正，明确依晏昌贵校读修正简200首字羽/角、202a乙巳及己丑，并说明原初按通常五音配五行排法有误。两个现代解读共享晏昌贵整理方案，不算独立古本。程文印页263仅有相关残字小图，不包含目标201a–205a整支简照片。2009原始晏文及2009年正式考古整理图版尚未取得，不编造竹简字形或图版编号。

**机械审计（数据覆盖而非史料投票）。** 以13x传统60干支元素表为控制，将程文201a–205a五音组按宫土、徵火、羽水、商金、角木比较；实际工具枚举原释文含补项60条，58条吻合，唯一干支58个；剔除201a八项补文后52条，50条吻合。两不合项均在徵类：乙丑、己巳；依2009更正为乙巳、己丑后60/60且60个唯一干支，非补文52/52（仍含两处学者校改）。丁卯、丁酉互换不改五行。不能把60/60写成60原字实见；标识8恢复项、2校改项，剩余50项亦仅现代释文而非本轮原简人工核字。程文195a–200a另一层方位五行将徵配东方木、羽配南方火、角配北方水，宫土商金不变，不能拿同名五音直接覆盖201a–205a的纳音归类。奇数、方向、干支分类、出行判断分别为不同功能层。

**年代竞争与应用边界。** 放马滩与睡虎地均为秦代出土物件，常见断代把放马滩1号墓下葬置前238年冬或前237年初、睡虎地不早于前217年（[杨锡全2009复旦大学](https://www.fdgwz.org.cn/Web/Show/958)所引研究）；另[翁明鹏2020文章](https://www.sohu.com/a/401996006_488717)报告孙占宇等2017依统一后文字规范提出放马滩秦简抄写在统一后不久，后者原书[CiNii BB2609027X](https://ci.nii.ac.jp/ncid/BB2609027X.amp)仅馆目可核，尚未读其年代论证，故不裁定某年、两批简的绝对先后或创制年代。王强论文主张所见最早材料及战国晚期形成，本轮以具秦代物件的文献见证为保守结论，保留战国晚期说与具体抄写年代争议。可支持古代纳音技术远早于宋代；不能证明三十纳音意象名、现代四柱结构或紫微斗数在秦汉已成形。

**年命应用的后续桥接。** 葛洪《抱朴子内篇·仙药》[CTEXT卷二传文](https://ctext.org/wiki.pl?chapter=201405&if=gb&remap=gb)报告《玉策记》《开名经》五音六属用于年命，六组终止天干与奇数分类对应13x C路径。清钱大昕[《潜研堂文集·纳音说》](https://www.shidianguji.com/zh/book/SBCK290/chapter/SBCK290_35)提出以纳甲六子配位解释数法；为清代历史解释候选，不证明纳甲一定先于纳音或两佚书成书具体年份。原书、原叶和早期传承方向仍待核。医药语境仅历史术数用途，不作为健康建议。张文智[2016《从出土文献看京房六十律及纳甲说之渊源》](https://www.rujiazg.com/article/8065)另引银雀山、马王堆和放马滩，承认引书具体成书年代未知。后续需核银雀山、马王堆图版/释文独立见证与《五行大义》具体算法，不凭二手论文将三种传统合并。

**紫微关联。** 实核既有Matrix HPA-ZIWEI-005（S01 ZZQS-A-1747、1760–1767）以甲生人命宫在寅得丙寅纳音火并入火局起紫微的例证；HPA-BAZI-006独立60甲子注记。秦简日期干支分类、抱朴子年命应用、紫微命宫干支与局数分开，只有元素映射的共性有证；未证直接传承，不把五音1/3/5/7/9等同紫微局数2/3/4/5/6，更不能据纳音古老认定斗数古老。无实现缺陷，算法不重开。

**查重与NEXT。** 实际解析root647、graph819、Matrix222及manifest279，限定关键词睡虎地/放马滩/王强/程少轩/2782PwiazXc/17330/马王堆/抱朴子/银雀山/孔家坡，root和graph字面未中；未扫描279片正文，不声称新来源唯一。R9补繁简异文、睡虎地日书甲乙、224–237、放马滩195a–205a、禹须臾、钟律式占、晏昌贵、程少轩、蒋文、王强、饶宗颐、刘乐贤、2782PwiazXc、17330/34410/35640、Web/Show/964、Web/Show/958、孔家坡、马王堆出行占、银雀山天地八风五行客主五音之居、玉策记、开名经、开明经、纳音说、SBCK290_35、201405、BB2609027X。NEXT：优先公开可读放马滩201a–205a整简照片及2009/修订版释文，王文图版与马王堆、银雀山独立出土实证，核定抄写年代竞争；再沿魏晋年命、隋唐五行大义与宋明命书复核纳音应用链。13x辍耕录原叶、紫微早期五行局、南印度原图仍未决；0059/0006/0013、五P0、R8/R9不关闭。transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13z. 魏晋年命纳音、隋五行大义算例实读及日本历林问答集的选择性接受（2026-11-28）

同一大对话基线HEAD `149e68ad66ac32a2320a158dc294a8832f85eaa6`、tree `7dede6cc3f8b37b94083f91809ab97b50e7e4a99`，最近3提交及13y回读，完整tree六权威blob绑定未变；复用13t权威原blob解析及五P0审阅。精确HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，R2快路径未准入。R8大ledger发布及R9全库正文查重未解除；1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**《抱朴子》年命应用及传世全表。** [四部丛刊SBCK109仙药1j70ybxls9b24_24](https://www.shidianguji.com/zh/book/SBCK109/chapter/1j70ybxls9b24_24) l33–42明确引《玉策记》《开明经》，五音六属以知人年命；子午庚、丑未辛、寅申戊、卯酉己、辰戌丙、巳亥丁；一/三/五/七/九分别宫土/徵火/羽水/商金/角木，后列五组各十二干支。与[CTEXT168573](https://ctext.org/wiki.pl?chapter=168573&if=gb)、[四部丛刊正文入口](https://ctext.org/baopuzi/xian-yao/zh)及13y钱大昕所引比较；开明/开名分别保留，佚书实际成书年不因钱氏判断为汉魏而获直接验证。识典NGJ892412000005809232080卷十二1lqzm6so5t4ao搜索出现卯酉屬巳的异读，尚未核底本原字。工具对SBCK109全表逐项输入，60个唯一干支，传统五行控制60/60，13x C顺数法60/60；这一语境明确是年命配五行，不是日期出行分类，也不是完整四柱判断。历史医药选择的论述不作健康建议，不采纳方药。

**必须分离古本总体年代与目标页补配年代。** [国图出版社2017影印前言](https://www.nlcpress.com/ProductView.aspx?Id=10161)说明荣六郎1152本实际为辽宁省图书馆藏，卷十一、十二为补抄；卷十七等另有补叶，敦煌残本仅存其他篇，不能据其古老性为仙药段提供直接古页。该网页简介另作绍兴二十年，前言明确绍兴二十二年壬申1152，现阶段记录内部冲突并以具体牌记报告和珍贵古籍名录01001相互支持，仍需核牌记原影像。Commons ZHSY000272 PDF文件名作绍兴十二年，与馆方前言不符；[数字替身PDF](https://upload.wikimedia.org/wikipedia/commons/8/89/ZHSY000272_%E6%8A%B1%E6%9C%B4%E5%AD%90%E5%85%A7%E7%AF%87%E4%BA%8C%E5%8D%81%E5%8D%B7_%28%E6%99%89%29%E8%91%9B%E6%B4%AA_%E6%92%B0_%E5%AE%8B%E7%B4%B9%E8%88%88%E4%BA%8C%E5%8D%81%E4%BA%8C%E5%B9%B4%E8%87%A8%E5%AE%89%E5%BA%9C%E6%A6%AE%E5%85%AD%E9%83%8E%E5%AE%B6%E5%88%BB%E6%9C%AC.pdf)本轮实际打开文本提取，截图尝试因63,794,987字节限制失败，提取自动描述五音、五宫混乱，不能作为可靠字形证据；不声称补抄页实际已核。作品属魏晋传世著作，但目标段现存实物的最早可证日期仍未判定。馆方[国图珍贵古籍名录](https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/201412/P020141217510201045887.pdf)仅搜索索引确认1152及补配说明，未读该PDF原页，不作新直接实物见证。

**隋《五行大义》卷一〈第四论纳音数〉实际印页核读。** [国图数字替身NLC511-004031012010071-5478](https://commons.wikimedia.org/wiki/File:NLC511-004031012010071-5478_五行大義_第1卷.pdf)，PDF 72页6.54MB，实际截图index0/1封面题名和贵州省图书馆中文谱书印，index19/20/21（印页13/14/15）人工核读：本命所属之音；引乐纬五音与奇数；生数、壮数、老数三层；水老数五（对照CADAL转录误成木）；六支对冲与六卦天干；五个本命算例及顺数过程；六子取干、取支来自乾坤之理论解释。该影像是商务印书馆近现代排印本，Commons混载民国文献、1970出版与2010馆方字段，具体印次及所据版本未确定，不称隋代实物或新增独立古本。与[京都大学研究室卷一电子文本](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_01_g.html) l51–53及[CADAL02094362](https://www.shidianguji.com/zh/book/CADAL02094362/chapter/1meo7mgm1nkei) l7–11对照，CADAL“木老数五”“异卦”等异读不能盖过已见本页水、巽；尚不判定是转录误识还是具体底本异文。另SSID12627864 PDF截图因17,650,542字节失败，其自动提取明显混入不相干配属及错误算例，不作为字形依据。图像hash尚未取得，故不升级正式source-page snapshot。工具逐个重放萧吉五例：庚子1土、丙寅3火、壬戌5水、壬申7金、己巳9木，5/5与印页一致。结合抱朴子60/60，支持这套技术在不同传世文本中的机械一致性；但萧吉解释并不直接证明纳甲为最初纳音的发明源头。清钱大昕纳音说的再解释非唯一历史解释，需同原页区分数理可重放与发生史。数值1/3/5/7/9并非紫微2/3/4/5/6局数，不把生壮老数和后世十二长生/紫微局数混作同一规则。

**日本接受史：明确的文本联系候选而非相似性推断。** 实际复用15CU、15CV共13项已有来源，1699元禄刻本、1804序许宗彦校本、1897/1899盛氏重雕、1989–1990穗久迩古抄本影印、757续日本纪及891书目和日本古抄卷五均已登记。不能把现代商务本作为新的古代传播票数。[马场真理子2017《暦の「正理」》](https://repository.dl.itc.u-tokyo.ac.jp/records/47693)学术记录；大学服务器PDF截图429，但[公开镜像PDF](https://rirc.or.jp/media/pdfs/baba_201703.pdf)实际截图index12=印页117，人工核读〈释纳音第二十一〉所引日文训读：生壮老数、本命、五音奇数与乐纬叙述同萧吉卷一对应；作者分析《暦林问答集》省去原书儒家伦理解释而保留数、音、五行配属，且举宫音12个出生年。论文为现代比较见证，不是原抄本字形；[国会图书馆NDL2533201](https://ndlsearch.ndl.go.jp/books/R100000039-I2533201)、[Commons藏本号ち二-5](https://commons.wikimedia.org/wiki/File:NDL2533201_暦林問答集.pdf)、[国书数据库100253888](https://kokusho.nijl.ac.jp/biblio/100253888/1?ln=ja)为不同数字对象/馆目候选，国立公文书馆3688276馆内限定，NDL原PDF174.21MB，未尝试高成本整本截图；[京都府馆目](https://ndlsearch.ndl.go.jp/books/R100000001-I2612110922908)报告应永甲午（1414）自序与后出传写关系。不把1414作为当前抄本抄写日，不认定所有版本同样省略。该线索表明纳音知识的跨地域接受可能保留算法而改写解释框架；与紫微、八字各自直接传承关系仍待证。

**查重与NEXT。** 实际解析root647、graph819、manifest279，检索五行大义/抱朴子/历林问答/5478/2533201/ZHSY000272/马场真理子等；根已有五行大义卷二干合、其他文本引用；实际读取15CU/15CV两分片13记录，复用上述书目；其余277片未作正文全查，不能宣称新源唯一。R9追加SBCK109/1j70ybxls9b24_24/168573/274210/开明经/開明經/開名經/五音六属/五音六屬/ZHSY000272/01001/10161/1152/荣六郎/榮六郎/SSID-12627864/NLC511-004031012010071-5478/五行大義卷一/第四論納音數/CADAL02094362/1meo7mgm1nkei/生數壯數老數/納音老數/暦林問答集/曆林問答集/历林问答集/釈納音第二十一/釋納音/賀茂在方/馬場真理子/47693/rel034007/baba_201703/2533201/100253888/3688276。NEXT：优先找五行大义日本古抄/元禄本卷一目标页、历林问答集可见原页及完整纳音章；核抱朴子较早目标叶、佚书引用与秦汉日期分类到出生年命的证据间隙，再衔接隋唐禄命材料。13x辍耕录原叶、13y秦简整图、紫微早期五行局与南印度原图仍未决；0059/0006/0013、五P0、R8/R9不关闭。transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13aa. 唐代禄命年月至日时字段、敦煌纳音意象异文与五代汉藏传承线索（2026-11-28）

同一大对话基线HEAD `b9549f56c6dc30999bddf45804055fde8fa6a0fa`、tree `c39ddd339ec6991301ce78c6ffe1900bd97829c3`，最近3提交及13z回读，完整tree六权威blob绑定未变；复用13t权威原blob解析及五P0审阅。精确HEAD Actions 20项19 success、clean-training-system in_progress，无连续性workflow，R2快路径仍未准入。R8大ledger发布及R9全库正文查重未解除；1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**先复用既有唐宋史料，新增限定机械重放。** 实读15CR、15CT历史笔记及15CR/15CS/15CT分片共11条，吕才641官方整理、五例术语及沈括批评接受、梁辰雪日本《大唐阴阳书》九种抄本、李錚博士论文、敦煌P3602均非新来源。复读[旧唐书卷79](https://zh.wikisource.org/zh-hans/舊唐書_(四庫全書本)/卷079)和[全唐文吕才叙禄命](https://zh.wikisource.org/zh-hans/敘祿命) l113–122，前两例乙亥年建申月火命病乡、壬寅年正月金命绝下。本轮实际以13x传统六十甲子元素表及阳顺五行十二阶段候选（火长生寅、金长生巳）计算，乙亥→火、申距寅6位=病；壬寅→金、寅距巳9位=绝，两例2/2吻合。这比15CR只记术语增加了限定输入输出的重放证据，但不是完整十二长生十二项的唐代见证，不支持日干十神、阴阳逆顺全表或全盘。鲁庄公七月与九月、秦昭襄/庄襄的传文差仍保留，不能将吕才报告的历史出生资料当作现代重新历算结果。钱大昕《廿二史考异》[CTEXT579963](https://ctext.org/wiki.pl?chapter=579963&if=gb&remap=gb)搜索提取亦解释乙亥纳音火病申，并按年支驿马/月建解释勾绞六害等；正文直开403，仅作清人解释线索，未核原页。汉武帝有年月日序和平旦字段，但既无完整时干也未能隔离时段对具体判断的因果作用，不把记载字段当已证四柱算法；吕才文本本身是反例批评，不是术数效验验证。

**本命纳音与星占合参的具体唐代传文。** [旧唐书卷191](https://www.gxdq.com/a/17kcea/117370e.html)和尚献甫[新唐书卷204 SK0724](https://www.shidianguji.com/book/SK0724/chapter/1lcyjuwfwh8aa)收到文本均述长安二年(702)以本命纳音金与荧惑火作相克解释，迁水衡都尉后以水生金解释解厄；后句与通常五行相生序不同，保留原报告，不擅改为金生水，也不据此宣称存在统一的特殊相生算法。是史传记录的纳音与实际天象的跨技术结合案例，不证明紫微星系或现代子平星平合参，更非预测或疗效验证。已登记李錚论文[名古屋大学 k13377](https://nagoya.repo.nii.ac.jp/record/31104/files/k13377_thesis.pdf)文本实际阅读l974–999（印页68–70），其提及尚献甫并提出BD15409v《推十禄逆顺歌》候选，甲禄正月建禄、二三月空亡。PDF截图0/75均429，未见目标影像；BD15409v需原件定位和全表，不将甲禄二三月空亡认作现代甲旬空亡。梁辰雪2018已登记九本《大唐阴阳书》与《大衍历注》争议，仅复读原论文公开提取内容；截图未成功，不宣称新原页发现。

**五代敦煌纳音的意象异文和用途差异（本轮新增核心）。** [数字藏经洞P.3175 FRA.BNF.Pel@3175@WX.Chs](https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%403175%40WX.Chs.html)实际访问，馆目确认题《纳音甲子占人姓行法》、P.3175、中文墨绘纸本、法国国图藏，年代栏待更新。其l38明确说明以下解释由DeepSeek及腾讯混元生成；正文自动解说竟用现代炉中火、路旁土等名称，且有将明代《三命通会》标为宋代之错误，不将该解说作为历史释文。点击网页图标仅返回文物概况/无版权信息标题图片，未取得原卷影像。复旦大学古文字中心[张小艳《敦煌数术文献字词辑考》](https://www.fdgwz.org.cn/Web/Show/11302) l153–185引用关长龙辑校pp1323–1327，P.3175与S.3724Va的丙寅丁卯火为申宿火、庚午辛未土为灶中土（S本灶忠校中），P.3175丙申丁酉火为户间火。以13x传统表控制三组的元素3/3一致，而现代炉中火、路旁土、山下火名称3/3不同。结论仅限学者释文的三组；不据非学术网站的三十组转引做全文一致率，不把现代纳音意象反投秦汉。两件抄本的亲缘与文字异读未终裁，传统性行断语不视作事实。S.3724与S.11415同卷拼接关系见京都大学2017研究搜索提取，尚未核原件及纳音篇界，禁止将碎片编号当独立物件计数。

**题记及传播社会环境。** 杨刚[四川大学／根特大学博士论文《中古时期汉传佛教与占卜关系研究》](https://backoffice.biblio.ugent.be/download/8637032/8637033) 实际截图index0确认英文题名、作者及双校，文本印页188 l4313报告P.3175尾题天福十四年戊申十月十六日报恩寺僧愿德写记，作者解释948年；另一[台大佛学数位图书馆291757.pdf](https://dlbs.liberal.ntu.edu.tw/FT/JA/291757.pdf)搜索提取亦报告该尾题，未读取原PDF版面。948是学者按干支与年号解释的抄写日期，不是作品创制日期；后晋常规天福年号止于九年、后汉继续使用天福，需核敦煌地方纪年及尾题原字。未证明两现代作者均独立核原图。项目报告[2015全国哲学社会科学工作办公室](https://www.nopss.gov.cn/n/2015/0721/c362345-27338745.html)明述郝春文区分六十甲子纳音表、附性行占辞的纳音文书、带五合五离的择日文本三类；此为学术项目公开成果说明，非2012论文全文或所有写卷原页。已定位关长龙目录纳音类多件P3175/S3287e/P2255Vc/P4711/P2572b/P3277Ve/P3416a/S1815Va/S5739Vc及陈于柱附录S6258，不付费、不宣称已经逐件核读。刘英华2015《中国藏学》第1期敦煌藏文六十甲子纳音研究见[中国藏学研究中心学者成果](https://www.tibetology.ac.cn/2021-10/12/content_42280788.htm)；二级报道P.t.127.1与P.3175.1相近，明确未证哪一汉本译出、藏文抄本之间关系及实际抄写日期。保持为汉藏传承候选；不采信未经核验转载全文作为独立原证，不由汉藏线索推出印度源头或紫微关系。

**查重与NEXT。** 实际解析root647、graph819、manifest279，针对吕才/尚献甫/P3175/S3724/BD15409/梁辰雪/杨刚等检索；根与图谱命中旧吕才节点及不相关数字串，实际读15CR/15CS/15CT三片11来源，复用既有P3602及相关论文。未查全部279片正文，不能宣称新源唯一。R9补P.3175/P3175/Pelliot chinois 3175/FRA.BNF.Pel@3175@WX.Chs/納音甲子占人姓行法/六十甲子納音性行法/S.3724Va/S3724/S11415/S6258/S1815Va/BD15409v/推十禄逆顺歌/推十祿逆順歌/天福十四年/願德/報恩寺/申宿火/竈中土/户間火/戶間火/張小豔/11302/郝春文/27338745/楊剛/8637032/8637033/291757/尚獻甫/579963/1lcyjuwfwh8aa/劉英華/P.t.127.1/Pelliot tibétain 127/42280788。NEXT：优先公开可读P3175与S3724目标原图及尾题、郝春文正式论文与汉藏文本的逐项对应；厘清五行元素、纳音意象、年命与月份阶段、择日五合五离是独立技术层。继续唐宋历时演变与紫微命宫纳音五行局独立见证。原简照片、抱朴子目标古叶、大衍余数异文、南印度原图仍未决。0059/0006/0013、五P0、R8/R9不关闭；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13ab. P.3175目录分栏与纪年矛盾、P.t.127汉藏五姓资料的独立证据边界（2026-11-28）

新大对话按R1入口/R2试点恢复：基线HEAD `0120e81e0fef088fe84a650a554293c776cc5cda`、tree `ab05c0a68e69babeb5e35e11e7d6aaa8aa0b5fee`，最近五提交与13aa回读；相关开放PR364仍独立。六个恢复视图绑定与实际docs tree逐项相同，精确HEAD Actions初查20项19 success、clean-training-system in_progress，无verify-research-omission-continuity；R2快路径不准入。常规current-state读取空正文，实际以fetch_blob完整解析六个权威JSON（state/ledger/Matrix/root/manifest/graph），恢复1.1587.0、222/222、647+852=1499来源/279片、819/581、五P0全部复阅，保留59 OPEN；复读四项治理政策。R8大ledger发布及R9全库查重仍未完成，不因临时检查点追加而更新语义计数。

**取得精确目录条目，而不是原卷。** [IDP所载法国馆目第三卷第8页](https://idp.bl.uk/references/PelliotChinois_III/?page=8) l179–200，Pelliot chinois 3175，一纸30×43cm，正面起首残，1–6栏为六十干支与五行对应表，7–29栏为《納音甲子占人姓行法》，末有愿德/报恩寺题记，背面为寺院等账目。此目录具体区分表与性行占辞，强化13aa技术层不混同；同一纸多用途不等于多个物件。馆目记录红色点注和增字位置，原影像未核，不能据目录判定具体纳音名称、增字先后或完整60项。点击[IDP物件2522C8E9A0572A458685507D3108E20A](https://idp.bl.uk/collection/2522C8E9A0572A458685507D3108E20A/)带返回参数403、直接链接不可访问；[BnF官方导航](https://www.bnf.fr/fr/manuscrits-du-monde-asie-centrale-et-orientale)所链第三卷Gallica bpt6k2138982亦403。保留13aa数字藏经洞入口；不能把目录当影像。IDP电子版前言l61–64明确敦煌地方历日可能与官方历法错位，公历/儒略换算有约定性，支持年代审慎而不是自动归一。

**题记日期的正面反证。** IDP同一目录句既报告天福十四年戊申十月十六日并给出19 novembre 948，又在下一句称依干支应为949；两公元年相互矛盾。用1984甲子为年序控制（仅周年序，不作古历日转换）：(948-1984) mod60=44=戊申，949为45=己酉。故949不能作为通常干支纪年戊申的直接换算，948为候选并与13aa杨刚论文一致；天福十四年是否当地续用、抄手误字、电子目录笔误以及十月十六日的西历日期均未获原叶裁决，原始目录两说均保留。不得将948/949任何一项当作品创制日期；不在无原图时擅改馆目。

**同一藏文物件中不同文本的界限。** Ronit Yoeli-Tlalim [The Silk Roads as a Model for Exploring Eurasian Transmissions of Medical Knowledge](https://core.ac.uk/download/pdf/132195802.pdf) 印页58–59 l472–516区分P.t.127正面1–77行占法、78–184行医药文本、背面1–9行六十周期占法；援引Géza Uray早期藏文六十周期研究（1984，pp341–360，原论文未读）。PDF截图index11为403；仅现代提取文字，不声称核版面或原藏文。正面占法与IOL Tib J 748近似的判断不迁移为背面纳音同源证明；文成/金城公主传承叙事和卦名音韵证据仅支持相关研究背景，不作为纳音传播路径的直接证据。BnF P.t.127馆目候选cc121535t直开403；OTDO Pt_0127直开不可访问。

**独立分类规则与物质断代。** 高田时雄[《五姓を説く敦煌資料》](https://minpaku.repo.nii.ac.jp/record/3628/files/KHB_014_008.pdf)，国立民族学博物馆研究报告别册14，印页249–268，DOI 10.15021/00003620，电子公开2010-02-26（不是写卷年代）。实际文本pp249–250及264–267讨论人姓按五音归类的术法，P.t.127中《人姓归属五音经》与P.ch.2615、2632的姓氏表不同，藏汉对音带有河西方言与较老标准音层，学者倾向十世纪，未定具体抄写年份或使用者族属；另报告P.t.127原曾以回鹘文信件残片修补、后独立保管为Pelliot Ouigour 15，依Hamilton 1986 pp109–113认为该信属十世纪后期。修补材料的日期约束修补活动，不直接等于主体抄写日；高田关于十世纪使用的判断保持学者解释。PDF截图0/23/24均429，馆目亦429，未见原页及修补痕迹。这里的五姓配五音（输入姓氏）与干支纳音五行（输入干支）是两套映射；五音术语相同不能合并，也不能据共存断言姓氏法为纳音源头。P.3175性行法题名也不能直接证明高田所研究的五姓表与其同文。另[刘英华2015著录](https://www.tibetology.ac.cn/2021-11/19/content_41745817.htm)、[2020壮族纳音论文转述](https://www.fx361.com/page/2020/0529/13945169.shtml)报告汉回鹘合璧纳音和汉藏对比研究；暂作待追具体原文与架号的线索，不计为独立古证。不使用付费文献，不从语言或同卷内容推定民族、印度传入或紫微源流。

**查重、风险与NEXT。** 已完整解析根647、图819、Matrix222、manifest279，限定P3175/P.3175/S3724/S.3724/Pelliot tibétain 127/劉英華/郝春文字面匹配未中（不代表繁简别名或分片未中）；未扫描全部279片正文，不宣称来源唯一，不准入正式新来源或边。R9追加2522C8E9A0572A458685507D3108E20A/PelliotChinois_III/bpt6k2138982/cc121535t/Pt_0127/132195802/Yoeli-Tlalim/Géza Uray/Geza Uray/高田時雄/高田时雄/五姓を説く敦煌資料/KHB_014_008/10.15021/00003620/人姓歸屬五音經/人姓归属五音经/P.ch.2615/P.ch.2632/Pelliot Ouigour 15/IOL Tib J 748/張鐵山/张铁山/漢回鶻合璧/汉回鹘合璧/13945169/41745817。NEXT：取得可公开核读P.3175正面1–6、7–29栏及题记，P.t.127背面1–9行与五姓篇的原文/精确行段；追Uray、刘英华及张铁山的正式论文和具体回鹘残片编号；验证日期候选和跨语际30对元素/意象对应。并行保留13aa及更早未决原页、南印度方盘、紫微独立五行局。0059/0006/0013、五P0、R8/R9不关闭；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13ac. 敦煌汉藏纳音表公开影像定位、六十项编码对照及纪年误读的机械检验（2026-11-28）

同一大对话续接，基线HEAD `3e386a6997a41c6f49611ac817f524a2519af021`、tree `bd612f3693e669f7b7c4b7db71db29cc34da74e3`，13ab仅追加研究检查点，精确HEAD Actions 20/20 success，无失败，但无verify-research-omission-continuity专项，不作R2快路径或正式验收。六权威blob未改，复用13ab完整权威解析和五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED；R8大ledger发布及R9全库查重尚未解除。

**从馆目阻塞推进到实际可见的目标图像。** 2021-02-17[《从敦煌出土藏文文献看汉地数术思想对藏文化的影响》](https://www.sohu.com/a/451169655_787404)标来源“中医药文化杂志”，转载页未显示明确署名，不仅凭自称“笔者”归为刘英华2015论文全文或同一版。实际点击该页[图P.3175.1](https://p1.itc.cn/q_70/images03/20210217/be0a3d081ab949f8801fd29bb8ed9c98.png)，显示带Pelliot chinois 3175标识的六列五行表灰度裁图，约341×1000像素；[图P.t.127v1](https://p5.itc.cn/q_70/images03/20210217/c4e1794ca6d94bcc906d390da3dcf501.png)，约1000×394，实见九行藏文裁图。二者是转载的物件图像候选，非馆方全幅原生数字替身，无原件图像SHA及完整上下文，藏文尚未独立逐字辨识。不能提升正式source-page snapshot等级，不能把同一网页的译文、图像和二手报道计成三件古本。13ab关于未得原图的历史记录保留，此为后续获得的有界裁图证据，不是整卷影像访问已解决。

**汉文有界图读。** P.3175.1自右至左每列五对，按干支索引读取五行：第1列金火木土?（末组壬申癸酉下部字迹/裁图边界暂不独立判金），第2列火水土金木，第3列水土火木水，第4列金火木土金，第5列火水土金木，第6列水土火木水。工具与13x大衍余数控制表比较，29/30组五行匹配、1组未判，无可辨元素冲突；只作表格布局与可辨元素的限定阅读，不声称60个干支原字均已复核。此图不包含第7–29栏性行占辞和题记，不能解13ab的948/949年目录矛盾，也不证明三十纳音意象名。后续要同馆方全幅逐栏、原字、裁图来源校验，尤其壬申癸酉末字。

**藏文译文独立全域重放：区分历法纪年和纳音。** 转载正文l146–159给出P.t.127v1九行的60个组合之现代汉译，并报告麦克唐纳曾视为特殊甲子周、Uray指出占卜/占星用途而未识别纳音；尚未核两人原论文，保留这是现代作者报告的学说史而非对前人直接裁决。实用工具逐项录入60个阴阳+元素+动物组合；以甲子为索引0，生肖按鼠至猪循环、阴阳交替、大衍余数算五行，同时用普通天干五行木木火火土土金金水水作负对照。结果：总数60、唯一组合60、动物顺序60/60、阴阳顺序60/60、纳音五行60/60、普通天干五行16/60（44项不符）。首二项的金鼠/金牛与普通甲乙木不符，后四项火虎/火兔、木龙/木蛇区分两套编码。这是对现代译文的完整机械检验，不是60个藏文原字已逐项读定；由全表顺序及映射强烈支持其属于纳音类别而非普通干支纪年。两种编码都可生成60个唯一标签，仅凭周期长度或唯一性不能判用途；阴阳虽可随干支奇偶附于纳音表示，不说明纳音本身发生阴阳分支。作者报告金在纳音写作gser（黄金），后世历算及普通纪年用lcags（铁），仍待藏文原词逐字验证。P.3175与P.t.127相似仅支持同一技术类型与汉藏翻译关系候选，不证明P.3175现存物件是唯一直接蓝本、抄写年代先后、译者身份或具体传递路线。

**年代及三层编码交叉控制。** Charles Ramble 2013 [The Assimilation of Astrology in the Tibetan Bon Religion](https://journals.openedition.org/extremeorient/pdf/288), DOI 10.4000/extremeorient.288，印页199–201文本提取讨论P.t.1288生肖纪年和唐蕃会盟碑阴铁牛年，引用Uray 1984 pp347–348，脚注另保留十二动物年周期可能经突厥或回鹘传播的假说；截图index1/4返回网页而非PDF版面，未直接核原碑或论文页图。前述中医药文化转载l99给出821阴金牛、822阳水虎、823阴水兔。以1984甲子为周年序控制，821辛丑、822壬寅、823癸卯，天干五行分别金水水；同三项纳音则为土金金。故碑铭例（按现代释读）与普通干支纪年相符，不能把P.t.127v1的纳音元素直接用来还原历年。区分A生肖十二年纪年、B普通干支60年纪年、C纳音60组合（具体用途另证）；它们共享动物、阴阳等成分并不意味着同一算法或同一传播史。Ramble另区分后世印度时轮历及中国传统，不能把纳音的汉藏传播直接嫁接为紫微斗数印度源头。

**回鹘及下一原件。** 据[二手书目引文](https://www.weibo.com/ttarticle/p/show?id=2309405142222445347033)和[作者著作表转载](https://www.jendow.com.tw/wiki/%E5%BC%B5%E9%90%B5%E5%B1%B1%5B%E4%B8%AD%E5%A4%AE%E6%B0%91%E6%97%8F%E5%A4%A7%E5%AD%B8%E5%B0%91%E6%95%B8%E6%B0%91%E6%97%8F%E8%AA%9E)（后者检索索引），精确定位张铁山《汉—回鹘文合璧〈六十甲子纳音〉残片考释》，《敦煌学辑刊》2014年第4期，13–16页候选；兰州大学期刊入口已定位，尚未取得该期正文、残片架号与原图。2020罗祖虞、李有开二手摘要仅报告干支/五行不翻译及2017云南宣威壮汉合璧纳音发现，不能提前认定回鹘文具体对应或作品年代。Uray 1984文定位论文集第2卷341–360页（Ramble参考文献末页作361，版本/页界待查），未取得原文。刘英华2015正式论文已见书目，但不将可疑自动识别转载当原版。无付费登录或绕过访问控制。

**查重与检查点边界。** 延续13ab已解析的root/manifest/graph，不声称279片全库正文已查，未准入正式来源或边；R9追加451169655_787404/be0a3d081ab949f8801fd29bb8ed9c98/c4e1794ca6d94bcc906d390da3dcf501/從敦煌出土藏文文獻看漢地數術思想對藏文化的影響/从敦煌出土藏文文献看汉地数术思想对藏文化的影响/10.4000/extremeorient.288/Charles Ramble/P.t.1288/P.t.1188/P.t.0441v/長慶會盟碑/汉—回鹘文合璧/漢—回鶻文合璧/张铁山/張鐵山/羅祖虞/罗祖虞/李有开/李有開/13945169/2014年第4期/敦煌學輯刊。NEXT：优先正规期刊/馆方原件核P.3175全幅及题记、P.t.127v1藏文完整转写、刘英华和Uray正文，以及张铁山2014残片架号；如仍受阻转入宋代禄命书中干禄、支命、纳音身三元及日主月令演化，保留跨文明方盘、早期五行局、三十意象等原件线。0059/0006/0013、五P0、R8/R9不关闭；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13ad. 传世李虚中命书与珞琭子徐注的三元重定义、日干锚点及木水异文复核（2026-11-28）

同一对话续接基线HEAD `6ab0096343d5cc1a5d7fea00c9610dab8cb5ec00`、tree `f5fabe1712a25444bf22c5d46bb49ee670cf74e4`，13ac已远端回读，精确HEAD Actions 20项19 success、1 in_progress，未见verify-research-omission-continuity专项，仍不用R2快路径；权威六blob未变，复用13ab完整解析及五P0审阅。1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED；R8大ledger发布、R9全库查重未完成。

**避免重复13r–13t。** 实际回查该三节已处理五行精纪林开、阎冬叟主本、金书命诀及李虚中书三主的分署边界。本轮增量聚焦传世李书自身与徐注对照、具体关系重放和异文，非重新登记同一引文。 [四库李虚中命书提要](https://zh.wikisource.org/zh-hant/李虛中命書_(四庫全書本)) l113、117记录唐墓志无著书名、宋代著录卷数不同、永乐大典辑本前后层次及宋代官职，编者怀疑后附。其所称唐仅三柱、宋始四柱为清人历史判断，不是独立唐宋原证；墓志年月日句的标点及“年时”义仍需结合早期传本；不能从传世李书反推唐代李虚中亲撰全部规则。 [珞琭子徐注提要](https://www.shidianguji.com/book/SK1605/chapter/1m1obuh2skfm2) l8亦明说周子晋/陶宏景旧题不可信、宣和建炎始行之目录报告、王廷光李同昙莹徐子平四家及徐事迹难考；1781辑本的归名不是五代或宋初实物年代。清人对两书的整理属于相关后世证言，不能计作独立早期作者证实。

**两种三元、两种四柱与主本歧义。** [守山阁丛书李书卷中CADAL01036329](https://www.shidianguji.com/book/CADAL01036329/chapter/1lb9wyr4nltlz) l16–23：三元为干禄、支命、纳音身；四柱为胎、月、日、时；同段明确年本、日主、月使、时辅。胎2/月6/日8/时10为文本中的主事分数，各柱另有十分的表述；不将其擅改为总和为100%的数值权重。 [五行精纪卷九至卷十](https://zh.wikisource.org/zh-hant/五行精紀) l3084–3108、3133–3138的《金书命诀》三元与阎冬叟主本（年主、日本）均属复用；注意李书年本日主与阎书年主日本**名位恰反**，不能静默归一术语。两个段落均讨论年月日时的作用，不证明所称主本必为同一种具体输入（年纳音/日纳音/日干需逐例识别）。[守山阁丛书徐注CADAL08000350](https://www.shidianguji.com/zh/book/CADAL08000350/chapter/1l1z8uzode2a3) l9–17本命、生月、生日、生时为四柱，单宫有天元、人元、支元，支内人元与生日天元建立财官关系；其“以干为禄”注明确定位生日天元。不能把两书三元直接视为同一算法；徐注的日干锚点也不意味着年、胎、禄马或纳音全部删除。 [SK1605卷上](https://www.shidianguji.com/book/SK1605/chapter/1kghpkdlk78s6) 电子抽取仅赋文，[CSSG065](https://www.shidianguji.com/zh/book/CSSG065/chapter/1kxr9y15xmg4l) 同样赋文列出胎生元命等；缺注的电子显示不证明底本缺注，亦不得将赋文和徐注混作一个作者的同一历史层。

**日干锚点与木水异文的可重放证据。** CADAL08000350 l14、17及[CADAL01036329徐注](https://www.shidianguji.com/book/CADAL01036329/chapter/1lb9wyvzjw84r) 电子转录作甲日天元属水，另[汉文典籍文库KR3g0037卷上](https://eluc.app/read/KR3g0037/2) 作属木。PDF [SSID-12480130守山阁丛书63](https://upload.wikimedia.org/wikipedia/commons/f/fc/SSID-12480130_%E5%AE%88%E5%B1%B1%E9%96%A3%E5%8F%A2%E6%9B%B8_63.pdf) 已读目标文本提取l1130–1143，亦作水，但截图index0因65,756,083字节限制失败；自动提取错字较多，未目验目标字及版叶，不定为守山阁原刻错误。工具以同段四组明确关系为控制：金克我（官类）、土我克（财）、子中癸水生我（印）、乙木同类（劫财）。甲木锚点4/4、甲水0/4。另六甲日例用传统藏干中对应成分重放：甲子癸印、甲寅甲禄、甲辰戊财库之财、甲午己妻财、甲申庚壬官印的克生关系、甲戌戊辛财官，六组6/6相容；只验证关系存在，不验证库义、妻财/贵贱应验、全部藏干或完整十神映射。尤其徐注金称官印、丙称寿星，不能一概翻译为现代正官正印、食神；须结合特定语境拆分。木是内部语义和异文支持的强候选，保留水的原转录及未决页证，不修改原文或算法。

**月令与日干不同层；例证也可能有歧义。** CADAL08000350 l17–20区分甲日金官与六月上中下旬、秋金旺、其他柱火制金等条件，说明季节深浅是关系可用程度的另一层，不是日干关系锚点的替代物；不据此等同现代月令取格完整体系，亦不将初中末旬自动当节气精确边界。另例壬子年壬子月丙申日辛卯时：工具按现行五虎遁与五鼠遁分别得壬子月、辛卯时，年—月及日—时字段形式相容（不代表真实历日存在已核）；日时丙辛干合、申卯不是通行地支六合，年/月子与时卯为子卯刑候选。原注称天地六合又言合而不合，可能另有藏干层或转录异文；只保留候选，不自动把申卯加入六合表。相关具体古页与同题其他注本仍需核。 [三命通会卷七子平说辩](https://zh.wikisource.org/zh-hans/三命通會_(四庫全書本)/卷07) 已有13w及15BV登记，本轮复用，其年钩/月提纲/日铢两/时权是明代传文中的另一个结构，不能凭后世传承叙事断定某人某年一次创制子平法。

**查重、下一步与限制。** 实读root647并搜珞琭/珞碌/李虛中命書/李虚中命书/CADAL01036329/CADAL08000350/KR3g0037/12480130未中，13r–13t已有多项同书研究，未全查279片，不宣称新来源唯一。R9追加上述繁简异文及SK1605/1kghpkdlk78s6/CSSG065/1kxr9y15xmg4l/1lb9wyr4nltlz/1lb9wyvzjw84r/1l1z8uzode2a3/SSID-12480130/甲日天元屬木/甲日天元屬水/甲日天元属水/甲日天元属木/守山閣叢書/守山阁丛书/錢熙祚/钱熙祚/王廷光/李仝/李同/曇瑩/昙莹/天元人元支元/年為本則日為主/壬子年壬子月丙申日辛卯時。NEXT：优先王、李、昙三家同一赋句的原书注释比较与早期著录，确认三元、人元、官印、月气、根苗花实的不同含义及年代；找可公开读取的守山阁和四库目标原叶，核木水及丙申辛卯异文，继续宋元子平格局和紫微五行局分线。P3175原卷、P.t.127原字、回鹘残片、印度方盘及0059/0006/0013保留未决，五P0、R8/R9不关闭；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13ae. 珞琭子四家并注六卷本及金刻异系定位、干禄向背与折除算法的对照（2026-11-28）

同一对话续接基线HEAD `8c30f31f1a65c69aec483f6b1fb23ba605593dde`、tree `f724a9488d871450b4448ab5674c68ac9c9a2549`，13ad仅追加检查点；精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，仍不准R2快路径。六权威输入未变，复用13ab完整解析及五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED。R8大ledger发布/R9全库查重仍未完成。

**关键的版本结构纠偏：四库分本并非唯一传承形态。** [台湾国图06580](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=e9a18d58e12744db9ac263855fce6c9dfDcyODA30.8qp6rMEEKiogz5s9l10I88eue3v18YFnDjfUK7Qni4s_&page=) 实读l35–59：《新编四家注解经进珞琭子消息赋》六卷三册，馆目元刊本、年代1280–1368，另据字体刀法版式纸质判断约元末明初；1855胡珽跋报告先人辨为元刻，张氏传录曾被称影宋抄本，并称守山阁本非足本。三种断代/版本层次不得相互替换。 [06581](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=64c811779a634038b8d1c738fd1a0ad3fDcyODA40.Z8xXhrBTO_tD4iUtOc0r8D_Jb8QTTyuS5TxEdnYs_aA_&page=) l43–62为六卷二册影钞元刊本，两馆号、不同物件，尚未核是否直接摹06580或共同祖本，不计独立文本票数。06580馆方影像入口有拼图验证不绕过；[公开PDF物件页](https://commons.wikimedia.org/wiki/File:NCL-06580_新編四家註解經進珞琭子消息賦.pdf) 119页，18,343,035字节，平台报告SHA1 587a3f92415d863742aa505724713b7c5555dc32（非本轮实算SHA256），实际点击整PDF因大小限制失败，无目标原页核字。另1937北平图书馆据元刻本摄影的馆目候选未确认具体底本身份；不将复制品计古本。 [大陆国图NLC892-411999013121-121839第1册](https://commons.wikimedia.org/wiki/File:NLC892-411999013121-121839_新編四家注解經進珞琭子消息賦_第1冊.pdf) 馆目为影元抄本；[PDF](https://upload.wikimedia.org/wikipedia/commons/3/32/NLC892-411999013121-121839_%E6%96%B0%E7%B7%A8%E5%9B%9B%E5%AE%B6%E6%B3%A8%E8%A7%A3%E7%B6%93%E9%80%B2%E7%8F%9E%E7%90%AD%E5%AD%90%E6%B6%88%E6%81%AF%E8%B3%A6_%E7%AC%AC1%E5%86%8A.pdf) 实读机器提取l45–125，截图index3/4/5因14,852,816字节限制失败。提取错误多（如珞琭、莹和尚等），只作有界文本候选，不能冒称实见字形；所见内容层次确实提示王、李、莹、徐四家逐赋句并注，早期六卷本文献结构值得优先校勘；此抄本本身未定抄写年份，不当作元代实物。

**早期序跋与作者识别。** 06580/06581馆目均录王氏序宣和五年八月初四日、保义郎监内香药库门，前者末署廷光、后者王廷光，121839文本提取亦有宣和五年序及臣王廷光（官衔提取不可靠）。与[四库SK1604提要](https://www.shidianguji.com/zh/book/SK1604/chapter/1m1fa77hoyvih) l11及[总目卷109](https://zh.wikisource.org/zh-hant/四庫全書總目提要/卷109)对照：王宣和癸卯1123进呈、昙莹建炎丁未1127成书，相差4年，含首尾历年计5，故提要后五年可作包端计数解释，不擅改。另[四库昙莹本序](https://zh.wikisource.org/zh-hant/珞琭子賦註_(四庫全書本)/全覽) 董巽序署建炎戊申1128；序、进呈、编纂、现存刊刻分别记录。提要关于郑潾失注、李仝/同/全及钱曾四家本的两个编纂假说仍保留；影元抄本文本提取作李全，不能裁字。馆目实际报告官衔，足以对四库所述事迹无考提供新增查证方向，未核原序真伪，不能直接建立作者生卒或师承。另[中华再造善本ZHSY000626金刻《新雕注疏珞琭子三命消息注赋》](https://commons.wikimedia.org/wiki/File:ZHSY000626_新雕注疏珞琭子三命消息注賦_金刻本.pdf) 42页35.93MB，仅物件页著录；[铁琴铜剑楼藏书目录卷十五](https://ctext.org/wiki.pl?chapter=54381&if=en) 同时著录新雕注疏三卷附校正李燕阴阳三命二卷影钞宋本、新编四家六卷影钞元本；二标题、卷数、注释系统不得混并，金刻物件未核正文、原藏号和断代依据。

**同一句赋文的术理分歧。** 实读[昙莹四库辑本卷上](https://zh.wikisource.org/zh-hant/珞琭子賦註_(四庫全書本)/卷上)及[CTEXT226341](https://ctext.org/wiki.pl?chapter=226341&if=en&remap=gb)，并对121839文本提取l75–110。昙莹本开头干禄向背段无明确王氏署名，六卷本提取则署王廷光，作为归属核对线索，不能仅据四库连排文字判作者。王注三元按十干禄/十二支命/纳音身；向背以禄位邻接/对冲解释，甲禄寅、坐寅、向丑、背卯、破申，甲从亥顺至寅、乙从午逆至卯。李注十干禄位表（四库电子文本丁巳禄午而121839提取丁己禄午，异文待核）及按生月顺逆、遇吉神需通变。昙莹注指出向背不作唯一判断，支称人元。 [徐子平独注收到文本](https://zh.wikisource.org/zh-hans/珞琭子三命消息赋注) l117–126则显式取生日天元与支中人元建立财、官、印等关系，“向禄”还取金旺季节及财官运向，不是单纯邻接禄位。故同词至少两种机械解释，不直接统一。徐注也保留固定十干禄位及其他传统成分，不称古法全部被取代。121839 l106提取“甲日天元属木”，为13ad木候选新增跨版本的电子旁证；尚未核原字、不能证明独立抄传。王注例及李注禄表对照现行十干禄位，10/10相容（己据六卷提取候选而非强改四库），仅验证禄位，不验证羊刃阴干政策、禄库及预测。

**大运折除的实数控制及早期方法分歧。** 四库昙莹本全览l130–133与121839 l118–125并见王注甲子阳男生十二月24日巳时、29日申时立春的例子；工具按十二时辰制得5日3时=63时辰，每时辰折10个理想日=630日，以360日年、30日月折1年9月，与传文起运年龄一致。该例只证明历史文本的比例算法及正向例，不能将理想年/月作现代公历时长或据此认定所有节气精度。其后关于21日移宫及实际岁数的传文表述有歧义，未用其追加第二算法。李注明确报告旧用月朔、后改节气，昙莹概述逆顺与三日一年，徐注同赋句主要扩展月气深浅、日干财官与季节配合。由此可以将运序、起运折除、月朔/节界、日干取用拆成独立历史规则。李注旧用月朔属于历史见证线索，尚无独立早期算法实例；不新增运行时候选或重开已验收的八字/紫微核心。

**查重与NEXT。** 实际解析root647，检索06580/06581/121839/ZHSY000626/珞琭/珞碌/SK1604未中，不代表279片或异名无命中。未完成全库正文查重，不准入正式来源与边。R9追加上述及新編四家註解經進珞琭子消息賦/新编四家注解经进珞琭子消息赋/新雕注疏珞琭子三命消息注賦/新雕注疏珞琭子三命消息赋/13409_1/NLC892-411999013121-121839/587a3f92415d863742aa505724713b7c5555dc32/CMHJH079/1kxqej43r3ndn/CADAL08000351/1l1tfl5egdwyq/SK1604/1m1fa77hoyvih/226341/2197893/54381/614423/胡珽/張子謙/張月霄/保義郎監內香藥庫門/董巽/鄭潾/鄭璘/宣和五年八月初四日/建炎丁未/建炎戊申/舊以月朔/折除六十三時。NEXT优先06580与121839目标原叶（序、首赋三元、干禄向背、木水、折除）、金刻ZHSY000626正文与第一方馆目，形成早期实际版本对照而非再泛读四库；随后回归格局、月令、人元演变。敦煌/回鹘原件、印度方盘、紫微局数及0059/0006/0013、五P0、R8/R9保留OPEN；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13af. 国图金刻本00693影印序及卷上首叶实读、1059序年与注疏层次分离（2026-11-28）

同一大对话基线HEAD `405d25ac9f7feed16f81caa3df3f003a5f639b88`、tree `484d76d64f40104f2e668910b985760c1a375f3e`，13ae远端检查点复核；精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，不准R2快路径。六权威输入未变，复用13ab完整解析及五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED。R8大ledger发布与R9全库查重仍未完成。

**物件身份和单页取得。** [第一批国家珍贵古籍名录原PDF](https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/201412/P020141217510201045887.pdf) 实际截图索引61、62，印页62条00693明确国家图书馆藏金刻《新雕注疏珞琭子三命消息赋》三卷、李仝注、东方明疏、附《新雕李燕阴阳三命》二卷、黄丕烈跋。[后出题跋丛刊书目](https://www.sohu.com/a/764708126_121124384)报告馆号7521，仅二级著录，仍待一方馆目绑定。原[ZHSY000626](https://commons.wikimedia.org/wiki/File:ZHSY000626_新雕注疏珞琭子三命消息注賦_金刻本.pdf) 42页37,675,163字节，平台报告SHA1 c73d067b6bea4486b78d52099ea73d108f62cef1；整PDF实开因大小限制失败。通过Commons公开逐页导航和对应缩图成功实际查看1–7幅，不绕过访问限制；第1封面、第2空页、第3出版社印、第4影印说明、第5序、第6目录、第7卷上首叶。第4幅明确据中国国家图书馆藏金刻本影印，原书版框高19.7厘米、宽14.3厘米，将该数字替身与正式目录物件建立强候选联系。各页可用[第4幅](https://commons.wikimedia.org/w/index.php?page=4&title=File%3AZHSY000626_%E6%96%B0%E9%9B%95%E6%B3%A8%E7%96%8F%E7%8F%9E%E7%90%AD%E5%AD%90%E4%B8%89%E5%91%BD%E6%B6%88%E6%81%AF%E8%B3%A6_%E9%87%91%E5%88%BB%E6%9C%AC.pdf)的page参数4–7及对应公开缩图重放。缩图是960像素宽等有界影印页面，不是原生高分辨率原件；未计算图像SHA256，不更新正式source-page snapshot，不宣称全42幅已读。

**1059年序的直接可见证据。** 第5幅左末栏实见嘉祐四年己亥十二月二十一日宜春李仝的署款（末字与全形近，需高清笔画复核）；对照[识典NGJ892411999013119119929序](https://www.shidianguji.com/zh/book/NGJ892411999013119119929/chapter/1lnjogwqy0nc6) l45机器提取作巳亥，己/巳异读；嘉祐四年为1059，(1059-1984) mod60=35，己亥，巳不是天干；图像支持己候选。该年序早于王廷光1123进呈和昙莹1127成书的传文，但仅为金刻本所载李注序年，不是宋1059原刻物件实存或赋文创制年。第7幅卷首明确分列王乔子晋撰、宜春李仝注、东方明疏；旧题不证明周代作品。第5序右至左可辨食神、学堂、三奇官印、禄中有禄、财中有财、天官贵神等，并对泛用诸神杀有所批评；序中还明分住宅修造行方嫁娶与三命，指出注解虽载而非三命内容。不能把食神财官字面共存等同完整现代十神或把所有书中术法纳入命理。精细字词与署名仍须更高分辨率确认。

**目录和运程的独立层次。** 第6幅目录有上中下卷及附校正李燕推阴阳三命目录，证明同一合刻的两部书应分别建工作品节点，而非把附书归给李仝或东方明。第7幅首叶可见先天一气篇第一、逆顺循环篇第二、以干为禄向背定其贫富、以支为命详逆顺以循环、运行则一辰十岁、折除乃三日为年（折字/小注受缩图限制）。在向背段可见固定禄位举例候选，不声称已逐行核全表。 [同题卷上电子转录](https://www.shidianguji.com/zh/book/NGJ892411999013119119929/chapter/1lmus6gkvjxmu) l22–52将部分小注漏掉且干误千，仍有阳男阴女顺、阴男阳女逆及月三十日十干等注疏文字；第7幅及其下一幅需高清复核具体归属和字词，不仅凭机器抽取将疏归李仝1059。对13ae王氏折除控制增加一个可直接核主赋文的金刻本见证，支持十年一辰与三日一年在金刻物件所传文本并存；不证明每一时代实施细节一致，不重开算法。 [识典目录](https://www.shidianguji.com/zh/book/NGJ892411999013119119929/chapter/1lmurqoqxz8qu) 仅数个残缺词，说明电子文本缺失不能作为原书篇目不存在的证据。

**复制链与旧断代。** [日本国会图书馆000007566870](https://ndlsearch.ndl.go.jp/books/R100000002-I000007566870) l67–97：1923涵芬楼《续古逸丛书》21，称宋刊本影印，作者作李全；[鹿儿岛大学0204850001](https://dc.lib.kagoshima-u.ac.jp/item/0204850001) 岩元文库IK405-21记李仝、东方明、景宋本。 [铁琴铜剑楼目录识典CADAL02091343](https://www.shidianguji.com/zh/book/CADAL02091343/chapter/1lb477bd1lx6a) 搜索提取报告影钞宋本、嘉祐四年仝序、黄氏旧藏及胡君心耘，CTEXT直开403；未核目录原叶，不能直接等同今国图金刻物件或认定古物有多个独立版本。旧称宋与现代名录金须保留竞争及复制链待核，1923复制品绝非宋刻物件。 [台湾国图联合目录1937摄影本](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=d8f9fa5e58b844f3aea19e7a99943cd1fDQwMTkyMA2.sioCanonpHndL396mjK1ISnKG2Hdm8eLVFmuSmKTlmI_&page=) l34–47，登记rarecatx0305485，中国国图藏、北平图书馆据元本摄影六卷二册，须与06580/06581及121839分别核身份，不将摄影本独立投票。尚未取得06580目标原叶。

**查重及NEXT。** 复用13ae root647有限检索与13ab权威解析，未扫描全部279片正文，不宣称来源唯一，不准入正式来源/边或修改语义状态。R9追加00693/7521/NGJ892411999013119119929/1lnjogwqy0nc6/1lmurqoqxz8qu/1lmus6gkvjxmu/000007566870/特2-1746/0204850001/IK405-21/rarecatx0305485/續古逸叢書/涵芬樓/宜春李仝/宜春李全/東方明疏/嘉祐四年己亥/嘉祐四年巳亥/李燕陰陽三命/校正李燕推陰陽三命/c73d067b6bea4486b78d52099ea73d108f62cef1/19.7/14.3/CADAL02091343/1lb477bd1lx6a。NEXT沿成功的公开单页缩图路径获取第8及后续关键叶、黄氏跋及附李燕书标题，逐项判明赋文/李注/东方疏，复核历法折除、神煞层与十干日主不同用法；再核06580四家并注首叶及木水异文。0059/0006/0013、敦煌/回鹘原文、印度方盘、紫微局数、五P0及R8/R9保留OPEN；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13ag. 李燕阴阳三命与五行精纪驿马三元重数的竞争性机械复核（2026-11-28）

同一对话续接基线HEAD `f8bb74fc45aa51777fdb7c155a3d78e34f05a040`、tree `8ec986bd11583fd39c8ffcb8359930a0f33b4cbb`，13af仅追加检查点，精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，仍不用R2快路径。权威六blob未改，复用13ab完整解析及五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED；R8大ledger发布及R9全库查重未完成。

**附书与版本分离。** [识典NGJ892411999013119119929附书1lmus6mko10cm](https://www.shidianguji.com/zh/book/NGJ892411999013119119929/chapter/1lmus6mko10cm) 实际阅读全文提取l6–269：显示新雕李燕阴阳三命卷上和卷下，页面总标题却作一卷，顶层作者仍沿用李仝；卷下l170–201又重复上卷部分并混入跋文，说明电子段落顺序和作者继承字段不可靠。对照国图00693两卷馆目和13af目录影像，不将李燕书归李仝、不以电子一卷标题改物件卷数。实际尝试Commons金刻ZHSY000626第8、34幅导航失败，第2幅导航可打开但不是本轮目标；未声称取得第8以后原页。[上海图书馆数字替身dGJ2306243](https://commons.wikimedia.org/wiki/File:Shanghai_新雕注疏珞琭子三命消息賦三卷_新雕李燕陰陽三命二卷六卷.pdf) l101–165另有133页、17.9MB扫描文件，仅元数据，未读原PDF；尚未绑定具体馆号、版本及与国图金刻的复制关系，不计独立古本。[铁琴铜剑楼藏书目录转录](https://www.shidianguji.com/mid-page/7478065069298483250) l10报告旧晁氏五卷可能合计李燕附书、焦氏十卷异记、黄氏旧宋刊本归胡心耘后影写及李同/全异名，六卷四家本又属另一编纂形态；仅为清代目录传承报告，不能证明李燕生于唐代或影写本与现代金刻断代的物件同一。

**驿马不只是一个地支。** 李燕附书卷上“推值驿马高贵法”l12–47多以出生年支三合组为输入，随后取生月干支、纳音并计马重数；[五行精纪卷16驿马位歌](https://zh.wikisource.org/wiki/五行精紀) l4427–4457明确四组三合马位和元素：寅午戌→申/金，申子辰→寅/木，巳酉丑→亥/水，亥卯未→巳/火；且列四组应验年月日的支域为巳酉丑申、亥卯未寅、申子辰亥、寅午戌巳。是两书可比较的传文，不据共享实例断直接抄写方向或作者年代。候选H1：月干本五行、月支所属三合局五行、月柱纳音五行，分别与年支马位五行比较；H2负对照将第二项改为月支本五行；H3仅检测月支是否等于四孟马位。这里三合支域是对所见算例的候选操作性解释，不声称李燕已明文完整定义H1或已覆盖胎日时。

**实际7例机械重放。** 以13x传统纳音表及五虎遁控制：乙亥九月丙戌→目标火，干/三合支/纳音=火火土，H1=2、H2=1；辛巳四月癸巳→水，水金水，2/2；庚子六月癸未→木，水木木，2/1；丁酉五月丙午→水，火火水，1/1；辛丑三月壬辰→水，水水水，3/2；壬寅九月庚戌→金，金火金，2/2；丙戌十二月辛丑→金，金金土，2/1。工具实际重放月柱7/7吻合，H1对附书所记重数/马层7/7、H2仅3/7；H3七例皆未直接出现本年四孟马位，故现代狭义地支查马表不足以解释这些扩展取用。丁酉例只明确纳音水为马，1为单层候选；丙戌例原段提及十月和十二月，五虎遁辛丑支持十二月候选但保留十月异文。乙亥例原提取有“丙戍土”“雨重”，不直接改原字；以H1推得火干与火三合支，纳音土并非此例两重的来源。未核影印原叶，重放只验证收到文本所载例的结构，不验证官位、富贵或其他占断效验。

**平行文本实质差异不能以算法一致掩盖。** 五行精纪同段l4444–4450：辛丑壬辰明作二重，而李燕电子文本l28–30作三重；H1三重、H2二重，恰为支域选择竞争线索；也可能是脱文、讹字、特殊马库计法，须原叶验证，不提前统一。丁酉五月丙午两书均取纳音水，但李燕l24–26偏吉，精纪l4444另述水克丁禄致不久荣；乙亥丙戌两重及丙戌辛丑两重平行吻合；精纪辛卯/辛未/辛亥四月癸巳被两水克火，与李燕辛巳四月癸巳两水为马不是同年支组，不能把辛年同月视为同例。精纪卷16非现代二手所称卷19；[识典NGJ8922621209348卷16](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvlvwqz36)与另一[NGJ892411999013122114408卷16](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyja9vsz2mz)仅检索定位，未核影像，不视为两独立古本已校。另精纪l4476–4482将生成马及带食神马格单列，与计重并非同一规则。李燕卷下“推食神禄”l236–245天干顺生配对提取存在错漏，尚不补齐整表或认定为现代日干食神；其例以乙丑年十月丁亥为候选，待原叶核定。卷上行年、迁官、修造等并列栏目仅作术数史研究，不将疾病、生死及性格占辞视为客观事实或健康建议。

**产品与研究范围。** 实际解析Matrix222：HPA-SHENSHA-004仅产出BAZI驿马事实/候选、年/日锚点未裁；HPA-SHENSHA-019垣城含驿马等组合，HPA-ZIWEI-026紫微将前十二神的三合旺位及流年古证分别治理。H1为传统禄命三元扩展计数，不自动构成现代八字排盘缺陷，更不能移入紫微将前星系。保留不同方法及历史判断语境；排盘不重开。

**查重与NEXT。** 实际解析root647、Matrix222，限定李燕陰陽三命/李燕阴阳三命/dGJ2306243/1lmus6mko10cm/驛馬位歌/驿马位歌根未中；未扫描全部279片，不声称唯一。R9追加上述及7478065069298483250/91786/晁氏讀書志/焦氏經籍志/驛馬三元/兩重驛馬/三重馬/乙亥丙戌/辛丑壬辰/丁酉丙午/庚子癸未/丙戌辛丑/壬寅庚戌/辛巳癸巳/1lnvyvlvwqz36/1lmyja9vsz2mz/推值驛馬高貴法/推食禄神。NEXT优先国图附书及精纪卷16辛丑重数的可读原叶、丙戌十/十二月、食神锚点与李燕著录年代；若影像仍受阻，转下一可证历史层（月令/藏干、财官印），避免重复同一访问尝试。五P0、0059/0006/0013、敦煌/回鹘、南印度方盘、紫微局数、06580四注及R8/R9保留OPEN；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13ah. 食神、倒食与食合印：年干到日干的锚点差异及同名规则的反例控制（2026-11-28）

同一对话基线HEAD `bdb7866c3090c1a880c47211caf52b8537bf4b9a`、tree `249207d6645f0f6dafe3c4afc17c5d4bf1301ba7`，13ag远端复核，精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，仍不用R2快路径。六权威blob未变，复用13ab完整解析与五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED。R8大ledger发布及R9全库查重尚未完成。

**早期取食的直接文本与算例。** [李燕附书NGJ892411999013119119929](https://www.shidianguji.com/zh/book/NGJ892411999013119119929/chapter/1lmus6mko10cm) l237–245食禄神歌保留甲丙、乙丁、丙戊等配对，后半句机器提取紊乱，不据此声称原叶全表十项已确认。其例乙丑十月、逢丁火，工具按现行五虎遁得丁亥，符合以乙生丁的年—月解释；原文仅给乙丑、十月、丁火，丁亥为机械推导而非原文实见，且未知具体出生日期/交节，不能据此证明古法月界政策。其食神兼驿马、食禄绝及上中下食等栏目须分别保留，不纳入日干十神识别函数。

**全表与锚点竞争。** [五行精纪卷18海虞瞿氏藏本转录](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyjac5b6i2y) l46–65列十干食神全表及本家食神实例；甲丙、乙丁、丙戊、丁己、戊庚、己辛、庚壬、辛癸、壬甲、癸乙（己/已依规范天干候选识别）。实际工具用零基天干索引s，食神=(s+2)%10、倒食=(s+8)%10；前者全表10/10。比较年干与日干作为食神索引，在100种有序天干组合中仅10种（年干=日干）目标相同，其余90种目标不同；这是函数域的组合计数而非人群频率或命运预测。书例①戊申年庚申月庚辰日庚辰时，月庚相对年戊为食神，相对日庚为同干；书例②庚午年己丑月乙卯日壬午时，时壬相对年庚为食神，相对日乙为正印。两例本家食神还涉及同支（申/午），须分别判定食神干关系与同支附加条件，不能把年干食神与本家食神等同。两例均为传文所载命造，未校实际人物出生史料与真实历日。

**子平对照。** [刻京台增补渊海子平大全SDZJ0626卷3](https://www.shidianguji.com/book/SDZJ0626/chapter/1lctut1kn9cti) l133–158与[收到文本论食神、论日为主](https://zh.wikisource.org/zh-hans/淵海子平大全) l292–304、589–607明确日干主轴和财官印食伤关系。书例③己未年己巳月丁未日辛丑时，月己相对年己同干、相对日丁为食神（电子刻京台首字巳/己误识，收到文本作己）；书例④乙巳年乙酉月癸酉日乙卯时，时乙相对年乙同干、相对日癸为食神。四例对各自文本锚点4/4相容，对互换锚点0/4。后例传文称三乙及金局印绶并讨论伤官作用，现行关系函数仍将三乙标为食神，格局层的转化说不能直接覆盖静态十神身份；该段列巳酉丑合局而命造缺丑，保留半合/虚拱或传文异文候选，不认定完整三合或重开产品。只核关系，不核富贵生死或术数效验。

**同一公式的不同解释框架。** 五行精纪卷18 l107–124将隔一位食神解释为两条并行理论：希尹所说五合化气配对（甲己土取丙辛水等，土克水，不是日主生丙的单一模型）与天干所生子气返养父母。工具生成五组组合为甲己→丙辛、丙辛→戊癸、戊癸→庚乙、庚乙→壬丁、壬丁→甲己；第二组和第四组提取有重字，按配对框架仅作候选整理。两种解释可产出相同的十干顺数关系，不据此证明某一种理论是历史起源。渊海卷3则从日干生食、食生财解释食神，属于不同结构层。五行精纪同卷l75–81食合印对甲取丙辛、乙取丁壬等，辛为甲的正官而非现代日干正印；该旧称不能机械翻译为食神合正印。待核原叶及官印/合印古义；不把天干五合的存在直接当成合化成功。

**倒食的竞争条件。** 五行精纪同卷l114–118、161–224讨论纳音制克可修正顺食/倒食的取用，甲子金见丙寅火虽为顺食仍受纳音克制；庚戌金见戊申土虽倒食、纳音却生金。实际两例的纳音取13x传统表：甲子金、丙寅火；庚戌金、戊申土，方向与传文2/2相容。另庚寅年戊寅月丁未日庚子时的戊，相对年庚为倒食、相对日丁为伤官（异阴阳所生），传文反以戊为喜神，证年干层的倒食与喜神可并存，不等于现代枭神身份或必凶。 [另一五行精纪卷18转录](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvp6o9u03) l104–140保留同类论述但段落缺失、戌/戍等异读；两转录未核物件及原字，不当独立古证。李燕食禄与五行精纪、本家及倒食的历史联系目前仅为技术同类候选，不确定作者直接传承。

**后出子平书中的技术共存。** [新刊合并官板音义评注渊海子平NGJ892411999032112149610卷1](https://www.shidianguji.com/zh/book/NGJ892411999032112149610/chapter/1mk49cmfhrhui) 搜索/正文提取同时见旧式食神歌（十干配对及禄马、空亡等）与日主、月提纲，且同一书的[另一卷一电子入口](https://www.shidianguji.com/book/NGJ892411999032112149610/chapter/1lqsbrapj4372)保存日干与月令/支局结合的论述。未核两入口篇章编排与原页，不重复物件；旧歌的共存不证明日干体系所有读者均实际以年干查食神，不从书目同存断定传承方向。与13ad、13ae同词异义证据衔接，下一轮以人元藏干的集合、月内分日用事、格局提纲三层作区分。尤其精纪卷18印绶正偏阴阳关系与现代公式近似，但实际参照中心须独立取例核定。

**产品与查重。** 实际解析Matrix222及root647，HPA-BAZI-003 Ten-God relation mapping与HPA-BAZI-FLOW-002日主投影均HISTORICALLY_SUPPORTED；当前产品只实现日干静态关系及目标层关系。历史年干食神候选不构成实现缺陷。根检索1lmyjac5b6i2y/1lnvyvp6o9u03/1lctut1kn9cti/1mk49cmfhrhui未中，其他既有书目须复用，不声称新源唯一；279片全库正文未查，不准入新正式来源、边、风险状态。R9追加上述及1lqsbrapj4372/食神貴格/本家食神/食合印/不喜順食/不畏倒食/希尹/隔一位/甲子丙寅/庚戌戊申/戊申庚申庚辰/庚午己丑乙卯壬午/庚寅戊寅丁未庚子/己未己巳丁未辛丑/乙巳乙酉癸酉乙卯。NEXT：优先人元/藏干表与月令分日两套机制的早期版本和实例，保留李燕/精纪驿马异文、06580四注、金刻后续叶、敦煌回鹘、南印度方盘、紫微局数及0059/0006/0013、五P0、R8/R9未决。transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13ai. 人元司事三种数理框架、藏干集合的非等价性及玉井日数双重矛盾（2026-11-28）

同一对话续接基线HEAD `33ba6f21aefabec321448f3a6bc38fa6ac5c7ff1`、tree `b873c95a5fef67a4364c9e3d06f9d25c00dbe31a`，13ah远端检查点复核；精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，仍不准R2快路径。权威六blob未变，复用13ab完整解析和五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED。R8大ledger发布及R9全库查重未完成。

**早期四时数理不能直接当藏干表。** [五行大义电子段落7557107645628416009](https://www.shidianguji.com/zh/mid-page/7557107645628416009) l8–15明确五行各七十二日、土于四季各十八日，并将卜筮分旺与定位季夏土旺区别；另列五行体、支干、八卦休王三层。是传世隋书电子文本，不是已核隋代物件，具体版次与原字待核。[朱子语类卷1四库转录](https://zh.wikisource.org/zh/朱子語類_(四庫全書本)/卷001)亦有四季各十八、五行各七十二；[历林问答集卷5](https://www.shidianguji.com/zh/book/7657173775972040738/chapter/1m6d2lletwmqs) l54–55引历例，按寅甲乙卯等方位各十八、四季土十八，语境为历注土用事；首字刀、房等为明显电子疑字，需原页。三种材料说明360日理想五行分配可跨历注、哲学、术数语境出现，不证明同一算法或直接命理师承。13z已定位贺茂在方书及日本传本，本轮不重复登记，识典将日本作者标明代只是中国时代标签，不能代替物件断代。五行精纪维基全文对人元、十八日、七十二日的find未命中，但不据工具字面检索宣布该书绝无此类思想或其他异文。

**三命通会同篇并列竞争框架。** [SK1610卷二论人元司事](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6o9by5o3) l6–26实际读全段。A为开头逐月定日：寅艮5丙5甲20；卯甲7乙23；辰乙7壬5戊18；巳戊7庚5丙18；午丙7丁23；未丁7甲5己18；申坤5壬5庚20；酉庚7辛23；戌辛7丙5戊18；亥戊5甲5壬20；子壬7癸23；丑癸7庚5己18。B为所引玉井逐月数列：寅己7丙5甲18；卯乙18甲9癸3；辰戊18乙9癸3；巳丙18戊7庚5；午丁18丙9乙3；未己18乙5丁7；申庚17己7戊3壬3；酉辛20庚7丁5；戌戊18辛7丁5；亥壬18甲5戊7；子癸18壬5辛3；丑己18癸7辛5。保留B原列次（不能仅凭所列顺序推时间先后）、已/己、巳等电子疑字；A中艮坤是卦/土分野词，不擅改为戊己。C为醉醒子主气模式，春阳木36、阴木36、土18，其他季类推，且反对固定三五七日挤占主气。它明确批评渊源渊海的分日解释，不将同篇三个理论当作者同一套算法；篇尾月令范围不直接否定四柱静态藏干。另[滴天髓阐微月令段](https://zh.wikisource.org/wiki/滴天髓闡微)举寅月戊7丙7甲余日，为后出收到注本比较候选D，不反推原赋创制时期。

**全12月机械审计及双重矛盾。** 实际工具逐项录入A/B。A每月30日、全年360；五行按艮坤仅归土而不定具体天干，年合计木67火65土94金67水67，与C五行各72不同。B现行SK1610转录各月总量：寅卯辰巳午未申戌亥丑各30、酉32、子26，全年358；各干甲32乙35丙32丁35戊53己50庚29辛35壬26癸31，五行木67火67土103金64水57。B正文宣称甲丙庚壬各35、乙丁辛癸各35、戊己各50并合360，实际8×35+2×50=380，亦与表358不合，三种合计应分开记录。不得为凑360擅补酉/子或改35/50。现代另一转录[辰枢273](https://www.chenshupaipan.com/books/2/273.html)酉丁3而非5，且其译文丑漏己18，不能据整理版自动纠正。是否表格误识、古刻讹字、原作者计数或引书不同版本仍未决。对静态产品12支藏干集合（HPA-BHIDDEN-002）逐月作严格字面集合比较：A仅巳1/12完全一致（艮坤不作天干同义强配），B辰巳未戌丑5/12一致；A卯额外甲、子额外壬、午不含己，B卯额外甲癸、申额外己、亥额外戊。数量仅验证收到分日表不是静态集合的简单枚举，不判历史优劣。若A自月初按列次、B仅寅依己丙甲顺序作示例、D按立春后第1日为首的理想30日控制（不是历法实施），第6日分别丙/己/戊，第11日甲/丙/丙，第13日甲/甲/丙；B其他月的先后未裁，实际节间时长与日界口径亦未裁。不能以一种固定日数表替代藏干，更不能把月令权重解释为现代可经验测定的量。

**获得一项实际影印页旁证。** [国图藏明万历本卷二转录](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvoreq7zrx9y) l145–157同样报告A及B汇总数字，B原表的提取仅零散残字，不重建；[既有NLC第3册67186影印物件](https://commons.wikimedia.org/wiki/File:NLC892-411999029701-67186_三命通會_第3冊.pdf)38页，实际点击PDF被15,563,285字节限制阻断，未打开/截图目标叶。根登记EXT-NLC-CHINA-SANMING-TONGHUI-WANLI-JUAN2-BIRTH-TIME-BRIDGE已存在，复用不增加物件。 [古今图书集成艺术典卷596页39](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_470_(1700-1725).djvu/39) 实际点击图像成功，[公开逐页图像](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/11/Gujin_Tushu_Jicheng%2C_Volume_470_%281700-1725%29.djvu/page39-1920px-Gujin_Tushu_Jicheng%2C_Volume_470_%281700-1725%29.djvu.jpg)可见第三栏段末35/35/50和共计360的正文，以及其左侧十二月双列数表；图像右侧标中华书局影印。此为后出汇编影印，并非明刊原叶；本轮所见缩图仅足以复核汇总词句，不足以逐格独立判定B的358表、具体日数与异读，且维基页标未校对，表未转录。原文A及C还与[识典GJTS17](https://www.shidianguji.com/zh/book/GJTS17/chapter/1lpxdia7chc8i)互证其内容，但该提取错作二百六十、王十六等，不覆盖明确上下文。图像SHA未实算，不升级正式source-page snapshot。此次汇总旁证证明380与360的矛盾至少在一个后出汇编影印层可见；并不定古今各版均有同样错误，也不证明B表从何本抄出。

**产品与查重。** 实核Matrix222：HPA-BAZI-002静态membership、013透干、FLOW-003目标层藏干均受历史支持；015/HPA-BHIDDEN-002显示顺序及强弱权威仍不足，HPA-BHIDDEN-001保留旧歌顺序；BTIME-003按节切月独立。以上分日争议是历史规则与格局取用层，非现行排盘错误，禁止将A/B/D直接覆写静态藏干或计算固定强弱比例。实读root647，检索67186/人元司事等命中上述旧来源，未扫全279片，不声称新源唯一。R9追加SK1610/1kf5v6o9by5o3/1lvoreq7zrx9y/67186/67187/GJTS17/1lpxdia7chc8i/Gujin Tushu Jicheng Volume 470 page39/7557107645628416009/7503296700493824050/7657173775972040738/1m6d2lletwmqs/論人元司事/人元司令/玉井/醉醒子/三十五日/五十日/辛二十日/癸十八日/壬五日/分野/寄生/返魂/滴天髓闡微/立春後七日。NEXT：优先明刊及集成表格高清逐格核对、玉井独立文本与醉醒子归属、渊源/渊海月律分野图、藏干歌早期版本及格局具体例；358/380/360为本检查点未决新风险候选，尚未完成R8正式ledger更新，不提前关闭。既有五P0及0059/0006/0013、敦煌回鹘、金刻四家、南印度方盘、紫微局数和R8/R9保持OPEN；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13aj. 月律分野图与命理约言反分日法的影印证据、历法和命法分界（2026-11-28）

同一对话基线HEAD `4ab02f285ae543e2d18d01c33b7fbffe5569b25c`、tree `c24eb70f3e8061b8d08a4faff3606e2a98b3d769`，13ai远端检查点复核；精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，不准R2快路径。六权威输入未变，复用13ab解析及P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED；R8/R9未解除。

**玉井独立传本线索的证据限度。** [持静斋书目第3册NLC892-001947650-316243](https://upload.wikimedia.org/wikipedia/commons/0/07/NLC892-001947650-316243_%E6%8C%81%E9%9D%9C%E6%96%8B%E6%9B%B8%E7%9B%AE_%E4%BA%94%E5%8D%B7_%E7%AC%AC3%E5%86%8A.pdf) 搜索提取著录《星学纲目正传》二十卷、首总括图三卷、玉井奥诀一卷、玉照神经一卷、末图说二卷、万历壬午自序刊本；实际打开PDF提取但find题名未中，截图index0因61,418,248字节限制失败，不称已核目录原字。壬午候选1582，只是旧目录刊本断代线索。[郘亭知见传本书目CTEXT461451](https://ctext.org/wiki.pl?chapter=461451&if=en) 搜索提取作星学正传二十一卷，卷数差保留。 [现代校订本出版说明](https://xinyi.hk/goods-7493.html) 报告上海图书馆藏明本《星学纲目正传》卷首收玉井奥诀、注解详于三命通会；只是待追一方馆目和正文线索，不以销售页证明古本内容，不采购。[三命通会卷十玉井奥诀HY1521](https://www.shidianguji.com/book/HY1521/chapter/1mgq6jipkh92r) 题与正文索引支持日主法背景，但尚未找到独立本逐月分日表，不能认定卷二引玉井与卷十同篇同版本，13ai 358/360/380矛盾未解除。

**月律分野的新候选与原图限制。** [国图NLC892-411999032112-149610第一册](https://commons.wikimedia.org/wiki/File:NLC892-411999032112-149610_新刊合併官板音義評注淵海子平_第1冊.pdf) 37页10.25MB，馆目关联1634，复用13ah同一底本；点击PDF因10,752,340字节限制失败，第13幅公开导航亦失败。 [常先卷一](https://changxianyi.com/guji/yuanhai/wz-five-20260915/v1-015/) l111–116报告PDF13右页月律分野图、子月前十日壬后廿日癸；图页链接未成功取得，不能据该站认定具体刻本字形。[故宫珍本丛刊精选整理本PDF](https://vr-d.com/pdf-file/命理%2F故宫珍本丛刊_精选整理本_渊海子平_徐子平著.pdf) 实读印页32 l1162–1292表格提取，列日、分、半单位以及卯癸长生、酉丁巳长生、子辛长生等无明确日数项目；截图index31/34均因22,006,539字节失败。该本为近现代整理而非古刻原叶；寅丙十七日、甲十六日等提取相加超整月，酉辛二十日七半及亥甲五日分半亦可疑，不据此生成正式分日表。另[同底本卷二继善篇1mjq1695jytde](https://www.shidianguji.com/zh/book/NGJ892411999032112149610/chapter/1mjq1695jytde) l13–42明确月令浅深、日干主本、月藏取用，但寅数提取成曰半/共十九作，与[另一收到文本继善篇](https://sajumania.com/ebook/to01-06/to01-06-02-02.htm) 7.5/7.5/15有异；后者理想合30，与13ai A/B/D不同，原叶未读，保留候选。尤其卷一子月前十日壬后癸而卷二例甲生子月取癸印，没有注明具体日，不能强行推断两段互斥或原作者相同。

**实际影印核读：反对固定分日不是现代发明。** [国图《精选命理约言》NLC416-17jh002578-109774](https://commons.wikimedia.org/wiki/File:NLC416-17jh002578-109774_精選命理約言.pdf) 185页4.26MB，馆目陈素庵原著，民国1934年候选，[影印PDF](https://upload.wikimedia.org/wikipedia/commons/0/0c/NLC416-17jh002578-109774_%E7%B2%BE%E9%81%B8%E5%91%BD%E7%90%86%E7%B4%84%E8%A8%80.pdf) 实际截图index0题名、27–30（印页11–14）成功。印页11首段甲生寅先甲、次丙戊，丙戊透干成象或寅损坏另取；同页看月令法二明确批评分日。印页12直接可见“惟有其氣故論命者必兼取之。惟不能分其位故論命者必以本支為主”及“四時止有三百六十五日。乃每支中諸干皆共三十一日。豈非四時共三百七十二日乎”。此为实际可读字形，机器提取末尾重复“十二日乎”可据本页排除；不是清代原稿物件，不直接将民国编辑层的每字判为陈氏手笔。印页13–14旧例以日、分、钱列子丑寅卯等十二支，且有辛长生、癸长生、丁长生不定日数。可辨子壬十日三分半、癸二十日六分半，辰乙九日三分、癸三日一分、戊十八日六分，亥戊七日三分半、甲七日二分半、壬十六日五分；以十分为一日的候选计量读法，分别30+1=31、30+1=31、30+1=31。书中主张31×12=372，与其365日控制差7日；此为作者批评的机械核实，非现代实测季长或历史各表都采用372。申戊己共七日而未细分是原书另一项反驳。旧例部分笔画与在线转录如寅己/戊、辰论己/季土异读需保留；印页14实见“先論季土”，纠正本PDF提取癸土及[太乙书局电子文本](https://book.taiyi.me/命/命理约言/命理约言-上) l319己土的候选读法，不冒称其他版本同字。未实算图像SHA，不升级正式snapshot。

**历法分旺与月令取格的竞争规则。** 同印页14明确复述立春甲36日、惊蛰后6日乙36日、清明后12日戊18日，四季理想90日。按30日月模型，卯月第1–6日仍甲，辰月第1–12日仍乙；若以此作唯一取格，将与陈氏所举甲生卯月仍取卯刃、辰月先季土后透乙癸的原则冲突。该段实见“命法不同曆法也”。由此支持分离：历法分旺时间表、月支归属、静态藏干、透干取用、格局判定；不能因为共用72/18数值便视作一规则。陈氏主气优先且可因透干/损坏变通，并非只取本气、否定藏干或否定季节深浅。与13ai醉醒子反机械分日有观点共性，不证直接师承。现阶段不 formalize 判断规则，不重开排盘。

**查重与NEXT。** 复用13ai已读Matrix/root（149610及67186为既有研究线索），未完成279片全库正文查重，不宣称新源唯一，不准入来源/图谱；R9增补持靜齋書目/持静斋书目/316243/星學綱目正傳/星学纲目正传/星學正傳/461451/萬曆壬午/玉井奧訣/兩家註解玉井奧訣/苟判禪僧/149610/1mjq1695jytde/精選命理約言/精选命理约言/109774/17jh002578/陳素庵/陳之遴/韋千里/看月令法二/命法不同曆法/三百七十二日/先論季土/壬十日三分半/癸二十日六分半。NEXT：获取月律分野图古刊原页、玉井独立正文及明刊司事表，针对358/380/360与372等分别建证据范围；继续月令取格、透干和用神含义，不因反对分日即裁定流派。R8大ledger更新、R9全库查重和五P0、既有0059/0006/0013、跨文明、金刻及紫微局数未决不关闭；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13ak. 子平真诠月令用神与扶抑用神的版本分层、1776序与1895跋的直接影印核读（2026-11-28）

同一对话续接基线HEAD `2d710edf6f6b16a92618aeb1db82fd9499599b31`、tree `4e66d7fe36ff4052bc7fa47a1d6c321212f92985`，精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项；仍不准R2快路径。沿用13ab六权威blob解析与五P0审阅，1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED；R8/R9未解除。未将前次无原页结论升级。

**作者与传本的证据边界。** [台湾国图06599](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=fb9408725df243e2b356af4a754632f2fDcyODIz0.Q3nxRYwB1wclNB4lueVtIodr2XlfRuLLLL_jI_K6VMM_&page=124&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE2NDQlJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNjQ0JScgKSA1.X_iY_Haa1xYqmmPlIWufewi4l6dC7QlyaBAHwtdeIc0_) l36–53实读：耕寸集，清敬一堂钞本，不分卷一册，1644–1911，版心敬一堂藏书，朱笔圈点，书号/登录号06599；未载作者及具体抄写年份，版框21.5×15.3cm。 [Commons公开数字替身](https://commons.wikimedia.org/wiki/File:NCL-06599_耕寸集.pdf) 103页21.33MB，上载文件03208_1，仅核物件元数据，未核目标原页；一方馆目影像入口有拼图验证，不绕过。 [东里书斋版本说明](https://m.donglishuzhai.net/books/63.html) 提出敬一堂钞写早于1731、耕寸集为真诠前身；为现代推断而非馆方断代，需独立检验堂号存续、纸墨、避讳、文本层次及传本关系，不能据书名或藏书堂号否定沈氏归属，更不能确定明代创制。

**序跋实际原页：不以序年等同刊年。** [NLC416-11jh010455-35296世界图书馆发行本PDF](https://upload.wikimedia.org/wikipedia/commons/f/fe/NLC416-11jh010455-35296_%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE.pdf) 实际截图index3（序3）清楚为乾隆四十一年丙申（1776）胡焜倬雲署款，纠正本PDF自动提取胡煜偉雲；序首电子提取述沈氏手录39篇。 [NLC416-13jh002326-46443第二卷PDF](https://upload.wikimedia.org/wikipedia/commons/d/d5/NLC416-13jh002326-46443_%E6%B7%B5%E6%B5%B7%E5%AD%90%E5%B9%B3_%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE_%E7%AC%AC2%E5%8D%B7.pdf) 截图index5/6（跋1–2）实见李星科报告赵氏所藏抄本45篇、光绪乙未1895报晖草堂署款，并推测此前拟刻未果；index8（后序2）实见光绪六年庚辰1880署年及两钞本45篇与胡序39篇差六、前后分合的解释。1776序中拟刻不等于当年确有印本；1895跋也不证明1776绝无刊本。39/45差6是后序作者所述、并非本轮完整篇章对勘。两个后出印本具体出版年及1895原刻身份仍待核馆目/版权页，不将其当1776或1895实物。既有根EXT-NTL-9900014379-YHZP-TEN-GOD-TABLE为合刊第一卷日干表，第二卷候选NTL-9900014380须另核物件关系；不能把同刊两卷或序跋复制计独立作者证言。

**用神的原页实见及功能分离。** 35296 PDF实际截图index25/26/27（印页17–19），第17页明确财官印食为顺用、煞伤劫刃为逆用，先辨月令格局对象再配全局。第18页具体区分官格佩印与印格用官、财格逢食生与食格生财、偏印格透食与食格逢枭、煞格食制露印与印格逢煞、煞格逢刃与刃格露煞。第18–19页明确木生寅卯可在四柱透干会支另寻用神，仍以月令为主；本印本末句作建禄月刃，46443 l229–234电子提取作建禄月劫，保留异读并待后者原页校勘。不能将月令用神简化为只取本气或只允许月令藏干，亦不能把逆用对象等同现代所谓有益补救元素。第19页明确官格成、财格成、印格成包含财印配置、位置、身强弱及相克条件；这是格局规则中的强弱条件，不证明作者完全拒绝扶抑判断。46443 l428–444收到文本又批评将伤旺扶弱设成固定法，尚待目标原页复核。以上只考据规则语义，不验证贵贱或命运效验。

**后世注释与其他体用理论。** [徐乐吾评注论用神的电子转录](https://www.suanzhun.net/dianji/zipingzhenpingzhu/320.html) 与[中华典藏转录](https://www.diancangwang.cn/xuanxuewushu/32b4b16870fe/5f6907cc2b7a.html) 明确用神可按扶抑、病药、调候、专旺、通关五类取用；现代转录可能混入林注等后加评论，不视为徐氏1936原印已核。 [滴天髓阐微收到文本体用段](https://luckclub.cn/zhongyi/027/013/) 另有提纲为体而喜神为用、提纲食伤财官太旺取其他柱印比，提纲印比太旺取其他柱食伤财官。该段表明扶抑取用并非仅徐氏一人凭空创造，但尚未核任注原始版本及具体年代，不裁直接继承路线。应分别建模为A月令格局对象、B使格局成立的相神/配合、C损害/救应对象、D旺衰或其他全局目标的取用；同一五行/十神可在不同语义下占不同角色，A的七杀可为逆用对象、制杀的食神可作配合或D层候选，二者不互斥。此为研究分类，不是统一古法或新推断引擎；进一步须核相神专章及徐注原印。

**查重与NEXT。** 实读root647，命中既有EXT-CTEXT-ZIPING-ZHENQUAN-PINGZHU-ZAQI及EXT-NTL-9900014379-YHZP-TEN-GOD-TABLE，未查全279片，不宣称新来源唯一；不准入正式来源/图谱，不改算法。R9追加06599/03208_1/耕寸集/敬一堂/35296/NLC416-11jh010455-35296/46443/NLC416-13jh002326-46443/9900014380/報暉草堂/报晖草堂/胡焜/胡煜/倬雲/李星科/光緒乙未/光緒六年庚辰/三十九篇/四十五篇/子平手錄/論用神/論相神緊要/傷旺扶弱/扶抑/病藥/調候/專旺/通關/徐樂吾/任鐵樵。NEXT优先06599耕寸集实际图页、46443论用神和相神目标原页，核1895刻本及1936徐评原印身份，再逐条对照五类用神的定义和实例；13ai/aj月律分日矛盾、其他古叶、R8/R9、五P0及0059/0006/0013保留未决；transmission_impact=NONE（待正式准入），不改正式计数、core或终验。


### 13al. 耕寸集前叶版心实见、两印本相神专章异文及结构性救应的反例复核（2026-11-28）

同一对话基线HEAD `ee51a3efcbdb7e33073409f82534a06fa3a14ee0`、tree `783b2542604a0fcec72ef4009e0288b943688cab`，13ak远端复核，精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项，不准R2快路径。六权威blob未变，复用13ab完整解析与五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED；R8/R9尚未解除。

**耕寸集实际前叶证据。** [NCL06599公开物件](https://commons.wikimedia.org/wiki/File:NCL-06599_耕寸集.pdf)及[第2幅导航](https://commons.wikimedia.org/w/index.php?page=2&title=File%3ANCL-06599_%E8%80%95%E5%AF%B8%E9%9B%86.pdf)实开，原PDF点击因22,371,107字节限制失败；通过公开缩图点击实际看见[第1幅](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/NCL-06599_%E8%80%95%E5%AF%B8%E9%9B%86.pdf/page1-1920px-NCL-06599_%E8%80%95%E5%AF%B8%E9%9B%86.pdf.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=commons.wikimedia.org)与[第2幅](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/NCL-06599_%E8%80%95%E5%AF%B8%E9%9B%86.pdf/page2-1920px-NCL-06599_%E8%80%95%E5%AF%B8%E9%9B%86.pdf.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=commons.wikimedia.org)。第1幅首题论十干十二支，正文以天地一气及阴阳四象起论，左版心实见子平真詮、敬一堂；第2幅延续甲乙与寅卯之阴阳辨析，左版心亦见子平真詮。此为目录称耕寸集而内部题名子平真诠的直接物件证据，不只是现代博客报告，强支持同一文本传统的候选关系；尚不证明完整同文、直接祖本、抄写时间或作者。第3幅导航可开未读图，第20幅导航及推测22/26幅缩图失败，目标相神章尚未定位，未核全103幅，未实算图像SHA，不升级正式snapshot。东里书斋另述2003拍卖两册及青囊序句解版心，与06599一册不是已证同物；仍待一方拍卖原目录，不采其明抄本称谓为既定断代。

**两印本实际逐字对照而非电子转录投票。** [35296世界图书馆本PDF](https://upload.wikimedia.org/wikipedia/commons/f/fe/NLC416-11jh010455-35296_%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE.pdf) 截图index38–40即印页30–32；[46443合刊第二卷PDF](https://upload.wikimedia.org/wikipedia/commons/d/d5/NLC416-13jh002326-46443_%E6%B7%B5%E6%B5%B7%E5%AD%90%E5%B9%B3_%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE_%E7%AC%AC2%E5%8D%B7.pdf) 现无可读文本层，实际截图index23/25/27/31/32/33=印页11/13/15/19/20/21。相神专章对照：35296 p30“財旺生官則官為用官為相”，46443 p19“財旺生官則財為用官為相”；35296 p31“庚生甲月透水”，46443 p19“庚生申月透癸”；35296 p31“相生有傷”，46443 p20“相神有傷”；35296 p32透乙則用月刃，46443 p20作月劫。35296 p31亦有財逢月劫/轉劫，不能依其PDF提取误作刃。46443 p20较35296 p31更清楚地保留两条相伤例的结论，前者分别明言癸水、己土之相伤；后者有相伤文，但字词残讹/句法不同。上述为所见印本实印差异，不归责沈氏原稿或现代OCR；特别甲并非月支合法字符，且申与子辰构成三合，申为极强的语义校勘候选。財为用/官为相较官/官符合上下文财格与官格角色互换；仍保留两印本原读和未核早期抄本边界。东里书斋相神章3728搜索提取也标水/癸异读，正文直开502；不据其现代校本代替06599相神原页。

**相神为结构角色而非固定十神身份。** 两印本均以格局依赖之字定义相神，包含财生官、官成财格、食制煞，兼有合去妨碍因素及支会成局的用法。工具实际重放五组正例的关系组件：甲酉辛正官、丁伤官、壬偏印，丁壬为五合；戊子癸正财、甲七杀、己劫财，甲己合；乙酉辛七杀、丁食神、癸偏印、戊正财，戊癸合；癸亥丙正财、壬劫财，亥卯未为木局支组候选；庚申癸伤官，申子辰为水局支组候选（35296仅说水，不强定阴阳）。五例均可识别局部关系，但不证明整盘合化条件、格局一定成立或结果效验。另两反例：甲酉官格以癸正印制丁伤官，再见戊偏财与癸合；丁酉辛偏财、癸七杀、己食神制癸，再见甲正印与己合。实际核五对干合（丁壬、甲己、戊癸及两反例癸戊、己甲）5/5属固定五合；三合支组2/2相符；甲月不合法/申月合法。此说明同一合关系在救应或破坏原相神时功能相反，不能给十神或干合预置永久吉凶。古书“合去”与现代合化成功是不同判定，不默认一合即消失；案例省略其他柱，不能冒充完整命盘验算。46443 p20–21杂气例另明示透一取一、兼透兼用、透与会并用以及有情/无情转换；非“每盘只能有一个用神”的普遍机械规则。

**研究分类修订及边界。** 13ak A格局对象、B格局配合、C救应、D全局取用分类获得具体文例支持；本轮将B/C视为可能重叠的角色维度，救应之字可以成为格局所依赖的相神，不强行排斥。相神自身也可被克合而失其作用；记录作用对象、条件与冲突，而非增加静态十神类别。喜神/忌神在行运与原局不同场景的定义尚待原文独立复核，不以相神必等于喜神或扶抑用神。只作历史语义和局部关系复核，非正式断命引擎，无排盘缺陷或算法重开。

**查重与NEXT。** 复用13ak已读root及物件定位，不宣称279片全库查重完成；R9继续保留06599/03208_1/35296/46443/9900014380/耕寸集/敬一堂/青囊序句解/論相神緊要/官為用官為相/財為用官為相/庚生甲月/庚生申月/透水洩氣/透癸洩氣/相生有傷/相神有傷/論雜氣如何取用/3728/癸水之相傷/己土之相傷/相神之緊要。未准入新正式来源或边，R8/R9、五P0、0059/0006/0013及其他未决原页不关闭。NEXT：优先核06599相神章和末叶题记、1895报晖堂原刊、徐乐吾评注原印，再对比行运喜忌、格局成败救应及四吉神破格/四凶神成格，保留跨文明和紫微独立主线。transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13am. 四吉四凶的条件性角色、行运成格变格和干支异用的原页对照（2026-11-28）

同一对话续接基线HEAD `b4159db368de6223a15eaeab82a4eec1752346a1`、tree `baea6e4f71f53d62641edeb6ce9dda8d2c91f475`，13al远端复核，精确HEAD Actions 20项19 success、1 in_progress，无verify-research-omission-continuity专项；不准R2快路径。六权威输入未改，复用13ab完整解析与五P0审阅；1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED。R8/R9未解除。

**直接影印核读与既有物件复用。** 实际核[国图NLC416-11jh010455-35296](https://upload.wikimedia.org/wikipedia/commons/f/fe/NLC416-11jh010455-35296_%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE.pdf) PDF索引43–46（印页35–38）及55–60（印页47–52），共10页，非整书逐页核验。印页36末起四吉神章、37同时载四吉与四凶；后者章题为论四凶能成格，正文仍称四凶神，不擅统一题名。印页47章题实作论行动、正文多行动/动，49则作论行运成格变格，保留实印运/动差异，不归责作者。[另一合刊NTL-9900014380](https://upload.wikimedia.org/wikipedia/commons/e/e9/NTL-9900014380_%E6%B7%B5%E6%B5%B7%E5%AD%90%E5%B9%B3%E5%AD%90%E5%B9%B3%E7%9C%9F%E8%A9%AE_v.2.pdf) 实开，全文find財官印食及何為成格未中；该结果不证明缺篇，未定位目标原页，不作本轮第二印本校勘。35296图像SHA未实算，不更新正式snapshot，不重复物件计数。

**四吉四凶非无条件判断。** 印页37：财官印食虽称吉神，仍列食神带煞而财增煞、春木火旺而见官、煞逢食制而印夺食、财旺生官而食克官四种破格语境；煞伤枭刃虽称凶神，仍列印根轻而煞助印、财逢劫而伤可解、食带煞而枭得用、财逢劫而煞可解四种成格语境。后两段不可删掉身根/已存格局/其他条件而简化为单一生克表。既有13ak/13al的格局对象、配合、救应、全局取用为功能维度，不是十神类别增删。特别印在官格制伤可能为救应，在食制煞格却可能损食；财在生官结构可助格，在食制煞结构可能反增煞。此为文献所陈述的判断理论，不验证现实吉凶。

**同一字、同元素、同关系集合均不足以确定功能。** 印页38论生克先后：甲用酉官，丁伤官与戊偏财均透，丁先戊后及戊先丁在时，文中判为不同结构；工具验证两顺序天干多重集相同、排列不同。这仅支持古书明确考虑柱位次序，不据此建立统一邻接/距离数值或验证晚年断语。印页48：丁生亥月年透壬官，行丙与行丁虽均火，前者帮身，后者与壬合；丙生子月亥年，干丙丁可助身，支巳午却分别冲亥子；甲酉官弱，申酉支可作植根，而庚辛干有混煞重官之说。印页51明确丁干与午支不等价，午兼藏丁己并讨论会寅戌后的不同作用；不把支内成分直接等于透干。由此按身份、柱位、显藏、原局关系、目标层新增关系及先决条件分别记录。四组冲及会合是否解除/转化另依原文条件，不擅将“会而动”认定必然合化。

**行运并非把原局重排。** 印页47–49定义喜为助原局所喜、忌为逆施所忌，并举似喜实忌（官逢印运而命中有合）、似忌实喜（官逢伤运而原命透印）；冲的轻重、位置、既有会合均有另列。印页49–50列丁生辰月透壬官，运申/子会水为成格候选，乙生辰已有申/子会印而运透壬癸；丁辰透壬而运戊透辰伤官为变格，若命有甲又可不忌；壬亥透己官、运卯未会木转伤，命有庚辛则可能救应。保留申子/卯未为原书缩写条件，不能将同一大运地支同时取两支或默认命局已具另一支；原书未给完整八字，机械复核只及局部关系。印页51–52透清章举甲酉官、原局辰未遇戊运，午未遇丁运；原局与运合成支组亦可作透清，月令所藏透出与其他支不同。文中五年层为历史判断时段，不自动重写现行大运10年结构、原局藏干或目标层十神事实。

**机械复核及额外校勘防火墙。** 工具实际核十神关系：丁日壬官、戊伤、甲印、丙劫、丁比；甲日辛官、庚煞、丁伤、戊偏财；丙日丙比丁劫；壬日己官甲食庚偏印辛正印；癸日戊官己煞。实际11项原子结构控制全部相符：丁壬合/丙壬非合、巳亥/子午/卯酉/辰戌冲、申子辰及亥卯未支组、午未均含丁、辰含戊而不含壬、酉藏辛。辰透壬为原局干存在而非辰中壬直接透出；须区分同元素癸及原局另根、不能冒称现行精确透干。印页52甲日辰未遇戊之旧文也不能直接等同精确透干（未藏己而非戊）；后续核财类宽泛透清与精确同字的区别，保留竞争解释。本轮11/11仅为上述固定关系的重放，不是十一盘预测正确或成格判定已验证。印页35–36又明论四墓刑冲非必开库；举丁辰透壬遇戌冲可能伤官作用，癸辰透戊遇戌土同类有不破格解释，冲事实与角色评估应分离。无运行时算法缺陷，不重开core或进入AI解盘。

**查重与NEXT。** 沿用13ak/13al物件查重记录，未重新全查279片，不宣称新来源唯一。R9续存35296/9900014380/論四吉神能破格/論四凶能成格/論生剋先後分吉凶/論行動/論行運成格變格/論喜忌支干有別/論支中喜忌逢運透清/官逢印運/官逢傷運/丁生亥月/丁生辰月/壬生亥月/甲用酉官/透清/四墓刑沖等术语及页界；未准入新正式来源/边，不修改语义状态。NEXT优先《耕寸集》相应目标叶、另印本对照及徐乐吾评注原印，重点核透清的同字/同类差别及位置先后；按整体广度路线再回顾两体系历史覆盖缺口，勿无限延展同一局部流派。R8/R9、五P0、0059/0006/0013、其他历史/跨文明未决保留OPEN；transmission_impact=NONE（待正式准入），不改正式统计、core或终验。


### 13an. 双史纲覆盖复盘与全库查重恢复：把追加检查点重新接回正式治理（2026-11-28）

基线HEAD `d9d6f2aec35c4c9ca095b99d21915c37e0e02526`、tree `fac3634f9858e2074d915a3ae87aae1d0dbdc5ab`，精确HEAD 20项Actions 19 success、1 in_progress；无verify-research-omission-continuity专项。重新实读R1/R2、广度路线，核对真实docs tree与恢复视图六项绑定均相符，但因无精确HEAD专项通过，仍依R1复用同一对话13ab的权威完整解析，不假称快路径。正式state1.1587.0，Matrix222/222，root647+852=1499/279片，图819/581，59 OPEN五P0，core CLOSED。此前大量检查点仅改研究markdown，未触发专项（实读workflow路径过滤器确认），是R9停滞的重要执行原因；R8正式风险台账仍待发布，不以此次查重请求冒充解除。

**旧查询结果再验证及新请求。** 旧请求15FF-R7-yavanajataka-dating-and-textual-witnesses的原始提交8ac248dcf70649cff9a732832bb49546b46ec5a8、[run46007149769](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46007149769)、job140533070997实际成功；本轮从真实job日志重新领取，确认request e26b9fc5901b4e44f64ace37fe4d1ab2bc2c802f、manifest 46a75cadb4940cf265fb302f0e911fa646d50253、checkpoint TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127、scope ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY、280文件1499记录、20词各0命中、truncated=false、PASS，与已有保全记录一致。不是新发现或整个新研究队列无重复。现依R2.1同一检查点原子替换固定查询请求，24个词优先覆盖敦煌汉藏/回鹘、金元命书、清民国原页及南印度线索；保持当前正式checkpoint ID与manifest不变。请求为有限字面词，不覆盖13a–13am全部候选异名及语义去重；新查询结果未领取前不得准入、不得宣称零命中，下一轮必须读精确提交专项CI日志与命中记录。旧查询历史由Git及既有保全记录留存。

**双史纲实际回读后的覆盖分层。** 现有Atlas 15FF-Q已定位222 Matrix ID，紫微78/四柱60规则节点具有80/69条PASSAGE见证关系，第三门槛为核心规则骨架具备，不等同原刻证齐；第四门槛11条SOURCE_INSUFFICIENT独立入口尚未完全核定。15FF-R7以后增加大量限域检查点而未正式准入。新增导航：13x–13ac为先秦至敦煌的纳音、五姓、汉藏传播及编码对照，13ad–13ah为宋金元禄命、四注、年日锚点，13ai–13aj为人元司事与历法/命法，13ak–13am为清民国格局用神、相神及动态取用。均保留现有证据等级与原页缺口。紫微史纲的明前术式独立锚点、十四主星和方盘地域路线不能由八字纳音/三元补证替代；两条主线不可合并。优先回到15FF-R7上游方盘及技术中介证据，另行核紫微五行局、安星、宫位输入的历史锚点；不要再无限扩张局部用神细节。

**前次增量纠偏。** 回读四柱史纲14A/14B及原研究14B（blob2af98532986a07abf7eba23c5cfa61f1d540ac09），2026-11-18已读06599数字前4页。13al前2页不是首次取得此物件图像，真正新增的仅是这两页版心“子平真詮”的明确读法及后出的两印本相神异文；保留13al原记录，拒绝重复计物件/新增页数或独立文本票数。13aj精选命理约言也已有13ZR书目/版本层；新增只是所指目标页及反分日数字核读，非新书。检查点追加是防遗漏，不是完成正式准入；此前工作对整体现有覆盖回查不足，本轮明确修正，减少重复访问。

**下一步优先级（未关闭风险）。** 先领取本次24词精确全库查重并读命中项，处理明确可判的同物及候选证据；再继续R8正式台账可行发布方案、Q不足项交叉核对；研究上回到Iyer 1885 p6、EAP1294/2/33及更早可定年方盘，区分图式、黄道/宿度、安星输入与传播链。保留5 P0、0059/0006/0013，及新增358/360/380、版本异文候选。R2试点的有限投影仍有效，但每轮触发有效专项和领取查询是实际待修复环节。本轮不改权威六输入、不准入来源/边、不改变正式统计、core或终验；transmission_impact=NONE。


### 13ao. 全库查询真实结果、三件旧来源复用与R8待发布事务的查询绑定修复（2026-11-28）

基线HEAD `fd8c5c3993f6ccfa01617a63004e7eae32019bee`、tree `81ff13d3eece2ad1a914b211710065df874451a4`；精确HEAD Actions 21项，19 success、1 in_progress、1 failure。失败为[verify-research-omission-continuity run46102243837](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46102243837)，job140847055575。实际读取完整目标日志：来源门禁及request执行成功，但其后test_pending_r8_admission_replays_existing_full_gates报ValueError: stale pinned input: docs/PROJECT-REGISTRY-QUERY-R2.json。因此不能把中间查询PASS当专项CI通过，R2快路径不启用。此为13an改变查询文件时遗漏待发布事务依赖的真实执行缺陷，优先修复而不转入新史料族。

**查询结果保全（中间步骤实测，整体CI失败，待修复后重跑）。** query_id=15FF-R7-cross-period-primary-witnesses-20261128；checkpoint=TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127；request blob=6191233a1e58797456e5266f34528f5232bd0ac6；manifest blob=46a75cadb4940cf265fb302f0e911fa646d50253；验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190；scope ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY；files280/records1499、matching_files4、truncated=false。24词逐项：06581=1、敬一堂=1、NLC416-11jh010455-35296=1、NLC416-17jh002578-109774=1，其他20词均0（实际请求文件及原日志可复核）。零字面命中不证明无异名/同物登记。

**四个命中全部读取并消歧。** ①13ZR分片86b8c68c0bb07ba69356fa2e0bfc59d54df066d3，EXT-TIANWEN-13ZR-NLC416-JINGXUAN-MINGLI-YUEYAN-1935，已核该同一物件PDF p184版权页1935第三版；13aj所称1934年候选不能当本件版年，纠正为1935第三版（初版日期仍分离）。13aj印页11–14仅是旧源目标页补读。②14A分片edd639092ff8a5fea7b9575bbc0e9dd38a342b2f，EXT-TIANWEN-14A-NCL06599-GENGCUNJI-QING-MS，同一06599物件；13al前两页属复核与版心补读，延续13an纠偏。③15BD分片780f16358cd8dded7ce3e527a63ff04a9afd6df4，EXT-TIANWEN-15BD-NLC416-ZIPING-ZHENQUAN-HU-1776-RECEIVED-IMAGE，35296同一数字印本及旧序1776/39篇已登记；13ak旧序不是新物件/独立早期证言，新增仅为具体正文与其他版异文比较。④15DH分片727629df90ab505ff4f3ec33ecae7aefc11ae09d，“06581”实际位于页6图像SHA256 0e06581ace96a120c24cfcdec299b037c781e2b73b264b9d39cf51c1ad3fca81，非台湾馆号；排除本条字面假阳性，不宣称06581候选已全语义查重。

**修复措施与边界。** 实读tests/test_project_context_r2.py及scripts/prepare-tianwen-r8-admission.py（原blob bf6ba9033d16fcd72bfde1ec85977b4daa8cc9d8）。真实树核验六权威输入及R8六来源预备分片9c11f0d0b4229ca899526b9e8b9dd9b21e6a5e9d均仍符合旧PINS；唯一改变为QUERY从e26b9fc5901b4e44f64ace37fe4d1ab2bc2c802f到6191233a1e58797456e5266f34528f5232bd0ac6。新请求沿用原checkpoint和manifest，R8准入事务的六来源、scope、旧三轮成功日志、版本及全部其他输入不变；准备后的新checkpoint仍应令旧查询STALE_CHECKPOINT。因此只显式更新这一固定pin，保留严格全输入校验和完整隔离overlay测试，不跳过测试、不放宽校验、不伪造PASS。旧请求及实际结果由Git和原检查点保留。修复提交后须取得精确HEAD专项CI并复核真实请求输出方能恢复通过；本轮未本地执行Python测试，真实测试以远端CI为准。

**R8发布与后续。** 真实ledger blob仍4,070,463字节、state1,776,127字节；此前巨量权威文件传输阻塞尚未解除，本轮仅修复待发布事务的查询依赖，不把预备分片当正式准入。正式1.1587.0、1499来源/279分片、222/222、图819/581、59 OPEN五P0、core CLOSED保持不变。下一轮先查专项结果，若通过再研究真实R8原子发布可行路径，避免新查询再次造成待发布事务失配；跨文明源流研究仍按13an优先序，不宣称第一阶段终验。


**13ao续：专项触发依赖补齐。** 查询pin修复已发布于440de47573be8251c9afc256d9ccbd0fa4f380ff并回读；再次审阅现行workflow发现R8准备脚本及待准入分片未列入push paths，故该提交自身不能保证触发专项。增加这两个精确路径，不改变触发分支、权限、执行步骤、超时、测试或其他门禁。此为已有测试依赖的最小补齐，不创建新workflow，不扩大研究准入，不声称CI已通过。后续以本次提交的精确HEAD专项运行、完整R8 overlay测试和全库查询复验为准。


### 13ap. 专项CI恢复通过、R8发布边界及喀拉拉17世纪命书的新增馆目（2026-11-28）

基线HEAD `9628a843c837763df6431390e73c508e8576edc1`、tree `d0864ef732d9ec75a8245486f0a74c9ebfb5a04b`；[专项CI run46102558990](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46102558990) job140848049617实际成功，62项遗漏风险测试及9项R2测试通过。最后复查21项Actions 20 success、1 clean-training-system in_progress；无已知失败，六权威绑定6/6，五P0逐项保持未决，1.1587.0、1499来源/279片、222/222、819/581、59 OPEN、core CLOSED。新请求15FF-R7-cross-period-primary-witnesses-20261128（blob6191233a1e58797456e5266f34528f5232bd0ac6，manifest46a75cadb4940cf265fb302f0e911fa646d50253）在成功job重新执行：ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，280文件1499记录、四命中、truncated=false、PASS，逐词及路径与13ao完全一致；复用四文件消歧，不作新一轮语义去重。此次确认此前只到中间步骤的查询已经获完整专项成功。现行R8 prepare blob098cc05e0cba8fe89876763cac27fc3154bd89a3，日志 TIANWEN_R8_PREPARED_REPLAY=PASS_PREPARED_NOT_PUBLISHED，state、registry、omission、R2 verify均PASS，request=预期STALE_CHECKPOINT。候选7个文件日志blob/字节：state c4e1d8f81d75f764c10ddb335f27c851cacd6e1c/1804737；ledger 7f9799d56bfe3e3f5265ae55fc7488b0c4b622bb/4076303；manifest a3931ce82103490efb1ef6f6cda740cc5f839be1/183859；view 33a4235957bc1edc6a255c2c691e78bfa3b7f4d1/4907；batch 26d825a4d4badfa8f22085a963a5132dc2432cf0/504031；outline 322e63f69d51e04f868b826ddcb9829cf9519091/152535；atlas d6c3c46940df6c2c28536e7fd180f5d5ad1e5969/239783。这些仅为CI本地候选计算值，不声称GitHub对象已存在；batch变化后应重新生成候选。实际再次尝试容器getent/git ls-remote，github.com无法解析；连接器没有接受局部补丁/远端执行Git写入的接口，既往4MB create_blob及inline tree失败已记录，不再无效重试，不增加CI写权限/自动提交，不改台账结构或删历史。R8正式发布仍阻塞；保留已验证准备脚本和常规checkout发布入口。现将现有prepare实际读取/追加的BATCH/OUTLINE/ATLAS三个精确路径补入同一专项push paths，避免普通检查点提交导致精确HEAD专项缺失；原分支/权限/测试/执行命令不变，不新增workflow。下一轮确认本次专项真实结果，不以本段推定PASS。

**研究去重纠偏。** 实读既有12z/13h/13i/13j：EAP1320/1/38（18世纪）、TVA_BOK_0047215的1885译本同版著录、Gansten2020关于北/东印度图式的版本分组、IFP Assam三件目录均已记录，本轮仅重核访问状态及原有结论，不计新覆盖。EAP1320/1/38项目图像入口要求JS/验证；Wellcome afmgm695亦要求验证，Commons b2488442x整PDF截图因16,472,556字节超限、page26导航失败；原印页6已在文本提取中明列12黄道区固定图格与守护星，仍未直接目验图页。Gansten导言截图403，同一作品不同版本的北/东式及混用依然只作学术校勘报告。应先查已有检查点，再追新架号；不重复计证或多轮搜索同一入口。

**本轮真正新增的单件馆目。** [BL EAP1320/1/2](https://searcharchives.bl.uk/catalog/040-004318720) l23–43、59–97：目录题jaātakaśaāsataraṃ、命书与占星数学计算，1600–1699，梵语、Malayalam字形，127有字贝叶+3空叶、不完整/受损，268 TIFF，MRPC EAP1320/KP15，ARK vdc_100160187358.0x000001，2020发现于Kunnathur Padijaredathmana、Cherppu、Thrissur、Kerala。单件目录断代为17世纪，比12z的KP46世纪范围早；实际项目入口返回JS验证，不绕过，不能确认方盘或具体算法。 [EAP1320/1/13](https://searcharchives.bl.uk/catalog/040-004318731) l23–36、53–91：18世纪，57页116 TIFF，梵语/Malayalam字形，数学、命书、黄道题材，MRPC EAP1320/MRPC/KP13，ARK vdc_100160187372.0x000001；图像入口未成功。 [EAP1320/1/39](https://searcharchives.bl.uk/catalog/040-004318757) l23–40、56–94：18世纪30页60 TIFF，梵语/Malayalam字形，KP47，ARK vdc_100160187408.0x000001；馆目报告叶错位，与KP46不同记录/物件，但均在同一家藏集合，不证独立术式。均为第一方单件目录候选，未见图、未核年代依据，不能以图像总数作物件数或图式证据。未完成对这些新架号及异名的全库查重；不改变现有QUERY pin直至R8发布方案确定。R9追加EAP1320/1/2/EAP1320-1-2/040-004318720/KP15/vdc_100160187358/jaātakaśaāsataraṃ/Jātakaśāstra/EAP1320/1/13/EAP1320-1-13/040-004318731/KP13/vdc_100160187372/EAP1320/1/39/EAP1320-1-39/040-004318757/KP47/vdc_100160187408。NEXT：继续合规可见的印度地区图式与中亚传播原页，优先不同公开入口或已知可目验物件，不在同一被阻路径空转；保留R8/R9、五P0、0059/0006/0013和Q不足项，不新增正式来源/边，不裁传承、core CLOSED、不终验。


### 13aq. 伊斯兰历867年阿拉伯占星原叶及抄手讹误声明、粟特七曜词汇桥梁的独立补证（2026-11-28）

基线HEAD `964e0d6dff424ce6bfd1a5176a6f674b71ce29a2`、tree `ed85a7016f04400392448edeecf97a24e10cd03e`；精确HEAD 21 Actions 20 success、1 in_progress，无失败。专项[run46102896712](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46102896712) job140849120297实际成功，62项遗漏测试、9项R2测试通过，R8候选PASS_PREPARED_NOT_PUBLISHED、四权威门禁PASS及request预期STALE_CHECKPOINT；六绑定实核6/6，五P0维持原状。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。普通检查点路径已触发专项，验证13ap修复有效。本轮不再无效重传4MB台账，不修改R8 pin或QUERY，仍未正式发布。

**先纠正重复研究，再补新的对照层。** 回读13k/13l已实际目验[Yano 2016, Micrologus XXIV pp457–474](https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_2016_page457-474.pdf) TD2方图，本轮截图index0/2/3只新增p460表1的具体控制：九个列项按巨蟹为第一、每星座递进一位重算，7/9相符，处女表作II而应III、天秤表作III而应IV；这是现代论文表格内在坐标异文，不是已核古抄本错字。保留印本实列，不静默修订。p459图是1908影印p51的再复制，非新取得古图；TD1/DH/TD2水星位置的既有13l结论复用。另实际核[Anklesaria1956译文第V A章](https://www.avesta.org/mp/grb1.htm) l284–300：巨蟹19度升位、十二领域、双鱼同载金水、双子龙首与射手龙尾；文本与Yano表中水星处女的差异属于已记录的图文竞争，不宣称初发现。该表若按整座宫模型计算，处女第三、天秤第四；不据此裁定巨蟹19度起每30度宫或整座宫争议。译文另列水星1860分、金星2831分的太阳距角，作为古典数值传文不当现代精密天文常数。 [Cereti Iranica Pahlavi literature](https://www.iranicaonline.org/articles/middle-persian/pahlavi-literature/) l59–72复核长短本/抄本与现代刊行年代，不覆盖13l的纪元差20年及谱系未决。CiNii BA6241064X等旧目录不重登记。

**真正新增的物件候选与两幅原叶实见。** [BL Or 5591/Qatar Digital Library合集](https://www.qdl.qa/en/archive/81055/vdc_100099023112.0x000001) l745–775、778–905为同一抄册，馆目赋抄手ʿAbd Allāh ibn al-Ṣāḥib Nūr al-Dīn al-Jazarī al-Masīḥī，伊斯兰历867/公历1462–1463，北伊拉克相关基督徒身份为馆方依称号判断，不据此推断其为中国传播者。214叶、440图为不同计量单位。单件子目将黄道十二座（burūj，ff23v–50r）、行星入十二人事宫（buyūt，ff122r–135v）、两交点（ff110v–113r）、月宿（ff3r–18r）、七曜旺陷（ff18v–19r）、占星表图（ff185r–211v）明确分列；证明同一15世纪阿文抄册目录具有这些技术分章，不能把目录当全章原文。实际访问[七曜旺陷f18v](https://qdl.qa/en/archive/81055/vdc_100151225647.0x00002e)与[f19r](https://qdl.qa/en/archive/81055/vdc_100151225647.0x00002f)并点击馆方公开IIIF图像成功，图号Or 5591_0045.jp2、0046.jp2，1200像素渲染，Public Domain；[f18v图](https://iiif.qdl.qa/iiif/images/81055/vdc_100099023112.0x000001/Or%205591_0045.jp2/full/!1200,1200/0/default.jpg)、[f19r图](https://iiif.qdl.qa/iiif/images/81055/vdc_100099023112.0x000001/Or%205591_0046.jp2/full/!1200,1200/0/default.jpg)。18v朱书Hermes署名、太阳/月/火星/水星栏目及角度可见；馆方转录开篇太阳在白羊十五度（数字带!疑点），不能擅改为后世通常十九度。未全面释读七曜全表。19r实际见跋与阿文年号行，馆方转录l86–105明确八百六十七年、抄自笔迹不佳的底本、请读者纠误。图像见证为同一阿文抄册两叶，不是两个独立证人；抄年不等同赫尔墨斯原作年代，题署不证明历史人物作者身份。未实算图像hash，不升级正式snapshot。f185r子页403，未见占星图形；下一步利用馆方公开IIIF而非整本PDF，核ff122r及表图，区分占星方图、符箓方格及其他表格。

**新增粟特词汇研究路线，区分实见与语言重构。** [Iranica HAFTA](https://www.iranicaonline.org/articles/hafta-week-history-of-the-weeky-calendar-in-iran-1/) l44–94（现代语言史研究）列七曜星期的粟特语mīr/māx/wanxān/tīr/urmazd/nāxī∂/kēwān以及汉语、回鹘语音译比较。特别作者明确水曜tīr、金曜nāxī∂作为星期名未在所举粟特文本中直接见到，而由汉、回鹘借词支持；不作七个粟特原写卷逐项均实见。作者还引781长安景教碑星期词、764杨氏记录，具体汉字、碑文原拓和版本需核；与已读12c Mak 2023宿曜双传本互补，非独立原始票数。HAFTA把比鲁尼Ketāb al-tafhim旁括973（出生年），不照抄作成书年。 [Iranica PLANETS](https://www.iranicaonline.org/articles/planets/)同为现代研究，保留摩尼教社群媒介的历史假说，不能用七曜词汇传播直接证明紫微十四主星、五行局或现代八字同源。可继续追Henning1945 Manichean Fasts的原刊与残卷、M5569/M4573、景教碑纪日及敦煌九十世纪历日实物。

**查重及NEXT。** 已查旧checkpoint及root647对Or 5591/vdc_100099023112/al-Jazarī/HAFTA/mīr/wanxān/Müller/Chavannes/Pelliot chinois 3884均无字面命中，但279片未为这些新词全查，不能断新源唯一。R9追加Or 5591/Or5591/vdc_100099023112/vdc_100144149585/vdc_100151225647/vdc_100151225648/0045.jp2/0046.jp2/al-Jazarī/al-Masīḥī/HAFTA/Manichean Fasts/M5569/M4573/mīr/māx/wanxān/urmazd/nāxī∂/kēwān/Chavannes/Pelliot/Yan-king-fu/曜森文/景教碑/赫爾墨斯/七曜旺陷。后续优先直接核Or5591表图与十二宫章、实际可见粟特七曜历日原件；保持与中国早期宫星机制及南印度原图的独立性。既有R8/R9、Q不足项、0059/0006/0013、五P0及其他未决不关闭，不准入新来源或边，transmission_impact=NONE，不重开core、不终验。


### 13ar. Or 5591原叶的十二座四元素表、行星方阵及十二宫用途分离（2026-11-28）

基线HEAD `e517554ca4de94e32a789bdd2481bd4f1a3aad9d`、tree `b87937028de47bbde54de29fdc4154db9e9ffce8`；六绑定6/6，精确HEAD 21 Actions 20 success、1 clean-training-system in_progress，无已知失败。专项[run46103429215](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46103429215) job140850765244实读成功日志：62项遗漏测试、9项R2测试；R8 PASS_PREPARED_NOT_PUBLISHED，四权威门禁PASS及request预期STALE_CHECKPOINT。正式状态1.1587.0，1499来源/279片、222/222、819/581、59 OPEN五P0；R8大对象写入阻碍仍在，不重复无效写入；本轮只追加原检查点候选证据，不修改权威六输入、QUERY或语义版本。

**原叶定类，不以方形认命盘。** 实际打开馆方[表图子目](https://www.qdl.qa/archive/81055/vdc_100144149585.0x000016) l151–195，其37项材料属同一1462–1463抄册，不是37件独立见证。馆目将黄道四元素、七曜本垣、黄道十二分、行星数字方阵、月宿、择时与交食等分开。实际目验如下三张公开IIIF渲染（非native-resolution全面校勘；未实算图像SHA，不更新正式snapshot）：
- [f204v馆页](https://www.qdl.qa/en/archive/81055/vdc_100151225649.0x000012)，[0417.jp2渲染](https://iiif.qdl.qa/iiif/images/81055/vdc_100099023112.0x000001/Or%205591_0417.jp2/full/!1200,1200/0/default.jpg)。上部3列×4行矩形全填格（无空心中央），右至左按每行读取：白羊/狮子/射手=火，金牛/处女/摩羯=土，双子/天秤/水瓶=气，巨蟹/天蝎/双鱼=水；图中末格墨污，双鱼据可见الحوت残字与同叶表下词/常规顺序作暂读。12项按黄道序号i=0…11、元素分组i mod 4重放与所见排列相容；这是现代形式化复核，不是抄本显式模运算算法。表下另列七曜守护座（馆称houses of seven planets，此语境为本垣/守护座候选，不能与十二人事宫同译同义），可见水星与处女、双子及月亮与巨蟹等，字有修补/污损，暂不全量转录。此格是星座性质分类表，不是出生时刻确定的宫盘。
- [f208v馆页](https://www.qdl.qa/en/archive/81055/vdc_100151225649.0x00001a)，[0425.jp2渲染](https://iiif.qdl.qa/iiif/images/81055/vdc_100099023112.0x000001/Or%205591_0425.jp2/full/!1200,1200/0/default.jpg)：实见多组不同尺寸数字方阵、朱线框、表头أوفاق及行星字样。右上4×4方阵可见，阿拉伯数字异形与墨迹有歧义，未完成逐格释读，故不作34和数或方阵规则裁决；保留仅图形与馆目用途级证据。馆目明确为行星旺位刻写用方阵，而非命盘。
- [f209r馆页](https://www.qdl.qa/en/archive/81055/vdc_100151225649.0x00001b)，[0426.jp2渲染](https://iiif.qdl.qa/iiif/images/81055/vdc_100099023112.0x000001/Or%205591_0426.jp2/full/!1200,1200/0/default.jpg)：上部朱书黄道分12，下列三行各四座，阿文黄道名可见；下部另有朱框数字表。没有据此认为十二座排列等同十二人事宫。三叶同抄本，三张图像仅增加同件原叶覆盖。

**十二宫章的技术作用域。** [馆方独立子目ff122r–135v](https://qdl.qa/en/archive/81055/vdc_100144149585.0x00000f) l106–138，原书内部编号12，分别按土木火日金水月七曜讨论入十二宫；首段土星处于上升位时涉及国王、臣民、农业与世情，末段月亮第十二位涉及地方、敌人与疾病。此为馆方提供的首尾阿文转录，所举用法包含世俗/国家占星，不能直接称为个人出生十二宫。f122r[馆页](https://qdl.qa/en/archive/81055/vdc_100151225648.0x000035)实开，0252.jp2高分辨率渲染请求失败，未目验，保留目录/转录级；不宣称全章只用于国家占星。与f204v的守护座是不同机械角色；紫微十四主星、命宫安法、五行局等仍须独立机制与历史中介证据。馆方另指出本卷多表见于较早Oxford Bodleian MS. Bodl. Or. 133 Kitāb al-bulhān ff50v–74r，给出[数字页入口](https://digital.bodleian.ox.ac.uk/objects/5c9da286-6a02-406c-b990-0896b8ddbbb0/surfaces/1148ffc8-d7d7-4f6a-89e8-dbe1dc442636/)，本轮实开失败；仅馆方比较线索，不判定同表或直接抄袭。合集通用日期字段存在867 CE标签与描述/子目867 AH冲突，采用明确抄跋及子目AH而非通用字段，不另计九世纪实物。

**查重、遗留与NEXT。** 精确读取原检查点，Bodl. Or. 133/Kitāb al-bulhān/0417.jp2/0425.jp2此前未命中；非279片全库阴性，不准入来源。R9追加 vdc_100144149585.0x00000f/vdc_100151225648.0x000035/vdc_100151225649.0x000012/vdc_100151225649.0x00001a/vdc_100151225649.0x00001b/0252.jp2/0417.jp2/0425.jp2/0426.jp2/Bodl. Or. 133/Bodl Or 133/Kitāb al-bulhān/Kitab al-Bulhan/Book of Wonders/5c9da286-6a02-406c-b990-0896b8ddbbb0。下一步优先馆方所指较早表图的公开可阅入口、实见粟特历日与印度方盘年代，明确几何布局、坐标、宫义、星曜及计算机制各自的传承证据。保持R8/R9未决、59 OPEN五P0及Q不足项；不新增正式边，transmission_impact=NONE，core CLOSED，不终验。


### 13as. 博德利Or.133的合订年代、奥斯曼翻译分支与星座细分技术（2026-11-28）

基线HEAD `3149c24c76428d621811f80d4431c6576bc8e1ec`、tree `0a705dd8a7623bea8851ff7de7cfabdea578b914`；精确HEAD 21 Actions中20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0全保留。专项[run46103699547](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46103699547) job140851614722实读：62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS及预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；本轮仅原检查点追加，不修改六输入或QUERY，不重复大型权威对象失败写入。

**早期合订本的身份、年代差异。** [Biblissima汇聚的Digital Bodleian原馆元数据](https://iiif.biblissima.fr/collections/manifest/248459728d90308ab0c3bc2dbd3f093d55561620) l29–46、113–134：MS. Bodl. Or. 133，目录断代1330–1450，176叶、83插图、主体14世纪末，阿文合集而含土耳其语等；馆方著录1399赞助者、1409阿勒颇购买、约1608–1610埃迪尔内收藏、1717 Palmer遗赠；现装帧17世纪，不等同初编。汇聚记录不是另一物理证人。原馆[数字对象](https://digital.bodleian.ox.ac.uk/objects/5c9da286-6a02-406c-b990-0896b8ddbbb0/)仅加载壳，真实[IIIF manifest](https://iiif.bodleian.ox.ac.uk/iiif/manifest/5c9da286-6a02-406c-b990-0896b8ddbbb0.json)工具报400不支持application/ld+json；[IA 2015替身](https://archive.org/details/KitabAlBulhan)为第三方上传，书阅器需JS、未完成叶码映射；Commons folio21b实际图请求失败。Source Library替身书目明确机器翻译审查10页有5页严重错误，且同页“无先前译本”与2016译本时间线互相矛盾，目标页403，绝不据机器译文作历史裁决。Or5591馆方所指ff50v–74r本轮仍未直接目验，不认定具体同表。

**现代学术研究补证与日期冲突。** [Carboni 2013, La Trobe Journal 91, pp22–34](https://www.slv.vic.gov.au/sites/default/files/La-Trobe-Journal-91-Stefano-Carboni.pdf)，实际截图PDF index2/3/4即印页24–26。p24区分9世纪Abū Maʿshar及署名的出生占星书Kitāb al-mawālīd、巴格达出生/伊斯法罕家族的合集编抄者ʿAbd al-Ḥasan al-Iṣfāhānī、赞助者al-Irbilī。p24–25 f131r交易题记给AH812 Shaʿbān即1409年12月–1410年1月，f163r/169r的年数不可读；作者依据伊斯兰历末月13日为星期日提出1388/1396/1404三个候选（伊斯兰历Dhu al-Hijja第13日，并非公历12月13日），未亲核原跋，不把候选或馆目1399强定为全册抄年。p25指出失叶及乱序重装，并报告约1582年两种奥斯曼译抄本可辅助复原；作者据译序推断使用博德利本，当前仅二手研究支持，具体同本关系未核。p26描述f21v水瓶座土星守护、三个十分度段的金星/水星/月亮；七曜对应行业如土星铁匠/皮革、太阳权力与金属财富。这是历史类象记录，不作现代职业预测规则。截图p26所示f32v/f33r为周四神灵及另一图像，不是f21v或目标表叶；不提升原页证据等级。

**两个独立奥斯曼物件的目录候选。** [Morgan MS M.788](https://www.themorgan.org/manuscript/112384)检索返回的馆方完整摘要：约1582君士坦丁堡，138叶、71微型画；为Aysha Sultan制，ff4v–89v前两部分由al-Suʿūdī自阿文翻译并编辑，ff90–137v为归名Jaʿfar的占卜部分。实际打开403，故是索引抓取的第一方目录级证据，非原图。 [BnF Gallica Abū Maʿshar专题2/2](https://gallica.bnf.fr/accueil/fr/html/abu-mashar-lastrologie-au-croisement-des-civilisations-22)检索摘要列Supplément turc 242（1582）、Arabe 2583；f35r龙首龙尾、Arabe2583 f15v狮子座太阳守护/木星十分度段，以及五个不等宽界限ḥudūd。实际专题打开403，未核图。其法文摘要对domicile/exil/chute表述可能混淆，保留原文边界，不据之定旺陷术语。三种机械层明确分开：整座守护、每座三个十分度段、每座五个不等宽界限；均非十二人事宫安星法，也不能直接等同中国三十度/十二长生/五行局。两奥斯曼物件不同，不因共同译者而作两个独立上游来源票；图谱仍须实物与文本校勘。

**查重与NEXT。** 原检查点对Carboni、M.788、Supplément turc 242、Arabe 2583及Biblissima manifest ID无旧命中，但非全库查重。R9追加Carboni/La Trobe Journal/Book of Surprises/Bodl. Or. 133/248459728d90308ab0c3bc2dbd3f093d55561620/KitabAlBulhan/M.788/M 788/112384/Supplément turc 242/Suppl. Turc. 242/Arabe 2583/Arabic 2583/Mataliʿ al-saʿada/Book of Felicity/al-Suʿūdī/ḥudūd。后续优先其他公开原叶入口或实际可见的更早中亚与印度原件，避免重复受阻检索；先核对R8正式发布及R9全库查重再准入，保持59 OPEN五P0，transmission_impact=NONE，core CLOSED，不终验。


### 13at. 吐鲁番回鹘星占U494与北斗刻本U496：双向传播、原件影印与术语分离（2026-11-28）

基线HEAD `4dc0102a6fad5548792cda9268fbb841ee8fc659`、tree `68d636eae4554c8f1e1f8f77b222fedff6174c08`；精确HEAD 21 Actions 20 success、1 clean-training-system in_progress；六绑定逐项6/6，五P0维持开放。专项[run46103861475](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46103861475) job140852121814实读日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request预期STALE_CHECKPOINT。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0；仅追加既有检查点，不改变六权威输入、R8 pin、QUERY或正式语义状态。

**双向传播的有对象证据研究。** [MPIWG, Stamatina Mastorakou, 2024-08-29, Objects Revealed](https://www.mpiwg-berlin.mpg.de/feature-story/objects-revealed-unveiling-astral-manuscripts-berlin-turfan-collection) l106–119、125–153为2024-06-13访问BBAW的学者实物研究报告。Yakup明确以U494和U496为对照：前者所列27 nakṣatras名称为回鹘化梵语形式，据其研究通过吐火罗语媒介传入；后者为有中国道教背景的文本译刻，星名有汉语和回鹘译名两种形式。两种方向应分别保留为学者报告所支持的具体技术/文本传递候选，而非推及整套紫微斗数。Zieme介绍的28宿文本与粟特回鹘字母书写的阿拉伯文，报告未在该段列明具体架号，不自动绑定U494或视为同一语言。该报告概称14世纪前星占材料，不可将此概括强作两件实物精确年代。U496图头标T III M 190；[DTA官方索引](https://turfan.bbaw.de/dta/index.html) l19–37说明馆藏编号分类/缩略图检索，实际未取得这两件直接馆方图像URL，不以索引代原叶。

**实见两件物件的出版影印。** [Jens Wilkens, Practice and Rituals in Uyghur Buddhist Texts, 2022, pp430–464](https://static.ceres.rub.de/media/filer_public/d8/fa/d8fada67-1661-47c6-a8af-41aa80fcd67f/9789004507937_19-wilkens.pdf) 实际截图index29印页456 fig13.2及index30印页457 fig13.3（后者第一次超时、重试成功）。p456 U496_01刻本，两栏有上下横框、竖排回鹘文字、左上大型符印；不能将符印或矩形边界当方形命盘。p457 U494 recto为带编号标签的残损纸叶，上方多列竖书与弧形连接线，下方竖列，有明显图式对应关系；尚未逐词释读或确定各线对应哪一宿/座，不能宣称27宿全表及黄道座坐标完整实见。两张为同一出版章节中不同物件的照片，属于原物影印的可见布局级证据，不是馆方native-resolution全字校勘；未算图像SHA，不更新正式snapshot。p455–458正文及注167：Yetikän Sudur北斗七星延命相关，保存写本和刻本，作者对回鹘语与蒙古语版本具体关系保持未明；蒙古文本开篇记汉译蒙、蒙译藏，不明确回鹘本是否为汉至蒙的中介。不能用该例证实单一汉→回鹘→蒙古→藏链。p458注173还指出部分回鹘文残片涉及九宫，但未提供该段具体对应架号，不把U494/U496直接归为九宫。先保留机械分层：二十七宿命名/对应关系、北斗七星延命仪式、九宫术数为不同技术；现代紫微十四主星与安宫规则未见。

**敦煌历日上的可追具体物件。** [BnF/EFEO Alain Arrault, Les calendriers de Dunhuang](https://heritage.bnf.fr/france-chine/calendriers-dunhuang) l9–24说明吐鲁番纸历多5–7世纪，敦煌历日9–10世纪，部分敦煌历日有地方制作证据；指出粟特七曜星期影响以红书星期日音译mi/mîr为显著标志；这是学者总结，尚非本轮自原页读出该字。另l19指定Pelliot chinois 3403 recto的九宫图，目的为年内方位吉凶，并非十二宫出生盘。馆方页面链接定位Gallica ark:/12148/btv1b8302463b/f5.image，原图及thumbnail点击均403，不绕过，未核具体红字，不宣称3403同时具红色mi标记。文中另提834 Dh2880、877 Or.8210/P.6 recto两件木刻历书；不等同写本，不用它们自动断定所有敦煌历的年代或七曜文本。HAFTA此前已载M5569及M4573等帕提亚语星期词，不重复登记为粟特历日；Henning 1945原论文仅出版社摘要/注释可见，未核正文页图。下一轮按物件/年代定位其原件及U494学术逐项译释，区别文字借用、图式与运算传承。

**局部查重与续接。** 实读旧检查点及root正文（976889字符）对U 494/U494/U 496/U496/Mastorakou/Wilkens/Pelliot chinois 3403/btv1b8302463b/Arrault均无字面命中；279片仍待全查，不能判不存在。R9追加上述词及U 496_01/T III M 190/Yetikän Sudur/Yetikan Sudur/北斗七星延命經/T1307/BT XXIII/Tracing nakṣatras in Central Asia/T II Y29/TIIY29/吐鲁番文书/回鹘语廿七宿与十二宫图表/M 5569/M 4573/Dh2880/Or.8210/P.6。原报告、照片及馆目不同证据等级，勿当多票。保持R8/R9、59 OPEN五P0、Q不足项，不准入新来源或边，transmission_impact=NONE，core CLOSED，不终验。


### 13au. 柏林DTA原图恢复：U494、U496、U501与1277/78历日校勘的独立时间锚（2026-11-28）

基线HEAD `0c7a9bba61e538d952fd2e202618caa7aac7c546`、tree `fe9801f9b02d0e631cba06990b92db05e4015fb2`；21 Actions 20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0全保留。专项[run46104053552](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46104053552) job140852710024实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS和预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；只追加既有检查点，不改变权威输入、R8 pin或QUERY。

**解决13at原图入口缺失。** 从[官方DTA U类索引](https://turfan.bbaw.de/dta/u/dta_u_index.htm)定位[0021页](https://turfan.bbaw.de/dta/u/dta_u0021.html) l39–52和[0022页](https://turfan.bbaw.de/dta/u/dta_u0022.html) l19–20；实际点击并目验六张馆方JPEG照片：
- U0494 [seite1](https://turfan.bbaw.de/dta/u/images/u0494seite1.jpg)、[seite2](https://turfan.bbaw.de/dta/u/images/u0494seite2.jpg)，894×587和880×570的网页图，第一面尺标及Nr.2、TT VII、T II S131、U494标签可见，上段竖列文字与多束弧线、下段分组文字；第二面墨迹大部淡损。第一面同Wilkens2022 fig13.3物件，非新物理证人。弧线不等于方盘宫格，未逐词核读。
- U0496 [01 recto](https://turfan.bbaw.de/dta/u/images/u049601recto.jpg)、[01–06 recto合图](https://turfan.bbaw.de/dta/u/images/u04960106recto.jpg)，分别728×624、1000×179；前者可见刻印竖文、方形符印与横边框；后者显示多个连续刻页及不同符印。01已见于Wilkens图13.2，合图只增加同一馆藏编号的布局证据，不据图分立六个独立传承见证，也不认符印为十二宫图。
- U0501 [seite1](https://turfan.bbaw.de/dta/u/images/u0501seite1.jpg)、[seite2](https://turfan.bbaw.de/dta/u/images/u0501seite2.jpg)，两面均886×556，首面标签U501/T II Y29、尺标、残裂与竖写文字，背面同样存在缺损和连续竖文。实见双面但未识读纪年、宿名与动物纪年词；馆方只标seite1/2，不擅自绑定哪一面为论文recto/verso，须逐字对照。三馆藏编号、六数字图像，非六独立物件。未取得真实图像字节SHA或native-resolution逐字校勘，不更新正式snapshot。

**具体宿序与争议保留。** [Lu Tian, Tracing nakṣatras in Central Asia](https://www.academia.edu/168427260/Tracing_nak%E1%B9%A3atras_in_Central_Asia_Astrological_Knowledge_at_the_Intersection_of_the_Silk_Roads) 网页全文l63–69（印页331–333附近）列U494为T II S131，称28宿与十二黄道座并列，现存首Bharaṇī胃、末Revatī奎，缺首Aśvinī娄是作者依据顺序推测；马小鹤2013译释据称支持梵语音译与宿曜经星线相合。与MPIWG2024报告所述27宿形成待核口径差异，且Tian所引马文原题为廿七宿而英译作28，禁止消解成已证同表。U501/T II Y29据Tian转述为星宿与1202历日合载，昴宿Kṛttikā六星、21宿星数与摩登伽经相合，猴年bičin体现中国纪年影响；均属二手释读，非本轮亲读回鹘字。不得把作者对U494阿拉伯顺序的比较当成确定阿拉伯源，亦不得把佛经相似判作已证唯一直接底本。Lu Tian另述III6338/III4938星图年代分歧：夏鼐7–8世纪、Arrault不早于10世纪、Eberhard对III6338提出至少元代等不同意见；须按物件分开核查原论文，不以转述合并断年。五层方图复原属于Arrault的学术重建而非完好原件（Tian l42–47），与南印度方盘形制比较只能在重建标识下进行。

**历日独立时间锚。** [大阪大学机构库Maue 2002, 77–115](https://ir.library.osaka-u.ac.jp/repo/ouka/all/19224/sial17-077.pdf)，实见PDF截图index1–2即印页77–78。作者区分TT VIII P的婆罗米字形、回鹘语与汉语历法术语转写，引用Bazin对1277/78断代，指出同一写本另一叶验证该年代，现存约全年五分之一；章节II列U6899与旧TT VIII P的再校。不能把两叶计为两个独立历法传统，也不据题目推定具体日序已重放；本轮仅核读77–78，后续第II、V、VI节和原件另查。Rachmati TT VII年卷为1936:12、实际出版1937的目录差异须保留；[土耳其历史学会目录](https://kutuphane.ttk.gov.tr/details?id=765899&materialType=KT&query=Uygurlar__Tarih.)列1936，[SLUB索引](https://katalog.slub-dresden.de/en/id/0-1076123430)打开超时，未取得1937原书页图。马小鹤2013原文、Arrault2020全文未核，不宣称完成原文译释。

**查重与NEXT。** 旧checkpoint与root对U 501/U0501/U 6899/Maue/19224/III 6338/III 4938/u0494seite1.jpg/u049601recto.jpg均零字面命中，Tracing nakṣatras已在13at候选；279片未查，不作全库否定。R9追加u0494seite1.jpg/u0494seite2.jpg/u049601recto.jpg/u04960106recto.jpg/u0501seite1.jpg/u0501seite2.jpg/U 501/U0501/T II S 131/T II Y 29/Lu Tian/田璐（汉字身份待核，检索词非归名裁决）/III 6338/III 4938/Maue/U 6899/U6899/TT VIII P/19224/sial17-077/Bazin/1277/78/Rachmati/TT VII/Petri。下一轮优先实际校读Maue第V/VI节及U6899馆方原图，核日序、干支及历法术语转写；继续追马小鹤2013原文或TT VII页图。此前已解决原图入口，勿重复搜同件图。R8正式发布与R9全库查重仍OPEN，59未决五P0不变，transmission_impact=NONE，core CLOSED，不终验。


### 13av. 1277回鹘历书干支纪日十项重放、建除节气停一日及U6899原图（2026-11-28）

基线HEAD `c346acc22b60d85bf8202abb943e158a7c10dd60`、tree `99c097f9251c89f3ffee27923b19ca96e125cb54`；21 Actions 20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46104760487](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46104760487) job140854907006实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS及预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；仅追加原检查点，不修改权威六输入、R8 pin、QUERY。

**原件恢复。** [DTA索引0281](https://turfan.bbaw.de/dta/u/dta_u0281.html) l55–56，点击49、50实际目验[U6899第一面](https://turfan.bbaw.de/dta/u/images/u6899seite1.jpg)和[第二面](https://turfan.bbaw.de/dta/u/images/u6899seite2.jpg)，直接URL初次报错、从馆方索引点击成功；第一面537×780像素可见馆号、尺标及纸叶残损、横行文字；第二面549×799像素，中间可见双竖线分隔的标题样文字，与Maue印页86第65行月份标题布局相容，未逐字认读婆罗米。两图一件物理残叶，不是独立历书；未实算原图SHA，不提升正式snapshot。

**文献结构。** [Maue 2002 pp77–115](https://ir.library.osaka-u.ac.jp/repo/ouka/all/19224/sial17-077.pdf)，实截图index3/4/6/7/8/9/10/11、21/22/23/25/27/28/29/30/31/32（印页79–80、82–87、97–99、101、103–108）。p79日标由中国天干音译、回鹘动物（替代地支）、十二建除构成；p98明确月初大小月30/29日，每日一行、月内日数重启，星期日点号、前十日新月称谓；p106表1、p108表2提供逐行转写及汉字对应。p98–99的serge指约每30–31日的节（并非所有24节气均停计），作者另在p101区分中气qunči与serge。p82注41及p99注120明确建除在节日停进一次，天干/动物日序仍正常推进。p82第23–26行（正月23–26日）为闭、闭、建、除；第24日标第3 serge，旧版将24日猜读建、节推迟一日，作者据残迹、其他日标纠正。p84第36/37行为满/平；p108表2平项误列36，重号且37缺，应作37候选现代排表错，不改原表或归罪古抄手。p85–86第66–68行十月初一至初三为破、破、危；第67行第11 serge系作者校改，抄本实写10（注54），绝不把11当原件已读。以建除索引0..11、平日+1 mod12、节日0为本轮局部形式化，复现上述5个相邻转移（两组分别0,1,1及0,1）。这与后世择日建除相关，不能直接转为紫微或八字算法，未核全部节气和月建。

**日序独立重放。** Maue p103正月初三=1277 Julian 2/7、Gregorian 2/14，故初一=Gregorian 2/12；p101九月十六=Julian 10/14、Gregorian 10/21，故十二日=Gregorian 10/17。计算以[现代公开干支锚点2019-01-27甲子](https://ytliu0.github.io/ChineseCalendar/sexagenary) l107–125，连续公历日数差对60取非负模，天干索引余10、地支余12；实际JS UTC Date.UTC转换日整数后计算。p79–80第1–5行 sin兔/žim龙/kü蛇/qyap马/ir羊，公历回推1277-02-12..16辛卯、壬辰、癸巳、甲午、乙未；p85第47–51行bu狗/ki猪/qe鼠/sin牛/žim虎，1277-10-17..21戊戌、己亥、庚子、辛丑、壬寅。10/10与现代校订文本一致，且第3行（2/14）与47行（10/17）点号均经计算为星期日，2/2一致。注意日期锚来自作者校历，本轮独立的是模算，非完全独立断年；不使用当地时区推定换日。p86十月初二=Gregorian11/5（丁巳），连续至初七11/10壬戌；p105第72行印作3./19.11.，按Julian/Gregorian相差7日及p104十月初二29.10/5.11应为3./10.11的现代排印疑误，保留原读，不归古抄本。p79述U6899行42–71与p86实列72亦有现代行号范围不一致，不据此删行。p105对页尾符号提出五方解释，旧说五元素，作者明确系统位置未明，不将五方/五行解释合并。以上均是出版校勘的具体机械控制，不是古写卷全量校定、历法权威胜出或四柱法存在的证明。

**NEXT。** 13au既登记Maue/U6899候选，复用同件，R9补DTA精确原图路径u6899seite1.jpg/u6899seite2.jpg/Toch.471/dta_u0281.html/T III M 140；不重复增加物件票数。下一轮核[Isahaya 2013波斯语中国历法研究](https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf)（尚未核该论文原页，且先查全库既有来源），比较回鹘历书、伊儿汗国波斯文历表之建除、二十四节气、干支及版本关系。保持R8正式发布和R9全库查重OPEN，59未决五P0不变，transmission_impact=NONE，core CLOSED，不终验。


### 13aw. 伊儿汗历表契丹历：二十四平气全表重放、九十六刻与建除独立传播证据（2026-11-28）

基线HEAD `b3d63a47db8bd802dcc24a9246fa4a47d19dd44f`、tree `a86159ec6581476b125ce0b9368df5d08ca850a9`；21 Actions 20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46105025627](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46105025627) job140855734870实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；仅追加原检查点，权威六输入、R8 pin及QUERY不变。

**作品、版本、实物分离。** [諫早庸一（Yoichi Isahaya）2013, SCIAMVS 14 pp149–258](https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf) 实读PDF index4–7、17–21、23–24、46、58–59（印页153–156、166–170、172–173、195、207–208）截图。作者据九本校勘，1272作品编成不等于现存物件抄年。BoL=Oxford Hunt.143（目录1513），本体AH679/1280–81，前11叶后补，恰包括中国历2v–10r，目标叶年代未明，作者以边注入正文型为底本；BL=Or.7464 AH676/1277–78，KM=Tehran Majlis181（13世纪报告，缺第2–5节），属边注型；SB=Berlin Sprenger1853 AH689/1290、DK=Cairo Mīqāt Fārsī1 AH692/1293，属较简原型；BN=Persan163归作者之子，末叶缺，具体抄手和年月仍有不确定；NK=Nuruosmaniye2933、KDT=Tehran Hikmat165（14–15世纪）、BML=Florence Or.24（约15世纪）有混合文本。p156实见KDT17v边注照片，但未逐字释读；不能将所有注解视作图西亲笔或独立九票。p155称BML数表可能经重算、音译可能经校订，不把较准确数字当较古底本。第一方[BL单件目录Or7464](https://searcharchives.bl.uk/catalog/032-004342804) l19–54、78–118核149叶、波斯语阿拉伯字形、21.2×16.2cm、AH676/1277–78，数字内容字段空、实体阅览需证，不请求付费或登录。BN Gallica btv1b8410891x和SB PPN635599538公开入口实开均未成功；不能宣称原抄本目标页核读。

**平气完整表格机械复核。** pp169–170明确岁周365日2436分、日法10000，气策15日2184又5/6分；波斯文数表以六十进制记分，而日分仍十进制定义。取最小单位1/60分，日=600000单位，岁=219146160单位，气策=9131090单位。实际逐格转录p170全表（24节气及下一立春共25行），每行日d、六十进制分(a,b,c,e)换算为d*600000+216000*a+3600*b+60*c+e；与i*9131090(i=0..24)比较，25/25差=0。此为校勘本平气内部数值一致性，不等同现代定气黄经15度法。p169注给重修大明历365.243594…；p195年余5.2435946，相对365.2436差约0.47秒/年（按所列精度），但数值接近不能单独证明直接抄写；作者结合参数及方法指出重修大明历和符天历成分，另有调整。p207–208中气缺失判闰的解释及转换表闰月除两项外与官方历一致属作者引用既有研究的结论，未重算闰月表，不能以校订历表精度替代历史观测。

**立春立夏实例与日界。** pp166–168明确全日12时、每时8刻即96刻、一刻15分钟、每日10000分；和百刻制一刻14.4分钟不等价，子时起于23h而日从子时中点夜半起。p172例基准11日7660分，岁余5日2436分，目标第10年，计算整数(117660+9*52436) mod600000=589584分，即58日9584分、从甲子为第1日得第59日壬戌；以夜半为0，时刻23.0016h（23:00:05.76），距子初约2/3分。p173立夏（第7气）增91日3109分，(589584+913109) mod600000=302693分，即第31日甲午、06:27:47.52；p168卯时第6刻起点2604又1/6分，差88又5/6分，与文本约89分相容。两例均按历表自身计时坐标，不作为当地现代民用时区，或证明紫微/四柱晚子时唯一规则。p168表子时第1–4刻落日末、第5–8刻落日初，机械日界与时支边界明确不同；这为MD-G03及TW-OPEN-0006提供比较线索，非关闭证据。

**与回鹘历书的异同及反证。** pp207–208的建除12项中、波斯转写、1202回鹘转写对照全表实见。p208明确若建除循环将于奇数气交接处重新起始，则重复前日标签一日；与13av校订历书两个局部重复实例机制相容，但条件表述不能扩成所有节气必停。作者根据1202的音译差异及1277回鹘历日与中国官方历的相合，否定把波斯契丹历直接等同当时回鹘历法。两个文本可以共享技术成分而不同历制；不据并存关系确认一条单向转抄路径。研究者的三型版本划分和历法传承解释均为二手校勘判断，未新增正式谱系边。

**查重、限制、NEXT。** 13av已列SCIAMVS论文待查；本轮旧checkpoint/root对Or7464（带点/空格异体）、Sprenger1853、Hunt.143、btv1b8410891x、PPN635599538、Persan163及论文题名未见旧登记字面命中（原checkpoint已有PDF URL），root实读976889字符；279片尚未完成全查，不能宣称新源唯一。R9追加SCIAMVS_14_149-258_Isahaya/Tārīkh-i Qitā/Tarikh-i Qita/Zīj-i Īlkhānī/Zij-i Ilkhani/Or. 7464/Or 7464/032-004342804/vdc_100163237685.0x000066/Hunt. 143/Hunt 143/Sprenger 1853/PPN635599538/Persan 163/btv1b8410891x/Hikmat 165/Or. 24/Majlis 181/重修大明曆/符天曆/諫早庸一。下一轮优先追作者2009源流研究、傅孟智身份与中国符天历原残卷及历表实际传播路线；保持R8发布阻塞、R9全库查询未完、59 OPEN五P0，transmission_impact=NONE，core CLOSED，不终验。


### 13ax. 符天历源流反证、日躔二次函数与进朔置闰反例（2026-11-28）

基线HEAD `5ad80ba162e2d3bc23c79de06189a33075d32ae2`、tree `cd68e64b0622c21867075abf7f1cc9b6a71c6552`；21 Actions中20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46105193818](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46105193818) job140856255169实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0；仅追加原检查点，不改变六权威输入、R8 pin、QUERY。

**印度源流争议与技术作用域。** 中山茂1987 [The Position of the Futian Calendar on the History of East-West Intercourse of Astronomy, IAU Colloquium 91 pp135–138, DOI 10.1017/S0252921100105950](https://doi.org/10.1017/S0252921100105950)，[出版社PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/889142C74A5DEC0A8882D8B4ED45E899/S0252921100105950a.pdf/div-class-title-the-position-of-the-futian-calendar-on-the-history-of-east-west-intercourse-of-astronomy-div.pdf)实际目验全部四页（index0–3）。2016为线上发布非成文年。p135报告建中780–783年民间历、957传日，天理图书馆太阳表抄传与1230年原抄记录；引用王应麟印度历法说及薮内清1944反对意见。p136中山以九执历三角方法、符天二次代数方法、周天360度与中国传统度制不同，反驳陈久金1986的印度输入说；p137曲线比较不能证明历史算法精度全面较高，p138讨论Jain提问印度几何模型，中山强调这里的二次代数不必理解成几何抛物线。均为学术立场，不裁定《符天历》全部无印度因素。陈1986《符天历》研究原文及薮内1944 pp43–44尚未亲核。

**同一传本的现代重构而非独立两票。** 竹迫忍[《符天暦法の復元》数学史研究223号](https://www.kotenmon.com/dld/papers/223.pdf)，实际截图index7–8（印页7–8），其正文l18–33定位三组材料：《天文秘书》所收《符天历经日躔差立成》及皆川家旧藏底本、押小路文书册73所存1164朔旦冬至勘文、前田育德会藏《江谈抄》纸背1240具注历月食计算。后两组是研究者依历元/积年归属的候选，未见馆方原件。印页7–8转录保留995年兴福寺仁宗历算记载与后世说明文字，提醒日躔表可能为后来编制而非唐代经文原样。不得将995、1230、后世《天文秘书》抄录和现代发表合并为同一实物日期。中山公式 y=x(182-x)/3300 与竹迫所述以33为分母的度分表达在百分之一度单位转换下等价。JS实际复核x=0,1,3,4,5,90,91,92,182，分别为0、0.05484848、0.16272727、0.21575757、0.26818182、2.50909091、2.50939394、2.50909091、0传统度；x=91的四位小数2.5094与竹迫p7–8所列相合，端点和对称关系成立。非完整原表逐行复核，注意小数舍入和传统度/现代360角度转换。中山与竹迫均引用同一太阳表传本，不以两篇研究算两件古代独立物证。进一步追陈久金1986论文、铃木一馨1998、皆川底本及三组物件的正式目录。

**伊儿汗历表进朔反例。** 须贺隆与諫早庸一[2019《中国历・希吉拉历换算表再构》](https://www2.nao.ac.jp/~mitsurusoma/gendai5/26_suga.pdf)网页PDF提取全文可读，截图index8/14/15/17实际均404，严格文本提取级而非页图目验。l301–343九本五型，七本有换算表；l524–563：若以定朔瞬间作为月首(A)，与以民用夜半及7500分（18时）进朔作为月首(B)可得相反置闰结果。实际JS按同一日0..10000分：AH604年定朔4045.8、中气907.5，A为false，B边界floor(4045.8/10000+1/4)*10000=0，true；AH635年定朔8510.8、中气9617.8，A=true，B边界10000，false。论文报告两例七本均支持B，具体置闰分别落AH604第11月、AH635第10月而不是A的次序。l573–613作者报告新算法与大多数官历月序一致，但1287授时历例外、1213巴黎本例外，不以一致性断为直接抄官历。这里只重放两例比较逻辑，不重算整套月表，不推论现代农历有同样进朔规则。进朔是历月起日政策而非八字/紫微的日干支换日，不能混用。

**人物归名修订与证据边界。** 13aw NEXT使用傅孟智，现[须贺/諫早2019 l639、665–679]作傅孟質，[北海道大学作者研究者目录](https://researchers.general.hokudai.ac.jp/search/detail.html?lang=ja&systemId=d027cf141308d8bc520e17560c007669)亦作質；2023会议摘要有智异写。保留旧写，新增前向纠正：以傅孟質为当前现代学术检索候选名称，不视为已经找到历史汉字自署。諫早[2020章节 Fu Mengzhi: The Sage of Cathay](https://www.academia.edu/45140060/Fu_Mengzhi_The_Sage_of_Cathay_in_Mongol_Iran_and_Astral_Sciences_along_the_Silk_Roads)实际网页正文l26–49引1259年《儒门事亲》傅野与常德史料，傅野字孟質及与波斯语FūMNjī同一人是研究者提出的候选，不强定。2019注27追Boyle1963→Mamedbeili1961→Tarbiyat1935/36的引证链，指出不能据此证明傅孟質在马拉盖天文台任职。保留图西与中国知识交流的文献研究及天文台任职/全真身份的未证分层。2009论文入口仅摘要/机器生成概述可见，未取得正文，不使用其机器概述作历史证据；2015博士论文[东京大学机构库B18097](https://repository.dl.itc.u-tokyo.ac.jp/record/48267/files/B18097.pdf)为下一轮候选未核读。

**查重与NEXT。** 已读取旧checkpoint及root全文976889字符，针对DOI尾号、论文名、符天曆/暦日躔差立成、竹迫、26_suga.pdf、Fu Mengzhi、傅孟質、B18097均无既有字面命中；傅孟智见13aw、P.4071已多次研究，不重复作为新物件。279片全库未查。R9追加10.1017/S0252921100105950/S0252921100105950/Nakayama 1987/符天曆經日躔差立成/符天暦経日躔差立成/天文秘書/皆川家旧蔵史料/押小路文書/朔旦冬至勘文/江談抄/竹迫忍/223.pdf/26_suga.pdf/須賀隆/傅孟質/傅孟智/傅野/Fu Mengzhi/FūMNjī/B18097/進朔/Chen Jiujin 1986/陳久金/鈴木一馨。下一轮优先获取陈1986、天理及皆川等原物身份、东京大学论文人物原引及金史重修大明历参数；复用P.4071和已登记来源，不无限重复西方校勘入口。保持R8正式发布及R9全库查重未完成、59 OPEN五P0，transmission_impact=NONE，core CLOSED，不终验。


### 13ay. 金史重修大明历九项数值约束、象策异文及契丹历百刻/九十六刻反证（2026-11-28）

基线HEAD `710f9d3030bb8310d3b6f5c25cd4c1fd17d90264`、tree `9229a3bd799baa210ba7d9c5f0efce465677130b`；精确HEAD 21 Actions中20 success、clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46105596796](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46105596796) job140857506361实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS及request预期STALE_CHECKPOINT。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0；本轮原检查点追加，不修改六权威输入、R8 pin、QUERY，不增加正式来源统计。

**中国传世文本与参数。** 实读[金史卷21历上（维基文库通行转录）](https://zh.wikisource.org/zh/金史/卷21) l124–177、190–224，[识典古籍《历上》](https://www.shidianguji.com/book/LS0022/chapter/LS0022_44) l8–29，[四库本转录](https://zh.wikisource.org/zh-hans/金史_(四庫全書本)/卷021) l116–165。三网页均为转录，不计三独立古本；具体转录依存未核。历志叙述杨级旧大明历、因日食误差而赵知微重修、与耶律履乙未历及旧历比较月食，采用赵历，元初仍用而后授时历；文中叙述不等于实测记录已逐次复算。原文日法D=5230，岁实Y=1910224，朔实M=154445，秒母90。JS实际计算九项相等式：365D+1274=Y；29D+2775=M；24(15D+1142+60/90)=Y；2(14D+4002+45/90)=M；4(7D+2001+22.5/90)=M；Y mod(60D)=27424；60D=313800；Y-12M=56884；30D-M=2455。九项均精确吻合（半秒可乘180用整数重放）。阴阳历参数：Y/D=365.2435946462715日，M/D=29.53059273422562日，Y/(24D)=15.218483110261312日。此为传世文本内部控制，不是历史实际观测误差。

**异文不得按算术静默抹平。** 象策维基通行转录余2001分22.5秒，识典及四库转录余2002分22.5秒；后者4倍为154449，比朔实大4分（约66.08秒，单象策差一分约16.52秒），前者9项控制中的该项精确相合。算术仅支持2001为一致性候选，不能断定2002出自古代印本还是现代转录。四库转录另作辰法2115，通行本作2615；6D/12=2615；通行本刻法313分80秒、该处秒母100，6D/100=313.8；两常数分别对应十二时辰与百刻，不能把岁朔段秒母90误用于刻法。四库另列贞策228分48秒、通行本46秒，未核原叶，另保留。NAJ馆藏《二十一史441》[PDF数字替身](https://upload.wikimedia.org/wikipedia/commons/2/20/NAJDA-%E5%88%A5010-0001_%E4%BA%8C%E5%8D%81%E4%B8%80%E5%8F%B2441.pdf)检索提取中历志数字多处误读（例如5330与5230、余数），工具实际截图index20因31,807,938字节超限失败；无可靠原图页定位，不引用机器图像描述当作原叶字证。另一个[NAJ金史集合史006-0002](https://www.digital.archives.go.jp/file/1067447.html)实际访问403，不与441直接绑定，亦不作独立物件票。下一步求单叶图或小卷PDF而非反复整本截图。

**跨文明机械作用域对照。** 复核既有Isahaya 2013 [SCIAMVS14原刊](https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf) PDF截图index17、18、20（印页166、167、169）；p169注1给重修大明历岁长及契丹历四位小数近似，原文suijū及kīja候选对应岁周、气策，而不是把岁实分子、岁周天数和节气名称混作一项。用金史分数而非截尾小数精确计算：365.2436-Y/D=约0.462562秒/年，除24约0.019273秒/平气，13aw约0.47秒为近似而非另一参数。两者一年长度极近，日法5230/10000、百刻/96刻不同，形成保留核心天文参数但改变分割单位的候选机制，而非完全同算法。金史百刻每刻14.4分钟，契丹历96刻每刻15分钟；时辰同为120分钟但百刻每辰8又1/3刻，后者8刻。p167明确夜半为一日之始，子时中分为两日；金史转录“求发敛”子正/子下异文未校原叶，不能用波斯文日界倒填金史原字，更不能裁定紫微/八字命理换日。对MD-G03和TW-OPEN-0006保持比较线索及OPEN，不更动已有判定。现有论文同篇复用，不新增来源票。

**反方文献书目追查。** 陈久金《符天历研究》原刊《自然科学史研究》1986年第5卷第1期34–41页，见[CAHST 2018论文参考文献](https://dds.sciengine.com/cfs/files/pdfs/view/2096-4226/D9ED8D22B1044E2EBFE3917E17EF42DD.pdf)检索摘要及[史林相关文章参考文献](https://lwbi.cbpt.cnki.net/portal/journal/portal/client/paper/f19736ada27e31239555cf90e2e402ff)检索摘要；只取得书目，不声称全文或页图核读。后者另列周济1979《唐代曹士蒍及其符天历》、王立兴1983《关于民间小历》等反方研究入口，不据书目判其立场。原刊与陈氏自选集是否同版重印未核。不给付费、登录路线。

**查重、限制与NEXT。** 实读原checkpoint及root976889字符，局部检索金史/卷21、金史卷二十一、1910224、154445、CADAL01027866、二十一史441等未见旧字面命中；重修大明、金史作品概念已见旧checkpoint，Isahaya论文已有候选，禁止重复登记；279分片全库仍未查。R9追加金史卷二十一/金史卷21/步气朔/步氣朔/赵知微/趙知微/重修大明历/重修大明曆/1910224/154445/LS0022_44/NAJDA-別010-0001/二十一史441/二十一史４４１/1067447/史006-0002/符天历研究/符天曆研究/周济/王立兴。下一轮优先可直接核字的金史单叶，复核象策和辰法异文，并核《元史》授时历参数对照及历法制度传播；回到可证的中国星命术上游材料，不将历算机械同源扩大为命理同源。保持R8正式发布和R9全库查重未完成、59 OPEN五P0、transmission_impact=NONE、core CLOSED、不终验。


### 13az. 北魏正光历、金重修大明历、元授时历五行用事的分数重放与土王策/贞策异文（2026-11-28）

基线HEAD `0fafa0feb24f3a78df2e4feba0fdf938798bea4a`、tree `47e6eb70a865c888bfab35a7d97b79788c2f5708`；21 Actions中20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46105954082](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46105954082) job140858612377实读62项遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS及request预期STALE_CHECKPOINT。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0。启动首个连接器调用曾断连，重试并实核成功；非仓库异常。仅追加既有检查点，不改变六权威输入、R8 pin或QUERY。

**复用既有授时历证据，补真正缺口。** 实读12PE、12CX及13PQ JSON，既有CADAL06056892四库本元史卷55–56原页、元史54岁实/朔实/弦策单位、G893原页及大统历诸应异文均已记录，不作新来源。公开[元史卷54](https://zh.wikisource.org/zh-hant/元史/卷054) l186–235、258–272，[日本国立天文台授时历说明](https://eco.mtk.nao.ac.jp/koyomi/wiki/BCF8BBFECEF1.html) l6–25复核日周10000、岁实3652425、朔实295305.93及平气。其NAO古籍page74链接仅JS加载壳，未目验；识典元史三种在线转录未以精确词定位土王策，不得据未命中判缺。授时历基准1281、岁实消长与诸应随时推测，不以恒定岁长外推所有年代。以13ay重修大明历365.2435946462715日、朔望月29.53059273422562日，13aw契丹历365.2436日与授时历基准365.2425、29.530593日实算：金元岁长差94.57743786秒，契丹元差95.04秒，元金朔望月差+0.02296291秒。历制历元、日界、分母及太阳月亮参数彼此独立；不以日周10000相同判契丹历来自1281授时历。NAO说明授时历取消进朔，属现代机构综述；与13ax契丹历进朔反例形成可比较差异，不重开核心。

**本轮新机械交叉控制：五行用事。** [元史54] l258–272明确四立起春木、夏火、秋金、冬水，各季末中气减土王策即土起用。土王策=3+436.875/10000=3.0436875日，严格等于基准岁周Y/120。平气Q=Y/24，季末中气至下一立相距Q，故每季土段Q+Y/120=Y/20=18.262125日；其他四行各为5Q-Y/120=Y/5=73.0485日。土四段合73.0485日，五行等分全岁是本轮根据平气与原文起点的推导，不把此现代代数表述称作古籍原句，也不把土王策3.0436875日误读为土旺总持续天数。四季中气的语境为谷雨、大暑、霜降、大寒，不是四分至。以四立为0，谷雨等为5Q，土始于4.8Q（Y/5），下一立为6Q；适用于本历基准平气模型，不是现代定气条件。

**金史贞策异文有新增约束。** [金史卷21通行转录](https://zh.wikisource.org/zh/金史/卷21) l190–224 与[四库本转录](https://zh.wikisource.org/zh/金史_(四庫全書本)/卷021) l147–165：同样以贞策从各季中气减，通行作3日228分46秒，四库作3日228分48秒，均用日法5230、此段秒母90。整数单位1/90分，以岁实1910224*90为年分子，120*(3*5230*90+228*90+48)=年分子，46读法则差240最小单位，折算单贞策少0.36711281秒。此与元授时历土王策=Y/120约束相容，48为算术一致性候选，不能据此确定古刻字形、校订史或原始作者意图。13ay仅列异文，现增加定量证据。仍须核原叶；不将四库辰法2115、象策2002与本处较一致的48绑定成整体胜出版本。

**较早北魏证据与独立定义。** [魏书卷107上正光历](https://zh.wikisource.org/zh-hans/魏书/卷107上) l140–170、197–199、316–320，所收北魏正光历，非现存六世纪实物；公开传世转录。蔀法6060、斗分1477、气法24、微分5；岁周Y=365+1477/6060。原载各行73日295小余9小分3微分，土分旺每季18日1588小余20小分2微分，四立加木王数求土日或从下一四立减土段。以Q0=6060*24*5=727200单位/日，年分子265605240，木等分子53121048，土单段13280262，实际整数验证Ynum-5Wnum=0、Ynum-20Enum=0、Ynum-4(Wnum+Enum)=0，三式精确通过。小数为73.0487458746及18.2621864686日。这里虽称各行王73日，但土分四季，总量相同；不可把六世纪朝廷历术等同六世纪子平命理。此规则比金元早多个世纪，足以反驳将五行四季分旺归因于元代跨文明交流的简单叙事；不能据相同机制判定北魏到金元之间未经变化的单线传承。

**中间及后世候选比较。** [宋史卷68](https://zh.wikisource.org/zh-hans/宋史/卷068) l190–209同列三历土王策/率及加减参考点异文（正文、乾元、仪天须各自核原单位，不直接按数值合并）。[古今律历考四库卷36](https://ctext.org/wiki.pl?chapter=515582&if=gb&remap=gb) l21明列岁实除五、土再除四的计算结构，未核底本原图；[协纪辨方书四库转录](https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1)检索摘要载引神枢经/历例的360日理想模式，木火金水各72、土四段各18，正式原段未通过本轮find定位，不据之给被引经书定年。先保留精密历法模型（Y/5、Y/20）与360日简化理论（72、18）的两层，不直接归入月令藏干司令分日、旺相休囚或紫微五行局。后续核《五行大义》《五行精纪》《三命通会》确切章节和异说；历法史与命理术语的比较不是预测有效性证明。

**查重、限制与NEXT。** 原checkpoint未见土王策、五行用事字面；root实读976889字符，对土王策、土旺、五行用事、魏書/魏书无命中，宋史9、古今律历考2、協紀辨方書3已有记录，需核具体作品/版本/段落，不重复入库；279分片未完成全查。R9追加魏書卷107上/魏书卷107上/正光曆/正光历/五行没灭易卦气候上朔术/五行沒滅易卦氣候上朔術/五行用事/土王策/土王率/貞策/贞策/73.0487458746/18.262125/古今律歷考卷36/BCF8BBFECEF1。下一轮优先核已有《五行大义》《五行精纪》《三命通会》对应文本，建立五行用事与月令旺衰/人元司令的独立时间及规则作用域。继续保持R8正式发布和R9全库查重未完成、59 OPEN五P0、Q不足项、transmission_impact=NONE、core CLOSED、不终验。


### 13ba. 五行精纪卷七体用与旺相休囚死的关系矩阵、韩国34卷刻本候选（2026-11-28）

基线HEAD `cd403906fa3a3054fee945bcb0d652d3e0ce1fc2`、tree `0298898687a42410771b7b17b74713b983172edf`；21 Actions 20 success、1 clean-training-system in_progress，六权威绑定6/6，五P0保持。专项[run46106318810](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46106318810) job140859762696实读日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request预期STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0。仅追加既有检查点，不改变六权威输入、R8 pin或QUERY。

**纠正查重方向，真正补足《五行精纪》卷七。** 已回读13ai、13aj的三种人元分日及反分日争议，不重复其358/360/380、372等计数或候选；14U、13ZM、15CG、15CU/CV及藏干11A成果复用。13ai未用find找到精纪72/18段，不能视作缺文。现实际读[2621组电子转录卷七](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyv74hvc3z) l381–420、448–500及[06857组电子转录卷七](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyja0dmtyyb) l405–452、479–526。前者l414作一期360、五行均旺72（下一行之前缺日字），后者l444有“五行均旺七十二日”，其前“之三百六十五行”连排不能读成365日（应分候选360/五行），土段另有十八土/十八的OCR疑字。两组均明示四季土18，支持360理想模型而非精密历制。不得把电子转录逐字当原刻。既有13ZM确定2621与NCL06584同页影组，06857另一抄本；[2621第二册209380](https://commons.wikimedia.org/wiki/File:NLC892-2621-209380_五行精紀_第2冊.pdf)含卷5–10，84页，原文件点击因16,153,462字节超限；[06857第一册114408](https://commons.wikimedia.org/wiki/File:NLC892-411999013122-114408_五行精紀_第1冊.pdf)109页含卷1–7，35.23MB。目标原叶仍未目验，不新增物理见证。五行大义NTL9900007914 PDF实际open提取l443–461，截图index0、40均因48,951,426字节限制失败；不可将其重复、错列OCR作为古文异文。

**可复算的关系结构与竞争口径。** 京都大学人文科学研究所[五行大义卷二研究转录](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_02_g.html) l15–17，区分五行体、支干、八卦三类休王。按旺行顺序木火土金水，列对象顺序亦木火土金水，逐字读取季节五行状态（含六月/长夏土旺）并对照精纪两组。五行关系模型：相对当令者，自身旺、所生相、所克死、克我囚、生我休。用JS按生序环索引差0..4对应旺相死囚休，生成五行矩阵五行各五格，分别与大义、精纪列举比较，各25/25一致。行字符串旺相死囚休/休旺相死囚/囚休旺相死/死囚休旺相/相死囚休旺。是对文献所列关系的机械重放，不是预测验证。大义l17说明文字“所畏為死”“所刻者為囚”若将畏/克按现代语义直解，与同篇春金囚、土死的方向冲突；保留表格和说明异读，未核原字，不断为古人笔误。精纪明确“所尅者死”“尅我者囚”，解释与表同向。大义另将八卦八节各45日及八种状态独立，不可投射同一五状态环。三层时间模型另分：360理想分旺、实际历制平气土王、月内人元竞争方案；不得将土18当任何现代定气月的必然实日。

**土之体用及纳音参照对象。** 精纪同卷〈土长生〉区分土生巳（医家、体）与水土同生申（阴阳家、用），把四季十八日置于体用说明。此为收到文本对异说的解释，不据之认定各医家/阴阳家皆同，不能将土长生单一化。后接〈五行自生旺临官绝死〉按纳音列甲申水、丙寅火、己亥木、辛巳金、戊申土等自生；后文又要求结合月令，末引沈芝君相五行限定纳音。纳音所属与当时季节状态可分别记录，不能把甲申水改成甲日木来复核该例；不同于子平日干十神，也不直接合并十二长生、月令取格与人元司事。已读三命通会SK1610同篇复核其并存A/B/C框架，13ai/aj为既有结论，不再重算旧分日表。

**真正新的区域版本候选。** [韩国国立中央图书馆数字档案镜像 CNTS-00047981911](https://commons.wikimedia.org/wiki/File:CNTS-00047981911_1_五行精紀.pdf) l123–153载木板本、34卷6册、11行20字、KOL000021672、G701:B-00047981911、master_bib_no=21785735；与13ZM两组中国抄本10行24字/实存33卷的描述不同，书目层候选具有重大补缺价值。点击原馆viewKey入口返回通用检索页，未取得该条原馆详细元数据；点击镜像第一册500像素封面缩图实际可见严重纵条纹和磨损，不足以核清题名、卷序、抄刊年或字形。第1册155页，六文件链接同一对象，不能计六独立版本。作者元数据为요중백（廖中白候选，待原字）；language标Korean不是正文语言或刊地证据。34卷是目录计数，末卷是否实际保存、卷34文字及题名尚未核，不能宣布失卷恢复。该线索优先于重复搜索已知抄本，下一轮实核第6册末叶及卷7目标页、馆方原目录、并与13ZM的33卷实物结论分开。

**查重及NEXT。** 实读原checkpoint、root976889字符，CNTS-00047981911/KOL000021672/21785735在二者均零命中；旧209380/114408和京都转录URL在checkpoint已有，必须复用。R9追加CNTS-00047981911/KOL000021672/21785735/G701:B-00047981911/오행정기/요중백/1lnvyv74hvc3z/1lmyja0dmtyyb/土長生/五行體休王/所畏為死/所刻者為囚/9900007914；279分片未全查，非全库否定。下一轮聚焦韩国刻本卷34实物验证、卷七相应段落的可读原叶，修正史纲文献覆盖而不重复分日研究。保持R8正式发布与R9全库查重未完、59 OPEN五P0、transmission_impact=NONE、core CLOSED、不终验。


### 13bb. 韩国《五行精纪》三十四卷目录、末册实物边界与命课学制度证据（2026-11-28）

基线HEAD `b7b967603187480558e425a683e8dce3dbbb2731`、tree `5b4535a3fddccde63a7699928dfe9ed705e8cf6c`，21 Actions中20成功、1 clean-training-system运行中；六权威绑定6/6、五P0逐一复核，无该分支开放PR。[专项run46106662399](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46106662399) job140860843863实读62项遗漏测试、9项R2测试及R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request预期STALE_CHECKPOINT。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0。仅追加既有检查点，不改权威输入、R8 pin或QUERY。

**34卷证据从单一镜像目录扩展到第一方馆藏对照。**
- 国立中央图书馆镜像 [CNTS-00047981911 第6册](https://commons.wikimedia.org/wiki/File:CNTS-00047981911_6_五行精紀.pdf) l107、123–153：135页、木板本、34卷6册、半郭21.1×15.0cm、11行20字、KOL000021672。直接打开第6册封面500像素缩图，肉眼见严重纵向条纹及题签“五行精紀”候选，正文卷次不可确认。整册原PDF实际两次返回24122638字节超限，未获得可截图PDF；p100/131/133缩图请求不可访问，未读末叶。不得将第6册文件号、目录总卷数或网络自动图像摘要当成卷34存在的原字证据。
- 韩国学中央研究院长书阁第一方 [K3-437](https://jsg.aks.ac.kr/dir/view?dataId=JSG_K3-437) l29–97：MF35-143~144，木板本，刊写年未详，34卷6册，半郭21.2×14.6cm、册28.3×19.3cm；著录密城世家、朴吉璟、李王家图书之章等印记，册次礼乐射御书数。与CNTS对象的半郭及册尺寸不同，暂作独立馆藏记录候选，不能据近似版式断同版、也不将不同收藏记录自动升格为独立文本谱系。现代解题明列卷33–34内容涉及大运、小运、太岁、岁运；并称卷首1196周必大序、1228岳珂序，推测据岳珂刊本翻刻。序日期、被推测底本、该实物刊年须分开。其作者栏和定义标明代、同页内容却标南宋，内在时代标签冲突，不能据前者改变廖中时代。第6册实际链接 https://jsg.aks.ac.kr/data/serviceFiles/pdf/K3-437_006.pdf 返回14116437字节超限，未得到可截图PDF或卷34首尾原页。
- 首尔大学奎章阁第一方 [奎中1822-v.1-5 / GC01822_00](https://kyudb.snu.ac.kr/book/view.do?book_cd=GC01822_00) l223–270：28卷5册零本，明确缺29–34一册；11行20字、半叶21.2×14.9cm、册31.4×20.8cm，有岳珂序，弘文馆及帝室图书之章，M/F05-16-12-E，刊地刊者刊年均未详。为34卷结构的缺卷反证控制：不得将28卷残存误写为28卷原著，也不能让该残本参与卷34字形投票。
- 高丽大学第一方 [000000134151](https://dcollection.korea.ac.kr/srch/popup/srchMetaViewPopup/000000134151) l3–38：乙亥字本《五行精纪》卷18–21，万松贵223 6，登记461372111，书目控制000000740556；目录标朝鲜明宗年间、9行17字、半郭21.7×14.8cm；卷18缺张，卷19、20、21各有对应页码。它与11行20字木板本是不同印刷技术/版式候选，不是已证明独立祖本。目录具体日期仍须原页/馆方版本学复核，未核PDF。

**传承史制度层控制。** 韩国国史编纂委员会 [《经国大典注解》礼典取才 五行精记条](https://db.history.go.kr/joseon/item/level.do?levelId=jlawb_030r_0020_0030_0160_0500) l265–278，直接机构电子转录列命课学背讲袁天纲，临文书目包括三辰通载、大定数、范围数、六壬、五行精记、克择通书、紫微数、应天歌、徐子平、玄与子平、兰台妙选、星命总话。与韩国古籍实物形成制度—书目—物件三层比较；这是收到法典文本中并列考试书目，不据之判定紫微数等于现代紫微斗数，也不证明各书同一技术、各地实际教学普及率或直接传承。注解韩语释文将廖中与伯礼拆成两名，长书阁则以伯礼为廖中字，待核古文原句；不据翻译建立第二作者节点。

**查重、限制、NEXT。** 实读旧checkpoint 305829字符及root 976889字符；K3-437、GC01822、奎中1822、000000134151、000000740556、461372111、jlawb_030r_0020_0030_0160_0500在二者均无字面命中，非全库无重复。CNTS已有13ba必须复用；乙亥字在旧checkpoint有9命中（其他文献亦用该活字），须消歧。R9追加上述编号及MF35-143、MF05-16-12-E、五行精記、五行精纪、오행정기、万松貴223、萬松貴223、弘文館、KOL000021672。正式来源及图谱不增，未完成279片完整查重及物件/版次语义判定，保留R8未发布和R9未结。下一轮优先利用已公开合法的单叶服务或较小页图定位两组34卷本的卷34首尾、卷7旺衰目标页，并独立核查卷33与34分界，不凭目录宣布失卷恢复；并查证朝鲜法典书目版本与年代。保留59 OPEN五P0、Q不足项、transmission_impact=NONE、core CLOSED、不终验。


### 13bc. 《五行精纪》三十四卷书目原图复核、末卷篇次及长书阁同物件目录异文（2026-11-28）

同对话续接HEAD `e660023f431e0c3f315ceaa9b92b4b6d69ab6f3a`、tree `e07ad8d6f2644b4099e70edea5c8f376158d1fd3`，近三提交及13bb实读，六权威绑定6/6，21 Actions 20 success、1 clean-training-system in_progress。[精确HEAD连续性run46107190661](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46107190661) job140862466204实际日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request STALE_CHECKPOINT。沿用同一会话已读R1/R2及governing policies、全部五P0；正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0，core CLOSED。无六权威输入变更。

**真实目验书目页，复用13q而非新增物理见证。** [NLC511-023031404017511-22947《直斋书录解题》第三册](https://upload.wikimedia.org/wikipedia/commons/a/a9/NLC511-023031404017511-22947_%E7%9B%B4%E9%BD%8B%E6%9B%B8%E9%8C%84%E8%A7%A3%E9%A1%8C_%E4%B8%89.pdf) 本轮实际截图index101（印页三六〇），肉眼见左侧“五行精紀三十四卷”“清江鄉貢進士廖中撰”“周益公為之序”“集諸家三命說”，旁列三辰通載三十四卷、錢如璧編、集五星命術；index102为印页361，作页序对照。与13q同物件index100/p359的洞微歌证据衔接；出版日期、底本仍未绑定，不把该传世印刷图当宋代原刻。现存书目文字可确认三十四卷著录及两书内容分类，不证明同一体系或共同作者。与[卷十二传世电子转录](https://ctext.org/wiki.pl?chapter=450855&if=gb&remap=gb)条59–60相合。邻条怡斋百中经关于显庆历的争议为13q已有结论，不重复发现。另[铁琴铜剑楼藏书目录卷15识典CADAL02091343](https://www.shidianguji.com/zh/book/CADAL02091343/chapter/1lb477bd1lx6a)检索明列33卷并记敏求记32卷缺33–34；仅电子转录，复用原登记候选，非三份实际残本的目验。

**卷帙与篇目控制。** [06857系统识典卷首目录](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyj9stv90yj) l231–245列33卷大运、小运，34卷二运、太岁、崴运（岁运候选）。这份残本虽实存1–33，卷首目录仍存34卷篇次，故目录完整不等于正文完整。此为先前13s已用的同本电子转录，不能另计物件。其[卷33](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjarao38z7) l6–42及[另一转录同一瞿氏本](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoaxis2vii) l6均保留大运一辰十岁、折三日一年、顺逆按生日前后节气及63时实例。两转录不是两个古本；63传统时辰×10理想日=630日=1年9月（360日/年、30日/月），只是古文折除的算术重放，不以理想历日或转录十月/立春疑点改变现代交运日期，不重开核心。现代[卷34太岁](https://asklingxi.com/zh-tw/books/wuxing-jingji/34-eryun/03-taisui)、[岁运](https://asklingxi.com/zh-tw/books/wuxing-jingji/34-eryun/02-suiyun)转录提供正文检索候选，但底本未标定，站内次序与古目录不同，不能证明原刻篇序，更不将断语当经验有效性证据。

**同一馆藏号的书目冲突及13bb限定。** [长书阁SJ_JSG K3-437](https://jsg.aks.ac.kr/dir/view?catePath=%EC%A3%BC%EC%A0%9C%EB%B6%84%EB%A5%98&dataId=JSG_K3-437) l57–94著录半郭21.2×14.6cm、34卷6册，册签禮樂射御書數；[同馆SJ_LIB 116678](https://jsg.aks.ac.kr/dir/view?dataId=LIB_116678) l53–66明列相同K3-437、MF35-143~4、三印及册28.3×19.3cm，却记半郭21.5×14.8cm、10行20字。两记录同物件候选高度一致，非两个版本；13bb不得把前一记录无明列的行数外推为11行20字。行数、尺寸及是否同板须实际正文原叶裁决；SJ_JSG作者栏/定义明、正文南宋之冲突仍保留。直接点击SJ_LIB第6册（页面链接20）返回14116437字节超限，仍未读到卷34正文。馆方[服务说明](https://jsg.aks.ac.kr/etc/guide?type=02) l38–44与[馆方wiki原图指南](https://dh.aks.ac.kr/jsg/index.php/장서각_고서_원문자료_열람) l6–32说明有公开高分辨率影像服务，不等于已经获得本书单叶。只保留公开来源路线，不猜测图像端点。

**跨版本研究的候选反方。** 公开[《八種五行精紀箋訂》凡例](https://www.xingmao.co/products/%E5%85%AB%E7%A8%AE%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80%E7%AE%8B%E8%A8%82%E4%B8%80%E4%BA%8C-%EF%BD%9C%E6%9D%8E%E9%8F%98%E6%BF%A4%E3%80%81%E8%8E%8A%E5%9C%93%E6%A0%A1%E5%AE%9A%EF%BD%9C%E4%B8%81%E9%91%AB%E8%8F%AF%E3%80%81%E6%9D%8E%E7%8E%A5%E7%92%87%E6%A0%A1%E9%96%B1%EF%BD%9C) l204–221列日本藏34卷再刊本、延世/奎章阁系统、国学本、台藏张氏抄本、明/清抄本、九行本、湖南残本，提出若干同板和抄本祖本假说。该商业页面公开文字仅用作现有校勘研究线索，不买书、不取付费内容、不承认“宋刊本再刊本”为独立定年结论。凡例第九条归延世/国学同刻板十二行类，而SJ_LIB著录10行，CNTS著录11行，必须核实际半叶而非消除冲突。凡例“樂樂射御書數”与SJ_JSG“禮樂射御書數”也有差异；保留，不能仅据该称呼绑定馆号。书格公开讨论列尊经阁文库、全南大学等馆藏候选，但未取得日本具体第一方馆号，不能新增物件或谱系边。现代编校者的分组不是已完成原叶审查。

**查重、限制及NEXT。** 本轮实际查旧checkpoint 308458字符及root976889字符：22947/023031404017511、CADAL02091343、06857目录及7533808921945833506在checkpoint命中并复用；LIB_116678、1lmyjarao38z7、八種五行精紀、尊經閣/尊经阁在二者零字面命中，不代表279片全库零命中。R9补LIB_116678/116678/1lmyjarao38z7/1l9qoaxis2vii/八種五行精紀/八种五行精纪/尊經閣/尊経閣/前田育徳会/小琅嬛福地/九行本/延世本/國學本。暂不发布新来源或谱系边。下一轮在保持R8未发布及R9未结的前提下，优先追日本馆藏号、台湾张氏抄本及韩国真实卷34单叶；限定访问尝试，若仍受限则保持OPEN并推进相邻历史广度。59 OPEN五P0、Q不足项不关闭，transmission_impact=NONE，core CLOSED，不终验。


### 13bd. 《五行精纪》张氏抄本复制链复核、韩国活字残本扩展与现代子平断代争议（2026-11-28）

同对话基线HEAD `04f866ec5446b2737aed5b35a070d47f8fd5d323`、tree `98a9ffe1f774cadb9312b2f5536b004b41a0c94f`，近三提交及13bc读取，六权威绑定6/6，五P0不变；初读21 Actions 16 success/5 in_progress，后复核20 success/1 clean-training-system in_progress。[精确HEAD连续性run46107426150](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46107426150) job140863194556实际日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。继续仅写原checkpoint候选证据，不改变六权威输入/R8 pin/QUERY。

**复用而非发现：13ZM已核张氏本三方关系。** 实读 docs/research/TIANWEN-13ZM-WUXING-JINGJI-SONG-YUAN-CATALOG-AND-MANUSCRIPTS-R1.md（2026-11-16）及13ZN附录。其已核 2621 第1册p2 与06584 p2、2621第6册p56与06584 p445 字列及印记吻合，故两个数字替身仅计一底本页影组；两组抄本卷末均为卷33；故宫联合目录平圖012111-012116早已登记候选。当前checkpoint/root字面零命中并不意味以前没有研究，13ZM直接反证。13bc目录〈论二运〉与13ZM原页目录〈论三运〉明确有异读，优先保留原页证据和现代转录歧义；13bc文字不作已裁定篇名，后续须同页逐字核对。13ZM/13ZN早已核得陈氏/马氏书目传承及钱曾32卷，不重复准入。

**真正新增的复制链限定。** [数字典藏联合目录6367905](https://catalog.digitalarchives.tw/item/00/61/2a/a1.html) l25–62 为故宫汇入元数据，平圖012111-012116、清琴川张氏小琅嬛福地精抄本、六册；点击其原始资料仅到[故宫古籍系统首页](https://rarebooks-maps.npm.edu.tw/index.php) l14–21，公告2024-06-30起线上影像免账号，2024-04-01暂停实物提阅；未取得单件图档，不据免登录公告推定本书目标影像已取得。[NCL-06584 Commons备份](https://commons.wikimedia.org/wiki/File:NCL-06584_五行精紀.pdf) l107、123–144、168明确索书号6584、六册、同一版本名称、445页、上传原文件名12729_1.pdf。此次实际点击page1 960像素图（[直接图](https://thumb.wikimedia.org/wikipedia/commons/thumb/5/51/NCL-06584_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf/page1-960px-NCL-06584_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=commons.wikimedia.org)），目验题识三十四卷、廖中撰及两印，题识卷数不是存卷数；尝试page444/445缩图均不可访问，未重新目验末叶，复用13ZM旧原图。**新线索：** [Commons备份项目《國圖代管原平圖古籍微片》清单](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/Rare_Books_%26_Special_Collections,_National_Central_Library/國圖代管原平圖古籍微片) l698–708明确列NCL-06584。它是第三方整理的备份目录，不是逐件第一方交接凭证，但支持故宫藏品与国图代管微片属于复制链、而非两独立抄本的工作假说，和13ZM页影一致性相容；不据之确定平圖012111-012116=6584或国图/故宫实物移交年份。中国国图[2621末册209456](https://commons.wikimedia.org/wiki/File:NLC892-2621-209456_五行精紀_第6冊.pdf) l123–135明确卷29–33，点击PDF返回10942231字节超限；无新增末卷正文证据。日本查日本语五行精紀、五行精記、尊経閣/尊經閣/前田等，取得[CiNii BB0486696X](https://ci.nii.ac.jp/ncid/BB0486696X) 仅东京大学藏2010华龄郑同点校本，非日本古藏再刊本；书格论坛、现代编校说明仅传闻及编校者声明，仍无日本第一方古本馆号。避免反复搜同一入口。

**新韩国残本候选。** [韩国国家数字图书馆镜像 CNTS-00047968483](https://commons.wikimedia.org/wiki/File:CNTS-00047968483_五行精紀._卷30-33-_寥中(宋)_著.pdf) l122–144：乙亥字本卷30–33，4卷1册零本、9行17字、半郭22.0×15.5cm，索引M古023-72-79、印尙擇/李春熙印/蒼史、KOL000000585、master_bib_no21792462、G701:B-00047968483。otherNumber=1495字段意义未明，不当刊年。实际点击page1图目验封面“五行精紀”、尺标与馆签，未见正文卷数或印刷技术；LOD直接入口不可访问。与高丽大学18–21乙亥字本同9行17字，不证明同版；与34卷木板本CNTS-00047981911明确不同目录对象。该4卷本不含卷34，不参与末卷字形投票。[清州直指全球藏品000846](https://globaljikji.org/home/sub.do?menukey=3401&mode=view&no=364&page=22) l88–102，朝鲜木活字本残1册卷12–16，11行20字；馆目半郭29.0×19.0cm接近整册29.2×19.0cm，保留量测疑点。内容图直接点击GIF格式不支持，e-book JJ_000846_01仅空页面，未读原字。该目录的木活字分类与韩国11行20字木板本并列，说明版式相同不等于印刷技术相同。原光大学候选据[韩国学中央研究院实录wiki](https://dh.aks.ac.kr/sillokwiki/index.php/오행정기(五行精紀)) l8–23、40–56标乙亥字本、34卷6册、刊年未详；属现代解题，未获大学第一方馆号/末卷，不将其视为原页恢复。

**现代断代反方与可证伪命题。** [韩国2019博士论文RISS T15377041](https://www.riss.kr/link?id=T15377041)，作者황금옥（汉字姓名未核），圆光大学韩国文化学，172页及金属活字印本附录，RISS详细页l587–634、721–728实读书目及公开摘要，未读正文/附录。作者据《五行精纪》未引徐子平而反对五代说；此为待审学术推论，不是原文/出生年代实证。须区分编纂范围、引名/不引名、术语机制及文本留存，缺署名不能单独否定人物存在。还须复核其“明代中国失传”“2009刘国忠发现”的说法与13ZM/ZN现存抄本及钱曾目录，不能将现代重新识读等同首次发现。后续对照徐子平署名的珞琭子注本、所引书目和古法/日干法的机械层次，不靠单一作者推断断代，不将命理断验主张当作已实证。

**查重、边界及NEXT。** 实读checkpoint312094字符、root976889字符，平圖012111/6367905/NCL-06584/000846/T15377041/BB0486696X/CNTS-00047968483字面均无命中，但13ZM实读已发现前两组老记录，因此明确撤销任何“新发现故宫本”的表述。其余候选待279片全库去重；R9补原平圖古籍微片/平圖012111-012116/6367905/00/61/2a/a1/06584/12729_1.pdf/CNTS-00047968483/KOL000000585/21792462/M古023-72-79/000846/JJ_000846_01/T15377041/783f7e4cc176d5fb/황금옥/원광대학교/BB0486696X。R8发布和R9仍未解除，当前追加仅作候选研究保全。下一步停止重复整册PDF和日本无编号检索，优先解决R8已准备大对象发布边界、领取有效R9全库查重；并沿可公开核读的早期子平注本署名/原页与朝鲜制度传承做广度复核。卷34原叶、实际刊年及其篇名争议均OPEN；59 OPEN五P0、Q不足项、transmission_impact=NONE、core CLOSED、不终验。


### 13be. R9前批全库查重结果保全及韩国/台湾版本专项查重（2026-11-29）

远端基线HEAD `4aaa2d2bd8b104755c1dc50bd6b7bdcf3fde9549`、tree `9aeb8cfb4dd23b6c4874820df7503584d9d27add`，六权威绑定6/6，21 Actions全部success，五P0复核不变。[精确HEAD continuity run46107593229](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46107593229) job140863708759实际日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、候选新checkpoint中旧request预期STALE_CHECKPOINT。正式1.1587.0、1499来源/279分片、222/222、819/581、59 OPEN五P0，core CLOSED。

**领取并持久化真实前批查重结果**（注意当前正式request为PASS，R8候选隔离工作树中request才是STALE_CHECKPOINT；两者不能混淆）。验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190；结果由上述成功日志提取，未截断：

```json
{"query_id":"15FF-R7-cross-period-primary-witnesses-20261128","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"6191233a1e58797456e5266f34528f5232bd0ac6","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":4,"per_term_matching_files":{"P.3175":0,"Pelliot chinois 3175":0,"P.t.127":0,"Pelliot tibétain 127":0,"S.3724":0,"S.11415":0,"五姓を説く敦煌資料":0,"漢—回鶻文合璧":0,"汉—回鹘文合璧":0,"NCL-06580":0,"06581":1,"ZHSY000626":0,"00693":0,"121839":0,"李燕陰陽三命":0,"李燕阴阳三命":0,"NLC-06599":0,"敬一堂":1,"NLC416-11jh010455-35296":1,"NLC416-13jh002326-46443":0,"NLC416-17jh002578-109774":1,"Gujin_Tushu_Jicheng,_Volume_470":0,"EAP1294/2/33":0,"Iyer":0},"hits":[{"path":"docs/research/TIANWEN-13ZR-JINGXUAN-MINGLI-YUEYAN-SOURCE-SHARD-R1.json","blob_sha":"86b8c68c0bb07ba69356fa2e0bfc59d54df066d3","terms":["NLC416-17jh002578-109774"]},{"path":"docs/research/TIANWEN-14A-NCL06599-GENGCUNJI-SOURCE-SHARD-R1.json","blob_sha":"edd639092ff8a5fea7b9575bbc0e9dd38a342b2f","terms":["敬一堂"]},{"path":"docs/research/TIANWEN-15BD-ZIPING-ZHENQUAN-NLC416-1776-HU-PREFACE-SOURCE-SHARD-R1.json","blob_sha":"780f16358cd8dded7ce3e527a63ff04a9afd6df4","terms":["NLC416-11jh010455-35296"]},{"path":"docs/research/TIANWEN-15DH-REPUBLICAN-ZIWEI-GUANCELU-SOURCE-SHARD-R1.json","blob_sha":"727629df90ab505ff4f3ec33ecae7aefc11ae09d","terms":["06581"]}],"truncated":false}
```

四个命中分片均按精确blob SHA实读。前三项分别对应已登记EXT-TIANWEN-13ZR-NLC416-JINGXUAN-MINGLI-YUEYAN-1935、EXT-TIANWEN-14A-NCL06599-GENGCUNJI-QING-MS（06599本虽有敬一堂真命中，但带连字符的NLC-06599字面零命中）、EXT-TIANWEN-15BD-NLC416-ZIPING-ZHENQUAN-HU-1776-RECEIVED-IMAGE，均复用不重登。第四项06581只在15DH第6页的SHA-256 `0e06581ace96a120c24cfcdec299b037c781e2b73b264b9d39cf51c1ad3fca81` 内偶合，非古籍馆号实质命中。Iyer/EAP零命中仅指正式1499来源，不含R8待发布分片；绝不能重复准入。其余零命中仅字面范围，不排除同物件其他别名/未登记历史检查点中的已核证据。先前13ZM已核故宫/06584即典型反例。此次解决的是这一批24词的全库查询及命中消歧，不是R9所有历次候选的穷尽去重。

**R8发布边界复核。** 当前CI生成候选完整ledger 4,076,303 UTF-8字节、blob `7f9799d56bfe3e3f5265ae55fc7488b0c4b622bb`，候选1019检查点、正式仍1018；直接以该精确SHA调用GitHub fetch_blob返回404 NOT_FOUND，故不能借既有blob挂接完整事务，也不宣称远端没有任何同内容的外部备份。此前大对象传输失败仍有效，不重复无效写入、不修改Actions权限、不借旧contents:write workflow。既有R8 prepare脚本六权威及候选分片pins全部保留，只有QUERY pin随这次新请求更新，且仍绑定同一旧checkpoint、同一manifest。六来源的有限准入内容、原始历史和测试均不变。R8候选新checkpoint下此新request仍应STALE_CHECKPOINT。

**下一批实际查询请求已构建**：15FF-R9-jingji-east-asian-witnesses-20261129；request blob `99cf55568cfec079389d13de9a20285492b65d64`；24词：K3-437 / LIB_116678 / GC01822 / 奎中1822 / 000000134151 / 000000740556 / CNTS-00047981911 / KOL000021672 / CNTS-00047968483 / KOL000000585 / 21792462 / JJ_000846_01 / M古023-72-79 / 平圖012111 / 平图012111 / 00/61/2a/a1 / NCL-06584 / 12729_1.pdf / T15377041 / 황금옥 / 八種五行精紀 / 八种五行精纪 / 尊経閣 / BB0486696X。本轮同一原子提交替换QUERY及prepare脚本的QUERY pin、追加本记录；无需修改任何权威状态文件、R2视图、工作流或CI测试。待精确HEAD CI成功后读取新请求日志，逐一核真命中和误命中，优先复用13ZM/ZN及13bb–bd证据；仍有大量前批候选须分批检索，不据本轮命中数宣布全面查重完成。

**NEXT。** 先领取新请求全库结果，验证旧R8重放仍成功；保持R8原子发布待解决。除非有具备正常Git写权限且能承载4MB完整对象的执行通道，不重复传输、不迁移数百直接读取者。继续从已登记珞琭子注本与《五行精纪》目录/原叶对比徐子平署名、活动年代、年干/日干锚点及朝鲜命课学书目；保留卷34原叶、南印度实际方盘、跨文明技术中介与所有五P0。此次不新增史料数或谱系边、不改变研究语义状态、不终验，transmission_impact=NONE。


### 13bf. 徐子平人物叙事与日主术式分离、明《已瘧编》直接传文及现代正反研究（2026-11-29）

同对话远端基线HEAD `623018e6f206d871fefaf8a8f6ff05bc6134ca00`、tree `8281dd7ae5b3b03c1a45a3660fad8e6c655f0af9`，近三提交和13be实读，六权威绑定6/6，五P0保留。21 Actions中20 success/1 clean-training-system in_progress；[精确HEAD连续性run46175183692](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46175183692) job141072152980实际日志62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、候选隔离工作树request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**领取13be专项全库查询**。验证程序blob 3387254ce53ec0a1f1a3b779291e0c40997bf190，精确成功日志：

```json
{"query_id":"15FF-R9-jingji-east-asian-witnesses-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"99cf55568cfec079389d13de9a20285492b65d64","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"K3-437":0,"LIB_116678":0,"GC01822":0,"奎中1822":0,"000000134151":1,"000000740556":1,"CNTS-00047981911":0,"KOL000021672":0,"CNTS-00047968483":0,"KOL000000585":0,"21792462":0,"JJ_000846_01":0,"M古023-72-79":0,"平圖012111":0,"平图012111":0,"00/61/2a/a1":0,"NCL-06584":0,"12729_1.pdf":0,"T15377041":0,"황금옥":0,"八種五行精紀":0,"八种五行精纪":0,"尊経閣":0,"BB0486696X":0},"hits":[{"path":"docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json","blob_sha":"2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4","terms":["000000134151","000000740556"]}],"truncated":false}
```

唯一命中分片实读，EXT-TIANWEN-13ZU-KU-WUXING-740556已登记高丽大学乙亥字《五行精纪》同书目控制号，卷18–21、26–29；复用而非重登13bb的000000134151。13ZM/ZN已核06584与故宫书目关联候选虽在此次字面查询零命中，也必须保留。另13ZU已经登记1430取才、1445习业、经国大典及1555注解、1644紫微数/斗数同一供词、1797考试变更等制度层，13bb注解并非全新史料。其余零命中仅该24词及正式来源范围，不能作为全历史检查点或语义无重的证明。

**复用既有子平史纲。** 实读13ZO报告及三条来源分片（d1b4e09b8d74517633b8517ba06bb4129aacb26f）与BAZI历史纲81313字符。13ZO已有宋代题名、1127/1128后出传文序跋、1578《三命通会》卷11原页、清四库两辑本及钱曾四家署名；15BO已有1555朝鲜《经国大典注解》称宋朝人、其学东斋徐大升传授、定格局；14F/H及13ZY已有朝鲜徐大升印本及藏版；史纲也已记录《三命通会》卷七子平说辩中徐君易/徐居易、冲虚子、僧道洪故事、承认传法变化。不得把后出署名当宋人实物，不能因1555传授方向措辞就裁定师承反转，需原叶语法和时代对读。

**新增直接传文对照：明刘玉《已瘧编》。** 实读[识典HY5912](https://www.shidianguji.com/zh/book/HY5912/chapter/1kuso97ilswf9) l14–16，其一段分“相传”宋有徐子平精星学、“予闻之隐者”五季徐居易及华山同隐传说、今推子平祖宋末徐彦昇三层。紧接下一段独立解释年月日时与日主的重要性，将时由日生、日积为月岁作为传统理论理由。故后世子平术式明确用日主与具体创始人身份是两个不同证据命题：即使人物传说未证，不代表日主方法不存在；反之日主方法存在也不能确证某人创始。原文“日躔于子宫则谓之子时”是该明人解释，不能直接等于现代真太阳时算法或黄道十二宫/地支十二时辰的严格天文定义。该篇日主说明未单独给出十神取格完整法，不能据此判全部子平规则已齐备。与[四库徐题本提要](https://zh.wikisource.org/zh-hant/珞琭子三命消息賦註_(四庫全書本))对比，清馆臣节引刘玉并明示事迹无可考，对术家传闻存疑；非独立五代人物证人。刘玉所说徐彦昇与徐大升是否同一、姓名/字/号如何传写须原版及其他独立史料；不先行合并。[维基《已瘧编》](https://zh.wikisource.org/zh/已瘧編)本轮find未定位居易目标，不能作作品缺文判断。[《说郛续》卷17识典CADAL02097302](https://www.shidianguji.com/zh/book/CADAL02097302/chapter/1laxa5izs5r17) 检索摘要可见同文，实开目录作“巳瘧𦇒”疑OCR字，find未定位完整目标，非第二原叶证人。

**版本物件线索。** [台湾国图汇入联合目录15226-1449](https://catalog.digitalarchives.tw/item/00/08/71/55.html) l39–62著录1647顺治丁亥两浙督学李际期刊本；点击第一方入口仅到古籍检索首页，尚无精确影像。不把1647版刻当刘玉撰年。[CiNii BA63412764](https://ci.nii.ac.jp/ncid/BA63412764) l120–139、226–255记1939商务印书馆《已瘧编及其他二种》，据稗乘本影印；为可追复制链，不是明代物件。未确认识典HY5912所据底本是否这两组中任何一组；没有目验目标原叶、不升原字等级。原书/清刻/民国影印/现代电子转录分别计。

**真正的学术对立组。** [刘国忠《徐子平相关事迹辨证》](https://dylc.cbpt.cnki.net/portal/journal/portal/client/paper/72ba655ac5704901e32ba76f2d1e4d3b)，东岳论丛2009,30(05):140–143，实际公开摘要及参考文献l63–103，质疑传统人物事迹及地位，指出韩愈墓志“所直日辰”歧义和以正史目录缺载断书存亡之风险。[董向慧《徐子平与“子平术”考证——兼与刘国忠先生商榷》](https://dylc.cbpt.cnki.net/portal/journal/portal/client/paper/ec7674a0155c74d1af85936fba3ff7e2)，2011,32(02):98–103，DOI 10.15981/j.cnki.dongyueluncong.2011.02.013，实读公开摘要和参考文献l63–109。其相反主张五代末宋初徐子平改年命纳音为日干正五行、后经冲虚子道洪至徐大升系统化；注释中承认徐题珞琭子注的真实作者难考，并以内容兼存古新术式支持早期形成和作者可能性。此二论文相互对话，不是两份独立古代物证；本轮没有取得全文，不代作者补论证、不付费。董氏所列首尔大学微缩子平渊源和戴冠《濯缨亭笔记》为可追来源入口。与13bd韩国2019论文摘要形成观点三角，不能仅凭人数投票。未来分别验证：人物最早可定年署名、术式最早可核原叶、书目与传抄物件、师授边独立见证；秘授可解释证据缺口但不能作为存在的实证，缺载本身亦不能单独证明不存在。保持两体系及deterministic core独立，不做预测。

**查重及NEXT。** 实读旧checkpoint319956字符、BAZI纲81313字符、root976889字符，徐居易在史纲4处已见，HY5912/15226-1449/BA63412764/两论文ID/董向慧/已瘧編等在三处字面未命中，不代表279片无重。新请求15FF-R9-ziping-attribution-and-counterarguments-20261129，blob `96aefe6aa3d04b1b0999e8e36df5ee64b5c8f0f3`，24词：已瘧編 / 已疟编 / 巳瘧編 / 巳疟编 / 己瘧編 / 徐居易 / 徐君易 / 徐彦昇 / 徐彥昇 / 董向慧 / 徐子平相关事迹辨证 / 徐子平相關事跡辨證 / 72ba655ac5704901e32ba76f2d1e4d3b / ec7674a0155c74d1af85936fba3ff7e2 / 10.15981/j.cnki.dongyueluncong.2011.02.013 / HY5912 / 1kuso97ilswf9 / CADAL02097302 / 1laxa5izs5r17 / 15226-1449 / 00/08/71/55 / BA63412764 / 濯纓亭筆記 / 濯缨亭笔记。同原子提交保全本结果、替换QUERY与prepare的单一QUERY pin；六权威输入、候选分片、原测试及权限不变。下一轮领取该请求，读命中并消歧，优先可访问的刘玉原刊/戴冠原文及相反研究具体引证，复核徐彦昇、徐大升与徐居易的异名归属。R8发布大对象阻碍未解除，仍不新增正式史料/图谱边或关闭未决，transmission_impact=NONE，59 OPEN五P0，core CLOSED，不终验。


### 13bg. 子平祖师叙事的旧来源复核、戴冠目标段落再定位及《徐氏笔精》传本分层（2026-11-29）

同对话基线HEAD `a3fa27b2000ec393d8ad0857041f391469229654`、tree `1617fb88f935a480f6596e5ef1d93f31216bc54a`，近三提交及13bf实读，六权威绑定6/6，五P0保留。21 Actions中20 success/1 clean-training-system in_progress。[精确HEAD连续性run46175442445](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46175442445) job141072946860实际日志62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、隔离候选request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**领取13bf专项全库查询**，验证脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志：

```json
{"query_id":"15FF-R9-ziping-attribution-and-counterarguments-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"96aefe6aa3d04b1b0999e8e36df5ee64b5c8f0f3","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":2,"per_term_matching_files":{"已瘧編":0,"已疟编":0,"巳瘧編":0,"巳疟编":0,"己瘧編":0,"徐居易":1,"徐君易":1,"徐彦昇":0,"徐彥昇":0,"董向慧":0,"徐子平相关事迹辨证":0,"徐子平相關事跡辨證":0,"72ba655ac5704901e32ba76f2d1e4d3b":0,"ec7674a0155c74d1af85936fba3ff7e2":0,"10.15981/j.cnki.dongyueluncong.2011.02.013":0,"HY5912":0,"1kuso97ilswf9":0,"CADAL02097302":0,"1laxa5izs5r17":0,"15226-1449":0,"00/08/71/55":0,"BA63412764":0,"濯纓亭筆記":1,"濯缨亭笔记":0},"hits":[{"path":"docs/research/TIANWEN-15BV-ZIPING-MING-RETROSPECTIVE-SOURCE-SHARD-R1.json","blob_sha":"1a9dd466aa8e63bbbff34d2562ed0f2481f278fb","terms":["徐居易","徐君易"]},{"path":"docs/research/TIANWEN-15CM-YUAN-MING-LIAO-RUCHUAN-AND-ZIPING-ATTRIBUTION-SOURCE-SHARD-R1.json","blob_sha":"5300290c2edb2fb8bfa2855e12c58179d475a813","terms":["濯纓亭筆記"]}],"truncated":false}
```

两分片全部实读：15BV已经登记四库三命通会子平说辩；15CM九记录包含戴冠、徐氏笔精及1632国图馆目，也已登记元朱德润、许有壬、元明舒頔的文集。徐彦昇字面零命中不等于无相关旧证，15CM的英文notes已有Xu Yansheng。复用15CM、15BO、14H实读报告，不把早年徐大升传本或人物说法再作新发现。

**15CM来源定位的前向勘误（并非否定作品存在）。** 15CM将戴冠段落绑定识典[CADAL02096808卷八](https://www.shidianguji.com/zh/book/CADAL02096808/chapter/1lcsmp59nmrkf)，并记“年月時”；本轮实际open显示77行，find沈誠、子平均无命中；另一组[CADAL02056556卷八](https://www.shidianguji.com/book/CADAL02056556/chapter/1lmqefp7ibfae)75行，沈诚、子平亦未命中。两组均可读到中段天文、易学及杂记内容，但未核到目标。CTEXT 508205/948271实际返回403；维基《濯纓亭筆記》明确未录完，find子平无命中。故现阶段应将15CM该具体URL的目标文字绑定标作RECHECK_TARGET_NOT_LOCATED，保留旧登记及其原状态历史，不把旧笔记当本轮复核成功，也不据网页未命中断言卷八原本缺文。博客转述沈诚不能替代古叶。先前“年月時/年月日時”异文仍为待核候选，不裁定三柱或四柱。15CM其他独立材料不受此定位冲突牵连。待后续正式语义更新时在原来源分片的前向修订记录反映；本轮不修改权威分片或提高证据等级。

**可追版本线索。** [2022明代研究38期论文参考文献](https://ming.cnhis.ncnu.edu.tw/wp-content/uploads/2022/07/ming38_02Wang_full.pdf)检索摘要明确列中国社科院历史所图书馆善本室藏1547华察刻本；[成功大学学位论文书目](https://thesis.lib.ncku.edu.tw/thesis/detail/2d8017c9b1b999edbb55c2d1b6b39ea0/?seq=1)检索列2002续修四库影印复旦藏1547华察刻本。两条为二级引用线索，非已绑定原书馆号或目标页，不将相同刊年直接等同物件。两组CADAL上传清单可追02056558、02096808–10；[02056558第三册](https://commons.wikimedia.org/wiki/File:CADAL02056558_濯纓亭筆記（三）.djvu)129页、3.06MB，元数据未注明具体底本刊年，本轮仅查目录，未通读图像。[哈佛说郛第130册428497408](https://commons.wikimedia.org/wiki/File:Harvard_drs_428497408_說郛_v.130,_續目錄.pdf)著录1646，馆号T 9100 0122(0130)、Alma 990067959630203941，2016数字复制，含戴冠书题；属丛书收录，尚未证含沈诚目标段，不算完整独立抄本。所有上述路线不付费、不猜页号。

**另一实际收到文本与物件分离控制。** 实开[国图来源识典NGJ89241199902629748712卷八](https://www.shidianguji.com/book/NGJ89241199902629748712/chapter/1lvnrce65a0xa)l231–233，题“子平”，与15CM已登记SK1821本的叙述相合：先称宋代徐子平，继称居易五季人，另以宋末彦升为后世所祖。此为另一电子转录的正向复核，不是已目验1632原刻或独立古代人物见证。其[台湾国图07191影像目录](https://commons.wikimedia.org/wiki/File:NCL-07191_徐氏筆精.pdf)著录1632邵捷春刻、9行18字、八卷六册、430页/32.02MB，印记元澄、澤存書庫、國立中央圖書館收藏。15CM已有07191馆目，复用，不将新数字URL变成新增物理本；目前未核目标页，且未绑定NGJ与07191同本。日本[国立公文书馆3611568](https://www.digital.archives.go.jp/file/3611568)搜索返回江户初抄本、林罗山旧藏、307-0172、四册八卷，直接open403；[早稻田イ05 01381](https://www.wul.waseda.ac.jp/kotenseki/html/i05/i05_01381/index.html)实际l5–38为七册抄本、抄年未详、1632序、桂香蔵記及大島印，原图入口403；[CiNii京都大学BB19590851](https://ci.nii.ac.jp/ncid/BB19590851)l137–160为三册抄本、1631/1632序、9行18字、松蘿館印；[关西大学BA74415119](https://ci.nii.ac.jp/ncid/BA74415119)l124–155为四册、1632序、釈誉淳印。物件、序年、抄年独立，皆未读目标古叶。CiNii以徐𤊹（xu, bo）著录；15CM用徐㶿，暂保留作者异体字/编码待核，不无证归一或另立作者。四处日本记录是传本比较候选，非四份独立祖师史料。刘玉、徐氏笔精相似叙述与清四库提要明引刘玉并存，不能以重复叙述累加为宋人事迹证实。

**查重及NEXT。** 实读旧checkpoint324595字符、史纲81313字符、root976889字符，对02056556/02056558/02096809/02096810/428497408/990067959630203941/48712/1lvnrce65a0xa/NCL-07191/3611568/307-0172/i05_01381/BB19590851/BA74415119等均零字面命中；已读15CM原分片却有07191，故绝不能把上述有限搜索当全库去重。新请求15FF-R9-dai-xu-edition-witnesses-20261129，blob `3c91048ccd712c8da8cb757fb5e3d11d7d661c58`，24词：CADAL02056556 / CADAL02056558 / CADAL02096808 / CADAL02096809 / CADAL02096810 / 428497408 / 990067959630203941 / 02097309 / NGJ89241199902629748712 / 1lvnrce65a0xa / NLC892-411999026297-48712 / NLC892-411999026297-48759 / NLC-07191 / 3611568 / 307-0172 / i05_01381 / BB19590851 / BA74415119 / 徐𤊹 / 徐㶿 / 華察刻本 / 华察刻本 / 沈誠 / 沈诚。同原子提交仅替换QUERY、更新prepare单一QUERY pin及追加本检查点；六权威输入、R8六来源、既有测试与权限不变。下轮领取精确HEAD查询日志并核命中；优先寻找戴冠实际目标叶、徐氏笔精原图及两者的引文来源。若原图仍受限，保留勘误和OPEN并转向已登记的宋元四柱方法/朝鲜徐大升原页，不反复无效检索。R8大对象发布仍未解除，59 OPEN五P0、core CLOSED，transmission_impact=NONE，不终验。


### 13bh. 《五行精纪》卷十七天官乡、地官乡的120组合重放与年命取官边界（2026-11-29）

同对话基线HEAD `313a47f74bafe54c80e18f30fc27c59cc3eccbff`、tree `06d03d1dc071185c7087aa63540d59f67508e5cf`，近三提交及13bg续接点已读，六权威绑定6/6、五P0不变；21 Actions中20 success/1 in_progress。[精确HEAD连续性run46175726497](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46175726497) job141073821769实读62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、隔离候选request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**领取13bg专项查询**，验证脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志：

```json
{"query_id":"15FF-R9-dai-xu-edition-witnesses-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"3c91048ccd712c8da8cb757fb5e3d11d7d661c58","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"CADAL02056556":0,"CADAL02056558":0,"CADAL02096808":1,"CADAL02096809":0,"CADAL02096810":0,"428497408":0,"990067959630203941":0,"02097309":0,"NGJ89241199902629748712":0,"1lvnrce65a0xa":0,"NLC892-411999026297-48712":0,"NLC892-411999026297-48759":0,"NCL-07191":0,"3611568":0,"307-0172":0,"i05_01381":0,"BB19590851":0,"BA74415119":0,"徐𤊹":0,"徐㶿":1,"華察刻本":0,"华察刻本":0,"沈誠":1,"沈诚":0},"hits":[{"path":"docs/research/TIANWEN-15CM-YUAN-MING-LIAO-RUCHUAN-AND-ZIPING-ATTRIBUTION-SOURCE-SHARD-R1.json","blob_sha":"5300290c2edb2fb8bfa2855e12c58179d475a813","terms":["CADAL02096808","徐㶿","沈誠"]}],"truncated":false}
```

命中分片已实读，复用15CM-Dai、Xu两既有记录及13bg前向定位勘误，不能据零字面命中断言07191未登记。戴冠及徐氏笔精目标原叶仍未取得，遵从广度优先，转向可核收文及已有实物规则。实读14U、14W、15CG、15CN四份报告：已有年为本/日为主和年为主/日为本两种措辞；15CG已用卷18三例验证年干食神与日干起时可并存，并报告卷17纳音真官例，不把本次研究伪装成首次发现年命机制。

**卷17收到文本定位。** 实开[瞿氏本另一路识典转录](https://www.shidianguji.com/book/7533808921945833506/chapter/1l9qoajj1byge) l23–39，明确同篇含年干与月干相克、年干与月支相克、干支官星配合、禄命身三种官、纳音受合化五行克等机制。其l30“吴官乡”疑字，以[维基收到文本](https://zh.wikisource.org/zh-hant/五行精紀)及[2621识典卷17](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvnn3hh5u)搜索提取所见“天官乡”对照；后二者find精确词未命中，不声称其全文页位重核。l30“已亥庚”等转录疑字保留，不径改原字。本次直接open 2621分册209417失败；06857分册114453返回37,007,952字节过大，未取得可截图的目标PDF；故仅作收文分析，不升级原页等级。原叶定位应依15CG卷18开始前的卷17实际叶序，不预设PDF页码即目标叶。两电子转录若同底本非独立古籍证人。

**新机械复算：区分固定表与谓词。** 以14U、14W已经验实的起月法，十干按甲=0至癸=9编号，月支从寅=0到丑=11；月干序号为 (2*(年干序号 mod 5)+2+月支序号) mod 10。正五行木火土金水顺生排列，克年干者为年干五行序号加3模5。实际用JS完整遍历10年干×12月支=120组合，固定表与纯生克谓词对读如下：

|年干|天官乡传表|月干克年干所得全部干支|地官乡月建|
|---|---|---|---|
|甲|午未|庚午 辛未|申酉|
|乙|辰巳|庚辰 辛巳|申酉|
|丙|辰巳|壬辰 癸巳|亥子|
|丁|寅卯|壬寅 癸卯 壬子 癸丑|亥子|
|戊|寅卯|甲寅 乙卯 甲子 乙丑|寅卯|
|己|戌亥|甲戌 乙亥|寅卯|
|庚|戌亥|丙戌 丁亥|巳午|
|辛|申酉|丙申 丁酉|巳午|
|壬|申酉|戊申 己酉|辰戌丑未|
|癸|午未|戊午 己未|辰戌丑未|

天官乡传表20项全部满足月干克年干，纯谓词实际24项，丁年壬子/癸丑、戊年甲子/乙丑四项为反例（传表未列），不能自动补入或把简述当充分必要条件。若只取首轮十个干位，数学上可重现20项，但“作者有意截首轮”仍是假说；须核原叶及其他版本，亦不可改为正官专取异阴阳，原表含同阴阳和异阴阳。地官乡以月支本五行而非月干取克年干，正五行十二支全遍历24项，和传表完全相合；不将月支五行同藏干、人元司令、月令格局合并。这里只验证规则组合，不验证文献中的富贵论断或预测效力。

**同词异术的对照。** l23–24一种“真官”明确不用纳音，要求官干及生旺等条件；l35–39另一“真官”则以合化五行克纳音为准，甲戌火遇丙辛水为例，亦有变官为鬼的附加条件。15CG原页已见该甲戌例；本次补的是作用域并列及固定表的反例，不把同名化为一公式。禄命身三等官又分别依各自五行输入。当前没有充分证据判定这些段落同时形成于南宋或均出同一作者。应区分年干主锚、日干起时的计算锚、日主十神分类锚、月令取格的季节锚。现行排盘核心保持CLOSED，不新增天官乡或地官乡运行时规则，不以传统命例当真实预测样本。

**现代传播待检线索。** 检索结果中[NLC416-13jh001663-59235《命理集成》](https://upload.wikimedia.org/wikipedia/commons/c/c3/NLC416-13jh001663-59235_%E5%91%BD%E7%90%86%E9%9B%86%E6%88%90.pdf)和[NLC511-16002983-74216](https://upload.wikimedia.org/wikipedia/commons/e/e5/NLC511-16002983-74216_%E5%91%BD%E7%90%86%E9%9B%86%E6%88%90.pdf)均有天官乡/月干制岁干等字面搜索定位；仅索引线索，未开原PDF、未定年或验证页图，不当成古代独立票或直传证据。

**查重与NEXT。** 实读旧checkpoint329568字符、BAZI纲81313字符、root976889字符，所检天官乡/地官乡及三个卷17 URL片段、两个命理集成号未命中；15CG已实读确有相关真官原页，故不作全库无重判断。新请求15FF-R9-jingji-official-star-mechanisms-20261129，blob `7330fa900bea93e3c1e819a37787888902252e58`，24词：天官鄉 / 天官乡 / 地官鄉 / 地官乡 / 月干制歲干 / 月干制岁干 / 月建制歲干 / 月建制岁干 / 1l9qoajj1byge / 1lmyjab24e2i6 / 1lnvyvnn3hh5u / NLC416-13jh001663-59235 / NLC511-16002983-74216 / 真官 / 交互官格 / 生成官 / 夾官祿 / 夹官禄 / 三等官庫 / 三等官库 / 甲戌納音火 / 甲戌纳音火 / 林開五命論官神 / 林开五命论官神。同原子提交保存实际查询、机械结果，替换QUERY和prepare单一QUERY pin，六权威输入及测试/权限不变。下轮领取结果并对照《三车一览》官星印绶篇、卷19财星与真五行，优先比较实际锚点；戴冠原叶、徐大升原序与R8大台账发布继续OPEN。保持1499/279、59 OPEN五P0、core CLOSED，transmission_impact=NONE，不终验。


### 13bi. 方氏《三车一览》官印锚点、卷十九真财及鬼财的多五行机制重放（2026-11-29）

同对话基线HEAD `2062ad4ea9e0af6f8052b0f847475933896dc7a3`、tree `34892e7684b418c5cb6a40489dace22f5fa66abb`，近三提交、13bh续接点已读，六权威绑定6/6、五P0不变。21 Actions中20 success/1 in_progress。[精确HEAD连续性run46175960942](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46175960942) job141074551152实读62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、隔离候选request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bh专项查询**（验证脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：

```json
{"query_id":"15FF-R9-jingji-official-star-mechanisms-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"7330fa900bea93e3c1e819a37787888902252e58","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"天官鄉":0,"天官乡":0,"地官鄉":0,"地官乡":0,"月干制歲干":0,"月干制岁干":0,"月建制歲干":0,"月建制岁干":0,"1l9qoajj1byge":0,"1lmyjab24e2i6":0,"1lnvyvnn3hh5u":0,"NLC416-13jh001663-59235":0,"NLC511-16002983-74216":0,"真官":0,"交互官格":0,"生成官":0,"夾官祿":0,"夹官禄":0,"三等官庫":0,"三等官库":0,"甲戌納音火":0,"甲戌纳音火":0,"林開五命論官神":0,"林开五命论官神":0},"hits":[],"truncated":false}
```

本结果仅证明所列24词在正式登记的根及全部279分片中的字面零命中。15CG已见真官原页，13t/u及13bh已存专题研究，不能将其重新包装为新发现。R8发布未完成，本轮不增登记。

**方氏《三车一览》卷三实际收文。** [识典SDZJ0478卷三](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzw4zqxpn)l27–40全文显示同阴阳之克为鬼、异阴阳之克为官，官所生同阴阳之食神为印绶，且在食神段明确以年为主。其批评《化成书》正偏官、管成官的说法，并非否定所有现代偏官规则，而是特定历史争论。复用14W乙亥字本卷二p42、47–48原图证据及1261序的晚出实物传承；本次卷三仅核电子收文，未新目验卷三原叶，未绑定SDZJ与英国图书馆15212-e.8物件为同底本。

实际用JS遍历十天干，官星为异阴阳且克指定干者；印绶为官星所生同阴阳干，等价于异阴阳且生指定干者。甲辛癸、乙庚壬、丙癸乙、丁壬甲、戊乙丁、己甲丙、庚丁己、辛丙戊、壬己辛、癸戊庚，10/10组与今法指定干的正官、正印配对同构，古例输入不必是日干。显干测试（不查藏干、不还原历日、不判富贵）：

|卷三命例|四柱收文|年干官/印|日干官/印|显干检验|
|---|---|---|---|---|
|叶龙图|甲子 己巳 癸未 辛酉|辛/癸|戊/庚|年2/2、日0/2|
|沈通判|庚子 丁亥 己丑 庚午|丁/己|甲/丙|年2/2、日0/2|
|傅状元|戊子 甲寅 甲寅 甲子|乙/丁|辛/癸|两者0/2，原文明取甲为年干戊的鬼，非日干甲的比肩|

叶、沈的文字解释与年干测试一致；傅例是同阴阳克制的独立控制，不能称官印齐全。傅例文本冠嘉泰二年而戊子与1202壬戌不合，可能是科举事件纪年而非出生纪年，保留待核不改四柱。秦太师例在该卷为庚午丁亥乙未壬午，与15CG《五行精纪》庚午己丑乙卯壬午月、日不同；同年干庚及食神壬午不能证明其为同一实际出生记录，也不能静默选盘，两组年干起月、日干起时的给定支配干均相合。术式配对、人物实证、传本命例可靠性分别记录。

**卷19真财、又天财与鬼财：指定五行体系不能互换。** 实读[维基卷19](https://zh.wikisource.org/zh-hant/五行精紀)l5267–5346、[瞿氏转录](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjad4zcsvn)l328–499、[2621转录](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvqxghstk)l308–463。两识典真财中间两组缺字，维基完整，不把维基擅补进原字。五组完整收文以传统合化名义五行（甲己土、乙庚金、丙辛水、丁壬木、戊癸火）映射，JS复算：甲己→丙辛（土克水）、丙辛→戊癸（水克火）、戊癸→乙庚（火克金）、乙庚→丁壬（金克木）、丁壬→甲己（木克土），5/5。是两组名义五行相克，不等于实际天干成化条件成立，也非日主正偏财。又天财乙亥纳音火、乙庚名义金，庚为乙之合干，复算火克金。生合财十组第一干为指定干同阴阳所克者，第二干为该财干的五合对手，10/10；不据同构将其解释为日主偏财格成格。

鬼财两层谓词：对方真五行克本干真五行，同时本柱纳音反克对方真五行。对收文六组用传统六十甲子纳音和合化名义五行复算，丁卯/丁酉纳音火、本干丁属木、乙庚属金；戊寅/戊申纳音土、本干戊属火、丙辛属水；乙酉/乙卯纳音水、本干乙属金、戊癸属火。6/6双谓词成立。收文四干中见干的表述与实际成对出现/成化条件不擅扩充。三等财库以甲子为例：禄干甲木取土财、库辰；命支子水取火财、库戌；身纳音金取木财、库未。维基l5333文意完整；两识典写“子命属金”及“水墓在未”或“术”之疑字，按内部演算可提出木墓/金为身候选，不宣布已校定古叶；土墓辰仍按该条历史规则，不并入其他十二长生土寄宫方案。15CG卷18年干食神与13t天财已核，不重复计证。所有收文的财富、官位与性别断语不作预测事实。

**实际增量及边界。** 10组官印、两个显干锚点对照及一个鬼例、5组真财、10组生合财、6组鬼财可复算；这些是局部术式映射，不能当模型准确率或真实命例验证。原叶级证据未新增，尤其卷三目标页和卷十九真财缺文须原影复校。全库零命中不代表未登同物件或其他章节。史纲81313字符及根976889字符实际查SDZJ0478/1lcpfzw4zqxpn/生合財/鬼財/財綬等零字面命中，14W、15CG及13t已有相邻证据。新请求15FF-R9-sanche-jingji-wealth-resource-anchors-20261129，blob `8f6c81ac030d791728af7b0ed2f0f44c6a81fb3b`，24词：SDZJ0478 / 1lcpfzw4zqxpn / 1lmyjad4zcsvn / 1lnvyvqxghstk / 論官星印綬 / 论官星印绶 / 葉龍圖 / 叶龙图 / 沈通判 / 傅狀元 / 傅状元 / 生合財 / 生合财 / 鬼財 / 鬼财 / 真財 / 真财 / 真五行 / 財綬 / 财绶 / 祿命身三等財庫 / 禄命身三等财库 / 財庫發金格 / 财库发金格。同原子提交保存本记录、更新QUERY和prepare单一QUERY pin，六权威输入、原测试和权限不变。下一轮先领取结果，再优先核卷三原叶及秦太师跨书命例异文、月令取格与印绶的锚点；R8正式发布、戴冠原叶和全部历史未决仍OPEN。保持1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE，不终验。


### 13bj. 秦太师跨书命例的宋历朔日、节气月与独立生日史料控制（2026-11-29）

同对话基线HEAD `4e7764159ade619d818ca52880767bccafb47077`、tree `1db20aa16e1c19754d293d2c01eff2028182b1dc`，完整树六权威绑定6/6，近三提交、13bi续接点、五P0复核。21 Actions中20 success/1 in_progress。[精确HEAD连续性run46176179203](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46176179203) job141075296453实读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、候选隔离request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0，core CLOSED。

**领取13bi专项查询**，验证脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志：
```json
{"query_id":"15FF-R9-sanche-jingji-wealth-resource-anchors-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"8f6c81ac030d791728af7b0ed2f0f44c6a81fb3b","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"SDZJ0478":0,"1lcpfzw4zqxpn":0,"1lmyjad4zcsvn":0,"1lnvyvqxghstk":0,"論官星印綬":0,"论官星印绶":0,"葉龍圖":0,"叶龙图":0,"沈通判":0,"傅狀元":0,"傅状元":0,"生合財":0,"生合财":0,"鬼財":0,"鬼财":0,"真財":0,"真财":0,"真五行":0,"財綬":0,"财绶":0,"祿命身三等財庫":0,"禄命身三等财库":0,"財庫發金格":0,"财库发金格":0},"hits":[],"truncated":false}
```
只为24词在正式1499记录中字面零命中，不是13bi各物件及旧检查点全历史无重。

**两种受读命例的实际复核与限定。** [方氏《三车一览》卷三](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzw4zqxpn) l30 实读庚午、丁亥、乙未、壬午，处于食神同窠论；未新获原叶。[《五行精纪》卷18](./TIANWEN-15CG-WUXING-JINGJI-18-FOOD-SPIRIT-REFERENCE-STEM-R1.md)两抄本原页已核庚午、己丑、乙卯、壬午，复用，不当本轮新增原图。维基全书find目标未命中，搜索第三方转录可得同句，不作为独立古叶。《三命通会》卷八当前四库/通行电子页面find秦檜/秦桧无命中，虽第三方文本搜索可定位人名，未核完整四柱，暂不确认为第三命例见证。两书同称秦太师、同年及时、同年干食神且同窠；未有同时代出生时刻材料，不先验同一人实际生辰。

**新增独立历史事件控制（收到文本，不是原叶）。** [《宋史》卷473](https://zh.wikisource.org/zh-hant/宋史/卷473) l229 载绍兴二十五年十月秦桧卒年六十六；以虚岁口径推1155-66+1=1090，仅作元祐五年庚午假设的相容控制。 [李心传《建炎以来繫年要錄》卷147](https://zh.wikisource.org/zh-hans/建炎以來繫年要錄/卷147) l408–410 绍兴十二年末癸未记因秦桧生辰赐宴、此后成例；[卷150](https://zh.wikisource.org/zh/建炎以來繫年要錄/卷150) l362–364 绍兴十三年乙巳记辞生日赐宴，后叙引赵甡之遗史。分别为赐宴事件/辞宴事件，不是出生档案，不能推断每次宴请或辞宴即生日当天。现代陈磊[《故宫博物院藏南宋佚名〈八相图〉考》公开转载](https://m-news.artron.net/19700101/n965711.html)称秦桧生日十二月二十五日，为二级研究支持，未核其原始出生依据或画卷原字；不以该文直接证实出生时辰。1142十二月己未朔至癸未差24日=25日；1143十二月癸未朔至乙巳差22日=23日（辞宴可早于生日）。两组日期实际依[宋辽金元朔闰异同表](https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html) l3256–3284 重放，不能当两个独立生日证人。

**新增历日—月界对照，实际运行 Swiss Ephemeris 2.10.03 / Moshier 太阳视黄经。** 该朔闰表l2396–2413元祐五年十月壬辰朔（1090-10-26）、十一月辛酉朔（11-24）、十二月辛卯朔（12-24）、次年正月辛酉朔（1091-01-23）。表头称公历但未明确历法转换；实用儒略历日期配合日干支公式逐项验证相合，不能把日期默认为逆推格里历；[《续资治通鉴长编》目录](https://zh.wikisource.org/zh-hant/續資治通鑑長編)卷452也列元祐五年十二月辛卯起，目标全文直开不可访问，仅目录交叉控制。以 04:00 UT 作东亚午时附近测试坐标（非出生地点/历史时制裁决），公式 JDN=floor(JD+0.5)，干支索引=(JDN+49) mod60（甲子0），使用 swe.julday(...,JUL_CAL)、swe.calc_ut(...,SUN,FLG_MOSEPH)，实际输出：

|儒略历|逆推格里历|JDN|干支日|视太阳黄经|宋历月日|
|---|---|---:|---|---:|---|
|1090-10-26|1090-11-01|2119479|壬辰|218.73572|十月初一|
|1090-10-29|1090-11-04|2119482|乙未|221.76412|十月初四|
|1090-12-24|1090-12-30|2119538|辛卯|278.72366|十二月初一|
|1090-12-28|1091-01-03|2119542|乙未|282.80137|十二月初五|
|1091-01-17|1091-01-23|2119562|乙卯|303.12848|十二月廿五|

二分法50迭代求视黄经阈值，UT儒略历：225°立冬1090-11-01约08:51；255°大雪1090-11-30约21:38；285°小寒1090-12-30约07:48；315°立春1091-01-28约21:38。只作现代天文回算控制，不宣称为宋朝官方实测或精确历史UT；历史历法平气、ΔT及地方时仍须另证。两候选距离节界多日，分钟精度不影响此次分类。在1090庚午年相关范围，方氏乙未日10月29日落在宋历十月，但现代太阳节气仍为戌月，五虎遁庚年配丙戌；后一个乙未日12月28日落在宋历十二月、现代子月（戊子），不能补作丁亥月。故方氏原例在**农历序月方案**可以复现丁亥，现代节气月方案下不相容；这只是单例可区分条件，不能据之证明方氏全书采用朔望月换柱。五行精纪乙卯日1091-01-17儒略历是宋历十二月廿五、太阳黄经在285–315间，年庚午、己丑月、乙卯日两套月界均相容，乙日午时按五鼠遁得壬午。若把上述日期直接作为逆推格里历1月17日，则日干支不同，不能静默混用。该组与生日史料控制更相容，不是出生午时/原命真实的终裁；两命例均保留，不以人物官位或性格反推择盘，不当预测验证。

**后续与限制。** 本轮将月令/格局细研暂让位于实际可证伪的月界对照；复用14U明1600年本月令提纲、日干主本实物原页，区分月支的历法产生与月令格局的使用，不能用后代月令格局倒定宋例。原叶未新增、朔闰表及史籍收到文本尚需物件核验，宋代实际节气算法仍未复算。R8大台账仍无已验证可写通道，不重复先前4MB失败，不变更权限。新请求15FF-R9-qin-case-calendar-controls-20261129，blob `0d0dd50f983093d8e4d079e2ee8c82df30e7887e`，24词：秦太師 / 秦太师 / 秦檜 / 秦桧 / 秦侩 / 庚午丁亥乙未壬午 / 庚午己丑乙卯壬午 / 建炎以來繫年要錄 / 建炎以来系年要录 / 卷147 / 卷150 / 5914773 / LiaoJinYuan_calendars_simp / 元祐五年 / 元佑五年 / 紹興十二年 / 绍兴十二年 / 八相圖 / 八相图 / 965711 / 十二月二十五日 / 2119562 / 1lcpfzw4zqxpn / NLC511-023031404018765-26590。同原子提交保全查询、历日结果及新请求，更新prepare单一QUERY pin；六权威及测试不变。下轮先领取结果，沿《三车一览》有关月建/月节的明确原文和其他古例检验两月界假说，核卷三目标原叶、历代历法及独立命例事件文献；随后继续月令格局与印绶锚点。1499/279、59 OPEN五P0、core CLOSED，transmission_impact=NONE，不终验。


### 13bk. 方氏《三车一览》节候起运与月界分离、梁克家及留正两组历日控制（2026-11-29）

同对话基线HEAD `095c37326a72e08088eeef743cccbc3a429cc6e1`、tree `7a18c2b515e0dae792c2a755998e7292fde1caa0`，完整树未截断、六权威绑定6/6，近三提交及13bj续接点已读，目标分支open PR列表为空（不推断其他分支PR状态），五P0不变。21 Actions中20 success/1 in_progress。[精确HEAD连续性run46176504412](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46176504412) job141076313422实读62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、候选隔离request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bj全库查询**（脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-qin-case-calendar-controls-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"0d0dd50f983093d8e4d079e2ee8c82df30e7887e","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"秦太師":0,"秦太师":0,"秦檜":0,"秦桧":0,"秦侩":0,"庚午丁亥乙未壬午":0,"庚午己丑乙卯壬午":0,"建炎以來繫年要錄":0,"建炎以来系年要录":0,"卷147":0,"卷150":0,"5914773":0,"LiaoJinYuan_calendars_simp":0,"元祐五年":0,"元佑五年":0,"紹興十二年":0,"绍兴十二年":0,"八相圖":0,"八相图":0,"965711":0,"十二月二十五日":0,"2119562":0,"1lcpfzw4zqxpn":0,"NLC511-023031404018765-26590":0},"hits":[],"truncated":false}
```
仅为指定24词正式登记字面零命中，不是旧研究检查点无重。R8大台账仍没有验证通过的发布通道，不降门禁、不改权限、不重复大blob传输。

**起月与起运分离的正证。** 实读[方氏卷一](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfztgs6fje) l47–54：五虎遁起月歌诀只定年干和月支的对应，未明定以朔或节换月；起胎元、坐命为另项。起大运明确按性别/阴阳分别数至前后节候，三日一岁；以甲子命三月十五、四月初二立夏为例，书中17日折5岁8个月，另一逆数清明十三日折4岁4个月；算术17×4=68月、13×4=52月相合。若以普通日期差并假定三月大30日，则30-15+2=17；三月十五至初二差13日；示例未给实际年份，不逆造朔历，不能证明朔月大小/实际起运分钟。书中用农历日期描述节候，证明其可同时使用两类时间坐标，但不直接决定月柱的边界。[卷二论四柱](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lmbsufmz69dy) l11、18–20明确生月的作用与运元从生月起十年一宫；并无此处可核的月界裁决。卷一/卷二find对節返回无命中但open正文实际存在節候，故不把find阴性视作全书缺文。卷三l22用月建与日月合解释六合，不是出生换月操作说明。14W卷一p42先前已见原图，复用；本轮open英国图书馆乙亥字本第一分册PDF返回63,882,820字节超限，未获新原叶、未核原图上的句读。

**预先确定同一取样段落中的两例而非只选有利反例。** 实读[卷三](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzw4zqxpn) l27：梁丞相绍兴三十年魁丁未、癸卯、癸亥、癸丑；留丞相己酉、丙子、甲辰、壬申。梁之科举身份可由[《宋史》卷384](https://zh.wikisource.org/zh-hant/宋史/卷384) l160核对梁克家1160廷试第一，留对应[《宋史》卷391](https://zh.wikisource.org/zh-hant/宋史/卷391) l213留正1206七月卒年78。梁同传l172记1187六月卒年60；虚岁推算1128戊辰，与方氏丁未1127相差一年，而若按已过生日的实足年龄则1127可为60。因此不能单用年岁判定误字或选择年柱。留按虚岁1206-78+1=1129己酉相容，实足岁口径另须核，未取得其独立生日。

**非命理类生日证据：梁克家。** [周必大《文忠集》卷110](https://zh.wikisource.org/wiki/文忠集_(周必大,_四庫全書本)/卷110) 收《賜叅知政事梁克家生日詔》题注二月三日；[《宋历科状元录》卷五](https://www.shidianguji.com/zh/book/CADAL02037142/chapter/1l7ltrr72p15m) l160署乾道七年二月三日，引用周必大所作生日诏及次年诏。两文本为同一诏的不同传文，不能当两个独立生日票；后出汇编不能代替原诏实物。本轮实读电子传文，未开其PDF，未获诏原叶。诏日与生日相容，但仍不等同出生档案。梁生年未由诏直接定年。

**实算历日控制。** 使用上一轮[宋辽金元朔闰异同表](https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html) l3009–3054：1127二月辛酉朔儒略3月15日；1128二月乙卯朔3月3日；1129十一月丙子朔11月14日、十二月乙巳朔12月13日。实际运行 Python swisseph，swe.julday(y,m,d,4,s.JUL_CAL)，JDN=int(JD+0.5)，干支=(JDN+49)mod60，swe.calc_ut(...,SUN,FLG_MOSEPH) 太阳视黄经，revjul(...,GREG_CAL)转换；仅04UT的日内控制，不是历史地点时制或宋官方平气。

|儒略日|逆推格里历日|JDN|干支|太阳视黄经|宋历月日|
|---|---|---:|---|---:|---|
|1127-03-15|1127-03-22|2132768|辛酉|0.41167|二月初一|
|1127-03-17|1127-03-24|2132770|癸亥|2.38040|二月初三|
|1128-03-03|1128-03-10|2133122|乙卯|349.30514|二月初一|
|1128-03-05|1128-03-12|2133124|丁巳|351.28688|二月初三|
|1129-11-14|1129-11-21|2133743|丙子|238.51122|十一月初一|
|1129-12-12|1129-12-19|2133771|甲辰|267.02940|十一月廿九|

梁方氏丁未年癸亥日在二月初三，黄经345°至15°区间为卯，丁年癸卯月；癸日丑时配癸丑。1128虚岁候选同一农历生日为戊辰年乙卯月丁巳日，非方氏原四柱，时柱无证不补。留己酉年甲辰日在十一月廿九，黄经255°至285°为子，己年丙子月、甲日申时壬申；早前十一月初一太阳尚在亥月，月内确有两套月界差异，但留例本身发生在重叠区间。两例均能机械重放原月时干，且月支两方案均相容，分类为NON_DISCRIMINATING；梁生日支持月日、年岁计数口径仍OPEN，留生日未证、不能据此确认时辰。三例合并：秦为仅农历序月相容的1例，梁留为2例两制相容；零仅节气月相容例。样本非穷举、含年岁和命例可信性限制，**不能确立整书采用农历换月，也不能用2个重叠例当节气法反证或支持**。月界、起运、原盘真实性、断语预测有效性分别处理。现行八字月柱规则不变。

**NEXT及查重。** 新请求15FF-R9-sanche-month-and-birthday-controls-20261129，blob `00b3c75f1ad8974ece2e5343449fb15f05e0ce89`，24词：1lcpfztgs6fje / 1lmbsufmz69dy / 梁克家 / 留正 / 梁丞相 / 留丞相 / 丁未癸卯癸亥癸丑 / 己酉丙子甲辰壬申 / 宋歷科狀元錄 / 宋历科状元录 / CADAL02037142 / 1l7ltrr72p15m / 6897654 / 周必大生日 / 梁克家生日 / NLC892-411999021039-45764 / NCL-02496 / 建炎元年 / 建炎二年 / 建炎三年 / 2132770 / 2133124 / 2133771 / 三車一覽命書詳論。与本报告及prepare单一QUERY pin同原子提交；原六权威、R8候选分片、测试权限不变。下轮领取结果，优先从已核同篇寻找有独立生年/生日且落朔节差异区间的命例，兼检反方向（仅节气相容）例；若无可验证样本转回月令取格与文献体系，不无限延长单点。尚未获得方氏月界明文、古叶新证或宋官方节候重算；R8入库、全部五P0保持未决。1499/279、59 OPEN、core CLOSED、transmission_impact=NONE，不终验。


### 13bl. 傅行简生年证据的循环引用排除与月界非区分命例（2026-11-29）

新大对话固定启动语恢复：HEAD `1bf0816a1ec39f7ce14410fe273d931d39ebab42`、tree `77d2ee040690670fc1187673acd4553aae73ddd5`，R1→R2，六权威绑定6/6，目标分支open PR为空，最近五提交与13bk实际断点已核；五P0全部审阅并保持原状态。21 Actions中20 success、clean-training-system仍in_progress（读取时）；[精确HEAD连续性run46176780653](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46176780653) job141077166307成功日志实际读62遗漏测试、9项R2测试及R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。恢复视图1.1587.0、1499来源/279分片、222/222、819/581、59 OPEN五P0、core CLOSED；当前语义指针15FF-R7仍为正式登记状态，实际研究断点为其后的未准入13bk记录，两者不得混同。普通大current-state读取空，raw读取400；以成功门禁及六真实blob绑定的R2恢复视图代替例行权威大文件读取，不把空正文当已读。

**领取13bk查询**，验证脚本blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志：
```json
{"query_id":"15FF-R9-sanche-month-and-birthday-controls-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"00b3c75f1ad8974ece2e5343449fb15f05e0ce89","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"2132770":0,"2133124":0,"2133771":0,"6897654":0,"1lcpfztgs6fje":0,"1lmbsufmz69dy":0,"梁克家":0,"留正":0,"梁丞相":0,"留丞相":0,"丁未癸卯癸亥癸丑":0,"己酉丙子甲辰壬申":0,"宋歷科狀元錄":0,"宋历科状元录":0,"CADAL02037142":0,"1l7ltrr72p15m":0,"周必大生日":0,"梁克家生日":0,"NLC892-411999021039-45764":0,"NCL-02496":0,"建炎元年":0,"建炎二年":0,"建炎三年":0,"三車一覽命書詳論":1},"hits":[{"path":"docs/research/TIANWEN-14W-XUANSOU-FANG-SANCHE-SOURCE-SHARD-R1.json","blob_sha":"ffca6fec24176fb6f53b4e7d1f6d7036c91b133c","terms":["三車一覽命書詳論"]}],"truncated":false}
```
实际读命中14W分片ffca6fec24176fb6f53b4e7d1f6d7036c91b133c，所见为KORCIS英国图书馆方氏本馆目和同一物件影像；复用14W，不重复登记，不将识典电子本认定为同物件。其余23词零字面命中只限正式登记范围，不意味着旧研究无重。

**独立身份与出生证据必须分离。** 实读[方氏卷三](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lcpfzw4zqxpn) l40 傅状元嘉泰二年戊子、甲寅、甲寅、甲子。[宋史卷38](https://zh.wikisource.org/zh-hant/宋史/卷038)的受读条目载嘉泰二年四月己巳赐傅行简等进士，可作人物/科举事件控制，不能作出生年日证据。另[宋史全文卷29下](https://zh.wikisource.org/wiki/宋史全文_(四庫全書本)/卷29下)载同一赐进士事件置于五月叙述，月份位置差异保留，非本轮出生问题的裁决，不能当两个独立生日证人。[全宋诗/全宋文人物资料的搜韵转载](https://sou-yun.cn/QueryAllusion.aspx?key=%E8%91%97%E4%BD%9C&page=2&type=Others)将1168生年归据《宋历科状元录》。实际逐行复核[该书卷七](https://www.shidianguji.com/zh/book/CADAL02037142/chapter/1l7ltru2mt5pi) l181–201：身份籍贯后注明无考，随即明确引《三车一览》四柱，与方氏戊子、甲寅、甲寅、甲子一致。此处不另载独立生年/生日；因此1168可以是由同一命例戊子年回推的结果，不能把《全宋诗》人物条目—《状元录》—《三车一览》合成三个独立生日/生年证据。这里只证明所读卷七该段的依赖关系，不断言全宋诗编者未见其他材料，也不将全书所有内容判作不独立。另同卷l224–242毛自知命例亦署三车一览（电子文有讹字），留待后续追核其原篇及独立生日。叶龙图、钱太尹、洪孚仲、张时举等检索未取得足以绑定生年生日的独立材料，不将姓名候选入正式图谱。

**傅例历日重放。** 在1168戊子年这一条件假设下，[宋辽金元朔闰异同表](https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html) l3688–3700 乾道四年正月甲子朔（儒略1168-02-11），二月甲午朔（03-12）。实际运行swisseph 2.10.03，Moshier太阳视黄经，04UT，JDN=floor(JD+0.5)，干支=(JDN+49) mod60：
|儒略日|逆推格里历|JDN|干支|视黄经|
|---|---|---:|---|---:|
|1168-02-11|1168-02-18|2147711|甲子|328.66658|
|1168-02-13|1168-02-20|2147713|丙寅|330.67229|
|1168-03-12|1168-03-19|2147741|甲午|358.51020|

注意：甲寅并非甲子后第二日（该日为丙寅）；甲寅索引50，正月甲子朔起29日内不存在甲寅。下一步按实际日期遍历立春至惊蛰范围复核是否存在甲寅，不能错把丙寅作甲寅。以现有三个数值控制，正月方案无解；待补节气区间检查后才可给出傅例完整分类。戊年甲寅月、甲日甲子时的配干关系本身成立，但不能补救日期冲突。未取得独立生年/生日及原叶，不判古籍错字、不判现实生辰。此为与秦、梁、留不同的有价值负面筛查，既不计入已证仅朔/仅节样本，也不按富贵事迹择盘。

**NEXT及证据边界。** 新请求15FF-R9-fu-xingjian-source-dependency-20261129 blob `bd02a110b81547aa1257d437767b221eea9a21bc`，24个字面查重词，同报告及prepare单一QUERY pin原子提交。先领取结果，完成1168立春/惊蛰区间逐日枚举及甲寅日候选，然后转回方氏月令与年/日锚点、同篇非循环独立材料；若无可验证新生日，不在单例长期循环，返回双体系广度主线。正式R8大台账未发布，无权限/测试改动；原页未新增，不将电子文本当原叶。六权威不变，1499/279、59 OPEN五P0、core CLOSED；transmission_impact=NONE（此处仅为候选引用关系，待正式证据准入），不终验。


#### 13bl 追加复算（同轮，forward-only）

完成上文尚待执行的区间枚举，而非把丙寅当甲寅。实际运行 swisseph 2.10.03 / Moshier，在1168-01-20儒略历04UT起连续60日，每日计算JDN、干支及太阳视黄经；04UT样本在315°≤黄经<345°者30日（儒略历01-29至02-27），甲寅索引50仅一日：**儒略1168-02-01／逆推格里历1168-02-08，JDN2147701，太阳视黄经318.609423°**。边界样本01-28=314.575358°、01-29=315.584454°、02-27=344.645407°、02-28=345.639071°。该甲寅日距离边界数日，不依赖分钟精度。复用[朔闰异同表](https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html) l3671–3700：乾道三年（1167丁亥）十二月甲午朔为次公历年儒略01-12；翌年乾道四年正月甲子朔为02-11；故02-01为旧历十二月廿一，按农历岁首/序月组合为丁亥年癸丑月甲寅日。按现代立春年界/节气月组合则戊子年甲寅月甲寅日，且甲日子时配甲子。对同一命例而言，出现与秦例相反方向的**条件性仅立春/节气组合相容**证据；傅例同时跨岁首和月界，不能将年界、月界当作两个相互独立的实证，也不能把现代太阳回算当宋历原始时刻算法。1168条件依赖方氏命例及同源后出引用，不是独立出生年证据；原叶未核、不确认真实生日或子时。秦例1个条件性仅朔月相容、傅例1个条件性仅节气组合相容、梁留2个两方案重叠相容；这一小组更不支持把《三车一览》全部命例强行归入单一换月方法。保留文本误写、传承命例异文、混用时间坐标等竞争解释，均不作终裁。下轮不重复本次枚举；领取本轮查询，优先返回月令格局/年日锚点，后续补独立生日原证。其余状态不变。


### 13bm. 年日主本的术语换位、还家与持印的纳音复算、月令六格的不同作用域（2026-11-29）

同对话基线HEAD `206dcaaa64a65f4cef871a10deed030a2fc899fe`、tree `ad8b1887a49fd16cdcd40de1ddc4a7f55f451a35`，六权威blob绑定6/6，前四提交与13bl追加复算均核；五P0保持原状态，21项Actions初读17 success/4 in_progress。[精确HEAD连续性run46177067223](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46177067223) job141078068875实际读62项遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED、四门禁PASS、候选隔离request STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bl查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-fu-xingjian-source-dependency-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"bd02a110b81547aa1257d437767b221eea9a21bc","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"2147713":0,"傅行簡":0,"傅行简":0,"傅狀元":0,"傅状元":0,"戊子甲寅甲寅甲子":0,"嘉泰二年":0,"嘉㤗二年":0,"1l7ltru2mt5pi":0,"CADAL02037142":0,"NCL-02496":0,"宋歷科狀元錄":0,"宋历科状元录":0,"全宋詩":0,"全宋诗":0,"全宋文":0,"乾道四年":0,"南宋館閣續錄":0,"南宋馆阁续录":0,"毛自知":0,"丁酉甲辰丙寅戊子":0,"1lcpfzw4zqxpn":0,"SDZJ0478":0,"宋史/卷038":0},"hits":[],"truncated":false}
```
仅24词在正式280个文件/1499记录中字面零命中，不意味着所有检查点、同源作品或物件无重。实际扫描八字史纲81313字符及本批旧检查点350525字符，复用15I、15T、14U、14W的宋明年日锚点成果；既有国图明万历本NGJ89241199902970167139及其卷二旧证，不作为新物件。下列是新增的跨书逐项规则控制，而非首次发现本/主二字倒置。

**1. 术语换位而非算法反转。** [方氏卷二论四柱](https://www.shidianguji.com/zh/book/SDZJ0478/chapter/1lmbsufmz69dy) l7以年为主、日为本，主强关联资荫、本强关联自立；l11明确生月的重要性在于扶抑本生年之日时福祸；l18仍按生年取官印财禄等。 [五行精纪卷10法海电子本](https://www.qiwentop.com/yizang/shu-shu/wu-xing-jing-ji/1/) l2938–2954，归引阎冬叟书，同样按年主/日本，年强配祖荫、日强配自立，另有纳音相克段。此为电子收文；[瞿氏卷10](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja469rqk3)与[2621卷10](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvc5tli5f)检索摘要均现还家/持印段但find未定位，未作原叶通校或计作额外独立证据。[三命通会四库系卷二](https://www.shidianguji.com/book/SK1610/chapter/1kf5v6ol1ufqd) l6、[维基四库卷二](https://zh.wikisource.org/wiki/三命通會_(四庫全書本)/卷02)改称年本/日主，却同样将年强对应祖荫、日强对应自立；[国图明万历本电子卷二](https://www.shidianguji.com/ens/book/NGJ89241199902970167139/chapter/1lvoreq7zrx9y) l299–309保留年主、日本文义（有脱字），还家、持印内容近同。这个事实补强“本主词位不能代替机械判断”，但不能将电子异文直接归因为刻本改字；印本脱漏、OCR、编辑、传承变异均待原叶。 [NLC416-13jh000156-94145扫描PDF](https://upload.wikimedia.org/wikipedia/commons/2/23/NLC416-13jh000156-94145_%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83.pdf) 提取正文重复严重，尝试截图第17个零基页返回18,622,972字节过限，页码未绑定，未取得目标原图、不以提取文本认定原字。

**2. 还家四组16项实算，排除过宽规则。** 使用JS遍历60干支，按30对纳音元素序列金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水计算，另取正五行干、支。以较完整维基四库及法海五行精纪电子收文为演算文本；识典巳亥等不合法干支只提出己亥候选，非原字裁决。结果：
|指定五行|收文干支|纳音序列|同类纳音数|
|---|---|---|---:|
|水|甲申、丙子、壬戌、癸亥|水水水水|4/4|
|火|丙寅、戊午、甲辰、乙巳|火火火火|4/4|
|木|己亥、辛卯、甲寅、庚寅|木木水木|3/4|
|金|辛巳、癸酉、庚申、壬申|金金木金|3/4|
总14/16。甲寅纳音水、干支正五行均木；庚申纳音木、干支正五行均金；以“同类纳音或干支正五行同属指定元素”作为探索性谓词可覆盖16/16，**不是已证充分条件**：同一60甲子枚举另产生收文未列的壬子（水）、丙午及丁巳（火）、乙卯（木）、辛酉（金），原文未说明穷尽与否。两异常可能源于纳音/正五行复合用法，也可能是传写异文；不将探索性谓词升格为确定规则，不扩大格局。另“乘旺气”的卯木、酉金为地支五行帝旺控制，不能只因字面含旺便和还家或月令取格混为一谈。需将早期阎氏引文、五行精纪实物及三命通会不同版本独立核读，现阶段仅确认所见收文具有同序例表和语义平行；共同来源、节引、直接抄录的方向仍待证。

**3. 持印的精确定义控制。** 同程序4/4：木癸未（纳音木、木墓未），金乙丑（纳音金、金墓丑），水壬辰（水、墓辰），火甲戌（火、墓戌）。[三命通会论正印](https://www.shidianguji.com/book/SK1610/chapter/1kf5v6v49s7xh) l7、9、14、28明确在此语境下正印为五行正库，另有水土壬辰、丙辰的扩展和库墓/纳音条件；[国图明万历本卷三](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvorewczyu5y) l150–154可核同一组收文，癸字有电子转录异文。五行精纪卷19两电子本检索摘要、法海l4989–4992亦见旧印与库墓。对照[三命通会卷五论古人立印食官财名义](https://www.shidianguji.com/book/SK1610/chapter/1kf5v78ool43u) l12，子平印绶以日干为参照、取生我者，而非同类纳音之墓库。举反例甲日：癸未之癸是正印（若只看干），但其在古法为木纳音正库而成立，并非因为癸生甲；乙丑之乙对甲为劫财，却是金纳音正库。两个谓词必须保留各自输入和依赖，不能把旧“正印/持印”统一归入十神正印；不把旧文断语作实证或启用断命功能。

**4. 月令的重要性与取格优先不是同一命题。** 方氏l11生月对本生年福祸有扶抑功能；[刻京台增补渊海子平大全卷四实法第一、第二](https://www.shidianguji.com/book/SDZJ0626/chapter/1lctut4t92tri) l65–69明确日干参照、月令优先选官印财杀食伤六格、其余柱辅助，l71–88另列从化优先的神趣八法，说明 even 同一汇编也可能有不同篇章取法，不应将前者无条件推广全书。复用14U/14T 1600明刊原页日主与提纲证据；本轮新核电子章节未确定为同一版本。[三命通会卷10四库系](https://zh.wikisource.org/zh-hans/三命通會_(四庫全書本)/卷10)检索摘要有月支财官优先、无可用方看他格的规定，find未定位，暂仅作为下轮核读线索。已有明刊说明明确的优先级，不足以推出古法“月应年”必然直传为子平月令六格。月令历法边界、四时气势、格局选择、岁运起点四层独立；不重复13bk–13bl历日枚举。另[三命通会明万历本卷三](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvorewczyu5y) l466明确区分五行精纪等与渊源渊海，复用15BV旧考据，不把明人追述当宋代同时期史实。

**NEXT及限制。** 新请求15FF-R9-natal-anchor-seal-home-20261129 blob `4fc748ae37c8bd629ca9fd091e6db57df3281dbd`，24词，和本报告、prepare单一QUERY pin原子保全。先领取精确HEAD结果，优先核阎氏旧引与五行精纪卷10/19原叶、明刊卷二本主词位与两异常、卷四六格与从化例；若同物件复用，不重复登记。没有新原叶、R8仍无已验证的大台账正式写入通道，不擅改权限、测试或候选准备机制。未入正式图谱、六权威不变、1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选关系及对照留检查点），不终验；不由新机械复算推断预测效力。


### 13bn. 五行精纪两类印法的第三传本页图控制、五类正库及阎东叟书目身份边界（2026-11-29）

同对话基线HEAD `ed07a33ad61d3ab13b1cb19ceef8c0de0298400b`、tree `f5053268d5620601a0b237eb49d884da3380b1df`，六权威绑定6/6、近四提交及13bm实际断点复核，五P0保持原态。21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46177316612](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46177316612) job141078838515实读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS，候选隔离查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bm查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-natal-anchor-seal-home-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"4fc748ae37c8bd629ca9fd091e6db57df3281dbd","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"主本還家":0,"主本还家":0,"本主還家":0,"本主还家":0,"主本持印":0,"本主持印":0,"主本乘旺氣":0,"本主乘旺氣":0,"閻冬叟":0,"阎冬叟":0,"閻東叟":0,"阎东叟":0,"1lmyja469rqk3":0,"1lnvyvc5tli5f":0,"1kf5v6ol1ufqd":0,"1lvoreq7zrx9y":0,"1kf5v6v49s7xh":0,"1lvorewczyu5y":0,"NLC416-13jh000156-94145":0,"1lctut4t92tri":0,"正印者乃五行之正庫":0,"癸未乙丑壬辰甲戌":0,"甲寅庚寅":0,"庚申壬申":0},"hits":[],"truncated":false}
```
只证24词在正式280文件1499条记录字面零命中，不等同全项目历史无重复。复读15CG，已有NLC2621及瞿氏06857两个物件卷18首叶、年干食神例、纳音真官；不能把正偏印阴阳关系当作此前完全未发现。本轮补韩国馆藏对象的页图控制及卷19五组正库完整复算，不重复命例历日。

**1. 第三物件的可见目标叶。** [Commons物件说明 CNTS-00047981911 第4册](https://commons.wikimedia.org/wiki/File:CNTS-00047981911_4_五行精紀.pdf) l107–139：来源National Digital Library of Korea，34卷6册，木板本，163页的第4册，馆号CNTS-00047981911、master_bib_no=21785735、UCI G701:B-00047981911。馆目镜像不等于已核馆方原记录，未确定实际刊印年代；馆目作者字段韩文、语种标签也不能直接代替原题。该册[PDF](https://upload.wikimedia.org/wikipedia/commons/f/fb/CNTS-00047981911_4_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf)提取文字可定位卷18首叶，实际尝试截图零基1、2失败（32722774字节限制）；转用Commons第二页公开500×709预览成功目验：[p2页面](https://commons.wikimedia.org/w/index.php?page=2&title=File%3ACNTS-00047981911_4_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf)，[实读页图](https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fb/CNTS-00047981911_4_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf/page2-500px-CNTS-00047981911_4_%E4%BA%94%E8%A1%8C%E7%B2%BE%E7%B4%80.pdf.jpg?utm_campaign=index&utm_content=thumbnail&utm_source=commons.wikimedia.org)。版心/页下1，右首卷第十八、论印绶；中列甲阳木用癸阴水为正印绶、生禄者谓之印绶，署金书命诀；左二列可见阳干生阴干、阴干生阳干为正印，阳干生阳干、阴干生阴干为偏印。只认上述可辨字段；歌诀局部及叶末续文不作完整逐字校勘，未取得原始字节哈希，不升级为原分辨率校勘/完整页证快照。该图不同于15CG中国馆藏两抄本，可能是第三独立物理对象；是否已在全库登记、其与两抄本祖本关系均待查，不做第三独立传承票或准入。对照[2621卷18](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvp6o9u03) l10–26 偏印句出现重复阴干、缺失阳干的电子异常，[瞿氏另一电子定位](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoakncg3za) l6 文义完整；后者卷标题转录错作第十，不能将该网页当新增物件。p2可见原字足以确认韩国这一传本文义，不能直接改2621原叶。指定参照天干与生它的干之阴阳关系才是此处规则，未写参照必为日干。JS遍历10干重放正/偏印分别为甲癸/壬、乙壬/癸、丙乙/甲、丁甲/乙、戊丁/丙、己丙/丁、庚己/戊、辛戊/己、壬辛/庚、癸庚/辛；规则与现代十神的局部配对同构，不足以证整个日主体系已形成。原书的命运断语不属于本轮测试。

**2. 同一作品的正库印完整五类。** [瞿氏卷19电子本](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjad4zcsvn) l57–85五组依次乙丑金、癸未木、壬辰水、甲戌火、丙辰土，强调本家印及日时、夹贵华盖等另加条件；l132–142水命见火印、火命见水印称偏印，非本家印亦有偏正印之称，l228–246又记录损气、鬼印、官印的条件。韩国同物件PDF提取l482–493也定位五组，但出现不合法的辛辰，甲戌缺火字，水命示例亦被提取错乱，不能据此断古本有错。试开Commons page36/37和相应500px页图均失败，尚未确定PDF页号与书内页号绑定；**未目验卷19正印原叶**。本轮新增为可复算的完整五组而不是13bm四组重复：JS60甲子纳音表验证金乙丑丑、木癸未未、水壬辰辰、火甲戌戌、土丙辰辰，5/5命中指定纳音及所列墓支；土墓辰仅为本条取法范围，不解决十二长生土寄宫争论。比较同一月日时干支时，纳音正库关系可与天干正印/偏印同时成立、相互独立或均不成立。例甲为指定干，乙丑天干乙是劫财，而古文金命遇乙丑可为本家印；癸未天干癸为正印而对木命也可为本家印，但两个谓词依赖不同输入。卷19所谓偏印也不能套现代偏印。故应保留“纳音墓库印”和“干神生克印绶”两条知识谱，而不写成正库印必然演变为十神印的单线结论。两体系在现存同一作品传文中并存；韩国卷19仅PDF提取和瞿氏电子收文旁证，物理共存证据尚待同物件原页核实。五项映射不是格局成格/预测准确率。

**3. 阎东叟身份的防误并。** [瞿氏卷1电子定位](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoa3zy0pp6)与[2621卷1](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyuxgcxwrn)可确认阎东叟名的电子受读（乙丑金正印等）；早期引书不是该人独立著作存世原本。另找到[通志四库系卷70诗评](https://zh.wikisource.org/zh/通志_(四庫全書本)/卷070)著录阎东叟《风骚格》五卷，定位[文渊阁0374册p484](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0374冊.djvu/484) l122–134（未校对转录），点击原图超时，尚未核原字。此为文学书目同名候选；不能据同名合并为禄命书作者，不能用通志著录年代给禄命书或命理人物定年；国史经籍志及集成转引也非独立身份证据。未找到可验证的独立阎氏禄命书版本/生平。保留东/冬异文；不无限搜同名，不定人物身份。

**NEXT及限制。** 新请求15FF-R9-jingji-two-seal-systems-20261129 blob `47c1686201f84229b9e13a85e306a83036eafbed`（24字面词）与本报告、prepare单一QUERY pin同原子提交。下一轮领取精确查询结果；先复核既有韩国馆藏对象和卷19首叶，若公开页图仍受阻保持OPEN，转向《金书命诀》《三命提要》引用链及子平印格的月令选格边界；返回广度框架，不将单个印法专题当全史。R8正式大台账仍无已验证写入通道，不改变权限、测试或准备机制。六权威未变，1499/279、59 OPEN五P0、core CLOSED；候选新证及关系暂存本检查点，transmission_impact=NONE（未正式准入），不终验。


### 13bo. 《三命提要》的年干锚点及五行十二运十五项反例控制、引书题名与后出文本依赖（2026-11-29）

同对话基线HEAD `e11b73f6d29f26eee1d9a1977a16cc43bcc423d4`、tree `268b0e67c4c38778d325edf280ca8067057c8cb5`，六权威绑定6/6、近四提交及13bn断点复核，五P0保持原态；21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46177543973](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46177543973) job141079550918成功日志实读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bn查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-jingji-two-seal-systems-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"47c1686201f84229b9e13a85e306a83036eafbed","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"21785735":0,"CNTS-00047981911":0,"G701:B-00047981911":0,"1l9qoakncg3za":0,"1lnvyvp6o9u03":0,"1lmyjad4zcsvn":0,"金書命訣":0,"金书命诀":0,"三命提要":0,"十干印綬貴位歌":0,"十干印绶贵位歌":0,"五行正印":0,"丙辰土印":0,"本家印":0,"玉霄寶鑑":0,"玉霄宝鉴":0,"風騷格":0,"风骚格":0,"閻東叟撰":0,"阎东叟撰":0,"通志卷七十":0,"0374冊.djvu/484":0,"天元變化書":0,"天元变化书":0},"hits":[],"truncated":false}
```
所列24词在正式280文件1499记录字面零命中，不证明同物件或历史检查点无重复。八字史纲81313字符、本检查点359659字符实际搜索，复用13ah已完成食合印等同现代食神与五合伙伴之配对控制及15CG卷18两个物件已有页证，不重复包装为新结论。

**1. 分清两段引文的作者标签及参照对象。** 实读[2621卷18](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvp6o9u03) l10–26、[维基收文](https://zh.wikisource.org/zh-hant/五行精紀) l4890–4896：甲用癸为印、生禄者为印段署金书命诀；正偏印阴阳配对及其四贵四平四忌条件段署三命提要，不能把两个段落全归一书。瞿氏另一电子定位1l9qoakncg3za缺金书命诀标签，不能据OCR缺漏否认另两文本所见标签。两件中国馆藏旧PDF直开分别失败/37MB超限，未新目验目标原叶，韩国卷19原叶仍未获取。此次不重试同一不可用大PDF。[2621卷3](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyv01dpw5c) l128–136及[瞿氏卷3](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyj9vmiqjob) l208–243明确太岁干为主，按四贵、四平、四忌分十二运；2621此段末署三命提要，瞿氏电子本该尾标签缺。二者不是新登记物件。[2621卷14](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvimrcpov) l309–348、[瞿氏卷14](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyja80qosh2) l333–376及维基l4229–4255又明确太岁干禄取官印、列阴阳干的贵神位置实例，维基末署三命提要。由卷3、14、18形成同一编纂作品内相互支持的年干参照解释，优于将卷18单独强解为日干；不能自动断定其全部引文均年干、更不能据此推定全书形成时代或独立原作者。尚未找到《金书命诀》《三命提要》可核独立原本及精确成书年。

**2. 实算十二运候选。** 卷3的四贵为胎、长生、帝旺、墓，四忌为死、绝、病、败（沐浴），其余冠带、临官（禄）、衰、养为四平。用卷14明确实例取样，丙丁及壬癸各自展开为两个干测试；己申、子由两传文的“生旺”及水土同宫的候选分配为长生、帝旺。乙申“申”由两个识典卷14文本共同支持，维基作“甲”不合法支位；壬癸卯死由2621及维基支持，瞿氏有“绝死”冗字；这些是受读层异文，不校改实物。实际JS枚举：五行候选统一顺行，木亥、火寅、土申、金巳、水申起长生；对照常用十干阴阳顺逆候选，甲亥乙午丙寅丁酉戊寅己酉庚巳辛子壬申癸卯起长生，阳顺阴逆。用长生沐浴冠带临官帝旺衰病死墓绝胎养循环表实际得到：
|干支|传文定位/候选拆分|五行统一|十干顺逆|
|---|---|---|---|
|乙申|绝|绝|胎|
|乙子|沐浴|沐浴|病|
|丙亥|绝|绝|绝|
|丁亥|绝|绝|胎|
|丙酉|死|死|死|
|丁酉|死|死|长生|
|壬巳|绝|绝|绝|
|癸巳|绝|绝|胎|
|壬卯|死|死|死|
|癸卯|死|死|长生|
|辛午|沐浴|沐浴|病|
|辛寅|绝|绝|胎|
|己酉|沐浴|沐浴|长生|
|己申|长生（生旺拆分）|长生|沐浴|
|己子|帝旺（生旺拆分）|帝旺|绝|
总15/15对4/15；去掉己申、己子两个细分候选仍13/13对4/13。11项差异来自共同规则，不是11个独立文献见证，更非预测准确率。此局部证据支持该段五行同向且土水同宫候选；不宣布所有宋书、所有长生层、所有土寄宫采用此法。甲丑及庚未所说禄库与木墓未、金墓丑不同，另有禄库术语作用域，未纳入同一表强配。天干印绶的阴阳正偏和五行十二运的方向是两个独立变量，不因前者分阴阳就默认后者阴逆。

**3. 明刊后续接受与复合文本问题。** [三命通会四库系卷10](https://zh.wikisource.org/wiki/三命通會_(四庫全書本)/卷10) l132–133仍保留太岁干及四贵四平四忌分类、五行自生旺墓等与月令辨清浊的语境。与五行精纪卷3/14存在实质近同，但该电子层不能认定直接抄自特定物件，且不代表后世日主法排除年命规则。[李虚中命书四库系卷上](https://zh.wikisource.org/zh-hant/李虛中命書_(四庫全書本)/卷上) l163–166及[ctext卷上](https://ctext.org/wiki.pl?chapter=331574&if=en) l20 保留金书命诀及三命提舉标签，和[五行精纪卷14](https://ctext.org/wiki.pl?chapter=104095&if=gb&remap=gb)所存贵神材料存在连续平行；[四库总目卷109](https://zh.wikisource.org/zh-hant/四庫全書總目提要/卷109)检索返回李书永乐大典辑本及层次不一的提要（本轮未核提要原叶）。现代《隋唐宋元星命典籍研究》商品页所载论述提出李书卷上这组材料依赖五行精纪卷14，因付费出版物不作进一步取证；本轮只核公开古籍相应段落的平行及署名差别。三命提要/提举是否同一书名异文仍待原字及引句对齐，不能把辑本归名唐李虚中用作唐代同一规则的独立证明。本轮未新取得版刻物证、未增正式直传边。

**NEXT及限制。** 新请求15FF-R9-santiyao-stage-anchor-and-quotation-20261129 blob `026dd07e495f3ec76da05482d8245142201dd2a8`（24词）与本报告及prepare单一QUERY pin同原子提交。领取精确HEAD全库结果后，优先复用既有十二长生审计、核上述五行长生与十干顺逆的明确相邻条目及明刊印格，随后回到广度主线；不反复搜索无独立原本的两部引书。R8大台账正式写入仍无已验证通道，本轮不改权限或测试，不准入未核独立物件、引书、直传边或新运行规则。六权威不变，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选关系、判别项存检查点），不终验。


### 13bp. 隋《五行大义》四行十二阶段、土行多模型与明《三命通会》十干顺逆争论（2026-11-29）

同对话基线HEAD `8641d5f34541be95b59dac8e41015fa20e1786ff`、tree `6f6ca8a38d9e4b4273fd6ab01f75b8a89b742b6f`，六权威绑定6/6、近四提交及13bo断点复核，五P0保持原状态；21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46177790194](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46177790194) job141080314511成功日志实读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bo查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-santiyao-stage-anchor-and-quotation-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"026dd07e495f3ec76da05482d8245142201dd2a8","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"104095":0,"331574":0,"四貴":0,"四贵":0,"四平":0,"四忌":0,"胎生旺庫":0,"胎生旺库":0,"太歲干為主":0,"太岁干为主":0,"三命提舉":0,"三命提举":0,"三命提要":0,"論貴神優劣":0,"论贵神优劣":0,"貴合貴食":0,"贵合贵食":0,"1lnvyv01dpw5c":0,"1lmyj9vmiqjob":0,"1lnvyvimrcpov":0,"1lmyja80qosh2":0,"1l9qoah30dd82":0,"CNTS-00047981911":0,"生旺庫為上":0},"hits":[],"truncated":false}
```
所列24词在正式280文件1499记录字面零命中，不等于旧检查点和物件无重。实际读Matrix JSON及八字史纲：HPA-BAZI-008是日主十干十二长生（S11 YHZP-CH-015，历史支持）、009是各柱自坐投影，HPA-ZIWEI-019为1581《紫微斗数捷览》五局锚点及性别年干阴阳方向，二者各自历史支持，不重开。13ai等已研究五行用事与季节休旺；15CU/15CV已研究《五行大义》行年和日本传播，复用，不称首次发现该书。检查点既存京都研究转录及12627864，复用对象，不加正式来源。

**1. 隋代作品层的四行规则及土行争议。** 实读京都大学人文科学研究所公开[卷二论生死所](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_02_g.html) l9–14、[CADAL01025957电子受读](https://www.shidianguji.com/book/CADAL01025957/chapter/1l3dfs54eqsdl) l17–24，及复旦大学出土文献与古文字研究中心[朱兴国《释秦汉日书十二属中的五行配》](https://www.fdgwz.org.cn/Web/Show/957) l97–118（现代研究转引，不算第三个古本）。以生、沐浴、冠带、临官、王、衰、病、死、葬、受气、胎、养为归一顺序，JS实际核四行各12位：木亥子丑寅卯辰巳午未申酉戌；火寅卯辰巳午未申酉戌亥子丑；金巳午未申酉戌亥子丑寅卯辰；水申酉戌亥子丑寅卯辰巳午未。48/48位置顺行吻合。受气/绝、葬/墓、王/旺的桥接由同一位置及后述明书定义支持，不能推广为所有语境词义相同。京都文明确以五行体为输入，不直接写现代十干顺逆。

土不同：正文先给受气亥、胎子、养丑、寄行寅、生卯、沐浴辰、冠带巳、临官午、王未、衰病申、死酉、葬戌，随后另论最终葬辰（水土共墓）；高唐隆又有生未、盛戌、壮丑、终辰，作者对其评价另见原文；引《五行书》称土寄王火乡、生巳、葬辰，并列四季土。因寄行占独立支位、衰病同位、末尾葬位另论，不能把正文简化成固定十二阶段顺移或直接等同水土长生申。四季土分别以辰土生子王辰葬未、未土生卯王未葬戌、戌土生午王戌葬丑、丑土生酉王丑葬辰。JS核每组王在生后4位、葬在生后7位、受气在生后8/9两个连续支，12/12指定关系相合；注意与四行标准葬在生后8位不同，因衰病合位、受气双支，不能用四行标准十二阶段表改写。文本还将四方土模型的用途指向卜筮，与季夏土王/墓辰定位分开。不据此推定某现代术数必为同一传承。

**原页证据边界：** [SSID-12627864第1册PDF](https://upload.wikimedia.org/wikipedia/commons/1/14/SSID-12627864_%E4%BA%94%E8%A1%8C%E5%A4%A7%E7%BE%A9_1.pdf)提取l368–389在土、金、水三段存在错位/重复（未确定为实物异文），尝试零基25、26页截图均因17,650,542字节超限失败，页位未绑定；不用该提取误文校正京都传文，不宣称本轮获取新原页。另一公开目录[日本东北大学1792抄本](https://touda.tohoku.ac.jp/collection/database/library/10050010001052)、[穂久邇文库古写本影印书目](https://ge.nii.ac.jp/ncid/BN04262897)、[1921覆日本佚存丛书本书目](https://ge.nii.ac.jp/ncid/BA83242612)仅为定位候选，未实际核目标页、未做同物件裁决；若旧登记复用。

**2. 明代文献确有显式争论，不只现代流派之争。** 实读[三命通会四库系卷二论天干阴阳生死](https://www.shidianguji.com/book/SK1610/chapter/1kf5v6o9bvcj7) l13–24及[另一电子受读HY1521](https://www.shidianguji.com/book/HY1521/chapter/1mgq6i470gvn6) l7–62（该网页物件年代及底本未独立绑定，不能当独立物理票）。后者完整十干生死位置为甲亥午、乙午亥、丙寅酉、丁酉寅、戊寅酉、己酉寅、庚巳子、辛子巳、壬申卯、癸卯申。JS按上述起点、阳顺阴逆、死为生后第7步核对十干长生及死位20/20。末段同时保留戊生寅/己生酉的论证、土体生巳/用生申等区分，以及四大长生与甲乙一木同生同死的反方论证，末尾仍倾向此前分阴阳的看命法。这是同一明代作品传文中的明确争论记录，不把作者的最后选择当作史实正确性或预测有效性的证明。所引周视《阴阳定论》及广录、蔡氏、壶中子等题名/作者待独立书证，不能仅据引文给十干顺逆首次发明断代。国图明万历本NGJ89241199902970167139卷二为既有物件，本轮检索摘要命中开端但find未命中争论末段，不能判其有无该文；尚待早期印本原叶互校。另[卷二论五行旺相休囚死并寄生十二宫](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6ol1tqg5) l6署三命提要，详释受气/绝、受胎、成形、长生、沐浴/败、墓/库等，且提醒生旺非必吉、死绝非必凶，与卷十四年干判断和13bo四贵四平四忌分开理解。正偏十神命名、阶段顺逆、季节旺衰、格局吉凶四者不自动互推。

**3. 双体系衔接。** HPA-ZIWEI-019五局长生起点与13bo五行统一候选的五行锚点（水土申）局部同构，但紫微环的顺逆依据性别及出生年阴阳，并非日干阴阳。HPA-BAZI-008的十干表与上述明代受读首选一致。当前仅证明历史规则家族的可比较结构；没有新直传证据，不推定紫微直接来自三命提要，也不把五行统一法作为替换现行八字排盘的缺陷修复。全部机械测试均为规则对照非预测验证。

**NEXT及限制。** 新请求15FF-R9-wuxing-dayi-soil-and-sanming-lifecycle-debate-20261129 blob `f517759535e3a2c92893651516c62f6719381ab4`（24词）与本报告、prepare单一QUERY pin同原子提交。领取精确HEAD全库查询后，优先转回紫微五局与历代五行长生的独立史纲接点，复用1581捷览及现有图谱；有可核早期版页再作细校，不在已阻塞PDF反复循环。R8大型台账正式写入仍无已验证通道，不改权限、测试或准备机制；不新增未经正式准入的历史记录，六权威不变，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选对照留检查点），不终验。


### 13bq. 紫微五行局长生与星学纳音长生：参照量、方向及规则歧义的分解（2026-11-29）

同对话基线HEAD `c8ec9747c95c8dc35cbb88b30c526d5333d591a5`、tree `01c74ed2672c760d8adc9a64a1a41c0d62286dda`，六权威绑定6/6、近四提交及13bp断点复核，五P0保持原态；21 Actions初读19 success/2 in_progress。[精确HEAD连续性run46178038444](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46178038444) job141081084844实读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS，候选查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bp查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-wuxing-dayi-soil-and-sanming-lifecycle-debate-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"f517759535e3a2c92893651516c62f6719381ab4","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":2,"per_term_matching_files":{"12627864":0,"論生死所":0,"论生死所":0,"CADAL01025957":0,"1l3dfs54eqsdl":0,"gogyo_gogyo_02_g.html":0,"周視":0,"周视":0,"陰陽定論":0,"阴阳定论":0,"四大長生":0,"四大长生":0,"土無正位":0,"土无正位":0,"土生於巳":0,"水土共墓":0,"高唐隆":0,"1kf5v6o9bvcj7":0,"1mgq6i470gvn6":0,"1kf5v6ol1tqg5":0,"10050010001052":0,"BN04262897":2,"BA83242612":0,"釋秦漢":0},"hits":[{"path":"docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json","blob_sha":"06ad0517fc9be40c786cd36ace7d4c14e1add404","terms":["BN04262897"]},{"path":"docs/research/TIANWEN-15FF-R6-UPSTREAM-VERSION-AND-NAVAGRAHA-SOURCE-SHARD-R1.json","blob_sha":"50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3","terms":["BN04262897"]}],"truncated":false}
```
实际读取两命中分片（06ad0517fc9be40c786cd36ace7d4c14e1add404、50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3）。15CU的BN04262897是1989–1990影印聚合书目，15FF-R6的000002057459是1990第二册具体馆藏、现场限定访问，两者描述相关影印系列而非两件早期独立物件。复用，未获目标原叶；其余23词零命中仅限正式登记字面搜索。实际核Matrix HPA-ZIWEI-004/005/006/019、HPA-BAZI-008及15AM、Batch12-MV三环审计。旧HPA-ZIWEI-019的历史支持是规则族作用域，不能把1581版刻目录身份当目标原叶证明。

**1. 三个不同的紫微规则输入。** 实读[拾星集《紫微斗数捷览》现代受读](https://tool.shixingji.club/library/ziweidoushujielan) l260–291。l268–274以年干起寅宫天干，顺排到命宫取该宫干支纳音；甲己命宫寅卯得炉中火六局、辰巳得大林木三局，乙庚命宫子丑得霹雳火六局。l276–281明确长生环以五行局为锚：金巳木亥火寅水土申，性别和年阴阳决定方向；金四局顺行沐浴午、冠带未；逆行沐浴辰、冠带卯。l283–291另从五局生日图安紫微与天府，复用15AM已核金四局初三丑、初八卯的受读示例。不把局数、长生起宫、安主星日期函数混为一项。该现代整理本可含后补文本，1581原刻卷一目标叶仍未目验，沿用15AM的版本防火墙；不因现代页面自题宋代而给古法断代。

**2. 新增明代星学对照文本。** 实读[《星学大成》四库系卷二〈定纳音长生十二位〉](https://wk.100ke.info/wiki/星學大成_(四庫全書本)/卷02) l186–204及[同章现代电子受读](https://luckclub.cn/qizheng/001/009/) l62–72，两者为相近收到文本而非两独立古本；[维基原站卷二](https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷02)定位到同一作品。该章保留全部阶段名称及纳音墓库为印的观念，并在男女宫语境明确两种取用五行：取克本命纳音者，或取本命纳音所生者；选取元素后顺数至目标宫。不以篇中子息断语作为事实或实际预测证据。用JS独立复算明示位置，火寅起→午帝旺、金巳起→申临官、水申起→酉沐浴，3/3。后一水例原文用沐浴断语而非直写沐浴，阶段由同段歌诀对应；前两例明文写阶段。首个金命取火符合克我、木命取金亦符合克我，另一个“火命人男女宫在午”例仍用火起寅，则与严格克我应取水不一致。保留语境省略、文本讹变或另取参照的候选，不擅改“火命人”或强判完整取用公式。取我生法金取水符合相生。这里可以证明星学文献将五行长生用于宫位判断，但不能证明使用紫微命宫纳音五局，也不能证明此章按性别及年阴阳逆布。其断语、取子息、十二宫语境均与紫微安星规则分开。原叶及确切刻本尚未绑定，不宣布直接祖源或全体七政四余只有一种长生法。

**3. 机制比较与可反证条件。** JS以十二支子0至亥11，长生至养0至11，按p(i)=(anchor+direction*i) mod12生成五局×两方向共10环120位置，均各覆盖12宫一次；顺/逆同一锚点的同阶段宫只在起点和对宫（长生、病）两处一致。金四局顺序巳午未申酉戌亥子丑寅卯辰，逆序巳辰卯寅丑子亥戌酉申未午；核《捷览》四个沐浴/冠带明示点4/4。五局起点中水二与土五同申，完整同方向环完全相同，故只给长生环不能反推唯一局数；还需命宫干支纳音或其他独立信息。这里的10环是对受读算法的数学推演，不是新增120条历史见证，也不重复申报Batch12-MV既有运行时测试。方向反例：同以金为元素起点、同申宫，星学顺数为临官，而紫微金局逆数为绝；即使起点一致也非全局同一函数。与13bo、13bp对照：五行统一顺行（早期五行体）、以年命纳音选其他五行并顺数（星学该条）、以命宫纳音五局并依年阴阳性别定方向（紫微受读）、以参照天干阴阳定方向（子平）至少四种作用域。其共享知识结构可列为待核共同背景，未获足够证据构造直传边。

**4. 《续道藏》独立作用域。** 实读[识典《续道藏》紫微斗数驱一](https://www.shidianguji.com/zh/book/NGJ892411999007380140073/chapter/1lr8vw1jd5e6n) l39–65，八字、格局、星宫等并列，l63出现十二宫长生。维基文库及识典find对长生阴性而实际页面l63阳性，不能拿find阴性当全文缺文。此次只确认该电子段的术语和程序语境，未找到对应起点、输入和顺逆完整条文；不能认定等同捷览长生环。14I及15AM原图作用域是起紫微等已核条目，本轮不冒充长生原叶。旧HPA-ZIWEI-019、HPA-BAZI-008均保持历史支持及排盘CLOSED，未发现真实实现缺陷。

**NEXT及限制。** 新请求15FF-R9-ziwei-nayin-ring-vs-xingxue-20261129 blob `71c2840ee61cf066aee36eb284d2046f7ce1ec01`（24词）与本报告、prepare单一QUERY pin同原子提交。领取精确HEAD查重后，复核星学大成既登记物件及卷二篇章，优先五行局局数本身的历史明文与不同数术数值系统的区别；不在单个长生争论长期循环。全库查重未完成前不准入新正式来源，R8仍无已验证的大台账正式发布通道，不改权限、测试或准备机制；六权威不变，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（比较证据存检查点，未准入图谱），不终验。


### 13br. 五行局数的可证解释史：邱维屏的寅界计数、水火换数与陆斌兆—王亭之讲义的卦数解释和张开卷异说（2026-11-29）

同对话基线HEAD `a816c254bfa949c46e7784abca401c0e3f9d0a04`、tree `99ba820c44e20cdd2fbc4c2dca0d22a1a17be9f5`，六权威真实路径/blob绑定6/6（工具第一次冗余比较表达式误用路径变量，已由同调用bindingsCorrect逐项核对，不是仓库绑定失效），近四提交及13bq断点复核，五P0保持原态；21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46178225459](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46178225459) job141081670050实际读62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bq查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-ziwei-nayin-ring-vs-xingxue-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"71c2840ee61cf066aee36eb284d2046f7ce1ec01","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":9,"per_term_matching_files":{"582571":0,"定五局長生例":0,"定五局长生例":0,"定五行長生例":0,"定五行长生例":0,"定納音長生十二位":0,"定纳音长生十二位":0,"論納音定子息歌":0,"论纳音定子息歌":0,"十二宮長生":0,"十二宫长生":0,"水土長生居申":0,"水土长生居申":0,"取納音尅我者":0,"取納音克我者":0,"取纳音克我者":0,"取我生者為兒孫":0,"1lr8vw1jd5e6n":0,"星學大成":7,"星学大成":0,"luckclub.cn/qizheng/001/009":0,"ziweidoushujielan":1,"BN04262897":2,"陽男陰女順行":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["星學大成","ziweidoushujielan"]},{"path":"docs/research/TIANWEN-15BZ-XINGXUE-GUJIN-NCL-SOURCE-SHARD-R1.json","blob_sha":"911ad8538d5d321d3f50373b672bb5bc2f5366b4","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CA-XINGXUE-SIKU-BIBLIOGRAPHY-SOURCE-SHARD-R1.json","blob_sha":"527cabc5762ccc2b9a82e0f501195c00694e7f1c","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CB-XINGXUE-RUSSIA-MINGQING-VARIANTS-SOURCE-SHARD-R1.json","blob_sha":"83fc135b83b50efe51e265826216e05e9e8f0a35","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CC-MINGSHI-YIWENZHI-NLC-SCAN-SOURCE-SHARD-R1.json","blob_sha":"187ac72d8392323dad26ba7ea04fafe7d2bfd5fe","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CD-MINGSHI-CRITICAL-NOTE-SOURCE-SHARD-R1.json","blob_sha":"a46627ee0080653d0596efa3872a878867b8f41e","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CE-XUWENXIANTONGKAO-182-WYG-SOURCE-SHARD-R1.json","blob_sha":"3d52b76ff1faa852d40de496b2016b0c090694ec","terms":["星學大成"]},{"path":"docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json","blob_sha":"06ad0517fc9be40c786cd36ace7d4c14e1add404","terms":["BN04262897"]},{"path":"docs/research/TIANWEN-15FF-R6-UPSTREAM-VERSION-AND-NAVAGRAHA-SOURCE-SHARD-R1.json","blob_sha":"50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3","terms":["BN04262897"]}],"truncated":false}
```
9/9命中文件实际解析，blob SHA与日志逐项相合：root647、15BZ/CA/CB/CC/CD/CE/CU及15FF-R6。复用root EXT-ZIWEI-JIELAN-SHIXINGJI-RECEIVED-RINGS（现代整理）和EXT-WIKISOURCE-XINGXUE-DACHENG-TIANCHU（卷一天厨规则）、15BZ四库卷一变曜和rb0010178清抄本目录、15CA十卷书目与1563序、15CB五/十八卷异本、15CC/CD艺文志与校勘归属、15CE续文献通考页图。卷二纳音长生是与卷一不同的段落，不增同作品物件；未完成同版原叶绑定，不宣称全库没有对应篇章。两BN04262897记录复用13bq。已回读14W、15BW、15AM及Bureau metadata workbench，不重复早期朝鲜盘例或清代初一初二坐标。

**1. 用独立数值表排除“直接等于河图生成数”的说法。** [尚书洪范受读](https://zh.wikisource.org/wiki/尚書/洪範)l133列水1火2木3金4土5；[京都大学五行大义卷一研究转录](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_01_g.html)l51明列生/壮/老三层，纳音论本命用终老数。复用13y及后续既有纳音考据的近现代排印图页，不作新古本。实际JS按水木金土火排列对照：
|五行|紫微局数|生数|壮数|老数/此处纳音数|
|---|---:|---:|---:|---:|
|水|2|1|6|5|
|木|3|3|8|9|
|金|4|4|9|7|
|土|5|5|10|1|
|火|6|2|7|3|
同一元素精确对应分别3/5、0/5、0/5，生成数任选其一仍仅3/5。水2属于通常火生数，火6属于通常水成数；不能直接把五局说成河图原配数或纳音五音奇数，需明确额外变换。这里只是数值比较，不认为古代不同数表都是互斥传统或同数即直传。

**2. 清代有明确的解释，不必停在现代猜测。** [邱邦士文集卷二道光重刊系数字受读](https://www.shidianguji.com/zh/book/CADAL02116090/chapter/1lmoub3m820qa)l243–274明言以寅申为界，水金火向一侧、木土向另一侧，按距寅的含首计数定局；l284–290又解释水火相交及以六代一。该篇在15BW已有登记，之前重点在初一/初二坐标，本轮新增为**局数解释段的定位及复算**。天盘/地盘二舍、北斗指寅属于原作者理论，不把它当现代天文实证。以子0、寅2，p为初一落支索引、d为计数方向，N=((p-2)*d+12)mod12+1，JS实际复核：
|局|初一位置|自寅含首计数|输出|
|---|---|---|---:|
|水|丑|寅丑|2|
|木|辰|寅卯辰|3|
|金|亥|寅丑子亥|4|
|土|午|寅卯辰巳午|5|
|火|酉|寅丑子亥戌酉|6|
5/5。l330–373的倍局数减二与奇偶首位分析复用15BW，不作为本轮独立发现。该解释由已知起点反数也能成立，不能由此证明局数历史上最初由该方向计数推导。作者归属邱维屏1614–1679，所核是1837重刊系数字受读；1875重刊原目标叶此前受34MB限制，本轮未重试或宣称已目验。l249–253生时/时纳音的语义须结合全文古法另核，不先验等于现代出生时柱或命宫纳音。

**3. 取得现代解释史的直接印页。** [陆斌兆编著、王亭之补注《紫微斗数讲义①安星法》公开PDF定位](https://vr-d.com/pdf-file/紫微斗数/紫微斗数讲义_安星法_王亭之.pdf)实际读PDF零基0封面（灼花丛书、编著/补注分列），36印页56–57、37印页58–59（两跨页目标图）；另35印55五行寅首，31–32印46–49五行长生。目标p57正文说明原五行生数水1火2木3金4土5，以南北斗为主，用先天南方乾、北方坤与后天洛书乾6坤2结合来解释火6水2，木3金4土5仍旧。p58补注明确记录张开卷先生采用水1火2木3金4土5，并由补注者反对。由此确立至少两套近现代局数解释/主张确曾在这份印页并列，而非凭网络传闻。张氏独立原书、具体刊年、是否同步改变30日安星表和起限规则未取得；不将王氏转述当作张氏原本，也不认定水一局火二局完整排盘候选已经可运行。p56命盘图乙丑命宫、癸丑年五月十七日巳时与p58–59金四局及十七卯宫相互印证；15AM原有金局生日函数不重复计证。p57–58解释与邱文均关注水火换数，但一个强调天盘寅界/水火交及奇偶，一个强调先天方向与后天卦数；并无已核引用证明邱→陆直传。旧15X已登记1986香港讲义书目；[Google Books 1990博益版](https://books.google.com/books/about/紫微斗數講義_安星法.html?id=bEXlngEACAAJ)仅为另版目录，灼花扫描版权页/印次尚未绑定到1986或1990任一版。截图已目验，但未取得原PDF/图像字节hash，不能当已完成全本版本校勘；不公开复制近现代书的全文或图像入库，只存定位及简述。

**4. 区分局数和定局输入。** 14W韩国《玄藪》p58–59已核原影及乙亥字《紫微数》圆盘，生时纳音—木三局—生日初八取卯—太极巳、天库丑，和现代命宫纳音—木三局—初八紫微卯—天府丑中的紫微点可比较，但定局输入、双星规则不等同；该韩国物件精确年代及与1430取才、1441书目同题关系未证。15AM的捷览受读金四初三丑、初八卯及15BW俞樾明列命宫纳音定五局，均不升级为更早原刻证据。俞樾[游艺录卷五](https://www.shidianguji.com/book/CADAL01025514/chapter/1l47nq0uupv6u)l7仍见水三局电子异文，继续沿15BW保留，不宣布原作者误写。五局数值、纳音取用对象、生日安星函数、大限起岁、长生环分别审计。现阶段可建立清代与近现代解释谱系候选，而局数首次出现的物理定年证据、最早设计理由、邱/陆解释是否追溯同一更古文本仍OPEN。禁止以现代合理化解释反推明以前起源。

**NEXT及限制。** 新请求15FF-R9-bureau-number-rationales-qiu-lu-zhang-20261129 blob `c339d43fd89081706dfab168a549cec334b6903b`（24词）与本报告、prepare单一QUERY pin同原子提交。领取精确HEAD全库结果后，优先复用张开卷及陆/王旧登记、查张氏可公开原书而非付费/登入；若无独立证据，转回14W韩国局数的物理定年及15FF跨文明早期主线。当前没有新古本目标叶、没有可证直传边；R8大台账正式写入仍无已验证通道，不改权限、测试或准备机制。六权威不变，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选解释史留检查点，未正式准入），不终验。


### 13bs. 张开卷书目复用、乙亥字本定年下限与朝鲜命课学法定书目／取才改制的分离（2026-11-29）

基线HEAD `1c97522df92bb54ae4f696be2fcd87cf8b1778a8`、tree `f5be2103e86f9e2509b934c1adb43e211a4d972a`。R1/R2协议重新核阅，六权威绑定6/6，近四提交及13br断点核对，开放PR一项未修改。21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46178523966](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46178523966) job141082599015实读62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选查询STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13br查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-bureau-number-rationales-qiu-lu-zhang-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"c339d43fd89081706dfab168a549cec334b6903b","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":10,"per_term_matching_files":{"五行日局解":1,"CADAL02116090":1,"1lmoub3m820qa":1,"邱維屏":1,"邱维屏":0,"邱邦士文集":1,"陸斌兆":3,"陆斌兆":2,"王亭之":5,"張開卷":1,"张开卷":1,"灼花叢書":0,"紫微斗數講義":3,"紫微斗数讲义":2,"bEXlngEACAAJ":0,"vr-d.com/pdf-file":1,"水一局":0,"火二局":0,"水火交也":0,"陽無首":0,"先天八卦":0,"後天洛書":0,"洪範":0,"KOL200200680":2},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["王亭之","vr-d.com/pdf-file"]},{"path":"docs/research/TIANWEN-13ZS-ZIWEI-REPUBLIC-HONGKONG-SOURCE-SHARD-R1.json","blob_sha":"1ce80fa7f12c597055c402cd7e67e7af8c457373","terms":["張開卷"]},{"path":"docs/research/TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json","blob_sha":"fcf7a30bedafed3e485be2ab3618207f9f305313","terms":["KOL200200680"]},{"path":"docs/research/TIANWEN-14W-XUANSOU-FANG-SANCHE-SOURCE-SHARD-R1.json","blob_sha":"ffca6fec24176fb6f53b4e7d1f6d7036c91b133c","terms":["KOL200200680"]},{"path":"docs/research/TIANWEN-15X-1983-1987-TAIWAN-HONGKONG-ZIWEI-PRINT-SOURCE-SHARD-R1.json","blob_sha":"66b1fa8638c2e5aaac78cd129a0e83806c4647ac","terms":["陸斌兆","陆斌兆","王亭之","紫微斗數講義","紫微斗数讲义"]},{"path":"docs/research/TIANWEN-15AD-HK-ZIWEI-TAIWAN-ZIPING-MODERN-TEACHING-NETWORKS-SOURCE-SHARD-R1.json","blob_sha":"b2440edf822163ffd57d584e6abcf59a216ba6d4","terms":["陸斌兆","王亭之","紫微斗數講義"]},{"path":"docs/research/TIANWEN-15BF-TAIWAN-2020-2024-BAOAN-CURRICULUM-SOURCE-SHARD-R1.json","blob_sha":"7cfd99b98864199dbd4654365f605bf7ec1c3010","terms":["陸斌兆","王亭之","紫微斗數講義","紫微斗数讲义"]},{"path":"docs/research/TIANWEN-15BW-QING-ZIWEI-TECHNICAL-WITNESSES-SOURCE-SHARD-R1.json","blob_sha":"b2699b45b7000ccd893faf06626d83298a916200","terms":["五行日局解","CADAL02116090","1lmoub3m820qa","邱維屏","邱邦士文集"]},{"path":"docs/research/TIANWEN-15DQ-SHANGHAI-HONGKONG-ZIWEI-PRACTICE-RECOLLECTION-SOURCE-SHARD-R1.json","blob_sha":"47885af04e7e0361826a746dae02ce899faa81a4","terms":["陆斌兆","张开卷"]},{"path":"docs/research/TIANWEN-15DU-HONGKONG-ZIWEI-YANG-PUBLICATION-RECEPTION-SOURCE-SHARD-R1.json","blob_sha":"822bc5ebb6a215f590f608269c80bc8c687cdfc9","terms":["王亭之"]}],"truncated":false}
```
实际解析10/10命中文件，全部blob SHA与日志相符；root既有王亭之书及vr-d镜像，13ZS张氏三项、14U/14W韩国物件/解题、15X及15AD陆王讲义目录和教学回忆、15BF后世课程引用、15BW邱集、15DQ香港从业回忆、15DU王氏弟子回忆均复用。14U词在文件层命中但sources内逐条JSON搜索未定位该字符串，故不虚报新增来源。全库字面查询不等于语义穷尽。已复读14W、15A、15BN/BO/BP/BQ史纲摘要和13br，不重新计入已有证据。

**1. 张氏原著书目与技术证据不可混同。** 实际重新打开[1949《斗数命理新编》Google Books](https://books.google.com/books/about/斗數命理新編.html?id=B6fMT-qWC7wC) l17–34：张开卷、紫微斗数命理研究社、152页、Cornell来源、2025-07-14数字化；[1953同题书目](https://books.google.com/books/about/斗數命理新編.html?id=45ArtAEACAAJ)及[NDL Search1972《紫微斗数命理研究》](https://ndlsearch.ndl.go.jp/books/R100000001-I13111400033517) l4–23（香港崑崙、12+140页）均与13ZS已登记对象吻合。Google Books1949页面有检索框但本轮未读到五行局、安星或起限的原正文；Cornell独立公开目录搜索未返回可确认的本书条目。2018心一堂[出版说明](https://publish.sunyata.hk/product/974.html?variant=zh-hant)及同书其他销售页仅能作为再版来源和编辑说法，不能充当张氏本人技术原文；按既定免付费免登录原则不获取付费正文。本轮没有新原书页，无依据补齐水一局火二局安紫微和起岁，不把13br王亭之第58页转述升级为张氏原著证明。三个书目、总页数相近、题名不同不能证明同版同文。此线暂停止反复检索，等待独立公开原文。

**2. 韩国残本物证的条件定年。** 韩国国立中央图书馆[2021-11-02主题解题](https://www.nl.go.kr/NL/contents/N20103000000.do?schIdSub=CO20211102161426612100&schM=contView) l546–587（罗一星署解题），l571–575明确原作者及刊年不详、书首缺失、正文亦有缺损，存木局、水局、土局与起天数、起地数、定十二宫等；l577–580记外局十二从星与巽宫/震宫诸星等，称太极北斗、天库南斗并含日月五星罗计炁孛诸名；机构说明而非新原叶。KOL200200680旧解题直接页面本轮打开失败，沿14W旧原图/馆目，不冒充新目验。韩国学中央研究院[《活字》条目](https://encykorea.aks.ac.kr/Article/E0065040)、[《乙亥字》条目](https://encykorea.aks.ac.kr/Article/E0042982)说明乙亥字初铸1455，且之后仍用于印书（1466及更晚有物证）。因此在旧馆目乙亥字类型归属成立、并且所指就是该盘例实体的条件下，1455仅可作该印本的最早可能印年，不是《紫微数》创立年，不把1430取才书目直接赋予该实体；字体仍须与有纪年标准本对校，后期补印/混叶也须排除。不得把此一般字体史日期当目标残本刊年。1430《世宗实录》[原文／影印定位](https://sillok.history.go.kr/popup/viewer.do?id=kda_11203018_002&reSearchWords=&reSearchWords_ime=&type=view)确有紫微数与五行精纪、三车一览并列，15BN已有28b原页证据；1430书名节点不等于现存乙亥字本同版或现代斗数。14W已核《玄藪》生时纳音木三局和同一朝鲜盘例（壬子七月初八己巳，卯起太极巳、天库丑），本轮不重复计为新技术证据。

**3. 新增制度史中间层：1785仍列紫微，后出官署志记改制。** [《大典通编》礼典·取才·命课学官方汉文](https://db.history.go.kr/joseon/item/level.do?levelId=jlawa_303_0200_0090) l270–277（网页通过搜索打开带会话参数版本，直接短链接访问本轮报错；韩译对照[对应条](https://db.history.go.kr/joseon/item/level.do?levelId=jlawa_303r_0200_0090) l276）列袁天纲背讲，三辰通载、大定数、范围数、六壬、五行精记、克择通书、紫微数、应天歌、徐子平、玄与子平、兰台妙选、星命总话十二种临文。韩国学中央研究院[大典通编条目](https://encykorea.aks.ac.kr/Article/E0014748)记1785合编法典，说明旧条在1785法典层保留，而非1785每年实际应试记录。补读[《书云观志》官署志·取才](https://db.history.go.kr/joseon/item/level.do?allViewYn=Y&levelId=jlawb_650_0020_0050) l275–276，先引大典通编旧目，再写后革，春夏袁天纲上篇背讲、徐子平范围数应天歌临文，秋冬袁天纲下篇背讲、临文同春夏；并记正宗辛亥启定三学所讲书名。此后革表未列紫微数，十二种临文缩为三种的书目对照成立（保留3、未列9），并不意味着紫微民间失传或全国停止教授。辛亥为1791正祖朝。官署志同条还有旧例与今革，条末纪年不能不经句法核实便赋予每个后革句。本轮重新核[1791十月二十七日正祖实录](https://sillok.history.go.kr/id/kva_11510027_003) l185，原文明确科试因法典未敢遽议，禄取才与别取才拟改用协纪辨方、象吉通书并除旧讲书，另外分别规定训课、冬夏禄取才、官员取才。此为15A既有呈案证据，和官署志春夏/秋冬所述禄命书名单存在需要厘清的时间层/考试类别差异，不能把两者拼成一次确定执行。下一步对照1797改试、1865大典会通原续补分层与后出的实施记载（15BQ复用）。本轮没有新法典原叶目验，没有精确印本日期、个人授受、实际考试次数或连续传承结论；对照只涉及书目与行政史。

**NEXT及限制。** 新请求15FF-R9-joseon-type-date-and-exam-reform-20261129 blob `6c79bad98028bd56dbaf428ac664656a69106b03`（24词），同报告和prepare单一QUERY pin原子提交。领取精确HEAD查重后，如无目标新页，结束张氏/乙亥字反复检索，优先广度主线：朝鲜官署课程的前后时间层、早期紫微相关星系的独立算法和跨文明起源竞争假设。五局数值最早可断代原证仍OPEN。R8大台账正式写入仍无验证通道，不改权限或测试，六权威不变，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（新候选制度证据存检查点未正式准入），不终验。


### 13bt. 敦煌五星与计都护符的独立物件坐标、九曜行年98项及北斗本命并列传文（2026-11-29）

基线HEAD `f32a6c88c782a35faddd270ecb2c00ba5c2b93bc`、tree `1161f9533ce2c9d19731952055ab502225acfcfb`，R1/R2协议blob未变，六权威真实绑定6/6，恢复视图4452字符，近四提交、13bs断点、开放PR364（不修改）、广度路线及覆盖图核阅。21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46178776127](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46178776127) job141083403498实际日志62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bs查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功日志）：
```json
{"query_id":"15FF-R9-joseon-type-date-and-exam-reform-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"6c79bad98028bd56dbaf428ac664656a69106b03","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":10,"per_term_matching_files":{"乙亥字":6,"을해자":1,"E0042982":0,"E0046946":0,"KOL200200680":2,"古7300-10":1,"CNTS-00109610231":0,"CO20211102161426612100":0,"大典通編":0,"大典通编":0,"大典通編云":0,"대전통편":0,"E0014748":0,"jlawa_303_0200_0090":0,"jlawa_303r_0200_0090":0,"書雲觀志":1,"书云观志":0,"서운관지":0,"jlawb_650_0020_0050":0,"正宗辛亥":0,"kva_11510027_003":2,"B6fMT-qWC7wC":1,"45ArtAEACAAJ":1,"13111400033517":1},"hits":[{"path":"docs/research/TIANWEN-13FA-GORYEOSA-JUAN52-GK05553-POPUP-CATALOG-SOURCE-SHARD-R1.json","blob_sha":"2e6c87ca5b034471bc459531ebaca116b3f90613","terms":["乙亥字","을해자"]},{"path":"docs/research/TIANWEN-13PU-JANGSEOGAK-DONGMUNSEON-CATALOG-SOURCE-SHARD-R1.json","blob_sha":"120fc2bb8282e92eecbe54c6b779515b94669100","terms":["乙亥字"]},{"path":"docs/research/TIANWEN-13ZS-ZIWEI-REPUBLIC-HONGKONG-SOURCE-SHARD-R1.json","blob_sha":"1ce80fa7f12c597055c402cd7e67e7af8c457373","terms":["B6fMT-qWC7wC","45ArtAEACAAJ","13111400033517"]},{"path":"docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json","blob_sha":"2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4","terms":["乙亥字"]},{"path":"docs/research/TIANWEN-13ZY-WENYUANGE-JOSEON-SOURCE-SHARD-R1.json","blob_sha":"ad14397e7c28fc3983e006ea5029d7f9acbbda35","terms":["書雲觀志"]},{"path":"docs/research/TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json","blob_sha":"fcf7a30bedafed3e485be2ab3618207f9f305313","terms":["乙亥字","KOL200200680","古7300-10"]},{"path":"docs/research/TIANWEN-14W-XUANSOU-FANG-SANCHE-SOURCE-SHARD-R1.json","blob_sha":"ffca6fec24176fb6f53b4e7d1f6d7036c91b133c","terms":["乙亥字","KOL200200680"]},{"path":"docs/research/TIANWEN-14Y-AKS-SANCHE-SILLOKWIKI-SOURCE-SHARD-R1.json","blob_sha":"5b76ab2ad5e85442425d56dffa32584c45427d13","terms":["乙亥字"]},{"path":"docs/research/TIANWEN-15A-JOSEON-INSTITUTION-SILLOK-SHARD-R1.json","blob_sha":"e7494f28484725172f63c1a62d810df604d19410","terms":["kva_11510027_003"]},{"path":"docs/research/TIANWEN-15AY-JOSEON-1458-1791-AUTHORSHIP-EXAM-AND-2013-RECEPTION-SOURCE-SHARD-R1.json","blob_sha":"ffa2d043d31657e390692414e128f3c7a01c639e","terms":["kva_11510027_003"]}],"truncated":false}
```
实读10/10命中文件，blob与日志逐项相合：13FA高丽史乙亥字、13PU东文选翻刻、13ZS张氏三书目、13ZU高丽大学两物件、13ZY书云观志奎57目录1818序和卷四书器、14U紫微数馆目、14W解题与方氏本、14Y仅文件层命中未定位sources字符串、15A及15AY同一1791正祖实录条目。复用而非新登记；1791同一实录两记录不能算两独立见证。13bs的1785法典、官署志取才段仍是收到文本层，未获原叶，不终结。本轮遵循广度路线，不再反复张氏书目及乙亥字页图。

**1. 敦煌星曜文化物证，区分有纪年与馆方估年。** [英国图书馆国际敦煌项目IDP：1919,0101,0.170](https://idp.bl.uk/collection/4A9537DD70CE46FA8ED0574B4619DF5D/) l26–88 明确大英博物馆藏，Stein Ch.lvi.0033，敦煌莫高窟，纸本设色42.7×30cm，馆目估年925–975，画与汉文护符并存，人物为持笔书写板的女子及另一神形；同物件[大英博物馆Google Arts & Culture合作说明](https://artsandculture.google.com/asset/talisman-of-the-pole-star-ink-and-colours-on-paper/bQG5xkblahiwpA?hl=en)列926–975、43.4×30cm，解释为北极星与计都及佛道护符。尺寸和起年微异保留，可能为测量/著录口径差异；同编号不是两个物件。余欣[2011《Personal Fate and the Planets》](https://www.persee.fr/doc/asie_0766-1177_2011_num_20_1_1374)题名明确提出计都与北方水星的识别，[台大佛学文献目录562783](https://dlbs.liberal.ntu.edu.tw/en/search/search_detail.jsp?seq=562783)另著录其相关中文研究及摘要。Persée全文页面只展示首页文字且有受版权限制遮蔽图像，本轮未核论文后续论证或原图，不据题名把馆方所有字形改作辰星。另有二手讲座纪要称神星应校读辰星；只作为查原字线索，不充当学术原文。IDP有IIIF manifest链接，未取得目标原图及hash，本轮仅登记馆目定位、同物件识别和 competing icon interpretation。

[IDP转载Whitfield 1982目录第1卷图27](https://idp.bl.uk/references/Whitfield_1982/?page=2) l74–106 定位另一实物：1919,0101,0.31，Stein Ch.liv.007，《炽盛光佛并五星图》，绢本80.4×55.4cm。英文条目称题记乾宁四年897，中文版同条却写乾宁五年（897），不将五年误记为897；唐昭宗乾宁元年894，四年897、五年898（另涉及改元），以题记原图裁定。点击该实物条目返回403，未获取独立原字，另[博物馆合作页面](https://artsandculture.google.com/asset/tejaprabha-buddha-and-the-five-planets-ink-and-colours-on-silk/KgHA4TFNMPtKBg)与[普林斯顿大学艺术博物馆展览介绍](https://artmuseum.princeton.edu/art/stories-perspectives/sacred-caves-silk-road)均著录897，为同一物件旁证，不算独立题记。Whitfield说明水星为持纸笔女子、木星为持花果官人、土星为牛冠持杖人物、金星为女性弹弦乐器、火星为驴冠四臂；中文译介错把水星/木星名称配对互换，不能用译文覆盖英文及原书。目录又提出佛面部可能在10世纪前半重绘，区别最初题记与后世修补。该物证只支持五星神格及礼仪图像传统，不能证明当时已经有十四主星、五行局或现代命宫算法。未实际目验该画细节，图像描述一律归于馆目/学术目录，不自称原图核读。

**2. 《梵天火罗九曜》中的并行机制及年龄表控制。** CBETA主阅读页及SAT2018静态页本次仅加载UI、find正文阴性，转用[Deerpark CBETA T1311](https://deerpark.app/cbeta/T1311) l15–25、38–59、69–128、140–172、186–205，版本说明CBETA 2026.R2、本卷最后校订2025-01-30。另[CBETA索引T21n1311](https://cbetaonline.dila.edu.tw/T21n1311)提供行首定位，但不视为另一古本。正文题署一行而首段自武德元年戊寅至咸通十五年甲午257年，实际JS算874−618+1=257吻合首尾含数；该晚期纪年与一行727年卒的传统年代明显不相容，CBETA检索摘要的原本冠注亦认为此段为后人增加。故不据题署断定全篇是开元年间原著；874是收到文中纪年，不是目前所见印本的实际刊年。卷末抄校跋有文治五年、正德三年、宽延四年、明和四年、宽政五年、享和二年、文政三年等日本纪年，最早所述文治五年1189为跋中记载的书写行为，未取得该年独立原叶。现传文本复合，不把所有段落同时断为874。

九曜行年条的九个年龄组实取原文（罗睺1至91，土2至92，水3至93，金4至94，日5至95，火6至96，计都7至97但缺70，月8至98，木9至99），JS以(a−1)mod9对照九曜序列：98/98明列项相符，1–99只缺70，候选应属计都。缺项为当前数字受读层现象，不填改原书、不宣称古本错漏。每一年龄组的步长与序列可重放，不重复把既有12v、15FF-R6九曜算法包装为新发现；本轮新控制是T1311具体99槽表、缺项和同卷并列语境。l188表纸袖书把金标中吉、计都标大吉，与正文l69少凶、l101凶的叙述不同；只记录文本角色差异、不可由年龄顺序推出单一吉凶权威。正文水星l59写北辰、水星、持笔猿冠女子，与Ch.lvi.0033持笔图像及Whitfield五星水星描述具有可检验相似点；不能因称北辰就定为现代天文学北极星，也不以相似作为特定画稿来源证据。T1311 l140另引聿斯经、以罗睺计都为食神头尾（这里蝕神指日月食，不是八字食神），其词义与宿曜计算、图像传统分开。l145–172明确另列葛仙公礼北斗法的出生年支对应：子贪狼、丑亥巨门、寅戌禄存、卯酉文曲、辰申廉贞、巳未武曲、午破军。复用12g及13a/c已有北斗七星年支表审计，不重复增加新发明记录。九曜行年与北斗本命在同一传本文献中并列不等同一算法；前者输入年龄，后者输入出生年支。紫微命主若以命宫支取同表，则是又一参照量。所有宗教禳灾及吉凶断语仅作历史思想资料，不当预测事实或医疗等指导。

**3. 学术研究定位与传播假说。** [Kotyk 2017 Leiden博士论文摘要](https://scholarlypublications.universiteitleiden.nl/handle/1887/54858?m=9940744764502711&rep=06)与[2017星曜图像论文Bologna机构著录](https://cris.unibo.it/handle/11585/892966)分别讨论唐代印度、伊朗星学的混合与图像分组；另[Isahaya/Lin 2017 P.4071研究摘要](https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_article/-char/en)明确多传统共存。仅复核摘要，不以未核论文PDF页图作为已读全文（本轮未分析PDF正文）；与既有12a–z、13aq等证据衔接，避免重复入库。已存在外来星学输入与本土北斗机制的具体证据；尚不能把星神图像流入推成紫微十四主星排布法整套输入，尤其未证南印度特异性、起局算法和可追溯的传承中介。传承impact=NONE（候选证据未正式准入）。

**NEXT及限制。** 新请求15FF-R9-dunhuang-planet-icons-nine-year-cycle-20261129 blob `ce64d88d238e6c54e58bc0a0f53b3018e592a748`（24词）同报告、prepare单一QUERY pin原子提交；领取精确查询，复用既有物件，若IDP公开图像可获取则核题记与星神铭文字形，重点查明有纪年五星、九曜、十一曜的不同实物及同一图像与宗教/星命/历算的用途区别；若受限不反复。R8大台账正式写入仍无验证通道，未改权限、测试、权威或算法；1499/279、59 OPEN五P0、core CLOSED，不终验。


### 13bu. 882成都民历、1005瑞光塔九曜宫宿图、1125日本九曜秘历题跋及十一曜道经的证据分层（2026-11-29）

基线HEAD `31fd7c0fec06565bd36661b045294f2eed3614ff`、tree `066af8f75a30c92f0aba45450c33b4c347f6ab3c`，R1/R2协议未变，六权威实际绑定6/6，恢复视图4452字符，近四提交、13bt断点和开放PR364核对，不改PR。21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46179114823](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46179114823) job141084428279实际读62遗漏测试、9项R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bt查询**（验证程序blob3387254ce53ec0a1f1a3b779291e0c40997bf190）：
```json
{"query_id":"15FF-R9-dunhuang-planet-icons-nine-year-cycle-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"ce64d88d238e6c54e58bc0a0f53b3018e592a748","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"562783":0,"575268":0,"1919,0101,0.170":0,"1919,0101,0.31":0,"Ch.lvi.0033":0,"Ch.liv.007":0,"Ch. liv.007":0,"4A9537DD70CE46FA8ED0574B4619DF5D":0,"1CD8BCC273CF4C3F8EE25861478130F1":0,"熾盛光佛":0,"炽盛光佛":0,"梵天火羅九曜":1,"梵天火罗九曜":0,"T1311":1,"T21n1311":0,"葛仙公禮北斗法":0,"葛仙公礼北斗法":0,"計都蝕神星":0,"计都蚀神星":0,"乾寧四年":0,"乾宁四年":0,"10.3406/asie.2011.1374":0,"Pelliot Chinois 4518.24":0,"Personal Fate and the Planets":0},"hits":[{"path":"docs/research/TIANWEN-15FF-R6-UPSTREAM-VERSION-AND-NAVAGRAHA-SOURCE-SHARD-R1.json","blob_sha":"50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3","terms":["梵天火羅九曜","T1311"]}],"truncated":false}
```
唯一命中文件50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3实际解析，EXT-TIANWEN-15FF-R6-SAT-T1311已登记《梵天火罗九曜》874内纪年、行年及北斗七组年支映射；13bt新增98个年龄项和缺70槽控制是旧作品的进一步取证，不得将T1311再登记为独立新作品。其他22词零命中仅限正式根/分片字面。已实际回查旧检查点390777字符及紫微史纲：Or.8210/P.10、樊赏、1975.268.4、九曜秘暦、瑞光塔、星曼荼罗未见于本检查点相关字面；复用14S、12v、13bt等既有P.4071及传文，不重报九曜循环。

**1. 九曜知识进入民历的定年物件。** [IDP Or.8210/P.10](https://idp.bl.uk/collection/6A237A6AAD034D59A7D162148DDF53AD/) l27–68、73–86：英国图书馆藏，出土敦煌莫高窟，四川成都樊赏家历日，882年中和二年，纸本26×8cm，印刷材质有木版/泥版争论。馆方明确纪年与题署；IIIF manifest首次返回JSON短页、再次打开超时，未读到残片目标原字，不能称原叶目验。 [甘肃省文物局历日介绍](https://www.gswbj.gov.cn/a/2020/11/13/6750.html)亦列同物件。 [Niu 2016学术书章节检索结果](https://webspace.science.uu.nl/~gent0113/downloads/hs2/TAC/Steele%20-%20The%20Circulation%20of%20Astronomical%20Knowledge%20in%20the%20Ancient%20World%20%282016%29%20%5BTAC%2006%5D.pdf)及Kotyk《The Sinicization of Indo-Iranian Astrology》检索摘要都定位男女九曜、行年；仅检索摘要，未分析PDF正文，未截图，不声称核完整论证或表格。另[公开图书浏览转文](https://meta.librarydata.cn/bookview?gid=110120020230001137&sid=110110020230000008&vol=001)说九曜图表残缺。此为民历印刷物件与学术转录的合证：882年九曜与个人行年知识已进入民历语境；男女方向、九曜起算年龄及循环完整表不能从残片补齐，不直接认定与T1311年龄表完全一致，也不因此断定九曜是紫微大限祖源。

**2. 宋代九曜、十二宫、二十八宿同一印件，但不是命盘。** [苏州古籍保护名录](https://www.szlib.com/AncientProtection/Home/Details/983) l199–202明确1938号《大隋求陀罗尼神咒经》一卷景德二年1005刻本（梵汉文），1939号为咸平四年1001杭州赵宗霸刻本；同出瑞光塔不等于同一印件。[中国丝绸博物馆展览说明](https://www.chinasilkmuseum.com/yz/info_18.aspx?itemid=27795) l325–336定位1005梵文本25×21.2cm、苏州博物馆藏，中央炽盛光佛及九曜，框内三侧黄道十二宫，外侧各14宿；实际打开[公开实物图](https://www.chinasilkmuseum.com/uploadfiles/2020/06/20200618210227023.jpg)目验整体方形框、中央神像、梵文主体及底部汉字题记，左右外带神像可辨；低分辨率未逐一认定各神像及纪年字形，不把馆方计数当人工逐像核验。 [2025 Religions论文](https://www.mdpi.com/2077-1444/16/5/635) l306–313、329–331与图6指向同一物件及第三层舍利容器，称刻工秀璋、捐施名有残损，梵文使用Nāgarī。复用馆方图不另计论文图为第二件。该文解释本命宫的宗教空间、炽盛光佛与紫微北极大帝并行的宇宙观，属于现代图像研究解释，未在实物上直接读到紫微斗数十四主星安星条。九曜、十二黄道宫、二十八宿在同一画面，不能把十二黄道宫当十二人事宫、把固定宗教图式当随出生时间变化的个人命盘。1005与1001两份咒经用途、文字及图式各自保持，不因同名混并。

**3. 日本九曜传播链的可见双年代。** [纽约大都会博物馆1975.268.4](https://www.metmuseum.org/art/collection/search/45616) l29–43、63–74，宗观笔九曜秘历图像1125，纸本手卷28.5×808.3cm，十三幅网页分段为一卷。[卷首分段202382](https://collectionapi.metmuseum.org/api/collection/v1/iiif/45616/202382/main-image)目验日天真言、太阳直日更、人物圆相和旁列文字，非十二宫生日盘。[卷末分段202379](https://collectionapi.metmuseum.org/api/collection/v1/iiif/45616/202379/main-image)实际目验左方两列题跋含天慶三年八月十七日写取、宗観天治二年二月廿二日书写已了；今/令字细形暂不裁决。右方另有金、水字标记图像，不是题跋另一件物品。[东京文化财研究所年纪资料4474](https://www.tobunken.go.jp/materials/nenki/13062.html) l51–62，奥书同载940年旧本抄记、1125年宗观抄记、青莲院旧藏；但目录年纪字段把天庆三年与1125并列，内文又明标940，须按可见双纪年分层，不将字段错误当实物异文。尺寸该目28.6×845.8cm，Met28.5×808.3cm，可能度量对象含装裱/不同测量口径，未核，不合并数值。1125现存卷与跋中940旧本记载相距185年，940的独立原卷未见，不把1125实物定为940，更不推知中国原图年代。图像未取原始字节hash，仅核公开分段，未逐幅校释。另[MOA星曼荼罗残欠](https://www.moaart.or.jp/en/collections/014/) l73–81，馆方称1113年六月廿三日题记、十六叶册、28×16cm、东寺旧藏；北斗、九曜、十二宫、二十八宿组成密教仪轨图。仅馆目，未独立核纪年原字；1113与1125为不同实物及形式，亦不自动建立它们相互抄传。与12z已有1113命例分开（命例时间不等于曼荼罗制作年）。[日本文化遗产在线九曜像](https://online.bunka.go.jp/heritages/detail/524320)列11–12世纪吴哥时期九曜序，另为东南亚比较候选，尚未实物图核阅；不能据其年代范围确定独立具体刊年。

**4. 九曜与十一曜的历史解释竞争。** 实读[《元始天尊说十一曜大消灾神咒经》正统道藏受读](https://zh.wikisource.org/wiki/元始天尊說十一曜大消災神呪經) l111–126、128–202：总咒九星/五星与十一曜分列，单神顺序日、月、木、火、金、水、土、罗、计、紫气、月孛；并谈行度与宫宿及国家分野，属禳灾仪式文本，未见这段给出独立起局、日主/命宫锚点或十四主星安置公式。[道教文化中心索引](https://zh.daoinfo.org/index.php?title=元始天尊說十一曜大消災神咒經&variant=zh-hans) l4–10，辰字号、涵芬楼29、提要43，撰人不详、推测唐宋间；只是后出目录推测，不给早期精确成书年。钮卫星2012[期刊摘要及引文](https://worl.cbpt.cnki.net/portal/journal/portal/client/paper/74c3897466f2494e3d67efcc85a0d806) l21–57、108–150 明确提出十一曜由本土术士在九曜基础上改造的假说，反对简单归源聿斯经，并列杜光庭广成集、灵台经等早期引证。未读付费全文，不能替作者扩写论证，也不裁定竞争起源；旧12n晁公武对秤星经所列印度可能说亦保留。故宫[讲坛介绍](https://www.dpm.org.cn/learing_detail/368525.html)提及972日藏经图、1005苏州印件、西夏莫高61窟十一曜图；而数字敦煌[61窟馆方目录](https://www.e-dunhuang.com/cave/10.0001/0001.0001.0061)中文检索摘要称甬道元代壁画、南北壁描述九曜且残毁；本轮打开英文版未找到中文十一曜词，不能由摘要裁决年代/神数。不同墙面、历史修补、描述范围可能影响计数，保留西夏/元及九/十一未决。新重点是找到具款的十一曜实物及早期道经可辨页，不把九曜加紫气月孛的集合关系等同直接文本传承。已有975 P.4071十一曜见生题和相关命例页图继续复用，不重复申报。无预测功能变更。

**NEXT及限制。** 新请求15FF-R9-882-calendar-1005-amulet-1125-japan-icons-20261129 blob `33cf6ea62614ff4a75a6a7ec3d5de3153d1409ca`（24词）同报告与prepare单一QUERY pin原子提交。领取精确HEAD查重后，先核钮卫星引杜光庭《广成集》可公开原文、十一曜早期书目及历算机制，或转其他重要广度缺口；882原片与1005细字、940原本和莫高61壁画年代/神数仍OPEN，不无限重试。R8大台账正式写入仍无已验证通道，不改权限、测试、权威或排盘算法。未正式准入候选来源，1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选传播/异文存检查点），不终验。


### 13bv. 杜光庭两类月孛应用、932十一曜细行历及道经星神同名防混（2026-11-29）

基线HEAD `e8454c3679572697fd7aa909adb804cb9bd4c876`、tree `3889e082b1270bf0ac43ba0a4b127fcd4907d24e`，R1/R2协议blob未变，六权威实际绑定6/6，恢复视图4452字符，近四提交、13bu断点和开放PR364复核，不改PR。21 Actions初读20 success/1 in_progress。[精确HEAD连续性run46179531450](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46179531450) job141085716040实际日志62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bu查询**：
```json
{"query_id":"15FF-R9-882-calendar-1005-amulet-1125-japan-icons-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"33cf6ea62614ff4a75a6a7ec3d5de3153d1409ca","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"45616":1,"Or.8210/P.10":0,"Or.8210 / P.10":0,"6A237A6AAD034D59A7D162148DDF53AD":0,"樊賞":0,"樊赏":0,"推男女九曜星圖":0,"推男女九曜星图":0,"瑞光塔":0,"瑞光寺":0,"大隨求陀羅尼":0,"大随求陀罗尼":0,"2077-1444/16/5/635":0,"1975.268.4":0,"九曜秘暦":0,"九曜秘曆":0,"九曜秘历":0,"nenki/13062.html":0,"星曼荼羅":0,"星曼荼罗":0,"DZ0043":0,"十一曜大消災":0,"十一曜大消灾":0,"74c3897466f2494e3d67efcc85a0d806":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["45616"]}],"truncated":false}
```
唯一命中为根ea2ab50479450c39ce3fc7a00ea91cd713bf4a60，实际解析匹配两条EXT-TIANYIGE-TIEQIN-QING-MS-0004561-ZHUNZHAI-FENGGU-HUANG-PROVENANCE及EXT-TIANYIGE-TIEQIN-QING-MS-0004561-TONGHU-ZHUNZHAI-COMPOSITE-FINGERPRINT，命中45616为无关字符串重合，不是Met 45616物件；不可把字面命中自动当同物件。其余23词零命中仅限正式字面范围。复用13bt、13bu及13m/n、12n/p/q/v、15CF/CQ历史对照；检查点396595字符实际搜索杜光庭/广成集，仅见前轮学术引证及下一步，紫微史纲未见直接目标词。本轮不重复旧命例及佛教图像。

**1. 杜光庭传文存在国家分野与个人本命两种月孛用法。** 实读[四库传文《广成集》卷九](https://zh.wikisource.org/zh-hans/廣成集_(四庫全書本)/卷09)、[四部丛刊传文卷九](https://zh.wikisource.org/zh-hant/廣成集_(四部叢刊本)/卷第九)、[ctext卷九](https://ctext.org/wiki.pl?chapter=357988&if=en)，其中〈李延福为蜀王修罗天醮词〉说月孛行井宿，另列大游、四神、天一、地一等；〈孙途司马本命醮词〉将月孛经过宿位与天符、勾绞、小运伏吟、大运冲破等并列。[识典SK2308孙途篇](https://www.shidianguji.com/book/SK2308/chapter/1jupaoyslzfvr)与前者四库文均作大运今年，四部丛刊及ctext作大运行年；不是同一固定用语的双独立原页，不能据异文改定现代大运名称。这里的十三宿内也不自动解释为全周只有十三宿或月孛一周十三年。两个例子区分国家分野占候与个人命运祈禳，既能看到外来星命知识与传统干支运限神煞在同一作品中并列，也不能推断现代紫微大小限函数已经成形。另[《全唐文》卷938](https://ctext.org/wiki.pl?chapter=973813&if=en)检索见月孛躔井宿及地一坤隅，属于另一汇编收到文字，不增加独立唐代物理证据。〈张相公九曜醮词〉[卷十四受读](https://wk.100ke.info/zh/廣成集/卷十四)及[另一电子段](https://wentsing.com/bookContent/d3d16c6305194fc5bf99417a572c2933_942493badc524e7b96017f2e18de9e23.html)另列土星、计都、神首火星及生月命位；不能从该处重新构造完整出生盘或年代。未取目标古刻原叶、未作天象反算，不给杜氏醮词精确成文日。全览find对月孛、紫炁、九曜均阴性而分卷明有月孛，不能以工具阴性声称全书无紫炁或九曜。

**2. 932官方历算节点。** [王溥《五代会要》卷十八 NA04931](https://www.shidianguji.com/book/NA04931/chapter/1m74da3auqe57) l14–18、[NGJ8920998208076](https://www.shidianguji.com/book/NGJ8920998208076/chapter/1lules8p516h2)搜索传文、[四库系卷十八](https://zh.wikisource.org/zh-hans/五代㑹要_(四庫全書本)/卷18)及[通行受读卷十八](https://zh.wikisource.org/zh-hans/五代會要/卷十八)均载长兴三年司天台应逐年向史馆报十一曜细行历、周天行度与祥变；通行受读有二月，前二电子本缺月字。旧例仅报星曜事项而不载占言，敕令司天台密奏留中与其余历象、灾祥入史馆相区别，表明历算、档案与占断是不同制度职责。以长兴元年930为年号锚，三年932。此为北宋王溥所编制度记载的事件年，不是932原件，也不证明现存细行历文本或各曜运算参数齐全，更不能宣称首次发明十一曜。实际打开[SSID12902092第三册PDF](https://upload.wikimedia.org/wikipedia/commons/e/ee/SSID-12902092_五代會要_3.pdf)提取l514–515有同条，截图index70因18,925,200字节限制失败；页码仅试探，未绑定目标印页及影像。电子提取有旧祠祀中星曆事等疑字，不以其覆盖前述收到文句。与975 P.4071个人十一曜见生例（既有原页核验）形成不同场景的独立历史锚点：932制度记录、975写卷，相距43年，不等于同一历法或历表直接传授；932−882=50年，882民历仅有九曜研究定位，不能说九曜在50年内一定演化为十一曜。

**3. 紫炁的命名与早期断代争论。** [太上三十六部尊经〈内音经〉](https://ctext.org/wiki.pl?chapter=80840&if=en)受读明确紫炁不示象且不兴灾异；[上清经/内音经同书受读](https://chinesebook.org/books/tai-shang-san-shi-liu-bu-zun-jing)另有十一曜、二十八宿图形及本命年月日时布灯。此为仪式所用出生信息，不是安星计算说明。孙伟杰、盖建民2016[论文公开转载](https://www.astro-read.com/zh-hans/arcview/217) l56–73推测紫炁因不兴灾而少见于杜氏醮词，并以朱法满720卒年等论证十一曜可能更早；其转引卷45书名作十一曜行年，但[《道门科范大全集》卷45](https://zh.wikisource.org/zh-hant/道門科範大全集/卷四十五)及[ctext卷45](https://ctext.org/wiki.pl?chapter=615489&if=gb&remap=gb)现受读均作十一曜忏，保留转引差，不把行年与忏作为已证异本。该卷还并列紫微帝座、十一大曜、南北斗、二十八宿、十二分次，记杜天师旧河图九曜醮仪、后有十一曜忏；后出科仪编纂者（题仲励）追述不能直接成为杜光庭本人原著刊记。720之前的是经名/相关引文的可能年代，尚未核早期引文是否含十一曜的具体句，不据经名倒填收到文本全部内容年代。另[现代研究《唐宋之际道教对佛教、景教天文学的回应》公开摘要](https://www.academia.edu/145350843/)及[ResearchGate题名/检索节录](https://www.researchgate.net/publication/398421612)提出天象回推论证月孛为白道远地点，并讨论天一与紫炁联系；本轮只核摘要/节录，不复述未核全文参数，也不视天一必等同紫炁：在杜氏国家占候语境天一与太一、地一及其他神并列，后世同名/合称不可反推所有用法。钮卫星2012本土改造说、720以前十一曜假说和晚唐四余形成说各自留待核具体引文、版本及计算参数。此轮无直接原叶证据证明某一说成立，无紫微斗数起源裁决。古代宗教吉凶只属思想史，不作预测事实。

**NEXT及限制。** 新请求15FF-R9-guangchengji-month-apogee-932-official-ephemeris-20261129 blob `0605f392f089a885f1ee6c29b6cff0e76839cc76`（24词）与本报告、prepare单一QUERY pin同原子提交。领取全库结果，优先复用五代会要、广成集、道经旧登记，下一轮查朱法满《要修科仪戒律钞》具体引文是否含十一曜（而不仅书名）及宋代紫炁/月孛历法位置与周期；若无独立原页就回到广度缺口，避免反复访问同一超限PDF。R8大台账正式发布仍无验证通道；未改权限、测试、权威或排盘算法；1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选存检查点，未正式准入），不终验。


### 13bw. 朱法满引经断代边界、革象新书月孛数值及七政算四余周积一致性复算（2026-11-29）

基线HEAD `743accd6f26877e33beb2a227888059c4532c55c`、tree `25aa22c7ce1c58ed3918770ade0e1dc58d9df47e`。R1/R2协议及六权威绑定6/6，恢复视图5010 UTF-8字节（首次工具投影误用TextEncoder，改用encodeURIComponent复算；未把失败调用作为已完成核验），开放PR364未改。精确HEAD [连续性run46180017585](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46180017585) job141087223333成功，21 Actions初读20 success/1 in_progress，62遗漏测试及9项R2测试通过，R8 PASS_PREPARED_NOT_PUBLISHED，四门禁PASS、候选查询STALE_CHECKPOINT。正式1.1587.0、1499来源/279分片、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bv查询**：实际核验HEAD scripts tree中project-context-r2.py blob3387254ce53ec0a1f1a3b779291e0c40997bf190，成功job日志如下：
```json
{"query_id":"15FF-R9-guangchengji-month-apogee-932-official-ephemeris-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"0605f392f089a885f1ee6c29b6cff0e76839cc76","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"80840":0,"357988":0,"615489":0,"12902092":0,"398421612":0,"杜光庭":0,"廣成集":0,"广成集":0,"李延福":0,"孫途司馬":0,"孙途司马":0,"十一曜細行曆":0,"十一曜细行历":0,"十一曜細行歷":0,"五代會要":0,"五代会要":0,"長興三年":0,"长兴三年":0,"1m74da3auqe57":0,"1lules8p516h2":0,"1jupaoyslzfvr":0,"河圖九曜醮儀":0,"十一曜懺":0,"道門科範大全集":0},"hits":[],"truncated":false}
```
24词全库280文件1499记录零命中，只是正式登记字面结果，不证明语义无重，不宣布13bv候选正式准入。复用13bv、13bu及此前P4071的紫炁候选数值与坐标边界。

**1. 720年前十一曜说的引书断代尚不能成立为确证。** [道教文化中心索引](https://zh.daoinfo.org/index.php?title=要修科仪戒律钞&variant=zh-hans)著录朱法满十六卷、正统道藏洞玄部戒律类、提要462，涵芬楼204–207册；[识典JYJ280卷一](https://www.shidianguji.com/book/JYJ280/chapter/1mkqocn2op72y)及[中国经典书籍受读](https://chinesebook.org/books/yao-xiu-ke-yi-jie-lu-chao)搜索摘要有经目次序第六内音，非直接引出十一曜句。[维基文库页面](https://zh.wikisource.org/zh-hans/要修科仪戒律钞)仅238行，find内音、十一曜均未命中，不能当十六卷全部正文否证；chinesedaoism全文find访问DisabledError，识典首篇及繁简全文检索亦未定位确切十一曜引句。本轮只能确认经名候选及索引身份，未完成全文校读、内音经段落引文逐句核对或早期原叶核验；朱法满归属年代不能给今传内音经全部段落断代。720前完整十一曜仍属待证假说；932事件的五代会要收到文本及975 P4071原叶继续为不同等级的历史锚，不把后出道经无条件回溯。未获直接宋代紫气/孛历表，转元明及朝鲜可核参数，不称已找到宋历全文。

**2. 元代作品层月孛关系及后出校注边界。** 实读[识典NCL06265A重刊革象新书卷上](https://www.shidianguji.com/zh/book/NCL06265A/chapter/1lyra6et1dxju) l99–102，明确气孛均行、罗计逆行，月行盈缩一转27.5546日、月行368.37045古度、孛行3.11405古度，罗计交终月行363.7934古度、逆行1.4630古度，紫气约28年而周。数值按古代百分位分秒拆读，不按现代六十分制角分秒。实际JS复算368.37045−3.11405=365.2564，363.7934+1.4630=365.2564，两个独立表达得到相同周天古度；同一识典章节简繁检索摘要分别出现孛行二度、三度，已打开繁体正文为三度，二度候选得到366.2564，偏一古度；只能记录数字转录歧异与内部自洽的三度候选，不改原刻字。由3.11405/27.5546推月孛周天3231.96288日，与下节3231.9684相差约0.00552日；不证明直接抄表。书中六十二年七周为近似，按一年365.2564日得3235.12811日，与下节差3.15971日；与精确日率不可强行合为完全同值。[四库受读《重修革象新书》卷上](https://ctext.org/wiki.pl?chapter=568332&if=en) l14另将六十二日行七度及六十二年七周天归于李淳风，后出归属不等于唐代原始文献；同段清代案语明确区别月孛与彗孛，不能把校注论点倒作赵氏原话。[四库提要](https://zh.wikisource.org/zh-hans/革象新书_(四库全书本))区分赵氏原帙、王祎删润与永乐大典辑文；书目二卷正德十五年本仅为待绑定NCL物件线索，未取得原页刊记或作版本同一裁定。此为元代归属作品的后出受读，而非已目验元刻或宋刻。

**3. 朝鲜《世宗实录·七政算内外篇》内篇四余参数的三重自洽。** [维基受读内篇第七四馀星](https://zh.wikisource.org/zh-hans/朝鮮王朝實錄/世宗實錄/七政算內外篇) l1923–2026提供紫气、月孛、罗计的周积、半周积、度率、日行分、入宿次及入十二次计算。按该表万分日及古度百分位解码，以紫气周积除28所得365.2564作为本轮候选周天古度及年长归一基准（不是据现代365.2422或360直接套入）。实际JS结果：

|对象|周积日|半周积日|度率 日/古度|日行 古度/日|度率×365.2564减周积（日）|
|---|---:|---:|---:|---:|---:|
|紫气|10227.1792|5113.5896|28|0.03571429|约0|
|月孛|3231.9684|1615.9842|8.848492|0.11301361|-0.0000666512|
|罗计|6793.4432|3396.7216|18.59910776|0.05376602|-0.0000563703|

半周积×2逐组等于周积（3/3）；度率×古周天与周积误差均小于0.0001日（3/3）；日行与度率倒数差均小于5×10^-9古度/日（3/3），实际9/9数值关系通过，只是表内算术校验，不是天文观测误差或9个独立见证。原文气孛顺行、罗计逆行，另有纪日入宿及入十二次的求法；周积归一后约28、8.84849218、18.59910791年。现代360度坐标仅作单位换算，360/周积分别0.03520032、0.11138723、0.05299227度/日，罗计方向为负；不生成现代星历或出生盘。维基图表原图标记仍未实际获取；朝鲜官方实录原叶及明代《古今律历考》卷58对应表未核，只见[后者受读](https://ctext.org/wiki.pl?chapter=732672&if=gb)搜索摘要同近似周积，未证明具体版本直传。不能用此15世纪文本倒证宋代已用同样参数。七政算外篇明用360度/六十分等，不把内篇古度率移植外篇。现代七政四余诸派是否使用相同历算参数须另作版本/规则审计。此处四余为随历日计算位置的历算对象，与紫微斗数按干支、五行局和生日安星的算法分离，不重开排盘核心。

**NEXT及限制。** 新查询15FF-R9-yaoxiu-gexiang-chiljeongsan-four-extra-parameters-20261129 blob `9fdc2abfc6ac47ca078568adc5f5aa9cba14a4a7`（24词）与本报告、prepare单一QUERY pin原子提交。领取精确HEAD查重后，优先核七政算四余表的朝鲜官方原页及《明史》历志参数继承关系；若无低成本独立原证，回到跨文明广度框架，避免持续重复同类计算。720前原句、宋代独立四余表、元代书的原叶与具体版本、四余起源竞争解释未决；R8大台账正式发布仍受阻，不改权限、测试、正式权威或排盘算法。transmission_impact=NONE，候选入检查点、未正式准入；1499/279、59 OPEN五P0、core CLOSED，不终验。


### 13bx. 朝鲜官修受读四余表定位与明代历法周积、至后策的跨区域比较（2026-11-29）

启动实际HEAD `29a42942edf03cd1e56437be9284ee9f519ef822`、tree `7244c11ccda85a6e3bb74b7a5e415757efd86c2d`，R1/R2、权威/宪章/传承/广度政策及五P0恢复；六绑定6/6、恢复视图5010 UTF-8字节。近四提交与PR364核对。21 Actions 20 success/1 in_progress；[连续性run46180454247](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46180454247) job141088591417成功，62遗漏测试、9项R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS，候选请求STALE_CHECKPOINT）。启动一次错误地直接输出完整commit及长报告，返回截断；随后改成字段白名单及尾段读取，不能将截断输出视为完整复核。普通current-state正文空，采用已验证R2派生视图；本地git及API DNS失败，使用连接器。正式1.1587.0，1499/279，222/222，819/581，59 OPEN五P0，core CLOSED。

**领取13bw查询**：精确HEAD上述job的实际日志：
```json
{"query_id":"15FF-R9-yaoxiu-gexiang-chiljeongsan-four-extra-parameters-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"9fdc2abfc6ac47ca078568adc5f5aa9cba14a4a7","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"朱法滿":0,"朱法满":0,"要修科儀戒律鈔":0,"要修科仪戒律钞":0,"JYJ280":0,"LSDZ0466":0,"DZ0463":0,"1mkqocn2op72y":0,"NCL06265A":0,"1lyra6et1dxju":0,"革象新書":1,"革象新书":0,"重修革象新書":0,"568332":0,"1474554":0,"七政算內外篇":0,"七政算内外篇":0,"四餘星第七":0,"四馀星第七":0,"六十二日行七度":0,"六十二年七周天":0,"三百六十八度三十七分":0,"3231.9684":0,"10227.1792":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["革象新書"]}],"truncated":false}
```
实际解析根976889字符，两个匹配来源 EXT-WIKIMEDIA-GEXIANG-XINSHU-CADAL06054852、EXT-NCL-GEXIANG-NCL06265-ZHENGDE15-1520。后者已登记78页明正德十五年宣威公署刊本，p5内部刊记、p36–37百刻/子时控制；不能把已核其他页视作四余目标页已核，也不能仅凭识典NCL06265A名称自动判同一物件。优先复用旧登记，不重复申报；其余零命中只限正式字面范围。

**1. 韩国官方电子受读及具体物件定位。** [国史编纂委员会世宗实录158卷四余星](https://sillok.history.go.kr/id/wda_500330)定位太白山史库本62册158卷19张A面，国编影印本6册47面。三个直接下级条目分别为[紫气](https://sillok.history.go.kr/id/wda_50033001) l125–153，19张A/影印47；[月孛](https://sillok.history.go.kr/id/wda_50033002) l125–153，21张B/影印48；[罗计](https://sillok.history.go.kr/id/wda_50033003) l125–157，24张A/影印50。官方可读汉文确认13bw的周期、半周、度率、日行及顺逆方向；网页图标和原本按钮未暴露实际可读原页图像，本轮仅官方版本定位电子转录，不提升为目验字形/独立古叶。四余表中罗计共享周期不等于两个独立周期；原始历表尚待物理原叶校读。

**2. 周期与历元差异分开。** 实读[《明史》卷36步四余](https://zh.wikisource.org/wiki/明史/卷36) l848–879（清编明代历法受读，表格略），三组周日、度率、日行与朝鲜表9/9字面数值相符（古度、万分日同尺度）：紫气10227.1792/28/0.03571429，月孛3231.9684/8.848492/0.11301361，罗计6793.4432/18.59910776/0.05376602。以下至后策按万分日转为日，不将历元常数误读成周期：

|对象|朝鲜至后策（日）|明史至后策（日）|明减朝（日）|
|---|---:|---:|---:|
|紫气|1256.5224|8194.9623|6938.4399|
|月孛|2384.1092|1220.4659|-1163.6433|
|罗睺|1680.8602|5333.6217|3652.7615|
|计都|5077.5818|1936.9001|-3140.6817|

实际JS复算两套罗计至后策差的绝对值均3396.7216日，恰为共同周期6793.4432的一半，验证对径关系2/2，不需要假定两张表历元相同。四项至后策均不相同，不能只凭9组数值相同认定一对一直接抄传；还须核中积、历元、起算锚点、坐标和入宿表。清代明史收到文本不等于明代原表原件。共享数值/结构支持共同历算传统候选，非紫微斗数传承证据。朝鲜官网另列推至后策、周后策、初末度、入月日及十二次诸条，未逐项复核。明史数字转录的罗名缺字、月日句疑字不径改。

**3. 明代同类资料存在内部数值批评线索。** [古今律历考卷58](https://ctext.org/wiki.pl?chapter=732672&if=gb)检索节录列辛巳为元、月孛至后策2384.1092与朝鲜相同，[卷66](https://ctext.org/wiki.pl?chapter=832093&if=gb)节录另批评大统以日行累算宿度的周积与周天不协，提出替代计算。两页实际打开403，仅按检索节录定位，不据此裁决不同候选数、作者意图或传承方向。[卷64](https://ctext.org/wiki.pl?chapter=648365&if=gb)节录的西域/天竺传入说也是后出叙述，不倒证早期四余全部来自印度。该线索在后续有可读全卷或原页时处理，不重复访问失败网页。

**NEXT及限制。** 新查询15FF-R9-sillok-four-extra-ming-calendar-phase-20261129 blob `aa59b693361a2470a444ce32b31d2818933ec4de`（24词）与报告、prepare单一QUERY pin同原子提交。下一轮领取精确HEAD查询结果；先复用正德本旧扫描定位四余目标页及核《古今律历考》不同算法候选，若无直接可达材料，回到15FF跨文明整体广度缺口（特别是早期方盘与宫位/运限机制，而非无限重复四余参数）。R8大台账仍未正式发布，保留全部P0和来源断代未决；不改正式登记、权限、测试或排盘算法；transmission_impact=NONE（候选留检查点），不终验。


### 13by. 邢云路四余周积修订与辛巳—甲子历元转换精确复算（2026-11-29）

HEAD `bd1ab56d399a2ed7386e487169f1f8549fc8bbbb`、tree `9ee6dea963639edce43749c677c5ffa94831d2a7`，同会话复用已读R1/R2政策，六绑定6/6，视图5010字节，五P0保留。精确HEAD [连续性run46180824278](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46180824278) job141089724287成功，62遗漏+9 R2测试、R8 PASS_PREPARED_NOT_PUBLISHED，四门禁PASS、候选请求STALE_CHECKPOINT；21 Actions 20 success/1 in_progress。正式1.1587.0，1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bx查重**：
```json
{"query_id":"15FF-R9-sillok-four-extra-ming-calendar-phase-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"aa59b693361a2470a444ce32b31d2818933ec4de","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":7,"per_term_matching_files":{"629659":0,"648365":0,"732672":0,"832093":0,"wda_500330":0,"wda_50033001":0,"wda_50033002":0,"wda_50033003":0,"世宗實錄":1,"世宗实录":2,"七政算":1,"太白山":2,"步四餘":0,"步四馀":0,"明史稿":2,"古今律歷考":1,"古今律历考":2,"NCL-06265":1,"日行五分三七六六零二":0,"至後策":0,"至后策":0,"6793.4432":0,"1256.5224":0,"8194.9623":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["世宗實錄","七政算","明史稿","古今律历考","NCL-06265"]},{"path":"docs/research/MING-DATONG-YEHUOBIAN-12QE-EXTERNAL-SOURCE-REGISTRY-DELTA-R1.json","blob_sha":"498ec4b80bfd7eca14b98b5642d8547ca32038d6","terms":["明史稿"]},{"path":"docs/research/TIANWEN-13XS-JIANGSU2012-YANGZHOU02273-FIRSTPARTY-SOURCE-SHARD-R1.json","blob_sha":"dff6357df61a2f74bbd667156b94d7ba42d610f4","terms":["古今律历考"]},{"path":"docs/research/TIANWEN-13YZ-NLC511-1936-XING-J45-SOURCE-SHARD-R1.json","blob_sha":"ab2841b5c92634e21a7adbd6bc4b1390c953bd7d","terms":["古今律歷考"]},{"path":"docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json","blob_sha":"2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4","terms":["世宗实录"]},{"path":"docs/research/TIANWEN-14Z-SEJO-1466-INSTITUTION-SOURCE-SHARD-R1.json","blob_sha":"a7d16d7206ab2824de62dccc2292c68a46d4f519","terms":["太白山"]},{"path":"docs/research/TIANWEN-15BN-JOSEON-EXAM-FOLIOS-SOURCE-SHARD-R1.json","blob_sha":"e1e0acf12a22db3608dc7fefe8b47ed5f70edab4","terms":["世宗实录","太白山"]}],"truncated":false}
```
七命中文件均精确HEAD blob匹配、实际解析。根647条复用EXT-WIKISOURCE-GUJIN-LULIKAO-V49-DATONG、V50-SHOUSHI-PRECISION（不同卷）、EXT-KYUJANGGAK-CHILJEONGSAN-NAEPYEON-G894-1444（不同物理见证）、EXT-NIKH-SEJONG-SILLOK-V156-CHILJEONGSAN-TABLES、EXT-SILLOK-SEJONG158-HANYANG-DAYNIGHT（不同条目）、EXT-NCL-GEXIANG-NCL06265-ZHENGDE15-1520，以及明实录/明史稿既登记。其余六分片命中为12QE王鸿绪明史稿待核定位、13XS扬州徐安1599补配目录、13YZ1936排印卷45、13ZU朝鲜1430/1445考试训练、14Z1466官制、15BN太白山影印卷47；非本轮卷158四余条直接登记。保持原身份，不重复登记同一物件，不把未命中当语义无重。

**1. 四余表三方复核与关键历元转换。** [《古今律历考》卷58四库受读](https://zh.wikisource.org/zh-hans/古今律历考_(四库全书本)/卷58) l177–201（oldid771724）实际全文可读，紫气、月孛、罗计周积与朝鲜官方[紫气](https://sillok.history.go.kr/id/wda_50033001)、[月孛](https://sillok.history.go.kr/id/wda_50033002)、[罗计](https://sillok.history.go.kr/id/wda_50033003) l135–157相同，辛巳为元四至后策1256.5224、2384.1092、1680.8602、5077.5818亦4/4相同；卷58月孛日行受读为0.1130136（少末一位），朝鲜及[《明史》卷36](https://zh.wikisource.org/wiki/明史/卷36) l848–879（oldid2594650）为0.11301361，不声称三方日行完全同精度，不擅改原字。《明史》与朝鲜9/9周期/度率/日行对应数仍成立，前轮四项至后策不同的事实不变，但现在可解释为历元平移：据[《明史》卷35](https://zh.wikisource.org/zh/明史/卷35)及[王鸿绪明史稿卷32](https://www.shidianguji.com/book/NA03560/chapter/1m8gn3pkdutyg)搜索受读，距算104（含起算年），中积376199775万分日=37619.9775日=103×365.2425日；辛巳1281至洪武甲子1384相隔103年，不将距算104误作104整年。依据卷36的中积加至后策、满周去之，实际JS整数复算：
 
|对象|旧至后策万分日|周日万分日|整周商|余数万分日|《明史》万分日|差|
|---|---:|---:|---:|---:|---:|---:|
|紫气|12565224|102271792|3|81949623|81949623|0|
|月孛|23841092|32319684|12|12204659|12204659|0|
|罗睺|16808602|67934432|5|53336217|53336217|0|
|计都|50775818|67934432|6|19369001|19369001|0|

4/4完全吻合，无浮点误差；支持这两组常数同一历算框架下的历元转换，而非独立参数偶合。中积采用史载值，103×365.2425为等值算术控制，不据此判定授时/大统全部岁实政策一致；明史卷35及明史稿本次只用检索定位与节录，未核古叶；朝鲜条目为官方电子转录，不增加物理证据数。不能把四余历算承袭等同于紫微斗数的直接传承。

**2. 明代算法批评与修正周期。** 实读[邢云路《古今律历考》卷66](https://zh.wikisource.org/zh-hant/古今律厯考_(四庫全書本)/卷66) l113–117（oldid620392），并与卷58 l201互证，同一作者同一传世作品两个段落，非独立作者见证。邢氏指出大统日行分舍入后逐宿累算不合周天365.2575古度，主张直接乘度率。实际JS复算：

|对象|旧周积日|邢氏修正日|差日|差现代分钟|度率×365.2575日|乘积减修正日|
|---|---:|---:|---:|---:|---:|---:|
|紫气|10227.1792|10227.2100|0.0308|44.352|10227.21|0|
|月孛|3231.9684|3231.9780|0.0096|13.824|3231.97806669|0.00006669|
|罗计|6793.4432|6793.4636|0.0204|29.376|6793.4636026482|0.0000026482|

修正均与乘法在万分日截位内相合。紫气旧周积/28=365.2564，差0.0011古度即古代百分位十一秒；对应旧周积差三刻零八分=0.0308日。箕9.59古度/0.03571429=268.51996778日，精确度率乘法9.59×28=268.52日。书中将误差归因于大统舍入累积，本轮未逐宿重演整表（电子图标未读全部原图），不能把差值全归于单次日行末位舍入，更不是观测精度或现代星历误差。这里天周古度365.2575与中积岁长365.2425是两个不同物理量，严禁混同。保留大统制度参数与邢氏学术修订为两条版本化候选，不代替排盘核心。

**3. 正德本原叶访问边界。** 已登记[Commons NCL-06265](https://commons.wikimedia.org/wiki/File:NCL-06265_重刊革象新書.pdf) 78页、71251032字节，原PDF实际点击返回400大小超限，无法取得目标PDF截图，不能声称原叶目验；馆方[联合目录1214369](https://catalog.digitalarchives.tw/item/00/12/87/a1.html) 明正德十五年宣威公署刊本、平图011907-011908、两册、故宫管理，是目录线索，不自动与NCL-06265或识典NCL06265A合并。既有正德本刊记及百刻页证据不等于四余目标页。无必要再重复请求同一超限PDF，留待可合法获得的独立页图或本地原件。

**NEXT及限制。** 请求15FF-R9-xing-yunlu-four-extra-epoch-replay-20261129 blob `80c0b3bb66dcb48f1ab352d4ed58c4729882966c`（24词）与本报告和prepare单一QUERY pin原子提交；下轮领取精确HEAD结果，优先回到跨文明整体覆盖：具年代的早期命盘、宫位及运限机制、印度与伊朗/中亚中介证据；不再无止境细化四余历算，保留正德目标原叶、逐宿表、早期来源、R8正式大台账发布等缺口。无新正式来源准入或图谱改写，transmission_impact=NONE，保持五P0、core CLOSED、不终验。


### 13bz. 希腊化、印度及波斯—阿拉伯运限机制对照与跨语转换证据（2026-11-29）

基线HEAD `dacda310531353c204b215110d73906eddff7e8f`、tree `24dda3dd79a27932e284978dad902778a64583d6`，同会话复用R1/R2等政策，六绑定6/6、视图5010字节、全部五P0复核。21 Actions 20 success/1 in_progress；[连续性run46181040076](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46181040076) job141090405944成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0，1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13by查询**：
```json
{"query_id":"15FF-R9-xing-yunlu-four-extra-epoch-replay-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"80c0b3bb66dcb48f1ab352d4ed58c4729882966c","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":5,"per_term_matching_files":{"620392":0,"771724":0,"1214369":0,"2594650":0,"376199775":0,"邢雲路":3,"邢云路":1,"古今律厯考":1,"古今律曆考":3,"古今律历考":2,"卷五十八":0,"卷六十六":0,"NCL06265":1,"NCL-06265":1,"平圖011907":0,"平图011907":0,"三億七千六百一十九萬九千七百七十五":0,"三亿七千六百一十九万九千七百七十五":0,"至元辛巳":1,"洪武甲子":0,"四餘立成鈐":0,"四馀立成钤":0,"NA03560":1,"1m8gn3pkdutyg":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["邢雲路","邢云路","古今律厯考","古今律曆考","古今律历考","NCL06265","NCL-06265","至元辛巳"]},{"path":"docs/research/MING-DATONG-YEHUOBIAN-12QE-EXTERNAL-SOURCE-REGISTRY-DELTA-R1.json","blob_sha":"498ec4b80bfd7eca14b98b5642d8547ca32038d6","terms":["NA03560"]},{"path":"docs/research/TIANWEN-13TK-XINGYUNLU-NLC-CBM1408-SOURCE-SHARD-R1.json","blob_sha":"3bd6a19f4552dd551ec869f4eadfb97687ea951c","terms":["邢雲路","古今律曆考"]},{"path":"docs/research/TIANWEN-13WJ-NCL06272-1608-ORIGINAL-J45-SOURCE-SHARD-R1.json","blob_sha":"6655d029f73945da5f09646166148babe594d54a","terms":["邢雲路","古今律曆考"]},{"path":"docs/research/TIANWEN-13XS-JIANGSU2012-YANGZHOU02273-FIRSTPARTY-SOURCE-SHARD-R1.json","blob_sha":"dff6357df61a2f74bbd667156b94d7ba42d610f4","terms":["古今律历考"]}],"truncated":false}
```
五命中文件均实际解析及blob吻合。根647条中命中八既登记：EXT-WIKISOURCE-GUJIN-LULIKAO-V49-DATONG、V45-LICHENG、V50-SHOUSHI-PRECISION、EXT-XINGYUNLU-GUJIN-LVLIKAO-V47-NANJING-59-41、EXT-NCL-GEXIANG-NCL06265-ZHENGDE15-1520、EXT-NLC-XINGYUNLU-MING-WANLI-V2-DATONG-ENDPOINT-BINDING、EXT-WIKISOURCE-YUANSHI-V54-SHOUSHI-EPOCH-YING-SEPARATION、EXT-WIKISOURCE-XINGYUNLU-V1-SHOUSHI-YING-REVISION；余四片12QE明史稿待核、13TK NLC CBM1408卷45、13WJ NCL06272孫瑋1608卷45、13XS扬州徐安1599补配目录，皆与新卷58/66目标不同，不能以旧版同书即称目标已目验。查重仅字面，继续保留13by原叶缺口。旧检查点已有12w三方主序列、12y宫序、13n三类行限、13o洞微飞限以及13i Tājika书目，本轮选择新运限证据，不重复旧宫序表。

**1. 希腊化 Valens 星曜年数。** [Riley 2010公开英译](https://www.skyscript.co.uk/pdf/pubs/texts/valens/riley/docs/Vettius_Valens_Riley.pdf)卷IV第30节 l2312–2332，实际截图index93=印页92（index91实为印页90，已纠正），七曜最小年数土30、木12、火15、日19、金8、水20、月25，总129；四分之一分别7.5、3、3.75、4.75、2、5、6.25年，总32.25。JS复算两项总数吻合。卷IV l1975 明言存在多种时间分配办法，不能把此表当作Valens所有规则的唯一129年循环，更不可当作预期寿命。[译本发布说明](https://direct.skyscript.co.uk/valens_riley.html)明确1990年代初译2010公开；[2023重排说明](https://www.skyscript.co.uk/valens_janegca.html)定位作者2世纪安条克。仅目验现代译本印页，希腊语原本和校勘版未核；[希腊文网页](https://www.astrologicon.org/vettius-valens/vettius-valens-anthology-4b.html)403，未读原文。

**2. 印度 Varāhamihira 两类 daśā。** 实读[梵文第8.9颂及Neely译文](https://www.wisdomlib.org/hinduism/book/brihat-jataka-by-varahamihira-sanskrit-english/d/doc1501695.html) l52–58（网页头2017、译文标2007，暂不自行统一版年），[Aiyar VIII.1–4](https://www.chestofbooks.com.stason.org/new-age/astrology/Brihat-Jataka/Chapter-VIII-On-Planetary-Divisions-And-Sub-Divisions-Of-Life-Known-As-Dasas-An.html) l16–44、[VIII.9](https://www.chestofbooks.com.stason.org/new-age/astrology/Brihat-Jataka/On-Planetary-Divisions-And-Sub-Divisions-Of-Life-Known-As-Dasas-And-Antardasas.html) l55–64；第9颂七曜自然限月1、火2、水9、金20、木18、日20、土50，总120（JS实际复算），起点按该固定序列，不由月亮所在宿决定。第1–2颂另一套主限选择上升/日/月中强者，随后依角、续、落宫及星体强弱排序；限长取前章。第3–4颂子限根据相对宫位权重：限主1、同宫1/2、五九各1/3、七1/7、四八各1/4；多个对象及同宫选强等为Aiyar解释层，不能当唯一梵文句义。其示范四个对象权重12:6:4:3归一化为0.48、0.24、0.16、0.12，总1（JS复算）；仅为数学复核，不占断。第9颂后另有上升限的Yavana意见及异议，不能用“120”将自然限与后出月宿120年体系认定同一。梵语电子转录与现代译本未绑定早期古叶；Aiyar电子本无实物页核，保留版次边界。

**3. 波斯—阿拉伯 Firdār 与电子转录矛盾。** [比鲁尼《占星术原理》Wright英译电子文本](https://www.skyscript.co.uk/pdf/pubs/texts/albiruni/docs/albiruni.pdf) §395 l528–534、§438–439 l853–924。白昼日10、金8、水13、月9、土11、木12、火7；夜月9、土11、木12、火7、日10、金8、水13。七曜合70；昼夜只是起点循环移位，七曜限再等分七份，首份独主、其余共同主限，交点不分子限。该电子文本l909作龙首1年、龙尾2年，得73而脚注l923却说75；**原文读数未决**，不可静默改1为3。对照[Gansten论文p103注83](https://www.academia.edu/43648521/Samarasi%E1%B9%83ha_and_the_Early_Transmission_of_T%C4%81jika_Astrology)及[其他历史作者转引的3+2候选](https://www.apotelesma.it/wp-content/uploads/2016/02/Of_the_judgements_on_the_lunar_nodes.pdf)搜索摘要（未读PDF全文、不据以核古叶），常见75年需要70+3+2；本轮只作算术不裁定Wright印页的字。§437相邻表格提取有错行，亦不以其投票。两次尝试PDF截图index31/47均403，索引页码为电子文本试探非Wright原书印页。[NYPL 1934目录候选](https://old-digitalcollections.nypl.org/items/b5b8f361-6338-e9ec-e040-e00a18065cbe)搜索摘要标1029成书及1934翻译，打开403；不将目录当具体数字证据。后续可定位公开原书§438–439对应页。比鲁尼将该法归于波斯思想是当时作者的见证，不据此断定萨珊发明年或具体希腊词源。

**4. 跨语术语并非机械同一的正面案例。** 实读Gansten[2018卷期/2019刊行论文](https://www.academia.edu/43648521/Samarasi%E1%B9%83ha_and_the_Early_Transmission_of_T%C4%81jika_Astrology) p103（l168–176），[Lund大学出版记录](https://portal.research.lu.se/en/publications/samarasi%E1%B9%83ha-and-the-early-transmission-of-t%C4%81jika-astrology/)提供2019书目；DOI 10.1163/25425552-12340005正文403，复用公开全文替身，不计新物理见证。研究者认为13世纪候选作品Karmaprakāśa第10章前3颂从阿语qisma借词kisimā，随后却转入另一固定行星限Firdār，两者均可用梵语daśā表述；白昼节点位置还有异序，Gansten认为可能为作者误差但未找到阿语对应源，保留解释而非定论。明确的文本/术语/算法对照可以支持波斯—阿拉伯到印度Tājika传承的候选，但不是印度至中国紫微的证据。此为现代学术论证，未直接读取Karmaprakāśa第10章梵文古叶；不把作者推测当事实。此组案例说明相同“运限”名称或时间划分并不蕴含相同起点、方向、权重和历元。Valens最小年数129、印度自然限120、波斯常见75与紫微十年大限、八字大运分别保留，不混成一套算法；没有新增直接谱系裁决。古代吉凶描述仅用于历史，不验证现实预测。

**NEXT及限制。** 新查询15FF-R9-valens-brihat-biruni-firdar-period-mechanisms-20261129 blob `099e0e41e578c8f5eff2d1b83ada624473130603`（24词）与报告、prepare单一QUERY pin原子提交。领取全库命中后复用Gansten、Tājika及印度既登记，优先定位比鲁尼1934原书表格和可公开Karmaprakāśa原文；若无法获得则转早期年限/宫限中介（中国唐宋星命原文及可定年的传承证据），保持广度。此轮未正式准入来源，原叶未决、R8正式大型台账发布受阻；1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（跨语候选证据留检查点），不终验。


### 13ca. 印度Tājika自然限时间尺度变换、命例缺项与比鲁尼物件定位（2026-11-29）

基线HEAD `cbdf11fa6854355a7229ea0669128a62ad0c20ab`、tree `ccaea0416a548d25927d0041787ebbfa4d9075fb`，同会话复用已读R1/R2政策，六绑定6/6、恢复视图5010字节、全部五P0复核。21 Actions 20 success/1 in_progress；[连续性run46181267417](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46181267417) job141091126967成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0，1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13bz全库查询**：
```json
{"query_id":"15FF-R9-valens-brihat-biruni-firdar-period-mechanisms-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"099e0e41e578c8f5eff2d1b83ada624473130603","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"43648521":0,"Vettius Valens":0,"Vettius_Valens_Riley":0,"Mark Riley":0,"Mark T. Riley":0,"Chronocratorships":0,"Bṛhat Jātaka":0,"Brihat Jataka":0,"Chidambaram Aiyar":0,"Naisargika":0,"daśā":0,"dasha":0,"doc1501695":0,"Firdār":0,"firdar":0,"fardār":0,"al-Bīrūnī":0,"al-Biruni":0,"albiruni.pdf":0,"Ramsay Wright":0,"Karmaprakāśa":0,"Samarasiṃha":0,"Gansten":0,"25425552-12340005":0},"hits":[],"truncated":false}
```
24词280文件1499条零字面命中，不代表语义不重，不正式准入；既有13i的Tājika/Gansten检查点候选复用，不重复当独立物理见证。

**1. 印度旧自然限重标定为年、月、日。** [出版社2020书目](https://www.degruyterbrill.com/document/isbn/9789004433717/html) l158–198确认Gansten梵英校勘版ISBN9789004433717及Balabhadra 1649作品层；[JSTOR第7章](https://www.jstor.org/content/oa_chapter_edited/10.1163/j.ctv2gjwzsx.11)开放目录。实读[英译第7章第6节](https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500970.html) l55–91、[同校勘版梵文转写](https://www.wisdomlib.org/hinduism/book/hayanaratna-by-balabhadra-sanskrit/d/doc1501018.html) l340–366。引用Tājikamuktāvali 88–89和注3.11–13；月火水金木日土的原自然年数1/2/9/20/18/20/50，乘3得3/6/27/60/54/60/150太阳日；除12得月度30日，除6得日度60 ghaṭī。JS实际7项总和120、360、30、60。系数是时间尺度归一化而非将年直接换算成公历日；英译注1明确指向Bṛhajjātaka 8.9。年限在月强条件下从月亮所居星座的宫主开始，日限还有haddā锚点表达（同节l84按日返照上升haddā，与l56月亮所在宫haddā表述不同；并存保留，不强行统一）。作者所引早期书名和1649综合书自身分开，不将全部规则回溯到Varāhamihira时代。这里存在可验证的印度传统内部变换，而非对紫微起源的直接裁决。

**2. 命例算术缺项：梵英同一校勘版均缺月限。** 英译l76–78与梵文l355实际均列火星初段、后续水金木日土、火星尾段，没有月亮3日。实际整数六十分位计算：火星19;57,8度为71828角秒，余10;2,52为36172角秒；6/30比例给14365.6及7234.4个六十分位日秒，即3;59,25.6及2;0,34.4日，传文3;59,25及2;0,35日互补恰6日。全部已列段总357日，较理论表360少3日；按循环顺序土后月、再火星尾段可补足360，但这是推导候选，不擅改原文。梵英一致说明此处并非单纯英译遗漏的充分证据（同校勘版及数字替身，不是独立手稿），未核校勘异文及古叶，不裁定作者或转抄错误。

**3. 另一时间尺度变换的机械控制。** 实读[第7章第5节haddā](https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500969.html) l55–72、104–112，按星座内度区划分年、月、日，年每度12太阳日、月每度1日、日每度2 ghaṭī。狮子上升8;53,10度，金星区起点6度、长度5度；余2;6,50度×12=25;22日，已行2;53,10×12=34;38日。例中间土84、水72、火72、木72，首尾合360日（JS实际整数分复算），不同于自然限按七曜既定年数比重。[第4节kālahorā](https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500968.html) l55–73另把一年等分七份并依行星时起限，区别360太阳日与民用岁长。三套年度时间算法并存，不能因相同年总数或名称即合并。

**4. 比鲁尼原件获取路线。** [QDL馆方Or 8349](https://www.qdl.qa/archive/81055/vdc_100022596633.0x000001)实际可读l608–611、643–704、725–738：阿拉伯语抄本159叶（含前后附叶），332图像，最早所有权题记839AH/1436年1–2月，馆方推抄成时间在其时或略早；1934 Wright版附同件黑白影印，不能计为第二物理见证；有IIIF及公版标识。此前/en路径403，去掉/en实际成功，已定位书件及图像目录，但未找到§438–439目标叶/字形，不能解决13bz龙首1/3年异文。[Hogendijk书目](https://www.jphogendijk.nl/biruni.html) l31–79区分阿文Or8349影印与Wright英译所依波斯写本，并列Berlin Petermann67/Landberg63、BNF Arabe2497等独立物件候选；Halle 1031770实际502，archive.org Wright实际超时；俄译1975电子目录可读但未取得目标段。无付费、账号操作或虚假原页。不同语言稿本不宜凭Wright同书标题机械判同一。此轮选择有限核验后回到广度，原字OPEN。

**NEXT及限制。** 请求15FF-R9-hayanaratna-natural-periods-biruni-manuscript-20261129 blob `2ef65fd734bad46aba71d5c182e5912fba6ba961`（24词）与报告、prepare单一QUERY pin原子提交。领取精确HEAD查询，优先利用QDL已定位物件和可达独立图像/文本解决有限目标；并回到唐宋中国星命宫限及早期传播的广度缺口，不无限重试。印度梵英为同一校勘版电子转录，未核古叶；R8正式发布仍受阻；1499/279、59 OPEN五P0、core CLOSED、transmission_impact=NONE（候选入检查点），不终验。


### 13cb. 敦煌P.3779／P.3838九曜行年与九宫行年并存、年龄异文的证据分层（2026-11-29）

基线HEAD `d7f6bff3015303151539d2fd0e35001dbada8dbf`、tree `946e3e676b35e0ad594230b58a1a79b55f28f01f`，同会话复用R1/R2治理文件，六绑定6/6、视图5010字节、五P0复核。精确HEAD [连续性run46181480636](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46181480636) job141091806051成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）；21 Actions初读14 success/7 in_progress，不能称全绿。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13ca查询**：
```json
{"query_id":"15FF-R9-hayanaratna-natural-periods-biruni-manuscript-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"2ef65fd734bad46aba71d5c182e5912fba6ba961","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"1031770":0,"2020023517":0,"Hāyanaratna":0,"Hayanaratna":0,"Hayaratna":0,"Balabhadra":0,"9789004433717":0,"9789004426658":0,"doc1500970":0,"doc1501018":0,"doc1500969":0,"doc1500968":0,"Tājikamuktāvali":0,"Tajikamuktavali":0,"Or 8349":0,"Or.8349":0,"vdc_100022596633":0,"Add. 7697":0,"Petermann 67":0,"Landberg 63":0,"Arabe 2497":0,"Hogendijk":0,"j.ctv2gjwzsx.11":0,"The Jewel of Annual Astrology":0},"hits":[],"truncated":false}
```
24词280文件1499条无字面命中，不证明语义无重；比鲁尼§438–439目标原叶依旧未定位，本轮不重复尝试此前阻塞路径，按广度优先回归中国敦煌行年。旧T1311九曜年龄组、P4071星命见生课、秤星/洞微、竹罗以及《濟度金書》研究复用，不宣称再次发现。

**1. P.3838物理对象与两篇共存。** [Biblissima聚合BnF目录](https://iiif.biblissima.fr/collections/manifest/eeeffb1ad574e9de2be6265a9494babd171252c2) l16–70、84–97，馆藏Pelliot chinois 3838、目录断10世纪、6叶册，首篇《推九曜行年法》首缺尾题存（1r至1v首栏），上栏见八岁与九岁年龄组，各有以9递增的十个数字；中栏两幅图，馆目谨慎推测月神、木星，底栏月/木七言歌；次篇《推九宫行年法》1v第二栏至6v，中心宫序号与外圆年龄数字，第三、四、六、九宫图无说明文字。同一实物包含两个标题与两种图式，这是并存证据，而不是二法完全相同、同源、同一作者或与紫微十二宫直接传承证据。数字替身Gallica btv1b8300225b、BnF cc120485n及IIIF manifest实际点击均403；[数字藏经洞P.3838](https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%403838%40WX.Chs.html)实际打开有编号与藏地，图链所见为经卷内容/无版权信息界面标识，未见原叶。日期栏待更新不与BnF 10世纪馆目合为精确抄写年。该网页明确机器生成解释，仅作导航，不作为原文、年龄数列、宫位配置或历史源流证据；不将机器摘要的奇门/五行推断写入权威结论。

**2. P.3779太阳、罗睺年龄数列与校勘差。** [数字藏经洞P.3779](https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%403779%40WX.Chs.html) l0–38，编号及法国国图藏地可读，年代待更新，机器生成白话明显包含其他语境，排除作为学术转录。未取得原叶图。实读[刘瑞明2007年《敦煌研究》第3期校勘节录](https://m.fx361.com/news/2007/0101/29041231.html) l15–30，太阳组高国藩录第八项60而刘校68，23/32另有转录疑字（页面余文须登录，未读全文）。按太阳组首5、步9推得5、14、23、32、41、50、59、68、77、86、95，11槽全部符合余5；此为编辑后算术候选，不是逐字原卷定本。实读[Liang/Anderl 2026 Religions 17(11)1329](https://www.mdpi.com/2077-1444/17/11/1329) l263–268及注41–42 l414–415，作者录罗睺年龄1、10、19、28、37、48、55、64、10。JS依序推1+9k：第6槽46非48、第9槽73非重复10，82及91末尾缺；与作者注42一致，保留原录及算术纠候。两处原录偏离、两处缺尾不能强行改原叶；去重集合会把重复10隐藏，因此明确用有序槽，而非只看集合。罗睺异名太白、黄幡在注41亦存疑；不可将同名认作金星或把现代罗睺/计都定义倒填。P.3838目录的八、九岁年龄组与既有T1311月8/木9候选一致，若按首岁及9步长至99推得月8–98、木9–99，各11槽；但馆目明确未逐项列出全部原数字，当前只证首岁及等差结构，非22/22原叶核对。P.3779与P.3838不同实物、同算法族候选，并不证明直接抄传。年龄模9的离散年序法与前几轮Valens、印度自然限、波斯Firdār不等价；亦不同于紫微小限十二宫与大限十年。年龄换界、男女差异及九宫宫序需另证。

**3. 训诂与九宫术语隔离。** [复旦古文字研究中心张小艳《敦煌数术文献字词辑考》](https://www.fdgwz.org.cn/Web/Show/11302) l122–140对P3779赤虚宫与P3838第一宫类似文句，提出窺徒/規徒当读窺圖/規圖；P3779消灾答福的答疑为益俗讹，而刘瑞明节录作达福。两位校勘者有异读，不把现代释读自动写为原字。复旦文亦指出P4071遁滞、闷遁宜读钝，区别术语训诂与计算参数。类似占辞与近义词支持进一步比较赤虚宫/第一宫候选，但不足以确定九宫全部映射、九曜和九宫同一、十二人事宫源头。并行[Verellen 2017论文公开转录](https://www.academia.edu/108285329/Green_Memorials_Daoist_Ritual_Prayers_in_the_Tang_Five_Dynasties_Transition) l175–177、[Kotyk 2017论文](https://www11.ihp.sinica.edu.tw/storage/w2_file/2754DfNUyFU.pdf)检索节录及[2005赵贞书目线索](https://nagoya.repo.nii.ac.jp/record/31104/files/k13377_thesis.pdf)检索节录均把九曜法置于中外星学与仪式语境；本轮未打开两PDF正文/原页、不将检索片段当完整文章，未读赵贞原文。Kotyk提出粟特语音译线索为待核来源，不据之断定每个术语的唯一路径。灾厄内容仅为历史信仰，不作医疗或预测事实。

**NEXT及限制。** 新请求15FF-R9-dunhuang-p3779-p3838-nine-luminaries-palaces-20261129 blob `fdd2e76704f20d08c18dd7ea52ed5620a6c741a2`（24词）与检查点及prepare单一QUERY pin原子提交。领取全库查重后优先寻找P3838图像合法可达替身和P3779目标字（已有Gallica/目录失败不盲重试），核P3779与T1311、882历日九曜男女表的年序差异；若不可达则回归唐宋宫宿/行年机制的广度覆盖。此轮未取得两写卷目标原叶、比鲁尼数字仍待证、R8大型台账正式发布障碍未解除。不正式准入来源或修改图谱，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13cc. 敦煌历日男女生年九宫与行年、三元历元变体的独立控制（2026-11-29）

基线HEAD `9837e4f35e6e66d52f4dde15f8a6e060d2f7f807`、tree `a6b95ed108e2c71ca49e80d6940891faf72bcbd3`；同会话复用R1/R2，六绑定6/6、视图5010字节、全部五P0复核。21 Actions初读12 success/9 in_progress，后实际领取精确HEAD [连续性run46181684320](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46181684320) job141092438689成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13cb查询**：
```json
{"query_id":"15FF-R9-dunhuang-p3779-p3838-nine-luminaries-palaces-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"fdd2e76704f20d08c18dd7ea52ed5620a6c741a2","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":2,"per_term_matching_files":{"11302":2,"P.3779":0,"P3779":0,"P.3838":0,"P3838":0,"Pel@3779":0,"Pel@3838":0,"Pelliot chinois 3779":0,"Pelliot chinois 3838":0,"btv1b8300225b":0,"cc120485n":0,"eeeffb1ad574e9de2be6265a9494babd171252c2":0,"推九曜行年容厄法":0,"推九曜行年災厄法":0,"推九曜行年灾厄法":0,"推九宮行年法":0,"推九宫行年法":0,"趙貞":0,"赵贞":0,"劉瑞明":0,"刘瑞明":0,"張小豔":0,"张小艳":0,"2077-1444/17/11/1329":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["11302"]},{"path":"docs/research/TIANWEN-12ZP-GORYEOSA-ROYAL-ANNALS-SOURCE-SHARD-R1.json","blob_sha":"1ef5acd5d2917b5617d4f3eb0b1b643a6522a25e","terms":["11302"]}],"truncated":false}
```
两命中文件实际解析且blob匹配；根647条命中EXT-NLC-READ-DATA892-TONGHU-FID411999008600 / EXT-NLC-READ-DATA892-ZHUNZHAI-FID411999008601的bid113028/113029，12ZP分片4条中命中EXT-TIANWEN-12ZP-NIKH-SEONGJONG-1482-02-13-1448-DRAFT-NOT-1451-FINAL的kia_11302013_006，均非复旦文章11302。其余词零字面命中不等于语义无重，不正式准入。旧13bu、13cb及T1311资料复用。

**1. 九曜年龄表与干支行年、男女生年九宫分离。** [Kotyk 2017论文公开替身](https://www.academia.edu/37502869/The_Sinicization_of_Indo_Iranian_Astrology_in_Medieval_China) l112–115、187复核九曜年龄表为1罗睺、2土、3水、4金、5日、6火、7计都、8月、9木，及882民历男女九曜图标题，未提供882完整男女表，不能宣布882男女方向/星序全部相同。[Verellen 2017论文公开替身](https://www.academia.edu/108285329/Green_Memorials_Daoist_Ritual_Prayers_in_the_Tang_Five_Dynasties_Transition) l172–177明确并述男丙寅顺/女壬申逆的干支行年与九曜九年周期；前者以六十干支进退，不能把此方向直接移植九曜表。论文关于一行作者身份属于学术叙述，保持此前T1311内纪年与署名分离。年龄边界尚无直接证据。新找到[识典PC3838](https://www.shidianguji.com/zh/book/PC3838/chapter/1m1zu6q05tgz7) l12–74仅一章电子转录且大量疑字/缺字，主要可见一、五、六、七、八宫段，未读出完整九曜年龄组或九宫图。识典页面题唐佚名不能替换BnF物件10世纪馆目。未实际取得目标原叶，不能把劣质转录作原字定本。

**2. 敦煌历日纪年表与男女生年九宫的三锚复算。** 实读汪小虎2016《自然科学史研究》35(2):150–166[公开文章替身](https://www.academia.edu/143476002/%E4%B8%AD%E5%9B%BD%E5%8F%A4%E4%BB%A3%E5%8E%86%E4%B9%A6%E4%B9%8B%E7%BA%AA%E5%B9%B4%E8%A1%A8%E5%88%9D%E6%8E%A2) l1–2，作者据S.2404（924）男女5/7、S.1473+S.11427B（982）男女7/5、P.3403（986）男女3/9。《识典》[S02404](https://www.shidianguji.com/zh/book/S02404/chapter/1m48mhmurnf9l) l5独立电子受读同为5/7，并分列年/月/日起5/4/2；仅转录与学术引用两路，不计两个物理见证。982、986尚未核原叶或独立完整转录。按假设男每年减一、女每年加一，定义wrap9(x)=((x−1)mod9+9)mod9+1，实际JS对三锚重放：

|年份|收到男/女|以924为锚推男/女|以982为锚推男/女|
|---|---|---|---|
|924|5/7|5/7|2/1|
|982|7/5|1/2|7/5|
|986|3/9|6/6|3/9|

三组收到男女数和均同余3（12 mod9），支持相对配合约束；982→986四年位移2/2吻合，924→982的58年位移预测1/2而非7/5，924→986的62年位移预测6/6而非3/9。同一固定绝对锚的简单循环不能兼容三锚；不据此裁定古人错误，可能有历元、规则、抄读或其他解释。严禁凭后出三元法静默修订924。该表是出生年所属宫，不等同于按年龄的九宫行年或九曜行年，更不是紫微十二人事宫。文中877 S.P.6纪年表回推784–877共94年，附干支纳音；978 S.612纪年表列60年、闰月、纳音、年龄、相属等。94/60为资料覆盖跨度，不等同于术数周期。此为现代论文对物件的整理，不是本轮目验表图。 [BnF华澜介绍](https://heritage.bnf.fr/france-chine/zh-hans/dunhuangliri) l9–19独立馆方公开文章确认877印本、P.3403九方色与S.612生肖图等物件身份与本地编历差异；不单独确认上述男女数字。882原片及P3838图像仍未取得，不反复请求旧阻塞URL。

**3. 清代受读明确有三元起点改正，说明历元差异是可检验问题而非臆测。** [《御定星历考原》男女九宫](https://www.shidianguji.com/book/SK1618/chapter/1jurstrbmiv5e)检索受读旧三元男7/1/4，女5/2/8，并指出男起点与三元九星名义不合；[《钦定协纪辨方书》男女九宫](https://www.shidianguji.com/book/SK1619/chapter/1l9lm1lgei3hf) l8–28实读男1/4/7、女5/2/8，男逆女顺，记康熙五十六年奉旨改正（1717）。两书后出编纂受读明确存在起算元次的争议及改正叙述；不能据此直接解释924差异或认为清代改法即敦煌原法，也未核1717原诏及表图。需区分数值三元锚、元名、五宫寄宫等规则，以及九方色年/月/日盘。保留清代旧表/改正表及唐宋地方历日为各自版本候选。

**NEXT及限制。** 请求15FF-R9-dunhuang-calendar-nine-palace-epoch-candidates-20261129 blob `01eb40f09c30fbd4aeef0edd5364f2250a3b9248`（24词）与检查点、prepare单一QUERY pin原子提交。领取全库查重，寻找982/986独立原文或可达原页、三元九宫行年S.5553的具体输入与起宫；若不可达转回中国命宫、运限及传播整体框架，不无限重试。未取得P3779/P3838目标原叶、882男女九曜图完整表、982/986原叶、比鲁尼数字原页；R8正式发布仍受阻。无新正式准入、图谱改写、排盘算法变更，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13cd. 敦煌S.5553与日本1712年《百忌暦》九宫名称平行、吕才署名异议（2026-11-29）

基线HEAD `a39607cd336a2b043c0f1ea7860bc0d9add81e23`、tree `9c33eaa92157fc95573ea813972c9da99f5ce9ea`；同会话复用R1/R2政策，六绑定6/6，视图5010字节、全部五P0复核。21 Actions 20 success/1 in_progress；精确HEAD [连续性run46181877504](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46181877504) job141093048510成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13cc查询**：
```json
{"query_id":"15FF-R9-dunhuang-calendar-nine-palace-epoch-candidates-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"01eb40f09c30fbd4aeef0edd5364f2250a3b9248","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"143476002":0,"S.2404":0,"S02404":0,"S.1473":0,"S.11427B":0,"P.3403":0,"P3403":0,"S.612":0,"Or.8210/P.6":0,"Or.8210/S.612":0,"PC3838":0,"1m1zu6q05tgz7":0,"1m48mhmurnf9l":0,"汪小虎":1,"中国古代历书之纪年表初探":0,"今年生男起五宫":0,"今年生男起七宫":0,"今年生男起三宫":0,"六十相屬宮宿法":0,"六十相属宫宿法":0,"男女九宮":0,"男女九宫":0,"1jurstrbmiv5e":0,"1l9lm1lgei3hf":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["汪小虎"]}],"truncated":false}
```
唯一命中根实际解析647条、blob匹配，EXT-WANG-XIAOHU-2014-ZHUNZHAI-YUAN-COMPOSITION-STUDY为同作者2014漏刻论文，不是2016历日纪年表论文。其余词零字面命中不等于语义无重；根中另有限筛查百忌暦/历/S.5553等无命中，不冒称全库新查询已执行。

**1. S.5553 物件、图像路径与合抄证据。** [IDP馆方Or.8210/S.5553](https://idp.bl.uk/collection/F2F591253299423FBC52611D5C8CE676/) l26–76为线装册页、纸本墨书、14.8×10厘米、莫高窟、英国图书馆藏；年代栏仅400–1000，不能写成确切唐代或10世纪定年。[馆方IIIF manifest](https://data.idp.bl.uk/iiif/3/manifest/F2F591253299423FBC52611D5C8CE676) 实际完整呈现五Canvas，0–2组ff.2V–4、3–4组ff.1–2R；三目标组图片body分别5D0FA9043A464FAF80185A5455D14B8F.jpg（945×768）、9C483C2F5E2A4F68B6DB850F65AB6B36.jpg（947×768）、57B6D6EF38FA4823953D469282C92635.jpg（501×768）。三张直接URL实际请求均不可访问，未目验原叶。不能将Canvas数量当物理叶数或依据排序推定正文页的精确对应。另实读[根特大学公开四川大学博士论文PDF](https://backoffice.biblio.ugent.be/download/8637032/8637033) l4202–4222，截图index191=印页182（index182为印页173，已纠正），确认研究者记S.5553前二页佛教咒语、后三页三元九宫行年，转引陈于柱2012 p116讨论九曜与九宫/九天宫合抄。截图为现代论文而非写本。论文关于合抄目的为解释性假说，不将佛教禳灾与九宫计算直接等同。[陈于柱学位论文目录](https://www.xueweilunwen.com/doc/1525718) 定位59–73研究与178–182录文，未取得完整对应页，不虚构其起宫公式或年龄表；P.2482v男女生宫法182–184为后续候选。前轮924/982/986三锚差异未解释。

**2. 日本《百忌暦》书件与具体术语匹配。** [日本宫内厅书陵部一手目录](https://shoryobu.kunaicho.go.jp/Toshoryo/Detail/1000307650000) l17–40明确函架土106、正德二年土御门泰福写、土御门本1点、照片册1638，未提供在线图像，出版/影像利用须申请。国文研DOI 10.20730/100231680跳转至国书数据库但只返回输入框，未见原页。不申请付费/注册，不将目录或照片册当独立见证。[黄正建《日本保存的唐代占卜典籍》公开转文](https://www.sohu.com/a/735840267_562249) l19–35记《百忌历》卷首题新雕阴阳广济百忌历、九宫鬼煞运命方所一至九依次吉/宜/生/煞/鬼/害/伤/难/厄，与S.5553宜忌匹配；并列S.2729V四神婚嫁与P.3479乌占距离阈值两项文本相似，构成非单一九宫术语偶合的候选线索。此三项均为同一研究者二手比较，未逐叶独立校对，不能称9/9直接原文验证。该文先说国会图书馆、后说明图书寮，保留机构措辞差异，以宫内厅当前官方目录为特定物件定位；作者将题跋正德二年壬戌与年表壬辰矛盾明列注4，1712官方目录断年不等于已核题跋干支字。不可把1712物件当唐代实物；黄氏推唐底本及敦煌残文属于《百忌历》的判断属待证谱系。没有由S.5553完整起宫机制推导日本书的资格，九宫名称亦不是十二人事宫。

**3. 作品归属的竞争证据。** [《新唐书·艺文志》电子受读](https://keyalg.com/china-lishi/ls/xts/909.htm) 搜索节录为吕才名下广济阴阳百忌历一卷；[《容斋续笔》卷四识典](https://www.shidianguji.com/book/HY1565/chapter/1knzewc2gwiz3) 检索受读称吕才该书世多用之；宋史二卷目前由黄氏转引，非本轮宋史原叶。清代[《古今图书集成》经籍典460](https://zh.wikisource.org/zh-hans/钦定古今图书集成/理学汇编/经籍典/第460卷) 搜索节录转陈振孙质疑：吕才既曾批评世俗拘滞，何以又作此历。该条题二卷，不能把疑问当作证实伪书或从书名同一推卷本同一。此为后出转录的宋人异议，后续核《直斋书录解题》独立版及《通志》《崇文总目》卷数。作品身份、规则文字传承、特定实物、后人署名须分层。

**NEXT及限制。** 请求15FF-R9-s5553-hyakki-reki-nine-palace-japan-transmission-20261129 blob `46a95ea68c7f706a187b62a64ce2fb83caf3a7e0`（24词）与检查点和prepare单一QUERY pin原子提交；下轮领取精确HEAD查询，优先查陈于柱对应59–73/178–182页、P.2482v物件与《直斋书录解题》收到文本；不重复请求已经失败的三个图片URL，若无免费可达原页转唐宋命宫/运限广度。此次无S.5553原叶、无1712日本抄本原页、无完整起宫公式、无924差异裁决；R8正式大台账发布仍受阻。无正式新来源准入、图谱改写或排盘变更，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13ce. P.2482v目录边界、吕才归属的宋清异议及三元起宫候选复算（2026-11-29）

基线HEAD `29a2aeb59597f35842128465dbcaa52a3a65f1da`、tree `77318809428e130423dbf769baca00792422c3fe`。同会话复用R1/R2，六绑定6/6、视图5010字节、五P0全部复核。21 Actions初读15 success/6 in_progress；后实际领取精确HEAD [连续性run46182221165](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46182221165) job141094112433成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13cd查询**：
```json
{"query_id":"15FF-R9-s5553-hyakki-reki-nine-palace-japan-transmission-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"46a95ea68c7f706a187b62a64ce2fb83caf3a7e0","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"1525718":1,"8637032":0,"100231680":0,"S.5553":0,"S5553":0,"Or.8210/S.5553":0,"F2F591253299423FBC52611D5C8CE676":0,"三元九宮行年":0,"三元九宫行年":0,"百忌暦":0,"百忌曆":0,"百忌历":0,"百忌歷":0,"土御門泰福":0,"1000307650000":0,"10.20730/100231680":0,"新雕陰陽廣濟百忌曆":0,"新雕阴阳广济百忌历":0,"推九宮鬼煞":0,"推九宫鬼煞":0,"陳于柱":0,"陈于柱":1,"黃正建":0,"黄正建":0},"hits":[{"path":"docs/research/TIANWEN-15CT-DUNHUANG-P3602-LUMING-SOURCE-SHARD-R1.json","blob_sha":"d32783dfe2a0d5b5c25145edc7cd27d2d0a2bbf4","terms":["陈于柱","1525718"]}],"truncated":false}
```
唯一命中分片15CT，blob实核d32783dfe2a0d5b5c25145edc7cd27d2d0a2bbf4、四条实际解析，EXT-TIANWEN-15CT-CHEN-2008-YOUNIAN及EXT-TIANWEN-15CT-CHEN-DUNHUANG-THESIS-TOC已登记同作者论文和学位论文目录；复用目录，不把新增目标页称为新独立来源，也不称已读论文全文。其余词零命中仅字面。

**1. P.2482v身份及目标页边界。** [数字藏经洞P.2482](https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%402482%40WX.Chs.html) l0–37实见编号与BnF藏地，页面年代待更新，正文标题为正面墓志及邈真赞，不是目标背面生宫法；排除l37以下机器生成文字作为古籍证据。[关长龙《敦煌本数术文献辑校》公开目录](https://www.dedao.cn/ebook/detail?id=ekM2z5Kexap9AKyJEz8DOYn6GNrV20KAay3dgbRXq1Qvlj7P5ZmoMkLB47y6ONAv)定位P2482Ve为九宫命类，与已登记陈于柱论文182–184页目录互证定位，未读取付费正文、未核背面目标原字。关氏分类还并列年命、支命、禽命、九宫命、星命等，不把现代编辑分类误作写本原篇名。[IDP P.2970目录](https://idp.bl.uk/references/PelliotChinois_II/?page=21)引用P.2482 recto1阴善雄墓志所记卒年937，仅是正面文书的事件年，不据此断定背面抄写年或两面同一手。[CiNii BN14427326](https://ci.nii.ac.jp/ncid/BN14427326)搜索目录另列P.2482正背活字本，未取得内容；仍留可达影印或排印候选，不冒称物理原卷。本轮没有可复算P2482Ve生宫公式，避免回填清代法。

**2. 吕才书目署名争议的直接受读。** 实读[《直斋书录解题》四库传文卷12](https://zh.wikisource.org/zh-hans/直齋書錄解題_(四庫全書本)/卷12) l386–387，题《广济阴阳百忌历》二卷，陈振孙据吕才本人批评拘滞之论，判断假托及后加。区别宋人判断与四库夹注，未核宋刻原叶；[《新唐书》艺文志电子受读](https://keyalg.com/china-lishi/ls/xts/909.htm)一卷著录，卷数不一致不能直接证为同版增卷。13cd的黄氏日本《百忌历》与S.5553文字平行依然为候选；宋人怀疑署名不等于否定所有条文古老、否定实际传播或证明具体伪托时间。该卷l406–435也将五星书与三命书分别或合称著录，复用先前书目考据，不重新累计见证。

**3. 清代辨论揭示术法移植的历史解释，与算术验证分开。** 实读[《协纪辨方书》卷36四库受读](https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/全覽2) 检索所见男女合婚大利月条，及[识典目标条目](https://www.shidianguji.com/book/SK1619/chapter/1l9lm21xfewpb)搜索节录，编者将三元年九星入中宫、男女生年命宫及地理游年变卦合婚视为不同层的推衍，并质疑吕才署名、称合婚大利月有关法已奏准删除；属清代作者观点与政策记载，不当作唐宋真实发明过程，不评价实际婚配或占验。卷35[男女九宫](https://www.shidianguji.com/book/SK1619/chapter/1l9lm1lgei3hf) l8–28确认男新1/4/7逆，旧7/1/4逆，女5/2/8顺；1717改正说复用13cc。以现代[研究整理](https://lhttjdr.github.io/calendar/docs/folk/jiaqu) l436–444列1864甲子上元作比较锚，不作唐宋年代适用证据。JS对924、982、986重新计算，w(x)=((x−1)mod9+9)mod9+1；新男w(1−(y−1864))，旧男w(7−(y−1864))，女w(5+(y−1864))：

|历日年|13cc收到男/女|清代改正候选回推|清代旧男候选回推|
|---|---|---|---|
|924|5/7|5/1|2/1|
|982|7/5|1/5|7/5|
|986|3/9|6/9|3/9|

旧男+女锚对于982、986为4/4数字吻合；改正男在924为单项吻合，女仍不合，两套均不能解释全部三锚。仅为后出规则的机械回推对照，不证明敦煌采用清代三元体系、清代旧法源自某一敦煌底本或924为错字。前轮三锚差异保留；输入年界、元次、男女寄宫等需独立古文。现代网页另论翻卦配对，未核其明清通书原页，不据此编写正式规则或声称六十四对全部已证。

**NEXT及限制。** 请求15FF-R9-p2482-birth-palace-lucai-authorship-qing-epoch-20261129 blob `092e777e5616eae2cff3ce10e4d6cd712ef12e39`（24词）与检查点和prepare单一QUERY pin原子提交。领取查重，P2482Ve/982/986及S5553原叶继续待证；避免反复低收益目录检索，下一工作单元转唐宋命理书中可公开核读的干支行年、游年八卦、命宫起法与后世子平/紫微之机制区别，优先复用15CT陈于柱研究及既登记古籍；不宣称已确定谱系。R8正式大台账仍受阻，无新正式来源准入或图谱/排盘变更，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13cf. 《五行大義》八卦遊年、六甲年立與六旬候病起點的區分（2026-11-29）

基线HEAD `fe581607627ebbace7acc9cedbf69dc39d51ef77`、tree `94933fde4425d0f1c99c3687122713a53bf5db9c`。同会话复用R1/R2政策，六绑定6/6、恢复视图5010字节、五P0全部复核。21 Actions初读20 success/1 in_progress；[连续性run46182396438](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46182396438) job141094659604成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13ce全库查询**：
```json
{"query_id":"15FF-R9-p2482-birth-palace-lucai-authorship-qing-epoch-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"092e777e5616eae2cff3ce10e4d6cd712ef12e39","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":7,"per_term_matching_files":{"909205":0,"P.2482":0,"P2482":0,"P2482Ve":0,"Pelliot chinois 2482":0,"Pel@2482":0,"推男女生宮法":0,"推男女生宫法":0,"關長龍":0,"关长龙":1,"敦煌本數術文獻輯校":0,"敦煌本数术文献辑校":1,"BN14427326":0,"廣濟陰陽百忌曆":0,"广济阴阳百忌历":0,"呂才":2,"吕才":0,"陳振孫":0,"陈振孙":0,"直齋書錄解題":3,"直斋书录解题":1,"1l9lm21xfewpb":0,"男女合婚大利月":0,"7460622642119589929":0},"hits":[{"path":"docs/research/TIANWEN-13ZM-WUXING-JINGJI-SOURCE-SHARD-R1.json","blob_sha":"19733047cc76707ec1c62fc2022006ac46ce73d1","terms":["直齋書錄解題"]},{"path":"docs/research/TIANWEN-13ZO-LUOLUZI-SOURCE-SHARD-R1.json","blob_sha":"d1b4e09b8d74517633b8517ba06bb4129aacb26f","terms":["直齋書錄解題"]},{"path":"docs/research/TIANWEN-13ZX-SONG-YUAN-NATAL-METHODS-SOURCE-SHARD-R1.json","blob_sha":"dbbe350718fd8e704eb82c5f82781407a353e280","terms":["直斋书录解题"]},{"path":"docs/research/TIANWEN-14T-CHUOGENG-YUANHAI-SOURCE-SHARD-R1.json","blob_sha":"dd4bee57d7f5ef54f881d4e718aca6c30863bfaf","terms":["直齋書錄解題"]},{"path":"docs/research/TIANWEN-15CR-TANG-LUCAI-SONG-SHENKUO-SOURCE-SHARD-R1.json","blob_sha":"0ae169587dc52776f0254c3309e698e1f1e62596","terms":["呂才"]},{"path":"docs/research/TIANWEN-15CS-TANG-YINYANGSHU-JAPAN-SOURCE-SHARD-R1.json","blob_sha":"5f60f1fcdbcf86fe80b70fdc2b92e98eac5c37cc","terms":["呂才"]},{"path":"docs/research/TIANWEN-15CT-DUNHUANG-P3602-LUMING-SOURCE-SHARD-R1.json","blob_sha":"d32783dfe2a0d5b5c25145edc7cd27d2d0a2bbf4","terms":["关长龙","敦煌本数术文献辑校"]}],"truncated":false}
```
七命中分片均实际解析、blob核对；13ZM、13ZO、13ZX为《直斋书录解题》五行精纪、珞琭子、百中经条，14T为同卷后出印页，15CR为吕才旧新唐书传，15CS为李錚2020学位论文，15CT为关长龙禄命类目录。复用这些已登记对象，不把同一作品的新目标段或同目录另作新物件，未核P2482v原字。此次避免重复低收益P2482v访问，转有可读证据的游年规则。

**1. 三名两别与女性算法转录异文。** 实读[京都大学人文科学研究所《五行大義》卷五转录](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_05_g.html) l79–83，区分八卦游年与六甲行年（年立），通常六甲法男丙寅左行、女壬申右转；计算口诀男实年加二、女加一。实读[识典摘句](https://www.shidianguji.com/zh/mid-page/7671030435409150003) l8–13女性加六，不能无条件接受或推定六为古字。复用先前已检索的近现代排印物件[NLC511-023031404016947-25263《五行大義》二](https://commons.wikimedia.org/wiki/File:NLC511-023031404016947-25263_五行大義_二.pdf)，实际[PDF](https://upload.wikimedia.org/wikipedia/commons/9/9a/NLC511-023031404016947-25263_%E4%BA%94%E8%A1%8C%E5%A4%A7%E7%BE%A9_%E4%BA%8C.pdf)截图index46（印页108）直接见女以實年加一算、男加二算；index47（109）续文可读；index55（117）及48（110）为定位控制，不是目标字页。商務印書館排印页为后出物件，非隋代手稿；图像确认这一物件的“一”，不因多个电子转录同作一便视作独立古本多数票。[CADAL01025957转录](https://www.shidianguji.com/zh/book/CADAL01025957/chapter/1l3dfsii1g3s4) l114–120亦加一；该转录作“可通常用”，京都转录与NLC印页108则明确“非通常用”，语义相反，另列待核底本异文。CTEXT304056实际403，未读其全文；不声称已经完成古本校勘。若在完全相同的计数坐标下将加一替成加六，必相差5个计数槽；但原文实年定义、甲子旬始的算筹基准、左右计数含首规则仍需明确，不擅自把口诀形式化成项目小运规则。历史医疗与禳灾叙述不是实际诊疗依据。

**2. 六旬条件起点的机械复算。** 同段引《孔子元辰經》，该引文明确为候病法，非通常用（上述异文另保留），不是作者署名孔子即可断为先秦的作品。JS生成60甲子数组，六旬首位索引0/10/20/30/40/50，男起=旬首+2、女起=旬首+8（零基索引）；各年龄若按前述男顺女逆作为比较候选，十岁=起点±9：

|旬首|男起|女起|男十岁候选|女十岁候选|
|---|---|---|---|---|
|甲子|丙寅|壬申|乙亥|癸亥|
|甲戌|丙子|壬午|乙酉|癸酉|
|甲申|丙戌|壬辰|乙未|癸未|
|甲午|丙申|壬寅|乙巳|癸巳|
|甲辰|丙午|壬子|乙卯|癸卯|
|甲寅|丙辰|壬戌|乙丑|癸丑|

十二个起点12/12符合受读，后续十岁仅为条件化算术候选，不冒称十二个原书命例。固定丙寅/壬申仅与甲子旬两起点相符，其他五旬各不同。文中“若甲子旬”具体输入字段仍需医占语境的独立证据，不强认是出生年柱旬；亦不擅自替换现行BAZI小运候选。作为比较，[《五行精纪》论小运电子受读](https://asklingxi.com/books/wuxing-jingji/33-dayun/02-xiaoyun)与[《星学大成》卷三四库受读](https://zh.wikisource.org/zh-hans/星學大成_(四庫全書本)/卷03)检索见固定男一岁丙寅、女一岁壬申顺逆法；仅用于既有书目对照，未核本次目标古刻。不要将六旬条件法、固定起点法、时柱小运、紫微小限合并。

**3. 八卦游年不是简单八年循环。** 京都转录及NLC p108明列男子一岁离、二坤、三兑、四乾、五坎、六艮、七震，八岁巽不受而转离、九坤、十兑；遇个位一若至坤则退离；女子起坎逆向，艮不受八、乾不受一均归坎。保留原文明确起点与跳转，不由十个年龄项推广完整120岁规则。实际读取已登记陈于柱2008年论文[第一页](https://doc.xuehai.net/be5a00d03a638eb80bc6829b5.html) l47–124与[第二页](https://doc.xuehai.net/be5a00d03a638eb80bc6829b5-2.html) l47–96，研究者说明八卦游年非简单等差，诸敦煌写本基本沿用五行大义所述机制但有脱讹；P.2830等原卷无明确年代题记，五代抄写期为研究推断，并非馆方明确抄写年。P.2830离组转录含81、107及次序疑点，未见原卷，不修字。该文另论多种爻变分类与交往出行等用途，此轮仅核前两页，不声称全文已读。[数字藏经洞P.2830](https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%402830%40WX.Chs.html)仅检索摘要，机器解释排除作为古文原字依据；未取得敦煌目标图像。隋代作品传文、近代排印物件、五代候选写本与现代研究必须分层，不用同一“游年”术语证明直接传承。

**NEXT及限制。** 请求15FF-R9-wuxing-dayi-younian-six-xun-age-variant-20261129 blob `f599c2a1f1e3eb205c99c9bc8ad6195b377f5d6d`（24词）与检查点、prepare单一QUERY pin原子提交。下一轮领取精确HEAD查重，复用此前五行大义纳音研究相关物件；优先核P.2830/P.3066可达原叶或独立校勘、年龄跳宫及六甲年立的具体例证，再对照唐宋禄命与子平小运/紫微小限，继续广度框架。不无限重试P2482v、S5553等阻塞物件；女性加一/六及可/非通常用的底本异文未最终裁定。R8大台账正式发布仍受阻，不新增正式来源准入或图谱改写，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13cg. 隋代六旬年立候病起点与宋明小运：具体同构、争议及年龄复算（2026-11-29）

基线HEAD `fd565138ef7e8ca730c089d0e54c873964ffc960`、tree `e38dd8763caaaed3ef00fb5a80fd65d399c3fef5`；同会话复用R1/R2政策，六绑定6/6、恢复视图5010字节、五P0全部复核。21 Actions初读20 success/1 in_progress；精确HEAD [连续性run46182654708](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46182654708) job141095475932成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13cf全库查询**：
```json
{"query_id":"15FF-R9-wuxing-dayi-younian-six-xun-age-variant-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"f599c2a1f1e3eb205c99c9bc8ad6195b377f5d6d","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":7,"per_term_matching_files":{"25263":0,"五行大義":6,"五行大义":0,"NLC511-023031404016947-25263":0,"gogyo_gogyo_05_g":1,"7671030435409150003":0,"CADAL01025957":0,"1l3dfsii1g3s4":0,"CZBZZ173":0,"7471275350006169615":0,"女以實年加一算":0,"女以實年加六算":0,"孔子元辰經":0,"孔子元辰经":0,"人遊年年立":0,"人游年年立":0,"P.2830":0,"P2830":0,"P.3066":0,"P3066":0,"S.6164":0,"S6164":0,"推人遊年八卦圖":0,"推人游年八卦图":1},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["五行大義"]},{"path":"docs/research/TIANWEN-15CT-DUNHUANG-P3602-LUMING-SOURCE-SHARD-R1.json","blob_sha":"d32783dfe2a0d5b5c25145edc7cd27d2d0a2bbf4","terms":["推人游年八卦图"]},{"path":"docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json","blob_sha":"06ad0517fc9be40c786cd36ace7d4c14e1add404","terms":["五行大義","gogyo_gogyo_05_g"]},{"path":"docs/research/TIANWEN-15CV-JAPAN-WUXING-DAYI-SOURCE-SHARD-R1.json","blob_sha":"b3b3caae930255fc63d814b1469a41a1198f8a89","terms":["五行大義"]},{"path":"docs/research/TIANWEN-15FF-R-UPSTREAM-ASTRAL-SOURCE-SHARD-R1.json","blob_sha":"83308161f783b939d5d7e1192f9b98fd69bde1ad","terms":["五行大義"]},{"path":"docs/research/TIANWEN-15FF-R6-UPSTREAM-VERSION-AND-NAVAGRAHA-SOURCE-SHARD-R1.json","blob_sha":"50ebb9bac1d83c6fb8b10d8ae27670e81d6c58d3","terms":["五行大義"]},{"path":"docs/research/TIANWEN-15FF-R7-NAKAMURA-EDITION-STUDIES-SOURCE-SHARD-R1.json","blob_sha":"63e1d615b7cce13527079968ef3e4a55b390b4fb","terms":["五行大義"]}],"truncated":false}
```
七命中文件均实际解析及blob核对：根647条仅《五行大义》卷二干合，15CT陈于柱2008游年，15CU京都大学卷五/Wikisource卷五/1699刻本/1804本/盛氏诸目录与1989–90影印，15CV日本见在书目及文化财01330/和歌山1201/1932影印目录，15FF-R卷四七政，15FF-R6文化财01763及NDL第二册，15FF-R7中村1958/1960论文；全部复用既登记身份。未新增物件准入。P2830等零字面命中不等于语义无重；NLC25263目标页属于13cf后出图像候选。P2830/P3066本轮未取得原叶；复用已登记[陈于柱2008第一页](https://doc.xuehai.net/be5a00d03a638eb80bc6829b5.html) l76–124对两件定位、五代推断及无确切年代题记的说明，未把前轮同段重报为新证据。依广度优先转宋明小运。

**1. 六旬规则的具体跨时代匹配与明代反对。** [识典《三命通会》卷二〈论小运〉](https://www.shidianguji.com/zh/book/NGJ89241199902970167139/chapter/1lvoreq7zrx9y) l350–357实际受读，并对照[四库本Wikisource卷02](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷02)及其[公开镜像目标段](https://wk.100ke.info/zh-hant/三命通會_(四庫全書本)/卷02)检索全文。两路电子受读明言某家将甲子旬以通常法起、另列甲申丙戌/壬辰、甲午丙申/壬寅、甲辰丙午/壬子、甲寅丙辰/壬戌，随后判其不合原立年运之义。以13cf《五行大义》六旬规则为比较：四组明确写出的非甲子旬8个起点8/8相符；甲子旬依上法2/2相符；**甲戌旬未见于本次两路收到的目标段**，不能冒称6/6全文直接吻合。可能漏文或版次差，待古叶，不补抄丙子/壬午。万氏拒绝此规则同时仍记载它，是历史争议证据，而非其本人采用；早期候病与明代小运语境不同，现阶段仅为具体技术连续候选，尚无中间传本链、作者直接引用或同一输入字段的完整证据。

同段开头两路受读均作女起丙申，后文明确女起壬申，并以壬申说明生成数；这是一处段内不同读数（不是两独立古本异文）。保留丙申/壬申并标记前后矛盾，不能凭直觉判为作者错字。[NLC416-13jh000156-94145 PDF](https://upload.wikimedia.org/wikipedia/commons/2/23/NLC416-13jh000156-94145_%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83.pdf)实际可获取搜索索引，但find目标句未定位，截图index0试验失败400（18622972字节超限），无原叶目验、无古本读数裁决。电子文本非独立物理见证。

**2. 宋代作品层小运的明确年龄例与固定循环。** 实读[《五行精纪》卷33〈论小运〉](https://zh.wikisource.org/zh-hant/五行精紀) l8246、8254–8264，及[另一电子转录](https://www.deeporacle.ai/dianji/wuxing-jingji/86-lun-xiao-yun) l9–11。所引阎东叟书、烛神经、三命提要叙固定男1丙寅顺、女1壬申逆，逐太岁交、61岁复始。所引鬼谷遗文另述年遁月建及甲子年实例，不以仅一个例子决定其余年干，更不等同于六旬候病。此处逐太岁交为文本边界提示，不自行判定立春/正月初一/出生周年。实际JS生成60干支，零基w(i)=cycle[((i mod60)+60)mod60]，男w(2+a−1)、女w(8−a+1)，测试：

|年龄|男固定|女固定|原书控制|
|---|---|---|---|
|1|丙寅|壬申|2/2|
|21|丙戌|壬子|男天罗例1/1|
|22|丁亥|辛亥|男天罗例1/1|
|28|癸巳|乙巳|女地网例1/1|
|29|甲午|甲辰|女地网例1/1|
|60|乙丑|癸酉|算术候选|
|61|丙寅|壬申|2/2|

4/4具年龄实例及起点/回环4/4符合；不是实际预测验证。[识典海虞瞿氏藏本卷33](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjarao38z7) l6–49、291–301实际转录止于大运段未见目标小运章；另一同卷识典条[异ID](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvywdenv9cy)仅检索大运，不据未见章断言古本缺卷或今本伪补。CNTS-00047981911_6及_4四库影印仅搜索定位卷33卷题，未读取PDF正文或目标图页；后续可核卷次和底本，宋代作品层与后出受读层必须分开。古人所述天罗地网吉凶不作事实或效果验证。

**3. 时柱起运与固定起点是同一汇编中的不同候选。** 万氏同章末另引醉醒子说，以生时干支为锚、方向按年，原例阳命阳年甲子时初运乙丑、2岁丙寅。JS计算w(0+a)：1/2/61岁乙丑/丙寅/乙丑，前两项2/2吻合；逆行候选w(0−a)为癸亥/壬戌/癸亥，未给出对应原例，不写成古文实证。固定男、女与按出生旬起点、按时柱起点共三种不同起点策略；今传四柱排盘的已验收候选不得据此替换。八卦游年跳宫、九曜模9、九宫生年、紫微小限的地支十二位另属不同对象。传承研究可增加候选边说明，不修改正式图谱。

**NEXT及限制。** 请求15FF-R9-song-ming-xiaoyun-six-xun-transmission-20261129 blob `f19c5c6d2306777ae6f97cbc48e12a1a25183222`（24词）与本检查点、prepare单一QUERY pin原子提交。下一轮领取全库查重，复用已登记宋明命理书物件，优先寻找《三命通会》古刻〈论小运〉目标叶（甲戌缺项、丙申/壬申、醉醒子）及《五行精纪》目标小运原叶或可信底本；若不可达转至命宫起法的输入结构和时代演变，避免反复请求超限PDF。仍无P2830/P3066原叶、无明刻目标页、无六旬法中间传承链；R8大台账正式发布受阻。未新增正式来源准入、图谱改写或排盘变更，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13ch. 八字命宫、五星安命与紫微安身命：月时函数、日出校正及度数输入的非等价控制（2026-11-29）

基线HEAD `e784783c049f23a9d763c89ec2a17d3ee651cd3e`、tree `4f54a4fd3c1bdba08e2bee1c32e5f18ed83c85b4`；同会话复用R1/R2，六绑定6/6、恢复视图5010字节、五P0全部复核。21 Actions初读15 success/6 in_progress；精确HEAD [连续性run46182966770](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46182966770) job141096468672成功，62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13cg全库查询**：
```json
{"query_id":"15FF-R9-song-ming-xiaoyun-six-xun-transmission-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"f19c5c6d2306777ae6f97cbc48e12a1a25183222","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":11,"per_term_matching_files":{"五行精紀":5,"五行精纪":3,"三命通會":4,"三命通会":1,"論小運":1,"论小运":0,"小運名行年":0,"小运名行年":0,"逐太歲交之":0,"逐太岁交之":0,"醉醒子":0,"閻東叟":0,"阎东叟":0,"燭神經":0,"烛神经":0,"三命提要":0,"鬼谷遺文":0,"鬼谷遗文":0,"NGJ89241199902970167139":0,"1lvoreq7zrx9y":0,"NLC416-13jh000156-94145":0,"CNTS-00047981911":0,"NGJ892411999013122114408":0,"1lmyjarao38z7":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["五行精纪","三命通會","三命通会"]},{"path":"docs/research/TIANWEN-13ZM-WUXING-JINGJI-SOURCE-SHARD-R1.json","blob_sha":"19733047cc76707ec1c62fc2022006ac46ce73d1","terms":["五行精紀"]},{"path":"docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json","blob_sha":"2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4","terms":["五行精紀"]},{"path":"docs/research/TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json","blob_sha":"fcf7a30bedafed3e485be2ab3618207f9f305313","terms":["五行精纪"]},{"path":"docs/research/TIANWEN-14Z-SEJO-1466-INSTITUTION-SOURCE-SHARD-R1.json","blob_sha":"a7d16d7206ab2824de62dccc2292c68a46d4f519","terms":["五行精紀"]},{"path":"docs/research/TIANWEN-15P-ZIWEI-JOSEON-EDO-SOURCE-SHARD-R1.json","blob_sha":"e6419982b8680ba5474cbbc88f3f4af7185c6b5a","terms":["三命通會"]},{"path":"docs/research/TIANWEN-15BN-JOSEON-EXAM-FOLIOS-SOURCE-SHARD-R1.json","blob_sha":"e1e0acf12a22db3608dc7fefe8b47ed5f70edab4","terms":["五行精紀"]},{"path":"docs/research/TIANWEN-15BV-ZIPING-MING-RETROSPECTIVE-SOURCE-SHARD-R1.json","blob_sha":"1a9dd466aa8e63bbbff34d2562ed0f2481f278fb","terms":["三命通會"]},{"path":"docs/research/TIANWEN-15CE-XUWENXIANTONGKAO-182-WYG-SOURCE-SHARD-R1.json","blob_sha":"3d52b76ff1faa852d40de496b2016b0c090694ec","terms":["三命通會"]},{"path":"docs/research/TIANWEN-15CG-WUXING-JINGJI-18-FOOD-SPIRIT-REFERENCE-STEM-SOURCE-SHARD-R1.json","blob_sha":"6d746a750ee5a4100a0f2d3ce13905ef3be0bf3f","terms":["五行精纪"]},{"path":"docs/research/TIANWEN-15CK-SONG-XIAOYUN-AND-MIZHAI-NATAL-EXAMPLES-SOURCE-SHARD-R1.json","blob_sha":"72f00b7e0c8f63c5e35aafaf293b82498575a91a","terms":["五行精紀","論小運"]}],"truncated":false}
```
11命中文件均实际解析并核对blob。复用根三命通会卷2（大运等条）、1578 NCL06589及国图万历卷二第3/4册；13ZM国图2621卷33；13ZU朝鲜考试/乙亥字目录；14U海虞瞿氏本；14Z/15BN朝鲜书目；15P日本书目；15BV三命通会卷7；15CE续文献通考；15CG五行精纪卷18；特别是15CK已有EXT-TIANWEN-15CK-WUXING-JINGJI-XIAOYUN-RECEIVED，13cg的宋代小运受读不作为首次发现或另一个物理见证，增量仅限六旬对照、实例重放与异文。部分命中来自JSON非sources层元数据（14Z、15BN记录内无目标词），不强认每个命中都是新记录。新定位[国图NCL-06589第二PDF](https://commons.wikimedia.org/wiki/File:NCL-06589_2_三命通會.pdf)目录实际显示1578、187页、同一索书号06589，点击原PDF返回400大小超限18967335 bytes，未得到小运或命宫目标原叶，不声称古刻定字；不对先前已失败94145重试。甲戌缺项及丙申/壬申仍OPEN。

**1. 三命通会命宫原例约束断句。** 实读[识典四库本卷二〈论坐命宫〉](https://www.shidianguji.com/book/SK1610/chapter/1kf5v6ol1v50l) l6–8，及[维基文库卷02](https://zh.wikisource.org/wiki/三命通會_(四庫全書本)/卷02)检索所得完整段。首句无标点或错误断句可能看成正月亥上，但紧接原例甲子年三月戌时明确正月子、二月亥、三月戌，最终卯命、丁卯；据实例将首句断为从子上起正月、亥上二月等。不是证明所有底本无异文，也不将网站标点当原刻。取子=0至亥=11、月序m=1..12、时支h=0..11；w为非负模12。子起正月逆月得到代理太阳宫s=w(1−m)，从生时顺数至卯得到B=w(s+3−h)=w(4−m−h)。原例m3/h10→卯（3）；甲年寅丙、卯丁，丁卯符合；若将正月误锚亥，原例出寅而非卯，故该断句不满足此见证。未证明m是农历月还是节月、太阳过宫月、中气界或闰月如何取，不把抽象m直接接入运行时。

**2. 紫微与八字的完整144组合反证。** 实读[《紫微斗數全書》卷二](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二) l137–147：寅起正月顺至生月，逆时安命、顺时安身；Z=w(m+1−h)、身=w(m+1+h)。原书正月子时命身寅、丑时命丑身卯、寅时命子身辰，6/6算术成立。将相同**形式月序**及相同时支输入两套公式，实际JS穷举144项：B=Z为0/144，差B−Z恒为w(3−2m)，1/3/5/7/9/11各24项，偶数差0；证明在同一月序约定下两函数不可能靠固定宫位平移或同一个公式替换。不是实际出生人口频率；若历法月索引不同，不能据0/144断言所有实际命盘均不同。三月戌时B卯、Z午、紫微身寅；甲年对应丁卯与庚午。身命重合24/144（子、午时），与B的概念无关。两本共享年干起寅宫干体系，不证明命宫算法共享；本轮不修改闰月或历法独立政策，不将传世全书本段当已目验1581古刻。

**3. 五星太阳实际位置与月序代理的关系。** 实读[《星學大成》起立命（卷三）](https://www.shidianguji.com/zh/book/SK1609/chapter/1m1qpu3vtfr5f) l21–23，输入太阳所在宫与生时，从生时顺数至卯，另据量天尺求命度；[《天官五星》星平集腋统宗卷一CADAL11202122](https://www.shidianguji.com/zh/book/CADAL11202122/chapter/1l7qq2dfd1mb7) l18–20相同起法，子宫酉时例、虚六对午宫命度；电子转录有缺字，未核刻页或版本年代。设固定卯时锚下五星F=w(s+3−h)，以s=w(1−m)作纯形式代换，则实际JS 144/144与B吻合。这证明两套规则存在明确的数学结构关系，而非证明万氏三命命宫确由五星直接改造，亦未证明每月代理s等于真实太阳所在宫。太阳在子、酉时h9的例得午，受读命度文字尚有疑字，不自行改度数。[三辰通载卷四](https://www.shidianguji.com/book/7461522579262537769/chapter/1loio4aecnokb) l11–12以太阳出卯说明安命锚，作品题宋钱如璧而当前电子版属后出传文，不直接断该文字年代。复用此前12p/12j聿斯经及DZ0466证据，不重报首次发现。

**4. 同一明代作者书中的固定卯锚批评、身宫变体。** 实读[《星学大成》卷六安命论](https://www.shidianguji.com/zh/book/SK1609/chapter/1kg7bbr6e55ah) l12–14，及[完整卷六电子转录](https://www.64gua.com/index.php?c=son&id=1556&s=book) l19–45、96–112。作者认为卯时日出只是概略，若实际日出寅/辰时须相应改锚；以F_r=w(s+r−h)作离散宫级候选，r=2/3/4，太阳子、酉时算出巳/午/未三个值，基线两侧各一宫。该算术仅体现锚改变，不是实际现代上升点算法；未核纬度、地平坐标、真太阳时、古度制及量天尺，不能从书中粗略节气时刻定普遍日出规则。卷六身宫主星歌进一步反对直接以出生太阴所居宫为身，提出将生时从太阴数至酉；形式候选w(月宫+9−h)须核方向及完整图例，与既有P4071对宫身、DZ0466直接太阴身、紫微月时身分列。此为同一作者作品的不同论述层（卷3通行法、卷6批评/家学），非独立作者见证；现代电子传文未核原叶。五星命度输入太阳宿度与度尺，八字命宫干支、紫微五行局及命身宫的输出结构也不同。未作预测或将史料对照冒充现代天文实测。

**NEXT及限制。** 请求15FF-R9-minggong-three-mechanisms-solar-anchor-20261129 blob `14a0e235e2ff6f74ce0acc4dd19e24d0df25ffba`（24词）与本检查点、prepare单一QUERY pin原子提交。领取精确HEAD查重后优先追查太阳十二宫月序代理的早期文献、实际过宫与中气差异、量天尺原图/五星身宫候选；若缺免费原件，转回整体源流框架，停止重复超限PDF。小运/敦煌原叶、三种命宫古刻、历法输入月界仍未最终裁定，R8大台账正式发布仍受阻。未新增正式来源准入、未改图谱/排盘，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13ci. 汉宋明太阳十二次、合神与过宫的月界差异及五星宫度闭合检查（2026-11-29）

基线HEAD `342518955111198e4a1e3f06f58e94b4f0629a43`、tree `4edba221ba6187cad35ed4f5e72206ac9cbc2f6d`。同会话复用R1/R2政策，六绑定6/6、视图5010字节、五P0全部复核。21 Actions初读20 success/1 in_progress；[精确HEAD连续性run46183206576](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46183206576) job141097233612成功，62遗漏+9 R2测试、R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13ch全库查询**：
```json
{"query_id":"15FF-R9-minggong-three-mechanisms-solar-anchor-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"14a0e235e2ff6f74ce0acc4dd19e24d0df25ffba","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"論坐命宫":0,"論坐命宮":0,"论坐命宫":0,"論坐命官":0,"1kf5v6ol1v50l":0,"安身命例":1,"安命論":0,"安命论":0,"1kg7bbr6e55ah":0,"1m1qpu3vtfr5f":0,"1m1qpu6yolf61":0,"1loio4aecnokb":0,"1l7qq2dfd1mb7":0,"CADAL11202122":0,"星平集腋統宗":0,"星平集腋统宗":0,"論身宮主星歌":0,"论身宫主星歌":0,"日出卯時":0,"日出卯时":0,"NCL-06589":1,"NA09025":0,"1m83vcmbhvg3a":0,"天輪轉出地輪上":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["安身命例","NCL-06589"]}],"truncated":false}
```
唯一命中根647条实际解析、blob核对，EXT-WIKISOURCE-ZWDSQS-V2及EXT-SANMING-NCL-1578-MAIN复用既登记作品及物件，不能将第二册馆藏同号视为独立版本。根限查梦溪笔谈/太阳躔次另见EXT-LEIJING-TUYI-TIANQI4-1624-59-41-LADDER（异目标）；旧检查点13cp附近已用梦溪笔谈卷五纳音论，不能把卷七目标段当新作品。其他新查询尚未领取，不宣称全库无重。

**1. 汉代十二次和唐修晋书的不同起界。** 实读[《汉书》卷21律历志](https://zh.wikisource.org/zh-hant/漢書/卷021) l385–412，三统历传文在十二次表列初/中/终与节气，例如玄枵初女8小寒、中危初大寒，諏訾初危16立春、中室14驚蟄，降婁初奎5雨水、中婁4春分，大梁初胃7穀雨、中昴8清明。后三组涉及早期节气名称/次序与今名差别，不静默改为现代雨水、惊蛰、清明、谷雨；清代[《五礼通考》卷182](https://zh.wikisource.org/zh-hans/五禮通考_(四庫全書本)/卷182)搜索节录明确标现代对应名称，为后世解释，不当作汉书原字。CTEXT律历志下正文403，复用维基传文，不称目验汉代物件。[《晋书》卷11天文志](https://zh.wikisource.org/zh/晉書/卷011) l334–361实际收到12支对应12次，并列班固三统、费直、蔡邕起度；如亥娵訾危16/14/10、戌降娄奎5/2/8，差异清楚。唐修史传文记录汉人异说，不等同于现存三份汉代原件。日月会次、天区、分野地理、星命功能宫分开，不能从十二次的早期存在推出紫微十二宫已存在。

**2. 北宋对同名不同换界的明确讨论。** 实读[《梦溪笔谈》四部丛刊卷七](https://zh.wikisource.org/zh-hans/夢溪筆談_(四部叢刊本)/卷七) l114、145–190（据明刊影本的电子转录，非本轮直接核图）。沈括称古颛帝历月建合神与太阳过宫原属一说，北宋因岁差分为两说；合神立春起亥、惊蛰起戌，而太阳在雨水后、春分后分别入娵訾/降娄；其六壬意见是从太阳过宫，不是本文证成颛帝历历史事实或现代历法定论。随后雨水后1、春分后4、谷雨后5日明文是讨论斗杓昏刻及月建应移易，不把这三数误记为沈括太阳入宫实测偏移。后出[《稗编》卷61](https://zh.wikisource.org/zh-hans/稗編_(四庫全書本)/卷061)检索节录转同段，不计独立作者见证。与[陈公献《六壬指南》卷一](https://zh.wikisource.org/wiki/六壬指南/1) l126–127的12中气后换月将对应作参照：同为逆12支太阳次序，后者没列固定后几日，不能证明精确同一换界，更不移植其他独立项目的六壬规则。跨项目仅作文献比较，不写大六壬仓库。

**3. 明代完整十二次偏移表与命宫代理复算。** 实读[《三命通会》卷二识典SK1610太阳躔次段](https://www.shidianguji.com/book/SK1610/chapter/1kf5v6o9bz7lf) l55（网页标题论时刻，实际内含太阳躔次），[另一整段电子转录](https://www.qiwentop.com/yizang/shu-shu/san-ming-tong-hui/2/)搜索所见12数相同；二者均非独立古刻物证。引文归陈抟是编书的归属说，不以此给文本断北宋年代。实取表：

|形式月序|中气|13ch命宫月序代理|文中太阳入宫|中气后日数|
|---|---|---|---|---|
|1|雨水|子|亥|2|
|2|春分|亥|戌|2|
|3|谷雨|戌|酉|5|
|4|小满|酉|申|6|
|5|夏至|申|未|5|
|6|大暑|未|午|4|
|7|处暑|午|巳|5|
|8|秋分|巳|辰|8|
|9|霜降|辰|卯|9|
|10|小雪|卯|寅|7|
|11|冬至|寅|丑|4|
|12|大寒|丑|子|6|

以子=0、w=非负mod12，月m，时h。13ch B=w(4−m−h)，其月代理p=w(1−m)；本篇过宫后s=w(−m)，假定相邻次连续递降则过宫前w(s+1)=p；实际JS穷举12×12，固定卯锚F=w(s+3−h)：过宫前代理与B 144/144，过宫后0/144，B−F恒1 mod12。陈公献所列12个过宫支与万氏12/12同序，但换界未证一致。这个控制是同名月序的代数关系，不是对所有实际生日做历算，不证明古书八字命宫一律用过宫前位置、不解决农历月/节月/中气月/闰月取法；实际太阳过宫需要时代/宿度/历法模型，不应用明代2至9日偏移到现代或其他时代。13ch已知五星用实际太阳位置，八字代理结构候选，紫微月时函数独立；本轮仅加强结构关系并明确换界缺口，不改核心。

**4. 《星学大成》十二宫宽度闭合异常。** 实读[四库本卷02论干神妙用](https://zh.wikisource.org/zh-hans/星學大成_(四庫全書本)/卷02) l115–117，以及[CTEXT卷二888933](https://ctext.org/wiki.pl?chapter=888933&if=en)检索同段；作品为同一作者同一卷，不计两独立物证。按子丑寅卯辰巳午未申酉戌亥：31.5、27.75、28.5、29.5、30.75、30、30、27.5、28、27.5、32、32.5古度（太按3/4度候选），JS整数四分度合1422/4=355.5；若作为全周分区，与365.25古度比较差9.75古度，不能闭合。即使太的分数解释或少量末位不同，也不能无证补全。注意该文讨论干神及宫内前后度数，可能是不同范围或文字缺损，并未确认它就是可无缝拼接的十二宫完整天文表；不判作者算错、不以现代360度纠正。汉书l412四方整数表75+98+80+112=365，亦非将古度与现代角度直接混同。若要重建五星宫界，需核原星曜图例、各宿度、宫界文字及重叠/缺区。采用分区闭合为准入前的机械控制，不在未经核页时拟造355.5→365.25修正值。

**NEXT及限制。** 请求15FF-R9-solar-mansion-month-boundary-han-song-ming-20261129 blob `eeebe1fad0698c84ed7751b01e69bbce1ff673dd`（24词）与检查点和prepare单一QUERY pin原子提交。领取精确HEAD全库查重，优先核《星学大成》卷二星曜图例与量天尺可达原图，古宫宽度闭合及输入月界保持未决；若无免费图像则回归紫微/八字早期史纲整体缺口，避免重复低收益检索。此次所获均为可读电子传文与算术重放，未直接核汉宋明原叶，不声称源流定论。R8大型台账发布仍受阻，未新增正式来源准入、未改图谱/排盘，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13cj. 授時曆黃道十二次宮寬復原、古度全周閉合與星學大成異文定位（2026-11-29）

基线HEAD `773a4704b1d1a3f75a2d9a7cfe94b73a34aa2436`、tree `ade3879543a26df64d757f30613fee3d7298b361`。同会话复用R1/R2政策，六绑定6/6、视图5010字节、五P0全部复核；21 Actions初读16 success/5 in_progress；后领取精确HEAD [连续性run46183501402](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46183501402) job141098137724成功、62遗漏+9 R2测试，R8 PASS_PREPARED_NOT_PUBLISHED（四门禁PASS、候选请求STALE_CHECKPOINT）。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**领取13ci全库查询**：
```json
{"query_id":"15FF-R9-solar-mansion-month-boundary-han-song-ming-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"eeebe1fad0698c84ed7751b01e69bbce1ff673dd","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"888933":0,"夢溪筆談":1,"梦溪笔谈":0,"SBCK364_13":0,"1l9npdzzs25gi":0,"太陽過宮":0,"太阳过宫":0,"合神者":0,"月將加":0,"月将加":0,"六壬指南":0,"論太陽躔次":0,"论太阳躔次":0,"1kf5v6o9bz7lf":0,"中氣後二日":0,"中气后二日":0,"十二次度數":0,"十二次度数":0,"三統曆":0,"三統暦":0,"三统历":0,"1kg7bbd8vj216":0,"三十一度半":0,"三十二度半":0},"hits":[{"path":"docs/research/TIANWEN-15CR-TANG-LUCAI-SONG-SHENKUO-SOURCE-SHARD-R1.json","blob_sha":"0ae169587dc52776f0254c3309e698e1f1e62596","terms":["夢溪筆談"]}],"truncated":false}
```
唯一命中15CR分片，实读3记录且blob核对，EXT-TIANWEN-15CR-MENGXI-8-LUCAI为沈括卷八，非卷七目标段；复用作品身份，其他零字面命中不等于语义无重。根647条实查复用EXT-WIKISOURCE-YUANSHI-V54-SHOUSHI-QICE、EPOCH-YING-SEPARATION、FALIAN-ZIZHENG等《元史》同卷旧来源，以下只扩展其目标段，不认定新独立物件。

**1. 十二次可由同历黄道宿宽与入次坐标复原。** 实读[《元史》卷54](https://zh.wikisource.org/wiki/元史/卷054) l815–858及899–931，黄道宿度与黄道十二次宿度为同卷连续的两类数据，前者声明依据所测赤道及岁差推变。原四方合计东78.12、北94.10太、西83.95、南109.08古度。按太=3/4末位候选（虚九度空分太即9.0075），JS实际使用万分古度整数，依角至轸：
```
128700,95600,164000,54800,62700,179500,95900,
234700,69000,111200,90075,159500,183200,93400,
178700,123600,158100,110800,165000,500,102800,
310300,21100,130000,63100,177900,200900,187500
```
四组各和781200/941075/839500/1090800，全周3652575（365.2575古度），与先前13by研究的天周常数一致，区别岁实365.2425日。定义每宿首坐标为此前各宿宽累加；将所列入次宿度加到该宿首。按太阳前进方向亥戌酉申未午巳辰卯寅丑子，宫宽=下一个入次坐标减本次坐标、跨周以3652575取模，12次均正值。实际JS整数计算如下：

|宫|入次宿|入次古度|卷一约过宫歌|授时推导宫宽|卷二干神宽度|推导减卷二|
|---|---|---:|---:|---:|---:|---:|
|子|女|2.0638|1|30.7128|31.50|-0.7872|
|丑|斗|3.7685|3|28.6653|27.75|0.9153|
|寅|尾|3.0115|3|28.2970|28.50|-0.2030|
|卯|氐|1.1452|1|30.0163|29.50|0.5163|
|辰|轸|10.0797|9|32.2455|30.75|1.4955|
|巳|张|15.2606|14|32.6991|30.00|2.6991|
|午|柳|3.8680|3|30.7026|30.00|0.7026|
|未|井|8.3494|8|28.6586|27.50|1.1586|
|申|毕|6.8805|6|28.2989|28.00|0.2989|
|酉|胃|3.7456|3|30.0249|27.50|2.5249|
|戌|奎|1.7363|1|32.2393|32.00|0.2393|
|亥|危|12.6491|12|32.6972|32.50|0.1972|
|合计||||365.2575|355.50|9.7575|

注：前轮365.25为一般周天参照，本轮精确授时表为365.2575；差值相应由9.75变成9.7575，不是前轮算术错误。全周闭合是累计坐标差的必然算术控制，不是独立实测验证；独立可核项为宿宽表和四方小计、12个入次锚。 l931入次时刻公式用该日晨前夜半日度与日行定度插算，不是固定每月中气后整数日。

**2. 明代约歌与官方数表的机制联系及未解差异。** 实读[星学大成卷一定十二宫次舍/过宫歌](https://www.shidianguji.com/zh/book/SK1609/chapter/1m1qptylc659u) l5–32，作者明确其数为大略、详见三辰通载；对应12入宫宿名12/12，宫支12/12，同卷约歌数比授时值截整相同9/12，女、张、轸另小一度。原语过/入可能涉及边界所在度与已过度计数差异，不据此确定所有取整规则。卷一[星曜图例](https://www.shidianguji.com/zh/book/SK1609/chapter/1kg7bbajotnhi) 检索可见图题及百秒为分、百分为度；图像占位未取得实际图，不能声称图已目验。[卷二干神妙用](https://www.shidianguji.com/zh/book/SK1609/chapter/1kg7bbd8vj216)及[四库转录](https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷02)同列355.50宽度；巳与酉差最大（2.6991/2.5249），不能用四舍五入半度解释全部差异。两种数表均保留，授时重建不是万氏干神原表修复。卷一约二十八宿度数歌亦另有近似宿宽，不以其替换同历精确数表。现代[农历的天文计算七政章节](https://lhttjdr.github.io/calendar/docs/folk/qizheng) l496–504已有同一闭合疑点及宫界归授时的说法，明确提及尚未逐宫核宽；本轮实际独立从上述元史电子受读逐宫重放，非发现355.5的优先权主张，不采其未经本轮验证的星历命例或量天尺拟制。区分现代转述与官方历法传文。

**3. 原图与版本边界。** [乾隆四年校刊《元史》卷54–58 SSID-12529814](https://upload.wikimedia.org/wikipedia/commons/f/f9/SSID-12529814_欽定元史_卷54-58.pdf) l574起可得有误OCR，find未精确定位；实际请求截图index20/21均400（38921591 bytes超限），索引为试探并非确认目标页，未核原叶。识典[NGJ卷54](https://www.shidianguji.com/zh/book/NGJ89241200000289314998/chapter/1lvwyc53zg5rm)搜索受读斗二度/秋误识与Wikisource斗三度有差；[另一NGJ](https://www.shidianguji.com/book/NGJ8924119990125431003/chapter/1lq09ztptlohe)检索为斗二，女二度六分二十八秒；[CADAL01027890](https://www.shidianguji.com/zh/book/CADAL01027890/chapter/1lb96fa738fmr)检索张十五度三十六分六秒。均为有OCR疑字的不同电子替身，未核各自原页，保留候选，不计独立物理见证票数。此轮表严格以Wikisource实际受读一组数字，未解决异文。若改斗三→二，仅相邻两宫宽各±1，不影响全周合计，故闭合不能证明每一入次字正确。[日本東方學會公开讲演稿](https://www.tohogakkai.com/22miya.honbun.pdf) l756–791列万氏两幅授时图为图14C，且讨论元历知识进入民间及书籍传播；截图index12实际Timeout，未目验图，不能把讲演稿中的图号当已获原图，也不能把万氏星命西来说当唐代实物证据。后出《古今图书集成》艺术典569[电子目录](https://wk.100ke.info/zh-hant/欽定古今圖書集成/博物彙編/藝術典/第569卷)检索列校正授时过宫度图、命度图，作为可达原图候选；未核图或量天尺，避免继续低收益图像检索。未改变任何排盘数据。

**NEXT及限制。** 请求15FF-R9-shoushi-mansion-width-closure-xingxue-charts-20261129 blob `8003fffe8a361ce03f2104ca2c33180cd690db87`（24词）与检查点和prepare单一QUERY pin原子提交。领取全库查重后若无可直接读取的免费目标图，结束本连续宫度专题，转回紫微/八字整体史纲、早期见证与跨语传承缺口（尤其紫微五行局、安星体系及南印度方图的早期实际物件）；不把外围天文专题替代两核心史纲，不无休止深挖同一数字。原叶、斗/女/张读数、卷二宫宽差、量天尺仍待证；R8大台账正式发布仍受阻，无新正式来源准入、图谱改写或排盘变更，transmission_impact=NONE，1499/279、59 OPEN五P0、core CLOSED、不终验。


### 13ck. 朝鮮盤例定局入參重放與邱氏哈佛藏本補證入口（2026-11-29）

新会话按R1/R2恢复基线 HEAD `b72dd9db6bc381cfb8a3671b8869a2137f2fa8ae`、tree `f4c8f1706022cf98eb3abf5652ce16c4b31f61ad`，六项恢复绑定6/6，视图5010字节，五P0全部复核；相关开放PR 0；21 Actions初核20 success/1 in_progress，精确HEAD[连续性run46183771484](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46183771484) job141098984872 success，62遗漏+9 R2测试；R8仍PASS_PREPARED_NOT_PUBLISHED，四项候选门禁PASS、候选query STALE_CHECKPOINT，不能计入正式语义状态。正式1.1587.0、1499来源/279片、Matrix222/222、图819/581、59 OPEN五P0、core CLOSED。启动中一次工具输出过宽且TextEncoder不可用导致一次投影重试，后按tree实际字节数及白名单复核，不将此当实际上下文容量测量。

**1. 13cj查询回收，收束宫度专题。** 精确HEAD job上述日志实际返回：
```json
{"query_id":"15FF-R9-shoushi-mansion-width-closure-xingxue-charts-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"8003fffe8a361ce03f2104ca2c33180cd690db87","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"黃道十二次宿度":0,"黄道十二次宿度":0,"約二十八宿過宮度數歌":0,"約二十八宿過宫度數歌":0,"约二十八宿过宫度数歌":0,"1m1qptylc659u":0,"1kg7bbajotnhi":0,"303505":1,"216616":0,"SSID-12529814":0,"1lvwyc53zg5rm":0,"1lq09ztptlohe":0,"CADAL01027890":0,"1lb96fa738fmr":0,"欽天監校正授時過宮度圖":0,"钦天监校正授时过宫度图":0,"量天尺":0,"授時曆法黃道宿度過宮圖":0,"授時暦法黄道宿度過宮之圖":0,"22miya.honbun.pdf":0,"宮紀子":0,"宫纪子":0,"365.2575":0,"355.5":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["303505"]}],"truncated":false}
```
唯一命中根647条实际解析并核对：EXT-WIKISOURCE-YUANSHI-V54-SHOUSHI-QICE的related_urls指向CTEXT 303505，同卷气策旧受读证据，13cj扩目标不重复登记作品。零字面命中不等于语义缺席。卷二355.5、卷一约歌、授时全周365.2575之间的原图/异文仍未决；未获得足以提升原页等级的直接影像，依13cj NEXT暂收束该外围专题，不以未解决为理由无限延伸。

**2. 同一真实旧盘按两体系完整入参比较（区别于此前固定局数的比较）。** 复读[14W](TIANWEN-14W-XUANSOU-ORIGINAL-AND-FANG-SANCHE-R1.md)已核玄藪p57–61、65与韩国国图乙亥字本古7300-10原盘[馆方影像](https://rm.nl.go.kr/imgs/images/000026/2021_dc_astro_math_28_i01.jpg)，本轮复用历史原页结论，并非新取原图。盘心壬子年七月初八己巳时。旧法以己巳纳音木、木三局初八取卯，含首顺三得巳太极、逆三得丑天库，旧图吻合。现代月时命宫法按盘面给定月7、时支巳=5（子=0），非闰月/换日历算：命=w(2+7−1−5)=卯；壬年五虎遁壬寅、顺一宫癸卯，癸卯金箔金=金四局；生日8，ceil(8/4)=2、补0，从寅含首数二至卯安紫微，天府w(4−3)=丑。JS实算得到癸卯、金、4、卯、丑，对比古法木、3、巳、丑。本轮未调用产品代码或现代日期转换，不称独立产品测试。

| 输入/输出 | 14W已核旧盘 | 现行通行规则同一原始月时输入 |
|---|---|---|
| 定局纳音对象 | 生时己巳 | 命宫癸卯 |
| 五行局 | 木三 | 金四 |
| 生日 | 初八 | 初八 |
| 紫微/太极 | 巳 | 卯 |
| 天府/天库 | 丑 | 丑 |

同一实例天府坐标巧合一致，不支持两法同一；固定木三局比较仍另有价值，但不等于完整同生日时排盘。该分离把“局数表相同”“取局输入相同”“安主星函数相同”作为三个待分别证成的历史问题。古盘实体印年及传承方向仍依14W、13br的限制，不上推1430，更不推定印度祖源。

**3. 新数字替身候选与邱氏定局输入的训诂。** 先查既有检查点及紫微史纲，确认15BW/13br等早已登记CADAL02116090、1837/1875邱集及局数解释，不将重见旧文算新增。实读[识典HY5221卷二](https://www.shidianguji.com/zh/book/HY5221/chapter/1l1cpr6nieuio) l239–270、278–296、329–369，与[CADAL02116090卷二](https://www.shidianguji.com/book/CADAL02116090/chapter/1lmoub3m820qa) l243–274、284–304、330–381相合：先说建寅之月纳音及生时纳音，再说寅申为界与局数起点。HY电子读“木三”较CADAL OCR“木二”顺上下文，但未目验字形；不得将电子异文当底本异文。图像点击Timeout，两个书籍直入口404。新找到[Harvard drs 12202497卷二杂著上PDF](https://upload.wikimedia.org/wikipedia/commons/6/62/Harvard_drs_12202497_%E9%82%B1%E9%82%A6%E5%A3%AB%E6%96%87%E9%9B%86_%E5%8D%B7%E4%B9%8B%E4%BA%8C_%E9%9B%9C%E8%91%97%E4%B8%8A.pdf) l556–565提取同段，l568–585描述局数图；两次截图index9/10均400（30937164 bytes），不是目标页已核；实际目标页待定位。另[NLC271105卷二](https://upload.wikimedia.org/wikipedia/commons/4/42/NLC892-GBZX0301013779-271105_%E9%82%B1%E9%82%A6%E5%A3%AB%E6%96%87%E9%9B%86_%E5%8D%81%E5%85%AB%E5%8D%B7_%E7%AC%AC2%E5%86%8A.pdf) l232–236提取，index0/5截图400(34477577 bytes)，仍未目验。Harvard同系列[卷七至八Commons书目](https://commons.wikimedia.org/wiki/File:Harvard_drs_12202497_%E9%82%B1%E9%82%A6%E5%A3%AB%E6%96%87%E9%9B%86_%E5%8D%B7%E4%B9%8B%E4%B8%83%E8%87%B3%E5%85%AB_%E5%BA%8F.pdf)载17卷12册、TNC 5441 7227、1736–1861宽年代及[机构IIIF入口](https://iiif.lib.harvard.edu/manifests/view/drs:12202497)，不是该具体目标页的刊年，哈佛与HY5221是否同物、版本是否同1837重刊仍待核；不得独立计票或称清初原稿。仅为待查重候选定位。

邱氏定局短句与14W生时干支取局存在可研究联系，但“取建寅之月”提示还可能有特殊配干或移位过程；不能直接译成现代时柱纳音，更不能当成现代命宫纳音。应另找其完整操作例、原图文字及上下文；[《捷览》定五行局诀现代转录](https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/17) l33–39仅明言身命定后以命宫为主及遁甲纳音，未在这一个短段给出完整配干，勿据后世注解倒填古文。此回不推定邱氏与朝鲜本同源或谁传谁。

**NEXT及边界。** 请求 `15FF-R9-qiu-harvard-witness-and-joseon-bureau-input-20261129` blob `235d048f52d7c91eabbf6376738d8152758748e8`（24词）与检查点、prepare单一QUERY pin原子提交。先领取完整查询，辨别HY5221/Harvard/CADAL是否既登记同物；若免费原页可达，核图及定局输入术语，否则保持未决，优先整体早期紫微五行局及安星、四柱由禄命到子平的缺口和南印度原图，不因近世注释滞留。未新增正式来源、未改图谱、产品不重开；transmission_impact=NONE；R8发布仍受阻，1.1587.0、1499/279、59 OPEN五P0、222/222、819/581、CLOSED不变，第一阶段不终验。


### 13cl. 邱氏日局奇偶分組150格重放、星序自述及哈佛精抄本身份（2026-11-29）

同会话基线 HEAD `594e29d65ac73463ea3e1f7e801abadabf1bea47`、tree `fc11963507273bbd1c47922f230da629d30896aa`，前轮R1/R2政策和六绑定不变；21 Actions中20 success、clean-training-system in_progress；[精确HEAD连续性run46184360411](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46184360411) job141100806500 success，62遗漏+9 R2测试；R8候选门禁仍PASS_PREPARED_NOT_PUBLISHED，query STALE_CHECKPOINT。五P0保留，正式1.1587.0、1499/279、222/222、819/581、59 OPEN、core CLOSED。

**领取13ck全库查询**：精确日志JSON如下，五命中实际全部取回、JSON解析、blob SHA核对。
```json
{"query_id":"15FF-R9-qiu-harvard-witness-and-joseon-bureau-input-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"235d048f52d7c91eabbf6376738d8152758748e8","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":5,"per_term_matching_files":{"12202497":0,"TNC 5441 7227":0,"HY5221":0,"1l1cpr6nieuio":0,"271105":1,"GBZX0301013779":1,"邱邦士文集":1,"丘邦士文集":0,"邱維屏":1,"邱维屏":0,"五行日局解":1,"五行局數圖":0,"五行局数图":0,"得時納音":0,"得时纳音":0,"1lmoub3m820qa":1,"CADAL02116090":1,"KOL200200680":2,"古7300-10":1,"CNTS-00047968254":1,"KOL000000354":1,"癸卯":2,"定五行局訣":0,"定五行局诀":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["癸卯"]},{"path":"docs/research/TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json","blob_sha":"fcf7a30bedafed3e485be2ab3618207f9f305313","terms":["KOL200200680","古7300-10"]},{"path":"docs/research/TIANWEN-14W-XUANSOU-FANG-SANCHE-SOURCE-SHARD-R1.json","blob_sha":"ffca6fec24176fb6f53b4e7d1f6d7036c91b133c","terms":["KOL200200680","CNTS-00047968254","KOL000000354"]},{"path":"docs/research/TIANWEN-15BW-QING-ZIWEI-TECHNICAL-WITNESSES-SOURCE-SHARD-R1.json","blob_sha":"b2699b45b7000ccd893faf06626d83298a916200","terms":["271105","GBZX0301013779","邱邦士文集","邱維屏","五行日局解","1lmoub3m820qa","CADAL02116090"]},{"path":"docs/research/TIANWEN-15CN-SONG-DONG-ZIPING-TAIYIN-SANMING-SOURCE-SHARD-R1.json","blob_sha":"b300d94c60032cfba9b9fdd6fce1e16d8c9e1d","terms":["癸卯"]}],"truncated":false}
```
根癸卯是明实录干支，15CN是叶德辉书目记录，均不是新紫微见证；14U/14W复用朝鲜物件，15BW复用1837 CADAL、1875 NLC，哈佛与HY编号无字面命中仍需版本/物件消歧。

**1. 哈佛精抄本身份升级为具体书目候选，而非原叶核读。** 实读[Commons卷二杂著上具体文件页](https://commons.wikimedia.org/wiki/File:Harvard_drs_12202497_邱邦士文集_卷之二_雜著上.pdf) l122–157，转载馆目明确TNC 5441 7227、17卷12册、1736–1861估年、精抄本、九行二十字、潘安國印、2008缩微及2009电子复制，机构Alma ID 990081080000203941。文件41页30937164字节、页面记录SHA-1 051351a5b7f8de22673838e0142e8ac8e7430561（l239–257，**馆页声明值，非实际取回字节计算**）。这至少是精抄本线索，不能再用1837重刊身份代称；不是作者手稿或1736年确定抄本。机构[Alma](https://id.lib.harvard.edu/alma/990081080000203941/catalog)及[Curiosity](https://id.lib.harvard.edu/curiosity/chinese-rare-books/49-990081080000203941)均403，IIIF直开失败、container DNS失败，前轮PDF screenshot 400未核目标页，未取得新图像。馆目转述不是直接实物认定，保留与HY5221及CADAL底本关系未知；不重复试大PDF。

**2. 五局生日函数可从邱氏正文奇偶分组重放，不止初一初二。** 实读[HY5221卷二](https://www.shidianguji.com/zh/book/HY5221/chapter/1l1cpr6nieuio) l329–381、398–414、432–441、465–475、493–508及[CADAL简体受读](https://www.shidianguji.com/book/CADAL02116090/chapter/1lmoub3m820qa) l330–390、408–424、441–451、475–520。两电子受读可能同一作品/相关底本，不计独立古物票。HY文字在水局奇偶段有脱落疑点，CADAL明列偶日起寅终丑再顺至辰。后续表格OCR混乱，未逐字校对150格原图。以两段文字的奇偶分组顺逆解释构造候选：
|局|奇日首组|偶日首组|下一组位移|
|---|---|---|---|
|水2|丑|寅|+1|
|木3|辰寅寅|丑巳卯|+2|
|金4|亥丑子寅|辰寅巳卯|+2|
|土5|午辰寅子寅|亥丑未巳卯|+2|
|火6|酉亥丑戌子寅|午辰寅未巳卯|+2|

子=0，d=1..30，i=floor((d−1)/2)，P为依局数及奇偶选择的首组，L=P长度，q=wrap(P[i mod L]+floor(i/L)*s)，s为上表位移。另一路独立算现代补数法 k=ceil(d/N),e=kN−d,z=wrap(1+k+(e为奇?−e:e))。实际JS比较五局全部30个生日，水30/30、木30/30、金30/30、土30/30、火30/30，共150/150零差异。首组与组移是依据传文规则作的解释性机械重建（不是150个原字核读），尤其金局/火局偶日分组须查图；未调用产品函数，亦不把与现代相合当作古本独立确认。与13ck联读：**给定局数后生日定位同构，定局对象不必同构，双星最终定位亦不必同构**。例如木三初八得卯这个中间点能与14W古盘相合，但古法再从卯顺三至巳太极，与现代直安卯不同。五局生日图的历史传承方向仍OPEN。

**3. 邱氏对其他安星规则并非都有自述的理论解释。** CADAL受读l540–564在日局之后逐项讨论南北斗星序、禄存按年、文曲按时、辅弼按月，反复自述不知其理。可核三个局部位置关系的机械比较候选：现代紫微系天机−1、天同−5，相差−4（含首五位）；武曲−4、廉贞−8，相差−4；天府系天相+4、天梁+5（含首五/六），与其相邻表述相合。原文OCR“逆七”等方向和主体仍需核，不据此补全全部十四主星，也不称五局理论已解释其他安星。此为清代作者尝试解释既有排法而承认未知的技术史见证，不把解释动机定为创制源头。

**NEXT及限制。** 新24词query `15FF-R9-qiu-manuscript-identity-and-parity-replay-20261129` blob `85d91762a3748713d204d76c0c648f868fa2ced2` 与检查点/prepare pin原子提交；领取结果并以具体书目ID查重，若无免费原图不再停留本专题，转明前紫微早期原叶、四柱禄命转子平及南印度区域证据。原图、取局语义、R8正式发布仍未完成；无正式新增登记、无新谱系边、未改核心，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、CLOSED及第一阶段未终验不变。


### 13cm. 林開五命書名異讀、南宋袁州本實物入口與R8發布阻障復核（2026-11-29）

同会话按R1/R2恢复 HEAD `00b12b6eafea571a5e9ee7fc26d2b879862cb583`、tree `d91acbba7e7604343ff654604f8eeff6cb130995`，同一六权威绑定及全部五P0沿前轮复核；本HEAD 21 Actions全部success，[精确连续性run46184694028](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46184694028) job141101851782实际62遗漏+9 R2测试通过。正式1.1587.0、1499/279、222/222、819/581、59 OPEN、core CLOSED。

**1. 领取13cl全库查询。** 该job日志实际返回：
```json
{"query_id":"15FF-R9-qiu-manuscript-identity-and-parity-replay-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"85d91762a3748713d204d76c0c648f868fa2ced2","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"990081080000203941":0,"12202497":0,"TNC 5441 7227":0,"潘安國印":0,"潘安国印":0,"051351a5b7f8de22673838e0142e8ac8e7430561":0,"精抄本":0,"HY5221":0,"1l1cpr6nieuio":0,"7589774731205705737":0,"CADAL02116090":1,"五行日局解":1,"得時納音":0,"得时纳音":0,"紫微斗數五行日局解":1,"紫微斗数五行日局解":0,"天機天同逆":0,"天机天同逆":0,"武曲廉貞逆":0,"武曲廉贞逆":0,"吾不得而知也":0,"奇陽":0,"奇阳":0,"五局":0},"hits":[{"path":"docs/research/TIANWEN-15BW-QING-ZIWEI-TECHNICAL-WITNESSES-SOURCE-SHARD-R1.json","blob_sha":"b2699b45b7000ccd893faf06626d83298a916200","terms":["CADAL02116090","五行日局解","紫微斗數五行日局解"]}],"truncated":false}
```
唯一分片实际读取，SHA一致，3条即既登邱1837、邱1875、俞樾《游艺录》。哈佛编号无字面命中仅支持继续消歧，不凭此认定独立抄本。未再重试大PDF；清代日局专题暂收束，转早期史纲。

**2. R8正式发布障碍定位。** 精确HEAD日志仍PASS_PREPARED_NOT_PUBLISHED，四项候选门禁PASS，candidate query STALE_CHECKPOINT。对其候选SHA实际查询：state `c4e1d8f81d75f764c10ddb335f27c851cacd6e1c`及manifest `a3931ce82103490efb1ef6f6cda740cc5f839be1`已是可取Git blob；ledger `7f9799d56bfe3e3f5265ae55fc7488b0c4b622bb`、view `33a4235957bc1edc6a255c2c691e78bfa3b7f4d1`返回404。旧ledger `5453fef89e6e3173337043381b9d5e35010fc1c1`实际完整取回3,737,867字符、JSON parse/stringify字面一致、59 issues/1018 checkpoints/3283 focus；依prepare等价JS追加字段，候选3,743,131字符；调用create_blob实际返回h2 protocol error: error reading a body from connection，未获得SHA，不声称上传成功。另容器git ls-remote仍DNS失败，无法以checkout执行。保持分支与所有权威文件原样，不删减历史、不变更工作流权限、不用候选统计取代正式值；未来需支持该大小的正常git传输路径（可用时从真实HEAD重放）。同一失败路线不无限重试。

**3. 回到宋代禄命与子平演化的书目原证。** 复核13ZW、13ZE/13ZF、15CK、15CL及13r–13t：吴融诗义、谢采伯两例、洪迈三命故事、林开一卷/五卷差异及刘国忠/董向慧争论此前均已考，不能再次算新增。此次增量为袁本标题候选与实体定位、传承依存控制。

- [《郡斋读书志》卷十四](https://zh.wikisource.org/zh-hans/郡齋讀書志/卷十四) 实读l170–186：林开《五命秘诀》一卷，解题列年月日再加时胎；李献臣所论当世三命尚包括建禄、三刑、空亡、驿马等。 [四库本后志卷二](https://zh.wikisource.org/zh-hant/郡齋讀書志_(四庫全書本)/後志卷2)检索节录同题同释，直接find未定位，不冒称原页复读。 [四部丛刊本卷第三下](https://zh.wikisource.org/zh-hant/昭德先生郡齋讀書志_(四部叢刊本)/卷第三下)搜索节录却见“**五行秘訣一卷**”及林开署名；直接页面find两词未返回命中。此仅为**待核电子题名差异**，未确认宋版原刻字、影印或转录层致异，不把异题计为另一命书。 [CADAL11203037卷十四](https://www.shidianguji.com/book/CADAL11203037/chapter/1lkl6knzq1t82)检索显示五命，精确find未复得，不计独立读字。
- [台北故宫精选赏析04001056](https://theme.npm.edu.tw/selection/Article.aspx?sNo=04001056) 实读l56–72，明确藏本为宋淳祐九年黎安朝袁州刊宋元递修本，卷三分上下，并区别前四卷、附志和后志。 [故宫皕宋展件清单](https://theme.npm.edu.tw/exh114/TwoHundredTreasures/ch/page-9.html) l136–138确认故善003689–003693、1249–1250黎安朝袁州刊宋元递修；这是具体藏品的第一方馆目，不是《五命秘诀》现存原书，且递修的目标叶未必为1249初刻。 [书格版本说明](https://www.shuge.org/view/jun_zhai_du_shu_zhi/)l78–100列袁本、康熙重刻袁本、1819汪氏重刊衢本入口；[孙猛《郡斋读书志》浅谈](https://cnindex.fudan.edu.cn/e0/db/c42619a516315/page.htm)公开文字说明赵希弁后志与衢本的来源关联。故前志、后志、衢本虽应分读，不能将后志与其所据衢本机械算独立证人。另[故宫古籍内容浏览](https://rarebooks-maps.npm.edu.tw/index.php?act=Display%2Fimage%2F9441jaZezMp)检索为清嘉庆阮元进呈影旧钞衢本故善004659–004666，待实际页位复核。未目验任何目标原叶。
- [HY7252通俗编卷21](https://www.shidianguji.com/zh/book/HY7252/chapter/1l7jjuze9o4yx)实际l215–237连列子平及八字，清作者转引刘玉己疟编传统人物归属、再用晁氏目录解释三命/五命/四命，最后疑问唐时已有八字。此复用13ZW既有解释并补HY入口及上下文； [CiNii BC08172460](https://ci.nii.ac.jp/ncid/BC08172460)、[BB0410010X](https://ci.nii.ac.jp/ncid/BB0410010X)检索书目均记1751序，尚未核其刊次、物件及HY对应关系。清代术语解释依赖宋目录，并非独立唐代证据。与[五行精纪卷九](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyja2v41elu)检索中干为禄、支为命、纳音为身的三元机制区分：一组术语描述出生输入字段数，另一组描述禄命身三个计算参照，不得用一个定义统一所有古文“三命”。不能从五命书目确认林开唯一首创时柱或胎元，也不能据题名认定日主转变年代。

**NEXT及边界。** 请求 `15FF-R9-song-lin-kai-catalog-title-variants-20261129` blob `68a1e860a88301213591b68cce47a66307226404`（24词）与检查点、prepare单一QUERY pin原子提交，领取查重后优先故善003689–003693袁本卷三下具体原叶及赵氏后志对应条；如果可得原图，区分命/行字与正文释义、版次及递修层，再核四柱输入与日主参照的时间线。南印度早期原盘、紫微明前定局及安星、R8正式准入等仍OPEN。无新正式登记、无新增谱系边、未改核心，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、CLOSED及第一阶段未终验不变。


### 13cn. 袁州本系影印原字確認「五行秘訣」、前後志與通考依存分層（2026-11-29）

同会话按R1/R2恢复 HEAD `acb41ce284111feb0cd5ef044f544c29f22904ae`、tree `9b4fe4e4d5e5b58227ace9c908d94aa969cbfe66`，六权威输入不变、五P0保留。21 Actions中20 success、clean-training-system in_progress；[精确连续性run46233254443](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46233254443) job141253549547 success，62遗漏+9 R2测试；R8候选四门禁PASS_PREPARED_NOT_PUBLISHED、query STALE_CHECKPOINT，正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**1. 领取13cm全库查重。** 精确日志：
```json
{"query_id":"15FF-R9-song-lin-kai-catalog-title-variants-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"68a1e860a88301213591b68cce47a66307226404","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":2,"per_term_matching_files":{"五命秘訣":0,"五命秘诀":0,"五行秘訣":0,"五行秘诀":0,"林開":1,"林开":0,"故善003689":0,"故善003693":0,"04001056":0,"TwoHundredTreasures":1,"9441jaZezMp":0,"故善004659":0,"CADAL11203037":0,"1lkl6knzq1t82":0,"27348":0,"686177":0,"944984":0,"HY7252":0,"1l7jjuze9o4yx":0,"BC08172460":0,"BB0410010X":0,"1llo53u291nve":0,"516315":0,"郡齋讀書後志":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["TwoHundredTreasures"]},{"path":"docs/research/TIANWEN-15CO-SONG-ZHU-DOUNAN-OUYANG-SHOUDAO-SOURCE-SHARD-R1.json","blob_sha":"cfbe1147def38b2bd340d59611c34902b4a6f8c9","terms":["林開"]}],"truncated":false}
```
两命中实际完整解析并核SHA：根647记录中EXT-NPM-TWOHUNDRED-ZUOZHUAN-SONG-LIU-SPLIT-HALF为同展览另一《左传》物件；15CO两记录中EXT-TIANWEN-15CO-WENSHAN-YU-QIANREN为文天祥引述林开，均非此次目标原页。零字面命中不是语义无重。

**2. 实际看到影印目标页，而不是再引用搜索节录。** [四部丛刊本卷第三下](https://wk.100ke.info/zh/昭德先生郡齋讀書志_(四部叢刊本)/卷第三下) l729–767复得标题、林开及邻条。进一步找到[单页维基文库页，旧修订1251498](https://zh.wikisource.org/wiki/Page:Sibu_Congkan_Sanbian200-晁公武-昭德先生郡齋讀書志-8-3.djvu/34) l103–125，注明未校对。实际打开该页链接22及37的1920px、1280px两个缩略图，均成功显示同一张半叶影像；人工辨读自右向左第七栏（李虚中三卷书条下、林开作者条前）为“**五行秘訣一卷**”，第八栏“右皇朝林開撰”，第九栏为占灯法。右起第三至第六栏是李虚中三卷书条。图像实际可见“行”，不是“命”；同页没有“年月日……加以時胎”释义，不能把后志句补入此页。两尺寸同一个数字页，不计两份物证。可重放影像链接：
[1920px](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b5/Sibu_Congkan_Sanbian200-%E6%99%81%E5%85%AC%E6%AD%A6-%E6%98%AD%E5%BE%B7%E5%85%88%E7%94%9F%E9%83%A1%E9%BD%8B%E8%AE%80%E6%9B%B8%E5%BF%97-8-3.djvu/page34-1920px-Sibu_Congkan_Sanbian200-%E6%99%81%E5%85%AC%E6%AD%A6-%E6%98%AD%E5%BE%B7%E5%85%88%E7%94%9F%E9%83%A1%E9%BD%8B%E8%AE%80%E6%9B%B8%E5%BF%97-8-3.djvu.jpg)。
[索引](https://zh.wikisource.org/wiki/Index:Sibu_Congkan_Sanbian200-晁公武-昭德先生郡齋讀書志-8-3.djvu) l101–107明确故宫图书馆藏淳祐中袁州刊本，8-3第34数字页（不是古刻叶码）；[文件页](https://zh.wikisource.org/wiki/File:Sibu_Congkan_Sanbian200-晁公武-昭德先生郡齋讀書志-8-3.djvu) l111–117标142页、2440×4419、2017数字上传来源四部丛刊；[CiNii BA66575492](https://ge.nii.ac.jp/ncid/BA66575492)著录1935.9商务印书馆四部丛刊三编。前述影像足以核该影印层字样，不等于直接访问1249原刻实体，也未核修版层、图像原字节SHA、该影印底本的现行藏号与故善003689–003693完全绑定。历史影像与后出的现代重印不能混同。

**3. 独立路径的边界及后志依存。** [CTEXT四部丛刊卷第三下chapter944984](https://ctext.org/wiki.pl?chapter=944984&if=gb)搜索明确同样五行，OCR底本res249418直开403，非新增物证。国图[清沈岩录何焯批校抄本善本15335第二册](https://commons.wikimedia.org/wiki/File:NLC892-411999025553-72932_昭德先生郡齋讀書志_第2冊.pdf)68页、20.8MB；[PDF](https://upload.wikimedia.org/wikipedia/commons/d/d5/NLC892-411999025553-72932_%E6%98%AD%E5%BE%B7%E5%85%88%E7%94%9F%E9%83%A1%E9%BD%8B%E8%AE%80%E6%9B%B8%E5%BF%97_%E7%AC%AC2%E5%86%8A.pdf) l828–861提取同题、同短释义，实际截图index39/40均400（21811131 bytes），页号试探不代表目标定位；仍仅电子读字候选，待独立原页。此国图抄本不是另一国图1722陈师曾刻本NLC892-411999025509-72659。
[《后志》卷二SK1195](https://www.shidianguji.com/book/SK1195/chapter/1llo53u291nve)检索完整读段五命一卷，并加年月日时胎释义；[文獻通考卷220 SK1145](https://www.shidianguji.com/zh/book/SK1145/chapter/1l92zdfq8kw87)检索读段明署鼂氏曰，五命一卷和后志长释一致，故马端临不是独立证明林开书名/术式的原书；其与[郡斋读书志卷十四](https://ctext.org/wiki.pl?chapter=27348&if=gb)长释为相关目录传文链。后志影印原叶尚未获得，尚不能断定哪一个具体编者改字、脱释或校补。另[台灣联合馆目1204533](https://catalog.digitalarchives.tw/item/00/12/61/35.html)实际核故善003689–003693、排架72、五册、十行二十字及后代修补；[书格](https://www.shuge.org/view/jun_zhai_du_shu_zhi/)明确列南宋袁本731M彩色/45.1M黑白，未下载整本。故宫影像浏览[9441jaZezMp](https://rarebooks-maps.npm.edu.tw/index.php?act=Display%2Fimage%2F9441jaZezMp)为另一清阮元进呈影旧钞衢本故善004659–004666，卷十四所在第五册故善004663；不将这两件物品当同一袁本，目标卷页未目验。

**结论与NEXT。** 将13cm仅电子标题差异推进为四部丛刊影印层目标字样已经直接看到，仍保留古刻原叶、前后志编纂关系、命书一/五卷及作者生平未决。书名异文不证明五命法首创时柱，也不证明林开与徐子平直接传承。新24词query `15FF-R9-lin-kai-yuan-facsimile-page34-and-dependent-title-20261129` blob `56dd83a346ea0776f5ede1e8585a366c399fbe41` 同checkpoint和prepare单一QUERY pin原子提交，领取并核影印页/馆目异名后再行有限准入，优先后志影印原叶与林开具名引用的实际规则；不在同一题名无限停留。R8约4MB ledger阻障沿13cm保留，不重复同一路径；无正式新增来源/图谱边、无核心变更，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、CLOSED及第一阶段未终验不变。


### 13co. 林開十干祿與金書命訣分署、化氣財與正五行財的50格區別（2026-11-29）

同会话基线 HEAD `97c32e9a06b0adc49f742ba7214ddeff0137ecfd`、tree `9b6a963529bad55a7743bfe1275750890878f47b`；R1/R2六权威绑定不变，五P0保留。21 Actions中20 success、clean-training-system in_progress；[精确HEAD连续性run46233764607](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46233764607) job141255130953 success，62遗漏+9 R2 tests；R8候选仍PASS_PREPARED_NOT_PUBLISHED，四门禁PASS，query STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN、core CLOSED。

**1. 领取13cn全库查询。**
```json
{"query_id":"15FF-R9-lin-kai-yuan-facsimile-page34-and-dependent-title-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"56dd83a346ea0776f5ede1e8585a366c399fbe41","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"Sibu Congkan Sanbian200":0,"Sibu_Congkan_Sanbian200":0,"page34-1920px":0,"1251498":0,"12716388":0,"BA66575492":0,"SSID-11568979":0,"NLC892-411999025553-72932":0,"15335":0,"1204533":0,"00/12/61/35":0,"944984":0,"249418":0,"五行秘訣":0,"五行秘诀":0,"五命秘訣":0,"五命祕訣":0,"五命秘诀":0,"1l92zdfq8kw87":1,"1lwxq9f6e90dq":0,"260553":0,"686177":0,"故善003689":0,"郡齋讀書後志":0},"hits":[{"path":"docs/research/TIANWEN-13ZM-WUXING-JINGJI-SOURCE-SHARD-R1.json","blob_sha":"19733047cc76707ec1c62fc2022006ac46ce73d1","terms":["1l92zdfq8kw87"]}],"truncated":false}
```
唯一命中分片实际JSON解析3记录、blob核对，EXT-TIANWEN-13ZM-WENXIAN-J220-WUXING-JINGJI为同卷《五行精纪》书目条而非林开题名；复用卷220作品/入口，不重复登记。13cn影印保留，尚不宣告语义无重。复查此前13r–13t已细研林开主本、华盖、金舆、卷14天乙、卷19生成财，不重复计算。

**2. 卷15引文归属必须区分。** 实读[维基五行精纪卷15](https://zh.wikisource.org/wiki/五行精紀) l4263–4303，十干禄表后署林开五命；随后分十干禄气列甲丑禄库、甲卯羊刃、甲申破禄及五种寅禄干，段末署《金书命诀》l4291；另名位禄段署林开五命l4299，维基受读例字“克寅”疑讹。[识典海虞瞿氏恬裕斋本](https://www.shidianguji.com/zh/book/7533808921945833506/chapter/1l9qoahbr9csq) l6–14把林开五命夹在十干禄与细分禄气之间，后者末尾不显示金书署名，名位禄例读丙寅；[识典NGJ8922621209348卷15](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvk3lvrxw) l10–110同样明列各组及名位禄丙寅，但未显示相关两处署名。不能从电子段落换行把整张细分表归林开，暂按维基标署作为工作候选，待核原叶的行间/末尾小字。两个识典入口是否不同物件未判。实际看到的为电子传文，不是原字。林开两处标署的证据仅及十干禄、禄上带食神的名位禄候选；不能证明《金书命诀》内容为林开原作。

**3. 同一甲见丙寅可以分别被解释成财与食神。** 细分禄气段明确甲土制丙水，以财释福星禄；同段戊寅火土相生，与甲己土、戊癸火相容。[五行精纪卷4](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyv1jjj20w) 检索有五合化气顺序；不能把这里按化气属性配属作计算的做法误说为现代命盘已满足合化条件。名位禄则以甲木生丙火的食神关系为候选解释，同一输入而参照异。另[三命通会四库本卷3](https://zh.wikisource.org/zh-hant/三命通會_(四庫全書本)/卷03)与[识典SK1610卷3](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6uzk41f6)搜索均保留甲土制丙水及戊寅火土句；前者精确find未复得目标整句，本轮仅搜索节录，不称直接明刊原页。宋代辑本与明代命书受读相似，不能凭短句认定直接抄传或独立证实年代。

**4. 机械控制：固定禄支后比较两种五行参照。** 令十干按甲至癸排序，正五行为木木火火土土金金水水；化气固定配属为土金水木火土金水木火。禄支按寅卯巳午巳午申酉亥子，目标干须与该支阴阳同奇偶，故每个参照干恰有5个合法干支，10*5=50。按木火土金水循环的相对差0..4依次归同类、我生、我克、克我、生我。独立JS实际枚举50格（包括参照干与其禄支不同阴阳的丙丁壬癸等，不要求两干同阴阳），10格关系相同，40格不同。甲的5例如下：

|甲见禄支干支|正五行关系|化气配属关系|
|---|---|---|
|甲寅|同类|同类|
|丙寅|我生|我克|
|戊寅|我克|生我|
|庚寅|克我|我生|
|壬寅|生我|克我|

这只是两种元素映射的穷举差异，非50条古籍断语已复原，亦未假定参照干一定是日干、未测试正偏十神、未把化气实际成立条件或纳音纳入，不能作为改排盘或预测依据。由此分离禄支定位、禄支上天干、所取五行体系、参照柱及附加神煞。

**5. 库名也不是单一规则。** 同卷l4273的甲丑禄库，与l4375署烛神经甲乙木库未异；l4362署三命铃段的甲丑禄九天按禄后一辰求得；l4364禄九地后二辰及戊己例外另立。甲丑、甲未两库不能无证合并，更不能套现代墓库。仅甲例及所见明确的源规则得到支持，不自行扩成十干完整历史表。三类含义均保留原词及作用域。

**NEXT及边界。** 新24词query `15FF-R9-lin-kai-lu-and-gold-book-transformation-anchors-20261129` blob `7cd9b261f57170dd95930357ddb1dc9f813626d4` 同checkpoint和prepare单一QUERY pin原子提交。领取后优先卷15署名边界原叶（韩国本CNTS-00047981911_3为搜索候选、未获取该PDF目标图）与明代对应版；如原图受限，回到其他历史缺口，不继续扩同一神煞细枝。R8大型ledger发布阻障保留，不删风险；无正式新增登记、无新谱系边、无算法变更，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、CLOSED及第一阶段未终验不变。


### 13cp. 卷十五原葉訪問邊界與明《國史經籍志》三命書目群的版本控制（2026-11-29）

同会话基线 HEAD `1125ce0e0e1e6d154e84d504af8637038d7029cc`、tree `63540b9fbcdac17faed2d9e39743e8a0ca655856`；六权威输入不变，沿前次已核五P0及R1/R2政策；21 Actions中20 success、clean-training-system in_progress。[精确HEAD连续性run46234721716](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46234721716) job141258103817实际62遗漏+9 R2测试通过，R8候选四门禁PASS_PREPARED_NOT_PUBLISHED、query STALE_CHECKPOINT。正式1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。

**1. 领取13co全库查询。**
```json
{"query_id":"15FF-R9-lin-kai-lu-and-gold-book-transformation-anchors-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"7cd9b261f57170dd95930357ddb1dc9f813626d4","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"分十干祿氣":0,"分十乾祿氣":0,"分十干禄气":0,"福星祿":0,"福星禄":0,"名位祿":0,"名位禄":0,"甲土尅丙水":0,"甲土克丙水":0,"甲土勊丙水":0,"金書命訣":0,"金书命诀":0,"1l9qoahbr9csq":0,"1lnvyvk3lvrxw":0,"1kf5v6uzk41f6":0,"117077":1,"CNTS-00047981911":0,"林開五命":0,"林开五命":0,"祿九天":0,"禄九天":0,"祿頭鬼":0,"禄头鬼":0,"祿庫":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["117077"]}],"truncated":false}
```
根647条实际解析并核SHA，唯一命中EXT:CTEXT-SMTHE-V3-TIANYUEDE为同卷《三命通会》天月德等神煞章节，复用入口，不把卷十五/分十干禄气目标自动列为新作品。零字面命中非语义无重。

**2. 有限原叶访问复核并停止同一失败路线。** 复读旧13bb–13be：CNTS、K3-437、GC01822及八种版本研究早已定位，绝不作为本轮新增发现。[CNTS-00047981911_3 Commons页](https://commons.wikimedia.org/wiki/File:CNTS-00047981911_3_五行精紀.pdf) l101–142实见161页、34卷6册木板本、KOL000021672、G701:B-00047981911；实际点开500px第1页封面有纵向条纹，不是目标正文。原PDF400超限33757567 bytes；第2/40/80页缩图不可访问。另[长书阁K3-437](https://jsg.aks.ac.kr/dir/view?dataId=JSG_K3-437) l39–43点第3册、第2册MF-PDF，分别400超限14526360/14941580 bytes；两馆物件身份沿13bb不合并。仅访问边界、封面目验，不能确认卷15具体页码或林开/金书署名。清瞿氏存33卷的[旧文库目录](https://jiuwenku.com/detail/ad5e0c1d5b3e33fd/) l42–56显示卷15在第2册，但其付费路径不采用，也不从此推韩国本的册次。维基受读和[卷15识典](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvk3lvrxw)仍按13co限定，原叶归属OPEN。不要重复下载超限整册、不要凭工具错误作史实否定。

**3. 新增明代书目群候选：五命、三命金书、主本、胎命与运限同处书目，并非单一著作或算法。** [焦竑《国史经籍志》卷四下粤雅堂本NLC892-GBZX0301011445-256768](https://upload.wikimedia.org/wikipedia/commons/c/cf/NLC892-GBZX0301011445-256768_%E7%B2%B5%E9%9B%85%E5%A0%82%E5%8F%A2%E6%9B%B8_%E7%AC%AC52%E5%86%8A.pdf) l2176–2246、2277–2305工具提取书目可见以下候选（均不是目验原字）：《三命金书五行》一卷、《五命歌》一卷、《通元五命新格》三卷、《主本五行祕要》一卷，以及胎命、行年、三限、大运类相邻题名。后段明确“三命”分类结束标记，转相法；《三辰通载》三十四卷亦见同一书目群。与[CTEXT粤雅堂卷四下432505](https://ctext.org/wiki.pl?chapter=432505&if=en&remap=gb)搜索节录对照，OCR有大量误字，并将通元五命新格写一卷，故三/一卷保留未核字候选，不计二版本异文已证。尤其“三命金书五行”不自动等于《五行精纪》所引《金书命诀》，“五命歌”“通元五命新格”也不自动等于林开《五命秘诀》或《五行秘诀》。卷内林开题名未精确找回；[NLC892-1081-207425第4册](https://upload.wikimedia.org/wikipedia/commons/4/48/NLC892-1081-207425_%E5%9C%8B%E5%8F%B2%E7%B6%93%E7%B1%8D%E5%BF%97_%E7%AC%AC4%E5%86%8A.pdf)搜索摘要有林开一卷，但直开27550378 bytes超限，待原页；不能以书目有此一项推定焦氏亲见宋书。

**4. 日藏传播与明目录作品年代分开。** 实读[CiNii BB03318153](https://ci.nii.ac.jp/ncid/BB03318153)著录1654京都刊、焦竑辑徐象橒校刊、东京大学A10:427十册，十行二十字，有南葵文库/阳春庐记等印及训点。 [BB12857250](https://ci.nii.ac.jp/ncid/BB12857250)著录粤雅堂丛书第五集、1853序、九州大学藏五册，九行二十一字；序年不是所阅NLC第52册确定印次。[日本国立公文书馆镜像297-0098](https://commons.wikimedia.org/wiki/File:NAJDA-297-0098_国史経籍志_巻4下.pdf) l121–144为江户写本、原档3745147、林罗山关联书目；与297-0102影像（同题不同档号）不合并为同物。 [297-0102卷4下](https://upload.wikimedia.org/wikipedia/commons/5/5e/NAJDA-297-0102_%E5%9B%BD%E5%8F%B2%E7%B6%93%E7%B1%8D%E5%BF%97_%E5%B7%BB4%E4%B8%8B.pdf) l2671–2709提取三命书目候选，截图index50/55/60全部400超限25093088 bytes；NLC粤雅堂PDF截图35/40超限56888236 bytes，试探页码未确定位。两套PDF无直接原字校勘结果，不立书目传本谱系边。后志另有[养和堂本卷一入口](https://www.shidianguji.com/zh/book/NGJ892411999005938100058/chapter/1lr8vaynvp4xe)和[NA05240卷二入口](https://www.shidianguji.com/zh/book/NA05240/chapter/1m76wgf15tvz8)搜索节录五命一卷、前者又有赵希弁参校三衢本的说明，直find未命中目标串，仍导航，不称新直接读字。以上为候选传本分层与书目缺口，不是扩大历史定论。

**NEXT及边界。** 新24词query `15FF-R9-ming-jiaohong-bibliographic-life-method-catalog-20261129` blob `bdd2da8c556d38938ad2667841be69ca03760ae6` 同checkpoint和prepare单一QUERY pin原子提交。领取结果后优先辨清明目录书名、卷数、江户抄刊两路与原书存否，若直接页图不达即退出此小专题，转回双史纲尚缺重要时期及跨文明早期证据；不把重复受阻次数当成果。R8约4MB ledger发布仍受阻，本轮未重新尝试同一路径；无正式新增来源/图谱边、无算法变更，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、CLOSED及第一阶段未终验不变。


### 13cq. 印度占星三层历史框架、Yavanajātaka新断代、Bṛhajjātaka希腊词校读与泰米尔实物群（2026-11-29）

同会话恢复基线 HEAD `5361f0fcd63acbef56738c18174ab13398d672e4`、tree `ca997e31785c91c34c5b6b53e2702aa30028c3ec`；R1/R2协议、六权威绑定及五P0沿用。前一HEAD全部21 Actions现均success；[精确连续性run46235262722](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46235262722) job141259773849实际62遗漏+9 R2测试通过，R8四门禁PASS_PREPARED_NOT_PUBLISHED，request旧checkpoint STALE_CHECKPOINT。正式1.1587.0、1499来源/279片、222/222、819/581、59 OPEN五P0、core CLOSED。

**1. 领取13cp全库查重。** 精确job日志：
```json
{"query_id":"15FF-R9-ming-jiaohong-bibliographic-life-method-catalog-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"bdd2da8c556d38938ad2667841be69ca03760ae6","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":1,"per_term_matching_files":{"國史經籍志":1,"国史经籍志":0,"国史経籍志":0,"焦竑":1,"BB03318153":0,"BB12857250":0,"297-0102":0,"297-0098":0,"3745147":0,"207425":0,"256768":0,"CADAL02053266":0,"1lal7qx52b7dz":0,"432505":0,"五命歌":0,"通元五命新格":0,"主本五行祕要":0,"主本五行秘要":0,"三命金書五行":0,"三命金书五行":0,"養和堂叢書":0,"NGJ892411999005938100058":0,"1lr8vaynvp4xe":0,"NA05240":0},"hits":[{"path":"docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json","blob_sha":"ea2ab50479450c39ce3fc7a00ea91cd713bf4a60","terms":["國史經籍志","焦竑"]}],"truncated":false}
```
根registry唯一命中EXT:CTEXT-SMTHE-V3-TIANYUEDE，为同卷《三命通会》天月德章节，复用，不另增来源。明代书目题名没有其他字面命中，仍不能把字面零命中解释为语义无重。

**2. 印度占星不应写成一条未经区分的“吠陀占星”单线。** Martin Gansten在《The Jewel of Annual Astrology》导论（2020，DOI 10.1163/9789004433717）提出三层历史结构：
- **前希腊化星占底层**：至少晚期吠陀时期已有以日月周期、27/28宿（nakṣatra）为核心的择时和星占；后来部分元素被纳入horā，但不等于已经存在完整十二宫本命术。
- **希腊化本命占星层**：公元纪元初期经西北方向传入的horoscopy，主要技术结构包括十二等分黄道、从上升点起算的十二宫、日月及五颗可见行星、行星相位/互视。印度随后加入或重构nakṣatra、tithi、karma、navāṃśa等元素。
- **中古波斯—阿拉伯Tājika层**：约10—13世纪自西北再度输入，在Saurāṣṭra等地形成独立学校，非简单融为既有梵文horā；其显著专题包括varṣaphala（年度回归/年运），又带入阿拉伯语文献中的技术。
该三层框架有助于分开“印度本土星宿择时”“希腊化本命占星”和“后来的波斯—阿拉伯年运术”，不再笼统称为一套Vedic astrology。见Gansten导论第2–4页（[Brill开放章节](https://brill.com/downloadpdf/display/book/9789004433717/BP000001.pdf)）。

**3. Yavanajātaka断代需要更新，不能再把Pingree的149/150、269/270当作既定年代。** Bill M. Mak《Yavanajātaka》（2024，《Encyclopedia of Ancient History: Asia and Africa》，DOI 10.1002/9781119399919.eahaa00596）指出：
- Pingree关于149/150年希腊散文原本、269/270年Sphujidhvaja韵文化的论证，依赖末章误读的bhūtasaṃkhyā日期；新尼泊尔写本与校读不支持该日期，也没有证据证明存在一部亚历山大希腊散文原本。
- 文本提到Śaka纪元、Kushan纪元，YJ 79.15提及使用epoch 499年的Vasiṣṭha；现存直接见证包括Bhāskara 629年注《Āryabhaṭīya》及Utpala约966年《Jagaccandrikā》。
- 六世纪《Bṛhajjātaka》未提Yavanajātaka或Sphujidhvaja；Mak据此主张YJ不太可能早于《Bṛhajjātaka》，其成书更可能在**550–600年**。这是一项当代学者的断代判断，仍需与Falk 2001、Brown 2018及其他材料并列，不冒称学界完全定论。
- 《Vṛddhayavanajātaka》与YJ有约84首相同诗句，结构/格律可能表明前者更早；其年代仍未确证。YJ不应再被轻率称作“所有印度horā的唯一祖本”。
- YJ是希腊化星占知识在印度环境中被改造的作品，不是已证实的逐字翻译；其印度元素包括karma、Ayurveda、印度神祇/种姓、nakṣatra、梵文字母占等。
见[Mak 2024条目](https://www.academia.edu/118837690/_Yavanajataka_in_The_Encyclopedia_of_Ancient_History_Asia_and_Africa)，特别作者与断代段、内容段及YJ/VYJ/BJ关系段。Mak 2013的文本校勘研究见[SCIAMVS全文](https://www.sciamvs.org/files/SCIAMVS_14_059-148_Mak.pdf)。

**4. 1885年《Bṛhajjātaka》英译的希腊词说明需按梵文底本重新校读。** 已将Internet Archive item `b2488442x` 与Wellcome实物标签绑定：PDF首页可见Wellcome Library印章、条码22501499401、架号AJA.23；书名页署N. Chidambaram Iyer，Madras Foster Press，1885（[原扫描OCR首页](https://upload.wikimedia.org/wikipedia/commons/a/a9/The_Brihat_jataka_of_Varaha_Mihira_%28IA_b2488442x%29.pdf)）。这是1885年印本的具体见证，不是Varāhamihira时代的原稿。
- Iyer在第一章第8颂注释声称十二星座名中除Kulira、Antyabha外“其余显然都是希腊词”；但Bill Mak 2018《Bhaṭṭotpala and Scientific Learning in Tenth-Century Kashmir》对BJ 1.8的梵文、Utpala注释和希腊词源重新校读：诗句末尾的`antyabhaṃ`应理解为“最后一个”，星座名实际是`ittham`（字面“如此”）；Utpala另以`antyabhaṃ mīna iti`释“最后一宫为双鱼”，不能把注释词误塞回十二星座名。Kulira则是Cancer的格律替代形式；常见`karki`与希腊`karkinos`同源或借入。其余词如kriya/krios、tāvuri/tauros、jituma/didymoi、leya/leōn、pāthona/parthenos、jūka/zygon、kaurpi/skorpios、taukṣika/toxotēs、ākokera/aigokerōs、hṛdroga/hydrochoos均有希腊语对应。故Iyer的例外表至少在Antyabha处发生了词法层次混淆，Kulira也不是“与希腊传统无关”的简单反例。
- Mak指出BJ中的许多希腊化词汇并不见于YJ和Vṛddhayavanajātaka，且Varāhamihira所引的Maya、Yavana、Maṇittha、Parāśara等线索并不支持把三书简单排成一条抄袭链。词汇接触是交流证据，不自动等于某书直接抄自另一书。
见[Mak 2018论文](https://www.academia.edu/41294039/Bha%E1%B9%AD%E1%B9%ADotpala_and_Scientific_Learning_in_Tenth-Century_Kashmir)第51–54页，及Iyer扫描[第6–8页OCR](https://upload.wikimedia.org/wikipedia/commons/a/a9/The_Brihat_jataka_of_Varaha_Mihira_%28IA_b2488442x%29.pdf)。

**5. Rāśi Chakra与Jaimini的关系：1885年南印度使用说明，不是古代创制证明。** Iyer在BJ第一章第6颂后注释写道：“南印度使用的图式是Jaimini所推荐”，并排出固定星座顺序的四边形Rāśi Chakra（上排Meena、Mesha、Vrishabha、Mithuna；其余星座固定在四周）。这是1885年译者的编辑注，不是BJ梵文第6颂本身，也没有在本轮找到Jaimini原典的直接图式证据。原书第4颂把Rāśi定义为黄道360度的十二等分，第15颂又将十二宫意义从上升点起算。因此必须分开：
- 图格固定的是十二星座（每格30°），
- Lagna标识出生地/时刻的上升星座，
- 宫位从Lagna起算，不能把固定星座格直接当作固定宫位。
这与紫微斗数十二宫虽都可能画成方形十二格，但其计算对象和语义不同；视觉相似不能证明传播关系。
Iyer同一导论还记录1883年各地ayanāṃśa差异：Madras/Combaconum表列22°02′39″，Iyer自称估得20°24′15″。这只能作为19世纪末当地天文历表争议的史料，不能把他的“正确值”当现代校准基准。见[扫描第6页](https://upload.wikimedia.org/wikipedia/commons/a/a9/The_Brihat_jataka_of_Varaha_Mihira_%28IA_b2488442x%29.pdf)及[首页实物标识](https://archive.org/details/b2488442x)。

**6. 泰米尔地区18世纪命理实物群：已从零散网络文章推进到多个有馆藏号的Palm-leaf对象。** 这些是区域实践/传播证据，不是印度horoscopy的起源，也不代表每件文本都已目验原叶。
- **1754 Batticaloa**：[EAP1260/71/11《Cōtiṭa nūl—Jātaka Alaṅkāram》](https://searcharchives.bl.uk/catalog/040-004396842)，英国图书馆目录称作者V.V. Ganapathipillai、年代1754、120叶，内容涉及以数学计算进行占星。日期和作者目前是馆目著录，尚未核对卷末题记。
- **1771 Batticaloa**：[EAP1260/71/9《Mukurtta cōtiṭam》](https://searcharchives.bl.uk/catalog/040-004396840)，S. Seenipodi所作，20叶；目录称有周/月运、建屋等事项择吉，并参考Irattiṉacēkaram、caracōtimālai。
- 两者同属[Mooththathamby家族档案EAP1260/71](https://searcharchives.bl.uk/catalog/032-004396831)，23件、1701–1904，目录记载由Arayampathy/Batticaloa家族父系保存，祖父Kathirkamar曾使用部分手稿。故它们属于同一私人收藏背景，不能仅按两件对象就推导两个独立传承中心。
- 同档案内[ EAP1260/71/19 Irattiṉacēkaram残本](https://searcharchives.bl.uk/catalog/040-004396850)有128叶，开头缺失；[EAP1260/71/21同名残本](https://searcharchives.bl.uk/catalog/040-004396852)有52叶，首尾缺失。两份目录都称有周/月运、择时、Chakra形式的图、betel-leaf占法及符号图像。它们可能是同书异本/残本，但未逐叶比对，暂不合并，也不把两件算作独立文本传统。
- **Tamil University 18世纪群**：[EAP1217/1/1065 Kantar Cātaka Ārūṭam](https://searcharchives.bl.uk/catalog/040-004538853)为19叶、41数字图像，目录称101颂讨论行星位于十二Rāśi的吉凶；[EAP1217/1/513 Aṭṭaka Varkkam](https://searcharchives.bl.uk/catalog/040-004538301)为7叶，[EAP1217/1/1856同题另一件](https://searcharchives.bl.uk/catalog/040-004539644)为13叶，目录均解释为七曜加Lagna共八项、排除Rahu/Ketu，并按星体在特定Rāśi给予bindu。两件目录说明几乎相同但原机构号、长度不同，须按两件物品保留，未校验是否同文。
- [EAP1217/1/332 Aṭṭavarkka-p-palaṉ](https://searcharchives.bl.uk/catalog/040-004538120)为49叶，目录署抄手Aiykudi Kanthaswami，涉及trikoṇa、ekādhipatya、rasimāna、grahamāna、sūryabala、candrāṣṭaka、sevvāyaṣṭaka、śukraṣṭakavarga等；[EAP1217/1/534 Cōtiṭa Ariccuvaṭi](https://searcharchives.bl.uk/catalog/040-004538322)为36叶，缺13、15、27、37、38叶，涉及星宿、Rāśi、星期的时间计算。馆目将这些对象定为18世纪，均属于同一Tamil University Palm-leaf collection；应视作一个区域档案群中的多个物件，而非多条互相独立的古代源流。
- 其他待核线索：[Nallur EAP1056/14/6](https://searcharchives.bl.uk/catalog)为语言/词汇学估定18世纪、184叶；Jaffna的EAP1056/2/1为19世纪家族出生盘，目录提及Rāśi Chakra与Navāṃśa；[EAP1294/2/33](https://searcharchives.bl.uk/catalog/040-004311567)是复合束中的9叶Astrological charts子文本，图像编号10–33，抄手/地点不确定且有缺损。本轮没有取得这些EAP图像的原始高分辨率页，故不声称已目验其星盘布局或术文。

**综合判断。** 现阶段最稳妥的总框架是：印度早期nakṣatra择时底层 → 希腊化horoscopy被印度化 → 中古Tājika第二波输入 → 南印度/斯里兰卡泰米尔地区的本地手稿与择时/本命实践 → 19世纪印刷、译注及ayanāṃśa争论。每一层的年代、地理、计算对象和文本传承必须分开。它不能支持“紫微斗数直接抄袭南印度吠陀占星”的单句结论；要证明任何影响，仍须找到可定年的中介文本、相同且非通用的技术结构、可追踪的传播路线。

**NEXT与门禁。** 新24词全库请求 `15FF-R9-tamil-horoscopic-manuscripts-and-brihat-jataka-textual-layer-20261129` blob `f222a3ec416d9871aed2b625125d86ea3905cd78` 与R8 prepare脚本QUERY pin原子提交，领取后对EAP对象号、Wellcome条码/架号、Gansten/Mak DOI逐一消歧。原叶访问优先1754/1771、两份Irattiṉacēkaram及Ashtakavarga两件的页图；若图像服务仍有机器人验证/文件大小限制，不绕过、不把馆目转录冒充原叶。下一轮回到早期中文紫微史料和四柱禄命—子平分化，印度专题只作为有年代层次的比较背景。R8约4MB风险ledger发布阻障不重试同一路径；本轮不增加正式来源、不改图谱/算法/核心，transmission_impact=NONE；1499/279、59 OPEN五P0、222/222、819/581、core CLOSED、第一阶段未终验均保持不变。


### 13cr. 泰米尔手稿与Bṛhajjātaka跨文明批次的全库查重结果回收（2026-11-29）

承接13cq，不增加第二轮研究主张。精确HEAD `fcec6ae324468bba8d316733c79fd59df42f416f` 的[连续性run46237331567](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46237331567) job141266150920 success，62项遗漏测试及9项R2测试均通过；同HEAD 20项其他研究workflow success，`clean-training-system`当时仍in_progress，故不写21/21。R8候选四项门禁PASS_PREPARED_NOT_PUBLISHED，R2 request为STALE_CHECKPOINT（当前请求沿用R7 checkpoint）。

13cq请求实际日志：
```json
{"query_id":"15FF-R9-tamil-horoscopic-manuscripts-and-brihat-jataka-textual-layer-20261129","checkpoint_id":"TW-CHECKPOINT-15FF-R7-NAKAMURA-REGIONAL-CHARTS-20261127","request_blob_sha":"f222a3ec416d9871aed2b625125d86ea3905cd78","registry_manifest_blob_sha":"46a75cadb4940cf265fb302f0e911fa646d50253","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":280,"records":1499,"matching_files":0,"per_term_matching_files":{"EAP1260/71/11":0,"040-004396842":0,"Jātaka Alankāram":0,"V.V. Ganapathipillai":0,"EAP1260/71/9":0,"040-004396840":0,"S. Seenipodi":0,"EAP1260/71/19":0,"EAP1260/71/21":0,"Irattinasekaram":0,"EAP1217/1/1065":0,"040-004538853":0,"EAP1217/1/513":0,"EAP1217/1/1856":0,"EAP1217/1/332":0,"EAP1217/1/534":0,"EAP1056/14/6":0,"EAP1056/2/1":0,"EAP1294/2/33":0,"b2488442x":0,"22501499401":0,"AJA.23":0,"N. Chidambaram Iyer":0,"9789004433717":0},"hits":[],"truncated":false}
```
结果表示280个已登记文件中没有这些24个字面标识；不等于已经排除同题异名、目录异译或文本内容重复。当前不将上述候选转为正式source registry记录，因为R8待发布事务仍绑定旧manifest/状态；先保持候选证据与正式计数分离，待R8安全发布路径恢复后再统一准入。无正式来源数、分片数、图谱边或算法变化；仍为1499/279、222/222、819/581、59 OPEN五P0、core CLOSED，第一阶段不终验。


### 13cs. 元朱思本〈星命者說〉：五星與三命的並列機械邊界及版本控制（2026-11-29）

基线HEAD `b82cf66a2517fa1348d8d33956b5c23da68be470`、tree `7d25f591acfcd415a85a9ba859a73bde3ad072a1`；六权威绑定6/6，精确连续性run46237575224 success；21项Actions中20 success、clean-training-system in_progress。状态1.1587.0、1499/279、222/222、819/581、59 OPEN五P0、core CLOSED。13cr已经领取泰米尔24词全库查询，未正式准入；R8仍为候选重放非发布（约4MB ledger连接器写入限制、checkout DNS历史阻碍），不重复相同失败写法。复核既有史纲与13cm/13cp等，吴融、洪迈、刘/董争论、赵江红2023、秦光永2025、宋神秘2025、《三辰通载》题名和推官星已经调查，不将其重新计作发现。

**1. 元人作品层的交叉证据。** 赵江红2023公开参考文献第136行引朱思本《貞一齋詩文稿》卷1〈星命者說〉（江苏古籍出版社1988，第36页）。[期刊原页](https://soyj.cbpt.cnki.net/portal/journal/portal/client/paper/cb8db3223b6c46968e2b7fb97e23dcba)仅公开摘要和注释，复用旧来源，不据摘要推算完整古法。新检索[宛委別藏本转录](https://www.qiwentop.com/ji-zang/si-ku-bie-ji/zhen-yi-zhai-gao/) l960–962（标记卷上叶18–20；校注另引适园本卷一14叶）及[适园叢書本OCR](https://ctext.org/wiki.pl?chapter=443542&if=en&remap=gb)搜索摘要第1–2段。二者均为后出电子受读，不是两个元代独立证人。CText正文直接访问403；其搜索摘要有“十一宫”“十一枝”“一命”“踵次”等明显待核读法；另一转录为十二宫、十二枝、三命、躔次。保持OCR/版本异文候选，未见字形不宣布校定。

| 机械层 | 五星（转录） | 三命（转录） |
|---|---|---|
| 入参 | 太阳所在宫、出生时 | 出生年、月、日、时配干支 |
| 坐标 | 十二宫及十一曜位置 | 十干十二支 |
| 运限 | 由太阳宫与时推命纬、限；再比较星曜状态 | 节序先后定运，五行生克旺衰 |
| 可证边界 | 无明确完整推宫公式、定限表或紫微十四主星 | 无日干独尊、十神完整表、起运岁数算法或胎元取舍 |

这属于元代作者对同时流行的术式分类之受读证据：两者可能由同一术士兼营、同书汇编，不能因此认定算法等价或四柱/紫微由七政直接派生。三命术名在该段与年月日时并列，不足以用术名直接推断只有三柱；反过来也不能把四个时间字段等同成熟子平日主体系。朱氏还自述以所记数十例考查术士、质疑只宣传应验者及事后改期等做法；这属于历史批评和社会使用见闻，不是现代抽样实验或本项目预测验收。保留与作者其他文本（例如赠沈无庵序）语境差别，当前不展开预测研究。

**2. 实物、序跋和数字版本分离。** [CiNii BC10495393](https://ci.nii.ac.jp/ncid/BC10495393)明确适园丛书第7集78–79册，卷1杂著/卷2诗稿，封面称旧钞本，张钧衡1914跋，11行23字；有范梈、刘有庆、欧阳应丙1323序，虞集1325、吴全节1327、柳贯1328序。该六序为馆目所记序文年代，非当前实物抄写年，也不单独证明〈星命者说〉确切写作年月。[东京大学 BB04891843](https://ge.nii.ac.jp/ncid/BB04891843)第7集1915年著录根据第1集书扉，卷1物件4803713389、卷2物件4803713397。1914跋/1915出版著录并不必然冲突，不能拆成两个古代文本见证。[BB10095693](https://ge.nii.ac.jp/ncid/BB10095693)是故宫博物院委托商务印书馆景印宛委别藏录丛书堂钞本的书目群（实际多馆），年份仅19--，与适园丛书分开。[1988宛委别藏第106册公开影印入口](https://commons.wikimedia.org/wiki/File:宛委別藏_106_貞一齋詩文稿_(元)朱思本撰.pdf)248页8.38MB，PDF打开有页数、无文字层；p0/12/25/70四次截图均Internal Error，未目验目标叶，不算直接原页证据。另有[2002续修四库1323册](https://commons.wikimedia.org/wiki/File:續修四庫全書第1323冊.djvu)说明为宛委别藏清抄本，可能同底本后出影印，尚未核具体目标叶，不计独立投票。下一次以宛委卷上18–20、适园卷一13–14作为目标定位，先找小尺寸合法原页，不重复无效大PDF截图。

**3. 入库门禁与NEXT。** 本次仅为既有TW-OPEN-0059相关中国中间技术层补充候选证据和校勘入口。最新全库查询仍为13cr；新标识未跑完整根及分片查重，待合并查询：朱思本、貞一齋詩文稿、贞一斋诗文稿、貞一齋雜著、贞一斋杂著、星命者說、星命者说、BC10495393、BB04891843、BB10095693、4803713389、443542、1272945。已对本批正文及两史纲作字面筛查，未发现朱思本/篇名记录，但不代表全库无重复。保留R8旧manifest事务与13cr实测结果，不改现行request；待合法写入路径恢复再统一做语义去重及正式准入。无新增正式source或graph、transmission_impact=NONE，59 OPEN五P0和第一阶段未终验不变。下一步优先该篇原叶、与宋代《三辰通载》实际机械规则比较，以及宋元日主形成的可定年中间证据；避免重做已登记赵江红等文献。


### 13ct. 朱思本篇章的另一影印入口、CADAL受读复核与适园丛书馆目差异（2026-11-29）

基线 `e816803ce0ff3e52ceb7baa612edd369f822e84a` / tree `9cced6e452e27e0914f6223ea63c17eaa06922a0`，精确连续性[run46238193631](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46238193631) success，Actions 20 success、1 in_progress；同会话六权威绑定未变，五P0均保持。承13cs增量，不重记旧来源。

1. [SSID-12387888《貞一齋詩文稿》第一册PDF](https://upload.wikimedia.org/wikipedia/commons/8/80/SSID-12387888_%E8%B2%9E%E4%B8%80%E9%BD%8B%E8%A9%A9%E6%96%87%E7%A8%BF_1.pdf)本次实际打开，提取文本l9–24显示宛委別藏錄叢書堂鈔本、故宮博物院委託商務印書館景印，原書葉心高20寬14厘米；l406–432为目标篇。提取文字出现重复“推其躔次”及“日十曜”等问题，不作为原字裁决。PDF screenshot p0/40/50均因HTTP400、content length 22937041失败，未确定目标PDF页码、未直接目验封面或原叶，不能宣称图像校勘通过。SSID编号是数字索引，不是物理馆藏号。与13cs宛委影印入口可能同底本，待物件指纹确认，不能增加独立投票。
2. [识典CADAL02099906《貞一齋文》](https://www.shidianguji.com/book/CADAL02099906/chapter/1l4ai49qjpeeq)本次由实际序文下一章链接取得，l105–111明确十二宫、太阳躔次、命纬、十一曜、五星、年月日时、十干十二枝、节序和三命。与13cs法海转录及SSID提取相对，核心术名及入参一致，SSID数词与重复片段属于高疑提取差异。CADAL受读可能同属宛委影印系统，三种电子入口不等于三种古代证言。l113–119〈答族孙好谦书〉另述李淳风、袁天纲（受读作“衮天纲”）的起源看法，属于朱氏的历史归属叙述，不足以取代唐代原始证据；其“星命”泛称不能反向推定紫微或日主术法。篇章所述术士因运限阻碍族孙应试，为当时社会应用的作者见闻，不是预测有效性实测。CText本次403，东京馆目本次502；保持13cs证据范围。
3. [CiNii BC09793882](https://ci.nii.ac.jp/ncid/BC09793882)实际读l116–189，京都大学文学研究科图书馆E||Id||2 1009808DC（卷1）、1009808DD（卷2），适园丛书第9集，出版年份依据1916罗振玉丛书序，1914张钧衡跋、六篇1323–1328序、封面旧钞本、11行23字，线装两册29.3×17.5cm。13cs第7集1915著录与此次第9集1916著录均须保留各自馆目作用域；集次及著录年份差异并不能直接证明另刻、重印、改订或独立文本系谱，须取得实际书端及目标叶比对。1916序不是〈星命者说〉写作年。补足13cs未核的物件标识。
4. 机械边界：日月五星(7)+罗计紫孛(4)=11，CADAL和校订转录明确十一曜，不能将SSID提取“十曜”作为独立十曜体系；此为算术内部一致性控制，不等于原字已决。三命名称不限定三柱；节序先后指向运的计算，但未给起运换算比例、顺逆判定或日干主导规则。因此既不能用本段确认三日一年，也不能倒推出徐子平生平、师承或紫微源头。相邻〈答族孙好谦书〉所述星命历史归属，须与技术分类篇分别立证。

待查重标识追加到13cs候选队列：SSID-12387888、12387888、CADAL02099906、1l4ai49qjpeeq、BC09793882、1009808DC、1009808DD、答族孫好謙書、答族孙好谦书。完整registry查重未执行，不作无重复断言；不改13cr已完成请求及R8准备事务。保持1499来源/279分片、222/222、819/581、59 OPEN五P0、core CLOSED、transmission_impact=NONE。正式R8写入仍阻塞；本次仅候选原文/版本补证，未提高原叶等级。停止重复大PDF截图，下一步从可访问适园原叶或宋元其他可定年机械见证推进，待合格原页出现再恢复朱氏逐字裁决。


### 13cu. R8六来源原子准入与大型台账发布通道修复（2026-11-29）

R8六项限定来源经原子Git提交正式准入，正式来源1505/分片280；state 1.1588.0。此前PENDING及连接器大对象传输失败记录全部保留为历史，不再把Contents API/单次create_blob作为发布通道。通过GitHub Actions受限发布任务在checkout内重放既有门禁，单一提交写入七个权威/派生文件；同一作业再对提交后的本地HEAD及远端ref复核连续性。Matrix222/222、图819/581、59未决五P0、CLOSED不变；transmission_impact=NONE，不终验。


## 2026-12-26｜13bi—13bl方氏卷三原页前向补证

[目标页报告](TIANWEN-R1-FANG-SANCHE-VOL3-OFFICER-SEAL-FOLIO-COLLATION-20261226.md)保存同一BL15212-e.8第二份PDF的16幅衍生图，并补齐官印正文第19—27页及相邻篇段。13bi旧官印、13bj秦跨书差异、13bk梁留历日、13bl身份依赖及其追加复算全部保留，不把本轮说成初次计算。原图对应留三合／秦食神／叶沈傅官印；沈的两项官印关系仍是接读，傅乙官不在明干，曰／日及拱贵指称继续未决。本次不重开人物历日枚举、不合并秦例两组月日、不关闭风险。

## 2026-12-27｜朝鲜圆盘月序、元明命日与李书有向合表

基线 `87b7ff1748e2b8e9f29304a55b0283fdfb1060b3`，树 `8e7a5cdf0067ac23cc4eded8d5fc1f8cfd97dc1a`。14项检查通过。两表与历法校勘先存 `66fc4c80bd3d02845f32c9b7df1f27d33383185c`，树 `9abbf48b848db9dc645005f167ddf7b8c685d697`。该提交的[连续性检查](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52055549308/job/160956397596)通过。首批李书24词回执及字节说明已附[旧专题](TIANWEN-R1-LIXUZHONG-DIRECTED-HE-AND-REFERENCE-SCOPE-20261227.md)。未改原证据快照或旧准入范围。

- [朝鲜《紫微数》古7300-10圆盘](TIANWEN-R1-ZIWEISHU-CHEN-LIFE-PALACE-20261227.md)。14U、14W和15AV已认书目、图一、局数与双星，旧总检查点已按壬子七月巳时作古今比较。此次用图一九处外注与辰扇“命宮”分别复核月行和安命，说明单凭七月落亥不能区分顺逆。补[震宫小题次序及两次查询记录](TIANWEN-R1-ZIWEISHU-CHEN-LIFE-PALACE-20261227-evidence.json)。现代己亥日晚子例属作者演示。受读条件下双星同移不推出天数起宫同移。
- [周相本的天象命日与56个时刻](TIANWEN-R1-DATONG-EXACT-KE-WINDOWS-20261227.md)。11G、12PK已有子正依据；续核相邻弦望退日条件与12OW、12OX分数刻界。算术上的显示精度敏感性不改原表历史结论，不替命书确定晚子规则。
- [《李虚中命书》两表交读](TIANWEN-R1-HE-TABLES-20261227.md)。修正真合属卷下和影印幅号，保留壬午丁未夹注疑点。李表与精纪正化表同序两对、反向另两对。庚辰乙酉在两种日时顺序都可排，卷二十二原例可用冲卯排除一种。两史稿分线续订。

### 检索范围与可复核交接

原基线按 Git 树筛 docs/research 文件名、两史纲、覆盖总表及准入记录，并对 docs 下4147份指定文本（md、json、txt、csv、yml、yaml、py）作定向筛词，根647条及408个正式分片另按登记合同验读。语义消歧覆盖上述专题与相邻证据，不将筛词等同全史逐字通校。检索词族包括 LIXUZHONG、天承地禄、支干不合、壬午丁未、正化、JINGJI、ZIWEISHU、XUANSOU、JOSEON、EULHAE、壬子七月、辰宫、天驿、寅正、卯二、震宮、DATONG、SHOUSHI、日出分与刻界。

66fc4c80 的联合请求 `113b7dda7d36db2399b523d05b443d2037f8b840` 逐字段与本地结果一致，409文件、2040记录、3文件命中、未截断。根登记的历志、周相及现代数据，14U的实体和14W的解题、玄藪均为旧见证。新圆盘请求及预检逐词数见附证，须按包含该请求的精确提交验收。5个本地命中文件中14U为旧盘，15AZ《笔苑杂记》己巳时属别例，15BH唐四柱天驿与15DV慧心斋主书名命宫各属他文，藏书阁K3-437为卷二十二例已核范围。登记零命中不授权重复增源。

### 下一步

优先在可公开核读且明确身份的另一生时图上分辨“固定巳上正月”和“随时支起正月”，或核同本〈起天数〉和安命明文。没有新入口时不重复探测该阅览器。另一线优先查异本壬午丁未夹注、《五行精纪》卷四正化原叶或年日不同干的宋元例，按具体取用排除一方。乙亥字本闰月表、印年、两书承袭与晚子规则均未裁定。仍为研究候选，完整NEXT、69未决及五P0不变，2040来源、408分片、图819/581、Matrix 222/222、排盘CLOSED。没有新增正式史源、谱系边、风险关闭或算法重开。

## 2026-12-27｜壬子历日与异时歌诀，真合异文与拱座合干

固定续研父 `59cbba93b4f950226815edd5a7904923e58b23fb`，树 `e61d2df7f8796857a5a88c00193b4e5d71500e04`。六项绑定及台账恢复同前，活动状态 1.1723.0。完整 NEXT、两批次和五项 P0 复用不变。旧包[精确提交的连续性检查](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52056739407/job/160960201189)成功，14项皆过。请求 `b8f48e91f0c041941ec856259db4d5d515fa4407` 与[旧附证 dial_check.result](TIANWEN-R1-ZIWEISHU-CHEN-LIFE-PALACE-20261227-evidence.json)全字段相同，409文件、2040记录、5文件命中、未截断，逐词回执与前段消歧保留。

### 结果与限制

* [紫微旧图与六月、八月歌诀](TIANWEN-R1-ZIWEISHU-RENZI-AND-HOUR-VERSES-20261227.md)及[复算](TIANWEN-R1-ZIWEISHU-RENZI-AND-HOUR-VERSES-20261227.py)。用朝鲜与明的纪日、历史朔表作条件检验，1432可合，但1012宋历给出不唯一反例。歌诀的六月亥时能在特定读法下辨起月，不能满足五鬼并临身命。八月酉时池阁可以对上，强读命在子则不通。仍无另一张明确命宫与月时的独立旧图。
* [李书异文、《精纪》卷十八平行文与卷二十二角色](TIANWEN-R1-ZHENHE-PARALLELS-AND-ARCH-ROLES-20261227.md)、[图式](TIANWEN-R1-ZHENHE-PARALLELS-AND-ARCH-ROLES-20261227.svg)及[复算](TIANWEN-R1-ZHENHE-PARALLELS-AND-ARCH-ROLES-20261227.py)。1939年合刊第二文件另见“支干不合”，卷下真合举例与空合夹注均异。条文分布交叉；卷十八支合干、干合支另有甲／申待校。卷二十二的两个庚保留并称候选。以年、月、日三处固定夹卯条件生成1350个形式组合，49个符合筛选，4个唯一日庚。生成例不计原例。已回接紫微、八字两史稿及八字第二章第十一节。

### 查重及回执

按父树 docs 4322条路径（research 3633条）筛文件名，对其中4154份 md、txt、json、csv、yml、yaml、py 作两轮内容筛选，JSON解码；另逐项查根及全部408分片。检索含 ZIWEISHU、XUANSOU、JOSEON、WUGUI、SILLOK、壬子七月、甲子日己巳时、五鬼臨身、六月亥、八月酉、LIXUZHONG、SIZIJING、墨海金壺、06jh007404、5561、BA62766003、真合、子巳／已／丑、六／祿馬、甲／申見亥、拱門／座／坐、JINGJI、兩戊及各章ID。查[覆盖表](../TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md)、史稿、14U、14W、15AV、15CG、前案辰命、五鬼空亡、12月27日李书两案、卷三、卷十八食神、卷二十二原图及卷三十例，定位见两报告。1411永乐、1593万历同朔干命中另属别年。旧宋历1192、1430书名、商印同系列《珞琭子》、清刻另一册、卷十八他章及 K3 既存图均不重计。

[新请求](../PROJECT-REGISTRY-QUERY-R2.json) `11bf70a0de4f648dcb9bf224db0d48464e994184` 与前请求沿用 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`，verifier `51814aef28d9c49ef16bb3baf5b48db4c1da5eb0`。本地409文件2040条，4文件命中，未截断。古7300-10命中14U，1lnvyvp6o9u03命中[食神等准入](TIANWEN-15FF-R11-RETREAT-FOOD-YINGTIAN-ATTRIBUTION-BOUNDED-ADMISSION-R1.md)，CNTS-00047981911命中[韩国馆藏](TIANWEN-15FF-R11-WUXING-JINGJI-NIAN-RI-ZHUBEN-MECHANICAL-CONTROL-R1.md)与[卷30–33残本说明中的区别记录](TIANWEN-15FF-R11-JOSEON-CURRICULUM-CATALOG-CANDIDATE-R1.md)，K3-437命中前者。其余20词各零，只论登记文字。见[逐词结果及证据索引](TIANWEN-R1-ZHENHE-PARALLELS-AND-ARCH-ROLES-20261227-evidence.json)，须以包含新请求的精确提交验收。

### 后续

优先取《五行精纪》卷十八论合神／论吉神下真合至干合支同叶，核巳／已、甲／申与尾题；李书优先《墨海金壺》115册、守山阁对应刻页。检索拱座另例时保留仅日庚、夹外庚和四干无乙三个条件。紫微优先非巳时带月命原盘，或同底本五鬼叙文、歌诀及定身原叶。留意能独立分开甲子与甲戌的日支，不以历日符合代替版次。缺新入口即转独立早期术式，不再反复探测受阻网页。仍为考据候选，69未决与五P0、2040来源／408分片、Matrix 222/222、图819/581、排盘 CLOSED 均保持，无新增正式来源、谱系边、算法或预测功能。TRANSMISSION_IMPACT=NONE。

## 2026-12-27｜三种印面、五位与月令，紫微八月异时对读

续研父 `a1ba854522bfdd03b0c18f69b21f8c24c51de39e`，tree `10d6e011ca1addcd9d60d33979d88e7aca26357b`。已按 R1、工作包、R2 恢复，相关开放 PR 无同源分支变更。六权威绑定、两批次、研究焦点及完整 NEXT 不变。1.1723.0，逻辑台账 `a53d6d3c3a82767255a93e513534fd7e9e3732bf` 由分片复原。上批精确父提交14项检查成功，[连续性作业](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52061173766/job/160974297554)请求 `11bf70a0de4f648dcb9bf224db0d48464e994184` 与[上批 current_request.result](TIANWEN-R1-ZHENHE-PARALLELS-AND-ARCH-ROLES-20261227-evidence.json)逐字段一致，409文件、2040记录、4文件命中、未截断。逐词与消歧见前段。

### 交付与前向补证

- [李书夹注、合全与暗合](TIANWEN-R1-LIXUZHONG-ANNOTATION-ORDER-20261227.md)。前批缺影处现核《墨海金壺》115册60、62、65、70–71、74–76，守山阁08000350图36、41、46、57–59、66、68。卷中子巳卯申与卷下子丑卯戌同本并存，后者不能仅归因于商务排印。两件同处均甲见亥，韩国国图第四件图24见申见亥。实图与算例分栏。李书、王注、精纪区分五干合起、表序、所缺支对及外加条件。双路枚举所得四组相同，四柱与加胎模型仍不能同时容纳两种“四”。
- [卷十八重金与节月](TIANWEN-R1-JINGJI-V18-DOUBLE-HE-AND-HIDDEN-COUNTS-20261227.md)。韩本标题工作读论合神，图24–26与29–31补目标段图证。庚辰人下明刻乙酉月，另见日時、己酉合甲辰是。十一朔、两历元、明代五个庚辰年及清代、现代独立控制，明武宗实录第44册抄本图2、14核常闰两朔。时支试设，不认作传主生辰。未立真假合的通用判定。
- [八月酉时与实录纪日](TIANWEN-R1-ZIWEI-AUGUST-DATED-CONTROLS-20261227.md)。X 时柱起局与 Q 命宫纳音的两组同星交集、九年和十四年初四反差、相邻两首反查。六个纪日均有来源，时支系试配。此举增加识别方法，未获独立早期非巳时原盘。两线各入史稿，八字第二章另补同一对干支在两处承担不同柱位。
- 上述[脚本结果、图像预览指纹及全库回执](TIANWEN-R1-JINGJI-V18-DOUBLE-HE-AND-HIDDEN-COUNTS-20261227-evidence.json)按受读范围保留。无影像文件并入仓库。公开文件可从分类页进入分幅预览，单张链接失效不等于整件缺图。图序、下标、原叶三层各记，影像哈希只指所见返回图。

### 前置语义查重与本批请求

基于上述父 tree 筛选 docs 4328 路径，专题名命中1067。对4159个可读 md、json、txt、csv、yml、yaml、py 路径逐轮筛查，JSON解码；另查根647及408片1393项。第一轮暗合、紫微及版本组各命中文档80、138、69，登记11、14、8；补查重金与三奇、昌曲与纪日分别89、36文档和12、2登记；明历与合全补查2、76文档和0、6登记。组间重叠，不合计。含 XUANSOU、ZIWEISHU、古7300-10、时诗繁简、昌曲、天宜／衣／醫、SDZJ0170、世宗年与各章ID、LIXUZHONG、JINGJI、真合、四甲四未、申／甲见亥、乙酉得甲辰、重金、主旺本成、合起、三奇、KOL／CNTS、丛书号、朔日及气策。

核[覆盖表](../TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md)、史稿、[14W原图](TIANWEN-14W-XUANSOU-ORIGINAL-AND-FANG-SANCHE-R1.md)、[15AV](TIANWEN-15AV-JOSEON-EULHAE-ZIWEISHU-INSTITUTIONAL-CONTENT-AND-EDITION-FIREWALL-R1.md)、14U、15AM、15CG、双星同宫、印本合表、[珞注六处回执](TIANWEN-15FF-R11-LUOLUZI-JINGJI-SIX-LOCI-PREFLIGHT-RECEIPT-R1.md)、[卷三既登入口](TIANWEN-15FF-R11-JINGJI-V4-V5-BOUNDED-ADMISSION-R1.md)、[卷十八食神](TIANWEN-15FF-R11-RETREAT-FOOD-YINGTIAN-ATTRIBUTION-BOUNDED-ADMISSION-R1.md)及专题交叉链接。旧气策、同旬、重复干、藏禄、拱座、卷首食神、王注五位、壬子盘及池阁几何均沿用。518400命中的宋濂等属另题。新范围限本次定位的印面、分层对读和有辨别力的模型、反例。

[新请求](../PROJECT-REGISTRY-QUERY-R2.json) `e4cce6d181e3bc0d9871467a3fce5625a5011727` 沿用 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`，verifier `51814aef28d9c49ef16bb3baf5b48db4c1da5eb0`。本地409文件2040记录，6文件，未截断。CNTS号两片涉及[馆藏](TIANWEN-15FF-R11-WUXING-JINGJI-NIAN-RI-ZHUBEN-MECHANICAL-CONTROL-R1.md)本件及[另本辨别](TIANWEN-15FF-R11-JOSEON-CURRICULUM-CATALOG-CANDIDATE-R1.md)，KOL号只命中前者。1lnvyvp6o9u03 是已登食神，06jh007403-20674和SSID-11199669是珞注排本和补印，1jvzooy7dkbhh是根表同卷四化。其余18词字面为零，不说明未研究。新请求以其精确提交的远端作业对照。

### 后续

下一包优先取国图2621、06857相应抄页，分辨甲／申、五位／丑位、日时及“支辰”的断读。以同件韩本前后卷查“命宫足支”或“四甲”实排，须有位次和人字所指才改变当前结论。另寻宋元独立日干取用反例。紫微优先能同时读出命、日干支和两组星的早期异时盘或五鬼原叶。无独立新材料即转他本，不据同盘多星增加见证。正式来源2040、408片、69未决含五P0、Matrix 222/222、图819/581均保持，排盘 CLOSED，无预测、AI解盘或生产时制修改。TRANSMISSION_IMPACT=NONE。

## 2026-12-27｜同册章例、命宫补支与越南四盘的方位校读

父提交 `ee17d3f492389b78329f4d4e876a81c910980a05`，tree `b3651dba3d26da442740e2bbabf06390377ff95e`。按 R1、R2、工作包和史纲恢复，核分支、PR、六绑定、焦点、两批次、完整 NEXT。父提交14项检查均成功，[连续性 run 52066043868 job 160989775193](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52066043868/job/160989775193) 的请求 `e4cce6d181e3bc0d9871467a3fce5625a5011727` 与[上批结果](TIANWEN-R1-JINGJI-V18-DOUBLE-HE-AND-HIDDEN-COUNTS-20261227-evidence.json) current_request.result 全字段相同，409文件、2040条、6文件命中、未截断。父主检查6325项，跳过4。1.1723.0，逻辑台账 `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，全文NEXT摘要 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 核读及交付

- [两组国图抄本](TIANWEN-R1-JINGJI-NLC-V17-V18-PARALLELS-20261227.md)。2621第四册23、06857第三册40均两申，丑形不径改为五，25／42乙酉月丙戌日，26／43日時、庚、是否。06857图26章例丁亥、41乙亥兼丁见壬，同册异字可把后者定位为日取时，不与卷首年干食神混写。另对2621卷三夹注、卷四正化及进退表和题署。沿用[藏书阁119](TIANWEN-R1-JINGJI-K3437-V17-GUANYIN-ORIGINAL-FOLIO-COLLATION-20261226.md)、[进退章前算](TIANWEN-15FF-R11-JINGJI-V4-TRANSFORMED-WEALTH-AND-DAY-HOUR-DIRECTION-CONTROL-R1.md)、[两张合表](TIANWEN-R1-HE-TABLES-20261227.md)。只补影图和异文层。
- [卷二十八起命宫原页与历日](TIANWEN-R1-JINGJI-V28-PALACE-AND-HE-20261227.md)。N 66、Q 44–45、K 110–111，先分太阳当生宫与月序约法，再核太阴危至参。复用13ch、13ci的方位与[五位枚举](TIANWEN-R1-LIXUZHONG-ANNOTATION-ORDER-20261227.md)，2496行中约法可补416。四个纪日另核闰十一月及正月十九戊辰／戊戌冲突。若另从后书起宫干，按年属亥有18行达四甲，甲年四未仍0。明神宗实录卷183确有相符纪日，配时自设，无原命例认定。
- [越南四幅命图](TIANWEN-R1-TN213-CHART-COORDINATES-20261227.md)。回查[15CY](TIANWEN-15CY-VIETNAM-TN208-TN213-BOUNDED-RULE-CHART-REPLAY-R1.md) §3、6、9。由TN208图10、12独立确定局日和纸面坐标，TN213图44、45、60、61的十二星按纸格合42/48，按各自内标合1/48。三组同格反例不随统一重标改变。[匿名对照图](TIANWEN-R1-TN213-CHART-COORDINATES-20261227.svg)与TW-OPEN-0017一同保留。未取得可独立断年的早期非巳时盘。
- 两史读稿及八字第二章同步追加。见[图像指纹、重放结果及请求](TIANWEN-R1-JINGJI-V28-PALACE-AND-HE-20261227-evidence.json)。34个物件内图位、35份显示件（Q第四册44两档大小）。无原图入库，不把缩放件作为新传本。

### 前置复用与查询

筛父树 docs 4336项，首轮专题名1982、补筛2018，读可检文本4166份，JSON解码，另扫根647与408片1393条。按合全／甲见亥／带悬重金／CNTS等、命宫卯锚及月时、紫微安星与命图三组，文档114、170、288，登记8、4、33。再以NLC四个分册号与章子厚、起身与危参，太阳躔次、宫式、四柱及朝鲜纪日，TN213等复查，文档28、13、25，登记3、0、3。最后按近邻章号、万历、宫干和0017补查107份、5登记。分组有交叠。另查卷180–183链接号，零字面命中不证明独立性。核[覆盖表](../TIANWEN-DUAL-HISTORY-COVERAGE-ATLAS-R1.md)、[八字纲](../TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md)、[紫微纲](../TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md)、15R与15CY、15CG两册定位、[互取旧案](TIANWEN-15FF-R11-WUXING-JINGJI-NIAN-RI-ZHUBEN-MECHANICAL-CONTROL-R1.md)、[五位与干头支第六](TIANWEN-15FF-R11-DONGXUAN-FIVE-INPUT-THREE-HE-R1.md)及以下来源与准入记录。登记过的物件、已算输入不重复计。

[24词请求](../PROJECT-REGISTRY-QUERY-R2.json) `ab8d4d1b5eb1bcfb945045e93695820bed3b3c12`，检查点 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`，verifier `51814aef28d9c49ef16bb3baf5b48db4c1da5eb0`。本地409文件2040条，8文件命中，未截断。消歧如下。

- 209417／114453复用[15CG](TIANWEN-15CG-WUXING-JINGJI-18-FOOD-SPIRIT-REFERENCE-STEM-R1.md)卷首，114503 复用14U卷32，不重复物件。CNTS号在韩藏目录及另一残本说明中出现，47968483未用于本次影校。
- 卷十八号是[退神与食神限域准入](TIANWEN-15FF-R11-RETREAT-FOOD-YINGTIAN-ATTRIBUTION-BOUNDED-ADMISSION-R1.md)，卷三号是[月干参照](TIANWEN-15FF-R11-JINGJI-XUBIJING-BAOWENTANG-COMBINED-CANDIDATE-R1.md)，卷二十八号是[金锁关](TIANWEN-15FF-R11-JINGJI-V24-V26-V28-V29-V30-RELATIVE-ANCHOR-CANDIDATE-R1.md)。本次分别取后段、同幅夹注、早于金锁关的命身段。
- TN208与TN213复用[15R](TIANWEN-15R-VIETNAM-THANGNGHIEM-TN208-TN213-MANUAL-CHART-COPY-AND-PAGEBOUNDARY-R1.md)同一分片中的两物件和收藏群。无早期定年、师承或刻绘性质升级。逐词及文件 blob 见上附 JSON。本地预演等本提交精确 CI 回执再比。

### 后续

下一包先核精确作业，再以卷十八「甲中有寅」与「申見亥」分查早期同句带解者，优先带年、胎、月、日、时、命宫明标的原例。若只有同书翻印，回归独立宋元日干操作与命宫过宫界线的实例，不扩大假设枚举。紫微先查同起点可辨天府、太阴的另一盘与独立早期异时盘，尤其另有年干、命宫干支和明确日子的图，分清层次再讨论异法。无新增正式来源或传承边，不改六权威、软件、算法及既有风险状态。Matrix 222/222，图谱819/581，69 OPEN含五P0，core CLOSED，TRANSMISSION_IMPACT=NONE，非终验。

## 2026-12-27｜晏相历日、五位四甲、日干取官与胜严寺异盘复核

父提交 `4db6f3978418465824bfe27a4f08327b6f4268d3`，tree `9f9aa65db92356a334c724ca1fa3a0fa265320ba`。按 R1、R2 及持续工作包核分支、PR、六绑定、焦点、两批次及完整 NEXT。父提交14项检查成功。[连续性运行52073680252，作业161014040543](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52073680252/job/161014040543) 的请求 `ab8d4d1b5eb1bcfb945045e93695820bed3b3c12` 与[上次记录](TIANWEN-R1-JINGJI-V28-PALACE-AND-HE-20261227-evidence.json) current_request.result 全字段相同，409文件、2040条、8文件命中、未截断。[父版主检查](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52073680314/job/161014040917)运行6325项，跳过4。逻辑台账 `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，完整 NEXT SHA-256 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 本次判别

- [《五行精纪》卷十一与亥年四甲](TIANWEN-R1-JINGJI-V11-YAN-AND-FOUR-JIA-20261227.md)。N13–15、Q54–56、K152–156，乙卯和己卯均有图面依据。淳化二年两朔独立约束日差295，首尾296。若限宋历辛卯年，五年中仅此年有闰二月。晏殊是待核具名候选。试用王注三百日，万历十五年二月初五添宫只三甲，三月十五戌时不添宫已有四甲。实录仅证纪日。四未及实际格文取位未裁。
- [徐题署注本的水木异文与取官四案](TIANWEN-R1-LUOLUZI-XU-WOOD-WATER-20261227.md)。核四路30幅含旧W164，两守山及墨海上卷水字可见。下卷戊寅年甲申日案明取甲，另有年日同干和换参照案。不以清代传本数量断宋元。
- [明刊子遥巳、六乙鼠贵与羊击猪蛇](TIANWEN-R1-YUANHAI-ZI-YAO-SI-AND-LIUYI-20261227.md)。核13幅和14行柱式。六乙曹例已有年巳，日文再版本题有子中癸合巳中戊。格论、时断和相邻题各守原句。两种署《鬼谷遗文》的网页未得独立底本，申见亥、甲见亥继续两存。
- [胜严寺星组偏移、内缘及昌曲](TIANWEN-R1-TN213-XIAOXIAN-AND-OFFSETS-20261227.md)与[匿名对照图](TIANWEN-R1-TN213-XIAOXIAN-AND-OFFSETS-20261227.svg)。TN213 第59、61幅同见两对异常同宫，分别要求天府后逆、顺移一格。内缘试按小限分解，合并疑似同一输入后14组首格合14、按男女定方向合12。第61幅命身与昌曲时支无交，第60幅定局两难。TN208 第4幅仍未取得。31份显示件指纹含旧图，无人名和个人全盘入库。
- 两史纲、两读稿、八字第二章及相关旧校追加后证。见[全套重放、分项指纹与请求](TIANWEN-R1-JINGJI-V11-YAN-AND-FOUR-JIA-20261227-evidence.json)。普通与优化模式重放四个脚本，复核图上每格星名和两行位置。缩图、旧幅与旧算不增物件。研究候选，1.1723.0、根647及408分片1393、Matrix 222/222、图谱819/581、69未决及五P0均不变。TRANSMISSION_IMPACT=NONE，核心 CLOSED，阶段不终验。

### 前置查重与本批核验

父树 docs 共4343路径。依文件名和主题筛2100，补筛2113。查4172份文本，能解析的 JSON 解码，另查全体登记。暗合／四未与卷册号、推胎／取宫、越南盘组各中180、61、58篇及27、1、3条。再查晏相／淳化／三百日、万历十四十五年、册与章号，各中11、8、112篇及0、0、28条。补查四甲各柱、实录具体章号与晏公碑等中25、3篇及1、0条。各组有交集。详见各专题内的复用路径。卷十一旧日时表、12月4日的合日同余试算、HPA-BAZI-010及上批六位计数均保留。核两史纲、双史覆盖表和相关准入回执。未将旧版已核位置重复报新。

[24词请求](../PROJECT-REGISTRY-QUERY-R2.json) `16c5f07781d16fc97347f4d350e13cb44f5960de`，检查点 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`。本地预查409文件2040记录，命中11片，未截断。精确提交后另对照 Actions。逐片检查的结果如下。

- [卷十一原登记](TIANWEN-15FF-R11-JINGJI-DAYHOUR-MONTH-CANDIDATE-SHARD-R1.json)与[日时局部异文](TIANWEN-15FF-R11-DAOZANG-JINGJI-DAY-STEM-CANDIDATE-SHARD-R1.json)为同一章前部和册目。[韩国馆藏](TIANWEN-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-SOURCE-SHARD-R1.json)复用同一物件。[朝鲜课程](TIANWEN-15FF-R11-JOSEON-CURRICULUM-CATALOG-SOURCE-SHARD-R1.json)另一卷30–33残本说明中提及本号。
- [14T](TIANWEN-14T-CHUOGENG-YUANHAI-SOURCE-SHARD-R1.json)、[14U](TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json)、[蜀地遥象](TIANWEN-15FF-R11-SHUDI-YAOXIANG-SOURCE-SHARD-R1.json)及[日主](TIANWEN-15FF-R11-YUANHAI-DAY-MASTER-SOURCE-SHARD-R1.json)四片涉及06593本、同组版式或参照。210317在[直道录](TIANWEN-15FF-R11-ZHIDAOLU-RECEIVED-AND-EDITION-SOURCE-SHARD-R1.json)为 BA86210317 的尾数。“四甲”在[商舶书目](TIANWEN-15P-ZIWEI-JOSEON-EDO-SOURCE-SHARD-R1.json)为宝历四甲戌年，均不相干。
- TN208及TN213复用[15R](TIANWEN-15R-VIETNAM-THANGNGHIEM-TN208-TN213-SOURCE-SHARD-R1.json)三条。正文限定图次，分册与数字幅、日期与绘制年代分开。

### 后续

下一包先核本次精确运行。紫微优先另找独立安星图或同金四初八、火六廿八的命图，检验天府之后的星序及小限方向。八字优先找以明文点出“主”的早期具例，逐句区分起算干、支中所取和回指。仅在有独立生日依据或实际数位实例时重开晏氏、四甲专题。保留既有未决、上下文恢复约定及阶段边界。

## 2026-12-27｜从两组异文到取干依据，从同局同日到星位反例

父版 `b2609699fca1969b2cd2bbe76274431c342bc59c`，tree `06b022efa204e14baf9b82c22c5e267a20200d41`。父版精确14/14，连续性 [52078820439](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52078820439) job 161030440401 的11片结果与上轮请求逐字段一致，主CI [52078820513](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52078820513) job 161030440619，6325项、4跳过，两项烟测均成功。上批11片的语义归属见前段。执行环境断开后重新取回同一父树，重建逻辑台账5792865字节，Git blob `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，重验六绑定、完整NEXT及分片。完整NEXT的UTF-8 SHA-256仍为 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 证据与反证

- [《渊海子平》卷二、卷五及徐注夹禄](TIANWEN-R1-YUANHAI-GONGGUI-AND-XU-JIALU-20261227.md)。格下注取日干，例表两命的年月干都取不到夹位丑，日时同干另靠明文区分。两组六式共同四项，卷二均夹正官、卷五均合日干天乙。仅用同干兼天乙恰得六项却换掉一项。壬戌壬子与甲寅甲子对读，统一改用翌日干失去后例。未裁改字或换日。
- [《三命指迷赋》天乙与柱标](TIANWEN-R1-ZHIMIFU-TIANYI-DUHUAZHAI-20261227.md)。三处贵字限1939印本，己未与乙未共有天乙，唯年纳音和壬申月分别支持己。清刊两月柱标与日柱换读分存。
- [《紫微斗数方书》格文和安星表](TIANWEN-R1-FANGSHU-SUN-MOON-CHANGQU-20261227.md)。限丙辛、太阴与昌曲同宫及日月正对命宫，三月卯酉两时共同日仅廿一。文星暗拱只忌命宫时可留15/40，兼忌对宫全失。格文适用宫位未定。没有新增历史出生例。
- [胜严寺同火六廿八两盘](TIANWEN-R1-TN213-SAME-DAY-CONTROL-AND-TIANJIANG-20261227.md)。10＋11与59同局同日仍有五颗可比后段星差一宫，16＋17同起点对照61。另查巨门天梁间的將字，不回填太阴或天相。未年阴女内缘也分两向。保留装次与书写层。
- [四个脚本的结果、显示件与查重请求](TIANWEN-R1-YUANHAI-GONGGUI-AND-XU-JIALU-20261227-evidence.json)。两图按手录值逐格校核。Python 标准与优化模式比较。两史纲、读稿、八字第二章及前稿作后证追加。研究候选，状态1.1723.0、Matrix 222/222、图谱819/581、69 OPEN及五P0、两批次与六权威不变。TRANSMISSION_IMPACT=NONE。确定性排盘 CLOSED，阶段不终验。

### 前置查重与请求

父版4353条路径，4181份正文含JSON解码。专题、两史纲、在库物件及相关准入回执的范围见四篇。根647条及408分片1393条均查。[本次24词](../PROJECT-REGISTRY-QUERY-R2.json) blob `af34a3344144741f39db2ffcdf4d487908abebb6`，检查点 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`。本地 request 与按父版重新逐片取回校验的结果一致，409文件2040记录、8文件命中、未截断。承载提交另核精确CI。按文件归属如下。

- 根登记为韩国馆藏 CNTS-00047996572。15R为越南捐赠和两册。各自复用。
- 14T为两地《京臺》馆目，14U仅引用06593段号。SHUDI-YAOXIANG为另馆平图著录。YUANHAI-DAY-MASTER包括149610及辅助电子文本，留足正文与馆目差别。
- ZHIMIFU为1939排印及NDL书目。ZHIDAOLU仅为BA86210317内的210317数字重合，与国图册无关。

### 后续

先核承载提交的连续性请求、主CI与全部适用检查。紫微优先补同金四初八命盘或具有明确圈名、方向和图诀的另本，区分第61幅起点、后段偏移与内缘书写层。八字转早期异本或具名实案，优先找日时异干又明确起算柱、能区分逐柱标记的原例。仅见同文重印不再扩列。保留全部未决、研究阶段与用户的上下文恢复约定。

## 2026-12-27｜命例中的取干依据与命图里的方向

父版 `fbb2fcb1ac43ffe570d35c48096bf00f719670ee`，tree `8318ea84108d68eb57904c1e1e09b15affbde55a`。精确14/14，连续性 [52085077969](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52085077969) job 161050566303 的8文件命中结果与上轮记录逐字段一致。主CI [52085078059](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52085078059) job 161050566275，6325项、4跳过，另两项烟测通过。上批请求、校验程序、检查点、逐词计数及完整范围见[父版回执](TIANWEN-R1-YUANHAI-GONGGUI-AND-XU-JIALU-20261227-evidence.json)的 current_request。逻辑台账5792865字节，blob `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，完整NEXT的UTF-8 SHA-256 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 正文与复算

- [四家注卷三与精纪卷十五、十七](TIANWEN-R1-LUOLUZI-LUMA-TANG-AND-JIALU-20261227.md)。同一禄支未必同柱。三本引文见生日、五子，三注本见生月、丙子。四55唐公壬子与壬午并见，冬至试窗五年不能唯一选读。四56戊寅合时干却失夹位。
- [飞马三例与欧阳永叔生日](TIANWEN-R1-JINGJI-STEM-REFERENCE-CONTROLS-20261227.md)。国图2621有小字丁未月，不能把电子层漏字归给书影。采用乙未朔时，初七、廿二都可复现三条件，限辰日只余廿二。萧例以申位排除亥位另解。
- [韩藏方书和南阳堂本](TIANWEN-R1-ZIWEI-RINGS-AND-DIRECTION-CONTROLS-20261227.md)。点名卯未巳反求亥。若连读甲子至己丑，顺亥逆酉。七杀同坐与会照、男女限岁起法及流昌曲另核，分项不等同一人遍历。
- [胜严寺昌空同格与天贵退宫](TIANWEN-R1-TN213-JINSI-AND-COUNTERCHECKS-20261227.md)。十二时下昌曲与劫空两组的支序奇偶相反。61同格若读对就不能共用一时。40、45合逆数折返，61天贵午暂合逆数再减一，保留读字疑问。59、61三处化字随星名实格。
- [四份复算、书影索引和查重记录](TIANWEN-R1-LUOLUZI-LUMA-TANG-AND-JIALU-20261227-evidence.json)。两图按格验值，四脚本以普通、优化两种模式运行，史稿、史纲、八字第二章及旧专题仅前向追加。候选不升级，状态1.1723.0、Matrix 222/222、图谱819/581、69 OPEN及五P0、两批次和六权威保持。TRANSMISSION_IMPACT=NONE。确定性排盘 CLOSED，研究阶段未终验。

### 查重与下一步

父版4364条 docs 路径，其中3675条在 research，4190份正文含解码JSON。分别复用目录、原登记、准入回执和专题，详见各文。[24词请求](../PROJECT-REGISTRY-QUERY-R2.json) blob `81edd06b1cc62589cf259afee83b5bd9e3f648e5`，检查点 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`。逐一比对父树及清单的文件哈希并独立复扫，与本地 request 结果全等，根647条加408片1393条，409文件2040记录，9文件命中未截断。承载提交另核精确CI。

- 根登记中的 CNTS-00047996572 为本次《方书》。流曲另命中王亭之的现代资料，乙未朔另命中洪武十七年，均不移入古例。15R为胜严寺两册及捐赠记录。
- 15CG 114453原系卷十八，HORSE为卷十六受读。KOREAN-HOLDINGS有韩藏第三册所属馆号，JOSEON-CURRICULUM是另一馆号附注提及。各篇按幅定位。
- LUOLUZI-EDITION为墨海与守山，WEIZHAI-LUOLUZI为第一册与卷一，SIX-LOCI为卷三等旧受读。没有把同物件读到新栏写成新来源。

先复核承载提交。八字优先找有明文起算、又可由独立历日判别的早期命例，另查景德四年六月朔和交节证据，区分命书月柱和传记日期。紫微优先有圈名、性别、行向与岁数的独立限图，检验同宫与会照。保留金四初八第二图、61字形和书写层等缺口。仅同文重印不扩列。

## 2026-12-27｜从哀册核生年六月，从宫位和月字反查行限

父版 `1bcb187841c26e0d67189fc78bcc2082f4c50219`，tree `28980f351957a486f6bfec2e754c19ede868d87e`。精确14/14，连续性 [52090587231](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52090587231) job 161068204736，9文件命中，完整请求结果与[前批回执](TIANWEN-R1-LUOLUZI-LUMA-TANG-AND-JIALU-20261227-evidence.json)逐字段一致。主CI [52090587309](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52090587309) job 161068205481，6325项、4跳过、两项烟测通过。逻辑台账5792865字节，blob `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，完整NEXT的UTF-8 SHA-256 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 读稿和校验

- [景德与景祐的两个六月](TIANWEN-R1-OUYANG-TWO-SIXTH-MONTHS-20261227.md)。哀册直书乙未朔。乙丑诏如系本年，则五月、闰五月、六月为30、29、30。撤去诏仍定六月。日记庆生戊辰另合景祐六月二十一。两历日期分列，四月十五、十六分存。
- [仪天气策和立秋](TIANWEN-R1-JINGDE-YITIAN-AUTUMN-CONTROL-20261227.md)。岁周、气盈、候率支持2207，保留书影3207。两读均排除丙辰在丁未节月。初七只合飞马三条件和丁未节月，不合辰日。按民月直配的二十二是条件解。
- [卷六水二局与行限](TIANWEN-R1-ZIWEI-LIMIT-CHART-CONTROLS-20261227.md)。项羽、刘伶两条三十二岁命例，按守命星和邻宫首段反求，容许一、二岁。子路大、小限位置分辨行向。端木赐仍有冲突。
- [胜严寺的十年数、内缘支字和月标](TIANWEN-R1-VIETNAM-LIMIT-AND-ANNULAR-READINGS-20261227.md)。四图首数在命。37遮正月仍只合卯逆，42遮正月有卯顺、巳逆两解。59、60反例仍保留。两地各自检验。
- [证据回执](TIANWEN-R1-OUYANG-TWO-SIXTH-MONTHS-20261227-evidence.json)。四份脚本普通与优化模式输出全等，两图按格核验。两史稿、两史纲、八字第二章及相关旧专题前向追加。阶段二候选，不是研究终验。状态1.1723.0、Matrix 222/222、图谱819/581、69 OPEN及五P0、两批次和六权威保持。TRANSMISSION_IMPACT=NONE。确定性排盘 CLOSED。

### 查重与下一步

父版4375条 docs 路径，research 3686，4199件正文含解码 JSON。按载体、异名、原登记、准入材料、旧题与正文交叉查重，各文列范围。[24词请求](../PROJECT-REGISTRY-QUERY-R2.json) blob `7f1fc76bea1881053bcad91e032e1e6001d76093`，检查点 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest `7fa8684691091a65f22b9e285921e0ed49002899`。对父树逐一校验登记文件和清单散列，独立复扫与 request 输出全等。根647条和408片1393条，共409文件2040记录，2文件命中未截断。根表 SDZJ0170 是同书早夜子与四化等旧定位，乙未朔属洪武异事。15R 命中 TN213、TN208 与捐赠。未命中仅限本次字面请求。不得把同一书另读数行当新增来源。

先核承载提交的远端精确CI、连续性完整请求、六绑定和主测试。八字找同书有外部历证、跨节后仍可判月的命例，另核周函、会要异日，不靠格局改生辰。紫微优先核卷六端木赐、项羽、刘伶原图及能分开一二岁起的水局例。胜严寺查同时标出年、月、圈名且命宫与内缘目标分离的图，复看59、60和金四初八反证。供后续核查，未将新假设写入正式规则。

## 2026-12-27｜王黼十一月初二与水二局五十一岁

父版 `ae56214409dab37d78dd579403d0e9161bb50b96`，tree `b01dc12925f9ccf84e860459eb8773831193fb82`。精确14/14，连续性 [52094864644](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52094864644) job 161081982097，2文件命中，完整请求结果与[前批回执](TIANWEN-R1-OUYANG-TWO-SIXTH-MONTHS-20261227-evidence.json)逐字段一致。主CI [52094864876](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/52094864876) job 161081982327，6325项、4跳过、两项烟测通过。逻辑台账5792865字节，blob `a53d6d3c3a82767255a93e513534fd7e9e3732bf`，完整NEXT的UTF-8 SHA-256 `32364fb10d47fa13b95f8052127514f11b34a278b484e0af7aab5a4ea48eca3d`。

### 史稿与证据

- [十一月与乙亥](TIANWEN-R1-WANG-FU-CALENDAR-MONTH-AND-BIRTH-NOTICE-20261227.md)。两卷四柱互校。《鸡肋编》具名生日接《长编》三朔，民用十月无丙寅。两种试算均未交大雪，奉元官历和章、將异字待核。吕、章另校。
- [日时、用事、推节和折龄](TIANWEN-R1-JINGJI-MONTH-TERMS-AND-QI-20261227.md)。卷十二16项15组日时，一处却申与甲申冲突单列。卷三十三三件图均为十二月，订正旧网页十月读法的证据范围。
- [伤使定位、起岁与反例](TIANWEN-R1-ZIWEI-V6-LIMIT-AND-READING-AUDIT-20261227.md)。孔图六十二辨顺逆。卷六五十一与三十二岁相交只留邻宫二岁，马赵相斥。五篇新增命例本轮据转录，缺原图。
- [第53幅年栏和内圈](TIANWEN-R1-TN213-ANNUAL-RINGS-AND-COUNTEREXAMPLES-20261227.md)。若前后相属，三十三小限到命，二十一与四十五亦然。第39幅须看中途。末三图两法三十六格不分。
- [证据回执](TIANWEN-R1-WANG-FU-CALENDAR-MONTH-AND-BIRTH-NOTICE-20261227-evidence.json)。四脚本普通及优化模式、两图与六绑定校验。两史稿、两史纲、八字第二章及旧专题前向追加。阶段二候选，状态1.1723.0，69 OPEN，登记与产品不变，TRANSMISSION_IMPACT=NONE。

### 查重与后续

父版 docs 4386，research 3697。正文4235件含解码 JSON。各专题列举题名、物件、异写、正文、准入与旧登记查重范围。[24词请求](../PROJECT-REGISTRY-QUERY-R2.json) blob `b2ffd1c2bca914dd3c6fdbb13ec83be70d684724`。409文件2040条，根表 SDZJ0170、胜严寺片 TN213、精纪月日时片 114407 各一文件，共3，未截断。完整结果及实现见回执。

先核承载提交精确 CI、完整新请求、六绑定及主测试。八字优先找同引书节已过而新朔未到的反向例、庄绰名单同组异书生辰与奉元历注日，欧阳周函及会要底页保留。紫微找赵普寅卯、杭宽羊使与端木卯未的直接图证。越南找非丑辰未戌年、有年题圈名且小限离命的图，另核年栏批语归属。各线独立，缺图不补绘为古本。

## 2026-12-28｜目录双行与洞微飞限的判别岁标

[国图17623原页及三十卷题对读](TIANWEN-R1-XINGXUE-SHAO-P74-P75-AND-JUAN-CONCORDANCE-20261228.md)补正八卷断读，卷二十二三辰题反证严格等拆。[洞微飞限复核](TIANWEN-R1-DONGWEI-FEIXIAN-TABLE-AND-CATALOG-20261228.md)承接本文件旧77槽重放及13ZX，修正目录误用，补图三、图四、表三、卷七四路对读，附数据、脚本与对照图。第一查询见 [955fa408](https://github.com/chinaneedM/ziwei-bazi-model/commit/955fa408b6d11127059569fd0964d1e68b5c0da8) 连续性任务。第二查询请求 `6fdc28e5baf41f9b5850daf2337c19cb63b5cb75`，核验本提交完整结果后沿用。状态1.1723.0，未改登记、台账、图谱、生产及权限。TRANSMISSION_IMPACT=NONE。

下一步若取得明刊优先按“飞限详说”定位表尾，黑水城原文先查44、59与两组三合次序。同一清抄目录的八卷问题不再重复检索。原完整 NEXT 与前批各线保持，继续独立早期紫微命图或印证宋元日干参照的异书命例。

## 2026-12-28｜卷十节气与月名并存，晁、朱两侧待检

父版 `eca99ba76cc2bd5340b2b3fe5179bde1a69a04be`，tree `6362f979acbc1d15bde33e0518c4eee338341097`。核对上包第二请求与实际命中两片 DONGWEI-SANCHEN-RECEIVED、SANCHEN-GUANKU-XINGPING，409文件2040条，未截断，14项通过。沿用旧结论，不增源。

[卷十跨月校读](TIANWEN-R1-JINGJI-SPRING-QI-BEFORE-NEW-MOON-20261228.md)复用藏书阁第二册图89–90，分出“末”字、中／終及“廣錄”署名疑字。标题与正文对应范围见文。以当前树按 JINGJI V10/V26、K3437、MONTH、GUANGLU、JILEIBIAN、WANGFU、CHAO QIANZHI、ZHUMIAN、WANGSHEN 等题名及中繁简异名筛查。核八字史纲、双史图、母稿、既存批次与 15CP 晁补之后序及来源片、KINSHIP-CROSS-TEXT 与 V24-V26-V28-V29-V30 准入段、WUXING-JINGJI-KOREAN-HOLDINGS 的局部补证及旧图、卷十二、王黼历日、欧阳、鸡肋编版本地图与候选片。晁谦之后序并非生年；卷二十六父母表已覆盖同段；K3 既有图只扩校读范围，均不作新物件。请求 `tianwen-jingji-guanglu-cross-month-chao-zhu-and-calendar-witnesses-20261228` 同批送查，回执及新增范围待核。

下一步分核晁氏命例与墓志、生岁反证、观天历“加二”及两朔；庄绰名单朱勔、张邦昌同日时误接及节朔反向控制；独立紫微图证继续，完整 NEXT、既有未决及五 P0 保留。无正式准入、传承边、生产或权威统计变动。TRANSMISSION_IMPACT=NONE。

## 2026-12-28｜晁氏月柱、郊礼冬至与年日参照

[晁谦之命例与庄绰名单](TIANWEN-R1-CHAO-ZHU-SONG-MONTH-CONTROLS-20261228.md) · [原图及回执](TIANWEN-R1-CHAO-ZHU-SONG-MONTH-CONTROLS-20261228-evidence.json) · [复算](TIANWEN-R1-CHAO-ZHU-SONG-MONTH-CONTROLS-20261228.py)。承上一个提交 `6576906c927094e363b2e7954acdae00bb326b98`，树 `0bad674ccaa2edde31f9c978be9650de74932a55`，14/14。请求 `6a7b5641d6d8c0f24a4fea47da20d32f152815ca`，run 52255290300，job 161595830104，五片五条的既有范围见文末。06857 二28–29“末”旁补与“並廣錄”，2621 二70–71定位，恬裕斋四27、2621五49各见庚申日及广录。年支起亡神与日干配时分别检验，1097条件盘不能独立证生年。90609 图76–78与《集成》影面保留“每年加二”，1098冬至实录排除照字面两步。朱勔有反向历日缺独立月柱，张邦昌与1141同柱对照无节朔辨别力。

承前题名、母稿及全库查重，另筛 GUANTIAN、ZHANG-BANGCHANG、WANGSHEN、YUANSHUSHAN、MINGPU、章号及卷册，重读 15U/V/W、13ZK 日本香草社不同《命譜》、旧卷三四、十八、真合、假合与化气对照。不计同段受读、摄影替身、重算王黼为新增。补查 `tianwen-guantian-annual-step-chao-two-manuscripts-zhang-witness-control-20261228` 随本提交，待核。下一步核《袁氏命谱》两辛夹丙、两庚夹乙对读，查《通会》名题和争合条件，勿倒署宋人。另续紫微同名命图与越南年栏，旧 NEXT、五P0与未决全保留。无生产、授权或正式登记变化。TRANSMISSION_IMPACT=NONE。

### 2026-12-28｜15FF-R11　张例名题与两辛一丙

[校读](TIANWEN-R1-ZHANG-YUAN-SHEN-HE-HUA-AND-ATTRIBUTION-20261228.md) · [原图索引和回执](TIANWEN-R1-ZHANG-YUAN-SHEN-HE-HUA-AND-ATTRIBUTION-20261228-evidence.json) · [示意图](TIANWEN-R1-ZHANG-YUAN-SHEN-HE-HUA-AND-ATTRIBUTION-20261228.svg) · [复算](TIANWEN-R1-ZHANG-YUAN-SHEN-HE-HUA-AND-ATTRIBUTION-20261228.py)。基线 `71558fe36053cec0fce8a22970093a5984a4bef7`，树 `e179ad117d794069176855c9fe5baf57d852175d`，14/14。请求50a8989429f0ce77d2cfe7b9d3ea19d9b63851f2，run 52257912148 / job 161604396230，三片四条逐一对回，前批七条缩图字段后缀前向勘误。筛 ZHENQUAN、YUANSHUSHAN、SHENFENG、HUAQI、ZHENGHE、DUHE、V20/QINGCHI、JIAHE、ZHENHE、卷三四十八、双史稿与同义题，保留馆目、相神、通根、拱座、序跋和历日旧结论的限界。不以版面重读另增书数。补检 `tianwen-zhang-zhenghe-shen-yuan-hua-fang-li-illustration-20261228` 随批待核。

32幅复核，12组两遁自洽。辛酉丙申无署名，张学士在下题。袁书两例、沈说隔位、《通会》支中取丙及正偏分层。《神峰》李例从火与袁引化木相异。未决早刊和袁据本、历代名人生卒录对应页。下一步回到紫微 TN213 年栏与同盘取星的反例，分开核明确标小限与仅列星名，勿预定整圈。维持全部 NEXT、五P0、证据准入及生产边界。TRANSMISSION_IMPACT=NONE。

### 2026-12-28｜15FF-R11　TN213年栏、星名及明题例图

[图校](TIANWEN-R1-TN213-XIAOXIAN-STAR-TEST-AND-ANNUAL-CAPTIONS-20261228.md) · [方盘](TIANWEN-R1-TN213-XIAOXIAN-STAR-TEST-AND-ANNUAL-CAPTIONS-20261228.svg) · [图录及回执](TIANWEN-R1-TN213-XIAOXIAN-STAR-TEST-AND-ANNUAL-CAPTIONS-20261228-evidence.json) · [复算](TIANWEN-R1-TN213-XIAOXIAN-STAR-TEST-AND-ANNUAL-CAPTIONS-20261228.py)。基线 `cd79de7b35ab7c6899bad1ab0e70d3d5c178931c`，树 `d40790ea22121a15c6b18ff7593cbb1ced2c3a17`，14/14。请求 d9f9c42b5faa5016f8ad590adcf30be7c6d2c6a4，run 52260787189、job 161613830635，8片5个本体与3个交叉参照。前查 TN213/208、TNVNPF、VIETNAM、THAI-THU、TAN-BIEN、XIAOXIAN、FANGSHU、KOL、年栏与小限。复用15幅、14P旧序和馆目、15CY与方书及12月27日盘格、两半、起月旧案。请求 `tianwen-tn213-annual-captions-and-star-positions-20261228` 随批待核。

54酉栏小限候接贪狼，配盘则五处全异。57逆排14/16，巨门与太阳不在所到格，合栏并取三合后方向不再可辨。现代《新编》两例明题，己未男另书文字可判方向，不能替59–61定性。下接《新编》10.4与Anh Việt第261篇、Vũ Đức Huynh月日时分歧，核原例与TN213月注，保留原件、五P0、完整NEXT及生产门禁。TRANSMISSION_IMPACT=NONE。

### 2026-12-28　小限、年支与流月起点

[三种月法和两种日向](TIANWEN-R1-DOUJUN-XIAOXIAN-SAME-DATE-DIFFERENT-STARTS-20261228.md) · [三处抄注及日文两表](TIANWEN-R1-DOUJUN-XIAOXIAN-SAME-DATE-DIFFERENT-STARTS-20261228-evidence.json) · [复算](TIANWEN-R1-DOUJUN-XIAOXIAN-SAME-DATE-DIFFERENT-STARTS-20261228.py) · [同宫路径](TIANWEN-R1-DOUJUN-XIAOXIAN-SAME-DATE-DIFFERENT-STARTS-20261228.svg)。

父 `32ca934f0876921b274b8fb7d12bd3f02e786892`，树 `4569f73630d0d4ce8b1e2b544f303f2a25eb635c`，14/14。上批请求 e39a78a8700e1fa758d7b6a470a717f9310bc43c，run 52263343123，job 161622339011，409文件2040条，两文件未截断，根登记与14P三项均核 blob 与条目。本批预查 TN208/213、14P、第253/261篇、小限、流日、斗君、Jielan和两表，复用已取页，按本次明确题号、条文、表格和可分性补证。请求 `tianwen-annual-start-vietnam-month-day-hour-and-japan-lookup-20261228` 随批待核。

小限起同逆顺字不保证等于本支起。四月辰时例两解在辰相遇，三月对照可拆。Vũ 逆日顺时与时例三字冲突、日表男酉重亥缺分记。下一步核39盘心与岁星、小字是否同层、42历日条件，另以有时分的中文明例检查日时刻。保留全文 NEXT、五P0及既有未决，未动生产。TRANSMISSION_IMPACT=NONE。

### 2026-12-28　TN213 第39幅生年支前向修订及第42幅历日

[正文](TIANWEN-R1-TN213-BIRTH-STARS-AND-XINMAO-LUNATION-20261228.md) · [重绘](TIANWEN-R1-TN213-BIRTH-STARS-AND-XINMAO-LUNATION-20261228.svg) · [证据](TIANWEN-R1-TN213-BIRTH-STARS-AND-XINMAO-LUNATION-20261228-evidence.json) · [复算](TIANWEN-R1-TN213-BIRTH-STARS-AND-XINMAO-LUNATION-20261228.py)。父 `5d7f1cf4683365a988f7635b423a8914c4f3c4ca`，树 `2e7af9a129401c1cb64c0178bfa2b0776941b0e1`，14/14。前批 5cfd9e8dd7cb9f370c632eccb728755559b39b14，run 52265937948，job 161630849415，409文件2040条，14P一片两记录已核。查 TN208/213、TNVNPF、内圈、太岁、天马桃花、四月、辛卯、历谱、越历用时及旧校。请求 `tianwen-tn213-39-birth-stars-and-42-fourth-month-20261228` 随批待核。

撤回由第39幅充卯年男明例。原字近卯仍存，安星酉案优先。第45幅对读与六幅校验、二十九岁旁记、卅日候读和朔时差分开。未定抄年、实际用历。后接中文流月、日时刻例证的逐步核对，再转《五行精纪》卷十五与二十一同题命例参照。完整 NEXT、五P0、旧未决和生产门禁保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-28　《精成》两则时刻例及流月起点

[正文](TIANWEN-R1-JINGCHENG-YEAR-HOUR-AND-TEN-MINUTE-READINGS-20261228.md) · [重绘](TIANWEN-R1-JINGCHENG-YEAR-HOUR-AND-TEN-MINUTE-READINGS-20261228.svg) · [证据](TIANWEN-R1-JINGCHENG-YEAR-HOUR-AND-TEN-MINUTE-READINGS-20261228-evidence.json) · [复算](TIANWEN-R1-JINGCHENG-YEAR-HOUR-AND-TEN-MINUTE-READINGS-20261228.py)。父 `29a0698df242320c390fcd56211de5e8a3545be1`，树 `8e5d8c0f126448b759c692526689bf34c0dff93d`，14/14。前批 356d0e5ee4cc709d6c8021a45d41512b40d164de，run 52268246677，job 161638474315，409文件2040条，15R一片三记录已核，馆藏移交、TN208、TN213分列。前查《精成》书目与第十四章气数位、一六共宗受读、蔡明宏、太乙、斗君、流日、闰月和中州15／16日旧校。请求 `tianwen-ziwei-jingcheng-hour-quarter-and-year-contradictions-20261228` 随批待核。

甲例逐项到丑、结语取申，49流分回申不能代证连续步数。乙例2000能合月日时，巳年能合推宫，两者分存。下一步据三个传本复核《五行精纪》旬中禄与锦衣特赐格，另核TN213同宫四化。 保留完整 NEXT、五P0和生产门禁。TRANSMISSION_IMPACT=NONE。

### 2026-12-28　TN213 名录、盘心与辛卯癸巳日

[正文](TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228.md) · [重绘](TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228.svg) · [证据](TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228-evidence.json) · [复算](TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228.py)。父 `477ff59cb8601b8f892f3bf961c9e06df14ab2c1`，树 `20cdd989c14d1e82340d753f74389c37c4b56cff`，14/14。前批 3dbdbf53f7a1efc56ef84a6a65ab83dc8bbdea74，run 52271001420，job 161647722364，409文件2040条，根登记八条已读，三条《精成》、两条中州、三条仅同域。前查18篇越南相关专题、紫微史纲、历表、七元旧校及完整台账。恢复视图、六绑定、408分片与69条未决复核通过。请求 `tianwen-tn213-name-list-pairing-and-xinmao-guisi-day-20261228` 随批待核。

第48幅次二辛酉与39五月十一辰相合，盘心邻笔另留。第45与49辛卯正月十七、癸巳、斗，四个样本中1951最合。1651年一月初的干支宿名同现因月内日号排除。42不得借定，46与47、35与36分别合计。接《五行精纪》卷十五／二十一三本对读，再核第39、45与同册四化。 保留完整 NEXT、五P0和生产门禁。TRANSMISSION_IMPACT=NONE。

### 2026-12-28　《五行精纪》黄、丁、石三例与命书自述

[正文](TIANWEN-R1-JINGJI-XUNLU-DINGDU-HUANGMIANZHONG-AND-SHI-20261228.md) · [重绘](TIANWEN-R1-JINGJI-XUNLU-DINGDU-HUANGMIANZHONG-AND-SHI-20261228.svg) · [证据](TIANWEN-R1-JINGJI-XUNLU-DINGDU-HUANGMIANZHONG-AND-SHI-20261228-evidence.json) · [复算](TIANWEN-R1-JINGJI-XUNLU-DINGDU-HUANGMIANZHONG-AND-SHI-20261228.py)。父 `5dbb506fb2a766d37973eabdacbacdfefb0432ea`，树 `f0709ef0e8e01e206fac007b40d2d993ca74619b`，14/14。前批 4be57c07ef52a84c3e54d78964535bec9dbb3afe，run 52274320131，job 161658706043，409文件2040条，15R越南一片三条已读，捐赠、TN208及TN213馆目，未另登记名录逐幅对读。前查《精纪》等八篇、根登记、史纲与读稿。六绑定、408分片、完整台账及未决数复核通过。请求 `tianwen-jingji-xunlu-dingdu-huang-shi-ganzhi-20261228` 随批待核。

黄、丁同旬年对时或月反向也通，石参政才分开锦衣的年干和日干。丁度长短两读并存，墓志九年不覆盖。黄裳自述他人为己作命书，程瑀碑、李心传纪年冲突，两个十月都能有丙辰，稿中同时保留。转TN213四化同宫与异宫复算，再查壬年府辅及宋人河图历数授受。 保留完整 NEXT、五P0和生产门禁。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜卷十五相合禄、禄气相亲（非权威受读候选）

[正文](TIANWEN-R1-JINGJI-V15-LUQI-PAIRING-AND-PARITY-20261229.md) · [复算](TIANWEN-R1-JINGJI-V15-LUQI-PAIRING-AND-PARITY-20261229.py)。父 `58ec356a088d9a702fd99a1dc17b3deb19e0fe37`，树 `d53c8f68d64963492ce44435dcd54e7b704c7c39`，14/14。父查询 run52276842193/job161667086770，409文件2040条4命中未截断；本批请求 `tianwen-jingji-v15-luqi-parity-20261229` 待验。十项奇偶模型N/Q 10/10、W 9/10；十二对D 12/12，专位异读保留，目标原叶访问受阻。候选非正式准入，不改六绑定、完整NEXT、五P0、排盘CLOSED。下一步保持上一批TN213四化同宫/异宫、壬年府辅及宋人河图历数授受的入口，原叶有新证据再补。不把一次复算当独立历史来源。TRANSMISSION_IMPACT=NONE。

同批修订：父 `17a56d4bc13eab90a153d234a724ce75d7a613c2` 的 run52339853295 失败于 query limit 1..20 合同；限幅改为20，移除泛作者项，联合N/Q工作表明确非两份独立10/10。新HEAD查重与CI待实核，未改变权威输入或研究结论层级。

《精纪》修订父 6a1c2ec89076456dea5ac5467768fb8ccb66bce4 的连续性 run52340116721/job161880980573 已通过：409文件2040条、14文件命中、未截断，13项CI通过、综合项仍运行（当时实查）。不把查询零命中作首见。

### 2026-12-29｜TN213四化同宫/异宫识别力（非权威候读）

[正文](TIANWEN-R1-TN213-SIHUA-SAME-CELL-IDENTIFIABILITY-20261229.md) · [复算](TIANWEN-R1-TN213-SIHUA-SAME-CELL-IDENTIFIABILITY-20261229.py)。TN208 21/22馆方图，TN213 40、45、59与51/52同组对照；辛权科2→1候选，庚同阴同宫且T4疑忌为条件反例，壬府字候读未有异宫生年盘反查。既有15R来源复用，不加权、不增来源、不改排盘。请求 tianwen-tn213-sihua-same-cell-20261229 待验，保留完整NEXT、五P0。续查壬年府辅及宋人河图历数授受，庚疑字有新图再复核。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜四化壬府辅反证与宋代共同前史（非权威候选）

[紫微第44幅](TIANWEN-R1-TN213-REN-TIANFU-ZUOFU-20261229.md) · [脚本](TIANWEN-R1-TN213-REN-TIANFU-ZUOFU-20261229.py) · [黄裳河图历数](TIANWEN-R1-HUANGSHANG-HETU-LISHU-TRANSMISSION-BOUNDARIES-20261229.md)。父 7b4d75f1b15eb8b7255994c58b3cc6ebcb6a9dae，tree 010d51b6b50a44803b82d6286882ba1eec55b883；父连续性 run52341372820/job161885301258 PASS，409文件2040条单文件命中未截断，69未决/五P0/六权威不变。馆方22、44、40、45、59原图实际渲染；本地44原文件下载失败，未报图字节哈希。府科候选4/4、辅科3/4；同宫科忌2个映射，反事实本地常规和-O通过。黄裳书信纪年1119、南京应天府、传授层级及河图名实冲突受读比较，不直接立新传承。当前查重请求 tianwen-ren-fu-huangshang-hetu-20261229 待实核。后续如能取得另一独立壬年盘、明清早刻四化表或宋人命书原页再补；共同前史优先进行O03先秦名称/宋代点阵分层、已有框架整合，保留全部原NEXT及未决；不无限扩大外围。TRANSMISSION_IMPACT=NONE。

### 2026-12-29 同批远端复验回执（前向补充）

提交 907fe8e7ca10c3bd1f1f2e9e56df6cc653f84dc0 的 run52343883233/job161893900836 实查成功。查询 tianwen-ren-fu-huangshang-hetu-20261229，全部409文件、2040条，1文件命中且未截断；命中15R已登记越南两物件所在分片，TN208、TN213两词。黄裳/河图等特定检索词在该查询无命中不等于历史首见或没有同义已研究材料；不升级为正式来源登记。逻辑台账 SHARDED PASS，69个原有事项全部保留，五P0与六绑定未改；该提交综合CI最后实查13成功、1运行。

复验实际脚本blob 4e2285c27385d6ab0f87a06000906788203d3028（相对本地初测多一空行），重建匹配后常规/-O均PASS；确切SHA256及初测散列说明见第44幅报告补充回执。当前补充只追加核验记录，不改六权威、查重请求或研究脚本。

### 2026-12-29｜O03 河洛—九宫数阵—时间操作（非权威候选）

[专题](TIANWEN-R1-O03-HETU-LUOSHU-NINE-PALACES-TEXT-AND-CYCLE-20261229.md) · [复算](TIANWEN-R1-O03-HETU-LUOSHU-NINE-PALACES-TEXT-AND-CYCLE-20261229.js)。父 fcd3b9dff9fc9384ae31fe83448e0202e0f5746a，tree ac2bba3e6f9687cb5e4018657ac0d5238e847106；父continuity run52344265907/job161895205255通过，409文件2040条，1文件命中未截断。顾命/论语/系辞、汉书与唐疏、刘牧/朱震/朱熹受读分层，西汉九宫式盘报告目录和学术摘要限定证据。枚举362880/8，D4等价；岁游366名义日及日游9日跨年条件分歧7/1，连续模型共同周期1098仅数学控制。当前请求 tianwen-o03-hetu-luoshu-nine-palaces-20261229 待验。下一包：有界核1978式盘报告/图版和已发表争议，若不可取转先秦出土卦象、时间坐标及命术实际规则的分离；所有既有NEXT、五P0、CLOSED不变。TRANSMISSION_IMPACT=NONE。

O03同批远端验收：360083d84723d44d928b63a836d89e8d8e3e6479 的 run52345942125/job161900943779 PASS，409文件2040条唯一命中既有杨维桢相邻大一九宫接受史分片，已回读消歧。补核NCPSSD《考古》1978(5)两文刊目、清华《出土文献》2020(4)程少轩起页72，原图/全文未得；程氏2019节选与《淮南子》《后汉书》四年1461日对读，区别灵枢366名义日×4＝1464。原1098日只为假设模型相位。详见[本批报告](TIANWEN-R1-O03-HETU-LUOSHU-NINE-PALACES-TEXT-AND-CYCLE-20261229.md)末回执。六权威与核心不变，父综合13成功1运行。下轮先核有界图版，若受阻转向先秦出土卦象与时间坐标。

### 2026-12-29｜先秦实占数爻及方位、历日语义（非权威候选）

[专题](TIANWEN-R1-O03-SHIFA-BAOSHAN-DIRECTION-TIME-SEMANTICS-20261229.md) · [独立复算](TIANWEN-R1-O03-SHIFA-BAOSHAN-DIRECTION-TIME-SEMANTICS-20261229.js)。父 750757af8545c776eed5233a1154342c4e27a6c4，tree b9ad2e40a38106dbf3d6935e7566446a0fe5f372，父continuity run52346447255/job161902673375 PASS。西汉原式盘原刊及程氏全文仍未取，关闭重复访问探针但保留未决。清华发布图实际浏览、程浩现代论文105–107三页截图，包山201同本受读对照。D4最大6/8，乙未第32，29/30月末锚点反事实。查询 tianwen-o03-shifa-baoshan-time-20261229 待验。不增登记、既有权威与NEXT/五P0/核心CLOSED不改。下一阶段先秦秦汉历日与出生坐标过渡史，避免扩大独立筮法断课。TRANSMISSION_IMPACT=NONE。

先秦筮法批次 3f82a3e0f0f1c6f0b5e8a76b666aaf4908651673 的 continuity run52347783626/job161907285820 PASS，409文件2040条零字面命中且未截断；不据此声明原创或正式准入。原权威blob与逻辑ledger不变。

### 2026-12-29｜秦简出生纪日与出生记录（非权威候选）

[专题](TIANWEN-R1-SHUIHUDI-RISHU-NATAL-DAY-AND-BIRTH-RECORD-20261229.md) · [复算](TIANWEN-R1-SHUIHUDI-RISHU-NATAL-DAY-AND-BIRTH-RECORD-20261229.js)。父 3f82a3e0f0f1c6f0b5e8a76b666aaf4908651673，tree 56cd9261923d0d9e31ef7aed85d476420f30fb20。史语所受读《日书》甲种印202–205完整60键、编年记印3–7两组出生时标，甲午/己亥/乙未表址复算；陆平孔家坡/港简比较及医心方线索，原简与历日仍待核。当前查询 tianwen-shuihudi-rishu-natal-day-20261229 待验。续查秦汉同类日书与出生坐标，回八字独立史纲，不外推传承。69未决、五P0、完整NEXT、核心CLOSED不变。TRANSMISSION_IMPACT=NONE。

睡虎地批次 e7a15ff7586d71af1186e052daeb6a63ee3f141f 的continuity run52348550643/job161909912375 PASS；409文件2040记录零字面命中，未截断。发现12-18《医心方》旧专题与此前周秦汉移交已涵盖陆平整理等，按旧成果复用，不以零命中认定首见。

### 2026-12-29｜《医心方》五行关系、月宿锚与太岁七星坐标（非权威候选）

[研究](TIANWEN-R1-ISHINPO-V24-FIVE-RELATIONS-AND-MANSION-ANCHORS-20261229.md) · [复算](TIANWEN-R1-ISHINPO-V24-FIVE-RELATIONS-AND-MANSION-ANCHORS-20261229.js)。父 e7a15ff7586d71af1186e052daeb6a63ee3f141f、tree fe494230e13a99a58af132f0bae3bb6783b17290。19篇基本标签23/25与水行异词归槽候选25，20篇规范化25，21表有向25/25反向5/25；月宿两个明例及十二朔四处连续模型反例，七星公式复用旧研究。NDL 14670994独立晚期刊本目录定位，目标图未取得。查询 tianwen-ishinpo-v24-five-relations-20261229 待验。保留完整NEXT、69未决五P0及核心CLOSED。下一阶段转唐宋出生多参数实际组合机制和传承，不扩大医籍。TRANSMISSION_IMPACT=NONE。

医心方批次 2ba79a07dc7e268069e78276c7cf218e34792f99 的连续性 run52350526546/job161916734874 实查PASS，409文件2040条零字面命中未截断。旧图像CI run52350526489 初次网络超时、仅重跑失败项后成功，原门禁未弱化。

### 2026-12-29｜北宋掌禹锡四出生干支与易卦术式（非权威候选）

[专题](TIANWEN-R1-ZHANG-YUXI-FOUR-BIRTH-PILLARS-HEXAGRAM-AND-CALENDAR-CONTROL-20261229.md) · [复算](TIANWEN-R1-ZHANG-YUXI-FOUR-BIRTH-PILLARS-HEXAGRAM-AND-CALENDAR-CONTROL-20261229.js)。父 2ba79a07dc7e268069e78276c7cf218e34792f99、tree 43ad6eaceaff846e594170785899f240b031ed4b。苏魏公文集卷56第13a/b分页受读、宋史294月字段省略及术语异序、青箱杂记三月十日、本纪990丙子朔，时间相容；后出纳甲直配仅2/4；选录6组13人故事不可做效验样本。原图未得，正式来源不变，查重请求 tianwen-zhang-yuxi-four-birth-pillars-20261229 待验。保留全部既有NEXT、69未决五P0和核心CLOSED；后续转独立宋元日干月令及紫微安星。TRANSMISSION_IMPACT=NONE。

掌禹锡批次 2c5b66ed3ac94bd1ea9f6f74489771094a44506d 的continuity run52353089615/job161925540792 实查PASS，409文件2040记录零字面命中未截断，逻辑台账和69事项完整。

### 2026-12-29｜宋元日干月令技术史整合与参照可辨识性

[专题](TIANWEN-R1-SONG-YUAN-DAY-MONTH-REFERENCE-EVIDENCE-CROSSWALK-20261229.md) · [复算](TIANWEN-R1-SONG-YUAN-DAY-MONTH-REFERENCE-EVIDENCE-CROSSWALK-20261229.js)。父 2c5b66ed3ac94bd1ea9f6f74489771094a44506d、tree 3b151631b53a88d0ef828730d243ae9eed83a94d；复用既有宋元证据及命例，胡炳文馆目/原图探针仍未得目标图，不重复计数。1000抽象干关系比较五类等200、十类等100、官杀二值等680；锦衣100年日干对42具区分力，非实际出生或效验概率。新查询 tianwen-song-yuan-day-month-reference-crosswalk-20261229 待验，全部权威和NEXT保持。后续优先有明确月柱、节朔及参照的新史料，或转紫微独立早期术式。TRANSMISSION_IMPACT=NONE。

宋元日干月令综合批次 efc21e5e29faf094338e7755bc51afcde1d8e989 continuity run52354829643/job161931476935 PASS；409文件2040记录三命中，均既有K3、三车精纪、胡炳文关联，未截断。

### 2026-12-29｜北宋节朔判别窗（现代复原数据研究候选）

[专题](TIANWEN-R1-SONG-JIE-SHUO-DISCRIMINATING-DATE-SCREEN-20261229.md) · [脚本](TIANWEN-R1-SONG-JIE-SHUO-DISCRIMINATING-DATE-SCREEN-20261229.js) · [摘要](TIANWEN-R1-SONG-JIE-SHUO-DISCRIMINATING-DATE-SCREEN-20261229-summary.json)。父 efc21e5e29faf094338e7755bc51afcde1d8e989、tree 7cf73590a38c9622a1a57ffb7c2abefb9cc1a727。固定外部历表 2900a9782910b15532440c293e748c7ba10e21cb/71d363e732fed0fff2d018b30cf8a4dcaf6b8536，960–1126、1670交界、10047严格日期、7251两日距离；五旧案控制，未取得新独立宋元命例。请求 tianwen-song-jie-shuo-screen-20261229 待实核；全部权威/NEXT/五P0/核心CLOSED不变。下轮回紫微独立术式或区域传承；本窗为历史查证工具而非算法裁决。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜宋代生日与月柱的交叉验证

前批 f9a9426816c0083c78feb68d81d3d15544f30017 的 push 检查14项成功，连续性 run52356564682/job161937444097，节朔筛选请求 ad9acbcf1d791f1972e6912ecd5251f588899431 实查409文件、2040记录，命中根表历表与15CP晁氏分片，无截断。

[三例专题](TIANWEN-R1-SONG-DONG-TENG-WU-MONTH-CONTROLS-20261229.md) · [影像定位](TIANWEN-R1-SONG-DONG-TENG-WU-MONTH-CONTROLS-20261229-evidence.json) · [独立复算](TIANWEN-R1-SONG-DONG-TENG-WU-MONTH-CONTROLS-20261229.py)。同年小录两图、董德元年岁与殿魁订正，滕康巫伋卷二十四三本参校。限域候选，父树 a454de2135acc9c23542a24f897044477f1e2803。新请求 tianwen-song-dong-teng-wu-calendar-20261229 待远端验，权威、完整NEXT、69未决与五P0均保持，CLOSED。后续优先紫微分宫图及按节先于朔方向的日证。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜胜严寺庚年图和同主星异生日

上批 d0d0bda821bf592d93ae2190ef53d7caa0ce9442 连续性 run52444803823/job162236369241 成功，三案请求 5edc90d1fac72c6cb421ea09dbb2fbf3dc01656d 核 409 文件、2040 条，K3-437 与卷二十四旧章分片命中，无截断。综合 13 成功、完整测试运行中。

[校读](TIANWEN-R1-TN213-GENGCHEN-AND-CHART-DOUBLET-20261229.md) · [复算](TIANWEN-R1-TN213-GENGCHEN-AND-CHART-DOUBLET-20261229.py) · [纸格](TIANWEN-R1-TN213-GENGCHEN-AND-CHART-DOUBLET-20261229.svg) · [定位](TIANWEN-R1-TN213-GENGCHEN-AND-CHART-DOUBLET-20261229-evidence.json)。南阳堂 76 左、77 右和 TN208 朱圈，TN213 8＋9 年命分歧、26＋27 与名录。父 tree 40fdaaa9f92e315d6e0edfa01ade03bb20601114。请求 tianwen-tn213-geng-chen-and-chart-doublet-20261229 待远端验。五 P0、69 未决、完整 NEXT 及权威绑定不动，CLOSED。续核宋代萧昭学士与陆徽猷。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜萧昭学士人选与同日交节次序

前批 d0d0bda821bf592d93ae2190ef53d7caa0ce9442 的 14 项 push 均通过。胜严寺 8ff6a7c7063806e7c5b34a95525768c8178eb0a5 连续性 run52446890037/job162243196147 成功，请求 7b8f0fdd6ac74c597eb7d4072dc4831a92b07192 核 409 文件、2040 条，命中 15R，无截断。13hb 原图下载初次超时，run52446890041 失败任务重跑后通过。该批 13 项完成，综合测试仍在运行。

[萧固候选及历日](TIANWEN-R1-XIAO-ZHAO-GUILIN-YITIAN-1002-20261229.md) · [原文件和定位](TIANWEN-R1-XIAO-ZHAO-GUILIN-YITIAN-1002-20261229-evidence.json) · [复算](TIANWEN-R1-XIAO-ZHAO-GUILIN-YITIAN-1002-20261229.py)。本批父树 01aa46741e5e622617bd5dc58f972ae608ecb023。两朔夹定六月乙酉，气策双读与辰时次序，未取得独立生日。请求 tianwen-xiao-zhao-guilin-yitian-1002-20261229 待远端核。权威、完整 NEXT、69 未决及五 P0 不变，CLOSED。后续优先对开图重复输入与日系小星，宋代节先朔后候选。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜从戊辰两绘到右弼异位

8ff6a7c7063806e7c5b34a95525768c8178eb0a5 的 14 项 push 均通过。8e48427d27aaefa256bbabc20a817c1f53bbeaa9 连续性 run52448009898/job162246907965 成功，请求 d262ca3ba2636add25f7deedd1bb371ff0041642 核 409 文件、2040 条，命中 15CG 卷十八的 114453 及 R11 V16-HORSE，无截断。13 项通过时综合测试仍在运行。

[戊辰和辅弼台座](TIANWEN-R1-TN213-WUCHEN-YOUBI-AND-BAZUO-20261229.md) · [逐项复算](TIANWEN-R1-TN213-WUCHEN-YOUBI-AND-BAZUO-20261229.py) · [图与电子本定位](TIANWEN-R1-TN213-WUCHEN-YOUBI-AND-BAZUO-20261229-evidence.json)。父树 d40fbaabb3a46bccc67f3c4d640d7849be29be5c。TN213 九组、R.293 大图与越南语两书。请求 tianwen-tn213-wuchen-and-youbi-day-controls-20261229 等远端收据。下一步接《五行精纪》卷六端拱门两例和历日压力测试。五 P0、权威绑定、完整 NEXT 与 69 未决不动，CLOSED。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜端拱门两例与治平四年历日

8e48427d27aaefa256bbabc20a817c1f53bbeaa9 的 14 项 push 均已通过。f39dbceaba1a63972fdc943b34fd369569733c4b 连续性 run52449748662/job162252670834 成功，dec5cb4a50e674ec226e2d56d2b37b8d4d6e0e96 核 409 文件、2040 条，命中 13ZV、14P、15R，无截断。13 项完成时综合测试仍在运行。

[卷六四书影与两朔](TIANWEN-R1-DUANGONGMEN-CHEN-LU-AND-MINGTIAN-1067-20261229.md) · [整数复算](TIANWEN-R1-DUANGONGMEN-CHEN-LU-AND-MINGTIAN-1067-20261229.py) · [两巳日图](TIANWEN-R1-DUANGONGMEN-CHEN-LU-AND-MINGTIAN-1067-20261229.svg) · [证据定位](TIANWEN-R1-DUANGONGMEN-CHEN-LU-AND-MINGTIAN-1067-20261229-evidence.json)。父树 9825917d91aecd058b94e49b66e603197d22cbe1。附补萧例 71 至 72 跨幅。请求 tianwen-duangongmen-chen-lu-and-mingtian-1067-20261229 待远端收据。接续优先 R.293 第 2 幅和 TN213 大图、北宋两种日期锚点复算。五 P0、完整 NEXT、69 未决及权威绑定不变，CLOSED。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜R.293 与胜严寺庚辛癸

f39dbceaba1a63972fdc943b34fd369569733c4b 的 14 项 push 均通过。0e30413a3730c023925466a9150c2fc775b3035c 连续性 run52451258214/job162257660934 已通过，e6eeb882b37d7651dcb659b03660f7e54e31e08b 核 409 文件、2040 条，11 文件命中，含 114408、209380、K3-437 和 CNTS-00047981911，无截断。13 项完成时综合测试在运行。

[三干与大图](TIANWEN-R1-R293-GENG-XIN-GUI-AND-LARGE-CHART-CONTROLS-20261229.md) · [离线复算](TIANWEN-R1-R293-GENG-XIN-GUI-AND-LARGE-CHART-CONTROLS-20261229.py) · [十四幅定位](TIANWEN-R1-R293-GENG-XIN-GUI-AND-LARGE-CHART-CONTROLS-20261229-evidence.json)。父树 7e393cdd53434246c79a38d90c519d52823faeb9。回注庚辰图。请求 tianwen-r293-geng-xin-gui-and-large-chart-controls-20261229 待远端回执。续查曾鲁公乙酉朔、北宋日期稳定度、天贵日数。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 均保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜卷十四曾鲁公与二月乙酉朔

0e30413a3730c023925466a9150c2fc775b3035c 与 8fafb3a2080e3cbe69823481089ba1463849780c 各 14 项 push 均通过。后者 13HB run52452332286 首次因旧图下载超时，单项重跑已过。连续性 run52452332268/job162261224568 成功，2c06a79ac18aa336c12f41f60111cfb89f7e0fc5 核 409 文件、2040 条，命中 13ZV、15R，无截断。

[曾例、礼文与乾元历](TIANWEN-R1-ZENG-LUGONG-BIRTHDAY-AND-QIANYUAN-SHUO-999-20261229.md) · [十件定位](TIANWEN-R1-ZENG-LUGONG-BIRTHDAY-AND-QIANYUAN-SHUO-999-20261229-evidence.json) · [离线复算](TIANWEN-R1-ZENG-LUGONG-BIRTHDAY-AND-QIANYUAN-SHUO-999-20261229.py) · [初一与卯时](TIANWEN-R1-ZENG-LUGONG-BIRTHDAY-AND-QIANYUAN-SHUO-999-20261229.svg)。父树 5f7def853645220b2739d21c3983db75c1ac1d52。请求 tianwen-zeng-lugong-shuo-and-birthday-edicts-20261229 待远端回执。续查天贵顺逆与相邻两例、北宋朔节联动试算。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜天贵逆数与停宫

a3513370553735afa2808db3e7c7d70b85a9bc67 连续性 run52454016950/job162266732133 成功，b1fd961ad16265c20e9d9cbbd16228609717e349 核 409 文件、2040 条，命中韩国馆藏、日时月、徐必进宝文堂、朝鲜课程四分片，无截断。13 项 push 已过，综合测试在跑。

[同日与夹宫校读](TIANWEN-R1-TN213-TIANGUI-REVERSE-STOP-AND-R293-20261229.md) · [图文定位](TIANWEN-R1-TN213-TIANGUI-REVERSE-STOP-AND-R293-20261229-evidence.json) · [四式复算](TIANWEN-R1-TN213-TIANGUI-REVERSE-STOP-AND-R293-20261229.py)。父树 e5a8276b749eff51ab95fc28c57cec5b64143123。请求 tianwen-tn213-tiangui-reverse-stop-and-r293-20261229 待远端回执。续查曾例时月异文、富郑公正月二十、北宋朔节跨年可达性。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜曾例「時／月」再引与计数口径

9e86738b658b195bb08c86e91844852fa17bfb99 连续性 run52455493127/job162271582586 成功，12699d8c8e61c3b59e9b78471ec5e6908e5acf6d 核 409 文件、2040 条，命中 13ZV、15R、15AB、15BH，无截断。此版与前版各 13 项通过，综合测试待回查。

[时月异文](TIANWEN-R1-ZENG-LUGONG-YOU-HOUR-MONTH-AND-FOUR-WORDS-20261229.md) · [六件定位](TIANWEN-R1-ZENG-LUGONG-YOU-HOUR-MONTH-AND-FOUR-WORDS-20261229-evidence.json) · [逐柱检验](TIANWEN-R1-ZENG-LUGONG-YOU-HOUR-MONTH-AND-FOUR-WORDS-20261229.py)。父树 2ba6b9553be7f14205c5476f576868b9457a5eb2。请求 tianwen-zeng-lugong-you-hour-month-and-four-words-20261229 待远端回执。续查富郑公、蔡君谟、胜严寺财寿与火铃、北宋朔节跨年联动。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜富彦国正月二十与天厨异柱

a3513370553735afa2808db3e7c7d70b85a9bc67 14 项已过。50ed7d86fc675ac6ed37d993853dc912bda7f333 连续性 run52456297528/job162274231018 成功，a992677660d9f085cbf76122015c11c8325b4f93 核 409 文件、2040 条，9 文件命中，无截断。此版与 9e86738b65 各 13 项通过，综合测试待回查。

[富弼与史弥远](TIANWEN-R1-FU-BI-TIANCHU-AND-FIRST-MONTH-TWENTIETH-20261229.md) · [六件定位](TIANWEN-R1-FU-BI-TIANCHU-AND-FIRST-MONTH-TWENTIETH-20261229-evidence.json) · [逐日与官印](TIANWEN-R1-FU-BI-TIANCHU-AND-FIRST-MONTH-TWENTIETH-20261229.py) · [两个月界](TIANWEN-R1-FU-BI-TIANCHU-AND-FIRST-MONTH-TWENTIETH-20261229.svg)。父树 0e81269ad7474d7f4c997244f326e7d12b2a08f4。请求 tianwen-fu-bi-tianchu-first-month-and-shi-miyuan-20261229 待远端回执。续查斗君与财寿同年假设、蔡君谟生日诗、郭景初同段诸人、北宋朔节跨年联动。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜从生年还是旁题年起斗君

9e86738b65、50ed7d86fc 均已通过 14 项。2cbff342e499417693bd4c6e752cc4bb13bac4ec 连续性 run52457192720/job162277150017 成功，724cddb3aed5c2d235591fbac8e183f25171b93d 查 409 文件、2040 条，六文件命中，无截断。13 项通过，综合测试待回查。

[斗君和财寿](TIANWEN-R1-NANYANG-195-202-TN213-DOUJUN-AND-TIANCAI-20261229.md) · [二十件定位](TIANWEN-R1-NANYANG-195-202-TN213-DOUJUN-AND-TIANCAI-20261229-evidence.json) · [逐图及候选全查](TIANWEN-R1-NANYANG-195-202-TN213-DOUJUN-AND-TIANCAI-20261229.py) · [同年异图](TIANWEN-R1-NANYANG-195-202-TN213-DOUJUN-AND-TIANCAI-20261229.svg)。父树 d2510d2530dc92f3d5224c64917bd60966eaf7eb。请求 tianwen-nanyang-195-202-tn213-doujun-and-tiancai-20261229 待远端回执。续查蔡君谟、陈右相、韩魏公的独立生辰材料，南阳堂与胜严寺火铃魁钺、北宋历谱跨年联动。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜蔡襄自记生日与刘状元两见丙寅

2cbff342e4 已过 14 项。b73f2e65b8b4ef817edd6abbca3f58f13d134013 连续性 run52458960800/job162282922644 成功，805f42edaf6ce70632860d8733ca4ad28db5188a 查 409 文件、2040 条，九文件命中，无截断。13 项通过，综合测试待回查。

[蔡、刘二例](TIANWEN-R1-CAI-XIANG-BIRTHDAY-AND-FUXING-20261229.md) · [九件定位](TIANWEN-R1-CAI-XIANG-BIRTHDAY-AND-FUXING-20261229-evidence.json) · [两种月界与十干逐列](TIANWEN-R1-CAI-XIANG-BIRTHDAY-AND-FUXING-20261229.py)。父树 a9f15825973ae91a1aad6145cf274492ca7cb7e2。请求 tianwen-cai-xiang-birthday-liu-and-fuxing-20261229 待远端回执。续查陈右相、纪元历、韩魏公、南阳堂及胜严寺魁钺火铃、北宋朔节跨年联动。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜陈俊卿十月初七与进朔门限

94619231871918b252964ce15c4be2b9f2400fae 连续性 run 52460009367 / job 162286363808 成功，请求 fd09b4cc4313f5327c810ed5cbe486f66ef73f37 查 409 文件 2040 条，七文件命中，未截断。13 项通过，综合测试待回查。前次 b73f2e65b8b4ef817edd6abbca3f58f13d134013 已 14/14。

[陈右相](TIANWEN-R1-CHEN-JUNQING-YUHU-AND-JIYUAN-CALENDAR-20261229.md)、[影印](TIANWEN-R1-CHEN-JUNQING-YUHU-AND-JIYUAN-CALENDAR-20261229-evidence.json)、[复算](TIANWEN-R1-CHEN-JUNQING-YUHU-AND-JIYUAN-CALENDAR-20261229.py)已用普通及优化模式、固定日表与八件哈希核查。父树 91cd5bccfba24bb14c636c2d37e4dfe09aa4260e。请求 tianwen-chen-junqing-yuhu-and-jiyuan-calendar-20261229 待远端回执。续查南阳堂魁钺与火铃、韩魏公家传、邻宫起限和流禄交叠。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜项羽图刻岁更正与卷六流禄反查

076d09bab808836617474c872fc0721e35000769 连续性 run 52461435388 / job 162291034050 成功。请求 5be5af380432a39a715faaf05ea4d20d45b3b3c0 查 409 文件 2040 条，四文件命中，未截断。13 项通过，综合测试待回查。94619231871918b252964ce15c4be2b9f2400fae 14 项已过。

[题岁更正与流禄](TIANWEN-R1-NANYANG-PRINTED-AGES-AND-TRANSIT-LU-20261229.md)、[图号](TIANWEN-R1-NANYANG-PRINTED-AGES-AND-TRANSIT-LU-20261229-evidence.json)、[位移](TIANWEN-R1-NANYANG-PRINTED-AGES-AND-TRANSIT-LU-20261229.svg)、[脚本](TIANWEN-R1-NANYANG-PRINTED-AGES-AND-TRANSIT-LU-20261229.py)复核。斗君十二读全合保留，题岁十四对合、一对冲突，另有一图只核支。父树 8ce64d0dbd1eb504d17c48a61bf0c8b12d883ec6。请求 tianwen-nanyang-printed-ages-and-transit-lu-20261229 待远端回执。续查韩魏公与秦太师同页异日、魁钺与火铃。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

#### 同日十三项回执的逐词统计补记

下表各行以本节及前文所列完整提交和请求为键，对应各自连续性 run、job。共同 checkpoint 为 TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220，manifest 7fa8684691091a65f22b9e285921e0ed49002899，scripts/project-context-r2.py 为 51814aef28d9c49ef16bb3baf5b48db4c1da5eb0。逐次核对提交所存请求及验证程序与日志，均为 ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，409 文件、2040 条，PASS，truncated=false。末列照各自请求中的 terms 原序，含全部零值，单位为匹配文件数，重叠不相加。仅保全查重回执，不作准入。

|提交前缀|请求前缀|命中文件|逐词命中文件数|
|---|---|---:|---|
|d0d0bda821bf|5edc90d1fac7|2|0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 1 0 0 0 0 0|
|8ff6a7c70638|7b8f0fdd6ac7|1|1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0|
|8e48427d27aa|d262ca3ba263|2|0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 0 0|
|f39dbceaba1a|dec5cb4a50e6|3|1 1 1 1 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0|
|0e30413a3730|e6eeb882b37d|11|0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 9 1 2 0 0 0 0 0|
|8fafb3a2080e|2c06a79ac18a|2|1 1 0 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0|
|a35133705537|b1fd961ad162|4|0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 1 0 0 0 0 0 0 1 2|
|9e86738b658b|12699d8c8e61|4|1 1 1 1 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0|
|50ed7d86fc67|a992677660d9|9|0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 1 0 2 6 1 0|
|2cbff342e499|724cddb3aed5|6|0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 2 1 1 0 1 2 0 0 0|
|b73f2e65b8b4|805f42edaf6c|9|1 1 0 0 0 1 2 0 0 0 0 0 1 1 3 0 0 0 0 0 0 0 0 0|
|946192318719|fd09b4cc4313|7|0 0 1 0 0 0 0 0 0 0 0 0 0 1 1 2 2 1 0 0 0 0 0 0|
|076d09bab808|5be5af380432|4|0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 1 1 2 0|

### 2026-12-29｜韩魏公日支、秦太师月日与同支食神

7b8b1436a6fc875c9861f80505cff815cc3c7d89 连续性 run 52462605397 / job 162294863373 通过。请求 aab757a33d2238602746f70c9ff89976a4a131fe 在 409 文件 2040 条中字面命中 4 文件，无截断。按请求原序逐词命中文件数为 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 0 0 1 3 0 0。checkpoint、manifest、验证程序及范围与本日十三项补记相同。13HB run 52462605453 下载超时，单项复跑已通过。本次和前次各 13 项通过，综合测试待回查。

[同页韩秦](TIANWEN-R1-HAN-QI-QIN-HUI-SAME-FOLIO-AND-BIRTHDAY-20261229.md)、[八件影印](TIANWEN-R1-HAN-QI-QIN-HUI-SAME-FOLIO-AND-BIRTHDAY-20261229-evidence.json)、[复算](TIANWEN-R1-HAN-QI-QIN-HUI-SAME-FOLIO-AND-BIRTHDAY-20261229.py)普通和优化模式通过。父树 e0901136bd6c52adbcd265dbaaf82fb52a37c6b8。请求 tianwen-han-qi-qin-hui-same-folio-and-birthday-20261229 待远端回执。续查魁钺与火铃、京镗及二限续图、跨年历表与郭景初异文。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜丁庚辛三干实图和火铃异法

d38baf95d3942d7ae927db820a054ad5dbf3f65c 连续性 run 52463856210 / job 162298966157 通过。请求 224c2523bc8e771656f1d7e08702c2c4fd3f4a3b 在 409 文件 2040 条中字面命中 6 文件，无截断。按请求原序逐词命中文件数为 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 1 1 1 2 1 0 1 0 0。checkpoint、manifest、验证程序及范围与本日十三项补记相同。前两次各 14 项通过，本次 13 项通过，综合测试待回查。

[丁庚辛三干与火铃](TIANWEN-R1-NANYANG-TN213-KUI-YUE-FIRE-BELL-WITNESSES-20261229.md) · [22 件定位](TIANWEN-R1-NANYANG-TN213-KUI-YUE-FIRE-BELL-WITNESSES-20261229-evidence.json) · [复算](TIANWEN-R1-NANYANG-TN213-KUI-YUE-FIRE-BELL-WITNESSES-20261229.py)。父树 42dba61d3ec1c0a7e2ece3af4c532c9625c12e34。请求 tianwen-nanyang-tn213-kui-yue-fire-bell-witnesses-20261229 待远端回执。续查京镗例的学堂词馆归属与南阳堂入限岁数。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜京镗的月界与学堂词馆

7810aba36c10c7bfcae2554c431844c1cb53cb19 连续性 run 52465178691 / job 162303323428 通过。请求 c0da4702268c0eb1a3eb9c64d54c0d78eb7d693d 在 409 文件 2040 条中字面命中 6 文件，无截断。按请求原序逐词命中文件数为 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 3 1 1 0 0 1 0 1。checkpoint、manifest、验证程序及范围与本日十三项补记相同。韩秦 14 项已齐，魁钺 13 项通过，综合测试待回查。

[京镗学堂词馆](TIANWEN-R1-JING-TANG-SCHOOL-HALL-AND-TWO-SONG-CALENDARS-20261229.md) · [影印与定位](TIANWEN-R1-JING-TANG-SCHOOL-HALL-AND-TWO-SONG-CALENDARS-20261229-evidence.json) · [月界图](TIANWEN-R1-JING-TANG-SCHOOL-HALL-AND-TWO-SONG-CALENDARS-20261229.svg) · [两历复算](TIANWEN-R1-JING-TANG-SCHOOL-HALL-AND-TWO-SONG-CALENDARS-20261229.py)。父树 358d5da04d28803b2e7883c6fa3e719223a21fdd。请求 tianwen-jing-tang-school-hall-and-two-song-calendars-20261229 待远端回执。续查南阳堂入限、终岁两种标记与《精纪》印堂在日。五 P0、六绑定、完整 NEXT、69 未决与 CLOSED 保留。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜卷22印堂词馆与京例参照边界

36c150757a3288fd9fc4337f10fcfdb841b88cee 连续性 run 52466794612/job 162308643069 实际成功，14/14 Actions success。旧京例请求 053315de1224d0e49bcdb722f6157e3075732649 在409文件/2040条中命中7文件，未截断。SHARDED PASS 25片/5792865 bytes，父检查69/69。此次语义查重发现12月2日§9及12月26日完整集合已覆盖自生自墓、戊申及CNTS OCR；全部重复计数撤回。

[京例交叉控制](TIANWEN-R1-JINGJI-V22-JING-TANG-SAME-NAME-REFERENCE-CONTROL-20261229.md) · [复算](TIANWEN-R1-JINGJI-V22-JING-TANG-SAME-NAME-REFERENCE-CONTROL-20261229.py)普通及-O模式通过。区分《精纪》卷22生位词馆/墓位印堂与《三车》生位学堂/临官词馆，再核卷19非本家印作用域。请求 tianwen-jingji-v22-jing-tang-reference-control-20261229 待承载HEAD回执；候选可能语义重叠，不新增正式来源、原叶或图谱。续查南阳堂入限、终岁标记。完整NEXT、五P0、69 OPEN、六绑定、CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜大限入岁、小限终岁与史传年龄

父 d318633891c4decb8d424f74b7fb6c5de49963c9 连续性 run 52470398188/job162320416126 PASS，SHARDED逻辑a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes/25片；此前京镗查询4f48692429af6c330a9bf0cfdc7b16b28f199bdc在409文件2040记录中4匹配，无截断；写前父14/14 Actions success。前批京镗脚本精确blob 66e885ec013c9dfe32676775a9f19e5e6cf660ce于本轮实际普通及-O复验通过，非回溯前轮本地执行证明。

[卷六双年龄及石崇史传](TIANWEN-R1-NANYANG-LIMIT-AGE-COORDINATE-AND-SHICHONG-20261229.md) · [复算](TIANWEN-R1-NANYANG-LIMIT-AGE-COORDINATE-AND-SHICHONG-20261229.py) 本轮普通及-O通过，脚本blob d0838ad2e47d75a01e3e1f493659187ecac32241。四篇电子受读双年龄，子羔44/45条件性交集反证、旧水二三图独立偏移下界4–5年、史传石崇44/52。新请求 tianwen-nanyang-limit-age-coordinate-shichong-20261229 待承载HEAD回执。未取新原页，不正式准入，不改六绑定、69 OPEN、五P0、完整NEXT、CLOSED。下一步核196R/232R图题与运限格；原图不可得则转独立早期紫微或宋元实际术式。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜南阳堂入岁语义与文山百年可达数

父 cb7718b7bc0e52552cfa1721bc8c6b1bfc2c6c7b 连续性run52472748246/job162328092324 PASS；逻辑ledger a53d6d3c3a82767255a93e513534fd7e9e3732bf /5792865 bytes/25片，石崇查询409文件2040记录1匹配、未截断。13HB run52472748282 初次job162328092540官方图像下载超时，单项重试成功；父精确HEAD全14项CI本轮已回查成功，无门禁降级。

上一轮已存的[孙膑报告](TIANWEN-R1-NANYANG-ENTRY-AGE-SUNBIN-BOUNDARY-20261229.md)与[脚本](TIANWEN-R1-NANYANG-ENTRY-AGE-SUNBIN-BOUNDARY-20261229.py)本轮普通及-O重新复验通过，blob 2fe05bbad5d08634c77befafc0ce97faf5877470 / 9dfa5adb0b4536cbba9e73d238747d0a0ae514f8；入岁/在限岁、八条选定样本7/8、196R和198L候选、进士29/30年文本控制，不重计旧影。新增[文山百年可达数](TIANWEN-R1-WENSHAN-100-YEAR-REACHABILITY-AND-FRACTION-CONTROL-20261229.md) · [复算](TIANWEN-R1-WENSHAN-100-YEAR-REACHABILITY-AND-FRACTION-CONTROL-20261229.py)，blob a14d6f0dadcfbcb56c91f938cc36db437cc53c75 / 9edf6d0685aac332cdb8b0094167e2e38a9079bb；普通及-O一致，两个年代、两换日策略独立事件扫描集合相等。简化相移模型345600，八个100年窗口347399—348083。前向补充15BC线性算术疑点，非古历、非原叶、非作者算法证明。

合并候选查询 tianwen-nanyang-entry-and-wenshan-century-reachability-20261229 待本提交回执；无正式来源或图谱改动，保留69 OPEN、五P0、六绑定、完整NEXT与CLOSED。孙膑原图只在新可得证据出现时再探；文山只在有明确期年定义、独立古代计数过程或历史历表时深裁；下一工作包回归独立早期紫微安星及宋元实际日干术式。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜汉代音律坐标与纳音前史反证

父 1d60b89c5a2d6a8c5528b804ef6c72e90f9e0b55 精确连续性run52475981440/job162338712298 PASS，SHARDED 5792865 bytes/25片，上一查询8492f24cdb8604b24f14493aeca9cd938c5c0a85 409文件2040记录10匹配未截断；写前14/14 Actions success。

[淮南子与京房候选](TIANWEN-R1-HUAINAN-JINGFANG-NAYIN-COORDINATE-FIREWALL-20261229.md) · [复算](TIANWEN-R1-HUAINAN-JINGFANG-NAYIN-COORDINATE-FIREWALL-20261229.py)实测普通及-O输出一致，脚本blob d57ff55981b6d41a4b5fdcb34e97e6c07d03dda1。查重识别旧纳音三算法已完整研究，本次只补上游五个子日配音、汉志引语作用域和京房前12条长度数模型。精确值末端取整8同4差一，逐次截位最大差22；不确定古法舍入。新请求 tianwen-huainan-jingfang-nayin-coordinate-20261229 待承载HEAD回执。未得PDF原页，非正式准入，不变69 OPEN、五P0、完整NEXT、六绑定、CLOSED。回独立早期紫微和宋元日干实际术式，不继续音乐史外围。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜十样锦原页参照与正官六合有向关系

父 3cdc3571319ca8196d46b7b4b9508e86a26e6833 / f638ba0622952612f408c0aab66b3e9cd7082ee8，本轮复查14/14 Actions success；连续性run52479015354/job162348685365 PASS，前请求7d99ed365ef386dfe71c9fc063380d69d8da3a73在409文件2040记录中2匹配、未截断。六权威、逻辑台账a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes与五P0保持。

[十样锦与蔡时](TIANWEN-R1-JINGJI-K3437-V17-TEN-BROCADE-ANCHOR-AND-CAI-HOUR-20261229.md) · [脚本](TIANWEN-R1-JINGJI-K3437-V17-TEN-BROCADE-ANCHOR-AND-CAI-HOUR-20261229.py)，本轮重新实际执行普通及-O且输出一致，已验证本地原字节blob 1f5b4be9b730f3223f4243b1164cef4e14cc85f4 / e2c0c857a4fe4d60495db11411ed1a19ad88b3f1；旧K3-437第110页图像不重复入仓。新增[通会官星六合](TIANWEN-R1-TONGHUI-V5-OFFICER-LIUHE-XUN-DIRECTED-PAIR-CONTROL-20261229.md) · [脚本](TIANWEN-R1-TONGHUI-V5-OFFICER-LIUHE-XUN-DIRECTED-PAIR-CONTROL-20261229.py)，实际普通及-O输出一致，blob 457cf1ddc7534bbf966d24a2fcb9f4eda6465ba4 / 8642bd9a73f2b33b530f8c8503e9a418e56d997c。正官六合、天地双合各60有向对交集30、同旬各12；蔡时异读均唯一年→月。旧原页、旧蔡起干不重计。一次扩大语义扫描超工具调用上限，明确保留未穷尽；新请求 tianwen-jingji-ten-brocade-tonghui-officer-liuhe-20261229 待本提交实际回执后消歧。非正式准入，不增2040来源/408分片、222/222、819/581、69 OPEN或改CLOSED。下一包回独立早期紫微或宋元实际日干术式，不无限细分本段。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜九宫一吉至九厄的跨文本起算及表文反证

父 662c9c64ea91821808955631a3c8231f29d73472 / 2cb7db269bd4483c1060e48947840a3025381f77，连续性run52484742159/job162367789452 PASS，SHARDED逻辑台账 a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes；上一查询409文件2040记录4匹配、未截断。13HB首次job162367789774超时，单项重试成功，父14/14 Actions本轮实查成功。五非台账、storage与manifest保持。

[九宫年龄方向报告](TIANWEN-R1-XUANSOU-SELECT-YAOLUE-NINE-PALACE-AGE-DIRECTION-20261229.md) · [脚本](TIANWEN-R1-XUANSOU-SELECT-YAOLUE-NINE-PALACE-AGE-DIRECTION-20261229.py)，本地实际普通及-O模式一致，blob 682137a340ded421cd054fb31da8e1c1974fedc0 / d47c8ef5cdf838bdac14eb70a06f89320a89d6c4。《中天》男9项明列宫位与震三顺行相合，李纯之题署《选择要略》正文男坤逆、女艮顺两例相合；年龄表194条正文模型22同、互换性别189同，3残字与1缺项不补。李注九名同序而具体算法未证；GK01724_00馆目刊年未详，不与1867选择纪要混同。未取目标原图，不正式准入；新请求 tianwen-xuansou-select-yaolue-nine-palace-age-20261229 待精确回执。既有乙亥字与越南命图研究不重计，无新独立早期紫微图，未改六权威、69 OPEN、五P0、完整NEXT、CLOSED及2040来源。下一包回独立早期实际术式或宋元日干，不重复受阻图源。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜李注34岁行年、翻卦配对及三元旧男宫

父 f14076f567e421160b2b0cd8f333e4725caf6417 / 603b6e9f1b1fe3b9a953911f8f2c73d5546d31f8；精确连续性run52487789250/job162378057950 PASS，SHARDED 5792865 bytes、逻辑ledger a53d6d3c3a82767255a93e513534fd7e9e3732bf；上一九宫请求4657b9910ac9cd949639e8822428b0734f2cd86a在409文件2040记录3匹配、未截断。写前14/14 Actions success。

[李注34岁候选](TIANWEN-R1-LUOLUZI-NINE-PALACE-34-AGE-ANCHOR-20261229.md) · [复算](TIANWEN-R1-LUOLUZI-NINE-PALACE-34-AGE-ANCHOR-20261229.py) 复验普通及-O输出一致，文件blob 2d9b3bb939e270da53831c6a3ca371c42bd44af5 / e40c695b3dbf81deb27297dd4c54d3575c7681d9；新增[李注翻卦及三元旧男宫](TIANWEN-R1-LUOLUZI-YAOLUE-TRIGRAM-FLIP-AND-ERA-ANCHOR-20261229.md) · [复算](TIANWEN-R1-LUOLUZI-YAOLUE-TRIGRAM-FLIP-AND-ERA-ANCHOR-20261229.py)，blob 6a8ad8754f89e2945ccefa9648f673c5ba57ccb2 / 157f6b54aa88c887fd7960af79348373feeeff3e，普通及-O输出一致。八个本卦的单爻闭合循环，64表项62不同，两重两缺；三元旧男与改正表差6(mod9)，女全180项一致，七个受读生年宫实例相容。按后出书所记康熙五十六年改正区分旧新，不据同序证直接传承。新请求 tianwen-luoluzi-yaolue-age-and-trigram-flip-20261229 待实际承载HEAD回执。未穷尽语义查重、未获目标原页，不增正式来源或图谱、不改69 OPEN五P0、完整NEXT、六权威及CLOSED。回独立早期紫微安星与宋元日干实操，停止重复探测本支线。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜《捷览》印16—17三局生日格位限定校读

父 3f1f6598e7dd2c8a38ff67caee92b4a9e8fc696d / f31794c9d5b7759f493dc5059b32c947610e0273，本轮写前复查14/14 Actions success；连续性run52491294557/job162389840370 PASS，前九宫、翻卦请求409文件2040记录2匹配未截断。六逻辑权威、25片台账a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes保持。上一轮两份报告与脚本已经实际存在，不重复入仓。

[本次报告](TIANWEN-R1-JIELAN-P16-P17-THREE-BUREAU-TABLE-COLLATION-20261229.md) · [脚本](TIANWEN-R1-JIELAN-P16-P17-THREE-BUREAU-TABLE-COLLATION-20261229.py)，精确本地blob 2f5c74ae6def4aeff77a0967595d9f760f4e1e78 / c6c89d55dde68ace54e2449025dbd50026ae86d8；容器Python普通及-O输出一致。实际读取既存b7/b8的精确blob、临时EXIF旋转显示，不改原图；金26、木19、水28共73项皆合旧奇逆偶顺，17项折损/遮挡不补。金四20午/30亥与木三11辰/12巳提供跨表反证，仍不关闭TW-OPEN-0061、裁俞樾原刻或确认1581原叶。新请求 tianwen-jielan-p16-p17-three-bureau-20261229 待承载HEAD回执；既有来源附证不静默改权威，非正式准入。2040/408、222/222、819/581、69 OPEN、五P0、全部NEXT与core CLOSED保持。后续转独立早期紫微安星或宋元日干实证，仅有更清晰原页时补读遮挡格。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜捷览三局候选的限定附证事务

固定候选 9e687ff324395aeeda5d9b6138462fb08b4bbd09；连续性run52494053669/job162399169433 PASS，查询409文件/2040条/7命中未截断；实际逐一消歧。两归档JPEG独立SHA256重算一致、73项独立JS复算及442判别配对与既有报告一致。[附证](./TIANWEN-R1-JIELAN-P16-P17-THREE-BUREAU-TABLE-COLLATION-20261229-evidence.json)只追加既有14G来源的限定范围，原字段和先前两附证保持；来源2040/408、Matrix222/222、graph819/581、69未决五P0、完整NEXT及CLOSED保持。manifest仅改该分片blob，view及query同事务绑定新manifest，发布前精确父CI须全成功；新HEAD另验。俞樾目标原页仍未取，暂不重复探测，转独立早期紫微术式及宋元日干证据。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜捷览附证已发布、日干化曜与太阴候选

前轮待发树经父9e687ff324395aeeda5d9b6138462fb08b4bbd09的14/14 CI后已发布 e8d81eb06ec41050cf2f6a574c00905d9bf8ace7 / 2a5d33847ba0dad5f495ea4bccd546402d901fc7；其连续性52525754783/job162506330046 PASS，manifest 1259ba0624de1962cf58cca37440b823c5670f39，查询39ae4b72a245ddda226f73fbb5459ccee5d361f3，409文件2040记录7匹配未截断，69旧事项保留。新提交34项CI须全部验收后才推进活动分支。

[星命溯源日干与太阴候选](TIANWEN-R1-XINGMING-SUYUAN-DAY-STEM-LUNAR-REFERENCE-20261229.md) · [复算](TIANWEN-R1-XINGMING-SUYUAN-DAY-STEM-LUNAR-REFERENCE-20261229.py)，报告blob458ffe7b1a3876022f8b8504f5fcde0e9e27359e，脚本950fb81390f114ab65bd546416a1bb41a68954f3，容器普通及-O实测输出一致。四库系卷四受读、Kanripo页标与《集成》575卷第468数字册第100幅实际图像局部比较；甲天元木与甲己化土赋月共存，日干弱条有局部段界差别。8配对4财4官杀及名义模型12/60同48/60异，非历史全表或效验。未获四库及明刊目标原叶，不断定郑氏元代撰述。新query tianwen-xingming-suyuan-day-stem-lunar-reference-20261229待承载HEAD；不改六权威、2040/408、69未决五P0、完整NEXT及CLOSED。停止重复探测受阻叶，转独立早期紫微及宋元实际日干。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜七修类稿半时阴阳与时支分离

父 c6b9fa14a6ec93e98197deda0ce12be2df4a6988 / 3ae4d71bb225007321e095562d4114c2465801b4，14/14 Actions success，精确连续性52529472015/job162518898389 PASS，SHARDED 5792865 bytes/25片，旧星命溯源查询409文件2040条4匹配未截断；实读四匹配，明确卷四日干参照既登，前向撤回重复传文计数。[本轮候选](TIANWEN-R1-QIXIU-ZI-HALF-POLARITY-AND-HOUR-LABEL-20261229.md) · [结构化证据](TIANWEN-R1-QIXIU-ZI-HALF-POLARITY-AND-HOUR-LABEL-20261229-evidence.json)，三识典及维基受读相互对照，不计独立明本。郎瑛子上四刻阴、下四刻阳不能裁亥重标；两竞争半时解释的12月条件枚举命身均12/12异，旧公式复用不计独立历史新发现。Commons原件、1959目标页截图及容器下载失败，不冒充原叶。新请求 tianwen-qixiu-zi-half-polarity-hour-label-20261229 待承载HEAD。六权威、2040/408、69未决五P0、全部NEXT与CLOSED保持。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜唐代定朔争议及绝对时标敏感性

父 d57489c68dd1dd826f46598dc91cc17085f3b21c / 73d212768085b5320c9c46a84296815e0e9a2403 精确14/14 CI success；连续性52533716264/job162533454597 PASS，七修类稿查询e31a21c7d6c259f3fed435dcead4b69480632836 409文件2040记录0字面匹配未截断、69旧事项保留。零匹配非正式准入。

[唐640年定朔日界](./TIANWEN-R1-TANG-640-SHUO-SOLSTICE-DAY-BOUNDARY-20261229.md) · [脚本](./TIANWEN-R1-TANG-640-SHUO-SOLSTICE-DAY-BOUNDARY-20261229.py)，实测普通及-O输出一致、脚本blob012888162f1470b0e4baf65cf154e8982c042aa3。618傅仁均子半起辰、640差三刻与平朔行政定日分层；旧议奏定位复用。现代TT/UT求根经Moshier专用ΔT纠正后相符，长安附近示例22:55、人为UT+8 23:40，子初日标签不同；非古代观测或实际命盘。新query tianwen-tang-640-shuo-solstice-day-boundary-20261229待精确HEAD回执。PDF截图未取，69未决及五P0、完整NEXT、六绑定、2040/408、222/222、819/581和CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-29｜辛未立春夜子引例与礼仪／时标分层

父 2ad5b112f4a542a84a8e7b5d429deaf98cba8b87 / 4713b1e45d40ad2e1ce21b7c70a2dd2821094bd7；精确14/14 Actions success、连续性52539186685/job162552232414 PASS，上一query d27907573e52d9d089a4ad0ad9b549c1d2ba823d全登记409文件2040条1命中未截断，实读确认旧EXT-TIANWEN-15FF-R11-XINTANGSHU-V25-ZIBAN及TANGHUIYAO-V42-ZIBAN均已登同事件。逻辑ledger a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes；全部六绑定、69未决五P0保持。

[辛未夜子立春候选](TIANWEN-R1-KANGXI-XINWEI-LICHUN-DATE-AND-HOUR-ANCHOR-20261229.md) · [复算](TIANWEN-R1-KANGXI-XINWEI-LICHUN-DATE-AND-HOUR-ANCHOR-20261229.py)，blob 5933c7f4e244bda7e18a1d7bfbe29cbca087d332 / 4f368ef22db99858d5da3ebe70c0c04cafad0f67。旧59235印41—43原页及日旧时新例查重后不再计新增；本轮实际目见同件图，新增历日锚点、丁酉进春、现代Moshier北京示例02-04 02:00:19及同夜子内交节前后年月候选。容器普通及-O实测输出一致。1722《星平大成》及1691时宪历目标叶未得，图书善本书目截图失败，馆目提取不升原证。新请求 tianwen-kangxi-xinwei-lichun-date-hour-anchor-20261229 待承载HEAD回执；不改权威、排盘核心CLOSED、完整NEXT及风险。转独立早期紫微和宋元实际日干，停止重复探测同页。TRANSMISSION_IMPACT=NONE。


### 2026-12-30｜1611《命海全編》卷五月柱锚与惊蛰计日分层

父 289008b3b3fb502ddea7c69d9a636e05a2c8e859 / 319d9d6ebb611af22affa73e0484a99bf9b64a9c，精确14/14 Actions success，continuity52542633053/job162564096121 PASS；逻辑ledger a53d6d3c3a82767255a93e513534fd7e9e3732bf/5792865 bytes；上一请求8054ab4b071a064f844c7b3d7fbc8a67b472fbef，409文件2040记录1匹配文件。保留六绑定、69未决五P0、完整NEXT、2040/408、222/222、819/581及CLOSED。

[研究候选](TIANWEN-R1-MINGHAI-1611-V5-MONTH-ANCHOR-JINGZHE-20261230.md)。实际目验哈佛DRS53263996第四册卷五数字3、4幅，假设二月初五、十二惊蛰与提纲丁卯；确认戊辰、十三岁己巳、女逆丙寅。旧12月8日复算、1611馆目、HY1442序与卷七既登，不重计。竞争现代惊蛰换月模型以丙寅为锚，顺丁卯/戊辰、逆乙丑/甲子；工具内六十干支索引断言通过。不能据孤例证明古代朔日换月、宋元机制或预测效验。原PDF直取失败，公开逐页影像已读但未整件哈希；比较本目标原页未得。新query tianwen-minghai-1611-v5-month-anchor-jingzhe-20261230待承载HEAD实查。TRANSMISSION_IMPACT=NONE。


### 2026-12-30｜《诸书博览》与近代《哲学讲义大全》同算例传文及月锚反控制

父 4548b1fae3066040f352688065433b7cb8c925e6 / cde7b99531b6e2d14abf4752e3a2630cb5323f2f；六权威绑定6/6，continuity52611807157/job162803688644 PASS，63+28测试；精确13/14成功、主CI尚运行。上一请求a9a153e476cd2b92f806abb31dd14d63aa8c9f7d查409文件2040记录5命中已消歧。69未决五P0与全部NEXT保持。

[研究候选](TIANWEN-R1-BOLAN-MINGHAI-PENGYUTING-DAYUN-EXAMPLE-RECEPTION-20261230.md)。复用12月25日1604《诸书博览》目录及前次1611候选；新增卷18下栏受读对照、25/28日机器异读与余1舍余2进、1941目录所列《哲学讲义大全》NLC/SSID传录中的明确交节月柱及同起运岁数例。实际整数舍入、29/30日月长端点与干支复算通过；三个PDF截图均失败，非原叶裁字或独立传承票。不重复登记已知书目、不新增权威来源或图谱边。新query tianwen-bolan-minghai-pengyuting-dayun-example-reception-20261230 待实际回执。CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　甲子年同题两节联核

父 b5cbe6cd3，精确14/14通过，continuity 52613339292/job162808957484 成功，父查询409文件2040条零字面命中。[1504对照](TIANWEN-R1-HONGZHI-1504-JIAZI-PAIRED-JIE-20261230.md)新增年代筛选、两朔与恒气交验、大小月同岁反例和同支时措辞限缩。实颁历04638目标原叶和文本取材关系留待新证。接续宋题日干起例、独立安星图，不改权威来源、状态、台账或图谱，69未决含五P0与完整NEXT保持，排盘CLOSED。查询 tianwen-hongzhi-1504-jiazi-paired-jie-20261230 本地4文件命中，待远端回执。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷二十三计数、书影与传文

父 a2350c809 的 continuity 52676246763/job163019131875 通过，父请求 3cfe2dc2 查409文件、2040记录、4文件命中，未截断，与本地相符。[徒配、日刑和剑锋](TIANWEN-R1-JINGJI-TUPEI-RIXING-JIANFENG-20261230.md)增加三种PDF及集成两幅的核读、60日与720格条件枚举，并回查旧94145卷二中限。保留原字、题名和作用域差异。请求 tianwen-v23-tupei-rixing-jianfeng-20261230 本地只有旧运行号碰撞，待远端验收。未据传本认定宋代实用或更新运行时，既有69未决、五P0、NEXT不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　TN208、TN213 解神与凤阁图位

a2350c809 复查14/14通过。392efa14d 连续性52677481295/job163023221171成功，查询 b263e728 全登记1文件数字偶合，无截断。新[同月异年与双凤控制](TIANWEN-R1-TN208-TN213-JIESHEN-AND-DOUBLE-FENGGE-20261230.md)核13图，合并同输入后七组依年支可重现，依附凤阁与独立起星仍不可分。40双凤、51压墨及酉格天〔將？〕均不校改原录。请求 tianwen-tn208-17-tn213-jieshen-double-feng-20261230 待远端回执。两史独立，69未决、五P0、原NEXT及CLOSED保持。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　甲子例书影、甲申闰月及通法

392efa14d、c5a6d0166 均已核14/14成功，后者书影超时单项重跑通过，continuity 52678149002/job163025423338、查询733b0745 全409/2040命中2文件未截断。[明刊至逢雨亭、1824白露和甲子月通法](TIANWEN-R1-JIAZI-WANJUAN-JIASHEN-BAILU-20261230.md)核16 PDF，诸书博览二十五可读，十后残字不补。两件近代版面均十二。道光四年25气固定差42分条件覆盖22，三处冲突和一处日干异字保留。甲子月与甲己生年不可同时按该页年上起月成立。请求 tianwen-jiazi-wanjuan-jiashen-bailu-20261230 待远端回执。六权威、69未决、五P0、原NEXT及CLOSED保持。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　南阳堂闰十二进士与科录

父d6c772b62连续性52680308100/job163032522733成功，查询fce50bfd全409/2040命中3文件未截断。13HB超时项重跑通过。[243图位与科录](TIANWEN-R1-NANYANG-243-LEAP-TWELFTH-MONTH-1536-20261230.md)核同名两图、限法、四幅参照盘和实录历日。卷三次月法直推与243左相差一宫。木三两图入限约束在所试范围无交集。乙丑科万通同日，戊午乡试四十九名万幾改名通，与甲子乡试解释冲突，不作人物归属。请求 tianwen-nanyang-243-leap-month-1536-20261230 待远端回执。HPA-TIME-010候选并存，69未决、五P0、六权威、原NEXT及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　南阳堂三幅题字与分组火铃

d6c772b62核14/14通过。3144fe280连续性52682045749/job163038215245成功，55a0e980全409/2040命中4文件未截断，13HB读取超时单项重跑通过。[实图与限岁](TIANWEN-R1-NANYANG-MA-CHE-HANG-20261230.md)核16图两PDF。马月优先读三，960至1644庚午无闰二。车题二月酉与命身反序、54入限和63题故分读。杭水二紫寅与台座所许日无交集。火铃分组分星线性系数仅余0。请求 tianwen-nanyang-ma-che-hang-20261230 待远端回执。原NEXT、69未决五P0、六权威及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　严介溪科录与同岁实录

3144fe280核14/14通过。960c29962连续性52683513580/job163043036255成功，12ef3cf8全409/2040命中8文件未截断。[三图与明代科录、实录](TIANWEN-R1-NANYANG-YAN-HU-YIN-DATES-20261230.md)核五JPEG四PDF，严图廿二优先，癸亥五月故与八月表贺、九月上疏自报84抵触。胡宗宪候选生辰只合至日，殷伦姓保留异检。胡、殷移日集合无交。请求 tianwen-nanyang-hu-yan-yin-20261230 待远端回执。原NEXT、69未决五P0、六权威及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷三十二两处假合与时字

960c29962已核14/14。69e9a6a07连续性52685129014/job163048317712通过，796caf0c全409/2040命中6文件未截断。[卷三十二三组影像及集成、袁氏](TIANWEN-R1-JINGJI-DIAOTAISUI-YIJU-HOUR-20261230.md)卷首年本日主实见，胎月日下时字在精纪内部已有两读，假合以亲属语境优先，真假合技法未裁。518400形式对照，年检随域时有21078反向差，固定排除无。请求 tianwen-jingji-diaotaisui-yiju-hour-20261230 待远端回执。两史、69未决五P0、六权威、原NEXT及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷三昼夜气象五本

69e9a6a07已核14/14。ef73ebc27连续性52686737731/job163053552471通过，4ef4e657全409/2040命中9文件未截断。[TW-OPEN-0068局部补证](TIANWEN-R1-JINGJI-DAYNIGHT-FIVE-COPIES-20261230.md)五PDF十二流，抄本先、敗与韩藏同式组無、故均有原字。十五项两读同合，200格有32格可分，不造古例。请求 tianwen-jingji-guishui-daynight-five-images-20261230 待远端回执。史稿前向补记，原NEXT、69未决五P0、六权威及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　邓鍊生卒两重对照

ef73ebc27已核14/14。273fef131连续性52688184778/job163058281927通过，5ed7947e全409/2040命中14文件未截断。[第237幅左图及同卷连登](TIANWEN-R1-DENG-LIAN-240-DAYS-AND-32-DAYS-20261230.md)核13件。正月廿八与十月初二同辛亥差240日，丁丑科录、蔡碑支持前者，实图星位支持后者。卒日差32日，改碑龄则小限与太岁同移。会试246萬幾接上萬通，未改匿名图。请求 tianwen-nanyang-deng-cai-wan-1577-20261230 待远端回执。两史原NEXT、六权威、69未决五P0及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷三岁干与月日时换位

273fef131已核14/14。f30d3174c连续性52690004990/job163064257653通过，a5b72968全409/2040无命中，照片任务52690004935首次超时后已复核通过。[引三命提要末句换位](TIANWEN-R1-JINGJI-SIGUI-POSITION-EXCHANGE-1984-20261230.md)五件原图均有两处日，1974甲寅年3883组名义输入内四种三柱集合各可全达三个分句，另验1984两对。请求 tianwen-jingji-sigui-position-exchange-1984-20261230 待远端回执。旧表及引文不增票，六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷十四遇支与暗合异卷对照

f30d3174c已核14/14。c52754e98连续性52690934843/job163067309468通过，6029973a全409/2040命中14文件未截断。[四神六贵神与暗合](TIANWEN-R1-JINGJI-FOUR-SIX-GUISHEN-20261230.md)四件卷末均生月日時、五分六分，订正12月29日曾例报告的对应面用字。乙申不能同柱。卷十五合干禄结合绝位可选出三处标记，卷十八丙酉证未标仍有合，卷三十三运法丁亥癸巳再见。请求 tianwen-jingji-four-six-guishen-20261230 待远端回执。旧13bo与同书证据不重复计，六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　南阳堂二二〇与四卷排本

c52754e98已核14/14。2aa96f546连续性52692541292/job163072481935通过，f0b86329全409/2040命中4未截断。[安禄山与孔允夫](TIANWEN-R1-NANYANG-AN-LUSHAN-KONG-YUNFU-20261230.md)两种排版、现代转引、旧钞与两种史籍分层，719年闰七月双初九历日可合引文，初七独合图，历史生日未定。四图各4320项排除劫空时唯一合题，孔图加回无解。请求 tianwen-nanyang-an-lushan-kong-yunfu-20261230 待回执。旧表不重计，六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷六114图按年取庚与科忌反查

2aa96f546已核14/14。4dfd311aa连续性52694143664/job163077760818通过，66d980f8全409/2040命中1未截断。[南阳堂十五张庚年图](TIANWEN-R1-NANYANG-114-GENG-FIFTEEN-DOUBLE-KE-20261230.md)193左至250右全筛题年，13图各四单圈，200左缺读忌、224左申戌双科未见禄。四圈未知紫微五解，恢复紫微后14主星内仅日武同相。校X206、229、231。请求 tianwen-nanyang-114-geng-fifteen-double-ke-20261230 待回执。未复原外部原始表，六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷六四化全查与九幅复核

4dfd311aa已核14/14。b2d873f42已核14/14，连续性52695584352/job163082463242通过，df7d7ca2全409/2040命中3未截断。[南阳堂全卷](TIANWEN-R1-NANYANG-114-FOUR-TRANSFORMATIONS-20261230.md)逐图联114题年、月时、图紫微与圈位。109完整图在十八星内分列反查四十项，去任一图、任一幅仍唯一。最少18图，整幅九幅157组。空11项、双值1项。199左宫合字异，204右未淡圈悬置。请求 tianwen-nanyang-114-four-transformations-20261230 待回执。旧庚图与外报不重计。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　韩藏四化原字与学林图诀冲突

bed40aed3连续性52697500469/job163088711421通过，09ce0f34全409/2040命中2未截断。[方书四化、宫图与学林十五张对看](TIANWEN-R1-FANGSHU-TRANSFORMATIONS-AND-TWO-READINGS-20261230.md)核F10、12、85、86原流。X83庚同阴，14张题年同的图中10张单见忌，均合相不合阴。吕氏题年、题月分歧剔出。F12四不得地对A88、X100两列。请求 tianwen-fangshu-transformations-and-two-readings-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　夹命例的落宫冲突

bed40aed3已核14/14。9e0a9a75a连续性52699014873/job163093637172通过，a85e3c2b全409/2040命中6，未截断。[三本对读与三盘](TIANWEN-R1-GUSUIFU-JIA-LIAN-PO-FLANK-20261230.md)核A40右、F49、X44。甲命子，廉亥则破未，破丑则廉巳。空亥借巳可作补充假说，非实坐。A244两盘同见亥未。请求 tianwen-gusuifu-jia-lian-po-flank-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　日月同临、同宫与两种夹命

9e0a9a75a已核14/14。8dd310071连续性52700929527/job163099880120通过，a7096cbe全409/2040命中4未截断。D14取图超时，失败项复跑成功。[问答与命图复算](TIANWEN-R1-MAO-ZHUANGYUAN-TONGLIN-AND-CHANGQU-20261230.md)核F35、55至56、62及A七幅九图。114图中日月同守命、同在对宫各一，昌曲夹11、辅弼夹3。两夹月序奇偶相斥。A237左右两图分别见加会与朝垣。请求 tianwen-mao-zhuangyuan-tonglin-and-changqu-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　茅状元图、年龄句读和十二日之差

43d380775连续性52702174939/job163103975567通过，fc88c5d0全409/2040命中4未截断。[A239左反推与茅瓒日证](TIANWEN-R1-MAO-ZAN-KEJU-BIRTHDAY-AND-SIX-CELLS-20261230.md)科录8及126同叶，志文50至53核名。初六与廿三差12日同支不同干。四种闰月口径各4608日时均仅一解。姓名连接和生时未定。请求 tianwen-mao-zan-keju-birthday-and-six-cells-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　茅瓒的年月异文与日时联动

43d380775已核14/14。3ce9623e8连续性52703273658/job163107591790通过，28567bd9全409/2040命中3未截断。[茅状元的两种日柱](TIANWEN-R1-MAO-ZAN-GUIWEI-YIWEI-TWO-DAY-PILLARS-20261230.md)卷八年干乙己、月支未酉四种组合分列。科录月日与部分通会本相容，南阳堂图与清钞论印相容。申时只作比较。请求 tianwen-mao-zan-guiwei-yiwei-two-day-pillars-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　状元图考四名同栏与闰十二月

3ce9623e8已核14/14。cf6287944连续性52705498000/job163114843270通过，e6866234全409/2040命中7未截断。[附表及五科](TIANWEN-R1-ZHUANGYUAN-TUKAO-FOUR-NAMED-COLUMNS-20261230.md)整幅十六格，四人整格24种配对，原位差1字。林大钦壬子与壬午分列，陈谨两科书直书闰十二月十二，实录朔推丙寅。请求 tianwen-zhuangyuan-tukao-four-named-columns-20261230 待回执。六权威、原NEXT、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　沈坤两载与十名状元互校

cf6287944已核14/14。2ac969fb7连续性52707286068/job163120683180通过，7f13e017全409/2040命中1未截断，外图超时52707286101原提交重跑通过。[卷八九同名及明刻对读](TIANWEN-R1-SANMING-DOUBLE-SHEN-KUN-AND-TEN-NAMED-CASES-20261230.md)十二处全名，十一个本人，十人中五人四柱全合。沈坤前三柱合科录，时分甲子乙亥，星案条另差2560日。丁士美登科录初七合己未。请求 tianwen-sanming-double-shen-kun-and-ten-named-cases-20261230 待回执。原NEXT、六权威、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　卷八九日时题与钱汝京跨幅全柱

2ac969fb7已核14/14。44cc5304e连续性52708932777/job163126089282通过，cc06b7b4全409/2040命中8未截断，外图超时52708932824原提交重跑通过。[两卷七百二十题](TIANWEN-R1-SANMING-720-DAY-HOUR-HEADINGS-20261230.md)转录663直合、50仅夘、7处异题牵涉36条年月小注。明17册12左至13右直书钱汝京己亥日己巳时。请求 tianwen-r1-sanming-720-day-hour-headings-20261230 待回执。原NEXT、六权威、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　七对原本传与星案传及孙范两科

7c80df9c6连续性52710167647/job163130157083通过，47eccebb全409/2040命中9未截断。[七对与两旁注](TIANWEN-R1-SANMING-SEVEN-XINGAN-PAIRS-AND-SUN-JIGAO-20261230.md)八九两卷17处检词，在双行小注16处，七组候选。《集成》所查同组全合原本侧，明刻孙例却在己酉题下直列己卯。嘉靖两年原历与科录分别合孙己卯、范辛亥。请求 tianwen-r1-sanming-seven-xingan-pairs-and-sun-jigao-20261230 待回执。原NEXT、六权威、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　唐皋谱载时辰与姚淶两种月时

44cc5304e、7c80df9c6均已核14/14。18122225e连续性52711526971/job163134694397通过，8cf7e340全409/2040命中10未截断。[唐姚二例](TIANWEN-R1-TANG-GAO-CLAN-HOUR-AND-YAO-LAI-MONTH-20261230.md)按唐宸先行研究回查谱中午生子卒，甲戌科名与日柱分读，比较姚淶两书丁巳月乙未时与《三命》戊午月己丑时，卷八乙丑留原。请求 tianwen-r1-tang-gao-clan-hour-and-yao-lai-month-20261230 待回执。原NEXT、六权威、69未决五P0及生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　五候选月界的条件签名

父8edc424精确14/14 PASS，52713518414/job163141331176 SHARDED PASS、69旧事项保留、409/2040、姚请求086f7539命中8未截断。[五候选月界](TIANWEN-R1-MONTH-BOUNDARY-FIVE-POLICY-DISCRIMINATION-20261230.md)三案签名100/000/011/011/010，四组；人工控制可分五组，两异读同时采用降至2组。只作既有证据整合与形式反证，非新原叶。新联合请求待精确CI。完整NEXT、六权威、69未决五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-30　星學正傳与星學樞要七起例同序候选

父6e48999连续性52783222601/job163377224298通过；上轮联合请求409/2040命中35、明细截断。[七起例与三锚点比较](TIANWEN-R1-XINGXUE-SHUYAO-ZHENGZHUAN-ZIWEI-ANCHOR-20261230.md)以NA09025正傅一、370-0040第27册69及89幅索引定位，原页未得。共享年支安紫微候选，龙凤生时/流年疑读与三台八座动态参照的1728组抽象比较PASS，三锚全异1320组。新精确字面请求待发布CI。全NEXT、六权威、69未决五P0、生产CLOSED保持。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　PR395补证归档及越南1938年书目候选

父0636a4f活动continuity52789740321/job163399560510 PASS，SHARDED 5792865 bytes/69旧事项保留；24词409/2040、4命中无截断，实际核四分片，NA09025卷一同URL复用。[三轮PR补证原样存档](TIANWEN-R1-PR395-RESEARCH-SUPPLEMENTS-ARCHIVE-20261231.md)及[越南喃文书目年代](TIANWEN-R1-VIETNAM-NOM-BIBLIOGRAPHY-1938-AND-LOCALIZATION-20261231.md)核2006论文印5/8/15、1938目录短题与AB.424长题，官方R.293与VHb.167目录另核，AB.180仅索引候选。新联合请求待精确CI，六权威、69未决五P0、完整NEXT及CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　南阳堂四化读数替换的竞争距离

[40项距离与整幅相关性](TIANWEN-R1-NANYANG-SIHUA-READING-ERROR-MARGIN-20261231.md)复用已核114图两固定blob，109完整图与444单值字段，七项最小替换2处；乙科/戊禄各有同幅两侧的最坏追平路径，旧图208/228本轮取图失败。计算PASS，不重报既有去一图或最小九幅。准备于PR396候选33d4860之子，待该父门禁、精确新CI；沿原注册请求，六权威、69 OPEN五P0和完整NEXT不动，生产CLOSED。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　双风险幅排除及不重叠四化全表复核

[双组验证](TIANWEN-R1-NANYANG-SIHUA-DISJOINT-FOLIO-CONTROL-20261231.md)承接9f45181，固定两录入blob；删208/228后105图56幅、40列唯一一致，另删任一幅56/56 PASS。14幅28图、12幅22图两组不重叠且均全表复现。仅同版形式验证，原图访问仍阻，停止重复探针，转其他独立文本。六权威、完整NEXT、69未决五P0、CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　钱薇《海石先生文集》子平叙述候选

父37d361d活动连续性52894511184/job163754319528 PASS；前越南查询409/2040命中1未截断，13ZV的AB.424旧登记复用。[钱薇书信](TIANWEN-R1-QIANWEI-HAISHI-ZIPING-TRANSMISSION-CHRONOLOGY-20261231.md)校两电子段界、1614三个馆目及与沈诚说的条件时间约束；无新宋元原叶，非师承裁定。新24词查询待精确回执。六权威、69未决五P0、完整NEXT、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　胡炳文弘治本目标页补证

[1489善本02568第2册第3—4扫描幅](TIANWEN-R1-HU-BINGWEN-HONGZHI1489-ZHUJIAN-FOLIO-20261231.md)实际读书影，三处核心与清四库相合，旧题候选送談星汪孔昭序。原件字节未得，未另计新作品；继承待验PR398父6943734，保留钱薇查询至精确回执。69 OPEN五P0、全部NEXT、六权威及CLOSED不动。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　弘治本补证接入及卷19长生财五候选

父6943734活动连续性52899739966/job163771350065 PASS，钱薇查询409/2040、命中1根NCPSsd裸号12098非目标馆号。旧影像52899740024在线超时，已申请同作业重跑。[弘治本](TIANWEN-R1-HU-BINGWEN-HONGZHI1489-ZHUJIAN-FOLIO-20261231.md)原报告blob保持，[长生财五候选](TIANWEN-R1-JINGJI-WAICAI-CHANGSHENG-FIVE-MODEL-CONTROL-20261231.md)清四库0810册262幅实际图读两例，工具600组形式复算PASS，不能唯一识别其全表或年日锚点。新联合请求待精确回执。完整NEXT、六权威、69 OPEN五P0、生产CLOSED不动。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　卷16名位马与驮宝两种参照层

父9415280连续性52902890715/job163781682189 PASS，16/16 Actions成功；弘治及外财查询409/2040、4命中文件未截断，已核旧韩国物件、卷19两退神受读、朝鲜镜像及胡炳文四库记录。[参照层候选](TIANWEN-R1-JINGJI-TUOBAO-MINGWEI-HORSE-REFERENCE-CONTROL-20261231.md)复用已登记三马章，读明通会另一干财支路，实际JS 3600组合PASS，HF/HN各60、交8，两并列候选68/106。原叶、日时范围与丁亥/癸亥仍未裁，待新全库字面请求回执，不作为全域语义去重或正式准入。六权威、完整NEXT、69 OPEN五P0、生产CLOSED不变。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　俞樾三处方向的联合识别

父9639de0连续性52905835444/job163791300221 PASS，驮宝查询409/2040、1命中旧马法分片，主CI仍在Full unittest。[俞樾方向控制](TIANWEN-R1-YUYUE-FUBI-CHANGQU-BAZUO-JOINT-DIRECTION-CONTROL-20261231.md)重用15BW旧登记，实际核三处电子顺／逆与邱文巳亥月同舍，JS 4320抽象组合PASS；八座端点相同60组中50组掩盖右弼差异，2500组联合辨别全部8种，台辅封诰12/12等价正控。1883替身原页未取，另两馆目及CTP仅候选，待新CI查重；无早期独立新增原页。保持六权威、完整NEXT、69 OPEN五P0、CLOSED。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　《五行精纪》卷十三真官印的重合反例

父494de0e连续性52907306535/job163796081082 PASS，俞樾query409/2040、4命中文件；旧照片任务urlopen超时已对原run52907306793重跑，最新父13/14。[天定印与真官印](research/TIANWEN-R1-JINGJI-V13-TIANDINGYIN-DAY-HOUR-REFERENCE-CONFLICT-20261231.md)复用已有物件及近题，核维基、国图06857、2621、恬裕斋受读，720名义日时复算PASS；纳音印名3/3、真官印三／四条落5／6组，丙辰壬辰前后相反，己亥两时条件重合，另两标签非指定日时。四大福神乙日上等丙／癸异文保留。未取得原页，全域语义查重未完成，新字面请求待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　卷十〈看命口诀〉月本／年本与转趾的书影复核

父25d28a6 14/14 Actions成功，连续性52908670040/job163800563546 PASS，卷13 query409/2040、2命中旧馆藏。[卷十原图补证](TIANWEN-R1-TONGHUI-V10-MONTH-ROOT-ZHUANZHI-FOLIO-CONTROL-20261231.md)实际看国图66547第2–4幅及清集成第28幅，月本日主、庚申庚寅、丁亥月冲禄工作读；四库原图仍未取。3600柱对、43200名义日时岁复算PASS，日或时全同1428、同或同干支冲2832；不裁历史算法。继承旧卷十研究与原未决，新联合查询待精确CI。六权威、69 OPEN五P0、完整NEXT、CLOSED不变。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　《斗数观测录》两例与术式实操层

父41c1553连续性52924947458/job163853703661 PASS，通会卷10 query409/2040、1命中旧万历同系列，父13/14。[近代两例](TIANWEN-R1-GUANCELU-ZHUZIQIAO-LUZU-FOURTEEN-STAR-AND-LIMIT-CONTROL-20261231.md)实际打开已登记48693的零基15、17书影，JS复演朱例同梁身命、羊刃官禄、两顺限及三奇三方四正；吕例太阳守命、天同身巨门对及名义月时柱相合。非新古本、非实际生辰认证或效验，不重计旧15DH两例。六权威、完整NEXT、69 OPEN五P0、CLOSED保持，新字面查询待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　紫微紫炁异名、垣局及12/28年反证

研究基线41d1f1e连续性52926554587/job163858951181 PASS，观测录query409/2040、3命中旧登记，13/14；写前并发4483208仅增跨术数导航，经复核保留为父。[紫微紫炁分层](TIANWEN-R1-ZIWEI-ZIQI-NAME-PERIOD-AND-ENCLOSURE-DISCRIMINATION-20261231.md)实际核晋书卷11、续道藏、三辰、星学大成卷2/19、图书编及七政算旧表；明确异名歌与木土/木炁垣局不同语境，JS 14112抽象相位控制PASS，联合84年。国图卷168缩图不可取，未获新原叶、未完成全域语义查重，字面请求待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　《范围数》明刊06587起例数字书影

父8be86ff连续性52928484364/job163865242172 PASS，紫炁query409/2040零字面命中未截断，父13/14。[原页及编码](TIANWEN-R1-FANWEISHU-06587-QIAN-KUN-NUMERIC-ENCODING-FOLIO-20261231.md)核Commons明刊第1–4幅；先天1844、后天303、合2147重放，乾数局部模型518400名义柱标签、1182不同合数，信息压缩反例。旧韩国图式、1430书目和赵迎归属不重计；未得整PDF及本地哈希、未穷尽历史语义去重。六权威、完整NEXT、69 OPEN五P0、CLOSED保持，新query待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　《太黅》地域分气及浙江传文对照

父b9c02b8连续性52929782614/job163869485148 PASS；范围数query409/2040、8命中文件未截断，逐文件消歧为4书目关联及4裸号命中文件。父13/14。[地域参数候选](TIANWEN-R1-TAIJIN-REGIONAL-QI-LATITUDE-AND-TIMING-WITNESS-20261231.md)实读06596A与ZJLib第2册PDF索引（截图3次失败），补旧三/二日、83/82刻传文支持；核五方分气、气至13日、四库六经奥论归属反证及太阳几何，独立JS PASS。非新增古叶或完整地域修正规则，六权威、完整NEXT、69 OPEN五P0、CLOSED不动，候选query待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　蔡京郑氏子旧例：崇天、纪元历分支与异地负控

父ea061bd连续性52931258692/job163874395579 PASS，太黅query409/2040、1命中旧郑樵通志目录分片；照片超时原run52931258561重跑恢复，父13/14。[宋历边界复核](TIANWEN-R1-CAIJING-ZHENGFEN-1047-1107-CHONGTIAN-JIYUAN-MONTH-BOUNDARY-20261231.md)复用旧同柱校历，不重计；1047气策两支、1107立春壬辰563/1080日及现代星历Python PASS，日本历表初六与宋历初五不可混用。本例不能区分朔日/交节月界，气策异文、原叶及人物出生档案未闭合，候选query待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED不变。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　曾布四亥及崇天历五重约束

父902a1c7连续性52933153240/job163880668539 PASS，蔡京query409/2040、1命中旧SONG-FOUR-PILLAR分片；照片run52933153236重跑仍超时，父13成功1失败，保留门禁。[曾布1035条件复核](TIANWEN-R1-ZENGBU-1035-CHONGTIAN-QICE-CROSSCHECK-20261231.md)复用已登记四亥，核辛亥朔、崇天5314/2314及五条算术约束，JS实际PASS；现代Swiss Ephemeris本地实际运行，立冬候选前后分支丙戌/丁亥。初一为四柱条件逆推，非独立生日；未取得新增古叶、未裁月界，新query待CI。六权威、69 OPEN五P0、完整NEXT、CLOSED不动。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　王应麟同名排除及出生纪日控制

父b222f55连续性52935607698/job163888940359 PASS，曾布query409/2040、3命中文件逐项消歧，父13/14。[王应麟同名](TIANWEN-R1-WANG-YINGLIN-HOMONYM-AND-BIRTHDATE-EXCLUSION-20261231.md)固定Kanripo卷8/118a苏抚，南宋自志与圹记的癸未七月庚午；明实录1615巡抚应天同名官，JS校1223七月29非19及1543条件反推PASS。明人确切生年、原叶和版次未核，无新宋元月界例，候选query待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　宋太谏归属候选与李锐奉元术朔节窗口

父0092c40连续性52937510972/job163895228383 PASS，王应麟query409/2040、2命中已消歧（大统历裸号、困学纪闻旧史论），父12通过1运行1照片超时失败。[奉元与1092年窗口](TIANWEN-R1-SONG-TAIJIAN-FENGYUAN-1092-MONTH-BOUNDARY-WINDOWS-20261231.md)复用已登记三车旧例，核宋齐愈官称与1127事件、李锐后出补修奉元及玉海1094颁观天；JS 13转月、64完整日窗口PASS，候选1093-01-07不具辨别力。未得独立生日、目标原叶或官历，候选query待CI。六权威、69 OPEN五P0、完整NEXT、CLOSED不动。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　沈括奉元改历与宋辽29日异标签

父df507fd连续性52939855020/job163903082023 PASS，宋太谏query409/2040、1命中旧14W三车影像，父13/14。[宋辽置闰反证](TIANWEN-R1-FENGYUAN-SHENKUO-1077-1078-SONG-LIAO-INTERCALATION-CONTROL-20261231.md)以笔谈、长编、辽史与朔表核1078岁首错29日；李锐补修冬至2/2、平朔3/6，第四区间无中气；Python精确分数实际PASS，现代星历另控。非新命例或完整官历、原叶未获，未改变权威，69 OPEN五P0、完整NEXT、CLOSED保持；新query待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　玉井现代360表逐干总量及题署反证

父e23d60b连续性52941172027/job163907493654 PASS，宋辽query409/2040、1命中旧苏绎分片已消歧，父13/14。[玉井360表反证](TIANWEN-R1-YUJING-MODERN-360-TABLE-TEN-STEM-MARGINAL-AND-ATTRIBUTION-CONTROL-20261231.md)复用13ai及12-02约束稿，实读四库系Kanripo固定文本、2016现代完整表、星学正传注解题署。JS实测十干10/10与同文目标不符、16日最小转移两解，不能唯一修表。明刊PDF及集成截图仍受阻，未获新原叶、未完整语义去重，新字面请求待CI；六权威、完整NEXT、69 OPEN五P0、CLOSED不变。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　陶凯永丰地域与1349任职补证

父4b57505连续性52942730065/job163912714522 PASS，玉井query409/2040、5命中（67186旧通会、NA09025旧星学各篇）消歧，父13/14。[永丰补证](TIANWEN-R1-TAOKAI-YONGFENG-1349-OFFICE-AND-YEAR-DAY-WITNESS-CONTROL-20261231.md)复用旧准入陶凯四记录，新增嘉靖府志1349建厅、县志地域/官表、总目1347授教谕及身份异文；43241与210347正文索引定位，截图及缩图均失败。不能强定《送张伯达序》写作年或独立宋元实际命例。候选query待CI、六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　《五行精纪》卷24劫头财鬼与分聚参照

父5b5e17c连续性52944315421/job163917992806 PASS，陶凯query409/2040、2命中已消歧（期刊ISSN、陶凯旧四条），父13/14。[劫头财鬼](TIANWEN-R1-JINGJI-V24-JIETOU-CAI-GUI-REFERENCE-AND-EDGE-COUNT-CONTROL-20261231.md)核维基完整20+20表、国图06857/2621及恬裕斋异读、通会明刊平行；JS 3600柱对与43200年日时形式控制PASS，同量异参照、纳音交集及分聚有向边反证。原PDF/目标原页未得，未完整语义去重、候选query待CI；六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　1584《名义考》夜子时直接原页补证

父ceea302连续性52945867443/job163923175495 PASS，劫头query409/2040、2命中已核旧K3-437及06857卷24羊刃；父12成功1运行1馆方照片网络超时。[名义考原叶](TIANWEN-R1-MINGYIKAO-1584-NIGHT-ZI-FOLIO-CALENDAR-NATAL-REFERENCE-CONTROL-20261231.md)实际目读国图02117黄中色1584刻本第29幅及三邻幅，历日、节气、命术用日区别和同页百刻；另王兆云/申居郧受读保留依存。无新增独立紫微亥重标原页、无图像本地哈希或正式准入，新query待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　成化十八年小满夜子初二刻的可执行对照

父0c30984连续性52948105364/job163930680438 PASS，名义考query409/2040、1命中已消歧为梁湘润旧书目子串，最新14/14通过。[1482刻序](TIANWEN-R1-SHIQIE-1482-XIAOMAN-NIGHT-ZI-KE-ORDER-CONTROL-20261231.md)复用12BH/BN原始问题及旧刻窗，新增实录前冬至壬辰、立春戊寅、四月己亥朔和大统平气小满甲子9868.75；整数JS PASS，末置小刻初二/前置初三，06286/FB.108.12(14)/NGJ官历仅定位、未获目标原叶。不新计正式来源或裁紫微亥重标，69 OPEN五P0、六权威、完整NEXT、CLOSED保持。新query待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　俞正己1481改历议的十九年周期反证

父c99c9b6连续性52951029821/job163940458324 PASS，筮篋query409/2040、1命中旧登记；父12通过1运行1照片网络超时。[改历议反证](TIANWEN-R1-YU-ZHENGJI-1481-NINETEEN-YEAR-CYCLE-AND-OFFICIAL-DATE-CONTROL-20261231.md)补1482中朝四/五月朔、印417—448馆目，核1478/1497实录礼仪日与两提议干支差12日；JS整数19年/235朔差0.081855日PASS，另本地Moshier实际冬至至后朔超过11日。未获1482官历原页、独立紫微亥重标或新宋元命例，不新计正式登记，六权威、完整NEXT、69 OPEN五P0、CLOSED保持，新query待CI。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　西征庚午元历里差与跨日算子控制

父6428cf4连续性52953019337/job163947060708 PASS，俞氏query409/2040、1命中旧国图历日汇编；父13/14。[里差研究](TIANWEN-R1-GENGWU-YELU-LICHA-LOCAL-CLOCK-AND-CALENDAR-OPERATOR-CONTROL-20261231.md)实际核元史卷56/57、耶律进表及西游录、郭津嵩2021论文转载及北大书目；JS 5230标签进退日与里差算子位置PASS，现代经度对照约42分差。未获新目标原叶、不等同现代真太阳时或已颁官历，新query待CI；六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　玉井禄宾马将三步复合参照

父d588189连续性52954930379/job163953414941 PASS，里差query409/2040、2命中已核根既有寻斯干原登记等及草木子；父13/14。[马将专题](TIANWEN-R1-YUJING-LUBIN-MAJIANG-YEAR-DAY-COMPOSITE-REFERENCE-20261231.md)核固定WYG 69a/b、集成622、明刻数字残文，丁巳岁丙日例与年马年干遁、日干评价相容；JS 3600柱对反证PASS，前一断言预期纠正后四模型同值180。未获目标原叶或新独立宋元日干证据，保留题署与术名边界。新query待CI，六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2026-12-31　G893 P0 L132后出数表影像补证与徐安刊定位

父5531ba2连续性52956553668/job163958887958 PASS，马将query409/2040零命中未截断，父13/14。[L132新数表旁证](TIANWEN-R1-G893-L132-XINGYUNLU-33789-FIVE-ROW-FACSIMILE-CONTROL-20261231.md)实际核33789印页769第130—134限5/5与旧13KC同值，整数比较PASS；后出排印具体底本未绑定，不能代替1600徐安原叶。06270全本/06271存前26卷、08938第19册116218著录1599、371933及天津1607另一物件分层，相关明刊原图未取得。P0 0005具名原版5/6、最终裁决0/6不动，六权威、69 OPEN五P0、完整NEXT及CLOSED保持，新query待CI。TRANSMISSION_IMPACT=NONE。

### 2026-12-31　G893 33789旧登记纠偏及端点反证

父49f58a8连续性52958159967/job163964169268 PASS且14/14通过。前query409/2040、5命中无截断：33789为13YZ旧1936本、371933旧13TK、06273旧1608对照、数值旧登记、庚子另一书。前稿已前向订正，复用13UZ/13UW原册序跋与p19证据，非新物件。[端点校验](TIANWEN-R1-G893-XING1936-TABLE-BOUNDARY-ENDPOINT-RECIPROCAL-ERRATUM-20261231.md)实际截图同33789第67/70/71/79/82幅，区分A/B表；B表0/167与1/166四对跨侧工作读相同，JS条件倒数6/8相容，12071→679214两栏各残差−100，通常显示舍入/截断包络均不能包含此值。无新增原生图像SHA或独立徐安1600目标叶，保持具名5/6、终裁0/6；六权威、69 OPEN五P0、完整NEXT、CLOSED不动，候选query待CI。TRANSMISSION_IMPACT=NONE。


### 2027-01-01　《渊海子平》起通年／月干参照及虚邀

父a856158连续性52964391215/job163984794699 PASS，14/14成功；1936端点query409/2040、1命中既有13YZ分片，前向纠偏保持。[起通参照](TIANWEN-R1-YUANHAI-QITONG-MONTH-STEM-YEAR-STEM-REFERENCE-20270101.md)复用14T/15AU安命、既有SDZJ0626与149610登记及99036旧物件，实际目验99036印33；JS 8640输入年遁/月遁同1728异6912，甲子月例年乙卯/月丁卯，保留原句解释竞争。虚邀及六支组语境分离。1600原刻目标及独立宋元原件未获，未穷尽全域语义，新query待CI。六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2027-01-01　《通会》子遥巳禄的禁忌与例外

父2ac5252连续性53010465220/job164138729926 PASS；起通query409/2040、7命中旧登记或传承路径逐项消歧，父13/14。[樊继祖及卷6/8例栏](TIANWEN-R1-TONGHUI-ZIYAO-SI-FANJIZU-BLOCKER-AND-EXCEPTION-CONTROL-20270101.md)复用12-27明刊遥合，固定四库文本6a/1b核年庚与禁忌、制化例外，JS十组工作标签合法9、严格禁字3/4通过，另720抽象条件对照。0006699登科录与明刊目标页受阻，1480二月十四为待原录候选、朔节均卯，不裁实际命例或古法。新query待CI，六权威、完整NEXT、69 OPEN五P0、CLOSED保持。TRANSMISSION_IMPACT=NONE。


### 2027-01-01　冲合禄马替代路径与填实边界

父3286eca连续性53012256637/job164144725405 PASS，子遥巳query409/2040零字面命中；父12成功1运行1照片超时。[冲合禄马局部条件](TIANWEN-R1-TONGHUI-CHONGHE-LUMA-ALTERNATIVE-OPERATOR-AND-FILLING-CONTROL-20270101.md)实读明刊电子及固定WYG卷6 10a–11b，乙日子辰合起申庚可不另寅冲，四组工作读及疑字保留；JS 51840名义乙日标签中无申/明庚余30000、仅冲7020仅合774两者84，形式反证PASS，不作全格。目标原页、引书底本及作用域未闭合，六权威、完整NEXT、69 OPEN五P0、CLOSED保持，新query待CI。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[照胆篇财帛宫](TIANWEN-R1-XUDAOZANG-GUANSUO-ENCOUNTER-AND-TRINE-20270101.md)。14I同册PDF49、52、87见双行小字、限若相逢及禄贯三方照。取歌诀贵字，贵印库对贯顺差6/5/1；重排自由平移的可达性不能认证起限。兼形、三方所指、跨层保留。根加408片本地查重5文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卯宫与命坐刃](TIANWEN-R1-XUDAOZANG-MAO-MING-AND-BLADE-20270101.md)。国图167册40–41、95对涵芬楼38–39、93，另核1926刊记与原流。卯时卯宫只十月，单命卯十二月各一时。酉七刃虚同卯若再加命卯只午。自刃排法未证。仍用旧来源，根与408片本地5文件命中，远端待验。69 OPEN五P0、六权威、NEXT、CLOSED不变。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卷十三天定印四件影像](TIANWEN-R1-JINGJI-V13-TIANDINGYIN-FOUR-WITNESS-20270101.md)。2621第39–40、06857第80–81、藏书阁20–21、CNTS第51–52均见乙某日见辛时。丙辰壬辰冲突稳定，条件性交集随己亥小注及“一時”异读为1/2/3。书影关系、日时范围待证。根及408片实检5文件命中，远端待验，六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[名福条禄干及十干表](TIANWEN-R1-JINGJI-V13-MINGFU-LUGAN-20270101.md)。N39、Q80见庚，K19、C50见寅。月生年兼阴阳相异12项与后表10项交9，年上起月至禄支再取年生禄干只余甲己癸。丙行、日时参照及引书待考。根加408片命中5文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[凤凰池与四建一字](TIANWEN-R1-JINGJI-SIJIAN-YIZI-PILLAR-FIXED-POINTS-20270101.md)。N41、Q82、K23、C54四建段8/10项之别。四同交集十组，十组均经项目真太阳时复排；己酉、乙酉与真土分存。人物、引书待校。根及408片命中5文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[凤凰池人物与宋历](TIANWEN-R1-JINGJI-FENGHUANGCHI-SONG-CANDIDATE-WINDOWS-20270101.md)。十年节月命中5，宋常月命中3，另核991闰二、1018闰四与1258差日。两位杨氏年龄不合，未定人。研究回算独立于生产年份范围。根及408片命中5文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[会天历立夏与白露](TIANWEN-R1-HUITIAN-1256-TERM-AND-DAILY-COLUMNS-20270101.md)。国图111520与221374见其夜子初二刻。旧数组校六项，表与逐日栏各24合干支、互合23，白露初八与初七两存。刻制、传抄关系与术式换日未定。根加408片命中5文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[白露建除与寒露异文](TIANWEN-R1-HUITIAN-1256-JIANCHU-BAILU-20270101.md)。两件各23对，十二中气均顺进，卷首节日重名11/11与10/11，八月初八换建。日栏不能裁命书换刻。根及408片命中1文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[李氏会天补术与候日](TIANWEN-R1-HUITIAN-1256-LIRUI-PENTAD-RECONSTRUCTION-20270101.md)。元史积年与淳祐十二年数相接，卷首24、另46候日合。去掉全部气日，23项唯一落日，立夏跨夜。未复原宋术全法。根及408片命中2文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[会天历三件时刻](TIANWEN-R1-HUITIAN-1256-TERM-CLOCK-INTERVALS-20270101.md)。百刻固定相位21/24、21/21、21/21，活动相位有反例。宛委本另见白露、寒露分栏异同，传抄链未定。根及408片命中4文件，远端待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[会天历土王与卦气](TIANWEN-R1-HUITIAN-1256-TUWANG-AND-GUAQI-20270101.md)。四土日三法同日，卦气年内58处合，列异年三处判别点待证。根及408片命中4文件，远端CI待验。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[国图67186人元分日原页](TIANWEN-R1-SANMING-67186-YUJING-AND-QINGMING-20270101.md)。既登万历本核26至29幅，酉丁三、子壬五、丑己十八，实表356；分存主气说及四季反例。根及408片命中根1件，远端CI待核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[人元四件影像与圈点](TIANWEN-R1-SANMING-NCL06589-CADAL-RENYUAN-20270101.md)。表内36/37同，酉丁三、五各有图证，台湾藏本有断处。根及408片命中根1件，四库两份数字对象未计独立传承。远端CI待核，六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[论大运两藏本原页与1504闰四月](TIANWEN-R1-SANMING-DAYUN-WANLI-63-AND-LEAP-20270101.md)。补12OV目标页，14朔验360日，立春反证并例。根及408片命中4文件，远端CI待核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[王注二十一月的字序和约法](TIANWEN-R1-LUOLUZI-WANG-21-WYG-AND-AGE-20270101.md)。文渊阁809印108–109、国图20674印二至四及集成470第48幅核图。W 同栏是日月運，M 月是日運，约法另读。精纪重句未定，转独立早期紫微或宋元日干。根及408片请求本地命中6文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卷一刑异并行与身命二宫](TIANWEN-R1-XUDAOZANG-XING-YI-AND-TWO-PALACES-20270101.md)。两件各13幅，毛哭明说同宫。刑异同支限二、八月，五名至少三处。财帛两对在本宫与三合下同进同出，迁移三名加对宫仍不全收。待明注或可区分例盘。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[天虚与九吉、天福酉位刑异](TIANWEN-R1-XUDAOZANG-XU-FU-BINGXING-20270101.md)。四件44幅。年圈九吉无一与虚同支，异虚在寅年四月可同申。天福在酉见刑异，宽式限七、九月。续查戌位庙旺的作用义。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[四言歌、两张十七名表与天虚在戌](TIANWEN-R1-XUDAOZANG-RUGU-LISTS-AND-XU-AT-XU-20270101.md)。64幅，前后表共16名、合18名。十吉仍无同虚者，得所试验24种年月。复核鸾与双鱼。下查富门、雷门条件。根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[富门、雷门同位的限度](TIANWEN-R1-XUDAOZANG-FUMEN-LEIMEN-AND-MAO-20270101.md)。两书六件38幅。刑虚、刃虚、刑刃虚在卯的年月全同，仅看盘面不能定主语。兄弟与命另试，《三命通会》卯为雷门仅证用语。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[“万派流东”能不能有四柱纳音水](TIANWEN-R1-LEIMEN-LANTAI-DAY-HOUR-AND-DAOFA-20270101.md)。《道法会元》卷129两件同图，《图书集成》卷591六幅。排除实卯，纳音三水96、四水0，四干水28。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[“脱体化神”列了五十八柱](TIANWEN-R1-LANTAI-TUOTI-58-JIASHEN-YIYOU-20270101.md)。新增3161册核图，469册同栏对读。甲申乙酉同篇归类可定，得前后不定。母腹正反七项与十三项推演分列。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[“火不死”为什么有两种读法](TIANWEN-R1-JINGJI-V7-HUO-BUSHENG-BUSI-MANUSCRIPTS-20270101.md)。卷七五件十五幅，甲寅俱见。丁酉与辛酉分存，自表三件题尾绝死与行尾死绝有别。不以数量定祖本。根及408片命中11文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[同卷为什么既见丁亥又见丁巳](TIANWEN-R1-JINGJI-V7-GUANGXIN-DINGHAI-DINGSI-EARTH-20270101.md)。两件印库长读与三件短读相差22字。四组土位24种方案无全合，丁亥五件同见。根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[丁巳的一土与二火](TIANWEN-R1-JINGJI-SANMING-DINGSI-TWO-FIRES-20270101.md)。八文件21幅，丁亥临官与丁巳自绝两书对读。2621和06584同页影组不重计。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[同一书目两条紫微，另一书目另列紫薇數](TIANWEN-R1-XUSHI-YUEQINGLOU-TWO-ENTRIES-SIX-JUAN-20270101.md)。107264图43、47及106974图66从检索回到栏线，19栏、16图复核。第二册图2卷三、图68左起卷四，作者与卷界仍待实书。根及408片命中12文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[万历壬寅序能否给斗数六卷定年](TIANWEN-R1-XUSHI-1602-TIANQI-SAME-LEAF-LAYERS-20270101.md)。107215、107264、107265、107266四件18图核七卷题，斗数同叶邻款及四种入目次序反例。保留两条各自未定年。根及408片命中7文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[天哭与天库恒合，田宅歌还要不要天贯](TIANWEN-R1-XUDAOZANG-TIANZHAI-KU-GUAN-LIUHE-20270101.md)。167及驅全16图核天意与天異、哭下小注和库贯照身。六合、邻宫与六种配对反例通过，禄贯以福为中心仍零。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[每组三合必有杖异毛刃之一，怎样读三方无凶曜](TIANWEN-R1-XUDAOZANG-TIANLU-MAOTOU-AND-THREE-SIDES-20270101.md)。两件32图核毛头跨页句读、天库歌三方与得所例外，七八星表和12月×12中心复算。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[天寿天库两组歌交错，库贯各自入庙能否同见](TIANWEN-R1-XUDAOZANG-SHOU-KU-VERSE-AND-GUAN-MIAO-20270101.md)。四件34图核寿库歌段、跨卷天库重歌与库贯等第。运限顺布酉起仅为方向对照。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[天姚条后的丑栏与哭毛二星](TIANWEN-R1-XUDAOZANG-YAO-KU-MAO-CHOU-BOUNDARY-20270101.md)。甲三49／乙223复原三层字级，行限分题不能径移。32幅，根及408片命中3文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卷末十幅圆图的六十甲子](TIANWEN-R1-XUDAOZANG-TEN-WHEELS-SIXTY-PAIRS-20270101.md)。复核26幅，53组星支与十图图心分别逆合子、巳。根及408片命中6文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[时刻总论的两个中段星题](TIANWEN-R1-XUDAOZANG-HOUR-HEADINGS-MIDDLE-TAGS-20270101.md)。甲一11–24与乙9–22逐栏互核，30幅。根及408片命中3文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卷末圆图的旁字与安星法](TIANWEN-R1-XUDAOZANG-WHEEL-YEAR-MONTH-NEIGHBORS-20270101.md)。18幅，576组中四组全容，未定图说。根及408片命中4文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[术天机方图的生支与起宫](TIANWEN-R1-XUDAOZANG-SQUARE-TWENTY-TWO-ANCHORS-20270101.md)。两套书影18幅，方图22处合，次高7处。根及408片命中5文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[庙乐旺图与十五条星文怎样互校](TIANWEN-R1-XUDAOZANG-TWELVE-SIGNS-RANK-CHART-20270101.md)。52幅，位移、正逆及换栏144种检验。根及408片命中4文件无截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[自刃之后的二十四字与日主句读](TIANWEN-R1-JINGJI-V24-ZIREN-FEIREN-RIZHU-20270101.md)。根及408片命中5文件，复用四本19幅，六柱两表与跨柱720组分查，版本先后未定，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[真禄与真羊刃的遁干起点](TIANWEN-R1-JINGJI-ZHENYANGREN-TIGER-RAT-20270101.md)。根与408片命中9文件，八册17幅，两表联合75000种写法余两种同值，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[刃头财鬼与连珠刃的金紧木慢](TIANWEN-R1-JINGJI-BLADE-WEALTH-GHOST-LIANZHU-20270101.md)。根及408片命中4文件，八件局部影像，3600种合法分配复算，94145同号误中剔除，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[巫伋、滕康的元辰与六害辨别](TIANWEN-R1-JINGJI-YUANCHEN-LIUHAI-WU-TENG-20270101.md)。根及408片命中4文件，五册16幅，20736种支序复算，两法同合16种，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[巫伋的壬申与甲申，滕康的正与半](TIANWEN-R1-SANMING-WU-TENG-SHEN-YUANCHEN-20270101.md)。根及408片命中4文件，复核九件，单干修复两解，年字共读约束保留一解，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[夹禄两支、日时同干与表中小注](TIANWEN-R1-JINGJI-V10-JIALU-FIVE-PAIRS-20270101.md)。根及408片命中4文件，四本26幅，十二行47项，保留Q甲形与癸丑丙寅异读，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[六十日贵格的重支与异文](TIANWEN-R1-JINGJI-V10-SIXTY-DAY-HOUR-COLLATION-20270101.md)。全表与三本局部校对，27个子时皆合本日标签，不能裁换日。根及408片命中8文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[禄乡十行如何交叉成四窠](TIANWEN-R1-JINGJI-V21-JIALU-XIANG-KE-INVERSION-20270101.md)。四册12幅，十行四组及反例。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[徐注五例与起月、起时两种循环](TIANWEN-R1-LUOLUZI-XU-JIALU-TWO-CYCLE-TEST-20270101.md)。三册四幅与3600配对、十二截点、4096种逐支对照，0064仍开。根及408片命中11文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[真拱、假拱及“戊辰见壬午”的柱位](TIANWEN-R1-JINGJI-V22-ZHENGONG-JIAGONG-SLOT-CONTROL-20270101.md)。四册10幅与十二种柱位对照。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[阙门两例的解释异文与日时次序](TIANWEN-R1-JINGJI-V22-GONGYI-QUEMEN-TWO-ORDERS-20270101.md)。四本及起例对读，整柱、拆柱分验。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《三命通会》拱揖阙门的日字与丙字](TIANWEN-R1-SANMING-V6-QUEMEN-TIME-AND-OFFICER-20270101.md)。两通会本对四精纪本，十干与600组对照。根及408片命中5文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[水印与本家印的两道条件](TIANWEN-R1-JINGJI-SANMING-GONGYIN-HOME-SEAL-SCOPE-20270101.md)。六件影像对读，起干与纳音分别求交。根及408片命中6文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学枢要》原页的生年与太岁](TIANWEN-R1-XINGXUE-SHUYAO-SEVEN-STARS-ORIGINAL-FOLIO-20270101.md)。核封签、序及七题，分清原字和参照假说。根及408片命中10文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[垣城取日干，帝座取时柱纳音](TIANWEN-R1-XINGXUE-SHUYAO-DAY-STEM-DIZUO-COORDINATES-20270101.md)。两条日字与帝座同名异法，六十柱对照。根及408片命中7文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学枢要》安命的月将夹注与两个寅时例](TIANWEN-R1-XINGXUE-SHUYAO-ANMING-SOLAR-MONTH-GENERAL-20270101.md)。实核第76至78幅，辨月将跨行、两条寅时例、反向模型24/144同位，异书只作条件检验。根及408片命中17文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[起通取卯的两种解释与四处原页](TIANWEN-R1-YUANHAI-QITONG-06593-210287-149610-SHUYAO-20270101.md)。实核四处原页，北京本4、5重幅分记。1440种名义输入中1056种可区分四解。根及408片命中16文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学枢要》太阴行度与正月初十参宿例](TIANWEN-R1-XINGXUE-SHUYAO-MOON-DEGREE-MANSION-TENTH-DAY-20270101.md)。核十宿宽、六个起宿跨宫、十二月起点及初十偏移条件。根及408片命中11文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[六月起鬼与起柳，初日同宫仍可异宿](TIANWEN-R1-XINGXUE-DACHENG-0809-TAIYIN-SHEN-LIU-20270101.md)。补核影印原字和十宿两表，保留正月之节与初一、柳三午两解。根及408片命中11文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学大成》卷一的三个周天数与过宫图](TIANWEN-R1-XINGXUE-DACHENG-0809-TWELVE-PALACES-TOTAL-20270101.md)。补前查未取得的原图，区分总数、分配及宿内坐标。根及408片命中11文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《元史》两部书影的斗二斗三和张宿分数](TIANWEN-R1-YUANSHI-54-CBM0337-DOU-ZHANG-XINGXUE-20270101.md)。复核两本黄道宿度、十二次及卷一过宫图，排除同号列传。根及408片命中1文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学大成》干神二十四处与午宫内距](TIANWEN-R1-XINGXUE-DACHENG-0809-GANSHEN-INTERNAL-ARCS-20270101.md)。以独立内距检验替代用总和倒补。根及408片命中11文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[十干变曜横图百格与偏官化囚孤例](TIANWEN-R1-XINGXUE-DACHENG-0809-BIANYAO-YIN-HORIZONTAL-CHART-20270101.md)。补影印原字及百格逐行转写，区分关系注和化名。根及408片命中11文件未截断，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[亥年太阴列火，勾列木](TIANWEN-R1-XINGXUE-DACHENG-0809-ANNUAL-HAI-TAIYIN-20270101.md)。文渊阁0809册346至349幅，影印排除仅电子误录，按岁阳定位、勾绞分验与官病反例限定可能改动。根及408片命中13文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《星学大成》的虎廉和丧廉如何分年](TIANWEN-R1-XINGXUE-HULIAN-SANGLIAN-XIEJI-RING-20270101.md)。0809册346至348幅、0811册41与231至232幅，旧12NY飞廉坐标不重计，补分栏、圆图读向与逆推边界。根及408片命中13文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[男女九宫两种起点与寄宫后的二十个重合](TIANWEN-R1-NINE-PALACES-0811-CORRECTION-AND-TNV110-20270101.md)。0811册43、971、972幅，六十干支及54个宫数实读，另核TN208七幅。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《协纪》岁干表里的正官、文昌和文魁](TIANWEN-R1-XIEJI-35-YEAR-STEMS-WENKUI-20270101.md)。两图同栏，九栏各合十干，文魁异项保留。实现只读对照通过，根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[文昌从年还是从日，丙丁如何分辨](TIANWEN-R1-MINGLI-JICHENG-74216-WENCHANG-IMPRINT-20270101.md)。两件核文昌、两件核分册，排除疑字误报。根及408片命中1文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[夹禄原页的日字与两处分歧](TIANWEN-R1-LUOLUZI-NCL06580-JIALU-FOUR-IMAGES-20270101.md)。TW-OPEN-0064部分补证，不结案。三件四家注与四库徐注对读，根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《四家注》三十岁入中与两条三十四岁例](TIANWEN-R1-LUOLUZI-NCL06580-SANYUAN-AGE-20270101.md)。台北93/105、101/113，北京第二册30/41直校。旧二岁改三十，入字补回。五起下模九仿射81对仅余(1,6)，六起保留逆行反例。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[起运六十三日和两次约法](TIANWEN-R1-WANG-63-SIJIA-JINGJI-DOUBLE-20270101.md)。四家注三件与精纪五件原图对读。接回12月27日旧图证，补藏书阁与乙亥字残本。31个删节位置均不产生短本，改数字对照29个能合。根及408片命中8文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[三奇甲戊庚与两处义居假合](TIANWEN-R1-JINGJI-V32-JIAWUGENG-YIJU-FIVE-20270101.md)。五件十幅。修正六册本庚字，分核胎月日后的时及假后的合。四时支各43200组复算，依序且须用时为72、72、0、72。根及408片命中6文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《子平真诠》甲己隔庚与真合假合的出处](TIANWEN-R1-ZHENQUAN-JIAGENGJI-GAO-TAIWEI-20270101.md)。两印本16幅，日干与十干、轻与清分存。518400个形式输入，月时两辛加丙年甲日，寅0卯36。根及408片命中5文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《玉井奥诀》的遥合三例与五行成象](TIANWEN-R1-YUJING-REMOTE-HE-66547-PAIRS-20270101.md)。玉井第35、37幅。辨明刊小注与两处网文，主气只合两例，双禄及任一藏干各能覆盖三例。根及408片命中1文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[石参政一例的跨卷异序与真合的两处用法](TIANWEN-R1-JINGJI-18-19-SHI-ZHENHE-20270101.md)。四件五册20幅复核命例与歌换卷倒序、日字、寅庚、否字和反向合字，分别复算518400种名义组合及720组日时。根及408片命中4文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[南阳堂卷三的十五岁与飞天三杀逐星次序](TIANWEN-R1-NANYANG-TONGLIMIT-THREESHA-79-80-20270101.md)。TW-OPEN-0066/0067复核同件五图，九次逐年各走正负一步也不能从官禄返命，三杀两种具名排法有24/36异位，均留待独立早本。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[十四回命，十五再看命的越南注语与三杀末行换序](TIANWEN-R1-VIETNAM-QNB-VTL-14-15-THREESHA-20270101.md)。三件16幅，V 两排本不重复计证人。复核常见短表遍十二宫、本书长表缺父田、年支参照及三名位置。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[子巳壬丁与干禄寄位的分读](TIANWEN-R1-LIXUZHONG-ZISI-REN-DING-POLARITY-20270101.md)。复核三件九幅，区分同体、干禄与本气，穷举4096种条件配法，七对内留戌亥为推演。根及408片命中1文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[同是子巳，何以一取戊癸、一取壬丁](TIANWEN-R1-JINGJI-V6-V15-LU-ZISI-TWELVE-20270101.md)。九文件30幅，五份影像分辨往来、相合禄与专位，庚申所遇干字乙，未支专位干字己乙分本。根及408片命中13文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[缺辛取酉，缺丁己为什么取未](TIANWEN-R1-JINGJI-V4-V5-REN-LACUNA-AND-WEI-20270101.md)。五件49图选栏，壬段题水仍两句齐，短句可连续脱八字，丁己四处取未，八组异支且固定六禄仍有两解。根及408片命中12文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[上五刻若归亥，命宫相同也可能分属两种时支](TIANWEN-R1-NANYANG-HALF-ZI-PALACE-PARITY-20270101.md)。P0 0006 补证。南阳堂卷三五及明经阁卷四复读，重核 PDF、六幅公开图、两份馆方清单，馆方三原图403。144组同阴阳仅随普通月奇偶，子亥可用命身宫距辨，跨月只看命宫可重合。根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[卷六一百一十四幅命图的子亥时栏](TIANWEN-R1-NANYANG-V6-ZI-HAI-114-TIME-COLUMNS-20270101.md)。卷六114个盘心出生时栏、五幅复读。子12亥5，16对命身可读，478只验命，424时字待核。根及408片命中6文件，0006保持OPEN，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[裴应章四月廿九与三岁之差](TIANWEN-R1-NANYANG-PEI-YINGZHANG-AGE-20270101.md)。登科录、实录、裴公传对命图，核三甲名次、双年龄界和生日敏感性。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[裴应章图内可逆字段](TIANWEN-R1-NANYANG-PEI-BLIND-FIELD-RECOVERY-20270101.md)。复算六十干支和144月时组合，并列同宫、生日反例。根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[赵普原图两限与闻讣日](TIANWEN-R1-NANYANG-ZHAO-PU-LIMIT-OBITUARY-20270101.md)。接旧稿缺图项，双行小注、120岁反验、《长编》分日。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[阴女小限方向与杨图差一宫](TIANWEN-R1-NANYANG-FEMALE-MINOR-LIMIT-COUNTEREXAMPLE-20270101.md)。核114图性别栏、五女图，24种统一方向和步差无全合。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[两张申辰女盘的午未格对照](TIANWEN-R1-TN213-FEMALE-SHEN-CHEN-RINGS-AND-NANYANG-WU-WEI-20270101.md)。TN208第23幅与TN213两圈对照，限定同组改法的适用范围。根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[子年小限的同书男命对照](TIANWEN-R1-NANYANG-ZI-YEAR-MINOR-START-CONTROLS-20270101.md)。十幅子年题栏，九幅可验。复算九组干支、144种共用调整与现行函数，根及408片命中3文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[太岁卯与小限午的同年检验](TIANWEN-R1-NANYANG-YANG-TAISUI-MINOR-PARITY-20270101.md)。顺逆分别36、72种宫对，现行函数两集合复核相合。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[杨图癸卯与马嵬纪日](TIANWEN-R1-NANYANG-YANG-MAWEI-DAY-AND-YEAR-20270101.md)。原图、旧唐书本纪列传与外传图像，分校两种日序及三种年龄。根及408片命中2文件，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《五行精纪》卷二十九两处“合”](TIANWEN-R1-JINGJI-V29-DAY-HE-SPOUSE-20270101.md)。根及408片命中14文件，五件七页，3600对两法枚举及现表只读核对，男方比较字段与例外先后待证，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[《五行精纪》夫位巳命与本年尅生日](TIANWEN-R1-JINGJI-V29-SPOUSE-MUYEAR-KE-BIRTHDAY-20270101.md)。根及408片命中14文件，五件十页，邻例与引书分界核定到图，3600对三种相克条件仅24对同中，30组纳音表只读比对，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。

2027-01-01｜[朝元羊刃的辰日乙干例](TIANWEN-R1-SANMING-V7-CHAOYUAN-CHEN-DAY-YI-HOUR-20270101.md)。根及408片命中2文件。四份通会影像对两件精纪旧页，720组条件和起时函数只读对齐，未认定传承先后，远端CI另核。六权威、NEXT、69 OPEN五P0、CLOSED不动。TRANSMISSION_IMPACT=NONE。


## 2027-01-01｜菉竹堂297-0077萃古斋六册本的三层版本辨析

复用既存 EXT-TIANWEN-15FF-R11-LUZHUTANG-NAJ2970077-4254533，不新建来源。R2全库查询409文件/2040记录PASS；六册数字对象号为4254533、4221482、4222375、4254535、4222377、4222379。抽样目验六册封面及若干内页：第一册题名页署昆山叶文庄公盛编；第五册样页为家谱/家乘类；第六册题附录；样页多以册计数。无逐页SHA256，未通检，未定位紫微照胆经。

国家图书馆2018报告将《菉竹堂书目》区分为未定稿六卷藏书簿录、带1471自序及1570/1623跋的上海图书馆完整本、后世据文渊阁书目抄撮的无卷伪本。297-0077萃古斋本暂较符合未定稿簿录候选，不能仅因“册”计数判伪，也不能当成1471完整定稿或紫微照胆经的第二个直接见证。目标页待查，TW-OPEN-0012保持OPEN。详见 [297-0077六册本范围复核](./TIANWEN-R1-LUZHUTANG-2970077-CUIGUZHAI-SIX-VOLUME-SCOPE-20270101.md)。
TRANSMISSION_IMPACT=NONE。

## 2027-01-01｜1485《秘阁书目》中的紫微照胆经条目

新检出识典古籍 CADAL02053257《秘阁书目》受读文本。R2全库查重 tianwen-r1-ming-mi-ge-shumu-zhaodan-dependency-20270101 PASS（409文件／2040记录）；CADAL02053257、章节ID及《秘阁书目》题名均未命中现有登记，故列为新 received-text 候选，暂不分配正式source ID。

受读文本“阴阳书”主体目录列“紫微照胆经一”，位置在“未收书目”之前。四库提要题钱溥撰，称致仕归里后编录内府藏书、子山补录未收书目；又记录黄虞稷曾归马愉撰，四库馆臣因钱溥序而倾向钱溥说。2001年《北京大学学报》论文引用序文，称纪年成化二十一年（1485），并讨论《秘阁书目》与《文渊阁书目》同录中秘书的关系。原序未在本轮目验，钱溥作者归属仍开放。

与1441《文渊阁书目》、297-0072《菉竹堂书目》受读页的有限术数题名片段作LCS对照：精确同序长度分别7、8、6；若条件性地将“七政绪余”归并为“七政续论”，文渊阁/秘阁结果为8。此计算只描述片段顺序，不证明直接抄录。更合理的当前假说是：秘阁与文渊阁可能是同一宫廷藏书系统的先后或平行目录；不能把二者视为独立物理文本，也不能仅凭相似序列确定传抄方向。

详见 [1485《秘阁书目》条目及依赖控制](./TIANWEN-R1-MIGE-SHUMU-ZIWEI-ZHAODAN-ENTRY-20270101.md)。TW-OPEN-0012保持OPEN，无新增正式来源、无图谱边。

2027-01-01｜[297-0077萃古斋六册本范围勘误](TIANWEN-R1-LUZHUTANG-2970077-CUIGUZHAI-SIX-VOLUME-SCOPE-20270101.md)。撤回同日草稿对第2–6册内页的未证描述；既有前向取源报告只证明第一册p2–p4实际读页，第5册及上海本HTTP429无图，其余册无逐页回执。2018年国图报告p26/p27的卷册判据存在内部张力，保留未决。TW-OPEN-0012 OPEN；不新增来源或传承边。

### 2027-01-01｜秘阁书目数字对象章节边界校正

CADAL02053257 的“后跋”是《四库全书总目》提要，不是原书作者跋语；“卷首”受读OCR讹乱，未目验1485纪年；“正文”才见“阴阳书—紫微照胆经”条目。故1485日期仍来自2001年论文对序文的二手引述，不能写成已核原叶。详见 MIGE 目录候选报告。

2027-01-01｜[《秘阁书目》纪年与作者署名二手证据勘误](./TIANWEN-R1-MIGE-SHUMU-ZIWEI-ZHAODAN-ENTRY-20270101.md)。2001张健论文印页137写“成化二十一年（1486）”；历法表核成化二十一年乙巳为1485、二十二年丙午为1486，故1486是论文换算错误，原序未目验仍OPEN。该文“著录时间大体相同”不能解释1441与1485相隔约44年。2005《秘阁书目作者辨正》摘要挑战钱溥旧署名，全文未读；作者／编者角色保持未决。CADAL正文条目仍是received-text，不升级为原字证据。

2027-01-01｜[《秘阁书目》序年、复合编纂与故宫残本线索校正](./TIANWEN-R1-MIGE-SHUMU-ZIWEI-ZHAODAN-ENTRY-20270101.md)。1995辞典称成化二十二年（1486），2001论文称成化二十一年（1486）；历法映射二十一年=1485、二十二年=1486，但原序未目验，保留两条二手纪年冲突。四库汇订注释引李丹2005，主目录钱溥抄删、未收书目钱山补录，修正先前“泛泛质疑钱溥署名”的概括。新追索故宫《内阁书目》平图010696明蓝格抄本一册；与平图010712–010713张萱《内阁藏书目录》分开。影像未取、R2专门查重待执行，未新建source ID。

2027-01-01｜[NCL04973A《内阁书目》数字传文与天文历法书名线索](./TIANWEN-R1-MIGE-SHUMU-ZIWEI-ZHAODAN-ENTRY-20270101.md)。新增NCL04973A及章节1mjyln9xg0oii/1lz8bx0ekp7vy两个received-text对象，暂不分配正式source ID。转录显示类书、政书、刑书、本朝等类目；本朝条下见洪武七政躔度、天象类集、洪武五更中星、洪武五更凌犯等书名；兵法类下见行军杂占、风角集、奇门遁甲、禽星选捧书。当前受读文本未检出紫微照胆经字串，但不能据此判断故宫平圖010696原本缺载。故宫联合目录明确平圖010696为明蓝格抄本、钱溥编、存一册，原件影像尚未打开。平圖010712–010713为张萱《内阁藏书目录》清抄本，另作品。新R2请求 tianwen-r1-neige-shumu-ncl-object-and-star-catalog-20270101待CI验收；TW-OPEN-0012保持OPEN。


2027-01-01｜[NCL04973A《内阁书目》与CADAL02053257《秘阁书目》本朝段对读](./TIANWEN-R1-MIGE-SHUMU-ZIWEI-ZHAODAN-ENTRY-20270101.md)。两份受读文本的人工选取本朝题名序列（45项、53项）精确LCS为28；共有条目包括皇明祖训、祖训条章、大明宗谱、御注道德经、大诰武臣、资世通训、历代臣鉴、新编类书/会要/礼书、大明礼制、大明集礼、天象类集等。此为截取文本描述性指标，不证明同物、直接抄录或独立古本票。NCL04973A底本身份未明，故与CADAL02053257关系保持OPEN。详见报告及可复算脚本。


2027-01-01｜NCL04973A《内阁书目》传文位置校正与LCS勘误：本朝自L209，七政/天象书名L299–307；兵法类L1510，行兵择日书、行军杂占L1557，禽星选捧书L1563；L1571出现“古今书目补经书总集”，其版本层级未定。先前NCL/MIGE本朝段“28项精确LCS”因NCL选取序列误置御制诗位置而撤回。按L211、L213、L215实际顺序，精确LCS为27；仅将“新编历代故事/历代故事”作前缀归一时为28。脚本、测试和报告已更正；不作传承方向推断。


2027-01-01｜NCL04973A本朝天文目录簇与《文渊阁书目》四库本转录交叉校勘：NCL L299–307见洪武七政躔度、天象类集、洪武四年七政躔度、天象录、洪武大统历、洪武五更中星、洪武五更凌犯、洪武回回大统历、永乐大统、永乐七政躔度、大明清类天文分野书等；《文渊阁书目》四库本675册p124对应簇有“洪武十四年七政躔度”“洪武五星凌犯”等异文，1937重印转录另作“洪武五年中星”“洪武太阴五星经犯恒星占验”。这些传文均非本轮目验1441原叶，保留“更/年/星”“四/十四年”与册数差异，不擅合并。制度背景可参明史钦天监四科和历书编造记载；只作宫廷天文历法书目证据，不作为紫微斗数算法证据。


2027-01-01｜《秘阁书目》传本地图扩展：2017年王晶论文脚注报告国家图书馆民国刊本（《明代书目题跋丛刊》据以影印）、中科院图书馆清抄本（《四库存目丛书》史部277据以影印）、浙江图书馆清抄本三种；另有目录线索称天津图书馆藏《秘阁书目六卷》清抄本六册、清抄本邓之诚跋本。CADAL02053257底本未绑定到其中任何一件。平圖010696明蓝格《内阁书目》须单独处理，不与《秘阁书目》合并。1995辞典所列平圖010696类别与NCL04973A类别有重叠但存在“手杂／内阁书”“易经类”及补附段次序差异；NCL数字传文不能视为平圖010696原件。R2查询已扩展到以上传本别名及馆藏标识，等待远端验收。


2027-01-01｜[1607《续道藏》照胆篇题与十八星计数专题](./TIANWEN-R1-ZHAODAN-HEADING-AND-EIGHTEEN-STAR-COUNT-20270101.md)：p27直接见“照膽經四言十八飛星直指序”篇题及十二宫分，p28见四星分宫；受读文本另列姚刑哭。紫微若为中心星，排除后11+4+3=18辅助星，为可检验的内部计数解释，不是同书身份或直传证明；篇题“序”不得省略。TW-OPEN-0012保持OPEN。
