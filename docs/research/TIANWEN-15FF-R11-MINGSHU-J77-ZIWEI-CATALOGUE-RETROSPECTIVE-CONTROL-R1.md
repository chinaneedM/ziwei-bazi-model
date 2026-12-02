# 15FF-R11｜《明书》卷七十七紫微书目：清初回溯著录与明初原目边界（2026-12-02）

## 先行事务验收

《五行精纪》四项有限准入：[只读预检46866402396](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46866402396) job143408831109，29/29；[正式发布46866877201](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46866877201) job143411452577 实际成功，日志 R11_WUXINGJINGJI_EXACT_PREFLIGHT_BLOBS_MATCH=5、63风险及18 R2测试通过、非force push且远端HEAD一致。实际正式HEAD c59a65d891352b38f36e462ca8c4f8689df75fcd / tree bf4220bb513d70b087aaef1a1c8dc0d0c285bb2d，父6ad4f6db57d9df4cbd131d519d42f03bcb0dfb5b，API核实五正式文件SHA全部匹配预检，六权威binding 6/6；state1.1622.0、1621来源/312片（647+974）、222/222、819/581、60 OPEN五P0、core CLOSED。正式bot HEAD独立Actions返回0，不能当作独立CI成功。仅三馆目/替身著录及一现代凡例，不增原字、独立古本或传承边。本次移除已经消费的pending/publish临时job，保存五expected_blobs并增只读历史回放项，原发布历史可查。当前退役commit的CI另验。六权威对象保持。

## 新候选书目

