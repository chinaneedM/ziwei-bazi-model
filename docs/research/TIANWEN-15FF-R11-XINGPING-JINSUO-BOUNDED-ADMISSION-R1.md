# 15FF-R11｜星平總會、金鎖流珠引及五行大義有限准入預檢（2026-12-08）

基線 `f3e9a48eeea45f552ccccc5b2c6b99c7ced79e25` / tree `f3fb08ab9220afd1409b20b6880c21eac99fc4f1`；[continuity 48042344159/job147394618618](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48042344159/job/147394618618) success。20項19 success、主CI仍in_progress；SHARDED PASS，ledger 820c0553cd6a046dabbf689712cd70753aa34225／4777543 bytes，R2 view6803 bytes，state1.1662.0，1752/349、222/222、819/581、63 OPEN五P0，core CLOSED。同會話綁定沿用，非本地獨立重組21片。保留上輪未決原葉，不以本次元件量為終驗。

## 1. 全庫查重及消歧
前次25詞、limit30超合同，continuity48041930693失敗，修正提交 f3e9a48e 刪除由06jh007392覆蓋的冗長ID詞，limit20，實際24詞 PASS。下列為精確HEAD實際回執之必要字段，非新檢索假設：
```json
{"query_id":"15ff-r11-xingping-jinsuo-wuxing-witnesses-20261208","checkpoint_id":"TW-CHECKPOINT-15FF-R11-TAOKAI-YEAR-DAY-ADMISSION-20261208","request_blob_sha":"21755a8959ff93c65c5bd5621fe924b4ed930413","registry_manifest_blob_sha":"ff8bcfc57ddd9782cd11ccb1254fa8badc0d9441","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":350,"records":1752,"matching_files":2,"per_term_matching_files":{"22922":0,"589772":0,"53263996":0,"HY1442":0,"990077551100203941":0,"tracy30002881":1,"1kobozbi23jms":0,"天干逐月取格":0,"金鎖流珠引":0,"金锁流珠引":0,"KR5d0035":0,"DZ1015":0,"1k1w39e7egmix":0,"54de0de72d8900f6ae410a1f8bdb30ac":0,"施秦生":0,"10.1017/S0041977X00026094":0,"道門通教必用集":0,"道门通教必用集":0,"DZ1226":0,"1jld55zp2twka":0,"06jh007392":0,"412000004977":0,"A02851":0,"000007567067":1},"hits":[{"path":"docs/research/TIANWEN-14R-XINGPING-MING-QING-SOURCE-SHARD-R1.json","blob_sha":"1155fdcf9a5f404e57a69b3b9a847058ee36b7b0","terms":["tracy30002881"]},{"path":"docs/research/TIANWEN-15CU-WUXING-DAYI-YOUNIAN-SOURCE-SHARD-R1.json","blob_sha":"06ad0517fc9be40c786cd36ace7d4c14e1add404","terms":["000007567067"]}],"truncated":false}
```
實讀兩命中文件：14R EXT-TIANWEN-14R-NCL-HARVARD-XINGPING-ZONGHUI-1611 為同館目tracy30002881；15CU EXT-TIANWEN-15CU-NDL-1804-TOKU2-1452為同NDL書目000007567067，兩條均復用不重登。新受讀章、固定電子轉錄、引用段、文章摘要及不同數字物件定位按作用域區分；零字面非語義絕對唯一。7條候選僅四受讀三目錄/現代摘要，未增加獨立古代實物票。

## 2. 星平總會增量：格名、同月藏干與跨柱條件
前批[八字史綱](../TIANWEN-BAZI-HISTORICAL-OUTLINE-R1.md)九組14關係為定向選樣；本次實讀HY1442 l5–10、l32、40–46及58–64，另檢七個未直接覆蓋條目。使用現代藏干表和日干十神映射，古財、官、印按五行類型比較，並不把喜忌條件當現有月支。
| 日干/月支 | 文字工作讀數 | 月支所藏十神（今法） | 缺項 |
|---|---|---|---|
|甲辰|雜氣財官|偏財、劫財、正印|官|
|甲未|雜氣財官|正財、傷官、劫財|官|
|甲戌|雜氣印綬|偏財、正官、傷官|印|
|甲子|正印喜官|正印|官（喜見條件）|
|乙辰|雜氣財官|正財、比肩、偏印|官|
|乙未|雜氣財官|偏財、食神、比肩|官|
|乙酉|煞印喜相生|七殺|印（喜相生）|
JS逐條實算7/7至少一項不在該月現代藏干中。不可由前14/14推全表只需藏干；五處雜氣/印的原字與選格作用域未決，二處喜條件不構成藏干矛盾。甲亥建祿異文、壬日段缺失仍未裁。另偏官篇明分有制/無制、身旺/弱等判別；七殺與偏官的五行十神關係和格局成敗、稱謂條件不同。不得將兩名機械合併後抹去條文，也不把古人吉凶或性別角色斷語當實證。哈佛同套目標原影未得，未獲宋元獨立確年材料。

