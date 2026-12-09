# 15FF-R11｜朝鲜制度学术史及乾元秘旨五条限定准入候选
2026-12-09；基线 299cdf619f1f67f4f1dcbe3cee7c82f78ae008ee / tree 8b67c465c41186a8423c64689a85f154b35d809e。本次接续同会话已有远端R1/R2及完整NEXT，状态1.1678.0，五非ledger绑定及storage/view与上轮一致。1825来源/365分片、222/222、819/581、63 OPEN五P0（0001/0002 BLOCKED_SOURCE_ACCESS，0005/0006/0007 OPEN），core CLOSED。exact HEAD Actions18项，17 success、主CI48332796992 in_progress，continuity48332796668/job148405575975 success，SHARDED bootstrap 逻辑ledger9e62adb3851770da91d784df88891639a07fead0/5041097 bytes，registry1825/365 PASS，63风险/26 R2测试通过；未在聊天端重建全台账。

## 1. 真实回执与去重
前轮回执（同manifest、checkpoint）：
```json
{
  "query_id": "15ff-r11-zhengtang-qianyuan-reference-and-blade-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-ORIGIN-HISTORIOGRAPHY-JIELAN-ADMISSION-20261209",
  "request_blob_sha": "95b85403ba69430e4d48a1666f15cfdac52232d0",
  "registry_manifest_blob_sha": "32ea90841d8e841c85c3f6f376e53c6478ce163d",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 366,
  "records": 1825,
  "matching_files": 3,
  "per_term_matching_files": {
    "229952": 1,
    "317637": 0,
    "鄭堂讀書記": 0,
    "郑堂读书记": 0,
    "NDL1122942": 0,
    "NTL-9900014264F03": 0,
    "9900014264F03": 0,
    "乾元秘旨": 1,
    "舒繼英": 0,
    "舒继英": 0,
    "NCL-06601": 0,
    "06601": 0,
    "08867_1": 0,
    "BB20062500": 1,
    "BB20058922": 0,
    "崇禎七年": 1,
    "崇祯七年": 0,
    "三逢甲子": 0,
    "子平為體": 0,
    "子平为体": 0,
    "反刃於戌": 0,
    "反刃于戌": 0,
    "從年干取用": 0,
    "从年干取用": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15FF-R11-LUOLUZI-EDITION-SOURCE-SHARD-R1.json",
      "blob_sha": "3b2e5d061cc3daaa42bd11835a158c05f259e408",
      "terms": [
        "229952"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-ZHIMIFU-EDITION-AND-RECEIVED-SOURCE-SHARD-R1.json",
      "blob_sha": "a9e57c4ee71f9f48378b72b9b3fe26d632991a56",
      "terms": [
        "乾元秘旨",
        "BB20062500"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-YUANHAI-DAY-MASTER-SOURCE-SHARD-R1.json",
      "blob_sha": "ddc2cdfc9b4f7be4ec9ddc10801a2b839834b40d",
      "terms": [
        "崇禎七年"
      ]
    }
  ],
  "truncated": false
}
```
本轮回执：
```json
{
  "query_id": "15ff-r11-joseon-exam-layers-2026-scholarship-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-ORIGIN-HISTORIOGRAPHY-JIELAN-ADMISSION-20261209",
  "request_blob_sha": "1a5346ff280ba0a7b5740e67d2626fdad6a52410",
  "registry_manifest_blob_sha": "32ea90841d8e841c85c3f6f376e53c6478ce163d",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 366,
  "records": 1825,
  "matching_files": 5,
  "per_term_matching_files": {
    "ART003325382": 0,
    "조선조 음양과(陰陽科)의 명과학(命課學) 전공에 관한 고찰": 0,
    "E0080897": 1,
    "ART001708343": 0,
    "10.25024/jsg.2012..28.266": 0,
    "hb_159_02_001276": 0,
    "ART001923152": 1,
    "NODE09405483": 0,
    "hb_188_02_000604": 0,
    "jlawb_030_0020_0030_0160_0530": 1,
    "jlawb_030_0020_0030_0160_0480": 1,
    "jlawb_030r_0020_0030_0160_0550": 0,
    "jlawa_403_0200_0040_0090": 0,
    "jlawa_403r_0200_0040_0090": 0,
    "jlawa_403_0200_0010_0090": 0,
    "jlawb_060r_0060_0100_0010_0010_0080": 0,
    "jlawa_403r_0020_0930_0040": 1,
    "其餘諸書": 0,
    "東齋徐大升傳授": 1,
    "玄與子平": 0,
    "金萬泰": 0,
    "김만태": 1,
    "SNUA_000000005185603": 0,
    "한류문화연구": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15BO-JOSEON-1555-CODE-ANNOTATIONS-SOURCE-SHARD-R1.json",
      "blob_sha": "dc2129f2bde3b9885574ef2d074234560a85d110",
      "terms": [
        "jlawb_030_0020_0030_0160_0530",
        "jlawb_030_0020_0030_0160_0480",
        "東齋徐大升傳授"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15BQ-JOSEON-1865-1874-EXAM-CHRONOLOGY-SOURCE-SHARD-R1.json",
      "blob_sha": "c216740a67710ffec4c57ec33662d132035b6550",
      "terms": [
        "jlawa_403r_0020_0930_0040"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15BR-SEONTAEKGIYO-1867-NLK-SOURCE-SHARD-R1.json",
      "blob_sha": "a09d9be32f439dcb930bc96e79491982040e2065",
      "terms": [
        "ART001923152"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15BS-JOSEON-1894-1909-SOURCE-SHARD-R1.json",
      "blob_sha": "6f0ea385138bc8ff08b04157c1cecf2fbe2f0a06",
      "terms": [
        "E0080897"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CX-GORYEO-KWON-BU-EPITAPH-SOURCE-SHARD-R1.json",
      "blob_sha": "6e608476c4ae3e05bde5f5e727cdc9324c1b2f49",
      "terms": [
        "김만태"
      ]
    }
  ],
  "truncated": false
}
```
实际读命中分片15BO/15BQ/15BR/15BS/15CX：1555范围数与徐子平注解、1865科试层、2014李洙銅论文、观象监百科已入库；金万泰2010论文是另一文。乾元秘旨合册馆目BB20062500已入库；06601本及具体传文尚未字面命中。旧目原条本轮直开失败，不纳入本批；取才裁减条实际复开成功。非穷尽式同义查重，不把字面零命中当所有异名皆不存在。五候选分别按原条、两篇论文、馆目、受读内容分类；同著同平台镜像不重复登记。

