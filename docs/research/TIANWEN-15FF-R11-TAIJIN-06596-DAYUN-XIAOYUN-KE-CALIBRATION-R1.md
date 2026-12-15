# 15FF-R11｜明《太黅》06596 大小運折除數及日界作用域（2026-12-15）

## 恢復與排重
父HEAD d6ee18f86055c9f0a82a664d2d602e03508e81e5，tree 819224dd66b24ea83f1c24b420ff61a3f45320fb，8548 entries不截斷；五非ledger物理binding一致。continuity 49488655376/job152349556131 success，實際日誌SHARDED PASS ledger 58b551f8948ff3b8dc631f9853e34375f06272a4/5673867 bytes；14 push runs 13 success，clean-training-system 49488655406 in_progress（觀察時）。沿同會話保留完整NEXT、五P0，2015來源/401分片，222/222，819/581，69 OPEN，core CLOSED。非全門禁終驗。
前次禄馬倒查重實讀PASS，402 files/2015 records，1 matching file，false truncated。命中LUJIUYUAN-NATAL-RECEPTION-SOURCE-SHARD-R1的 EXT-TIANWEN-15FF-R11-LUJIUYUAN-SBCK（象山先生全集卷二十贈汪堅老）僅夭壽一詞，非同一紫微安星段；此前紫微候選仍須語義審查，未入庫。
本輪tree篩TAIJIN/TAI-JIN/TAI QIAN/QIQUAN/06596/BAIKE JIAZI等未見專題文件，八字史綱與廣度checkpoint查太黅/太黔/06596/棄全道人/百刻甲子/子平大小運說例未命中。已讀太乙相關兩專題，非此書；仍未全分片語義查重。不得將罕字黅誤題為太乙。

## 1. 物件身份及取證級別
[臺灣國圖館目](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=96940820c6d3458892d3bb0998488b6cfDcyODE50.GmVNxFlN2Iw7uBdfAv8BJpO3ziPZZNz00F1DiJSUIJI_&page=10&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE2MjglJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNjI4JScgKSA1.x3vrFZA8y5EMV_ls5rQTWMMLMRuzhAsDRNbKs89u_Ks_)記書號06596，棄全道人撰，崇禎間1628–1644原刊，六卷一冊，8行22字。序署及張景初手書題記另為年代層，不自行裁確切刊年。
[06596 PDF](https://upload.wikimedia.org/wikipedia/commons/f/fe/NCL-06596_%E5%A4%AA%E9%BB%85.pdf#page=51)實讀提取L1542–1580；zero-based 50、51兩次web screenshot均失敗，不能把提取當原葉目驗。[識典同號卷三](https://www.shidianguji.com/book/NCL06596A/chapter/1lytfy5hrcqi6)實讀L127–167，另有百刻甲子說例及五方分氣。兩個數位入口均指06596，同一物件候選，不計獨立古本。識典底版與PDF逐葉尚未驗證，無圖像hash。

## 2. 大運數值異讀及條件復算
卷三識典受讀有一日除一百二十、一時除十、一小刻除二十刻、三日四刻三十七秒半除一歲；PDF提取則一月除一百二十日、二日四刻三十七秒半除一歲。保留兩受讀差異，不擅改古字。以一日100大刻、一大刻100秒、一小刻為六分之一大刻（識典L158）、每日日時12個、運日折算比例120作條件模型，JS實際計算：
- 一輸入時=120/12=10運日；一大刻=1.2運日；一小刻=0.2運日=20運刻。
- 三日四刻三十七秒半：(3+4/100+37.5/10000)×120=365.25運日；二日異讀=245.25運日。三日候選有一致性優勢，不等於原頁已校。
- 25刻36秒46毫按十進刻秒毫暫解25.3646刻，×1.2=30.43752日；365.25/12=30.4375日，相差0.00002日。因原文排版未見，此數究屬哪項折除表仍待原葉，不把它直接定為新算法。
- 小運一刻除四十三日八十三刻（識典）或八十二刻（PDF）；按43.83日/6=7.305日，即七日三十刻半，與兩受讀小刻值相合。43.82/6=7.303333...日，差0.001666...日。六十九秒四十四毫暫按0.6944刻，分別乘43.83與43.82得30.435552及30.428608日；與平均月30.4375日比較，兩者皆有偏差，不能裁整張小運表精度或補寫原文。
以上為同文數值關係、假設單位與獨立算術檢查，不能證明使用現代節氣瞬時、曆年定義、全部運法或預測有效；不改產品起運。古法「日、時、刻、秒」須區別現代秒。

## 3. 日主、百刻及順逆參照
識典卷三L127–135明寫日主、月氣樞紐、男女陰陽運向及小運十二載；PDF提取同段有重複陰年文字及方向異讀，不能照OCR定表。識典百刻甲子歌L6–12有夜子從昨及十字之說；同章前段把子正初小刻分為上半時與下半時，前後分日主。此為晚明特定刻度模型，不等同現代23:00/00:00，亦不應自動套用到紫微。先取得原葉再研究每刻甲子表和換日邊界。日主語義見證屬晚明，不是宋元實際術式原證。

## 4. 後續比較線索與結算
[識典卷六](https://www.shidianguji.com/zh/book/NCL06596A/chapter/1lytfy7t7tyqi)可見按日躔十二次論斗建及陰陽刃的不同取法，僅定位候選，未完成術式核查。卷三L256–264五方分氣明辨中國與天下之中，涉及地方氣候及方位的歷史觀念；僅留比較入口，不把古地理描述當現代科學事實或已驗證命理。該等後續研究不計本輪成果。
本輪2組候選：大運/小運折除數算術控制、日主與百刻日界文本邊界；正式准入0、獨立古本新增0、原葉目驗0。查重請求21詞，待CI；未達常規研究單元目標。原字、原頁、日界表、實際歷法口徑、宋元獨立實證及早期紫微安星仍OPEN。保留全部NEXT及P0，六權威、graph、runtime不改。TRANSMISSION_IMPACT=NONE。