- [国图数字扫描NLC511-023031404024699-32918，第六册PDF p184](https://upload.wikimedia.org/wikipedia/commons/4/4d/NLC511-023031404024699-32918_%E6%98%8E%E6%9B%B8_%E5%85%AD.pdf#page=184) 本轮实际零基183截图成功（所显示原书页1570，右边版心《明書 卷七十七》）。左端第二列下接左端第一列可辨「紫微照勝經」，其后洞玄經、變化賦、紫微真數、紫微千金賦、銅板經、消息賦、黃金尺賦，左端下方还有紫微掌字样，续页未目验，不把词尾OCR当作原字。其他列有子平口訣、通變淵源、五行精紀、子平淵源、洞微淵源、寸金易鑑、三辰通載等。只为显示分辨率局部原影目验，未取PDF/image字节哈希或底本刊记，不作完整逐行原字终裁。 
- 同一对象[p185](https://upload.wikimedia.org/wikipedia/commons/4/4d/NLC511-023031404024699-32918_%E6%98%8E%E6%9B%B8_%E5%85%AD.pdf#page=185) 抽取l4416载紫微數，零基184截图失败，保持受读等级。另 [SSID-12905631 p109](https://upload.wikimedia.org/wikipedia/commons/7/79/SSID-12905631_%E6%98%8E%E6%9B%B8_14.pdf#page=109) 与p110搜索结果亦见相应题名，仅索引，尚未确认底本身份、刊记或独立性。
- [四库总目所录《明书》](https://zh.wikisource.org/zh-hant/明書) 及[CText书目858813](https://ctext.org/wiki.pl?if=gb&res=858813) 均指清傅维鳞撰，《总目》称康熙十八年诏修明史征其书。清初编纂层与早先书目著录的时代不同；不能据《明书》之名作明初同时代实证，也不能把目录中并列题名等同存世独立古本或规则同一。CText章582400索引为受读辅助。 
- 复用[13ZY](./TIANWEN-13ZY-WENYUANGE-ZIWEI-ZIPING-JOSEON-PRINTING-R1.md)、13ZZ、15BN既有1441《文渊阁书目》、1430朝鲜取才及后出缺目原页记录。与《明书》中的紫微真數、紫微千金賦、紫微數三名相合，仅是目录接受与待查依赖关系。该条排列是否取自《文渊阁书目》或其他目录须逐条比勘，不能增独立早期票，不能证明宋代十四主星或四化。先检索全库，后作同本/同源关系判定。

NEXT：全库查询下列请求中的书号、作者异体及题名，读取实际命中。重点转独立早期紫微实际术式，书目仅作定位，不替代原文；不重取已登记古籍。TW-OPEN-0059/0060与五P0、全部60未决保留。无新正式来源、Matrix、图谱或算法变动；第一阶段不终验。

## 2026-12-02｜全库查重回执、相邻原影与目录次序控制

基线 d8e7fa48d1c27c272eb17c531c21f1c38047f712 / tree ac56cc11e8cdef39f1f9b4bfc92b57869649a2c7，精确[连续性run46867506301](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46867506301) job143412657491实际成功。313文件1621条、15词4命中文件、无截断；实际读取根和3分片正文并核对blob。根命中接口说明书及子平说明文字；14D命中上海文明书局、15AF为说明书等非本题、六卷紫微分片命中目录说明，均不等于本《明书》对象。字面查重不能排除同本别名。

```json
{
  "query_id": "15FF-R11-mingshu-j77-ziwei-catalogue-retrospective-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "3d7225de2cd249680d40eaa4fe111f87969b9c7c",
  "registry_manifest_blob_sha": "3e07a66528d36597d02dfeb974427a0555fc6633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 313,
  "records": 1621,
  "matching_files": 4,
  "per_term_matching_files": {
    "582400": 0,
    "858813": 0,
    "NLC511-023031404024699-32918": 0,
    "023031404024699": 0,
    "SSID-12905631": 0,
    "傅維鱗": 0,
    "傅维鳞": 0,
    "明書卷七十七": 0,
    "明書": 2,
    "明书": 3,
    "紫微照勝經": 0,
    "紫微照胜经": 0,
    "紫微真數": 0,
    "紫微千金賦": 0,
    "紫微掌": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "明書",
        "明书"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14D-REPUBLICAN-SHENFENG-TONGKAO-SOURCE-SHARD-R1.json",
      "blob_sha": "007e059e5199106545d0693595c63c81a5cfc869",
      "terms": [
        "明書"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15AF-HK-TAIWAN-XINGXIANG-PERIODICAL-CROSSCHECK-SOURCE-SHARD-R1.json",
      "blob_sha": "159989a07ad5fa75811ea35a1e98c82071558dba",
      "terms": [
        "明书"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SIX-JUAN-ZIWEI-CATALOGUE-SOURCE-SHARD-R1.json",
      "blob_sha": "5aa64ce11da472f4fbf876ce77e5c72f5174696c",
      "terms": [
        "明书"
      ]
    }
  ],
  "truncated": false
}
```

**新增目验及前向勘误。** 本轮重新实际打开[第六册PDF](https://upload.wikimedia.org/wikipedia/commons/4/4d/NLC511-023031404024699-32918_%E6%98%8E%E6%9B%B8_%E5%85%AD.pdf)零基183、184截图均成功：纸面1570、1571。1570最左列上方可辨紫微照膽經（此前OCR作照勝，前条所称照勝原图应修订；本轮显示分辨率局部读法，原图字节哈希未得），末端紫微堂续1571右端星數；随后天地一覽、七曜禽經、紫微數。此前p185仅抽取的访问障碍本轮已克服；只为当前显示分辨率局部目验，不称全文native/哈希级复核。另复读[《大明一統賦補》NA11707卷三](https://www.shidianguji.com/zh/book/NA11707/chapter/1mkyewyn6lxra) l84–85（照瞻为电子受读，书号首页访问失败，物件未绑定）；[《文淵閣書目》CADAL01026865卷十五](https://www.shidianguji.com/zh/book/CADAL01026865/chapter/1labk5wd9woc2) l8。美国国会图书馆既有2001530411入口本轮失败，不重复请求。

**对照表：仅用于书目次序。** A/B两列连续12题名，C列只投影相应12题，中间其他题名不计；序号不是原书条号。疑似同题候选归一仅为比较，不确认作品同一。现代OCR《明书》是數、大地一覽、七曜經等误读以本轮目验星數、天地一覽、七曜禽經前向纠正。

| 标号 | 明书局部原影 | 一统赋补NA11707受读 | 文渊阁卷十五受读投影位置 |
|---:|---|---|---:|
|1|紫微照膽經|紫微照瞻經|1（照膽）|
|2|洞玄經|洞玄經|2（洞元）|
|3|變化賦|變化賦|5|
|4|紫微真數|紫微真數|7|
|5|紫微千金賦|紫微千金賦|6|
|6|銅板經|銅板經|3|
|7|消息賦|消息賦|4|
|8|黃金尺賦|黃金尺賦|9|
|9|紫微堂星數|紫微堂星數|8（紫堂）|
|10|天地一覽|天地一覽|10|
|11|七曜禽經|七曜禽經|11|
|12|紫微數|紫微數|12|

A/B在限定候选题名映射下次序12/12、相邻对11/11；A/C投影的最长公共子序列8/12、相邻对4/11。C投影数组[1,2,6,7,3,5,4,9,8,10,11,12]，A/B均[1,2,3,4,5,6,7,8,9,10,11,12]。不能将投影相邻当作实际原文紧邻，不能用该小样本计算历史概率。更大的同序区还延及子平诸题及阴阳、六壬等书目，尚未作全表计数。由此A/B目录的共享重排、直接或中介承袭为待证假说，非三份独立明初目录。时间方向仍须结合清初编纂、弘治著录和具体翻刻叶，绝不据此确认源本传承或术式。保留13ZY既有《一统赋补》AMNL0086路线，新NA11707身份待全库及物件核对。

NEXT：补照膽/照瞻、洞元/洞玄与NA11707查重；优先限定有新证据的《明书》局部页及该书目依赖，不将《一统赋补》重复入库。转独立早期紫微实际术式和可读原叶。保持state1.1622.0、1621来源/312片、60 OPEN五P0、222/222、819/581、core CLOSED，无新增权威记录及传承边，未终验。

## 2026-12-02｜第二轮查重及照胆经4757藏书迁移追索

基线 bf069c7852d8d571a4f57052579823cd1a1f25bd / tree e8f025559153197b585cc012fa015bb18bc3cc65，精确连续性run46867980006 success，job143414303810。实际读取请求和manifest固定回执，313文件1621记录、18词6命中文件、无截断。重点命中13ZY与14I实际读取且blob一致；其余4文件与上一轮回执路径及blob完全相同，复用上一轮已核内容，不重新计算独立票。

```json
{
  "query_id": "15FF-R11-mingshu-yitongfu-catalogue-sequence-control-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "ee89c62413d199a5137020afbddd36f7a1bb8cee",
  "registry_manifest_blob_sha": "3e07a66528d36597d02dfeb974427a0555fc6633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 313,
  "records": 1621,
  "matching_files": 6,
  "per_term_matching_files": {
    "32918": 0,
    "2001530411": 1,
    "NA11707": 1,
    "1mkyewyn6lxra": 0,
    "7459883360972177434": 0,
    "AMNL0086": 1,
    "1ma06cafwhr83": 1,
    "CADAL01026865": 1,
    "1labk5wd9woc2": 1,
    "紫微照膽經": 1,
    "紫微照瞻經": 0,
    "紫微照胆经": 0,
    "紫微堂星數": 0,
    "紫堂星數": 0,
    "紫微真数": 0,
    "紫微千金赋": 0,
    "明書": 2,
    "明书": 3
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "明書",
        "明书"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13ZY-WENYUANGE-JOSEON-SOURCE-SHARD-R1.json",
      "blob_sha": "ad14397e7c28fc3983e006ea5029d7f9acbbda35",
      "terms": [
        "NA11707",
        "AMNL0086",
        "1ma06cafwhr83",
        "2001530411",
        "CADAL01026865",
        "1labk5wd9woc2"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14D-REPUBLICAN-SHENFENG-TONGKAO-SOURCE-SHARD-R1.json",
      "blob_sha": "007e059e5199106545d0693595c63c81a5cfc869",
      "terms": [
        "明書"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14I-XUDAOZANG-ZIWEI-SOURCE-SHARD-R1.json",
      "blob_sha": "f8c877975061c4c1519a2e13426931a842e65daf",
      "terms": [
        "紫微照膽經"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15AF-HK-TAIWAN-XINGXIANG-PERIODICAL-CROSSCHECK-SOURCE-SHARD-R1.json",
      "blob_sha": "159989a07ad5fa75811ea35a1e98c82071558dba",
      "terms": [
        "明书"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SIX-JUAN-ZIWEI-CATALOGUE-SOURCE-SHARD-R1.json",
      "blob_sha": "5aa64ce11da472f4fbf876ce77e5c72f5174696c",
      "terms": [
        "明书"
      ]
    }
  ],
  "truncated": false
}
```

复用 EXT-TIANWEN-13ZY-MODAN-FUBU-V3（parallel_transcription已含NA11707另一章节入口），EXT-TIANWEN-13ZY-LOC-FUBU-2001530411、EXT-TIANWEN-13ZY-WENYUANGE-SHIDIAN-LIE。新增局部章节定位不自动成为独立底本。复用 EXT-TIANWEN-14I-NLK-CNTS-47978965-ZHAODAN-P59 及[14I原叶回执](./TIANWEN-14I-XUDAOZANG-ZIWEI-FOLIO-EVIDENCE-R1.json)：1938–1939藏书目录p59载《紫微照膽經》一卷、无撰者、钞本、4757。非新发现；原目已核，抄本本身尚未取得。续道藏卷一p27的照胆经四言十八飞星直指序及p28–32起紫微、天杖等既有局部原叶，不能证明即4757原书。14I及13ZZ的读画斋原页、菉竹堂p43–44均复用。TW-OPEN-0012保持OPEN。

**真正新增追索：** [猪倉貴幸〈中央研究院傅斯年圖書館藏明鈔本「條例全文」残本三種について〉PDF第12页检索段](https://ritsumei.repo.nii.ac.jp/record/14575/files/eah_43_inomata.pdf#page=12) 报告1945-10-05桥川时雄与教育部沈兼士移交北京人文科学研究所藏书，1946-08-01沈向兼任北大校长及史语所所长傅斯年移管。实际打开PDF及截图均失败，本轮仅索引所显示段落，不称读全文、脚注或移交原件。傅斯年图书馆[珍本古籍馆方介绍](https://lib.ihp.sinica.edu.tw/3-1.php) l6–17 实际打开，明确1946年教育部拨交北平东方文化事业总委员会善本1300余种；这只支持机构级接收，不能将研究所全部藏书与拨交善本等同，尤其不能确认4757是否在内。可查[馆方珍藏检索](https://lib.ihp.sinica.edu.tw/2-2.php) l7–16，包含善本、线装古籍及史语所档案入口；实际WorldCat题名查询URL返回不可访问，站点限定搜索没有目标实物记录，不能据此判失佚、在台或在京。后续需逐件移交清册、现号、印记或馆员回复绑定4757与现藏。未发送询问、未申请付费或受限复制。

另搜得1995年中州古籍《飞星紫微斗数》公开检索目录列“紫微照胆经”，本轮仅索引，尚未核正文、底本或正式馆目，不作古代独立原本；先与既有14E及15J飞星传播研究去重，避免现代重排伪作早期原书。新请求按移交文献、馆目与现代题名对象号查重。优先实物定位，停止重复旧目录下载，保留全部未决。正式state1.1622.0、1621来源/312片、222/222、819/581、60 OPEN五P0、core CLOSED；本次仅候选研究，不改六权威对象、不增图谱边、不终验。
