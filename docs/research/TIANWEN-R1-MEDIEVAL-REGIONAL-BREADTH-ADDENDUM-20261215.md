# 天问｜五代至辽金西夏、高丽的历史覆盖补正（候选）

2026-12-15。固定父 HEAD 83bf29ee55a3b017a19254bef60eda41eec3ec9d，tree e00f97a056364e5674a7043f81440732f2cbdbc1。主CI 49566491327仍处Full unittest，13/14成功；连续性49566491330成功。本轮不推进远端分支。上一轮早期机制候选稿继续保留；本稿只补现有五代宋辽金元骨架与双史纲的证据导航，不新增权威数据库，不登记新来源，不作原叶终裁。以下均为固定HEAD既有登记与报告的复用，非本轮重新获取古籍或外部资料。分片SHA与现有manifest匹配。

## 1. 五代：漏刻、时正与时辰标签（共同前史，O05）

《五代会要》卷十〈漏刻〉受读l228–232记后晋天福三年（938）司天台奏改革，百刻十二时，每刻60分，一时8刻20分，时正前后各4刻10分。现有午未报时错置的叙述是制度与标签相位问题，不等于日界改革。名义等分日下，100刻=1440分钟，一刻14.4分钟，8+20/60刻=120分钟，4+10/60刻=60分钟。本轮算术复核：12×(8+20/60)=100；若余24分则100.8刻，若一刻16分而余20分则111刻。不能以算术择定古字。实际水钟误差、地方执行和夜间边界不能从此直接推出。

依据：`EXT-TIANWEN-15FF-R11-WUDAI-HUIYAO-J10-KE-PHASE`；`EXT-TIANWEN-15FF-R11-KUNXUE-JIWEN-J09-KE-RECEPTION`（后出引文/注释非独立938原奏）。分片 d64542a1cf396d4a14e8d5a89d1febdee37d030b。[既有专题](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-WUDAI-HUIYAO-KE-PHASE-AND-NUMERIC-COLLATION-R1.md)。共同前史分别链接两术历法章节，不裁定紫微或八字各自换日，TW-OPEN-0006/0007不结案。

## 2. 辽、高丽：984年《星命总括》题序与外交史（O09/O10/O11）

现有五代宋辽金元稿已记此争议，本项增加具体登记索引，不重计发现。984为题序自署纪年；《辽史》卷10所核983–985段、《高丽史》卷3所核984年段未见题序所称耶律纯受学事件。983征讨准备、984末只奏事与高丽边城/遣宋、985征高丽取消分别记，不拼接成984学术交流。史书未载不能证明事件绝不曾发生；也不能据题序确认十世纪紫微斗数的传授。明初文渊阁与菉竹堂书目九相邻位置对应，可支持目录依存待证假说；册数1/5与后辑三卷不是同维度，不能算作独立古本票。

依据：`EXT-TIANWEN-15CI-LIAOSHI-V10-SHENGZONG`、`EXT-TIANWEN-15CI-GORYEOSA-V3-SEONGJONG`、`EXT-TIANWEN-15CI-NIKH-LIAOSHI-GORYEO-NOTES`、`EXT-TIANWEN-15CI-LUZHUTANG-NA05247-BODY`。分片 db1ef58ca039f4375a640396ef8dcc8bd604617e。[既有专题](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15CI-XINGMING-ZONGKUO-LIAO-GORYEO-AND-CATALOG-ORDER-R1.md)。紫微前史保留归属争议，不建立确定辽丽师承边；八字仅作为相邻星命史背景。

## 3. 西夏：历书与星历的不同对象（O04/O05/O11）

彭向前2018专著书目简介称8085历书覆盖1120–1207，含朔闰、月大小、节气复原，1127年号问题属该研究；包含首尾为88年（1207−1120+1），并非已核逐年历表。赵江红2022《文献》第5期摘要讨论八件星历、X37、8085及九曜行度，提出与百中经/立见历相关的定名判断。历书与星历用途分开，现代摘要非西夏原件，不把八件残卷计为八份独立算法见证，不由九曜推出紫微十四主星。佛经《大集经》T0397 13.0280b08–17的黑白月宿直是相邻技术比较对象，同页二月白月另有九日合翼，不能脱离月份孤立匹配敦煌写卷；不认定西夏历表直接源出佛经。

