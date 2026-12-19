# 天问 R1｜《珞琭子赋注》与《五行精纪》两项受读证据的有限准入准备
2026-12-19；父HEAD 6a5e692a5f118f842528203281f17b461ee87004 / tree aa628a27a76979e87eb54f325fe99d160c0c53e9。精确连续性run50501826495/job155826681959成功；六绑定6/6（实际storage与manifest），写前CI {"in_progress":1,"success":13}。2023来源/403片、222/222、819/581、69未决五P0、core CLOSED。仅非权威待准入材料。
## 1. 前批查重
15ff-r11-jingji-v29-kinship-variant-earth-phase-crosscheck-20261219 PASS，404文件/2023记录、2命中、无截断。实读EXT-TIANWEN-13ZM-NLC2621-WUXING-JINGJI-V33及EXT-TIANWEN-15FF-R11-JINGJI-06857-V29-SPOUSE；前者卷33，后者卷29妻财。既有古籍物件复用，不新增物件计数。旧稿1959印次、21月原页、土行历史分轴与四家注报告均为定向对照。完整语义排重还须核同名同章及全部相关分片，不能以literal PASS代替。
## 2. 本轮直接重取可核读证据
实际打开 https://www.shidianguji.com/zh/book/CADAL01036329/chapter/1lb9wz20psb3z ，返回152行；L29–35明确精算法、21月、约算法与月朔/节气参照。L44李同注按五时之气逐项列旺相死囚休：春木旺、夏火旺、中央土旺、秋金旺、冬水旺；夏土为相。L46昙瑩注明示临官帝旺及休废死囚。两段注家/作用域分立；这支持分别记录季令五态与长生阶段，不证明两套规则完全独立，也不证明《五行精纪》仲夏土旺气就是李同的土相。该读法本次真实取得电子正文，不将先前笔记当作本次目验。1959扫描PDF本次实际打开失败，不能重新取得或截图；仅复用既有目验报告。
实际打开 https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyjan5jp5p7 L207–211、249–253；https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyw6dczgv7 L473–477、546–577；https://zh.wikisource.org/zh-hant/五行精紀 L7571–7576、7611–7613。确认夫位己巳/乙已及本年帮/克的转录差别，父母取用与纳音参照。与此前8条件计算一致，不重复计；尚未目验原叶，不定原字。2621文本污染明确，不能独立按字投票。维基将父母段局部文字串连，故庚午例须参照06857/2621，不能反补未经核验的原字。三入口不算三独立古本。
## 3. 限域纠偏和一项新对照
前轮汇报“任何一种固定十二长生模型”过宽，应限为**本次所测试的申、寅两种顺行模型**不能统一匹配原段表述。李同五态表本轮实际核对，夏土相、中央土旺，说明不能自动把旺气解释为单一帝旺术语或把仲夏土旺视为上述表的逐字一致。此为跨文本语义约束，并非新术式或传承证明。保留季令旺气、十二阶段、具体文本引书层各自坐标。
## 4. 准入准备与下一步
本轮创建两条限域受读候选记录 docs/research/TIANWEN-R1-LUOLUZI-JINGJI-RECEIVED-TEXT-ADMISSION-CANDIDATE-SHARD-20261219.json，仅供后续现有prepare-tianwen-r11-bounded-source-admission.py流程使用；物件均可能复用，若同章范围已覆盖，应互链而非加条。实际查阅既有CHENZHU/YUSHI准入案例、脚本、config及历史重放workflow；现有流程要求固定权威pins、shard/doc SHA、精确query receipt、预检和原子发布，故本轮不伪造config/preflight回执、不改authority、manifest、state或ledger。新query15词待精确HEAD回执。实际增量：一个新语义对照与两条候选结构化整理（后者非两条新增史料），已核对的旧结论不重计；原页不足、全语义查重与准入预检未完成，低于高复杂目标。后续优先领取本次回执并决定互链还是按现有脚本有限准入，避免继续新增零散候选。未决及独立双史纲原样保持。TRANSMISSION_IMPACT=NONE。
