# 15FF-R11｜源流学术史与《捷览》整理说明：四条有限准入候选

2026-12-09，基线 3d41bed02e5b79a47114b5e681d870ca20820835 / 7a0c33f547aad30122c3279a3abf1ba396e53330。同会话复用实际读过的R1/R2（独立边界）、宪章、权威、图谱、广度、完整NEXT；五非ledger绑定、storage及view同上一轮。1821来源/364分片、state1.1677.0、222/222、819/581、63 OPEN五P0、核心CLOSED。0001/0002 BLOCKED_SOURCE_ACCESS、0005/0006/0007 OPEN不变。实际exact HEAD continuity run48326816253/job148384074931，SHARDED bootstrap 3d41bed02e5b79a47114b5e681d870ca20820835 logical ledger5eb699f7576bc7188c60544cf27b078a4c7fc251/5024599 bytes，registry1821/364 PASS、63风险/26 R2 tests；18项Actions 17 success、主CI48326816134 in_progress。未在聊天端重建ledger。正式准入需当前受控只读预检、核下载产物、精确blob/tree及原子非force发布，未完成不算入库。

## 1. 两个已执行查重回执
同一权威manifest和checkpoint，实际日志完整回执：
```json
{
  "query_id": "15ff-r11-taiyi-epoch-case-competing-origin-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-ACADEMIC-HISTORY-FOUR-ADMISSION-20261209",
  "request_blob_sha": "202ed547501e87d68dafa430490a95538d396d95",
  "registry_manifest_blob_sha": "2879eac67bd0a8fb880d83b98f99bd0b0a8dd633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 365,
  "records": 1821,
  "matching_files": 0,
  "per_term_matching_files": {
    "92758": 0,
    "92759": 0,
    "1004506938": 0,
    "Chinese Mathematical Astrology": 0,
    "Ho Peng Yoke": 0,
    "Peng-yoke Ho": 0,
    "9780415863100": 0,
    "9780203633632": 0,
    "关静潇": 0,
    "關靜瀟": 0,
    "紫微斗数源流探微": 0,
    "紫微斗數源流探微": 0,
    "9787516924600": 0,
    "978-7-5169-2460-0": 0,
    "BD13109380": 0,
    "太乙人道命法": 0,
    "太一人道命法": 0,
    "太乙真訣祖數": 0,
    "太乙真诀祖数": 0,
    "第697卷": 0,
    "第698卷": 0,
    "Volume 478": 0,
    "7a591ab4326ae771a1bec4293b655c8338990416": 0,
    "411999021002": 0
  },
  "hits": [],
  "truncated": false
}
```
```json
{
  "query_id": "15ff-r11-song-lian-lumingbian-print-controls-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-ACADEMIC-HISTORY-FOUR-ADMISSION-20261209",
  "request_blob_sha": "5351b598072e1776e86133ec4c5e8f28498fdc2b",
  "registry_manifest_blob_sha": "2879eac67bd0a8fb880d83b98f99bd0b0a8dd633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 365,
  "records": 1821,
  "matching_files": 5,
  "per_term_matching_files": {
    "11115": 2,
    "35832": 0,
    "祿命辨": 1,
    "禄命辨": 2,
    "祿命辯": 0,
    "禄命辩": 0,
    "宋學士文集": 1,
    "宋学士文集": 0,
    "Sibu_Congkan1506": 0,
    "Sibu Congkan1506": 0,
    "023031404035702": 0,
    "SBCK258_219": 0,
    "文憲集": 0,
    "文宪集": 0,
    "dihu/189": 1,
    "都利聿思經": 0,
    "五十一萬八千四百": 1,
    "五十一万八千四百": 0,
    "rarecatx0428879": 1,
    "ART001830368": 0,
    "서자평의 명리사상 연구": 0,
    "shixingji.club/library/ziweidoushujielan": 0,
    "城南草堂": 0,
    "觀槿齋": 1
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "11115"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15AZ-SAGAJIP-PIRWONJAPGI-1467-RECEIVED-AND-HOLDINGS-SOURCE-SHARD-R1.json",
      "blob_sha": "c010cfb58be7fefdb1d73c9bf73ea03fe69fcda2",
      "terms": [
        "五十一萬八千四百"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CF-SONGLIAN-LUMINGBIAN-SOURCE-SHARD-R1.json",
      "blob_sha": "7ef1cbb4039bbc3c75435c5f0b13685657ec988e",
      "terms": [
        "祿命辨",
        "禄命辨",
        "宋學士文集",
        "dihu/189",
        "11115",
        "觀槿齋"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15DW-REPUBLICAN-DAOZANG-REPRINT-SOURCE-SHARD-R1.json",
      "blob_sha": "dc56dd7c0c5e547c6f4b839a17fe8a3b95db7b78",
      "terms": [
        "rarecatx0428879"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SANCHEN-YUSI-COMPILATION-SOURCE-SHARD-R1.json",
      "blob_sha": "3cd7d6d0707676db36e3b2354bcee9cc52fe318b",
      "terms": [
        "禄命辨"
      ]
    }
  ],
  "truncated": false
}
```
前者来自run48323832106/job148373359593，后者来自run48326816253/job148384074931。Ho2003、关2024与KCI/现代捷览链接相应字面未命中，不等同穷尽所有异名。已读命中分片，15CF-SONGLIAN-LUMINGBIAN-SOURCE-SHARD-R1两条源ID EXT-TIANWEN-15CF-SONGLIAN-LUMINGBIAN-SIBU-RECEIVED-V16及EXT-TIANWEN-15CF-NCL-MINGLITERATURE-SONGXUESHIWENJI-1514-CATALOG；前者明确早已有三命、十一曜、518400及同柱异命论证，后者已有1514馆目11115。上一轮影像复核是既有受读的证据增量（无字节哈希、不升级登记旧条目），非新文献或原创数学发现。EXT-TIANWEN-15DW-NCL-RARECATX0428879-DAOZANG-REPRINT已登记，不重复。EXT-TIANWEN-15AZ-PIRWONJAPGI-V1-FOUR-PILLARS-WIKISOURCE-RECEIVED也早有518400与同柱异命；跨地域同数同论不证直接抄传。复用既有图谱/记录；不因同题重复计单元。未取得独立古本，原件及源流未决全部保持。

