# 15FF-R11｜車軾／辨惑編去重回執及明初刊刻、電子混文反控制（候選，非正式准入）

2026-12-11。固定基線 0a8d6133b57595e009d28ee4e9f6c8db3c132816 / tree 32c5441d5f0493b78e4bbdb3099c876b452282a6。本輪末次精確HEAD Actions API 18/18 success，連續性 run48760165860/job149897722683；實際SHARDED bootstrap PASS，ledger 57d6c094f5e8cc73c48948994f3ade9c53efa620/5237160 bytes，五非ledger綁定逐一對樹相符，manifest efd160df12f62c2003131ac5b2da5fae135b4718，24目錄項含manifest，無舊單體雙權威，view6831 bytes。使用精確CI回執，不冒稱Chat已逐片重建。state1.1691.0，1884來源/376分片，Matrix222/222，graph819/581，68 OPEN五P0，core CLOSED。五P0 0001/0002受限原葉、0005 G893原控5/6終裁0/6、0006紫微換日、0007絕對計時均不變。PR372/373各2次檢查success但未合且候選文件已由基線收束，不再重複合併或計票。

## A. 已執行全庫查重，並做命中語義篩選
實際[CI](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48760165860)回傳 query_id 15ff-r11-cha-sik-bianhuobian-20261211，request 92c85b203d291948059ee68b4ac20ddd6e5bb9e6，manifest 75c1cd4bdac2fa7b714c9864924fa482683b075f，checkpoint TW-CHECKPOINT-15FF-R11-XINGMING-HAJAE-ZHAODAN-ADMISSION-20261211；ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY，377文件、1884記錄、24詞、1命中文件、truncated=false。唯一字面命中「车轼」在 docs/research/TIANWEN-15FF-R11-JOSEON-OSAN-DIARY-CANDIDATE-SHARD-R1.json blob4d789bd1e5ac0363189749164d38f6992b795d62。實讀命中來源 EXT-TIANWEN-15FF-R11-JOSEON-AKS-CHA-BIO（E0055194），已登車天輅1556–1615、父車軾、徐敬德1546卒與親授說不相容；復用，不計新人物票。不因E0055165零命中而認定以前未讀，前候選已明言復用。其餘詞零字面命中非全語義唯一。

## B. 車軾候選證據範圍再核
實讀[宣祖實錄官方日序](https://sillok.history.go.kr/search/inspectionDayList.do?did=kna_10802028&id=kna_108020) l108、129–133：當前頁是二月28日，次日29日條目題報平海郡守車軾傷寒卒；不能把當前頁題當死亡日。實讀[國朝人物考卷三十](https://zh.wikisource.org/wiki/國朝人物考/卷三十) l481–483確認父子姓名及天輅1615年日食敘事，與前候選同一碑傳，不增術式證據。1517生、1575卒的59虛歲相容，1605為89虛歲，不裁甲辰/甲戌原字。[人物考卷十二](https://zh.wikisource.org/zh-hant/人物考/卷十二)檢索回顯車軾條明作萬曆乙亥、59歲並注柳夢寅碣銘；兩次find未復現，僅作後出依存引文候選，不能當目驗。保留[前候選](TIANWEN-15FF-R11-CHA-SIK-ANNALS-EPITAPH-CHRONOLOGY-CONTROL-R1.md)原葉及家學傳術未證。不得將史實年代約束提升為紫微傳承實證。

## C. 辨惑編：新增後刊刻與電子混文控制
實讀[四庫附錄](https://zh.wikisource.org/zh-hans/辨惑編_(四庫全書本)/附錄) l133–135，跋署金壇虞士常；稱俞、李作序之後二十五年，武進地方官董友善、陳漢廣、尹明善捐俸鏤板。兩序1348/1354，若簡單從各序加25年則1373/1379，若按首尾年計則1372/1378；未明起點及曆年計法，不判唯一刊年或現存早本。實讀[識典CSSG049跋](https://www.shidianguji.com/zh/book/CSSG049/chapter/1kxra03q4b31h) l7–8，同段於「反覆是編不」後突然混入《神機制敵太白陰經》序，末作羅士常；此為電子文本可見跨書串接污染，底本/排版/OCR成因未裁，不能認作古代跋文異本。四庫受讀完整語義及署名為對照候選，非原字已核。兩者不計獨立古本。此是新增版本傳播及數字人文質量控制，不是新增命理機械見證。

## D. 地方官時序外部控制
[常州府志卷八CTP](https://ctext.org/wiki.pl?chapter=71103&if=gb)檢索回顯董尚字友善、洪武四年(1371)知武進；直接開頁失敗，只作索引線索。[明一統志KR2k0008_010](https://www.zhichanjiankang.com/siku/KR2k0008/KR2k0008_010) l628–634受讀董尚洪武初任武進知縣，另尹克昌洪武初任武進主簿（不能僅因同姓及官署便將其等同尹明善）。兩者相容於明初刊刻的假設，但無董尚任滿年、三人共任時段、實物牌記或原跋，不能據此裁1373/1379。後續若核到方志原葉、董尚任期及三人名字互證再收斂日期；不擴張為新支線。

## E. 語義依存及下一次查重
復核[前徐度准入](TIANWEN-15FF-R11-XUDU-QUESAOBIAN-BOUNDED-ADMISSION-R1.md)既登化成蔡氏故事，四庫[辨惑編卷三](https://zh.wikisource.org/wiki/辨惑編_(四庫全書本)/卷3) l130確實明引却掃篇；只可分開登記元代接受及後出傳文，不計獨立宋代事件或新命例；年月輸入亦不證僅有兩柱。原序 l118–119年款再次可讀，保持前候選。先將上述兩候選及新跋、官職時序控制列待准入；非正式新增來源。新請求24詞集中既有春樹齋、袁充候選與新跋獨特識別碼，保留尚未覆蓋的天步真原、溫葆淳、讀書質疑等異名待後批，若截斷按回執分拆。不要因前述請求零命中跳過語義審查。春樹齋、袁充原候選內容不改，仍待正式回執。

## 本輪成果與邊界
按獨立實質增量計：新跋刻書時序及跨書混文控制1項（同一跋不拆成兩個湊數）；地方官外部時序反控制1項；另兩既有候選完成實際字面去重和已登依存識別，屬准入準備而非新研究成果。2項候選、0正式准入；常規15／高複雜5–10未達，原因包括啟動過度輸出後轉緊湊投影、先前主CI未完及四候選尚待原子准入，已改用精確回執、合併下一批查重；可靠整輪耗時未知。不得用舊候選、CI或提交次數湊數。六權威和view不變，TRANSMISSION_IMPACT=NONE_PENDING_ADMISSION；未取得新宋元日干機械見證或獨立早期紫微安星原葉。下一輪優先消費本請求和前四候選，原子有限准入後回獨立主線，不無限擴大旁支。全部五P0保留。
