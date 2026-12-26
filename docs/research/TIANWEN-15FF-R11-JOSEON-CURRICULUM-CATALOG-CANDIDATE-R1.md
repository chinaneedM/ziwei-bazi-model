# 15FF-R11 朝鲜命课教育及五行精纪藏本四项限域准入候选

2026-12-13，固定父 d7903f20d992d717b881d23d0b1290c4a04f177d / tree 47f95f60c6d193d21946073916e19d047206945a。候选4条、两书目两官方收文。正式计数仍1953/385、69 OPEN五P0、222/222、819/581、core CLOSED；不先行加计。实际读取精确 continuity run49121492806/job151103599376 success，SHARDED ledger b5b022918bbb5a9b00012cf66b20a4c0a8c2be52 5400629 bytes、registry1953、69 parent preserved、R2 6807 bytes PASS。主CI最后仍运行。前批长文见 TIANWEN-15FF-R11-ZHU-BEN-REFERENCE-ROLE-REVERSAL-CANDIDATE-R1.md。

## 1. 来源准入边界
1. EXT-TIANWEN-15FF-R11-JINGJI-NLK-CNTS-00047968483 — 韩国国图《五行精紀》卷30–33乙亥字残本镜像书目
   https://commons.wikimedia.org/wiki/File:CNTS-00047968483_五行精紀._卷30-33-_寥中(宋)_著.pdf
   l101–106,122–144；4卷1册残本，9行17字双行注，半郭22×15.5cm；KOL000000585、UCI G701:B-00047968483、M古023-72-79。1495在otherNumber字段，不作印年。152页、平台SHA1非自行哈希；原始PDF及本轮馆方详情未取得。与已登34卷6册CNTS-00047981911分列目录物件，版次/文本独立性未裁。
2. EXT-TIANWEN-15FF-R11-JINGJI-AKS-WONKWANG-CATALOG — 韩国学中央研究院《五行精紀》圆光大学藏本书志
   https://dh.aks.ac.kr/sillokwiki/index.php/오행정기(五行精紀)
   l17–23,43–51；圆光大学中央图书馆34卷6册，乙亥字本，刊年刊者未详；所述1196周必大及1228岳珂序为书志报告，未核原序原叶或藏本号，不能与国图残本合并或计独立古本。
3. EXT-TIANWEN-15FF-R11-NIKH-GYEONGGUK-1555-LIUREN-NOTE — 《經國大典註解》后集礼典〈取才〉六壬条
   https://db.history.go.kr/joseon/item/level.do?levelId=jlawb_030_0020_0030_0160_0490
   l265–283，唐人不欲子·徐元道符撰，法典异作六任；背讲袁天纲、12题临文。仅注解归属和书名，不确认唐人身份、作者或现代六壬/紫微技术。1555版次来自既有15BO，未核该版原叶。
4. EXT-TIANWEN-15FF-R11-NIKH-SEOUNGWANJI-EXAM-REFORM — 《書雲觀志》卷一〈取才〉命课学书目及改革
   https://db.history.go.kr/joseon/item/level.do?allViewYn=Y&levelId=jlawb_650_0020_0050
   l275–277分别回引大典通编13题、春夏秋冬等4题阶段、辛亥釐正及官职取才协吉通义；不同考试类别与回顾层次分离，复用15AY1791及13ZU1797。未核编志原刻、连续实际施行或旧术法失传。
本轮实际复读Commons l101–144，AKS l17–23及43–51，NIHK六壬条l265–283与书云观志l275–277；韩国国图直接master_bib_no=21792462本轮打不开，前轮馆目页位声明只作为历史工作定位，不作本次独立复核或实物字形。四来源均有对应独立文本范围，书目不等于独立古本或原字，且无直接传承或预测验证。

