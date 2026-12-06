# 天問15FF-R11｜宋元命書受讀及韓國現代研究四項限域准入準備（2026-12-06）

基線 f27422da4c753c806083168881ed518d3d7a3516 / tree d45001fa228b234ac33bb2dcdf178a1c5468e17f，continuity 47639623852/job146050788998 success，19/20 Actions success，主CI未完成。六邏輯權威及storage/parts樹承接前輪；62 OPEN含五P0均不變。本批先預檢，未發布正式來源。

## 1. 候選與依賴

- [鄭剛中四庫本卷5](https://zh.wikisource.org/zh-hant/北山集_(鄭剛中,_四庫全書本)/卷05) 本輪直接讀129–134行。明言李常容命書中卷論五行及浦江吳德先傳授聲稱、預述貢士災福及二緍收費。無署年；同卷相鄰1131序不可移作本序年。初集1121–1135是編年候選。僅一條受讀來源，與同題OCR及晚印本不作獨立古本計數。[前輪專題](./TIANWEN-15FF-R11-ZHENG-GANGZHONG-WU-DEXIAN-LI-XUZHONG-TRANSMISSION-LOCUS-R1.md)。
- [識典HY0857吳萊卷12序](https://www.shidianguji.com/zh/book/HY0857/chapter/1krd64gn4rqr6) 本輪直接讀5–11行；起首稱十二星行曆，後定義十一星為日月五星四餘，算術2+5+4=11。四庫本搜索返回十一星，直開失敗；故本批以HY0857實讀為唯一新增受讀來源，四庫受讀為比較線索，不新增獨立古本。元人轉述李虛中年月日時，不證唐四柱或日主；作者將聿斯經聯繫婆羅門術，不證南印度特定傳承。[前輪專題](./TIANWEN-15FF-R11-WU-LAI-FANWEI-THREE-FATES-ELEVEN-LUMINARIES-LOCUS-R1.md)。
- [2005教保書目4010023332510](https://scholar.kyobobook.co.kr/article/detail/4010023332510) 本輪實讀26–58行，公州大學東洋學研究所《精神科學》11集天文篇，2005.09，260–280頁，目錄五節。公開頁未列作者，不以未查正文定學說。作者署名候選及出版日期差異承接[前輪專題](./TIANWEN-15FF-R11-KOREAN-2014-JAMIDUSU-ORIGIN-HYPOTHESES-LOCUS-R1.md)。
- [2014 RISS T13374092](https://www.riss.kr/link?id=T13374092) 本輪實讀587–643及公開摘要，오현진、公州大學東洋學碩士、2014.2、vi+168頁，導師송석준，參考文獻160–164。未取得正文；所列星占源流、四化等假說不作古籍原證。2005已有學術出版記錄，2014自述的開創性不得作排他歷史結論。2018與2021既存來源直接復用，不新增。

## 2. 全庫查重回執鏈

全部337文件、1709記錄、同一manifest 885af75bc4ccc5cd60f3bed9528156800f4ddd54，均未截斷：
- 2014韓國查重：HEAD 953385311cb585ffa022bed0edb08c9f23e0c734；run47637716064/job146044652814；request d2d6a29551272c812f64843487516a4ca2e207d5；T13374092/作者/題名零，2018與深谷既存命中已分辨。
- 2005/2021查重：HEAD 37b6d524b1d3a6bbc2c1ae9054ae2a2f1c58137b；run47638526697/job146047273124；request 82d68866609d76c635c640d549dcbc2933379c34；2005標識與題名零，2021 KDMT12021000050161命中既有15BY已排除。
- 鄭剛中：HEAD e2d12a1c9e4facf66a652f2afd0effdcd21f922d；run47639291065/job146049706353；request 21c344843e843a47ec2cf6409590d6470415a159；18詞全部零。
- 吳萊：HEAD f27422da4c753c806083168881ed518d3d7a3516；run47639623852/job146050788998；request 580903010aa016403173072d800b5333c303a7b3；query 15ff-r11-wu-lai-fanwei-eleven-luminaries-20261206，18詞全部零。本批既有準備器實際重放此現行請求；前三份精確歷史回執保留，不冒稱為本次重新掃描。字面零不是版本獨立性證明。

## 3. 准入與驗收邊界

候選四條：2 RECEIVED_TEXT_VERIFIED、2 BIBLIOGRAPHIC_METADATA_ONLY；全部physical_glyph_authority=false。不納未驗原葉、OCR異文為確定字、未驗全文、預測效驗或直接傳承；不新增圖譜邊、不改排盤。沿用既有只讀分片預檢：在隔離checkout重建邏輯ledger、準備新state/manifest/view/query/doc及物理分片，以現有門禁實測，保存payload和blob回執，尚未正式准入。預期1713來源/337片、62 OPEN五P0、222/222、819/581、core CLOSED。未決原葉、古本身份、日干機制與南印度傳承保留；先清理積壓，不無限追加候選。TRANSMISSION_IMPACT=NONE，不終驗。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Song-Yuan received-text and modern Korean bibliographic records; 1713 sources/337 shards, 62 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Preserve Wu Dexian transmission claim versus proof, Wu Lai eleven/twelve variants and retrospective four time fields, 2005/2014 bibliography only, no ancient glyph, direct lineage, algorithm or prediction change.
