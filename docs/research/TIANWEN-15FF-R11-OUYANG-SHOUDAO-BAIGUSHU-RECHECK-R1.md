# 15FF-R11｜歐陽守道《贈朱月窓序》白顧書與干支四時數量：候選核查

2026-12-07。基線 9ce144c3bc62ee422e73c84ca39f2046d9929d26，tree c465bb5baf4bfb91825e0f456dfc5340ef951667。非正式來源准入，六權威文件不變。

## 可復核受讀
- [巽齋文集四庫本卷9](https://zh.wikisource.org/zh-hant/巽齋文集_(四庫全書本)/卷09) l120–121：朱月窓用白顧書談命，作者未知；十干十二支配合年月日時，文本記1036800、130期/126年、每時初中末三倍。生旺、祿馬、官福財貴不必一律吉，空亡戰克刑害鬼刼不必一律凶。未明示日干為唯一參照。
- [CText 卷9](https://ctext.org/wiki.pl?chapter=4481922&if=en) 檢索索引第11段出現同一數量及術語；直接打開失敗，僅作定位，不作另一已核正文或獨立實物。
- [廖咸惠，今泉牧子譯，2011，都市文化研究13，81–104](https://www.i-repository.net/contents/osakacu/kiyo/111E0000014-13-8.pdf) DOI 10.24544/ocu.20171213-094。實見PDF第18頁（印頁97）引用此序前半，確認宋代士人與術者知識交流之現代研究入口；未引出後半的1036800數量，不能用其核定該數字。此文為現代學術分析，不是獨立古本，也不證命例真實結果或預測效力。
- [臺灣學術期刊開放取用平台中文論文記錄](https://toaj.stpi.niar.org.tw/index/journal/volume/article/4b1141f997a7bf910197dfcc9e8f0e48) 與[作者任職機構著作清單](https://his.site.nthu.edu.tw/p/406-1397-283237,r11128.php?Lang=zh-tw) 供現代論文及譯本關係核對，不能當作額外古代證人。

## 條件算術與邊界
1036800 = 2 × 518400；按文本三分每時得到3110400。這只是文字數值的條件算術，不是實際曆法周期、子平全算法、性別因子的確證。130期與126年不可逕改；130/126、白顧書原字及實物作者身份須核對原葉及上下文。序文與文天祥所校書之關係屬作者陳述，不自動建立師承圖邊。未確認此線索是否已有登錄，保留候選狀態，未新增來源、圖譜關係、算法缺陷或未決台帳計數；若查重顯示既有未決則掛回原事項；若為新獨立重大缺口，正式准入時補台帳。

## NEXT
本提交同時更新只讀 registry query request，固定至陸九淵已准入的 manifest 516f81489e05a1b65cdddc1a6712bdd3b84e67f4 與 checkpoint TW-CHECKPOINT-15FF-R11-LUJIUYUAN-NATAL-RECEPTION-ADMISSION-20261207。取得精確HEAD的全根及344片查重回執、檢查既有命數/白顧書來源，才判定補證或跳過。P0五項原樣保留，排盤核心 CLOSED，transmission_impact=NONE。

## 2026-12-07｜全庫查重回執及舊事項回掛（forward-only）

前序候選的 query limit=24 超過 R2 1..20 合同，導致 run 47807290290 失敗。僅修正 limit=20，保留19詞，修正提交 d0ceac1e0b98980b16a205a54a40265d71a5184d，精確 [continuity run 47807492442](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47807492442/job/146589090234) success；19項Actions success，clean-training-system仍運行，不稱全門禁終驗。CI實際重放63 OPEN五P0、222/222、1743/344、819/581，台帳4659918 bytes/21片 byte_equal/object_equal=true，先前失敗不得覆寫。

```json
{
  "query_id": "15ff-r11-ouyang-shoudao-baigushu-recheck-20261207",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-LUJIUYUAN-NATAL-RECEPTION-ADMISSION-20261207",
  "request_blob_sha": "b82b70fb1498311441076f36a36c5befc09ef66f",
  "registry_manifest_blob_sha": "516f81489e05a1b65cdddc1a6712bdd3b84e67f4",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 345,
  "records": 1743,
  "matching_files": 2,
  "per_term_matching_files": {
    "1036800": 1,
    "4481922": 0,
    "白顧書": 0,
    "白顾书": 0,
    "白鴿書": 0,
    "白鸽书": 0,
    "朱月窓": 1,
    "朱月窗": 0,
    "朱月𥦗": 0,
    "歐陽守道": 1,
    "欧阳守道": 0,
    "巽齋文集": 1,
    "巽斋文集": 0,
    "一百三萬六千八百": 0,
    "一百三万六千八百": 0,
    "廖咸惠": 1,
    "10.24544/ocu.20171213-094": 0,
    "111E0000014-13-8": 0,
    "4b1141f997a7bf910197dfcc9e8f0e48": 0
  },
  "hits": [
    {
      "path": "docs/research/TIANWEN-15CO-SONG-ZHU-DOUNAN-OUYANG-SHOUDAO-SOURCE-SHARD-R1.json",
      "blob_sha": "cfbe1147def38b2bd340d59611c34902b4a6f8c9",
      "terms": [
        "朱月窓",
        "歐陽守道",
        "巽齋文集",
        "1036800"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15CP-SONG-CHAO-BUZHI-WUXING-NAYIN-GUANGUI-SOURCE-SHARD-R1.json",
      "blob_sha": "be7a26a30774f6860b1c00fc09cec176e9a75904",
      "terms": [
        "廖咸惠"
      ]
    }
  ],
  "truncated": false
}
```

命中15CO shard（2026-11-24）已正式登錄 EXT-TIANWEN-15CO-OUYANG-XUNZHAI-V9 和 EXT-TIANWEN-15CO-WENSHAN-YU-QIANREN。舊研究 [15CO](TIANWEN-15CO-SONG-ZHU-DOUNAN-OUYANG-SHOUDAO-NATAL-COMBINATIONS-R1.md) 已記1036800、130期/126年、初中末三分及白顧書；文天祥信件明載朱元炳字斗南號月窗、吉水文昌鄉，勿重建另一人物。15CP中廖咸惠命中為2018另一論文，不能據作者同名判斷2011譯文已收錄。Wikisource正站、鏡像及CText同文不作獨立古本增量；保持15CO未決（原葉、數字、時辰細分、白顧書與太乙統紀身份）。本次核心文本零新增，不以重复收錄當作成果。

## 新的原頁路徑（尚未准入）

1. [Commons CADAL06041370 巽齊文集卷五~卷九](https://commons.wikimedia.org/wiki/File:CADAL06041370_巽齊文集·卷五~卷九.djvu) l106–128, 162, 189–205：159頁，957×1359，6565446 bytes，頁面宣告SHA1 801224f30428499c17111ecbe9de196d1b47300c，2019-12-27上載，公開下載入口。只讀文件元資料，未實取校驗整檔、目標葉或底本；保留齊/齋文件名差異。此為最直接的新候選原頁入口，非宋代實物。
2. [數位典藏聯合目錄1207592](https://catalog.digitalarchives.tw/item/00/12/6d/28.html) l41–62：故宮故庫027641-027647、排架4744、乾隆寫文淵閣四庫全書本七冊；原始資料連結實際轉故宮首頁，未到特定影像。不得推定CADAL影印與該七冊同一實物。
3. [CiNii BA48210312](https://ci.nii.ac.jp/ncid/BA48210312) l118–150：1971台灣商務印書館四庫全書珍本二集1202–1208、九館著錄，非獨立宋本。另一 [BA34421987](https://ci.nii.ac.jp/ncid/BA34421987) l112–128作者朴致和，韓國文集，明確排除同名異書。
4. [南京圖書館轉存清單](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/Nanjing_Library/4) l829–830：NJlib-0805231-0001及0002，清廬陵志局刻本。具體第一文件頁未成功打開；只作候選目錄，不證可取得文件、目標卷分配或獨立祖本。

NEXT：已完成舊源查重，下一次優先按CADAL06041370原文件直接定位卷九目標頁，若無法核實，保留原頁候選並轉獨立早期紫微/宋元日干術式。第二次完整查重需用新載體標識（CADAL06041370、06041370、801224f30428499c17111ecbe9de196d1b47300c、故庫027641、027641-027647、1207592、BA48210312、NJlib-0805231、廬陵志局、巽齊文集）；未執行，不主張零命中或新源已准入。六權威輸入與正式計數均不變。

## 2026-12-07｜原葉訪問邊界、15CO前序修正與同作者刻漏記候選

基線 5c8d80c4f5a5e298c33878f47566fbbcb90ca435，tree ad2a3f729920c8d88887f41794f12ec1ce865330；精確 continuity run 47807874899 success，19 success、clean-training-system 尚運行。前序15CO報告第五節早已載06041370與NJlib-0805231-0002，因此上一輪「新原頁路徑」應嚴格更正為既有路徑的元資料補核，不是新發現兩個載體。保留前記錄，不覆寫。

- [Commons 06041370](https://commons.wikimedia.org/wiki/File:CADAL06041370_巽齊文集·卷五~卷九.djvu) 本次直接覆核l100–128、162、189–205，159頁、6565446 bytes及宣告SHA1一致，原始文件URL為 https://upload.wikimedia.org/wikipedia/commons/4/45/CADAL06041370_%E5%B7%BD%E9%BD%8A%E6%96%87%E9%9B%86%C2%B7%E5%8D%B7%E4%BA%94~%E5%8D%B7%E4%B9%9D.djvu 。web直接文件不可訪問；臨時環境requests DNS解析失敗，未保存任何原檔、未取得原頁、未驗證檔案雜湊。不是館方下架或全文不存在的證據。南京備份清單l829–830再確認兩分件與清廬陵志局刻本標籤。
- [國學大師書目236734h](https://www.guoxuedashi.com/shumu/236734h.html) 與 [gj-775889iw](https://www.guoxuedashi.com/shumu/gj-775889iw.html) 僅搜索索引顯示清咸豐十一年（1861）廬陵書局刻本；直接頁不可訪問。不能把書局／志局、六冊／兩數字分件自動綁為同一實物。保留為候選。

### 同作者、不同篇章的時制參照
《巽齋文集》卷十五慈化院道果刻漏記，[Wikisource卷15索引](https://wk.100ke.info/zh-hant/巽齋文集_(四庫全書本)/卷15)、[全覽索引](https://zh.wikisource.org/wiki/巽齋文集_(四庫全書本)/全覽)、[CText 8574099索引第14段](https://ctext.org/wiki.pl?chapter=8574099&if=gb) 均顯示僧人所述子亥十二時、百刻、十二各八而不足百、再分為初。此次Wikisource及CText直接段落訪問失敗，全文檢索提取一致只作受讀索引候選；[識典SK2654](https://www.shidianguji.com/zh/book/SK2654/chapter/1llwtm30hsysp) 直接頁未顯示目標字串，搜索索引只見開頭。未核古本原葉，不把多入口計獨立實物。

算術控制：12×8=96，距百刻4刻；若均分百刻至十二時，平均每時8又1/3刻。這是條件算術，不是刻制的具體分配、每時起訖或初刻精度裁決。卷15的「初初」受讀與卷9命式的初中末三分不是同一規則，不能由96/100推導三分刻界，更不能推出早晚子時、真太陽時或性別因子。這是同一作者所錄不同話語層的比較，而非新獨立宋代命術證人。相關歷史計時坐標仍受TW-OPEN-0007管控，P0不升降不關閉。

NEXT：本輪提交新的全庫literal query，包含已有影像定位與卷15目標標識。待精確HEAD回執，判定此刻漏篇是否已有收錄；未取得目標原葉前不再反覆探同一下載URL，將主線轉早期紫微及宋元日干術式。六權威輸入、正式計數及排盤核心不變，transmission_impact=NONE。

## 2026-12-07｜第二轮全库查询回执与专题收束

精确HEAD 8ec996f5e298d01502ac58425fffb39d589820bc，continuity [47808551537](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47808551537/job/146592698277) success，实际345文件1743记录、19词零命中：
```json
{
  "query_id": "15ff-r11-ouyang-clepsydra-and-copy-locators-20261207",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-LUJIUYUAN-NATAL-RECEPTION-ADMISSION-20261207",
  "request_blob_sha": "42d9fb5c0121e55f0ec0ef0a489c697767d94608",
  "registry_manifest_blob_sha": "516f81489e05a1b65cdddc1a6712bdd3b84e67f4",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 345,
  "records": 1743,
  "matching_files": 0,
  "per_term_matching_files": {
    "1207592": 0,
    "8574099": 0,
    "CADAL06041370": 0,
    "06041370": 0,
    "801224f30428499c17111ecbe9de196d1b47300c": 0,
    "故庫027641": 0,
    "027641-027647": 0,
    "BA48210312": 0,
    "NJlib-0805231": 0,
    "廬陵志局": 0,
    "巽齊文集": 0,
    "236734h": 0,
    "gj-775889iw": 0,
    "1llwtm30hsysp": 0,
    "慈化院": 0,
    "僧道果": 0,
    "自子至亥": 0,
    "又分之為初初": 0,
    "又分之爲初初": 0
  },
  "hits": [],
  "truncated": false
}
```
零命中仅限注册表字面，不推翻15CO报告第五节已有两个影像定位的事实。卷15刻漏篇本次重新搜索命中完整受读索引 [Wikisource镜像卷15](https://wk.100ke.info/zh-hant/巽齋文集_(四庫全書本)/卷15)，直接打开仍失败，故不升级为已读正文。索引显示僧人关于人为分时与水漏的论述，八刻不足百再分初；不得与卷9初中末直接等同。未取得新原叶，暂不准入目录及刻漏候选，不反复探同一失败入口。回到独立紫微术式，本轮转15AM既有P1图表原字的局部影像复核。全部权威计数不变。
