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

## 2026-12-02｜移交清册确切档号及藏书选择性迁运控制

基线 ca170067ca4a91f79e447a170ac96253747c846b / tree 53490cab017ce8624708c3a659ef20f750965b1c；[连续性run46868855376](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46868855376) job143417352426，精确HEAD成功20/21，主CI尚运行。实际读取5命中文件并逐一核对blob；313文件1621记录、15词无截断。

```json
{
  "query_id": "15FF-R11-zhaodan-4757-custody-transfer-control-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "b9ef1d77de23000e3e09d02014b0f78a872d0ab3",
  "registry_manifest_blob_sha": "3e07a66528d36597d02dfeb974427a0555fc6633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 313,
  "records": 1621,
  "matching_files": 5,
  "per_term_matching_files": {
    "4757": 2,
    "14575": 0,
    "11191278": 0,
    "eah_43_inomata": 0,
    "猪倉貴幸": 0,
    "猪仓贵幸": 0,
    "橋川時雄": 0,
    "沈兼士": 0,
    "東方文化事業總委員會": 0,
    "东方文化事业总委员会": 0,
    "lib.ihp.sinica.edu.tw/3-1.php": 0,
    "lib.ihp.sinica.edu.tw/2-2.php": 0,
    "N781585": 0,
    "飛星紫微斗數": 4,
    "飞星紫微斗数": 1
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "4757",
        "飛星紫微斗數",
        "飞星紫微斗数"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14E-FEIXING-ZIWEI-SOURCE-SHARD-R1.json",
      "blob_sha": "d30d9b042e3f111ffad02deb76565c6fbb18ab3f",
      "terms": [
        "飛星紫微斗數"
      ]
    },
    {
      "path": "docs/research/TIANWEN-14I-XUDAOZANG-ZIWEI-SOURCE-SHARD-R1.json",
      "blob_sha": "f8c877975061c4c1519a2e13426931a842e65daf",
      "terms": [
        "4757"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15DG-REPUBLICAN-ZIWEI-PRACTICE-WHITE-MONK-SOURCE-SHARD-R1.json",
      "blob_sha": "93006a36da0efa1f4725ba2d13989f84d9c718b6",
      "terms": [
        "飛星紫微斗數"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15EC-TAIWAN-HK-1970S-PRINT-SOURCE-SHARD-R1.json",
      "blob_sha": "41e5cad9d1cf0075f8a0b38b64fc238c35db6fe0",
      "terms": [
        "飛星紫微斗數"
      ]
    }
  ],
  "truncated": false
}
```

4757复用14I，民国《飛星紫微斗數原旨》及1972第三版复用14E，1999白鈍僧本复用15DG，1975合集复用15EC，明经阁、味经堂及公开预览复用根登记；根中4757另有散见数字误命中。移交论文及馆方旧入口字面零命中不等于语义独立。1995现代同名篇目仍未核底本正文，不以同名重排冒充独立古本。

