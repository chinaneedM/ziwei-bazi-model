# 天问 R1｜1870明经阁《紫微斗数全集》卷四第33幅早夜子时目标页候选

2026-12-17。远端固定基线 ed0a690805600484cde5235242e0a27efde8e9d2，tree e6a714eeb7cfe74e13dcf2143213415215cbaf72；本轮初查精确 push 13/14 success，主CI 50028705427 in_progress。非权威候选，未新增正式来源或关闭风险。既有待归档两稿实际 git hash-object：JINGJI-MUTUAL-OFFICER-SEAL da0527bdb57fc37b6b9d647dbdbfa9481a63d012；NANYANG-85-87 61df12fb8f538bd2c61322160f24fa006b2dc888。

## 1. 目标来源与直接目读

- [常先易《紫微斗数全集》版本说明](https://changxianyi.com/guji/ziwei-quanji/) l25、40–55：网站明示首尔大学奎章阁一簑古523.5-J562b-v.1-6、GI40495_00、同治九年（1870）羊城明经阁本，六卷六册214幅，2026-11-12采集，原图等比转WebP。此为同一已登SNU藏本的新可读镜像，不计新独立古本；未独立下载馆方native原图、核字节SHA256或全书校勘。具体物理身份仍按旧证据JSON及馆目分层。
- [卷四影印导航](https://changxianyi.com/guji/ziwei-quanji/mingjing-1870-six-volumes/juan-04/) l23–30、208–228：共36幅；实际由已显示的第33幅原图链接进入[卷四第33幅](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-033.webp)，本轮确实显示1000px宽图像，右半见五凶神题，左半开首两列跨栏承接。所见关键文字暂录：『子有十刻上五刻屬昨夜下五刻屬今夜子如今夜子即上五刻』。上五刻屬昨夜后直接下五刻，未见亥時二字；末句即上五刻与前文可能有张力，保留原样，未裁句读、漏字或古人技术解释。左半眉栏有刻数相关小字，未可靠释读，不以猜读补写。右半题下注星名及断语不在本轮研究范围。
- 邻接核验：[第32幅](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-032.webp) 可见撮要六问断；[第34幅](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-b/volume-04-page-034.webp) 可见论大限十年及三方加会格局，支持连续篇目定位。实际另看卷四15–20、25、29幅以缩小范围；没有声称逐字核读这些非目标页。卷三[起例歌诀第2幅](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-quanji-mingjing-1870-a/volume-03-page-002.webp) 亦实际显示，印记、卷题、起例歌诀可见；开篇“不依五星要過節，只論年月日時生”与[选读受读](https://changxianyi.com/guji/ziwei-quanji/mingjing-1870-selected-readings/qili/) l59一致。此不自动规定所有历法换日细节。共显示卷四11幅、卷三1幅，只有目标页及邻接和卷端作限域核读。

## 2. 对照既有证据及P0边界

实际复读父版本 docs/research/ZIWEI-QUANSHU-NANYANGTANG-LATE-ZI-DIRECT-COLLATION-R1.json（已有原页录文『如子時有十刻上五刻屬昨夜亥時下五刻屬今日子時』）、ZIWEI-QUANJI-LIANYUANGE-LATE-ZI-COLLATION-R1.json（连元阁等受读『上五刻屬昨夜，下五刻屬今夜子。如今夜子即上五刻』，此前未取得该版物理目标页）、ZIWEI-MINGJINGGE-SNU-PHYSICAL-COPY-PROVENANCE-R1.json（SNU v4 目标页此前false）、TIANWEN-15FF-R11-SNU-MINGJINGGE-OFFICIAL-IMAGE-LOCATOR-R1.md（官方网页连接重置，P0 0006尚缺目标原页）。本轮新实质增量：已登同治本的目标页实际图像显示支持“昨夜”无“亥時”，并保留末句“即上五刻”；同一SNU藏本镜像并非新增物理本。不得由全集前夜分派直接推出上半时辰属亥，不得据南阳堂异文反填全集；也不得据单一同治本决定其他同题版、宋明首创、上五刻的现代时钟映射或换日算法。P0 TW-OPEN-0006仍OPEN，需精确原件身份及图像hash、全库去重、规则可重放、流派边界与候选盘并列验收。仅是重要候选补证，不更改风险权威状态、核心或图谱。

## 3. 访问、去重、保存

本轮读取南阳堂目录，266独立扫描幅与271分段页数系跨卷重复展示（5、39、158、193、250幅），88–90幅直接请求失败，容器curl域名解析失败；旧sndmp88/89同样未打开，不冒称新增南阳堂页。明经阁卷四媒体目录实际使用1870-b，卷三为1870-a；先试a的卷四15/20/25失败，后通过导航实际链接取得b图，不混用路径。尚未下载原始字节；仅目验公开转换影像，不能将当前图像视为原生馆方文件。已按既有SNU、Hanyang、连元阁专题去重，未完成403分片完整查重。正式来源2023、222/222、819/581、69 OPEN五P0、core CLOSED保持。待精确主CI验收后与两份待归档原稿合批归档，再走P0限定补证事务，不直接结案。紫微与八字换日各自独立。
