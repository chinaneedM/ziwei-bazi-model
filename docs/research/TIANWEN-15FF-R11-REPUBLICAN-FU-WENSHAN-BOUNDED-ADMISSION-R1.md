# R11 民国印本、赋文及宋代星命辨论五项限域准入候选

## 基线与查重
精确基线 0f80f45300ef5485f664c532efdf6e7e6c98e065 / tree a623d9d2ebd8061b934858385a1086fa269db3ef；continuity run48055592062/job147440145634 success，实际日志 SHARDED logical ledger 7edc75d72f629a7fb96c0a6dd71e8b0080e7912d/4810362 bytes、1763/351、view6893 bytes PASS；19成功、主CI尚运行。五非ledger binding与实际树一致，逻辑ledger由精确HEAD bootstrap确认，storage及parts不变，五P0保留。state1.1664.0、manifest1.331.0、222/222、819/581、63 OPEN、core CLOSED。R2低产出纠偏规则在完整文件可见（前24行检索不足，不误认规则丢失）。
本轮实际领取 query 15ff-r11-actual-rendering-xuanji-variant-20261208；request de80669e073139fc7a6b4137c4a9c43adb8cfa24，manifest 6c791951572c2a83db0fc9c5ea339c242e557d50，352 files / 1763 records，21 terms，1 matching file，未截断。唯一命中 15BB 文山集分片 1e195a2c9ab21d482a5c3ca62d976b2e89c66a7b；打开三条为赠朱斗南序及图书集成转录，不是谈命录跋。另实际打开14D、catalog-wenshan、yuanhai-authorship、modern-ziping、15BD分片；复用旧43305、1929两册、35296胡序及既有作者研究。前批已登记妖祥赋的两受读及卷四实法/卷三宝法，不另计。字面零不是全语义零。

## 五项候选及等级
1. [NLC416-15jh007754-99036《淵海子平 子平真詮》民國數字載體](https://commons.wikimedia.org/wiki/File:NLC416-15jh007754-99036_淵海子平_子平真詮.pdf) — BIBLIOGRAPHIC_METADATA_ONLY。目录l107,123–127,146：文明書局、[192-?]、66/64/58页，PDF209幅。实际截图零基194/196/198，版心评註渊海子平卷三印47/49/51，可定位妖祥、络绎续文、玄机赋。不同于35296秘本子平真诠；不将合订题名内全部文字归沈氏或徐升。仅馆目等级，图像未hash-bound，不作宋元或独立古本字形票。
2. [NLC416-12jh004266-48929《神峰通考》民國十五年數字載體](https://commons.wikimedia.org/wiki/File:NLC416-12jh004266-48929_神峰通考.pdf) — BIBLIOGRAPHIC_METADATA_ONLY。目录l107,124–129,147–150：秦慎安、文明書局、1926、MG/B992.3/26、1册/全书2册6卷、167幅。已登记43305为同年代同出版社、MG/B992.3/26/:1、169幅且有卷一至六目录；仅分别记录数字对象，未确认独立版系、同版片或实物套册。实际截图零基27/28见卷四十日定格，甲午正官异文、壬亥疑字；仅馆目等级，不授原字终裁。43305 PDF此次不可访问。
3. [《三命通會》絡繹賦日干與年本主受讀](https://www.shidianguji.com/book/SK1610/chapter/1kf5v8oqbx99i) — RECEIVED_TEXT_VERIFIED。l5–6日干取法、月支兴衰、日自身、年本主、日干巳/枭居祖位；99036印49作己/子位。保留术语与电子异文，不将两个编纂载体作两位古作者独立证词，不裁明刻原字、宋元作者、预测或算法权威。
4. [《三命通會》元機賦日干財官月支取格受讀](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v8oqbwwme) — RECEIVED_TEXT_VERIFIED。l5–6元機賦、日干为主、财官与月支取格并存；99036印51题玄机赋。玄/元为题名变体，避讳仅待证解释。后出受读，非宋元原件；不推断独立作者或固定完整格局算法。
5. [文天祥《跋彭叔英談命錄》十一曜与兵象论辨](https://zh.wikisource.org/zh-hant/跋彭叔英《談命錄》) — RECEIVED_TEXT_VERIFIED。l109–113署文天祥，金火罗计孛五曜归兵象，并称十一曜；没有将这五曜称为五星。批评用个人星命解释天下治乱。复用15BB、15CO及catalog-wenshan作者资料；与赠朱斗南及送彭叔英序段落不同，不新增独立古代作者票、实际算法或预测效验证明。未核古刻原叶。
本轮确实通过 web PDF 原链接打开两对象，取得99036 index194、196、198及48929 index27、28五幅截图，不是引用上次自述。仅据现有数字渲染限域支撑页定位，不提供原始字节hash，不新计已报告的五幅原页校核。43305原链接不可访问，停止重复探针；馆目明确二对象有相近架号、同出版社/年代，作为伴随数字对象，不作新版本票。另实际打开三辰卷30 l183–186与星学大成卷7 l6，复核附阴善庆/害病异文，复用旧专题不新计；照胆经 l15–70起紫、杖、刑、哭、命身规则受读与现有专题重叠，暂不重复登记，不承认网页南朝宋署年为书的年代。此次主要解决候选积压，不把重读、CI、查重拆成实质新增研究单元。

## 准入合同
五条候选仅两馆目及三受读，physical_glyph_authority=false。使用现有R11通用准备器与只读current-preflight，固定六权威输入、候选blob与查询receipt，不授写权限，不更改算法、Matrix、graph、风险或正式计数。若预检成功再按既有原子发布合同核对全部适用门禁和真实delta，不预称已发布。未解决原页、传承、P0与早期独立紫微问题全部保留。此次实质增量是一组五条候选身份/等级审定与可执行预检事务，非五条全新古代见证，研究目标5–10未达原因是优先处理积压和准入依赖，下一轮先领取预检而不重复候选；无可靠有效耗时统计。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: five bounded Republican catalogue and natal-text reception records (two metadata, three received text); 1768 sources/352 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Reuse earlier Yaoxiang and Wenshan witnesses; digital objects and received sections are not independent ancient editions. No new physical glyph authority, lineage, prediction or final acceptance. Resume early Ziwei and Song-Yuan operational evidence.