## 2. 本批逐项实读
### 1. 《大典會通》禮典取才·諸學取才時有故·命課學
韩国国史编纂委员会 NIKH jlawa_403_0200_0040_0090；https://db.history.go.kr/joseon/item/level.do?levelId=jlawa_403_0200_0040_0090。
2026-12-09重开l270–278，明确袁天纲背诵、范围数应天歌徐子平临文，其余诸书今废；只限取才时有故条。旧目直开本轮失败，复用前轮记载而不新增旧目条；不判确切修订年代、实际考试全年覆盖、民间断传或紫微安星法。15BQ初试条及15BO注解已登记，制度条作用域不同。

### 2. 金万泰〈조선조 命課學 試取書 『徐子平』에 관한 연구〉2012
KCI ART001708343；藏書閣 28:266–293；DOI 10.25024/jsg.2012..28.266；https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001708343。
重读l23–51：摘要称1466以来为命课学考试教材，讨论徐大升二卷本、日为主、格局、用神等。仅现代研究摘要及书目，作者归属和写作年代不能由此裁定，未获全文及底本原页。15CX同作者2010论文不是同文。

### 3. 金万泰〈조선조 음양과(陰陽科)의 명과학(命課學) 전공에 관한 고찰〉2026
KCI ART003325382；한류문화연구 6(1):227–248；https://www.kci.go.kr/kciportal/mobile/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003325382。
重读l8–34：官方学科、科举与取才、社会身份及正祖后课程转向择日。摘要的家族世传程度和原因属于研究者判断，未核全文、数据、引证，不能构造具体师承或证明民间术式连续/中断。

### 4. 国图06601《乾元秘旨》程枚覆刊读画斋丛书本
NCL数字对象经Wikimedia Commons书目镜像；306.5 06601；https://commons.wikimedia.org/wiki/File:NCL-06601_乾元秘旨.pdf。
重读书目l121–144及107：一卷一册，舒继英，清舒城程枚覆刊，戊戌序，9行21字，12.5×9.8cm，46数字页；不以循环年断具体印年，未核目标原叶或原件字节。京都BB20062500已登记另一合册，未证同物/独立祖本。

### 5. 《乾元秘旨》三台、刃星与历法分制受读
Wikisource现代转录；https://zh.wikisource.org/wiki/乾元秘旨。
重读l151–179：三台年支顺移4位、阴干刃位明确列出且批评戌丑辰未，刃段未单独指定日干或年干；中法百刻与西法九十六刻并列。只作七政四余接受文本及机械模型，不授古字形、现代紫微同名星或八字刃法权威，不裁定时间制度实际施行。

## 3. 新增机械一致性检验（限定传文）
本轮重读《乾元秘旨》l178–179，原文分别列中法十二时中四正各9刻、其余各8刻，及西法96刻；实际计算4×9+8×8=100，12×8=96。前者只是分配的总数恒等式，不表示每时实际长度按这些数值定义；需区分加刻、起刻、时界和绝对时间。又原文西法岁差每年51秒，按360度和60进位计算1度=3600/51≈70.588235年、1宫=108000/51≈2117.647059年、一周=1296000/51≈25411.764706年；传文所列70有奇、2117有奇相容，25410与计算差约1.764706年，仍须核原刻、舍入与采用常数。以上不等同现代天文岁差测量，不擅改历史数值；本书晚出，不能倒推元明特定制度或裁决P0。前轮三台与刃法复算复用，不重复计数。

## 4. 结算与门禁
本批五条限定来源候选（3书目/摘要、2受读），并有一组实际历法算术复核。无新增独立古本、宋元日干直接算法或早期紫微安星原叶。正式入库须经只读预检、实际产物哈希和树校验后原子发布；未完成不提前计数。例行恢复、查重、复核旧材料不算独立研究单元。实际耗时未知；本轮为积压候选清理及新增局部复算，不宣称达到5–10独立历史研究单元。优先解决累积候选准入，再选择独立早期紫微和宋元日干直接证据，停止扩大晚清外围。所有未决保持，transmission_impact=NONE，无正式写作/预测/付费。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: five bounded records for Joseon exceptional recruitment clause, Kim 2012/2026 abstracts, Qianyuan NCL06601 catalogue and received blade/Santai/timekeeping text; 1830 sources/366 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse 1555, 1865 initial-exam, 2014 and AKS prior records; preserve 100/96 ke and conditional precession arithmetic without ancient glyph, lineage, historical time mapping, predictive or runtime adjudication. Resume early independent Ziwei and Song-Yuan day-stem evidence.
