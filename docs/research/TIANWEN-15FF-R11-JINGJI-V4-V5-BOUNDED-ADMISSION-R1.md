# 15FF-R11｜五行精紀卷四、五受读证据有限准入候选（2026-12-09）

## 1. 固定基线与全库查重

HEAD `ba38a27446e6a0a4c59df33e7c2604bbafb52831`，tree `8f36982f6a237820d050a418e680689153010900`，[continuity run48246218606/job148105250405](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48246218606/job/148105250405) 实际成功；SHARDED bootstrap PASS，ledger eee60cb2e6373d7e059a8c48b9a6bdd6323c2226 / 4958511 bytes，父63 issues保留，R2 view6998 bytes。state1.1673.0，1804来源/360片，Matrix222/222、graph819/581、63 OPEN五P0、core CLOSED。六权威对象未变化，复用前一轮完整恢复约束与本HEAD成功的连续性日志；不声称本轮重新读入全部分片原字节。主CI末次观察未完成时不能发布正式准入。

实际全库字面回执：
```json
{
  "query_id": "15ff-r11-jingji-v3-ghost-combination-v4-v5-substitution-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-BEIDOU-JAPAN-ADMISSION-20261209",
  "request_blob_sha": "54df77d1d7819c1ca4384152fcb9a19f93b25ac1",
  "registry_manifest_blob_sha": "4e851877145e43aa5e12686765e380c7b479c0ff",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 361,
  "records": 1804,
  "matching_files": 1,
  "per_term_matching_files": {
    "1lmyj9xuw16p2": 0,
    "1lnvyv377eale": 0,
    "1lmyj9wsa017q": 0,
    "包成合祿": 0,
    "包成合禄": 0,
    "己人正月": 0,
    "食神之魁": 0,
    "申卯代": 0,
    "寅未代": 0,
    "亥未代": 0,
    "巳酉代": 0,
    "六壬己亥不為官": 0,
    "六壬己亥不为官": 0,
    "庚四金陽之數": 0,
    "壬為真木數三": 0,
    "壬為真水數三": 0,
    "1lmyj9vmiqjob": 1,
    "鬼合格": 0,
    "命鬼合格": 0,
    "鬼嘯": 0,
    "鬼啸": 0,
    "李待制": 0,
    "王相公": 0,
    "癸巳年辛酉月庚寅日辛巳時": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15FF-R11-ZHENGZHUAN-JINGJI-V3-SOURCE-SHARD-R1.json",
      "blob_sha": "416fa8f950895b3b678b7ef92b41628c75a97e49",
      "terms": [
        "1lmyj9vmiqjob"
      ]
    }
  ],
  "truncated": false
}
```
361文件、1804记录，24词中仅卷三章节ID命中1分片。实读命中分片：EXT-TIANWEN-15FF-R11-JINGJI-V3-STEM-REFERENCE 已登记同一章节，不再为鬼合及两命例另加来源票。另实际读五个相关精纪分片：13ZM卷33、15CG卷18、15FF韩国馆目、SANCHE-JINGJI年日参照及ZHENGZHUAN-JINGJI-V3；都没有下列三个具体章节入口，已有06857、2621物件及维基同书入口复用。字面查重不保证绝对语义无重复；本候选仅按已读章节和新范围登记，不增加古代独立物件。

## 2. 实际回读及准入边界

- [06857卷四](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyj9wsa017q) l14–34、179–200：甲午代己的真五行条件与丙段甲己替代的寅未条件并存；同一干不同替支，不能将禄位、藏干成员与合化条件等同。l12电子合表残缺，l28完整五合表可作本页条件复核，不作原字裁定。
- [06857卷五](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyj9xuw16p2) l10–14、41–62、96–112、127–140 与[维基受读](https://zh.wikisource.org/zh-hans/五行精纪) l1924–1974相核。己人丙寅食魁确见正文，现代己日假设为正印而非食神；同段的火土关系及寅午戌是必要语境。戊火数二/三、六己/六甲保留。壬段l102–112明载真木及己亥纳音木制土，不能直以壬日己正官覆盖；同段也有火数足而复官的条件，不能将己亥永远排除为官。l125与l140另明列同阴阳干鬼及克制救应，非独立日主证据。
- [2621卷五](https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyv377eale) l14、83–89、112–118：仅清楚的局部受读（戊段替代、丙寅食魁、庚段替代）可核；严重乱码不当作缺文，不从机器提取裁定手稿原字。
三条限域登记候选分别绑定上述章节，证据级 RECEIVED_TEXT_VERIFIED，不含原叶、独立宋元本、实际命例反馈、预测效验或传承边。复用前批[十干替代及食魁](TIANWEN-15FF-R11-JINGJI-V4-V5-STEM-SUBSTITUTION-AND-FOOD-REFERENCE-CONTROL-R1.md)，不将本轮回读再次计作新术式发现。

## 3. 卷三受读补证：鬼合与鬼啸、重耦与重窃

实际对照[06857卷三](https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyj9vmiqjob) l165–180、[维基卷三](https://zh.wikisource.org/zh-hans/五行精纪) l1520–1539。前轮十组鬼合及李、王两例确在传文内；复用既登卷三ID。新补证：鬼合十组的第三干为鬼干五合伙伴，而紧接的鬼啸举甲见庚再见丙，丙克庚但非庚的五合乙，且王例与丙辛合、三合并存；因此两术名不可直接合并为同一三干函数。另后段维基为三吞三耦、重耦，瞿氏电子提取为三吞三窃、重窃，双方例项均为甲见壬三次、己三次或两次、庚两次。保留耦/窃异读，甲日参照下壬偏印、己正财、庚七杀仅是现代对照，不能把此处“窃”一概解释成现代我生食伤。这是两个独立受读范围差分，原字未核。不得重计已完成鬼合及命例。

## 4. 后续及门禁

本组将三个章节记录送既有只读预检（非正式准入）；预检通过、实际payload逐blob核验、父HEAD必要检查通过后才能原子发布。新术式差分两项，候选来源记录三项（来源数与工作单元分开）。候选余项：续道藏目录及数字归属、杨慎格局批评、卷四方向控制均未正式准入；不遗失先前回执。常规目标15未达到；本轮优先清理候选积压，不重复同书检索凑数。后续应回独立早期紫微实际术式与宋元独立日干证据；五P0与63 OPEN全部保留，原叶未得，不终验，不修改算法。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three scoped Jingji v4/v5 received-section records; reuse 06857/2621 physical holdings and existing v3 source. 1807 sources/361 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve context-dependent substitution, food and officer reference, glyph ambiguity and ghost-combination distinction; no independent ancient copy, original glyph authority, direct lineage, prediction or algorithm change. Resume independent early Ziwei and Song-Yuan operational evidence.
