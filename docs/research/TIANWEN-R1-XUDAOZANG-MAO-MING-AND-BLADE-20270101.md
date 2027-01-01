# 紫微源流考｜卯时、卯宫与天刃，三处“命坐”要分别读

2027-01-01。卷一列格时把“卯時卯宮坐命”与“不問甚時但在卯宮坐命”紧接着写。依同卷起例，前者在十二个名义月中只取十月卯时；后者每月都有一时。二者能同时成立，却不能据后一语直接把前句格名推广到全年十二种。前面的“命坐富門格”又是另一层问题。

## 一　从两件影像回到没有标点的文字

[两件PDF与图像流校验表](TIANWEN-R1-XUDAOZANG-MAO-MING-AND-BLADE-20270101-evidence.json)中 nlc 为国图02608著录《续道藏》第167册，下称甲。cadal 为清华来源 CADAL01047030 涵芬楼驅全，下称乙。页码从1计，列从右计，排除版心和页眉。取每页唯一图像对象，PyMuPDF 按 xref_stream_raw 取原编码流算 SHA-256，甲为JPX，乙为CCITT。甲查看本地整页及41、95局部，乙查看公开PDF对应页，另取全件字节。乙248页9,563,878字节，SHA-256 为 af4503114d9eb09b6e257a0b32f6e1c9ddcea75286175fa275b5449cdbaf2b1b。[乙3](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=3)刊记民国十五年四月，复核[15AL旧定位](TIANWEN-15AL-HANFENLOU-1926-QU-FULL-FASCICLE-PAGE-COLLATION-R1.md)。增补字节证据，不重计刊年。相同分栏可由影印造成，不作独立早刻两票。

