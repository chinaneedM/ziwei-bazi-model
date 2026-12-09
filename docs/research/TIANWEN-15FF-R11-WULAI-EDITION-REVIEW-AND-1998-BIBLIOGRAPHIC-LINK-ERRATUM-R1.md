# 15FF-R11｜吴莱文集版本复审及1998年历法论文辅助链接勘误候选
2026-12-09，开始基线3c7de2e14417bb677bdfa6170df7d78313c764a9 / 1bbd04217fd1ae4a7ed584caaf8a93b2e66ec099；写入前发现HEAD更新为 c556a0b2cc8eb01adece607bfcf9ee656e8b09fe / 6b6f987f4e77d857d58d90e68a99fff2e69cda93，父为原基线，实际commit diff仅 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 新增用户确认的四项目持续复审与迭代R1，已读全文变更、重新核对绑定和门禁，不覆盖该政策。五非ledger权威、storage/view、正式状态1.1679.0及NEXT不变；本会话此前已读R2启动边界与完整NEXT，沿用不变的内容。1830来源/366分片，Matrix222/222、graph819/581、63 OPEN五P0（0001/0002 BLOCKED_SOURCE_ACCESS，0005/0006/0007 OPEN），核心CLOSED。原基线18项17成功，main48336727478在途；新基线18项17成功，main48339165723在途；精确HEAD continuity48339165908/job148428492113成功，实际SHARDED bootstrap f58b7408e519eb857c33460e7a159c7ba9423b1f/5057609 bytes、registry1830/366、parent63保持、63风险/26 R2 tests PASS；未在聊天端全片重建。开放PR原基线#367本分支、#51/#30 main，不操作。
## 1. 全库回执与既有证据纠偏
实际新HEAD的重放回执：
```json
{
  "query_id": "15ff-r11-wulai-songlian-baibian-dependency-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JOSEON-QIANYUAN-FIVE-ADMISSION-20261209",
  "request_blob_sha": "95395fe00d5d830b9215d5700e68a6ad78159e0e",
  "registry_manifest_blob_sha": "2fc19f3a210a530d403c83783a213c79539a1b9e",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 367,
  "records": 1830,
  "matching_files": 2,
  "per_term_matching_files": {
    "12403": 0,
    "237959": 0,
    "1077932": 0,
    "3205247": 0,
    "王氏範圍要訣後序": 1,
    "王氏范围要诀后序": 0,
    "淵穎吳先生集": 0,
    "淵頴呉先生集": 0,
    "渊颖吴先生集": 0,
    "吳萊": 1,
    "吴莱": 0,
    "吳士諤": 0,
    "稗編卷六十二": 0,
    "稗编卷六十二": 0,
    "荊川稗編": 0,
    "08047": 0,
    "BB06211724": 0,
    "BB06061734": 0,
    "SBCK248": 0,
    "1jidxlfgzwdo2": 0,
    "ART001942876": 1,
    "사여(四餘)의 중국 전래": 0,
    "NCL-10926": 0,
    "論三命五星所自": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "ART001942876"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SONGYUAN-KOREAN-SOURCE-SHARD-R1.json",
      "blob_sha": "6c2d58323c461836ca405b14b574d6783a2bfb3a",
      "terms": [
        "王氏範圍要訣後序",
        "吳萊"
      ]
    }
  ],
  "truncated": false
}
```
实际读取EXT-TIANWEN-15FF-R11-WU-LAI-HY0857-FANWEI及对应准入说明，12月6日已有吴莱序受读，已记十二星/十一星异读与2+5+4=11、李虚中年月日時的元人回顾和婆罗门归因；前轮同文复核不得当新原始材料。图谱检索已有宋濂批评者节点PERSON-SONG-LIAN-LUMING-CRITIQUE（BAZI），未见以吴莱姓名/常用ID命中的节点或直接相关边；非穷尽同义查重。师生/编辑关系不是术式传承。保持图谱不改。前轮四余论文ID命中根registry并非已经独立登记该篇，见下。
## 2. 两个错误的辅助书目链接（已验证缺陷，正式权威修复待门禁）
对象根registry blob ea2ab50479450c39ce3fc7a00ea91cd713bf4a60、source_id EXT-LEE-JING-KYUJANGGAK-SHOUSHI-LICHENG-1998，title《朝鮮奎章閣本的〈授時曆立成〉》，李銀姬、景冰，《中國科技史料》19(2),1998,73–77。字段 bibliographic_witness_urls 的两个实际值：
- https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001942876 ：本轮实际读l23–41，2014年《사여(四餘)의 중국 전래와 동서 천문학의 교류》，한국과학사학회지36(3):391–422，이은희、한영호、강민정；不同题名、作者组合、年份和页码。
- https://m.riss.kr/search/detail/DetailView.do?control_no=bea836e445ff951f47de9c1710b0298d&p_mat_type=1a0202e37d52c72d ：本轮实际读l88–141，2012年《조선 초 간행의 교식가령(交食假令) 연구》，이은희、한영호，34(1):35–70；同样非1998目标论文。
两链接不能作为1998目标论文的直接书目佐证，立即在本批明确停用。**不是否定1998论文存在或旧官方摘要回执。** 目标官方URL https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/5c4276d953bd47ca2679c70209d179cf 本轮访问失败，旧11W官方记录保留；期刊另一论文参考文献7（https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/87b40b61164b8c11dd28d11c2d09e4e4 搜索所示）明确引李银姬、景冰1998(2):73–77，仅作为二级引文补强，不替换成新的原文链接。实际Matrix rows和graph nodes按精确source ID查询无匹配；仍需查台账、其他文档及root manifest绑定，不能据此断无依赖。纠错候选：只在受控预检中移除/隔离上述两个错误辅助URL，保留原版本与回执，明确各自真实文章、改正quality_notes中KCI/RISS直接书目佐证的描述，必要时添加经过验证的二级引用并保留证据类型；重建root SHA、manifest root绑定、view及适用checkpoint/台账和query，验证父版本及正式发布合同。未取得正确1998 KCI/RISS条目，不填猜测URL。此为明确勘误记录，并非已经修改正式根registry；不虚增已修复45项数、不降级或结案G893、不得利用两错误链接为原论文投票。2014四余研究本身可单独候选，需纠正错绑后再查重和入库，2012论文不因错绑而自动登记。
## 3. 早期文集实物线索由二级目录提升为官方名录影像证据
本轮实际看国家图书馆《第六批国家珍贵古籍名录》PDF第16数字页（印13，零基15），https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/202102/P020210226596285772201.pdf#page=16 ，目验12403号吴莱《渊颖吴先生集》十二卷、附录一卷、元末刻本、国家图书馆。这里目验的是现代官方名录印页而非元刻卷12原叶；前轮仅二级目录定位，今获官方原生确认，无字节哈希。
另实际看第二组名录 https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/201412/U020141217513656781431.pdf#page=198 ，第198数字页（印196，零基197），08988–08991，明嘉靖元年（1522）刻本，吉林省图书馆、吉林大学图书馆、东北师范大学图书馆、四川省图书馆。实际看另一名录 https://guji.library.hb.cn/gywm/gjzggjml/202401/P020240123412781272352.pdf#page=326 ，第326数字页（印323，零基325），05761–05763，同年刻本，山东省图书馆、广东省立中山图书馆、郑州大学图书馆。文本提取书坊人名祝銮/祝釐有差异，影像未足以裁定细微字形，不擅定异文、不同印版或不同人。合计7个1522馆藏条与1个元末条，不能作8个独立古文见证。目录原页未授权古籍原字。第三方称至正十二年宋璲刻本及现代说明1366编成，仍是线索，不将两个年代混成唯一首刊日期；家属跋所述父殁二十六年不是独立明示刊年。
## 4. 传文异读及编辑关系
实际复开HY0857 l5–10，李弼乾起首十二星、后定义十一星；实际复开《荆川稗编》SK1989 https://www.shidianguji.com/book/SK1989/chapter/1l9o0xtyystuz l5–6，起首十一星、定义十一星。四部丛刊CTP https://ctext.org/wiki.pl?chapter=204802&if=gb&remap=gb 搜索第9段十一星，直开失败；不算直接原页。稗编受读另见帝居，HY0857帝车；同一作品的编纂及转录差分，非另一个作者证言。前轮已记大部差异，本轮新增直接SK1989入口，11/12数目原字依旧未决。实际复开SBCK248目录 https://www.shidianguji.com/zh/book/SBCK248/chapter/1jidxlfgzwdo2 l317–344，家属跋、宋濂选编和未刊稿件的描述相互吻合；HY0857目录另一页面搜索1krd63rjhckkl有同跋，不当独立家属陈述。四部丛刊卷12检索目标古叶未成功；NLC511-023031404017635-22832《范德机诗集_渊颖吴先生文集》PDF第71数字页提取层l8179–8214明确目录/跋但多错识，https://upload.wikimedia.org/wikipedia/commons/c/c4/NLC511-023031404017635-22832_%E8%8C%83%E5%BE%B7%E6%A9%9F%E8%A9%A9%E9%9B%86_%E6%B7%B5%E7%A9%8E%E5%90%B3%E5%85%88%E7%94%9F%E6%96%87%E9%9B%86.pdf#page=71 ，零基70、71截图均失败，不声称目标影像已核，不把乱码当版本异文。
## 5. 本轮结算与后续
复审触发：查重命中、原有外链身份不符、新官方图像可得、当前R1新增持续复审规范。两条错链同一根元数据缺陷算一项实质复审（两条定位已完成，正式修复待预检），官方元末及1522目录两组（实际印页复核完成，正式来源待查重），SK1989限定传文新入口一组（需去重）；家属跋及11/12原有结论不重复计数。合计四组潜在实质增量，其中新正式来源0、已正式修复缺陷0。未达高复杂度5–10目标；并行核查独立名录与错链作为纠偏，不再重复查同一晚期转录。因原书影像受阻，仍未取得直接宋元日干术式或早期紫微独立安星原叶。下轮首查精确回执并优先实现根registry辅助链接修复的最小只读预检，按原事务验收，不因复审阻塞其他独立主线；合格目录/编辑证据再合批准入；保持五P0/63未决，core CLOSED，transmission_impact=NONE。实际有效耗时未知。未开始正式论文、购买或预测实验。