**本轮取得一手档案定位。** [中央研究院史语所历史文物陈列馆藏品240](https://museum.sinica.edu.tw/collection/2/item/240/) l25–43，题名《教育部平津區特派員辦公處移交東方文化事業總會圖書傢具清冊》，典藏号《史語所檔案》雜8-2，民国35年8月1日（1946-08-01），馆方说明原移交/接收人为橋川時雄/沈兼士，现沈兼士/傅斯年，并列建筑、图书、家具、簿籍等清册。藏品入口由馆方目录链接误拼接后修正取得。图像链接dc1257392507.jpg实际点击重定向，修正为根相对路径仍访问失败；故仅确认一手馆目与档号，未见该档原影、附件逐书清单或4757。此项将前轮论文索引的移交档案定位落实到馆方，不自动将两份叙述计为两次独立档案。

**选择性迁运反例。** [史语所2009–2010年所庆展览说明](https://museum.sinica.edu.tw/exhibitions/10/) l40–46称1925年设立总会，藏约27000余种14万册；战后接收后张政烺选1万余册南京本部未藏书。与[傅图珍本介绍](https://lib.ihp.sinica.edu.tw/3-1.php)称1946年拨交善本1300余种及[FAQ](https://lib.ihp.sinica.edu.tw/7-7.php) l441–448称民国36年接收善本分开记录，不把1946移交、1947选书、1949迁台混作同一事件。

[谢文华〈傅斯年圖書館藏黃嘉善本《古今書刻》研究〉2019年12月《中正汉学研究》34，99–118](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/34_05.pdf#page=9)，本轮实际打开全文PDF20页并成功截图零基8（印页107）。该页引汤蔓媛2008书p14称史语所接收15420部168529册；本文称1947年底挑选1400余种约万余册至南京，1949年底迁台，1954入南港。脚注34明确另一史语所介绍数字为15000余种、选700余种，且作者2019检索带总委员会藏印书籍1929笔。数字口径不一致，分别保留来源/时间/计量单位，不裁总数，不计算4757迁台概率。本文针对《古今书刻》个案，以两馆藏印控制流传；不可推广到《紫微照胆经》。该论文印107原页为现代研究原页，并非1946档案原件或古籍目标原叶。未下载字节或核全文各页，不称全本校勘。

NEXT：以雜8-2及新论文精确标识发起全库查重；后续以4757移交附件、留存北京藏本登记、现馆藏号、藏印或馆方回复为目标。暂不重复失效链接，不将总会全部书视为台湾善本；不付费、不申请受限复制，本轮未发馆方询问。优先在限域准入后返回早期紫微实际术式。TW-OPEN-0012、0059/0060及五P0全部保持。state1.1622.0、1621/312、222/222、819/581、60 OPEN五P0、core CLOSED；无六权威对象、正式来源或谱系边变化。

## 2026-12-02｜移交档案查重及四条限域准入预检

精确基线 181e60428c362765059b26a25bf867f98b1dd773 / tree 5df00d8039be633f9c3058bc65cbe35f6fb45906；[连续性run46869672299](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46869672299) job143420193165实际成功，313文件1621条、15词、1命中文件、无截断。命中15BN分片blob e1e0acf12a22db3608dc7fefe8b47ed5f70edab4，15420实际为嵌图SHA256的一段字符，非移交藏书数量，sources无对应记录；判字面误命中。前两轮已核明书及目录转录、第三轮已核迁移来源。四候选不与既有13ZY/14I重计。

```json
{
  "query_id": "15FF-R11-zhaodan-transfer-archive-za8-2-control-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-WUXING-JINGJI-KOREAN-HOLDINGS-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "2f25167cccbf198782d8906185e2f60aac6e4b1b",
  "registry_manifest_blob_sha": "3e07a66528d36597d02dfeb974427a0555fc6633",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 313,
  "records": 1621,
  "matching_files": 1,
  "per_term_matching_files": {
    "15420": 1,
    "168529": 0,
    "museum.sinica.edu.tw/collection/2/item/240": 0,
    "dc1257392507": 0,
    "雜8-2": 0,
    "杂8-2": 0,
    "圖書傢具清冊": 0,
    "图书家具清册": 0,
    "museum.sinica.edu.tw/exhibitions/10": 0,
    "34_05.pdf": 0,
    "傅斯年圖書館藏黃嘉善本": 0,
    "謝文華": 0,
    "湯蔓媛": 0,
    "張政烺": 0,
    "lib.ihp.sinica.edu.tw/7-7.php": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15BN-JOSEON-EXAM-FOLIOS-SOURCE-SHARD-R1.json",
      "blob_sha": "e1e0acf12a22db3608dc7fefe8b47ed5f70edab4",
      "terms": [
        "15420"
      ]
    }
  ],
  "truncated": false
}
```

本轮实际重新打开《明书》第六册PDF并成功截图零基0、1、183、184；卷首题国学基本丛书、傅维鳞纂、商务印书馆发行，进一步明确后出载体；仍未见印年、清初原底本或文件hash。目标印页1570–1571题名支持此前照胆读法。重新打开雜8-2馆方目录l29–39、所庆展览l40–41、傅图珍本介绍l6–17及谢文华论文PDF零基8截图（印107）。傅图1300余种仅作同机构辅助说明，不额外计来源；选择性迁运说明与移交档案馆目分作不同范围，不等于独立的4757藏本证人。论文脚注34的不同数字不合并。候选四项仅后出目录受读、一手档案馆目及两项近现代迁移说明；见[TIANWEN-15FF-R11-MINGSHU-ZHAODAN-CUSTODY-SOURCE-SHARD-R1.json](./TIANWEN-15FF-R11-MINGSHU-ZHAODAN-CUSTODY-SOURCE-SHARD-R1.json)。不增加物理原字权威，不认定谱系边，不关闭TW-OPEN-0012或其他风险。预检后转独立早期紫微实际安星术式，避免书目外围无限扩张；不冒称正式准入。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Ming Shu and Zhaodan custody records (one later catalogue received edition, one transfer archive catalogue, one institutional relocation report and one modern research page); 1625 sources/313 shards, 60 OPEN five P0, Matrix222/222, graph819/581, core CLOSED; 4757 custody unbound, no new original glyph, independent early witness, direct lineage or final acceptance.
