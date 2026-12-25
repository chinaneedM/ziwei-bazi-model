# 15FF-R11：南陽堂《全書》十八正曜計數與紫微天府星群幾何

2026-12-06，候選檢查點，非正式新增來源。精確HEAD b8a28afbecfebc5d5e78fd4c0e45c9fe99e26a44、tree f24cc2e05e5f2765a2cf140330bcd944ba42a592；連續性run47631457754已success，先前全量280項中242 success、17 in_progress、21 queued、零已知失敗，未宣稱全CI通過。state1.1646.0、1709來源/336分片、222/222、819/581、62 OPEN五P0、core CLOSED。復用13ZZ、15AM、15AT及14I已有原頁和比較，不重計。

## 1. 版本定位與受讀範圍

實讀[識典SDZJ0170目錄](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1l8c31cc86psj) l6–14、37–73、108–116：南陽堂較梓、七卷、安星在卷三。實讀[卷三](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l23–34、46–63、192–232、260–282、313–332。另有頁面7356346222820753458搜索定位，非新增獨立版本。平台署北宋陳摶，僅電子標籤，不證北宋成書或作者。此入口題名及卷次與13ZZ子060-0001、IIIF 4468520舊影像記錄相容，但尚未綁定同一物理物件、精確印次及每頁字形；本輪沒有新原圖。15AM既有金木等五局150格研究及15AT身命差異不重做；此次專注星群計數和「遇」與「同」的語義區分。

## 2. 十八正曜不等同於十八飛星

卷三l23–25有紫微六星逆序、天府八星順序；l27–34另以時支起昌曲、月起輔弼；l46–54以年干起禄存、再起羊陀。l192–230從紫微至輔弼分類，自稱十八正曜，且魁鉞天馬不入正曜。工具逐名計數：兩主星群6+8=14；文昌、文曲、左輔、右弼四星，合18；若連同列於l198的禄存一起計入，字面列舉19個不同星名。此為**受讀文本的分類口徑疑點**，不是已裁定禄存應刪、排印失誤或第十九主星。保留三種層次：14個兩群定位星、18個含昌曲輔弼的可能口徑、19個按所列星名計數。不得將其「十八」直接等同於14I道藏十八飛星。後續需核原葉標點、字形、前後文及全集異本；不把現代名詞逆投古書。

## 3. 紫微與天府系同宮、對宮幾何

固定地支子=0；由l25逆行口訣得到紫微群偏移0,-1,-3,-4,-5,-8；天府群0,1,2,3,4,5,6,10。l282寅申同宮、丑紫卯府與鏡射候選F=(4-Z) mod12相容，不能單憑三點宣稱已核原圖12格。精確基線主星實作 `src/fortune_training/ziwei_chart/main_stars.py` blob704471632b4d91a0c7a54a9c9e313d220ae5cfd7，現行偏移與此次受讀相容。工具枚舉12紫微錨點，以F候選和天府八星偏移求其同宮及對宮（不是生辰全盤）：

| 紫微 | 天府系同宮 | 天府系對宮 |
|---|---|---|
| 子 | 無 | 貪狼 |
| 丑 | 破軍 | 天相 |
| 寅 | 天府 | 七殺 |
| 卯 | 貪狼 | 無 |
| 辰 | 天相 | 破軍 |
| 巳 | 七殺 | 天府 |
| 午 | 無 | 貪狼 |
| 未 | 破軍 | 天相 |
| 申 | 天府 | 七殺 |
| 酉 | 貪狼 | 無 |
| 戌 | 天相 | 破軍 |
| 亥 | 七殺 | 天府 |

卷三l321–329明列卯酉貪狼、寅申天府、巳亥七殺、辰戌天相、丑未破軍，五對地支共10個同宮關係與上述候選一致。l332另有「紫微辰戌遇破軍」，與同篇「辰戌宮…與天相同」並存。[維基全書全覽](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) l1627–1639同樣保留兩處，另l804復見遇字句。不能先驗把「遇」等同「同宮」：本次復算紫微在辰或戌，天相同宮、破軍在對宮。這提供**對宮相遇的相容解釋候選**，不是古作者意圖終裁；保留歌賦用詞、章節層次及可能異本問題，不改原文，也不將後出兩受讀當獨立古本。源內結構相容不代表預測效力。尚未取得《全集》同一段原葉，不以現代整理本推定全集同文。

## 4. 續接

20詞全庫查重 `15ff-r11-nanyang-orthodox-star-count-20261206` 已綁定當前checkpoint及manifest。含廣泛星名「禄存/祿存」可能導致truncated，回執若截斷不得作完整查重判定，應按物件/篇章固定標識收窄重查。未得實際回執前不新增來源。下一步優先查明SDZJ0170館藏/頁圖及《全集》獨立早期物件，不重複擴大現代同源轉錄。五P0及全部62未決保留；無源數、圖譜、算法、原字權威或風險結案變動，transmission_impact=NONE，第一階段未終驗。

## 5. 全庫查重回執、既有來源復用及十八條目辨析（2026-12-06）

精確HEAD 1d64f50e4cc4f6efcf10713be704a263d45ae564，連續性run47632048616/job146026605108 success，63項風險測試及25項R2測試已執行；當時20項Actions中19 success、主CI仍in_progress。全庫回執：

```json
{
  "query_id": "15ff-r11-nanyang-orthodox-star-count-20261206",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XUDAOZANG-KANRIPO-ADMISSION-20261206",
  "request_blob_sha": "71310cd166448cda58263ae800afd14dddb0a3d9",
  "registry_manifest_blob_sha": "885af75bc4ccc5cd60f3bed9528156800f4ddd54",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 337,
  "records": 1709,
  "matching_files": 3,
  "per_term_matching_files": {
    "4468520": 2,
    "SDZJ0170": 1,
    "1jvzooy7dkbhh": 1,
    "1l8c31cc86psj": 0,
    "7356346222820753458": 0,
    "一十八星": 0,
    "十八正曜": 0,
    "十八星俱": 0,
    "南北斗正曜": 0,
    "南北斗正矅": 0,
    "紫微至輔弼": 0,
    "紫微至辅弼": 0,
    "禄存": 0,
    "祿存": 1,
    "紫微辰戌遇破軍": 0,
    "紫微辰戌遇破军": 0,
    "安南北斗諸星訣": 0,
    "安南北斗星訣": 0,
    "子060-0001": 1,
    "新鋟希夷陳先生": 1
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "SDZJ0170",
        "1jvzooy7dkbhh",
        "子060-0001",
        "4468520",
        "新鋟希夷陳先生"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13ZZ-WENYUANGE-NANYANGTANG-SOURCE-SHARD-R1.json",
      "blob_sha": "ce01df5c3bc6d71b630ae9e85c6ac572e8d4eb82",
      "terms": [
        "4468520"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15BR-SEONTAEKGIYO-1867-NLK-SOURCE-SHARD-R1.json",
      "blob_sha": "a09d9be32f439dcb930bc96e79491982040e2065",
      "terms": [
        "祿存"
      ]
    }
  ],
  "truncated": false
}
```

三命中逐項消歧：根登記ea2ab50479450c39ce3fc7a00ea91cd713bf4a60中EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS已明確指向SDZJ0170同卷三1jvzooy7dkbhh，原作用域為四化訣；本節使用同一已登記電子來源的其他段落，復用原source_id，不新增來源。EXT-NAJ-ZWDSQS-MING-1078787及13ZZ分片ce01df5c3bc6d71b630ae9e85c6ac572e8d4eb82已有子060-0001及4468520等館藏、IIIF及影像控制；不重新計數。15BR分片a09d9be32f439dcb930bc96e79491982040e2065的EXT-TIANWEN-15BR-WIKISOURCE-SEONTAEKGIYO-YUNYEON為《選擇紀要》九星同名，非本書或安星函數的重複，亦不建立傳承邊。

本輪重新開啟[識典卷三](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l192–232逐行核對：l194–228共18個分類段（現代電子段落），依次紫微、天機、禄存、太陽、天同、廉貞、武曲、天府、太陰、貪狼、巨門、天相、天梁、七殺、破軍、文昌、文曲、輔弼二星。末段明言輔弼二星。工具實計18段、展開19個不同星名。l230總結一十八星及魁鉞天馬不入正曜。故追加候選解釋：十八可能按列舉條目（輔弼合項）而非展開星數計；但原文明稱星而非條目，現代分段不等於古版原始分類，**不能確定作者有意採此口徑**。十四主星群、四輔星與禄存的分類仍待原葉和獨立異本，未證禄存應排除、未證原文錯誤。l321–332再次核對辰戌天相同宮與遇破軍語句，先前對宮候選保持，不改解盤或算法。現代[白話命理版本說明](https://baihuamingli.com/ziwei/sources/)也指出展開19星，故不宣稱本工程首次提出該計數疑點；只作已有問題的獨立重算。

《全集》原葉路徑：實讀[sndmp書目說明](https://sndmp.com/library/quanji)，l8、14、23標明105張影像、東洋文庫Ⅶ-3-157、未轉錄全文；原館[viewer UCI](https://kostma.korea.ac.kr/viewer/viewerDes?uci=RIKS%2BCRMA%2BKSM-WZ.0000.0000-20140423.TOYO_1646)實際開啟失敗。已在根登記EXT-TOYO-BUNKO-ZWDSQJ-VII-3-157與EXT-KOSTMA-TOYO1646-ZIWEI-QUANJI-MANUSCRIPT核對相同物件。105張屬第三方閱讀器說明，不等於105原葉；原先館目100葉、鈔本/寫本保留。未得新目標原葉，不與金陵益軒唐謙梓或連元閣印本合併，不登同一物件新入口。既有EXT-XINYITANG-JIELAN-LIANYUANGE-QUANJI-COLLATION及EXT-GOOGLE-BOOKS-JIELAN-LIANYUANGE-QUANJI-INDEX只證清連元閣本校勘/補配使用，不能代替全集原葉。

**收束**：本輪為既有來源增量考據與查重回執存檔，0新增正式來源、0新增獨立古本、0新傳承邊、0算法變動。全部62 OPEN五P0保留，1709來源336分片、222/222、819/581、core CLOSED。下一工作單元優先獨立《全集》印本或《捷覽》目標葉及宋元日干實際術式；不重複無效原館viewer或累加同源轉錄。第一階段不終驗。

## 6. 《捷覽》受讀互證：斜對、普通對宮與完整星群實例（2026-12-06）

本輪精確基線 HEAD 35cb61eeb033dd62a2afb2cdf581d39e36e9d4cf、tree 48695e284f09523379b7343f06a2f795582d418a。連續性 run 47632593887 success；當次20項 Actions 19 success、clean-training-system 47632593926 in_progress，未作全CI通過聲明。恢復視圖五個非台賬綁定與精確tree相符；storage manifest 7a87036a720398a80c4fb4acebe5ce7ab62ef5c1、全部20分片逐片實讀、Git blob與SHA-256及長度核對，按manifest無損重建4516645字節，邏輯Git SHA 401316cfc71d32611cc91d5fcc0724e8e7cdcbcc、SHA-256 688bb195a4d5ed26a5b0f138d434a9f3057cc9e867b1ad02ff69f60e251d13d6；62 issues、901 history、1077 checkpoints。全部P0 0001/0002/0005/0006/0007保持原狀。

### 受讀與物件範圍

實讀[拾星集《捷覽》卷一](https://tool.shixingji.club/library/ziweidoushujielan) l107–181、241–315，以及卷二 l1028–1037；現代編校電子文本，非1581原葉。根registry已有 EXT-ZIWEI-JIELAN-SHIXINGJI-RECEIVED-RINGS（舊入口 shixingji.club/public/ziweidoushujielan）、EXT-ZIWEI-JIELAN-1581（Tianji）及 EXT-SHANGHAI-LIB-JIELAN-1581（子4051、萬曆九年刻本館目）；復用其身分與證據邊界，不因新URL計入獨立古本。現代頁的導讀有五卷敘述而弁言及既有館目稱四卷，不能用網站章節代替原書卷數，暫不採用導讀斷代/傳承說法。未取得印本目標原葉；同一現代編校鏈、連元閣校語、文誠堂校語均非獨立古本投票。新入口是否已列分片須以精確全庫查重回執確認；本節暫為既有來源延伸候選。

### 機械互證

令子=0，地支順行取模12。卷一 l283–300 提供紫府位置口訣與具體示例。由其例子抽取五個有名錨點：寅→寅、申→申、丑→卯、卯→丑、子→辰；均與 F=(4−Z) mod12 相符。前段口訣稱對宮，緊接示例稱斜對；卷一 l168–174 則明列普通對沖為子午等六對，卷二 l1035 亦將正照解作對宮。故此處紫府斜對不可誤套通常對宮 F=(Z+6) mod12；以具體例子約束歧義，非擅改原字或裁決古作者語義。保持12錨點為受讀公式推演，五個是明示例而非12個原圖逐格。

兩個金四局日期例子：初三紫微丑、天府卯；初八紫微卯、天府丑。按現行補數式 Z=(2+q−1+(-1)^c*c) mod12，q=ceil(d/k)，c=q*k−d，k=4，兩例一致；不因兩例宣稱全150格原表校驗。卷一 l295–300 另直接列寅宮兩組完整逐星示例：紫微組寅、丑、亥、戌、酉、午；天府組寅、卯、辰、巳、午、未、申、子，順序同現行六星/八星組。工具按精確blob 704471632b4d91a0c7a54a9c9e313d220ae5cfd7 的實作常數復算，五個錨點、兩個生日例、十四個位置逐一相符。此為21項有限機械相容控制（部分同一結構重合），不是21個獨立證據。與前節南陽堂受讀相容；不證明兩本直接承襲，也不裁定十八正曜計數。

另保留此受讀所見普通對宮/斜對詞義及卷數表述差異作下一次原葉校勘的候選問題。本輪不擴展庙陷、命主、火鈴等其他規則。優先完成全庫查重、核對已登記《捷覽》具體章節，只有存在新的獨立材料才正式增登；原葉未得則保留待查並轉宋元獨立日干機制。不更新六權威輸入、不增來源、無新傳承邊，TRANSMISSION_IMPACT=NONE；1709來源/336分片、62 OPEN五P0、222/222、819/581、core CLOSED、廣度階段不終驗。

### 待取回精確全庫查重回執

query_id=15ff-r11-jielan-ziwei-tianfu-diagonal-20261206；checkpoint 綁定 TW-CHECKPOINT-15FF-R11-XUDAOZANG-KANRIPO-ADMISSION-20261206，manifest blob 885af75bc4ccc5cd60f3bed9528156800f4ddd54。等待該提交的成功 job 真實回執；未完成不作零命中或新來源准入。

## 7. 精確全庫回執及《捷覽》現代編校層防混淆（2026-12-06）

基線 HEAD 929c4dc39e2d20b6f3e59b36656f6e767b704c96、tree 44723be016a3dda9d2acfde796bc48c84df53fe3；20/20 Actions success（現場按head_sha核對），continuity run47633716105/job146031875137 success。實際日志SHARDED bootstrap PASS、邏輯ledger blob 401316cfc71d32611cc91d5fcc0724e8e7cdcbcc/4516645 bytes；63風險及25 R2測試執行，與本會話已完成的同綁定原字節重建相符。源數1709/336分片，五P0和62 OPEN不變。實際全庫回執如下：

```json
{
  "query_id": "15ff-r11-jielan-ziwei-tianfu-diagonal-20261206",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XUDAOZANG-KANRIPO-ADMISSION-20261206",
  "request_blob_sha": "fa91fbdfaba29feb59cde03790196457e5e71cef",
  "registry_manifest_blob_sha": "885af75bc4ccc5cd60f3bed9528156800f4ddd54",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 337,
  "records": 1709,
  "matching_files": 1,
  "per_term_matching_files": {
    "tool.shixingji.club/library/ziweidoushujielan": 0,
    "shixingji.club/public/ziweidoushujielan": 1,
    "ziwei-jielan": 1,
    "l611spx62774srpb": 1,
    "子4051": 1,
    "安紫微天府訣": 0,
    "安紫微天府诀": 0,
    "安紫府圖": 0,
    "安紫府图": 0,
    "斜對互安": 0,
    "斜对互安": 0,
    "局定生日逆布紫": 0,
    "子宮安紫": 0,
    "子宫安紫": 0,
    "布南北二斗諸星訣": 0,
    "布南北二斗诸星诀": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "shixingji.club/public/ziweidoushujielan",
        "ziwei-jielan",
        "l611spx62774srpb",
        "子4051"
      ]
    }
  ],
  "truncated": false
}
```

命中根登記的既有拾星集、Tianji及上圖子4051身份；新入口字面零命中不等於新來源。重新實讀兩入口，[舊入口](https://shixingji.club/public/ziweidoushujielan) l279–296 與[新入口](https://tool.shixingji.club/library/ziweidoushujielan) l283–300，同一安紫微天府、安紫府圖、布南北二斗諸星三段均具相同金四局初三/初八、斜對、寅申同宮及十四星位置例；可復用 EXT-ZIWEI-JIELAN-SHIXINGJI-RECEIVED-RINGS，保留21項相容結論，不稱逐字全文同一或兩個物理見證。

### 編校分層的額外實證

重新核讀舊入口 l41–76 的弁言和簽跋，以及[心一堂官方出版說明](https://publish.sunyata.hk/product/972.html) l64–87、89–96。官方商品ISBN9789888317127、2016，上冊影印與下冊點校明確不同；復用既有EXT-XINYITANG-JIELAN-LIANYUANGE-QUANJI-COLLATION、EXT-XINYITANG-ZWDSQS-WENCHENGTANG-COLLATION（原source id）及拾星集來源，不另計。編校者自述初稿綜合《捷覽》《全書》《全集》，並以現代電腦盤替代命盤；後續2015整理以文誠堂和連元閣本參校，稱保留原文並標明異文，2025再修訂。尾部缺頁據連元閣本補入，異體字規範化、標點為現代整理；現代排印內容不能一律視作萬曆九年原文。校記第九項特別列舉《太微賦并注解》《談星要論》《撮要六問斷》《百字千金訣》為原書未有、由另兩書補入的內容。四項在本次檢索只定位至校記聲明，未逐項確定實際補入段落、其具體底本或原刊全書缺失；不把校記擴大為原葉負證。這四項不能僅因見於名為《捷覽》的現代整理本便直接取得1581年見證等級。網站導讀稱五卷，而弁言、簽跋和既有上圖書目為四卷，仍依館目保留四卷物件身份，五卷數僅為電子分段/導讀，具體分卷及補配關係未裁。簽跋對陳希夷署名、羅序的疑議僅記為後出受讀意見，不反推具體作者或成立時代。

本輪形成可復核的編校證據防火牆：明刊實物/影印原頁、整理者聲明、點校正文、跨書補配和現代命盤須分級；具體早期機械規則以原葉為升級門檻，不憑出版者的先後斷言建立直接傳承。前節安星受讀相容仍有效，無新增原葉、無正式新來源或傳承邊，不動Matrix、圖譜、算法、台賬狀態與權威版本。查重候選已收束為既有來源增量核讀。NEXT 暫停同源網站擴展，回到宋元獨立日干實際術式及早期紫微獨立原頁；五P0與所有未決保留，廣度階段不終驗。TRANSMISSION_IMPACT=NONE。


## 2026-12-25 前向补证｜第82—83幅正曜子段的实际页影

本轮已实际取得并独立目验南阳堂本卷三公开JPEG替身第82、83幅，见[完整校读报告](TIANWEN-R1-NANYANG-ZHENGYAO-COUNT-FOLIO-IMAGE-COLLATION-20261225.md)及相邻evidence JSON。旧段所算18个描述项／按“辅弼二星”展开19对象，现在有了目标页影支持；这项算术和此前的解释候选不重计为新发现。

82左页在新的分类圈题下依次列紫微、天机、禄存、太阳、天同、廉贞；禄存与前后项同级，未见旁注或排除标记。83右页续武曲至文昌十项，83左页开头为文曲、辅弼二星；原页总括中的“一十八星”清楚，不能直接校改为十九。原文在此合写“辅弼二星”，没有逐列左右全称；故19是按二星展开的对象数，原文直接写出的总数仍为十八。

“魁钺天马”跨列接“亦是吉星但不入正曜”，明确排除的主语限于这三者。总括句收束“自紫微至辅弼”的正曜枚举，后面同一分类题仍续列其他星，不能称整篇仅18条。七杀的火金句读不增加另一星名对象。

合项计数、分类边界、数字／传文问题及编纂层次等解释仍未裁定，须独立异本和版本层次支持。图像来自公开镜像，馆方目标字节及像素同一性未核；保留既有来源physical_glyph_authority=false，沿13ZZ原source作局部补证，不增独立古本、机制或传承边。旧原页覆盖快照及受读结论全部保留。
