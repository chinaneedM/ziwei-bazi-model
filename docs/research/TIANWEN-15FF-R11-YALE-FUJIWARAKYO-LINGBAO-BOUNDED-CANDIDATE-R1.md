# 天问15FF-R11｜耶鲁喃文、藤原京木简、南斗灯仪三专题合批候选
2026-12-20。父HEAD 5a9b2baaa4908bb686298df78aac2293da897ce7 / tree 97135e7f5cf50107e9678cf5cb7ed222d80247ad，8737 entries未截断；精确continuity run50522218511/job155889898213 success，实际日志SHARDED PASS，逻辑ledger 6646d96b124943fa2ecfbfb2a467cd2f6c4d6432／5758917 bytes，2027来源/406片、69 OPEN五P0、222/222、819/581、core CLOSED。父13成功、主CI运行。六绑定、完整NEXT及全部风险不变。本批为此前已有独立候选的合批准备，并有橿原市官方考古报告新补证；不是正式准入。

## 1. 实质新证据：藤原京木简的考古档案
实际读[橿原市2021年度文化财调查年报](https://sitereports.nabunken.go.jp/files/attach/55/55499/132631_1_%E6%A9%BF%E5%8E%9F%E5%B8%82%E6%96%87%E5%8C%96%E8%B2%A1%E8%AA%BF%E6%9F%BB%E5%B9%B4%E5%A0%B1.pdf#page=35)文本l1407–1454、1489、1537–1542。报告由市文化财保存活用课2023-03-31发行，印页32、33：该短册木简1993-10-05发掘，2022-03-29指定为市有形文化财（考古资料），飞鸟时代，20.5×3.2×0.3cm，现藏历史に憩う橿原市博物館。报告释为庆云2年（705）三月十一日题记，方位禁忌与宫仕择日；照片57保存处理前正背面，照片58保存处理后正背面。实际尝试PDF截图零基34、35均无法访问，容器下载DNS失败，未获照片或原文件hash，不声称目验木简原字。另实读[橿原市指定文化财列表](https://www.city.kashihara.nara.jp/soshiki/1058/gyomu/3/5/3693.html)，同一馆藏与指定日期互证。[2022年4月市广报PDF](https://www.city.kashihara.nara.jp/material/files/group/4/kouhou202204.pdf#page=26)仅搜索摘要出现三月一日，与馆库、2023年报三月十一日不同；未读该PDF正文或版面，不判错误来源，以正式指定报告和数据库为工作读法，保留校勘问题。另[木简学会第16号目录](https://mokkangakkai.jimdofree.com/%E6%9C%A8%E7%B0%A1%E7%A0%94%E7%A9%B6-pdf%E5%85%AC%E9%96%8B/) l1046–1063 确认露口真广、桥本义则〈奈良・藤原京跡右京九条四坊〉1994年p40起；数据库目标p42(2)；学会链接90176直开失败，未读初刊版面。另同遗构SD01 [MK016042000001](https://mokkanko.nabunken.go.jp/ja/MK016042000001) 搜索结果为呪符、不同尺寸与内容，未将其混同占卜木简或扩充本批对象。
与前轮[木简及宫崎顺子论文](TIANWEN-R1-FUJIWARAKYO-705-YOUNIAN-DUNHUANG-P2830-CANDIDATE-20261220.md)结合，新增的是同一古物的考古指定档案、出土日期、照片定位，不是第二件古物、原字认证或直接紫微/八字术式。宫崎论文见《東方宗教》85（1995）pp41–63的后出论文引文著录，JST PDF目标印页60–61（旧轮实际截图），不当作另一古物。前史意义是隋唐游年知识跨地域使用的实证位置，不能确认与某一敦煌卷直接抄承。

## 2. 合批范围（来源记录不等于独立古物）
- 耶鲁MS1728：1条书目级，限b.8 f.56馆目所见双题名及Nôm，未知确切抄年与原始汉喃题字、实际安星；见[馆藏候选与查重回执](TIANWEN-R1-YALE-DURAND-MS1728-ZIWEI-NOM-CATALOGUE-CANDIDATE-20261220.md)。第三方Drive未核正文，不入批。
- 藤原京：3条，官方木简库释文（RECEIVED_TEXT_VERIFIED）、橿原市年报（BIBLIOGRAPHIC_METADATA_ONLY，限文物身份）、宫崎论文（RECEIVED_TEXT_VERIFIED，限学者排印与比较）。同一木简的不同来源职责，不能按三件古物投票。P.2830馆目和AI解说不入本批，旧陈于柱等沿用。
- 1432《大成金书》：台湾09195、哈佛DRS53689489分别2条馆目，未证同版、同册或目标叶；识典HY1612传文1条，独立于书目级物件身份，不能把电子传文回投1432；见[候选及回执](TIANWEN-R1-1432-JIDU-DACHENG-NANDOU-SHENZHU-COORDINATES-CANDIDATE-20261220.md)。
- 《灵宝领教济度金书》卷137：1条电子传文，巳亥工作校读与三字段作用域；元明增补层，未证具体篇章年代及原叶；见[专题及回执](TIANWEN-R1-LINGBAO-V137-NANDOU-BRANCH-REGION-SEASON-CANDIDATE-20261220.md)。不以同文认两件独立早期古本。建生配支的确切输入、与身主关系仍待证。
合计8条候选（4条书目级、4条受读级），不增加传承图边或历史原字权威，均无运行时影响。

## 3. 查重与下一步
原各候选实际全库回执已存前述报告：Yale 17词零命中（当时2026），藤原京20词零命中（2027），大成金书20词零命中（2027），灵宝卷137两处6741命中均为无关SHA256内部串。当前合批重发24词固定请求，将身份号、核心题名及新橿原年报编号纳入同一checkpoint/manifest，先领取精确回执，逐项消歧，继而以现有只读预检/原子提交合同处理；不得仅据字面零命中宣称全历史无语义重复。前轮实际读两史纲、双史覆盖、旧专题及精确tree，已登记同类星神/游年等不重复计。新年报身份尚待此次全库查询。
宋元日干独立术式搜索仍命中既有《四库总目》《三命通会》《渊海子平》传文，未取得《寸金易鉴》原书或新的独立早期实操。未再分析重复PDF，保持独立史稿前一轮增订。实际新研究1项（考古官方指定档案补证）；8条仅待准入，不等于8项新发现。新正式来源0；本轮未达到常规研究量，优先合批减少多轮准入重复，再回早期术式主线。TRANSMISSION_IMPACT=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: eight bounded catalogue/received-text records only upon admission; 2035 sources/407 shards, 69 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Yale Nom locator, Fujiwarakyo tablet and official archaeology/modern comparison, Ming ritual catalogues and branch-region-season parallels. No original glyph authority, ancient Ziwei placement, day-master procedure or direct lineage. Preserve all NEXT.

## 正式准入后独立验收回执（2026-12-20）
HEAD 4cac44426e21a448bf94b0db67746ef5337288db / tree 9939bda8b97a6efd6f9e59821bce6bb439a6d5ab，实际连续性run50523212314/job155892959273 success，SHARDED逻辑ledger 5515cee79e800f4f902aa112b58dd27f4cab095d／5775937 bytes，父69事项完整保留，2035来源/407片，R2 PASS（6752 bytes）。post-admission query request 8a285f49c2b2c1471f6df45f861c37ea31834f1b、manifest b52aec96c319292ddc6046c6db03bba07fa3dea9，408文件2035记录、1命中为本批正式分片、未截断，符合预期。精确push三页252项，状态{"queued":41,"in_progress":6,"success":205}，source-photo-d14 run50523213636/job155892962323 外部urlopen timeout，已仅重跑失败任务；截至本次该run状态[{"status":"queued","conclusion":null}]。未全量验收，不改变证据等级、69 OPEN五P0、完整NEXT、222/222、819/581或CLOSED。此回执与下一非权威研究候选同事务保存，不新增正式来源或改动工作流。
