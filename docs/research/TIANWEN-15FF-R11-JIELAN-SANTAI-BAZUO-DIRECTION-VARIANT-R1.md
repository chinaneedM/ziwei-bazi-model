# 天問15FF-R11｜《捷覽》八座午／戌例與順逆方向控制（2026-12-06）

基線 5a50b8aaa6b9ce1160f16070f3e4741664fd602c / tree 545b25d549517603c34a267df294621fc9a3eb6f；精確 continuity 47636938279/job146042205609 success，19/20 Actions success，主CI未完成。復用此前本會話已核的不變權威身份，62 OPEN五P0、1709來源336分片、Matrix222/222、圖819/581、core CLOSED。上一通會專題全庫回執已收束。此次檢索未取得新的獨立早期原刻；只對已有《捷覽》及《全書》受讀中的具體矛盾進行可復核控制，不據現代整理層裁明刻。

## 1. 實際受讀與原刻邊界

拾星集[新入口](https://tool.shixingji.club/library/ziweidoushujielan) l386–394、[舊入口](https://shixingji.club/public/ziweidoushujielan) l382–390、[Tianji第33章](https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/33)均見八座逆數訣及右弼寅、初五落午的例子，均帶整理者疑誤、改讀戌的校記；三路屬同一現代編校家族候選，不作三獨立古本。識典[《新鋟希夷陳先生紫微斗數全書》卷三 SDZJ0170](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) l27–34、84–86 明示左右起月及三台順、八座逆的規則；未見同一寅宮初五的具名例，不稱兩古本原字完全相同。兩電子載體沒有新目驗原圖，保留《捷覽》底本午／戌及校記實際來源的未決；不把整理者疑誤當成已核萬曆九年原葉。網頁標籤宋代不作編成年代證明。

## 2. 精確源碼及手算

讀取 `src/fortune_training/ziwei_chart/derived_auxiliary.py` blob 68d234d89e051c01055aa2238a6b1ce8993b4305 l40–63。現行三台為左輔+d−1、八座為右弼−(d−1)，合法日1–30。以子0…亥11、順行支序、包含起點為初一；右弼寅=2，初五偏移4，逆行寅丑子亥戌，結果10即戌；順行寅卯辰巳午，結果6即午。左輔子初五順行得辰，與受讀的另一例相符。這兩錨點在普通九月的左右公式亦可同時出現（左4+8=0，右10−8=2），只作構造性復算，不聲稱真實命例。現行逆行規則與口訣及校記相符，未發現需要重開的確定性缺陷。

## 3. 全域有限機械比較

設普通月偏移 m=0…11、生日偏移 d=0…29，三台=(4+m+d) mod12，八座逆=(10−m−d) mod12；假設把錯例外推為通用順行，八座候選=(10−m+d) mod12。實際JS遍歷360個月日標籤組（不是曆法可達性證明）：逆順僅60/360一致，另300/360不同。一致當且僅當2d≡0 mod12，日序為 1、7、13、19、25；三台與逆八座之和mod12=2，360/360保持反射，順行候選只有60/360保持。此為錯例若泛化成另一方向的敏感性比較，並非古書確實存在全局順行流派或歷史人口分布。已有[玄藪對照](TIANWEN-15FF-R11-XUANSOU-AUXILIARY-PAIR-AND-OUTER-RING-CONTROL-R1.md)確認360/360複合公式同形；本輪只補午／戌矛盾與反向負控，不重計該結果為獨立史料。

## 4. 邊界和NEXT

沿用既有受讀來源，提交13詞完整查重請求，待實際回執、語義同本核對；不新增正式來源，不改圖譜、風險、算法或六權威。不將例子內部矛盾直接升級為歷史原刻錯誤；未取得明刻圖頁、整理者具體校勘底本及玄藪原頁。NEXT優先早期獨立紫微術式或宋元日干原始證據，不因同一現代文本大量可算而長期滯留。1709/336、62 OPEN五P0、222/222、819/581、core CLOSED；TRANSMISSION_IMPACT=NONE，不終驗。

## 2026-12-06｜精確全庫查重收束

基線 6a5bc1e10f369e1ad9b63e761d0153a817113c75 / tree 7a5cae1bcf1bc565b3d5224b0569b430e8e6f1f1；continuity run47637289844/job146043306508 success，實際SHARDED bootstrap PASS，邏輯ledger 401316cfc71d32611cc91d5fcc0724e8e7cdcbcc / 4516645 bytes，63+25測試。19/20 Actions success，主CI未完成。精確回執：

```json
{
  "query_id": "15ff-r11-jielan-santai-bazuo-direction-20261206",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-XUDAOZANG-KANRIPO-ADMISSION-20261206",
  "request_blob_sha": "fd26979ea24283775854898f4f4b68046a8ab009",
  "registry_manifest_blob_sha": "885af75bc4ccc5cd60f3bed9528156800f4ddd54",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 337,
  "records": 1709,
  "matching_files": 1,
  "per_term_matching_files": {
    "安三台八座星诀": 0,
    "安三台八座星訣": 0,
    "安三台八座二星訣": 0,
    "安三臺八座": 0,
    "逆数至午宫": 0,
    "逆數至午宮": 0,
    "逆数至戌宫": 0,
    "逆數至戌宮": 0,
    "八座右弼逆初一": 0,
    "ziwei-jielan/33": 0,
    "1jvzooy7dkbhh": 1,
    "SANTAI": 0,
    "BAZUO": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "1jvzooy7dkbhh"
      ]
    }
  ],
  "truncated": false
}
```

唯一命中根表 EXT-SHIDIAN-ZWDSQS-FOUR-TRANSFORMATIONS（SDZJ0170同章，實際核對登記正文），復用既有來源，不增獨立見證。其他字面零命中不能證明新古本。暫收束午戌例，轉朝鮮獨立載體及現代研究論證索引；未取得原葉，不裁明刻原字。
