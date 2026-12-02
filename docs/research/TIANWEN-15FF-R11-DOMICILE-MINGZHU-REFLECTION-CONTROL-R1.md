# 15FF-R11｜七政守护宫与紫微命主表：地支配对反射及索引异法（2026-12-02）

基线 1ed6b3466b01563e919961b1cb2f308933ee2a62 / tree e2892d78c0633072db96379f6642ebd3c485366c；[精确HEAD连续性46885215353](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46885215353) success，20 success / 1 in_progress。R2六权威绑定沿用已核未变对象、五P0保留。state1.1624.0、1630来源/314分片、222/222、819/581、60 OPEN五P0、core CLOSED。旧坐标约束专题全库查重回执已附回，唯一命中15BW既有俞樾记录，复用EXT-TIANWEN-15BW-YUYUE-YOUYILU-V5-ZIWEI，非新书。实际复核紫微史纲及可取总检查点中宫度双主、三合及入庙技术，以下新增配对同构负控和两种命主输入候选，不声称所有旧研究未涉及宫主。

## 1. 受读证据和归属边界
- [宿曜经识典K1367第一品](https://www.shidianguji.com/zh/book/K1367/chapter/1kkt2w6oj73fo) l22–45明确狮子日、女水、秤金、蝎火、弓木、磨竭土、瓶土、鱼木、羊火、牛金、淫水、蟹月；前六为日分、后六为月分。[古今图书集成乾象典62卷](https://zh.wikisource.org/zh-hant/欽定古今圖書集成/曆象彙編/乾象典/第062卷) l219–233平行转录。非两个独立古代原页；唐代译经传统与今存数字载体分层。其“宫神”、宿足分配及宫属人事判断分别记录，不等同相对命宫起算的十二人事宫。
- [Ptolemy Tetrabiblos I.17 Robbins英译](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/1B%2A.html) l99–105，印页81–83上下文，明确日月各一宫，其余五星各二宫，按星体轨道顺序从日月宫向外。以古代宫名规范化，宿曜经12/12配属相同，但非由此证明直接翻译托勒密。三分性、擢升、界限不并入本宫主。
- [星学大成卷4观星节要另一转录](https://www.chenshupaipan.com/books/6745/5275.html) 检索回显午未天、子丑地、亥寅木、卯戌火、辰酉金、巳申水，并区分地支正体五行；四库卷4直接find未命中，不称目验该段。此为星命地支对应旁证，待核精确古页。[三辰通载卷1](https://www.shidianguji.com/book/7461522579262537769/chapter/1loio4766bv2h) l174–205实际读，空宫仍可按所属宫主星实际所在方位、强弱等考察，命身主、禄主、三方三限主角色分开；不以本宫实际驻星替代固定宫主。用既有中国星命十二地支映射（子瓶丑磨竭寅弓卯蝎辰秤巳女午狮子未蟹申淫酉牛戌羊亥鱼）作为对照坐标，不认为中国十二次与现代黄道度数精确同界。
- [紫微斗数全书全览受读](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) l1251–1259命主以命宫为索引，例午命寻破军、子命寻贪狼在何宫；身主另由生年支（子午人等）取。l1290–1307另列诸星化气及功能宫之主，非同一命主表。卷2 l141–145命宫依生月与生时，不等于生年支。
- [俞樾游藝錄卷5](https://www.shidianguji.com/zh/book/CADAL01025514/chapter/1l47nq0uupv6u) l28–29命主表OCR大部缺字，但明确命主按生年支，子年贪狼、丑年巨门，并以生年支起身主；上一批15BW已登记，原页尚未裁。完整七星表沿全书作条件对照，不把俞樾缺损表静默补为已核字形，也不裁俞樾整表原本必同。子/丑二例足以区分年支索引与命宫索引。未新开PDF或声称原页校勘。

## 2. 机械重放：两种配对非单纯旋转或镜像同构
设子=0、丑=1至亥=11。A是星命七曜守护宫标签：["土","土","木","火","金","水","日","月","水","金","火","木"]；B为全书命主标签：["贪狼","巨门","禄存","文曲","廉贞","武曲","破军","武曲","廉贞","文曲","禄存","巨门"]。A五对子丑、寅亥、卯戌、辰酉、巳申，单例午未。B五对丑亥、寅戌、卯酉、辰申、巳未，单例子午。A所有双配对和为1 mod12，B所有双配对和为0 mod12；A反射的固定地支为零（午未作为相邻单例互换，仅在把日月视为一对而非同标签时才构成全环反射）；B反射固定地支为子午。严格标签不变的反射：A由于日月单例不能互换，实算无，B为k=0。A的五对共有同一反射k=1，A的两个单例相邻，B两单例相冲，因而不可能靠旋转/翻转及七种标签重新命名而等价。工具枚举24个保距变换 i→s*i+k (s=±1)，比较每种映射的同标签等价关系66对；实际输出 {"A_reflection":[],"B_reflection":[0],"dihedral_models":24,"identical_partitions":0,"max_pair_overlap":0,"year_ming_branch_cases":1728,"equal_label":264,"different_label":1464}。最大共有双配对数见结果。此为所选两个受读表的结构反证，并不排除历史改造、非保距重编号或共同上游概念；不能从结构相似或不似推直接传承。

## 3. 年支与命宫作为命主索引的机械反例
用全书B表作统一控制，比较B[生年支] 与B[命宫支]。命宫=寅+普通月序(正月0)−生时支，模12；工具实际穷举12年支×12普通月×12时支=1728名义输入，结果见上；不涉及实际日期、闰月、真太阳时，不是出生人口样本。固定子年、正月、子时，年支候选贪狼，命宫寅取禄存，明确异值；子年正月寅时命宫子则两者同贪狼。俞樾仅明确可读的子/丑年例直接支持前者局部输出，其全表假设不得作为版本裁定。命主是一种按索引取出的星名，可另查此星所居宫；驻命主星是安星后落入命宫的实体集合；功能宫主（化气分类）是第三种语义。三者不互代，亦与七政星历的宫主位置不互代。

NEXT：优先核独立明清命主表原页和俞樾原字，比较北斗星序、地支配对与早期十八飞星，保留年支/命宫索引竞争解释。当前无新增古籍原页、正式来源、谱系边、风险关闭或运行时改动；新候选待全库查重，TW-OPEN-0059及全部60 OPEN五P0保留，transmission_impact=NONE，不终验。


## 2026-12-02｜配对专题全库回执与既有北斗本命记录的复用

基线 85c205b66841e18e9ce0fd42434c967c7d364ad1，连续性46886706356 job143479693095 success。两命中分片实际核对：15BW EXT-TIANWEN-15BW-YUYUE-YOUYILU-V5-ZIWEI，15FF-R EXT-TIANWEN-15FF-R-K1367-XIUYAO。均已有来源，复用不重复准入。总检查点13c此前已进行命主表与北斗本命配支比较并记录完全一致；1728格264同1464异属既有重放，上一节仅复核。新南斗符图及完整序号比较见[南斗专题](./TIANWEN-15FF-R11-NANDOU-SIX-OFFICES-ORDINAL-AND-FUNCTION-CONTROL-R1.md)。

```json
{
  "query_id": "15FF-R11-domicile-mingzhu-reflection-control-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XINGSHI-YINYUAN-EDITION-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "163a4f2c83fefd9daf5913573de149804de3befd",
  "registry_manifest_blob_sha": "dff93cea9fb735e8369c8d2b32ca9cc028b51ce0",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 315,
  "records": 1630,
  "matching_files": 2,
  "per_term_matching_files": {
    "1kkt2w6oj73fo": 1,
    "K1367": 1,
    "乾象典/第062卷": 0,
    "1B%2A.html": 0,
    "1B*.html": 0,
    "十二宮所屬七政四餘": 0,
    "觀星節要": 0,
    "观星节要": 0,
    "貪狼子宮": 0,
    "贪狼子宫": 0,
    "乃定命主": 0,
    "1l47nq0uupv6u": 1
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15BW-QING-ZIWEI-TECHNICAL-WITNESSES-SOURCE-SHARD-R1.json",
      "blob_sha": "b2699b45b7000ccd893faf06626d83298a916200",
      "terms": [
        "1l47nq0uupv6u"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R-UPSTREAM-ASTRAL-SOURCE-SHARD-R1.json",
      "blob_sha": "83308161f783b939d5d7e1192f9b98fd69bde1ad",
      "terms": [
        "1kkt2w6oj73fo",
        "K1367"
      ]
    }
  ],
  "truncated": false
}
```