## 3. 金鎖卷一：五行四階段與七斗分組
Kanripo HFL固定commit 94b94a03f05168747c6dcf0395594d665a0e90a3，卷一[KR5d0035_001.txt](https://github.com/kanripo/KR5d0035/blob/94b94a03f05168747c6dcf0395594d665a0e90a3/KR5d0035_001.txt) blob c61cadb0f00e97cbb16d34c264679c05bdfff8c6；001b及002a（l23–38）長生、死、墓、王相，土與水同。以子0、階段長生0旺4死7墓8，固定原記長生宮，實算：
|五行|長生|旺|死|墓|
|---|---|---|---|---|
|金|巳|酉|子|丑|
|木|亥|卯|午|未|
|水|申|子|卯|辰|
|火|寅|午|酉|戌|
|土（同水）|申|子|卯|辰|
順向20/20，逆向5/20（僅起宮）；原文土水同算，20位置含土四項推同，不冒稱20個獨立觀察；五行長生起點與HPA-ZIWEI-019五局一致，但此為五命/五姓與禹步儀法語境，不是出生月日時定局、陰陽性別順逆或十二星盤。與HPA-BAZI-008十干陰陽長生不同，不能直接覆寫。卷一004a–006a（l71–126）陽明、陰精、真人、玄冥、丹元、北極、末組七斗按生年分組，卷十同序別名；卷一第六巳未、卷十已未疑字，有同書內部12支分組控制，不改卷十原字。男先左女先右是配衣程序，不是紫微長生逆排。卷十HFL/ZTDZ同底667字對照已記[紫微史綱](../TIANWEN-ZIWEI-HISTORICAL-OUTLINE-R1.md)，不增加獨立投票。

## 4. 更早實物的定位及限制
[Commons對照目錄](https://commons.wikimedia.org/wiki/User:PacmanD/北京白雲觀正統道藏) l3069–3078明卷十思九、22A-061、29幅、舊第2710冊；[NLC備份清單](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NLC/數字古籍/04)對應8447、411999005947。兩條是同一館藏的不同數字替身候選，直接文件頁、原PDF及500px預覽均未取得，容器DNS失敗；不聲稱目驗1445原刻、書格拆冊同頁或其具體印次。另[CText 84691](https://ctext.org/library.pl?if=gb&remap=gb&res=84691)搜索摘要631–637冊，正文入口受阻；與涵芬樓631–636目錄差別留待實物，不當作不同作品。
《佚存叢書》[日本國立公文書館1087650](https://www.digital.archives.go.jp/file/1087650)子267-0002、紅葉山文庫、寬政十一／文化七、木活字60冊；[1082522](https://www.digital.archives.go.jp/file/1082522)370-0026冊5五行大義4，僅搜尋著錄，實開失敗。[CiNii BC18916917](https://ci.nii.ac.jp/ncid/BC18916917)京大佚存本館目3帙30冊、寬政十一序、芸香書屋印，[BD09056236](https://ge.nii.ac.jp/ncid/BD09056236)1897盛氏據日本佚存本重雕、1899叢書跋分層；僅館目引文，不新增古代獨立票，不同物件不強合。國圖A02851卷四PDF本輪仍失敗，1939、1959影印讀數照前。新的1445冊號、NAJ及CiNii標識未列入本次全庫查重，待後續另批，不准入本分片。

## 5. 准入預檢與門禁
候選分片 `docs/research/TIANWEN-15FF-R11-XINGPING-JINSUO-SOURCE-SHARD-R1.json` 共7條：四個受讀、三個書目/摘要，全部physical_glyph_authority=false。僅調用既有有界sharded preflight，不新增執行器或寫權；成功也只是PASS_PREPARED_NOT_PUBLISHED，正式計數不預增。仍需實際預檢回執、非破壞性原子發布、遠端及精確HEAD驗收。無新增古物、譜系邊、風險關閉、算法或預測驗證。
NEXT：領取預檢，正式准入限域7條；更早原葉受阻時轉其他宋元日干財官及早期斗數物件，不反覆同一入口。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: seven scoped Xingping, Jinsuo and Wuxing Dayi records (four received, three metadata/abstract), 1759 sources/350 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. No ancient glyph authority, independent ancient copy, exact composition date, direct transmission, empirical validation or algorithm change. Resume early Ziwei and Song-Yuan operational evidence.