## 2. 查重与语义控制
```json
{
  "query_id": "15ff-r11-nlk-classification-and-joseon-curriculum-crosswalk-20261213",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-WUXING-STRENGTH-UPSTREAM-ADMISSION-20261213",
  "request_blob_sha": "ea41b02023443334bbd1d2ec4a683f2899f078da",
  "registry_manifest_blob_sha": "9ad6bc607484d3596a7498c0a723ec7c84b6919c",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 386,
  "records": 1953,
  "matching_files": 6,
  "per_term_matching_files": {
    "21792462": 0,
    "CNTS-00047968483": 0,
    "KOL000000585": 0,
    "G701:B-00047968483": 0,
    "M古 023-72-79": 0,
    "2803259d289b7cc9f40c8cddf3dddbe8b96d9202": 0,
    "kda_11203018_002": 1,
    "jlawb_030_0020_0030_0160_0490": 0,
    "jlawb_030_0020_0030_0160_0500": 1,
    "jlawb_030r_0020_0030_0160": 0,
    "jlawb_650_0020_0050": 0,
    "觀梅數": 0,
    "观梅数": 0,
    "欄江綱": 0,
    "袁天綱五行精紀": 1,
    "CNTS-00047981941": 0,
    "KOL000021702": 0,
    "CNTS-00109610231": 0,
    "KOL200200680": 2,
    "자미수": 1,
    "오행정기": 0,
    "SK1606": 1,
    "1kghpl439ynfo": 0,
    "1l9qoaxg07zm2": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "자미수"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13ZU-JOSEON-ZIWEI-BAZI-SOURCE-SHARD-R1.json",
      "blob_sha": "2e2f1d364b2d3239f9fb2ebf98385ed14f0faea4",
      "terms": [
        "kda_11203018_002",
        "jlawb_030_0020_0030_0160_0500"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14U-NATAL-HISTORY-SOURCE-SHARD-R1.json",
      "blob_sha": "fcf7a30bedafed3e485be2ab3618207f9f305313",
      "terms": [
        "KOL200200680"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14W-XUANSOU-FANG-SANCHE-SOURCE-SHARD-R1.json",
      "blob_sha": "ffca6fec24176fb6f53b4e7d1f6d7036c91b133c",
      "terms": [
        "KOL200200680"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15BN-JOSEON-EXAM-FOLIOS-SOURCE-SHARD-R1.json",
      "blob_sha": "e1e0acf12a22db3608dc7fefe8b47ed5f70edab4",
      "terms": [
        "袁天綱五行精紀"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-ZHIMIFU-EDITION-AND-RECEIVED-SOURCE-SHARD-R1.json",
      "blob_sha": "a9e57c4ee71f9f48378b72b9b3fe26d632991a56",
      "terms": [
        "SK1606"
      ]
    }
  ],
  "truncated": false
}
```
实读6个命中文件：复用EXT-TIANWEN-13ZU-SILLOK-SEJONG-1430-EXAM、EXT-TIANWEN-13ZU-NIKH-GYEONGGUK-1555-WUXING-NOTE、EXT-TIANWEN-14W-NLK-ZIWEISHU-KOL200200680-ABSTRACT及已登记14U、15BN、SK1606等证据。root AKS紫微数条复用。四候选精确身份词为零命中，不据字面零自动断独立；不同CNTS及KOL对象范围、不同官方条文、后世回述与当年实录各自有界；既有CNTS-00047981911 34卷6册11行20字、国图残本4卷1册9行17字不可并同物，但尚不证版系独立。圆光大学书志未明馆号，单计书志，不加实物票。14U旧原页仍优先，恬裕斋卷32电子重复不另登。

## 3. 制度层实际增量
书云观志l275明确将大典通编所录的13题书目与后革春夏四题（袁天纲上篇、徐子平、范围数、应天歌）、秋冬袁天纲下篇及同临文分开；13题表仅4题（4/13，约30.77%）在后一限定名单同名。袁天纲上/下篇规范化仅为题名比较；非实际学习范围或全朝鲜旧书禁绝。l276另述聪敏考讲旧例命课学4题，l277官职应试协吉通义；不可把取才、聪敏、官职考试与法定科试混为一项。正宗辛亥与已登1791实录的具体书名差异保持，不反写原文。独立六壬注的唐人归属不能移植给紫微数；六任字形只在官方数字校注层。梅花《观梅数》早题与后世梅花版本未证明同一。跨术数仅共享制度史导航，不改其他项目或算法。

## 4. 准入规则
四项均须现有sharded只读preflight复算、输出独立核验和非force发布；不改变矩阵、传承图谱或旧风险。新正式来源目标1957/386，实际正式计数须领取发布回执后再更新。五P0、原叶可取性、具体刷印年代、作者、技术及独立早期紫微安星待证。下一步独立早期技术原证，不重复同一旧书命例。TRANSMISSION_IMPACT=NONE。

## 预检前向勘误（2026-12-13）

精确候选 HEAD cd48d0180a4d478bf8edbeebf595594adc324ad1，run49122438942/job151106567034：17个direct-folio测试通过，state PASS、registry1957/386 PASS；risk gate `latest research family review missing` 拒绝，未生成正式发布回执。配置把本研究族前缀13CU误写成工作数量4CU；本次仅还原既有13CU族标识（四项候选数量不变），保留全部权威、原query、shard、风险及验证逻辑，不改门禁，重新执行只读预检。实际预检与发布结果以新HEAD回执为准。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four bounded Korean catalogue and curriculum records (two metadata, two received institutional texts); 1957 sources/386 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve NLK classification rather than printing date, distinct holding and text identities, exam categories, original leaves and attribution boundaries; no direct lineage, independent ancient witness, runtime or prediction. Return to independent early Ziwei and Song-Yuan day-stem operational evidence.


## 2026-12-26｜乙亥字残本目标页补证（候选）

[卷30乙亥字残本与木板本对校](TIANWEN-R1-JINGJI-KOREA-CNTS47968483-YIHAE-V30-FOLIO-CROSS-COLLATION-20261226.md)实际显示封面标签古1495/19和卷30第6–11幅，馆目1495仍不可作印年。四处限定字读与另一已登记木板本相合，原始文件及独立底本关系未核，不提升正式来源权限或新增登记。
