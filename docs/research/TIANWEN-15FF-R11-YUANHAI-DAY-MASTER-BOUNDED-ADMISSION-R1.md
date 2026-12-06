# 天問15FF-R11｜五卷、六卷《淵海子平》日主與取格七項限域准入準備（2026-12-06）

基線 20b1c3b3a5e95307461cee8cc39bc12b23a16dfc / tree d31e331006d18e08fc2413705bc236e91705bea3。精確continuity run47648596777/job146079222929 success；實讀SHARDED bootstrap PASS（315316d483884b2911c516aadf4c9e6bfcc2082c，4563502 bytes）、registry1721/339 PASS。19/20 Actions success，主CI仍運行。state1.1649.0，62 OPEN五P0，222/222，819/581，core CLOSED。只讀預檢候選，尚未正式入庫。

## 1. 七項證據範圍

詳細前兩輪核讀及原影限制見[專題](./TIANWEN-15FF-R11-YUANHAI-1634-PREFACE-DAY-MASTER-SIX-GRIDS-R1.md) §1–5。本輪復用已完成核讀，不冒稱重新取得原影。
- 國圖19171／411999032112／149610館目（固定Commons oldid703878232）：1634余氏善成堂五卷本，一組分冊，前兩幅可讀序引渲染影像p3–4。未保存原始影像hash，故本條只給館目級，不給physical_glyph_authority。
- 1634系合併引 l6–8：生日主分作六事，唐錦池合併二書與增訂敘述。序引歸屬／傳承自述非宋代原證。
- 同系卷1 l552–577、654–686：日干五組生克、年命及四柱其他參照；與既登NTL原影只作限域對讀。
- 同系卷3 l175–180：寶法兩篇六格、十/十八與西山/西川異文。六事、五組、六格不混同。
- SDZJ0626卷1 l65–83：胎元與兩小運候選，起法與實際論命是否取用分層。
- SDZJ0626卷2 l83–107：詳觧定真論的日主法與年主批評、年柱其他參照、胎元小運納音句讀未裁。
- SDZJ0626卷4 l65–73：實法／寶法平行、神趣八法另一論述次序。保留實/寶、山/川、十/十八與底本關係，無傳承方向裁決。

同書不同篇章受讀範圍新增不等於獨立古本或古代事實票數增量。上述六受讀一館目，均非原字終裁、宋元原始術式定年、論命效驗或產品缺陷。

## 2. 查重回執與復用

同一checkpoint TW-CHECKPOINT-15FF-R11-POJUN-JOSEON-TONGSHU-ADMISSION-20261206、manifest 170073fcc151d90e0879c13b1cff0d864d193945、340文件1721記錄，PASS不截斷。
- 1634五卷本query：HEAD 4c7d5849a013d75837e1105cf18beed47b8046c3/run47648023473/job146077384891，request daf076f577c5ec7229a418732d45b4674a3bb753。唯一root詳解定真論命中 EXT-NTL-9900014379-YHZP-TEN-GOD-TABLE，保留p61/印44既有原影，不重計；149610、411999032112及三個精確章ID零命中。
- 六卷本query：HEAD 20b1c3b3a5e95307461cee8cc39bc12b23a16dfc/run47648596777/job146079222929，request04dceaacfc33b0f06cec5ce4629559ffba13d0c5。三匹配文件：root同上；14T shard dd4bee57d7f5ef54f881d4e718aca6c30863bfaf；15FF-R11-SHUDI-YAOXIANG shard 85874cd75faf292af3c413b81e4fdca75eaa0b95。實讀命中記錄：復用 EXT-TIANWEN-14T-NCL-YUANHAI-06593、EXT-TIANWEN-14T-NLC-YUANHAI-CBM2206、EXT-TIANWEN-15FF-R11-YAOXIANG-NGJ2642-7590514328623038473、EXT-TIANWEN-15FF-R11-YUANHAI-NPM-PINGTU020000。2642、06593、平圖020000–020003與同版抽樣既證不另加館目或古本票。SDZJ0626與三精確章ID零命中，但與2642/06593同本未證，僅新增篇章作用域。
準備器只實際重放現行第二次查重，前一次回執留作歷史證據。東京大學BB1246745X及韓國AKS條目本次不納，避免外围擴張。

## 3. NEXT

預計1728來源340片，62 OPEN五P0、222/222、819/581、core CLOSED，TRANSMISSION_IMPACT=NONE。先精確sharded preflight與獨立核對正式發布，之後轉獨立宋元日干術式及早期紫微安星；五卷本論日為主／寶法原葉、六卷本底本、句讀與異文均留待原刻校核。不得把不同論命方法轉寫為排盤演算法，或提前終驗。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: seven scoped Yuanhai five- and six-juan records (six received passages, one holding catalogue); 1728 sources/340 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Distinguish six affairs, five relation pairs, six grids and auxiliary calculation versus use; reuse known NTL/06593/CBM2206/Pingtu witnesses. No independent ancient copy increment, glyph adjudication, direct lineage, natal algorithm or prediction change.
