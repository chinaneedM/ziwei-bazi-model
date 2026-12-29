# 《命海全編》1611卷五：月柱锚、惊蛰计日与大运序的分层判别

日期：2026-12-30。状态：原页定位与条件复算研究候选；不正式准入、不改权威绑定或运行算法。TRANSMISSION_IMPACT=NONE。

## 1. 恢复与去重
父HEAD 289008b3b3fb502ddea7c69d9a636e05a2c8e859，tree 319d9d6ebb611af22affa73e0484a99bf9b64a9c（9263项，未截断）；精确push Actions 14/14 success，连续性run52542633053/job162564096121。日志SHARDED逻辑ledger a53d6d3c3a82767255a93e513534fd7e9e3732bf / 5792865 bytes，25分片；未在本地独立重组。state1.1723.0、2040登记/408扩展分片、matrix222/222、graph819/581、69未决（5 P0），core CLOSED。完整NEXT不变。上一请求 tianwen-kangxi-xinwei-lichun-date-hour-anchor-20261229，request blob 8054ab4b071a064f844c7b3d7fbc8a67b472fbef，409文件/2040记录、1匹配文件、PASS。
沿用[12月29日日干／月参照证据对照](TIANWEN-R1-SONG-YUAN-DAY-MONTH-REFERENCE-EVIDENCE-CROSSWALK-20261229.md) 的节朔边界问题；本轮未取得可独立定年的宋元新例，转用已登记明刊的可判别例。复读[12月8日卷五机械复算](TIANWEN-15FF-R11-MINGHAI-V5-CALCULATION-REPLAY-AND-DEDUP-R1.md)、[卷七月格控制](TIANWEN-15FF-R11-MINGHAI-DAY-MASTER-MONTH-PATTERN-CONTROLS-R1.md)、[刑害等前向纠正](TIANWEN-15FF-R11-YUANHAI-MINGHAI-LIUJI-FORWARD-CORRECTION-R1.md)及[三书逐月对照](TIANWEN-15FF-R11-SHENFENG-XINGPING-MONTH-PATTERN-VARIANT-CHECKPOINT-R1.md)。旧报告已复算丁卯顺戊辰、己巳与逆丙寅，已讨论八日的计日端点及整岁取整；不重复计数。旧登记 EXT-TIANWEN-14R-NCL-HARVARD-XINGPING-ZONGHUI-1611、EXT-TIANWEN-15FF-R11-HY1442-MONTH-GRIDS、EXT-TIANWEN-15FF-R11-HY1442-PREFACE-CHILD-LOCK 复用。新范围为卷五逐页影像与月锚竞争模型，不新立古本身份；全登记语义去重未穷尽，新查重请求不等于准入。

## 2. 直接目标页（公开逐页影像）
- [哈佛藏本数字替身，第四册卷之五](https://commons.wikimedia.org/wiki/File:Harvard_drs_53263996_新刻星平總會命海全編_v.4卷之五.pdf)：DRS53263996、书目990077551100203941，既有同物件；1611为目录/前序锚，不将每页文本创制年定为1611。
- [数字第3幅](https://commons.wikimedia.org/w/index.php?page=3&title=File%3AHarvard_drs_53263996_%E6%96%B0%E5%88%BB%E6%98%9F%E5%B9%B3%E7%B8%BD%E6%9C%83%E5%91%BD%E6%B5%B7%E5%85%A8%E7%B7%A8_v.4%E5%8D%B7%E4%B9%8B%E4%BA%94.pdf)：实际目验公开渲染图。正文内题卷之五；甲己年正月丙寅、二月丁卯。末段假设甲子阳年二月初五生男，顺查未来节候，本月十二日惊蛰；初五至十二乃有八日。局部有残损，不据此补齐全页原字。
- [数字第4幅](https://commons.wikimedia.org/w/index.php?page=4&title=File%3AHarvard_drs_53263996_%E6%96%B0%E5%88%BB%E6%98%9F%E5%B9%B3%E7%B8%BD%E6%9C%83%E5%91%BD%E6%B5%B7%E5%85%A8%E7%B7%A8_v.4%E5%8D%B7%E4%B9%8B%E4%BA%94.pdf)：实际目验公开渲染图，关键短语归一转写为“三歲運算提綱二月上建丁卯”“三歲運順行戊辰十三歲己巳”“女命係正月十一日立春是八歲運逆行丙寅”。引文标点后加。由影像可核旧电子疑字戌辰应为戊辰、巳巳应为己巳（限本影像），第二步明确十三岁。数字幅序非印刷叶码。
- 原PDF直取未成；已打开网页逐页渲染图，未完成PDF整件下载、文件SHA或物理原叶校验。不能据同名导航证明HY1442与此藏本同物。识典[HY1442卷五传文](https://www.shidianguji.com/zh/book/HY1442/chapter/1koboz459orwf) 与[增补星平会海卷六CADAL02055515](https://www.shidianguji.com/zh/book/CADAL02055515/chapter/1lahk4c8h2d6c) 为可比较传文；后者及[现代受读](https://www.suanzhun.net/book/1613.html) 有“丙寅命”、十二岁等差异，转录噪声和底本身份未解，未取得比较本目标页影像，不推定独立承袭或直接改字。

## 3. 月柱锚与节候锚可判别性
假如甲子年名义二月初五，惊蛰在同月十二日，限定现代节月模型且立春已过，则出生仍属寅节月。比较：
|锚点假设|月柱|阳男顺一|顺二|阳女逆一|逆二|
|---|---|---|---|---|---|
|明刊明确提纲|丁卯|戊辰|己巳|丙寅|乙丑|
|惊蛰换节月|丙寅|丁卯|戊辰|乙丑|甲子|
实际工具内生成六十合法干支并按索引±1/±2断言，两行结果全符。复现：干支数组 C[i]=干[i mod 10]+支[i mod 12] (0≤i<60)，运序 C[(index(月柱)+方向*k+60) mod 60]（本例k=1,2）。初五到十二相差7日，包含两端是8个日名；旧报告已核8日作3整岁，不重计为新增推导。女例前一月长及交节时刻缺失，不作精确交运时刻复算。
本轮新的对照为以惊蛰月边界重算运序，三项可见运柱均不同。不能把此算例改成现代丁卯月再解释“出生在惊蛰之后”，亦不能把假设题当真实生辰历例。候选：名义农历月/节候起运分别取值；编者沿用异制材料；孤例或传写、教例错置。现证不能区分这些解释，不能据此判定朔日统一换月、追溯宋元完整机制、认证预测效验，或重开HPA-DAYUN/HPA-BAZI规则。下一步优先独立且明确月柱、节气日与出生日期的历史例、比较本目标页，避免继续重复探测同物件。

## 4. 保存范围
旧权威六绑定、全部NEXT与69未决/5P0不动，排盘core CLOSED。候选文档、阅读稿补订、检查点、一次全登记字面查询请求合批提交；新HEAD的实际CI及查询需独立回执，不能以父HEAD全绿代替。未正式增加历史来源、谱系节点或边。