| 甲／乙 PDF页 | 核对结果 |
|---|---|
| [29](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999007380-139580_%E7%BA%8C%E9%81%93%E8%97%8F_%E7%AC%AC167%E5%86%8A.pdf#page=29)–31／[27](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=27)–29 | 杖宫标生时，顺数至卯安命。天杖子起正月，至月逆数，异毛刃继续逆布。31列6–7及乙29见“印時”与“起申”并列，例末作“命官”形。例的数值检查只用明列的子上起申至未逢卯。 |
| [40](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999007380-139580_%E7%BA%8C%E9%81%93%E8%97%8F_%E7%AC%AC167%E5%86%8A.pdf#page=40)／[38](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=38) | 末列“命坐刃上名磨燭為命格多”，末字下接次页。此处单写刃。 |
| [41](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999007380-139580_%E7%BA%8C%E9%81%93%E8%97%8F_%E7%AC%AC167%E5%86%8A.pdf#page=41)／[39](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=39) | 首列“成多敗天刃天虛居卯上為命坐富門”，次列顶“格”。列3“凡人遇卯時卯宮坐命者為蛇入龍宮”，列4“不問甚時但在卯宮坐命者皆好也”。栏次不自动等于句读。 |
| [95](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999007380-139580_%E7%BA%8C%E9%81%93%E8%97%8F_%E7%AC%AC167%E5%86%8A.pdf#page=95)／[93](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=93) | 题天刃。列7“天刃自刃重叠來”，下接“两般”字样。第六字上部叠笔、下见且，工作录为叠，未见言旁。此处有二刃并举的文字根据，未给自刃完整安法。 |

[维基传文](https://zh.wikisource.org/zh-hant/紫微斗數)行421作“凡人一遇”，甲41局部及乙39在人与遇之间未见独立“一”字。[识典](https://www.shidianguji.com/zh/book/DZ1485/chapter/DZ1485_4)行115及固定 [HFL 018a–b](https://github.com/kanripo/KR5h0055/blob/adffd19e552c397cdb5484f91e61c4c0141d5ea2/KR5h0055_000.txt)作“凡人遇”。不能据现有图判维基的底本或添字原因。“一遇”与“遇”的差异也不足以直接解决后一条是否沿用格名。

乙[47](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=47)、[50](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=50)、[85](https://upload.wikimedia.org/wikipedia/commons/e/e8/CADAL01047030_%E6%AD%A3%E7%B5%B1%E9%81%93%E8%97%8F_%E7%BA%8C%E9%81%93%E8%97%8F%28%E9%A9%85%E5%85%A8%29.pdf#page=85)另与[前包](TIANWEN-R1-XUDAOZANG-GUANSUO-ENCOUNTER-AND-TRINE-20270101.md)甲49、52、87对照，见同处双行“一生富／貴足”、库贯与限的并文及“更”下相似字形。乙47上栏“卷一第二十二”与版心“驅一 十八”同页并存，乙39亦见上栏第十八、版心十五。引用时须标页码层。此处不能机械把甲乙全册页序都相减二，亦未凭同形裁定兼字。

## 二　先算位置，再谈格名

名义正月 m=0，时支 h、年支 y 从子0计，宫位模12。杖 T=−m，天刃 R=T−3，命 M=T+3−h，天虚 V=6+y。只按本篇起例，不借用子平羊刃。身宫、生日、历月换算、庙旺及断验不在本检验内。

| 读法 | 推导 | 例与反例 |
|---|---|---|
| 命在卯 | M=3 即 h=−m | 正月至十二月，时支依次子亥戌酉申未午巳辰卯寅丑。每个时支恰好出现一次。 |
| 卯时且卯宫坐命 | 再令 h=3，仅 m=9 | 十月卯时命卯。正月子时同为命卯却非卯时。正月卯时命子，说明只取卯时也不够。 |
| 命坐刃上，若刃指天刃 | M=R，消去 T，得 h=6 | 十二月皆仅午时。若刃指别物，此结论不适用。 |
| 天刃天虚俱居卯 | R=V=3，得七月、酉年 | 复用12月22日旧结果。十二时都能满足双星位置。 |
| 再要求命也在卯 | 加上 M=3，仅午时 | 同取酉年七月，午时命卯、卯时命午，双星不动。前者亦满足命坐天刃，仍不满足卯时卯宫。 |

因此“命坐富門格”若仅为格名，不能自动加上第三个落宫条件；若其中“命坐”另有实指，就从12个时支收紧至1个。可用来裁决的材料是明确标作此格且**酉年七月非午时**的同系排例。午时例同时兼容两读，单独找到也无法裁决。卯时卯宫格与命坐天刃在当前起例下无交集，不能把相邻格名读成连取条件。

## 三　方向反证与边界

[Node复演](TIANWEN-R1-XUDAOZANG-MAO-MING-AND-BLADE-20270101.js)对12月×12时逐步走宫并核公式，另加12年支核双星。刻意反走，卯时卯宫仍在十月，四月酉时也仍命卯，故这两例单独都验不出方向。反走使命坐天刃落子时，且子上起申至卯落巳，与甲31明确写出的未不合。反走只是错误检测，不增加古法候选。1/144与12/144均为标签计数，无法推算实际出生概率。

## 四　证据复用

基线 7f0a0a8ac2bf3d02202d9a9ef5b9aca6b207c7d6，tree 850efb88223f8ad0881596f133beb55af57f37b9。文件名筛 XUDAOZANG、ZHAODAN、ANMING、MINGSHEN、TIANREN、BLADE、HANFENLOU，查 docs 全文、两史稿、史纲和覆盖台账的蛇入龙宫、卯时卯、磨烛、命坐富门、刃虚、天刃自刃等繁简。读14I、15AL、15AT、15AU、KANRIPO-STAR-BODY、[自刃旧专题](TIANWEN-15FF-R11-XUDAOZANG-TIANREN-ZIREN-REFERENCE-CONTROL-R1.md)、[原局§2](TIANWEN-R1-XUDAOZANG-ZHAODAN-STATIC-DYNAMIC-POLARITY-CLASS-CONTROLS-20261222.md)及 DAOZANG-JINGJI-DAY-STEM 准入回执。天杖公式、双星年月与刃名区别旧有。补列格文字、条件分层、方向反证及受阻页图。

请求 tianwen-r1-xudaozang-mao-ming-20270101 本地409文件2040条，命中5文件未截断。核根、14I、MINGSHU-ZHAODAN、KANRIPO、DAOZANG-JINGJI-DAY-STEM。复用前包甲及 EXT-TIANWEN-15FF-R11-CADAL01047030-DAOZANG-REPRINT。无正式来源增加，未改产品。父提交远端 Actions 返回空，非通过回执。

TRANSMISSION_IMPACT=NONE
