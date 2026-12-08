# 15FF-R11｜菉竹堂书目清初抄本与明初紫微题名：版本依赖反控制（2026-12-08）

## 0. 前一批正式准入验收及发布

父HEAD 69ddc7bf4bc24ceac9ba10a99a475b3d7580cf2a / tree35ab5417237eddc568689c9f4c6f1e934d92388d。精确continuity [48073016066](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48073016066) job147500573885 success；logical ledger21f44ed38abccdaecd12b88636a705705a9a7206/4859589 bytes；63风险与26 R2专项通过，1774/354，20/21 CI成功、主CI仍运行。只读预检[48073016056](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48073016056) job147500573620 success，实际日志PASS_PREPARED_NOT_PUBLISHED、candidate d9e2d3745de469e6d78243f733b8ffab4705c16f。实际容器下载artifact16173333005，699441 bytes，独立SHA256 699adb9ff4335f262612f89e8d4632a39fd70b06cc5f5219587a5ccc9ebf763e与官方digest一致；9/9 payload Git blob与receipt及CI一致。连接器重建九个远端blob、9/9同，整树2061c94dfa13d4a5e6dad309f66029ba2b5f0c1d与预检一致；非force租约原子发布54f8bb603158187d4ca3fdb43baf54575dd20a06。新state1.1668.0、1777/355，logical ledger93a36846cff3cc2eab1419e98872295d7ffb6aba/4876007 bytes，storage ae7b82220333d0b8c8ce27f0c18b06c06d2c3767。Matrix222/222、graph819/581、63 OPEN五P0、core CLOSED。未独立逐片重组旧台账。新HEAD精确Actions分页279/279，最后一次查询137 success、15运行、127排队，continuity48073491314排队、主CI48073490110运行；不冒称全部验收。新正式史料是三段受读，不增独立古本。

## 1. 题名的版本依赖不是术式传承

已登13ZY/13ZZ确有明初文渊阁题名、1430朝鲜取才表，后出《读画斋》卷15第47–48页见紫微真数、千金赋、紫微数缺目；15CI既已比较星命总括相邻9项及册数，不重新计数。2026-12-08实际读[四库系文渊阁卷三](https://zh.wikisource.org/wiki/文淵閣書目總目_(四庫全書本)/卷3) l408–418及[读画斋系识典 CADAL01026865 卷15](https://www.shidianguji.com/zh/book/CADAL01026865/chapter/1labk5wd9woc2) l8：紫微照胆、洞玄、百中、铜板、玉函、消息、变化/辩化、中天、紫微千金、紫微真数、紫堂星数、黄金尺、天地一览，后接禽演一组及紫微数。两电子入口同属文渊阁目录传统；后一转录部分省去册数/缺目，不能用未显示阙字证明所录书实存。既登影像证据优先。实际复开[教育百科沈津条](https://pedia.cloud.edu.tw/Entry/Detail?title=%E3%80%94%E8%8F%89%E7%AB%B9%E5%A0%82%E6%9B%B8%E7%9B%AE%E3%80%95) l95，作者区分1471自序的叶盛原家藏六卷（制、经史子集、后录）与隆庆不分卷伪目及后编六卷粤雅堂本，后者取材文渊阁。该研究既已见八字史纲；此次用于判定具体馆藏抄本身份，不把另一书目题名当独立15世纪投票。六卷与不分卷只是初步版本筛查线索，不能单用卷数裁真伪。

## 2. 新定位四件馆藏抄本候选及其底本隔离

[日本国立公文书馆297-0072下册镜像](https://commons.wikimedia.org/wiki/File:NAJDA-297-0072_菉竹堂書目_下.pdf) l107,124–145：清初写本，林家（大学头），下册59幅，6.35MiB，2362×1762，馆方item3670789（实际点击失败）。[297-0077第五册](https://commons.wikimedia.org/wiki/File:NAJDA-297-0077_菉竹堂書目5.pdf) l107,124–145：清写本萃古斋，昌平坂学问所，馆方item4222377，41幅；同物件其余五册见[分类](https://commons.wikimedia.org/wiki/Category:菉竹堂書目) l100–119，不以六个PDF算六件古本。未见297-0077目标页。另[上图GJ2303782](https://commons.wikimedia.org/wiki/File:Shanghai_菉竹堂書目不分卷_version_1.pdf) l122–143，117幅67.43MiB；[上图GJ2305215](https://commons.wikimedia.org/wiki/File:Shanghai_菉竹堂書目不分卷_version_2.pdf) l122–143，113幅12.43MiB，两不同扫描编号的未定年不分卷抄本。四候选按书目、馆号、物件及数字替身分层，未核各件卷首序、分类、原藏印或具体底本关系；目前不把它们合为同一个物件，也不宣称四条独立早期传承。全库语义消歧尚待实际24词回执。

## 3. 297-0072目标原叶：修复取源路径而非虚构原字

实际打开[下册PDF定位](https://upload.wikimedia.org/wikipedia/commons/f/f0/NAJDA-297-0072_%E8%8F%89%E7%AB%B9%E5%A0%82%E6%9B%B8%E7%9B%AE_%E4%B8%8B.pdf#page=44) l2558–2588，网页提取列有紫微千金、真数、星数、命演法及疑似紫微教；该抽取对双栏阅读顺序及禽/微形近可能出错，不用它宣布失传新书、卷数或字形。实际PDF截图零基43失败、官方item链接及直接容器下载失败；另两识典NA05242、NA05247完整页字面查找因转录/页结构未能重定位目标，旧15CI读记不冒称本轮原页。改用此前已成功的有界只读CI，固定同一公开PDF、10MiB限额、59幅控制、只渲染1、43、44、45、59五幅，实际哈希回执及临时artifact，不保存整书、不OCR、不绕登录/付费，不在本轮声称图像成功。无先验PDF SHA，首次实测后再固定。第44幅需核实际题名是否紫堂/紫微/紫微掌、紫微/禽演及册数，并以43/45邻幅核阅读顺序。此为一个明确可验收的原页取证事务，未完成，不计作已验收考据。若失败记录限制，转其他独立物件，禁止同入口无限重试。

## 4. 旧《明书》 32918 证据复用及避免重复

实际再次截图[明书卷77第184幅](https://upload.wikimedia.org/wikipedia/commons/4/4d/NLC511-023031404024699-32918_%E6%98%8E%E6%9B%B8_%E5%85%AD.pdf#page=184)，可见紫微照胆、洞玄、变化、紫微真数、千金赋及后续紫微掌…跨页。既有 EXT-TIANWEN-15FF-R11-MINGSHU-32918-J77 已核184–185幅，不重新计数、不用这一重复截图裁决失传原书。复用15FF-R11-MINGSHU-J77-ZIWEI-CATALOGUE-RETROSPECTIVE-CONTROL-R1.md。后世题名邻近不支持宋代安星算法。

## 5. 下一步及批次控制

本次实际有效成果：1个三条史料的正式准入事务，另1个具体馆藏版本分流及依赖控制候选；局部复读及定位是同一原叶研究的辅助步骤，不拆分为独立成果。原叶证据未验收。低于复杂批次5–10参考下沿：主要制约为原PDF直接入口不可访问与大量精确HEAD检查排队；已切换有界取源方式、跨四候选版本并行定位，避免继续无效重复；尚有同主线独立备用目标，不因计数降低准入门禁。可靠整轮耗时未知。六权威保持，暂不关闭TW-OPEN-0012/006、其余风险或新增谱系边。早期紫微安星及宋元日干独立证据仍优先。TRANSMISSION_IMPACT=NONE。
