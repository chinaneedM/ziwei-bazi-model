# 15FF-R11｜陳著、于石星命術業及宿直受讀（候選，2026-12-15）

基線 c009522137f766990bd020e015e826302e22e819 / tree d9904c281e37c5b9e3dd3f703a58fc88e1a45576；精確HEAD Actions三頁252/252 success，無相關開放PR。continuity run49502156977/job152395070729實際log SHARDED bootstrap PASS，邏輯blob cc6710d0bf7e9d89ad8aa6a1bb70eadb8f9ee831、5690859 bytes；registry 2020/402 PASS。五非ledger binding與tree吻合，storage manifest ee03e6c529358793772aed769c928eee245ddf7f；五P0 0001/0002/0005/0006/0007保留，69 OPEN、222/222、819/581、core CLOSED。未在Chat逐片重組、未完成所有恢復實現代碼審讀，不宣稱完整新會話驗收。完整NEXT長2826，原樣保留。

## 前置語義查重及範圍
實查基線遞歸tree（未截斷）；檔名查 BENTANG/CHENZHU/CHENZHE/ZHANGSHIZHAI/YUSHI/ZIYAN/SONGPO/YAOXING/HANYU/SUSHI/MOLUO/CAPRICORN/MOJIE 等，該組無命中；根registry、state及兩史綱/coverage atlas查陳著/陈著、本堂集/本堂文集、張時齋/张时斋、548408、于石、紫巖詩選/紫岩诗选、贈星命松坡/赠星命松坡、姚星士、1jpibdotbkdgb、8803212。史綱與atlas僅「陈著」命中15EB日本1990年責任敘述，與宋人陳著不同。讀既有[方回趙文專題](TIANWEN-15FF-R11-FANGHUI-ZHAOWEN-ASTRAL-PRACTITIONER-SOCIAL-CONTEXT-R1.md)，其夏仁玉、尹壽翁與科舉轉術業已登錄，不重計；本候選僅不同文獻及不同受述者，不據社會史再證日干或安星法。全registry各分片查重、歷史語義消歧尚未結算，不聲稱新增或送正式准入。

## A 陳著《本堂集》卷26
[四庫系受讀](https://zh.wikisource.org/zh-hant/本堂集_(四庫全書本)/卷26)，[CTP548408第20段](https://ctext.org/wiki.pl?chapter=548408&if=gb&remap=gb) 定位〈張時齋書生也坐窮以星學資身贈其逺行〉。題名明言書生以星學資身，正文敘因困轉業。四庫系俛/蒙/不、[全宋詩轉載](https://www.qiwentop.com/shi-zang/shi-ji/quan-song-shi/22/) 挽/分/一，難料/料外亦異；後三者可影響語意，不以電子投票裁字。CTP對應四庫OCR，不另計獨立古本；全宋詩網頁底本仍待核。陳著生平、作品層與現存四庫卷序分立；未定詩作年、張氏書目及所用星術。不是日干主體或紫微星曜安置證據。

## B 于石《紫巖詩選》卷2〈贈星命松坡〉
[四庫系受讀L123–124](https://zh.wikisource.org/zh/紫巖詩選_(四庫全書本)/卷2)、[文淵閣四庫1189冊670頁文字層](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_1189冊.djvu/670)、[識典SK2700](https://www.shidianguji.com/zh/book/SK2700/chapter/1jpibdotbkdgb)、[CTP8803212](https://ctext.org/wiki.pl?chapter=8803212&if=en)。受讀以韓愈、蘇軾之斗牛箕、磨蝎及作者自述相聯；CTP有磨竭/二素忍後等明顯疑讀，保留，未直接目驗670頁圖像或hash。此為早期星命宿直與文學接受候選，須與既有韓蘇磨羯資料復核，不把同一典故當獨立天象復算、確定出生時刻、紫微斗數或日干十神。吳師道選編層、于石作品層、清四庫影印與現代電子轉錄分立。

## C 同卷〈贈姚星士〉
[同四庫系卷2 L152–153](https://zh.wikisource.org/zh/紫巖詩選_(四庫全書本)/卷2)。詩述姚氏談星、索詩遠行，並用昴精、客星、中台等典故，涉及個人星命及天文敘事而非可復算的出生盤。不能將政治星占與個人命術等同，也不據索詩證效驗；松坡、姚氏身份不歸併。同一卷不同篇章，不能計為獨立物理本。

## 結算與續接
三項有限候選（陳著一、于石二），0正式准入、0新增獨立原葉、0日干/安星機械閉合。重複可能性保留，完整分片query先行，返回超限須細分；不改六權威、來源數、風險、圖譜、演算法或效驗。此次初始輸出誤把整個state envelope與focus陣列送出，違反有界規則；已改顯式欄位、Unicode長度守門及摘要，不能宣稱平台容量已改善。主線檢索屢返後出《淵海子平》《三命通會》，已轉不同文集備用線索；仍未達高複雜5–10項的參考下限，不以檢索或CI充作成果。下一波須完成全文語義消歧及全分片query，回獨立早期紫微安星與宋元日干實際術式，不擴大社會史外圍；全部NEXT及P0保留。

## 2026-12-15 原文與書目複核、預檢準備
固定基線 b60f4e11aeefe2c0ba1a84f08bd6bbb2f21c34aa / tree 49c8b5b492f0afa9820839e7d82e56c9f624113c；CI {"success":13,"in_progress":1}（未完成不當作通過）。run49508000535/job152415095785 精確回執：全庫403文件、2020 records，17詞各零命中、未截斷；query blob 2ec60ea7a357dc207ee374dac05428b27f7bf788，manifest dbe5d8c3c892618de375eba4cf4769ef19411bb8。SHARDED bootstrap PASS，logical ledger cc6710d0bf7e9d89ad8aa6a1bb70eadb8f9ee831 / 5690859 bytes。只據本次實讀，陳著卷26 L134–135、于石卷2 L123–124及152–153，均為受讀文本，三篇不同文本locus、兩部作品，不是三件獨立古本。文淵閣1189冊670幅頁的文字層L103、126–133明示未校對；不升級原頁字形證據。兩則版本控制：[BB04525743](https://ci.nii.ac.jp/ncid/BB04525743) L118–159，1924胡氏夢選廔本，底本著錄冰壺山館本而總目作天福山房鈔本；[BA78043446](https://ci.nii.ac.jp/ncid/BA78043446) L118–179，1972藝文影印夢選廔刊本，兩者為刊印與影印依賴，不證同一物理藏本，未取得目標頁。兩館目暫不進本次三條準入，待館號及異名追加查重；宋/元作者分類保留。原文轉錄、文字異文、目錄、原始字形與術式分層。候選不證日主、紫微安星、預測或傳承。五P0與完整NEXT保持。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: three bounded Chen Zhu and Yu Shi received-text loci only upon admission; 2023 sources/403 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve later received text, same-volume dependence, author and composition chronology, original glyph and edition uncertainty. No independent ancient technical witness, day-stem or Ziwei placement, direct lineage, prediction or runtime change. Preserve all NEXT.