## 2. 四条实际再核候选
### 1. 何丙郁 Chinese mathematical astrology : reaching out to the stars (2003)
CiNii Books BB01543319；Routledge；https://ci.nii.ac.jp/ncid/BB01543319。
实际复核CiNii书目l108–166，2003、ISBN9780415297592、xxv+201页、九州及法政大学馆目；出版社检索可见版权2003但详情本轮直开失败。9780415863100为另版ISBN线索，不混作同一印次。前轮有关Table3.5及图3.22的局部提取不等于完整正文或图像复核，本条仅书目。

### 2. 关静潇《紫微斗数源流探微》(2024)
CiNii Books BD13109380；成都图书馆1004506938；https://ci.nii.ac.jp/ncid/BD13109380.amp。
实读CiNii l8–12/181–205及成都馆目l59–68/115–117/147–171，华龄2024.2，ISBN9787516924600，CiNii据2024.5第二次印刷、11,3,266p；成都11,266页。两馆目属同一著作的互补描述，印次/分页差异不证独立文本。商家称反驳何氏太乙、梁氏五星、王氏南北派，未读完整论证，不作历史裁决。

### 3. 이명재〈서자평의 명리사상 연구- 옥조신응진경을 중심으로 -〉2013
KCI ART001830368；중국학연구 66:361–389；https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001830368。
实读l25–38、48–78、95–111，摘要分析日干主体、通根、均平、藏干及新旧并用；参考文献使用后出《集成》、四库电子版、2011排印本等。其郭璞/徐子平归属和徐大升承继是现代论断，未获得论文正文或独立宋代原叶；非2023韩译者目录的重复登记。

### 4. 拾星集《紫微斗数捷览》现代整理本弁言与增补层
拾星集；网页所载心一堂2015/魏慕仁2025整理说明；https://tool.shixingji.club/library/ziweidoushujielan。
实读l10–42、55–80、109–137。明确尾页由清连元阁本补入并标记，异体字规范化，另由全书/全集补太微赋等；2015/2025为网页所述整理层，非古刊年。网页导航卷五增补与四卷底本分层。签跋所述伪托及疑序仅是所载判断，未核古原页；只登记编辑说明，不授权古籍全部文字、古本、题署或直接传承。
互证URL：成都 https://opac.cdclib.cn/opac/book/1004506938 ，出版社 https://www.routledge.com/Chinese-Mathematical-Astrology-Reaching-Out-to-the-Stars/Yoke/p/book/9780415863100 ，书商宣传 https://www.chinesebookonline.com/store/product/104674/紫微斗数源流探微_简体.html （只作为竞争观点入口）；另一网页 https://shixingji.club/public/ziweidoushujielan 为同一现代整理展示，非独立传本。古籍《捷览》尾部和增补不能作为1581原叶。前轮太乙697/698数表异常未达到独立原图/完整证据准入，保留未决候选，暂不将相关电子数表加入本批。

## 3. 实质结算与后续
四条候选，三书目及一现代整理受读；同一著作多目录合一条记录，不增加古代见证。不裁决太乙/五星/南北派的竞争解释、不将摘要当全文、不宣称首创或预测有效性、不重启排盘。源流研究仍须独立原叶与可定年宋元日干实际术式。高复杂度5–10目标：本轮主要为候选清理与只读预检准备，四个候选来源非四项独立新增历史研究；去重及例行门禁不计独立成果。已纠正重复计数并合批，不新增重复权威系统；有效耗时未知。下一轮核精确预检artifact和实际状态后再正式入库，若不合格修复，不在CI门禁未完成时声称正式准入。transmission_impact=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four bounded modern references (Ho 2003, Guan 2024, Lee 2013 and Jielan editorial note); 1825 sources/365 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse Song Lian, 1514 catalogue, Republican Daozang and Joseon counting records; no independent ancient copy, original glyph, lineage, prediction or algorithm change. Taiyi table discrepancies remain separate candidates; resume independent early Ziwei and Song-Yuan day-stem operational evidence.
