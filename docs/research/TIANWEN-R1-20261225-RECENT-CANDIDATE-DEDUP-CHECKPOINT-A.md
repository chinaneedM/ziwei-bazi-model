# 天问 R1｜12月25日近期候选全库查重检查点 A（待执行）

固定主 7b95747f3f5376e776248d380f14a65e841b07af，候选父 44c97087bca75b4aa20f0af62e979cb109e1bb02。实际主15/15 success，候选run51761628711 success。实际核对当前R2恢复视图checkpoint TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220 与registry manifest真实blob cd019f1247841ab7867f98e9eba302dd13787bfe 一致。完整NEXT原字段已读取；本提交不改变六权威、正式来源、矩阵、图谱、风险、NEXT或算法。

## 目的与范围
近期连续多轮仅有定向查重，不能证明新候选未登记。按R2既有请求机制提交24个字面词，覆盖王安石两篇、王鸣盛《蛾术编》、金元星丸漏、逢雨亭民国讲义、《通俗编》、《怡云志》和《诸书博览》。只执行已有registry扫描，不新增数据库或workflow。当前请求尚未执行，既往研究回执中无法独立复核的网页、截图或计算声明仍依证据纠偏最终限定保留待核；本轮不追认王安石专题的旧外部回执，不将工程验收当成史料确认。

本轮实际web检索得到《三辰通载》卷30识典电子传文（https://www.shidianguji.com/book/7461522579262537769/chapter/1lomxj13kcjz7），回显《西天聿斯经》命宫、强弱宫及水星阴阳属性。复读主仓三份旧专题 SANCHEN-YUSI-SIKU-IMAGE-VARIANTS、SANCHEN-479-484-PREVIEW-AND-YUSI-TERMINAL-PAGE-LOCATOR、SANCHEN-FULLBOOK-PALACE-STRENGTH-KETU，确认同一章节和对应问题早有研究；0新证，不重复计数。未打开目标原图或PDF。保留原NEXT中真正欠缺的独立原页与异文裁决。

## 验收与下一步
本次请求预检符合validate_request：字段集合、checkpoint、manifest、24词唯一、limit20、8192字节预算。候选分支仅适用中央CI；归档后主分支连续性workflow才是实际全库请求执行的适用门禁。须领取精确提交/job的query JSON，确认PASS、ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY、409文件/2040记录、请求及manifest blob、truncated及各词命中；若截断须分批，不可将limit视为扫描范围。当前无全库结果，0正式来源新增，0新史料发现，0风险关闭。命中后逐来源ID消歧，再评估是否需原叶取证；未命中不等同语义无重复。低产出纠偏：从无边界重复查找转为一组已保存候选的统一查重检查点；后续以实际结果检验收益，非已完成治理验收。回退仅撤回本请求及检查点文档，不删除旧请求历史。TRANSMISSION_IMPACT=NONE。


## 2026-12-25 执行闭环｜固定HEAD的受控本地全库回执

本轮在固定8804e6d7db3a176f804349e6cc71c6e999b7d832的受控本地checkout，实际执行同一24词request并核对其Git blob、manifest、真实checkpoint及完整来源布局。结果PASS：409文件、2040记录、1个命中文件，未截断。“通俗编”和“JDLS0278”均命中既有EXT-TIANWEN-13ZW-ZHAI-HAO-TONGSUBIAN（清翟灏卷二十一〈八字〉受读）；其余22词为零字面命中。已核命中记录，不重复登记该来源。

这是本轮实际本地执行回执，不冒称下载到了上轮GitHub job的原JSON；零字面命中也不证明王安石等候选为全库首次或已经完成原叶/语义准入。本检查点至此有可复核的执行结果，历史“待执行”状态原文保留。后继request转至K3-437原叶补证的当前词组及新manifest绑定，本旧结果只对应下列旧身份。

```json
{
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "query_id": "15ff-r11-dec25-recent-candidate-dedup-wave-a",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-SONGLIAN-YANQIN-BAIFAN-ADMISSION-20261220",
  "request_blob_sha": "6cc2589feea2c9d005e978c2fd5795026d18c799",
  "registry_manifest_blob_sha": "cd019f1247841ab7867f98e9eba302dd13787bfe",
  "files": 409,
  "records": 2040,
  "matching_files": 1,
  "per_term_matching_files": {
    "王安石": 0,
    "汴說": 0,
    "汴说": 0,
    "推命對": 0,
    "推命对": 0,
    "SBCK203_2663": 0,
    "蛾術編": 0,
    "蛾术编": 0,
    "1mf14r5371kbu": 0,
    "星丸漏": 0,
    "星丸木漏": 0,
    "秋澗集": 0,
    "逢雨亭": 0,
    "哲學講義大全": 0,
    "027032013015301": 0,
    "通俗編": 0,
    "通俗编": 1,
    "JDLS0278": 1,
    "怡雲志": 0,
    "怡云志": 0,
    "LYJJZwXYJcCX": 0,
    "1mj2a3f7wu4uy": 0,
    "諸書博覽": 0,
    "诸书博览": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-13ZW-TANG-SONG-NATAL-SOURCE-SHARD-R1.json",
      "blob_sha": "35ba14024d22fd90c948bb5daf37c4dbc2710773",
      "terms": [
        "通俗编",
        "JDLS0278"
      ]
    }
  ],
  "truncated": false,
  "request_matches_head": true,
  "manifest_matches_head": true,
  "head": "8804e6d7db3a176f804349e6cc71c6e999b7d832"
}
```
