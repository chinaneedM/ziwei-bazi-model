# 15FF-R11｜陈文蔚赠日者任君序：冲和、偏胜与日干参照的证据边界（2026-12-08）

基线 0ed6b06e54314635abd155dc0c44a8f8974c7a24 / tree f59460b7d5bb18aced87f42b4b574011397b1517；20项精确HEAD Actions中19 success、clean-training-system仍in_progress，[continuity47860262504](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47860262504) job146772141062 success。实际日志同HEAD SHARDED PASS，ledger blob 94fad33c4cd9dc7d1c40731301d767bfab7d3ad9、4742778 bytes、21片byte_equal/object_equal，63及26测试。五非ledger权威、storage、分片目录、view与既有绑定一致；未在Chat独立重建整个台账，主CI未完成，不宣告完整启动门禁终验。1748来源/348片、63 OPEN五P0、222/222、819/581、core CLOSED。

## 1. 南宋归署文集的三路受读

- [维基四库本全览](https://zh.wikisource.org/zh/克齋集_(四庫全書本)/全覽) l425–427，实读卷九邻篇及赠任君序。
- [维基陈文蔚本卷09](https://zh.wikisource.org/w/index.php?title=克齋集_(陳文蔚)/卷09&oldid=2177862) 所对应正文l159–168，实读同篇并确认固定revision。页面分类1233年(提及)并非该篇题年。
- [识典SK2589卷九](https://www.shidianguji.com/zh/book/SK2589/chapter/1llvlkqf4vlsj) l25–31实际打开并读到末篇，初次find任君返回零命中，随后直接取末段显示正文，因此不能据工具find零命中宣布缺文。三路文字主要论旨相符；阴阳/隂陽、冲/沖、噐/器等电子字形与标点有差异，不裁原字。不把三个电子入口计作三个独立宋代见证，底本关系未核。

赠序末仅留年月日，未署具体年。前一篇送周希颜序署绍定癸巳（1233），不能把邻篇日期授予末篇；卷九有绍定庚寅等序，亦不能仅凭编次推出严格时间顺序。该篇只可暂作南宋陈氏归署作品的后传文字，不称宋代实物原叶已证。

## 2. 思想要素与机械术式分别核验

赠序称任君以五行冲和为贵，阴阳流行和对待参错推变，区分中和与偏胜、太过与不及，并要求结合人事。以[尚书洪范受读](https://zh.wikisource.org/zh-hant/尚書/洪範)九畴之第一五行、第九五福六极为语境控制；此处的福极分类不能误释为五个十神类别、六格或六亲。仅确认经学词汇与命术论说的并置，不证明直接承袭路线。

|证据字段|本篇是否明示|限制|
|---|---|---|
|五行冲和与偏胜|是|无量化平衡阈值|
|阴阳流行、对待、因常推变|是|无具体输入、变换表或落支公式|
|人事参照|是|并非独立验案、样本或统计|
|出生年/月/日/时干支|否|篇末年月日是署款模板，不是命式|
|日干、月令或年纳音为参照|否|无法选择古禄命或子平参照|
|十神、格局、岁运运算|否|不得补写现代公式|

与既有[文山两序15BC及15BB](TIANWEN-15BB-WENSHAN-JOSEON-FOURPILLAR-518400-RECEIVED-TEXT-CROSSREAD-R1.md)所见四柱组合有限、同柱异命问题互补：一则谈五行冲和与人事，一则谈术式及组合限制。与明代子平说辨中日干旺衰、岁运损益的具体结构应区分。相似的中和/损益语义仅提示可比较的思想史问题，不推出陈氏已掌握扶抑用神、日干十神、全套子平法，或文山/任氏与徐子平直接师承。既有文山研究不重计。本轮无可复算命例，不编造机械验证数量。

## 3. 物件追索与查重

实读[台湾联合目录1207522](https://catalog.digitalarchives.tw/item/00/12/6c/e2.html) l39–62，故库027243-027248、排架4668、清乾隆间写文渊阁四库全书本、线装六册，管理权国立故宫博物院。实际点击原始资料仅到[馆方系统首页](https://rarebooks-maps.npm.edu.tw/index.php)，未获该物件目标页。另[维基影印上传计划第五部分](https://zh.wikisource.org/zh/Wikisource:专题/影印书籍上传/四庫全書/第五部分) l730–733列06040716–06040719四个数字分册号，目标卷九在06040717；四数字分册与六册馆藏记录不直接等同。尚未取得该批原PDF、目标原页或字节hash，不把上传计划当可访问全文。史纲、总检查点、根registry对陈文蔚/克斋集/任君序/SK2589等有限检索无命中，非全库语义去重。按现manifest及checkpoint发起20词全库字面请求，待CI真实回执。仅候选记录，不增正式来源、风险关闭、图谱边或运行时改变，transmission_impact=NONE。NEXT：领取真实回执，视重合情况限定补证；继续宋元明确参照和独立早期紫微实际安星，不因冲和词汇开展无边界经学旁考。第一阶段不终验。


## 4. 2026-12-08 全库查重回执及既有正式来源复用

精确基线 8a4758bfc60b173ae2d0f87c382f5ad54e4bc8b5 / tree 706fecc2b9ea4513ae3abef0dd43b93179d6ebaa，[continuity47861673942](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47861673942) job146777118015 success。精确HEAD 20项19 success、主CI in_progress。实际日志取出的完整回执：

```json
{
  "query_id": "15ff-r11-chen-wenwei-ren-rizhe-chonghe-20261208",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-CAI-XIANG-FOLIO-ADMISSION-20261207",
  "request_blob_sha": "020febb26188a1d5af559f5f3b61eb6c3a184e62",
  "registry_manifest_blob_sha": "98f67e8425dd8a12ee2e420f38b1d49d5908c190",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 349,
  "records": 1748,
  "matching_files": 1,
  "per_term_matching_files": {
    "1207522": 0,
    "2177862": 0,
    "克齋集": 1,
    "克斋集": 0,
    "陳文蔚": 1,
    "陈文蔚": 0,
    "贈日者任君序": 1,
    "赠日者任君序": 0,
    "任君序": 1,
    "SK2589": 1,
    "1llvlkqf4vlsj": 1,
    "00/12/6c/e2": 0,
    "027243": 0,
    "027248": 0,
    "06040717": 0,
    "沖和為貴": 0,
    "冲和为贵": 0,
    "大噐㐫人": 0,
    "大器凶人": 0,
    "紹定癸巳": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15FF-R11-SONG-COUNTERWITNESS-BALANCE-SOURCE-SHARD-R1.json",
      "blob_sha": "535a8093bbb26101285e348bbb677e17bf8a2a22",
      "terms": [
        "克齋集",
        "陳文蔚",
        "贈日者任君序",
        "任君序",
        "SK2589",
        "1llvlkqf4vlsj"
      ]
    }
  ],
  "truncated": false
}
```

实读唯一命中分片 `TIANWEN-15FF-R11-SONG-COUNTERWITNESS-BALANCE-SOURCE-SHARD-R1.json`，SHA同回执。EXT-TIANWEN-15FF-R11-CHEN-WENWEI-REN-BALANCE 已正式登记，既有证据 TIANWEN-15FF-R11-SONG-COUNTERWITNESS-BALANCE-ADMISSION-R1.md。此前仅查史纲、总检查点、根库漏掉这一分片，现前向补正：上一单元不是新增作品或独立史料发现，而是既有来源补读及日期边界复核。联合目录及另两电子入口即使字面零命中，仍须作同作品/物件关联，不作独立古证；无目标原影，本次不追加正式登记。保留真实回执及原记录，不重复计数。转苏颂墓志实际影像，见[新专题](TIANWEN-15FF-R11-SU-SONG-SU-YI-BIRTH-TIME-STAR-NUMBER-FOLIO-CONTROL-R1.md)。
