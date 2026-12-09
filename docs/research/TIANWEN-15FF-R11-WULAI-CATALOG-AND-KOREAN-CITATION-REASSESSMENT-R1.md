# 15FF-R11｜吴莱版本名录五项合批候选及1998年引证前向更正
2026-12-09；固定起点 c92238b5bb82d6f3fc7451547084090fbb032f17 / 254a6f9dc144458eaa875f47ca99bb45d4bc3546。本轮只准备受限来源准入，未改变六权威、storage、view、正式state 1.1679.0；1830来源/366分片、Matrix222/222、graph819/581、63 OPEN五P0、核心CLOSED。上轮同会话已核六绑定及22分片目录，父提交仅增候选研究文档和query；本轮精确HEAD continuity48340918894/job148434801345成功，实读日志SHARDED bootstrap f58b7408e519eb857c33460e7a159c7ba9423b1f/5057609 bytes、parent63保留、view6938字节，registry query见下。全套Action未宣称完成。五P0不变，0001/0002 blocked、0005/0006/0007 open。既有R1持续复审规定用于实际反证和纠错。
## 1. 反向更正：旧辅助URL确实具有二级引证价值，不应隔离删除
此前两份候选文档（WULAI-EDITION-REVIEW-AND-1998-BIBLIOGRAPHIC-LINK-ERRATUM、LEE-BIBLIOGRAPHIC-ERRATUM-PREFLIGHT-AND-WULAI-QUERY-REVIEW）正确识别两个URL的文章身份不同于1998原文，但由此提出删除旧辅助URL的修复候选过度推断。根registry实际字段名 bibliographic_witness_urls（而非原文URLs），provider只称 bibliographic corroboration，未宣称二者为1998原文。**撤回删除候选，保留原值及原11W证据等级；不改根registry。** 当前证据：
- KCI ART001942876 旧 landing 直开失败，但其检索快照实际列参考文献5，作者李銀姬景冰、目标1998题名、19(2)及起页73；再直接打开同一KCI记录的 https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001942876 ，l36–71核2014四余论文题名、作者、页码、摘要。该直接页参考文献列表折叠未展开，不能冒充直接读取参考文献5；保留索引证据级别。
- RISS旧 https://m.riss.kr/search/detail/DetailView.do?control_no=bea836e445ff951f47de9c1710b0298d&p_mat_type=1a0202e37d52c72d 检索快照确列参考5李銀姬1998目标题名、2:73–77；本轮直开浏览器确认屏障，不绕过。其论文身份由 https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001656319 l36–66,174–178 独立确认。作者组合缺失于RISS引文不否定另有共同作者；不升为目标原文。
- https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/87b40b61164b8c11dd28d11c2d09e4e4 实际直读l83与129，后出论文参考7完整记李银姬、景冰1998(2):73–77并明确奎章阁藏书。另台师大论文《李朝世宗時期的朝鮮算學》NCL检索摘录 https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?o=dnclcdr&s=id%3D%22090NTNU0479026%22.&searchmode=basic 显示同一完整引文，直开验证码阻挡；仅索引佐证。1998原官方UUID本轮仍直开失败，不改旧11W摘要回执、不冒称全文或G893原叶。
前向修订结论：应区分目标论文直接书目/摘要、引用论文直接摘要、引用论文参考文献索引。现有根记录的辅助佐证定位成立；无必须进行的根权威修复，原先“三字段修复”预检候选停止，不新增已修复缺陷计数。不撤销前轮对文章身份的核实。G893既有直接控制5/6、最终历史裁决0/6、exact print year未决，保持。
## 2. 全库查重回执
```json
{
  "query_id": "15ff-r11-lee-erratum-preflight-and-wulai-catalog-20261209",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-JOSEON-QIANYUAN-FIVE-ADMISSION-20261209",
  "request_blob_sha": "49378758a6a493d1b0c8bd753d31bee8452e41e6",
  "registry_manifest_blob_sha": "2fc19f3a210a530d403c83783a213c79539a1b9e",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 367,
  "records": 1830,
  "matching_files": 7,
  "per_term_matching_files": {
    "3078148": 0,
    "3292048": 0,
    "ART001942876": 1,
    "ART001656319": 0,
    "NODE09072416": 0,
    "bea836e445ff951f47de9c1710b0298d": 1,
    "87b40b61164b8c11dd28d11c2d09e4e4": 0,
    "abb8fa2789fce632c85d2949c297615a": 0,
    "GK00892_00": 2,
    "奎貴892": 1,
    "奎20981": 1,
    "P020210226596285772201": 0,
    "U020141217513656781431": 0,
    "P020240123412781272352": 1,
    "王氏範圍要訣後序": 1,
    "王氏范围要诀后序": 0,
    "1l9o0xtyystuz": 0,
    "10.29933/SHSS.201105.0005": 1,
    "shixingji.club/library/ziweidoushujielan": 1,
    "changxianyi.com/guji/ziwei/": 0,
    "사여(四餘)의 중국 전래와 동서 천문학의 교류": 0,
    "조선 초 간행의 교식가령": 0
  },
  "hits": [
    {
      "path": "docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json",
      "blob_sha": "ea2ab50479450c39ce3fc7a00ea91cd713bf4a60",
      "terms": [
        "ART001942876",
        "bea836e445ff951f47de9c1710b0298d",
        "奎20981"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13TY-GK00892-FIRSTPARTY-CATALOG-SOURCE-SHARD-R1.json",
      "blob_sha": "144a142d82f7deec6d9c45c1fb4ff6afcd7f84d0",
      "terms": [
        "GK00892_00",
        "奎貴892"
      ]
    },
    {
      "path": "docs/research/TIANWEN-13UC-G892-DIRECT-ORIGINAL-SOURCE-SHARD-R1.json",
      "blob_sha": "5c4ffe1208ab932d653994ddc8f35be5bf5569c6",
      "terms": [
        "GK00892_00"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-ZIPING-YISHU-SOURCE-SHARD-R1.json",
      "blob_sha": "1e8a856ebcc25e95c8c0e4b6c6088ca2bf877881",
      "terms": [
        "P020240123412781272352"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-SONGYUAN-KOREAN-SOURCE-SHARD-R1.json",
      "blob_sha": "6c2d58323c461836ca405b14b574d6783a2bfb3a",
      "terms": [
        "王氏範圍要訣後序"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-MODERN-ZIPING-CHRONOLOGY-SOURCE-SHARD-R1.json",
      "blob_sha": "c1e518b3d334816050911a184102a94542409e8a",
      "terms": [
        "10.29933/SHSS.201105.0005"
      ]
    },
    {
      "path": "docs/research/TIANWEN-15FF-R11-ORIGIN-HISTORIOGRAPHY-AND-JIELAN-CANDIDATE-SHARD-R1.json",
      "blob_sha": "6d8a11907b49c25b925957820e68c9d1380b3fd1",
      "terms": [
        "shixingji.club/library/ziweidoushujielan"
      ]
    }
  ],
  "truncated": false
}
```
逐项命中内容复核：13TY已正式登记G892第一方目录（奎貴892、46張、甲寅字、M/F66-1-1-A）；13UC既有022b、046a直接图像阅读证据且其registry仅书目边界。本轮复用，不重复登记。13TY目录至正八年/1316不合与13UC至正六年序不同，不能据此定存世印本年代。既有G893 root另列奎20981，不合并。张新智2011 DOI已在MODERN-ZIPING-CHRONOLOGY分片，现代《斗数捷览》亦在ORIGIN-HISTORIOGRAPHY分片，不重复。吴莱序HY0857已登记，现仅添加馆藏条目，不把目录当独立古文票。08990早一轮查询假命中已辨为无关摘要SHA；第二批名录同URL在ZIPING-YISHU分片仅印215的04655，非印323吴莱三条。本查询的两个韩文论文标题、独立KCI 2012 ID等无命中，2014 ID及RISS控制号仅命中旧1998根记录的辅助引证，不是两篇独立书目记录。字面查重不是全语义无命中。
## 3. 五项有限候选的实际证据
A. 2014四余论文KCI ART001942876，36(3):391–422，李銀姬、韓永鎬、姜旻廷（作者原文이은희/한영호/강민정，中文汉字未逐一核实，正式来源以原文为准）；直开KCI同记录详情l36–71，摘要认为罗睺、计都、月孛、紫气随不同地区/宗教/时期传播，名称意义发生变化。与吴莱七曜四余、十一曜框架相关；不能从这篇现代摘要推出十四主星、宫位、安星算法来自印度。未获全文；无古代术式裁决。
B. 2012交食假令研究 KCI ART001656319，34(1):35–70，이은희/한영호，直接摘要l174–178。作者比较1444及1458两种交食假令、1447年实例；认为朝鲜历家吸收并修订明代交食算法，误差主要与定朔望加减差有关。此为现代论断，非亲自复算、非G893直接数值证据、不能直接映射历法换日政策。
C. 第六批名录PDF实际截图零基15，印13，12403，2020年11月名录：国图藏吴莱《渊颖吴先生集》十二卷、附录一卷、元末刻本。https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/202102/P020210226596285772201.pdf#page=16 。是国图藏早期版本的官方现代目录记录；未读卷12目标古叶。
D. 国图所载名录PDF实际截图零基197，印196，08988–08991四件《渊颖吴先生集》十二卷附录一卷，嘉靖元年1522刻本：吉林省图书馆、吉林大学图书馆、东北师范大学图书馆、四川省图书馆。https://www.nlc.cn/migrated/pcab.nlc.cn/gjml/gjzggj/201412/U020141217513656781431.pdf#page=198 。刊者细字保留不判；现代名录而非明刻原叶。
E. 第二批名录2009-05-22实际截图零基325，印323，05761–05763，同题同年1522刻本：山东省图书馆、广东省立中山图书馆、郑州大学图书馆。https://guji.library.hb.cn/gywm/gjzggjml/202401/P020240123412781272352.pdf#page=326 。合计一个元末、七个1522馆藏目录条，不等于八个独立文本证人。刊者细字、卷12原叶、确切首刊年均未裁。三页同类别来源按名录页登记，不乘算八件古物证据。
五项候选均使用BIBLIOGRAPHIC_METADATA_ONLY，未宣称古原字。
## 4. 独立早期紫微取证备用路径
实际打开 https://sndmp.com/library/quanshu/scan l5–33，新阅读器提供南阳堂子060-0001同一物件266幅、2000px替身、6300px原图及两册IIIF。实际点击上册manifest https://www.digital.archives.go.jp/api/iiif/4468520/manifest.json 返回JSON，首幅6300px链接 https://www.digital.archives.go.jp/api/content/item/da12/C102812178400/iiif/M2019050811103249305_0001.jp2/full/max/0/native.jpg 直开失败，未取得字节或目标叶。此为新的导航路线候选，非独立版、非新证据等级。东洋文库旧馆目检索结果显示《新刊希夷陳先生紫微斗數全集》写本；直开转维护页 https://www.toyo-bunko.org/maintenance.html ，馆方指出新汉籍数据库 https://kanseki.toyobunko-lab.jp/ 和 https://opac.tbopac.com/ 可用，新数据库公告2026-10-08开放；本工具直接打开主页失败，不能声称目标馆目已取得。后续优先针对东洋文库益轩本/写本身份的新馆目查询，不以同本南阳堂重复替代。
## 5. 本轮结算
已完成书目反证及撤回过度修复候选；两篇独立现代摘要、吴莱元末和1522目录两组形成五条候选（前轮候选复审不重复计数），正式准入待只读preflight和发布；三组旧证据去重、两个早期紫微导航路线受阻，不作新古籍见证或正式新增。保留全部P0及历史记录。主动纠偏：停止无价值根修复、复用既有G892直接原页与查重、以实际名录截图和KCI页面充实候选；不为凑数继续外围。正式预检使用既有受控只读R11准备器，仅本次配置与固定case，不触及运行时或正式权威。实际有效耗时未知。transmission_impact=NONE。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: five bounded records, two Korean academic abstracts (2014 Siyu and 2012 eclipse supplements), three Wu Lai official catalogue pages (one late-Yuan and seven 1522 holding entries). 1835 sources/367 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Withdraw overbroad deletion of two legitimate secondary citation links; preserve root 1998 official record and limits. No ancient glyph, independent technical witness, direct lineage, predictive validation or algorithm change. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
