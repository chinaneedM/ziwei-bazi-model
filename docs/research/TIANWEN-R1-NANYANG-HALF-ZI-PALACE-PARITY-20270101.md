# 紫微夜子归亥后，哪些宫位能验出区别？

2027-01-01｜紫微源流考 · TW-OPEN-0006 条件复算。父提交 00a59f28ac6cbdadb236806b279e8c0ab64a8588，研究树 58a1ea2ac18fb796636a42d8aab7bf3276dc26a4。

**若只在子与亥之间取舍，看命身是否同宫就能区分。看生时与命宫阴阳是否相合，固定月份时一次也分不出来。** 这是同一部南阳堂本两处规则合用时的推论。没有把前一条当作作者有意提供的校时法，更没有把规则内的吉凶措辞当作现实验证。

## 一、卷五第四叶的两条要连读，也要分题

南阳堂《紫微斗数全书》[旧档](ZIWEI-QUANSHU-NANYANGTANG-LATE-ZI-DIRECT-COLLATION-R1.json)所录 [PDF 第320页](https://vr-d.com/pdf-file/%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0%2F%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B0%E5%85%A8%E4%B9%A6_%E4%B8%83%E5%8D%B7_%E6%98%8E%E4%BB%A3%E5%8D%97%E9%98%B3%E5%A0%82%E5%88%8A%E6%9C%AC.pdf#page=320)重新取得，整件 36,203,879 字节，SHA-256 与旧档一致。右侧版心卷之五、四。比对常先易[卷五](https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-05/)第 [161](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-161.jpg)、[162](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-162.jpg) 幅，前幅左半对应 PDF 319，后幅右半对应 320、左半对应 321。栏序、正文及前后篇可接，按同文影像处理，不另计独立版本。

|位置|读到什么|能据此做什么|
|---|---|---|
|319，《定小兒生時訣》|子午卯酉、寅申巳亥、辰戌丑未三组|与下一条的两组不同，不能混用。此处不以体貌反推生时|
|320 右起，《論人生時安命吉凶》|男女同列。寅午戌申子辰六阳时对这六宫，巳酉丑亥卯未六阴时对这六阴宫|可检验“生时支和安命所得宫支同组”|
|320 中部，《論人生時要審的確》|先提子亥难定。十刻分作“上五刻屬昨夜亥時”“下五刻屬今日子時”，继谈阴雨与罗经|有两个不同支名，故可试算将上五刻重归亥的后果。未给现代钟点|
|320 末至 321|转《論小兒尅親》一类题，再转《論命先貧後富》|复核段落边界，不把下题并入换时说明|

[维基全览](https://zh.wikisource.org/zh-hant/紫微斗數全書/全覽) L2664–2674 将两题相邻排出，作“上午刻、下午刻”，影像跨栏的末字“上”接下栏“五刻”，同栏稍后有“下五刻”。不能把电子字串解释成现代上午和下午。另有“此六宮／此六陰宮”的差别，实际枚举取图中列出的两组。电子篇次不硬套到七卷本。

明经阁《紫微斗数全集》卷四复核公开转换图 [32](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-032.webp)、[33](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-033.webp)、[34](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-034.webp)。第33幅 1900×1567，五凶神后、百字千金诀前，左半正文有“上五刻屬昨夜”，接下五刻属今夜子，后有“如今夜子即上五刻”，**昨夜后无亥时二字**。[旧目验](TIANWEN-R1-MINGJINGGE-V4-P33-LATE-ZI-TARGET-FOLIO-CANDIDATE-20261217.md)与[通行电子文](https://destiny.to/ubbthreads/ubbthreads.php/ubb/printthread/Board/7/main/122653/type/thread) L1194 对读。眉栏约 x643–834、y288–447（源图左上起像素）见“一時”及“刻”等，夹字与末栏未稳读，不补成全句。第34幅上下五年说的是大限，与十刻分时另属一题。不将明经阁末句自行倒作下五刻，也不把南阳堂的亥字填进去。

## 二、先按卷三走宫，再问卷五的判断会不会变

[卷三](https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-03/)第 [73](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-073.jpg) 幅左半《安身命例》。寅上起正月，顺至生月，月宫起子，逆至生时安命，顺至生时安身。图中正月子、丑、寅三例所得命身分别为寅寅、丑卯、子辰。先依此逐宫走，再用下式交叉检查。月序 m 取 1 至 12，子到亥的支序 h 取 0 至 11。以下均为普通月序试验，未裁闰月或实际换月。

- 生月宫 A = m + 1，命宫 L = A − h，身宫 B = A + h，均取模 12。
- 生时和命宫同组，等价于 L − h 为偶数。代入即 m + 1 − 2h 为偶数，故只剩 **m 为奇数** 这个条件。逐组对照印面列举的支名，144 组中 72 组同组，六个奇数月各 12 组，六个偶数月各 0 组。仅在两条都采用同一个时支时成立。
- 命身有向距离 B − L = 2h。子为 0，亥为 10，按十二宫顺行，即逆向两宫。即便月份未知，子亥二选一时仍可区分。这不意味着用命身就能恢复任意时支。全表只有 72 种有序宫对，每对对应两种输入，月序与时支各相差六。子与午同距，亥与巳同距。复用[既有相对宫距推演](TIANWEN-15FF-R11-XUDAOZANG-BODY-PALACE-HALF-DAY-BOUNDARY-CONTROL-R1.md)，增量在卷五相邻条款及跨月反例。

## 三、一个只看命宫就会误判的反例

以正月子时为参照，将时支改作亥，另行改变输入月序。差值以顺行一宫为 +1。

|输入|命宫|身宫|时与命同组|相对参照的命、身变化|
|---|---|---|---|---|
|正月子|寅|寅|是|0，0|
|正月亥|卯|丑|是|+1，−1|
|十二月亥|寅|子|否|0，−2|
|二月亥|辰|寅|否|+2，0|

正月子与前月亥的命宫恰好都在寅。若孤例只存“安命寅”，即使知道历日可能跨月，也不能从这个字决定是否换支。若同时留下安身寅或安身子，就有判别力。遍历十二个参照月，上一月、同月、下一月三种变化量各自固定。下一月仅作反向对照。**同月只改日期且不改时支，这两条安宫式根本没有日数输入**，不表示日数对其他星曜无影响。

可优先寻找同本明确标上五刻且同时写出命、身两宫的例盘，并核是否按卷三起例。命身同宫会反对直接改亥的读法，逆两宫则反对仍按子安身命。若只据规则生成候选再用相同规则验证，不能作为独立历史证据。

## 四、证据边界与复验

日本国立公文书馆[上册清单](https://www.digital.archives.go.jp/api/iiif/4468520/manifest.json)、[下册清单](https://www.digital.archives.go.jp/api/iiif/4469314/manifest.json)已下载，129、137 幅及两个文件摘要均与[旧清单](TIANWEN-13ZZ-WENYUANGE-NANYANGTANG-FOLIO-EVIDENCE-R1.json)一致。按合编连续序号拟对上册73、下册32与33，三幅馆方图请求均返回 HTTP 403，故仅列待核坐标。不得说已逐像素绑定内阁文库原件。明经阁亦只核公开转换图。根及408片查命中3文件，未截断。没有新增正式来源，也未裁定本子先后、历日、刻长、真太阳时映射或门派适用性。紫微与八字换日独立。

[文件、页码与摘要](TIANWEN-R1-NANYANG-HALF-ZI-PALACE-PARITY-20270101-evidence.json) · [独立复算](TIANWEN-R1-NANYANG-HALF-ZI-PALACE-PARITY-20270101.py)。Python 3 直接运行。附目录参数可校验清单中的同名文件及 nyp.pdf，需 Pillow 和 PyMuPDF。P0 0006 仍 OPEN。六权威、NEXT、69 OPEN五P0、核心 CLOSED 不变。TRANSMISSION_IMPACT=NONE。
