# 15FF-R11｜朝鲜《紫微斗數方書》卷首安身命、相貌宫及定时法直接预览（2026-12-03）

基线 b213af028da88c097f76ac4bf87fde2b27fa21a8 / tree e03cafab184419188f68402bad3bd0ca5f532be1；[精确HEAD连续性46915444606](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/46915444606) success，全部21项Actions success，相关开放PR0。R2六权威绑定6/6，五P0完整复核，state1.1624.0。既有方書物件、原PDF取证和原字记录复用 [BATCH-12-Z](ZIWEI-KOREA-CNTS-ZIWEIDOUSHUFANGSHU-DIRECT-LATE-ZI-COLLATION-R1.json)，本轮不是再取得该PDF全本。无新正式来源准入。

## 1. 新取得的有限原影

[Commons书目](https://commons.wikimedia.org/wiki/File:CNTS-00047996572_紫微斗數方書.pdf) 实读：CNTS-00047996572、master_bib_no 21581878、KOL200100663，2卷1册，153幅，75,687,209 bytes，与旧取证对象一致；站列SHA1 0ecf0cdc7ae9a2e0d427501bb0fdef901a851a0a，未本轮重新下载/哈希验证。通过其页面导航实际点击并目验500×785像素第2–6幅，以下链接为可重放图页导航（点击500px预览）。

- [第2幅](https://commons.wikimedia.org/w/index.php?page=2&title=File:CNTS-00047996572_紫微斗數方書.pdf)：父生定时法，父生不合改看母生；十二时支初/中/末三组干名对，及下方另一项定时法。带2001.11.22印迹，不当作古抄年代。
- [第3幅](https://commons.wikimedia.org/w/index.php?page=3&title=File:CNTS-00047996572_紫微斗數方書.pdf)：内题紫微斗數方書上，北斗諸星栏依次见紫微、貪狼、巨門、祿存、文曲、廉貞、武曲、破軍，左輔右弼上方见助字；南斗諸星从天府起；庙/陷/平为另栏。末尾另有定時歌。
- [第4幅](https://commons.wikimedia.org/w/index.php?page=4&title=File:CNTS-00047996572_紫微斗數方書.pdf)：承接天機、天相、天梁、天同、七殺、文昌、魁鉞、火铃、羊陀及日月、化禄等栏，羊陀与日月附近见北斗所属小注；栏题与小注不混作固定安星组，细字未裁。
- [第5幅](https://commons.wikimedia.org/w/index.php?page=5&title=File:CNTS-00047996572_紫微斗數方書.pdf)：化权科忌及天马红喜、空劫、刑姚、虚等栏，星垣正論，安身命法，定十二宫法。安身命文字明示寅起正月、到生月、逆数生时安命、顺数生时安身；男女相同。
- [第6幅](https://commons.wikimedia.org/w/index.php?page=6&title=File:CNTS-00047996572_紫微斗數方書.pdf)：十二宫次序续完，定五行局法及月建五组、纳音对照、安紫微横看三栏初段；末宫字面相貌宮。安紫微横表尚未连续取得后续幅，禁止将这三栏冒称五局全表。预览不是native逐字校勘；没有新图像hash或古抄年代裁定。未把五幅当作五份独立古本。

## 2. 术式分轴及机械控制

以子=0、寅=2、普通月序m=1..12、时支h=0..11。第5幅按宫逐步顺数生月再反向/正向逐步数时支，与现行 natal.py 的月锚 m+1、命=m+1-h、身=m+1+h（模12）相容。实际工具枚举144组普通月时输入，逐宫公式与现行表达各144/144一致；命身相距0、2、4、6、8、10各24组。此为同义规则的算术复现，不是144个原古籍命例；不推闰月、晚子或真太阳时等输入政策。第6幅月建五组与 registries.py 年干起寅表相容，命宫干支纳音定局路径相容；未逐项复核纳音小字或安紫微全表，不声称完整算法复算。

十二宫按第5–6幅逆序列为命、兄弟、妻、子息、財帛、疾厄、遷移、奴僕、官祿、田宅、福德、相貌。现行 registries.py 的PALACE_DESIGNATIONS 顺序在前11项经夫妻/妻、子女/子息等名称归一后同位，但末位为父母。记录为**同位不同名称／职能待核**，不能以相对位置相同即裁为相貌=父母。第3幅的北斗正星栏含现代辅星禄存和文曲，现行 main_stars.py 六/八组却是布星生成序列，两者分类参照不同；不得把星官归属表当主星布星顺序。

## 3. 父母生年定时法的36格控制

第2幅右至左12支、初中末三列的可辨干对，以甲乙=0、丙丁=1、戊己=2、庚辛=3、壬癸=4 编码（此为相邻干对，非五虎遁甲己等配对）：
```
初 0 3 1 4 2 0 3 1 4 2 0 3
中 1 4 2 0 3 1 4 2 0 3 1 4
末 2 0 3 1 4 2 0 3 1 4 2 0
```
令h为子起时支，t为初中末0/1/2，则 q=(3h+t) mod5。实算 36/36；五对分别对应 8/7/7/7/7 个时段，给定一干对并不能唯一确定出生时段。原页未明初中末具体分钟区间，亦无独立经验检验；不将此历史反推术式作为现代校时或出生时刻的事实判定，不替代已知时间输入，且不同于第5幅的以给定生时安身命。下方甲己等五组定时另列，不与此表合并，夜半规则含义另待核。

## 4. 《紫微斗數補遺》物件及访问边界

复用既有史纲C9A 23线索。本轮实际查 [韩国学资料综合平台](https://kdp.aks.ac.kr/search/list?pageIndex=1&pageUnit=20&q=DIR1_NAME%E2%80%A0%EC%97%B0%EA%B5%AC%EC%84%B1%EA%B3%BC%24query%E2%80%A0%EB%AF%B8%EB%91%90&secId=%EC%97%B0%EA%B5%AC%EC%84%B1%EA%B3%BC&sortOrder=desc) 书目，及[韩国学资料门户](https://kostma.aks.ac.kr/dataSearch/dataSearchList.aspx?cateQ=jsk&curPage=312&fq=com_%EC%9C%A0%ED%98%95%EB%B6%84%EB%A5%98_fct:%EA%B3%A0%EC%84%9C-%EC%97%AD%EC%82%AC%EC%84%9C&pageSize=20&query=&sType=&sort=aks_%EA%B8%B0%EB%B3%B8_%EC%9E%91%EC%84%B1%EC%8B%9C%EA%B8%B0_s) l158–161 同一馆号的书目层和v1分册层 UCI。实际点击书目[000](https://kostma.aks.ac.kr/inspection/getImageData.aspx?dataUCI=G002+JSK+ARCHIVE-kh2_je_a_vsu_C9A%5E23_000)与分册[001](https://kostma.aks.ac.kr/inspection/getImageData.aspx?dataUCI=G002+JSK+ARCHIVE-kh2_je_a_vsu_C9A%5E23_001)，均未返回图像；馆目详情链接只返回图书馆首页。不是两个独立抄本，抄年、书内陈抟署名和术式均未证。该候选访问边界保留，未完成全库查重，未新增正式来源。

## 5. 结论与续接

本轮复用已登记物件，新增限定直接预览与机械条件控制，不重新统计独立古本，不改变证据原有等级，暂不改Matrix/谱系/运行时。TW-OPEN-0006晚子时旧124–125幅裁定不变；TW-OPEN-0013/0059仍未证，全部60 OPEN含5P0保留。1630正式来源/314片、222/222、819/581、core CLOSED。transmission_impact=NONE。NEXT优先方書后续完整五局紫微表和相貌宫正文的实际原页，取得后再比较具体规则；补遺不循环重试同一失败入口。 