依据：`EXT-TIANWEN-15FF-R11-TANGUT-PENG-2018-8085-BOOK`、`EXT-TIANWEN-15FF-R11-TANGUT-ZHAO-2022-X37-8085-ABSTRACT`、`EXT-TIANWEN-15FF-R11-DAJIJING-SAT-T0397-0280B`。分片 dafaaeee69f703985d6ae244fb2206c82e51bda7。[既有专题](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-DAJIJING-TANGUT-CALENDAR-BOUNDARY-ADMISSION-R1.md)。西夏列独立区域分支；具体历算复原、古件身份及跨境传递待深研，暂不直接归入两术的规则祖源。

## 4. 金代：禄命书的实体断代与影印归属（BAZI，O07/O09）

国家珍贵古籍名录00693著录金刻《新雕注疏珞琭子三命消息赋》三卷附李燕二卷；00695宋刻三历撮要是另件。1923涵芬楼影印本日本NDL 000007566870却著录宋刊本影印、李全注，龙谷BB21432919作李同。李同/李仝/李全暂保留著录异文。不能把金刻、宋本著录、清影金抄、现代影印都计作独立早期见证，也不能由金刻名录认定注疏首次成于金代。李燕119929受读序l8–45及附书段的年月日胎、干支纳音、食禄与既有六例五虎遁6/6是机制线索；嘉祐四年序的己亥/巳亥及具体底本仍待核。此为已记录复算，非本轮新算六例。四柱日主十神的独立形成证据不能由此替代。

依据：`EXT-TIANWEN-15FF-R11-SDU-ZIHAI-JIN-SANLI`、`EXT-TIANWEN-15FF-R11-NLC-00693-00695-CATALOG`、`EXT-TIANWEN-15FF-R11-NDL-000007566870-LUOLUZI`、`EXT-TIANWEN-15FF-R11-RYUKOKU-BB21432919-LUOLUZI`、`EXT-TIANWEN-15FF-R11-ZHSY000626-LUOLUZI`、`EXT-TIANWEN-15FF-R11-LUOLUZI-119929-PREFACE-LIYAN`。分片 560db07b0dc645d142b926ea155fd6d5ae7a97bf。[既有专题](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-SUNXINGYAN-JIN-LUOLUZI-BOUNDED-ADMISSION-R1.md)。加入八字宋金元书籍传播/实物版本章节，不得新建确定师承关系。

## 5. 高丽：职业实践史与技术史分离（O08/O10/O11）

《高丽史》金之岱传l559–562有善星命老者及二十年后再遇的叙事，1217为从军事年而非问命年；朴尚衷传l270–272有兼通星命、卜人吉凶的史家评价，二者均无可复算命式、干支参照或星曜配置。同史不同传记可支持不同社会实践叙事，不是两件独立古本或实证预测数据。《牧隐集》K4-6003馆目约1698木版，目录3、诗35、文20、附1共59卷26册；诗文合55卷与总卷数不同。尚未获取目标八字诗正文，不将八字题赞自动解释成命式。地域活动证据与技术传递证据分开，两门独立史稿可指向同一既有ID，不重复登记。

依据：`EXT-TIANWEN-15FF-R11-GORYEO-NIKH-KIM-JIDAE-102`、`EXT-TIANWEN-15FF-R11-GORYEO-NIKH-PAK-SANGCHUNG-112`、`EXT-TIANWEN-15FF-R11-GORYEO-AKS-MOKEUN-K4-6003`。分片 6e037e844b1db3e46aa766c4f01f3cff0037aad2。[既有专题](https://github.com/chinaneedM/ziwei-bazi-model/blob/83bf29ee55a3b017a19254bef60eda41eec3ec9d/docs/research/TIANWEN-15FF-R11-GORYEO-XINGMING-BIOGRAPHIES-BOUNDED-ADMISSION-R1.md)。

## 回接与退出条件

五组区域性证据综合；其中辽丽为旧稿已涉及的补索引，不计新史料。五代、西夏为共同前史；金刻为八字独立文献史；高丽为社会传播史，不能分别推断两门术式已经成型。复用120格总论及414格跨轴导航；不将上述细分当作新完成率分母。魏晋南北朝尚未完成本轮拟定补证，列下一波，优先核具体受读史传和历法/星占文献的时间与术式界限。现有六权威、69 OPEN（5 P0）、2023来源/403分片、222矩阵、819/581图谱、核心CLOSED保持。无新外部检索、古籍原图、全库新源查重；候选稿不代替正式发布。父提交全部必要检查通过后重新核HEAD，先归档早期机制候选，再整合本稿及综合审计，检查是否与已有正文重复；不覆盖并发修改。
