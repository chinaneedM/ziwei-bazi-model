# 15FF-R11｜辅弼昌曲：天文星官、宗教名号与两组历法反射安星（2026-12-02）

基线 30799506731a902350ca642b4131fe82b6f665c1 / tree a1e05edeb910c34e2d7a7b039c6024e7735b96b5，[精确HEAD连续性46887609300](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46887609300) success，job143482791797；20 success / 1 in_progress。六权威实际tree绑定6/6，R2视图4997字符，state1.1624.0、1630来源/314片、222/222、819/581、60 OPEN五P0、core CLOSED。南斗查询回执保存于旧专题。实际复核15FF-R总检查点§13a/13b及此前辅弼公式段：左辅右弼同宫四月未、十月丑，云笈七签外辅/内辅和北斗九星已经讨论；本轮不将这些既有发现重复计数。新增的是文昌星官不同职司引文的明确对读和辅弼昌曲联合输入结构的完整枚举。

## 1. 星官及职司语义
- [四库系史记集解卷27](https://zh.wikisource.org/zh-hant/史記集解_(司馬遷,_四庫全書本)/卷027) 搜索回显天官书文昌六星、上将次将贵相司命司中司禄及辅星段；孟康注将辅星定位第六星旁。正文与注文归属必须分开，未获具体印本原叶。
- [识典四库开元占经卷67](https://www.shidianguji.com/zh/book/SK1586/chapter/1kg3n8mg4oqhb) 实读l30–35，文昌六星与北斗七星、辅一星分别列目。所引黄帝占将文昌四五六职司列司命/司中/司禄；同页陈卓引文列司中/司怪/大理。故即同一汇编内也有职司异名，不能把某组表当全部中国天文传统唯一版本。维基[卷67](https://zh.wikisource.org/zh-hant/唐開元占經_(四庫全書本)/卷067) 搜索回显石氏六星后夹注一本七星并引陆绩浑天图，另一路识典受读未呈该夹注；本次find未命中，保留为待核的索引线索，不声称已读原字或确认真实七星版本。另[晋书四库卷11](https://zh.wikisource.org/zh-hant/晉書_(四庫全書本)/卷011) 搜索回显文昌六星、辅星傅开阳、贵相理文绪等；不同著录与古代引书并非独立物件票。作品及注家时代不等于现存载体年代。文昌天文星官并非斗数单一文昌；文曲北斗第四名号沿用已核北斗本命表，不将两者归为同一古天文星官。
- [云笈七签卷24 HY1734](https://www.shidianguji.com/zh/book/HY1734/chapter/1knx0qy0s5n2h) 实读l20–28：内辅在北斗第三星不可见、外辅在第六星下，文昌神君主司命。另[四部丛刊受读北斗九星职位总主](https://www.shidianguji.com/zh/book/SBCK110/chapter/1j70x5a8n3wvw_367) 实读l39–41、56–60，第八辅主飞仙、第九弼主变化。分别记录内/外辅、七见二隐及辅/弼名号的上下文，不静默指定固定左/右方位，也不据宗教传说建立实际天体位置或出生盘。与前期相同文本的重复核读不新增独立证据；两个电子版的底本和目标原叶尚待核。

## 2. 两对星的共同反射结构与不同历法输入
[紫微斗数全书卷2受读](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二) 实读l162–173：文昌从戌起子时逆，文曲从辰起子时顺；左辅从辰起正月顺，右弼从戌起正月逆。歌诀右弼句末读“逆至正月”，但标题及散文明确生月与二月酉例；保留文字差异，本次用散文工作读法，不擅改古本。
设子=0，m为普通出生月序0..11，h为时支0..11，取mod12：
L=4+m（左辅），R=10−m（右弼），Q=4+h（文曲），C=10−h（文昌）。L+R≡Q+C≡2，均为同一个固定反射i→2−i，固定点丑、未。两对有序标签完全相同的位置条件m=h（L=Q且R=C）；交叉对应m+h≡6（L=C且R=Q）。两条件重合时2m≡6，仅m=h=3或9。JS实际全枚举12×12=144组，结果{"total":144,"direct":12,"cross":12,"either":22,"allFour":2,"uniquePalaceCount":{"1":2,"2":22,"3":40,"4":80},"leftRightSame":24,"changQuSame":24}；四曜同宫具体输入[{"month":4,"hour":3,"palace":7},{"month":10,"hour":9,"palace":1}]。这给出同构的两对安星函数、不同输入字段和明确的联合结构，而非仅重复前期左辅右弼单对反射。形式组数不代表人口概率；不含闰月或历史日界、时制，不是实际出生年月日，不涉预测验证。
共同公式并不证明昌曲由辅弼派生或反之，也不证明固定反射轴的历史来源。天文辅星、宗教辅弼、月序安辅弼与时序安昌曲分开；四曜共宫是计算结果而非真实星体共位置。不把此结构改写运行时规则、加入预测权重或提前裁决古本。

NEXT：优先明确可定年的古刻昌曲辅弼起法、文昌六/七星夹注原页，继续寻找输入变换的中间见证。当前无新古籍原叶，所有候选未正式准入；全库查重请求待精确CI回执。六权威对象不变，全部60 OPEN五P0保留，TW-OPEN-0059 OPEN，transmission_impact=NONE，不终验。


## 2026-12-02｜明刊七卷本替代入口、昌曲辅弼异字及原页访问边界

基线 b9b7a9627969f802ea9de4c623bf027a6f02cd4b / tree 39a7a15326f15a7d0556c89536243e805db2a495；[精确HEAD连续性46888650445](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46888650445) success，job143486439055，20 success / 1 in_progress；六权威tree实核6/6，state1.1624.0、1630来源/314分片、222/222、819/581、60 OPEN五P0、core CLOSED。已核完整旧查询回执：
```json
{
  "query_id": "15FF-R11-fubi-changqu-semantic-reflection-control-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XINGSHI-YINYUAN-EDITION-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "d0946c25b0cc576c13fe9c1b99636743c4985ebd",
  "registry_manifest_blob_sha": "dff93cea9fb735e8369c8d2b32ca9cc028b51ce0",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 315,
  "records": 1630,
  "matching_files": 0,
  "per_term_matching_files": {
    "1kg3n8mg4oqhb": 0,
    "1lo8sj5i1t6or": 0,
    "1knx0qy0s5n2h": 0,
    "1j70x5a8n3wvw_367": 0,
    "文昌六星": 0,
    "文昌宮": 0,
    "文昌宫": 0,
    "北斗九星職位總主": 0,
    "北斗九星职位总主": 0,
    "陸績渾天圖": 0,
    "陆绩浑天图": 0,
    "文昌星神君": 0
  },
  "hits": [],
  "truncated": false
}
```
零字面命中并非语义无重复。复核13ZZ已目验南阳堂子060-0001上册1–5及73–75，14G捷览影印10–17，15AN联合目录与实体馆藏区别，15FF-R11星曜五行异文专题。原来的页图证据不扩大；不重新计算144组。

### A. 新替代入口与同一物件辨别

- [南阳堂七卷PDF镜像检索入口](https://vr-d.com/pdf-file/%E7%B4%AB%E5%BE%AE%E6%97%97%E6%95%B0%2F%E7%B4%AB%E5%BE%AE%E6%97%97%E6%95%B0%E5%85%A8%E4%B9%A6_%E4%B8%83%E5%8D%B7_%E6%98%8E%E4%BB%A3%E5%8D%97%E9%98%B3%E5%A0%82%E5%88%8A%E6%9C%AC.pdf#page=148) 带片段入口实际返回6384行提取，l0–5封签描述汉15856、全二及南阳堂题署，l5250–5253卷三开头，l5341–5371昌曲、辅弼目标文字描述。与13ZZ同一物件特征相容，未取得PDF字节，页序、重复扫描及加工关系待核。检索片段page=148只作索引锚点，不当古叶号；零基75及147截图均失败，去片段PDF直开失败。**本轮未取得或目验该目标图页**，提取中的戊/戌、成/戌、文曲子时安戊等明显冲突不升为古刻异文。
- [常先易七卷本说明](https://changxianyi.com/guji/ziwei/) l151–165实际明列子060-0001、2026-11-12采集、266幅JPEG，跨卷同页重复引用。所谓271影印阅读页与266幅来源图不是271张独立扫描。 [卷三阅读器](https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-03/) l23–71列第73幅起卷三及第76、77幅导航，l28另列84–89安星图集中区。该页返回导航和图名，未返回可目验像素。日本国立公文书馆[1078787](https://www.digital.archives.go.jp/file/1078787) 搜索回显明刊子060-0001，直开及IIIF4468520均失败；既有sndmp 0076.jpg直开失败。新路径皆按同一物件候选保留，不为每个入口加来源票。
- [辰枢南阳堂七卷转录3206](https://www.chenshupaipan.com/books/1/3206.html) l4–7实际有昌曲、辅弼同段，明确子时昌戌曲辰、丑时昌酉曲巳，正月辅辰弼戌、二月辅巳弼酉；与既有现代三卷本受读的四项起宫方向一致。该站l24–26说明自身整理标点及可能讹误，未给具体叶号、原图或SHA，不视为独立原件。原文戍/戌、乙巳/乙己等不由白话校定。其辅弼歌句末为生月，与前节三卷受读“逆至正月”不同；这一比较为电子受读异字，不声称已核明刻原字。

### B. 可确定与未确定

现有新增定位表明七卷影像系统将目标章归卷三，三卷电子系统归卷二；其明确文字实例支持上一节的工作公式，但证据层仍为现代受读及图像索引。缺少目标原页、固定页图hash及两种数字载体页序对应，故不升级原字，不认定刻印日期、直传关系或改变排盘。1581捷览关键页仍未取到，不再访问相同试阅失败入口。下一轮优先可读的早期安星图、其他明清实体传本，若原图路径继续受阻，则暂收束单点转入宋元四柱及其他高缺口，避免反复消耗。新候选全库请求仅用于消歧，未领取前不称通过；六权威文件不变，全部60 OPEN五P0保持，TW-OPEN-0059 OPEN，transmission_impact=NONE，不终验。


## 2026-12-02｜南阳堂替代载体完整查重回执

基线 ace424912312c87bc64754b804cd136745e836c7，精确连续性46889307877 job143488761369 success。根库实际核EXT-ZIWEI-QUANSHU-NANYANGTANG-SCAN（vr-d既登记同URL）、EXT-NAJ-ZWDSQS-MING-1078787（馆目）；13ZZ分片ce01df5c3bc6d71b630ae9e85c6ac572e8d4eb82实际核EXT-TIANWEN-13ZZ-NAJ-NANYANGTANG-IIIF-CANVASES。复用不重复计数，新阅读器/转录仍是同物件候选入口，未取76–77原页，暂停反复访问。

```json
{
  "query_id": "15FF-R11-nanyang-fubi-changqu-alternate-carrier-20261202",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XINGSHI-YINYUAN-EDITION-BOUNDED-ADMISSION-20261202",
  "request_blob_sha": "b5e09749d028ec6d2c942d5d930dbaf458b637e1",
  "registry_manifest_blob_sha": "dff93cea9fb735e8369c8d2b32ca9cc028b51ce0",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 315,
  "records": 1630,
  "matching_files": 2,
  "per_term_matching_files": {
    "1078787": 1,
    "4468520": 2,
    "nanyang-ming-seven-volumes-20261112": 0,
    "changxianyi.com/guji/ziwei": 0,
    "chenshupaipan.com/books/1/3206.html": 0,
    "vr-d.com/pdf-file": 1,
    "紫微斗數全書_七卷_明代南阳堂刊本": 0,
    "子060-0001": 1,
    "sndmp.com/classics/facsimile/quanshu/book-1/0076.jpg": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "vr-d.com/pdf-file",
        "4468520",
        "子060-0001",
        "1078787"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13ZZ-WENYUANGE-NANYANGTANG-SOURCE-SHARD-R1.json",
      "blob_sha": "ce01df5c3bc6d71b630ae9e85c6ac572e8d4eb82",
      "terms": [
        "4468520"
      ]
    }
  ],
  "truncated": false
}
```

## 2026-12-26｜第76幅后续取得回执（原访问记录保留）

本报告旧“未取76—77原页”是当时访问结果，保留不改。本轮通过常先易卷三实际发出的图像链接取得第76幅1600×1430 JPEG，并限定核读禄存题注、段界及己／巳疑字；详见[TIANWEN-R1-NANYANG-KUIYUE-LUCUN-JI-SI-FOLIO-COLLATION-20261226.md](TIANWEN-R1-NANYANG-KUIYUE-LUCUN-JI-SI-FOLIO-COLLATION-20261226.md)。77幅只作导航下载，未纳入本包正文校读。此次没有重算辅弼昌曲反射或图盘规则，也没有取得馆方原生目标字节、裁定电子文本错误层级或增加独立古本。
