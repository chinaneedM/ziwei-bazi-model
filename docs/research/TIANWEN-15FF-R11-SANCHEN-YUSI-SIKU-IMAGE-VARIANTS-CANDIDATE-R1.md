# 15FF-R11｜三辰卷三十与四库星学卷七影印异文控制（候选）
 
2026-12-09。基线 edc142d0a1885b64cdfe8b7247e5f317dc8749c7 / tree 606978309334b6f3522d3e80e3bf86d9076de67b。连续性 run 48269668395/job148183969170 实际成功；SHARDED bootstrap、63风险测试、26 R2测试通过；逻辑ledger 5812e87eadbda78ec10b025a936efbeddeef2808 / 4991502 bytes；1815正式来源/362片、63 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。此文只保存候选，不更新权威计数。启动时主CI仍运行。五非ledger绑定、storage与manifest绑定实际相符；未重新独立重建22片全部字节，不冒称完整R2 fast path已验。

## 证据与复用

- [三辰卷30 电子受读](https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1lomxj13kcjz7)，实读l182–197。复用旧文 TIANWEN-15FF-R11-SANCHEN-ZHULUO-THREE-LIMIT-AGE-PALACE-REPLAY-R1.md 及13ZX、13ZW、SANCHEN-YUSI-COMPILATION分片；同一入口和原有年龄重放不重复计为新研究。底本与静嘉堂物件、2016影印479–747对应未核。
- [Mak 2014 SCIAMVS论文附录D](https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf)，本轮实际看PDF零基页61、62、63、64（印页166–169），所附四库《星学大成》卷七叶39–45影印。此为已知现代论文中嵌入的特定影印，不是新发现独立古本、未取得物理原件、未做独立字节校验。论文与其嵌图不算两个古证。与[四库电子受读](https://zh.wikisource.org/zh-hant/星學大成_(四庫全書本)/卷07)互证。
 
## 新的候选控制

1. **旺度数值及定位词。** 三辰l186双女辰星三五中，四库7.41影印作二五中；太阳白羊19、月金牛3、土秤21、火磨蝎4与7可作共同参照。金星条四库影印见柳十三，三辰受读只有十三，未定坐标、语法与具体度数解释，不能直接统一数组。不能由后出影印裁定南宋底本，也不能排除OCR漏字。
2. **水星条件。** 三辰l185附阴善庆与四库7.40附阴害病文字冲突；昼日木土、夜月火金以及金木善火土恶为共同上下文。只记录历史术文性质差异，不作现实健康推断。四库图像不解决三辰原叶异文。
3. **出生后三日月位、福德与相貌。** 四库7.41明确三日月位的计算文字，继而按昼日夜月及日月相去宫计算相貌福德；三辰l188–190电子受读有断裂。不同的时间输入和宫位派生应分开登记；不能从电子文本的缺漏推断古本确实残缺，也不将共同宫名等同紫微安星。
4. **行年与照应边界。** 四库7.43–44与三辰l194–195都见每年一宫、十五度照应；生日/日生字序、正照/沾照、相对宫语句不一。不得擅断含边界、角距离坐标、顺逆方向和生日换限。作为纯条件模型，以固定起宫a、整年偏移y，分别试(a+y) mod12与(a-y) mod12；本轮工具层枚举12×12得到同宫24、异宫120，同宫仅y=0、6。此数学结果不是古法方向裁决，亦不重复计旧竹罗三限年龄重放。若既有机械控制已涵盖则复用。
 
## 边界及NEXT

影印可支持所见四库字形，不证明《三辰通载》宋本原字、同版、直接紫微源流或日干体系。出生太阳位置与时辰起命不等于紫微月时起命，前一共通问题仅复用。新的查询与候选同时提交，以全registry及历史证据语义查重后才可决定准入。P0五项原样；不改图、算法、状态版本；transmission_impact=NONE。主线仍独立早期紫微实际安星、宋元日干机制；本轮未取得其新独立见证。下一轮先领取精确HEAD查询回执、逐条核对命中及已知专题，必要时拆分查询。不得把同一图版、数字文本或重复校读计作多份来源。

## 2026-12-09｜实际影印复核、全库查询领取及前向纠偏

精确基线 c6102df6063e4e18b830a86ef4aad6f11aba992f，连续性48271335907/job148189700692实际成功。实际全库查询回执：
```json
{
  "query_id": "15ff-r11-sanchen-yusi-siku-image-and-niqian-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JINGJI-KINSHIP-ADMISSION-20261209",
  "request_blob_sha": "077005d559b19afa13cf89491237666c850f8e01",
  "registry_manifest_blob_sha": "dcd3f6565510c3b265507d2b30ad046eaeedd10d",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 363,
  "records": 1815,
  "matching_files": 4,
  "per_term_matching_files": {
    "11375": 1,
    "1214702": 0,
    "倪文僖集": 0,
    "倪文僖公集": 0,
    "倪謙": 0,
    "倪谦": 0,
    "贈天文生萬英序": 0,
    "赠天文生万英序": 0,
    "萬英": 0,
    "万英": 0,
    "013727-013732": 0,
    "BD13393320": 0,
    "252940BH": 0,
    "1m54y9jfery8r": 0,
    "06590": 0,
    "7461522579262537769": 2,
    "1lomxj13kcjz7": 0,
    "西天聿斯經": 0,
    "西天聿斯经": 1,
    "SCIAMVS_15_105-169_Mak": 1,
    "雙女辰星": 0,
    "双女辰星": 0,
    "附陰即陰": 0,
    "生後三日": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "11375"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13ZW-TANG-SONG-NATAL-SOURCE-SHARD-R1.json",
      "blob_sha": "35ba14024d22fd90c948bb5daf37c4dbc2710773",
      "terms": [
        "SCIAMVS_15_105-169_Mak"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-DONGWEI-SANCHEN-RECEIVED-SOURCE-SHARD-R1.json",
      "blob_sha": "76df4ba65eb939ed23a452825442e456bcaf2efe",
      "terms": [
        "7461522579262537769",
        "西天聿斯经"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SANCHEN-GUANKU-XINGPING-SOURCE-SHARD-R1.json",
      "blob_sha": "a60e40585c4016dbd0bf36670efb1f7424a6566f",
      "terms": [
        "7461522579262537769"
      ]
    }
  ],
  "truncated": false
}
```
四命中文件全部实际解析。11375根命中为读秀IP限制EXT-DUXIU-PUBLIC-PREQUERY-IP-AUTH-BOUNDARY-2026的无关字面，不是倪集；Mak论文已有EXT-TIANWEN-13ZW-MAK-2014；三辰同一书ID已有EXT-TIANWEN-15FF-R11-DONGWEI-SANCHEN-7461522579262537769目录及卷29、EXT-TIANWEN-15FF-R11-SANCHEN-V2-PALACE-SCOPE及EXT-TIANWEN-15FF-R11-SANCHEN-GUANKU-TABLE，非新增独立书。卷30范围可另核而不能重复计对象。

本轮实际打开Mak论文附录印页166–169（PDF零基61–64）逐图复核，确见卷七二五、室、附阴害病、三日月位和正照等。对照三辰卷30 l183–197。既有2026-12-02专题 TIANWEN-15FF-R11-QIZHENG-EXALTATION-SIGN-DEGREE-CONTROL-R1.md 已完成二五/三五、四与七分读/乘读、室/奎校改、木星度数表注不符及P4071双女用语。故不得把上轮整组旺度比较或旧模型算新发现；本次实际影印复核属于证据等级补验，原候选数量不可直接视为五项新发现/正式验收。Mak印页143注17之三五是编辑校改，非底本字形。印页128注116解释行年为从命宫起逆时针移宫，不可将此直接等于任意现代支序符号；印页145–146及注21的三日月与昼夜派生另有并行引文。只记录现代研究者解释与已见影印的区别，不新增独立来源，不再重复计算前次三辰竹罗三限或纯条件方向比较。全部未决与权威计数不变。
