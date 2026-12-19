# 天问15FF-R11｜胡炳文《竹间诗序》外部受读证据的有限准入预检
2026-12-20。精确父HEAD 9bdde618595e82ae0082fc53ebf90e85fb265dc7 / tree 9c5ca213d59f41ee4afb8df3b0a191d9034c51ca；8718项未截断。continuity 50509833909/job155851434497 success，SHARDED bootstrap PASS（逻辑台账3c89c03578a3ed38e2b004f0a58f225fed9937a7 / 5707902 bytes）；最近检查13成功、clean-training-system在途，无失败，无相关开放PR。五物理权威绑定实树一致、逻辑台账依CI核对，五P0保留。同会话沿用不变NEXT，不以view预览替代全文；未在聊天端独立重建台账。此次只读预检，非正式准入。
## 1. 实读范围及版本边界
本轮实际打开[四库系卷三](https://zh.wikisource.org/zh-hant/雲峯集_(四庫全書本)/卷3)及[CTEXT卷三段27](https://ctext.org/wiki.pl?chapter=560122&if=en)，核得日干中心、月气为上和见官伤官的文学比拟；两电子入口不独立计票。同书北大CADAL02039147目录本轮可见篇目，正文未重新取得。前批四篇候选（12-18胡炳文日干、CADAL及林昺、版本控制，12-19故宫1507/1508著录及docs/research/TIANWEN-R1-HU-BINGWEN-EXTERNAL-WITNESS-ADMISSION-BOUNDARY-20261219.md）互链；原集散佚、明代重编及1507/1508书目差异原样保留。现代电子传文不能证明元代原字或具体成文年月；未获独立宋元原叶、完整命例或直接师承。既有候选分片docs/research/TIANWEN-R1-HU-BINGWEN-EXTERNAL-WITNESS-CANDIDATE-SHARD-20261219.json保留为历史草稿，不重复送入正式registry。
## 2. 精确查询及语义边界
query 15ff-r11-hu-bingwen-external-witness-boundary-20261219 / request 22f6b2b9b468b1feb9769e315561b82cfbdb86eb，404文件/2023正式记录，1命中，无截断。胡炳文、汪孔昭、两篇名写法、两关键短句、书名及CADAL对象均零命中；唯一命中EXT-TIANWEN-15FF-R11-ZHIDAOLU-J33NB277，实读既有袾宏分片与研究报告，属明末另一作者另一篇，不能代替本篇。前置tree筛BINGWEN/YUNFENG/ZHUJIAN/KONGZHAO、史纲和覆盖及历次同题候选互链。本次将一篇同一受读范围归并为一条，未全面排除所有无题名的历史引用；仅启动只读工程预检，正式发布前仍须复核剩余语义门禁、当前精确CI及候选delta。未以零命中宣称新增古本。
## 3. 只读预检计划
复用现行prepare-tianwen-r11-bounded-source-admission.py和已有read-only current-preflight workflow；新case固定六pins、文档与shard blob及实际CI receipt，只允许一条RECEIVED_TEXT_VERIFIED，不裁历史年代、原字或规则。保留全部权威和NEXT，不新增风险、不增图谱边、不改软件、不给workflow写权限、不伪造候选或发布回执。预检成功也不等于发布。新查到《二十四气论》不同署名另存候选，不混入本case或改变当前query。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: one bounded Hu Bingwen Zhujian Shixu external received-text locus only upon admission; 2024 sources/404 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Yuan author attribution, later transmission/recompilation, calendar-qi terminology and literary analogy limits retained. No physical glyph or exact composition-year authority, actual rule replay, direct lineage, prediction or runtime change. Preserve all NEXT.
