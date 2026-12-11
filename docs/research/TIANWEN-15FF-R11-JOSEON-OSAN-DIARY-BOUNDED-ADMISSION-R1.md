# 15FF-R11｜朝鲜紫微数文献候选限域准入（2026-12-11）

正式基线 9c906715cfca93755833d3ad5f7886c648637817，tree 0969f9c4e19dea3a2d555eb07f266ead08a493fe。上轮七源准入已完成；现1.1689.0、1870/374、68 OPEN五P0、222/222、819/581、core CLOSED。精确HEAD continuity 48725292557/job149781211816 success，实际读取全库回执如下。正式主CI尚在运行，候选分支先保存，不声称预检/正式准入已完成。

## 1 查重：实际三命中逐条核实

- 根 registry blob ea2ab50479450c39ce3fc7a00ea91cd713bf4a60，24145命中EXT-SHIDIAN-XU-ZHIMO-LUOJING-DINGMENZHEN-MING机器探针sha256中的偶然字串，非《五山说林》博客。低等级博客仍不另立登记。
- 14F blob f7be6405a22853e1a8708be18063e14035a0bf0c，EXT-TIANWEN-14F-WONKWANG-LEE-YINYANG-EXAMINATION已经登记同一博士论文、同一PDF地址，且旧记录有实测PDF SHA256 fc2a2c421a3893bc0bf43cbbc19ff1ae517b21a343cfed5650aaa3a0590be7d8。此次pp173–174属于已登记文献的新阅读范围，复用不加票；未重新下载论文核sha，不能假称本轮已重验旧字节。
- 14Y blob 5b76ab2ad5e85442425d56dffa32584c45427d13，EXT-TIANWEN-14Y-AKS-SILLOKWIKI-SANCHE-RETROSPECTIVE-IDENTITY为同作者三车一览辞条；明确指出紫微1870辞条已在根。两者均复用，不再登记。字面查询不等于全语义排除。

```json
{
  "query_id": "15ff-r11-joseon-osanseolrim-diary-20261211",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JINGJI-XUBIJING-BAOWENTANG-ADMISSION-20261211",
  "request_blob_sha": "de6c3377865f17fd4313469b6ea0f7b983bfebf2",
  "registry_manifest_blob_sha": "641ad76b6bef1b91d909b5ed1a63a366e46b3aa4",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 375,
  "records": 1870,
  "matching_files": 3,
  "per_term_matching_files": {
    "24145": 1,
    "576225": 0,
    "T13097958": 0,
    "이수동": 1,
    "李洙銅": 1,
    "조선시대 음양과에 관한 연구": 0,
    "算命紫微數": 0,
    "算命紫微数": 0,
    "荷齋日記": 0,
    "荷斋日记": 0,
    "GR33289_00": 0,
    "池圭植": 0,
    "池主植": 0,
    "五山說林": 0,
    "五山说林": 0,
    "K3-631": 0,
    "MF35-165": 0,
    "H_bgh_KJM_0210_0020_0010": 0,
    "E0038309": 0,
    "E0055194": 0,
    "GR35590_00": 0,
    "ITKC_BT_1441A": 0,
    "diaryUsrView.do?idx=733": 0,
    "VII-5-1023": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "24145"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14F-JOSEON-ZIPING-ZIWEI-SOURCE-SHARD-R1.json",
      "blob_sha": "f7be6405a22853e1a8708be18063e14035a0bf0c",
      "terms": [
        "李洙銅"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14Y-AKS-SANCHE-SILLOKWIKI-SOURCE-SHARD-R1.json",
      "blob_sha": "5b76ab2ad5e85442425d56dffa32584c45427d13",
      "terms": [
        "이수동"
      ]
    }
  ],
  "truncated": false
}
```

## 2 候选八条

见同批分片。1条后出受读、7条书目或人物归属元数据。K3-631馆目与PDF为同物件；实读馆目link15的38页PDF，零基35再次截图，清楚目标文段含康节所著紫微数、陈希夷术数、弟崇德问数、心地不明及火书；目前未完成字节/图像哈希，不晋级DIRECT_SOURCE_IMAGE_GLYPH_COLLATED_EDITION_UNBOUND，不宣称抄本独立谱系、16世纪原本或早期完整安星技术。馆目原生URL可经link15获取（直接URL偶发不可访问）。成均馆大学受读l410与抄本所著有细小归属文字差别，不能将作者与术源两说合并。目录两条《荷斋日记》只支持同一物件的不同责任项与原册定位，不是第二件古本；未读取目标日条。

## 3 本轮新独立证据：车轼中介假说及碑传内部年款

韩国民族文化大百科[车轼E0055165](https://encykorea.aks.ac.kr/Article/E0055165) l83–84、105–114实读，1517–1575，车天辂之父，引柳梦寅神道碑称徐敬德门人。实际读取[《於于集》卷六车轼神道碑](https://zh.wikisource.org/wiki/於于集/卷六) l199–222，碑文作「受學於花潭徐先生蔭德所」，并明确车天辂为其子。蔭德与徐敬德名的差异保留，另有蔭叔/现代敬叔等异读。碑文正德丁丑九月二十六日生、享年五十九，与1517–1575虚岁计算相合；但受读「萬曆甲辰」后明年卒与1575不合，甲辰1604、次年1605；甲戌1574、次年1575才相容，只是机械候选，不能静默改古字。且碑文称车轼卒已45载、车天辂已经卒，依1575推约1620，和1615后写成相容；不强行定撰年。保留现代馆目与受读年款矛盾，待原碑或明确刊本原页。

成均馆大学l393相邻另一轶事明言作者父亲幼年从徐先生受业、目睹、常转述；紫微段l410没有明确同一来源限定。因此「徐敬德—车轼—车天辂」可作为家族知识/叙事中介的待核假说，不能证实车轼传授紫微数，也不能把焚书叙事标为其亲见。时间算术：徐卒1546，车轼当时约29岁；车天辂1556生、父1575卒，约19年父子生存交集；师生时间相容仅是必要条件。原碑受读非原影，尚未查全库新词E0055165、車軾/车轼、於于集/於於集、柳夢寅/柳梦寅、車公神道碑銘，暂不纳入八条；下一次合批查重。无直接术数传承边、无历史算法或预测效验。

## 4 发布边界

原始两篇候选研究与本稿同PR368保存。只有基线及候选门禁完成、固定内容进入正式分支且现有只读预检通过后，才可原子准入八条；预计1878/375、1.1690.0，不是已完成状态。预检草案不主动触发正式分支写入；核对查询/文档/分片实际blob后加入正式case配置。P0/风险/图谱/运行时全部不变。下一步优先独立宋元日干运算与早期紫微安星机制，不重复已证外围著录。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: eight bounded Joseon Osan Seolrim and Hajae diary controls (one received quotation, seven bibliographic controls); 1878 sources/375 shards, 68 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse Lee dissertation and Sillokwiki; preserve K3-631 direct-view locator without hash-bound glyph grade, Cha family intermediary as unadmitted lead, diary target folio and early independent mechanical transmission unproved. Resume independent early Ziwei and Song-Yuan operational evidence.
