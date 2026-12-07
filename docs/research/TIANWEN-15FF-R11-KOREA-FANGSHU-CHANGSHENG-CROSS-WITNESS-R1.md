# 15FF-R11｜韩国藏《紫微斗数方书》长生方向独立物件对照（2026-12-07）

基线 46c42770540d9f2310500b9540264d9f6392e5e3 / tree 368ffafe9ab3969f74a9eb19e72007f8789aa74e。精确HEAD continuity 47823979078 success，280项Actions实际分页核查279 success、主CI 47823991719仍运行；全库347文件/1746条PASS，分片21个，逻辑ledger 4710225 bytes / e78ba8613079c629272a08b8ae4e11ee401eb7d1，byte_equal/object_equal/canonical_unchanged true。state1.1658.0、1746来源/346片、63 OPEN五P0、Matrix222/222、graph819/581、core CLOSED。TW-OPEN-0063本轮不关，南阳堂同本八图88/88对48/88正式证据保持。

## 对照对象与证据边界
- 已登记韩国国立中央图书馆 CNTS-00047996572 / 《紫微斗数方书》笔写本，封面《秘传紫微》春冈藏。参见 EXT-KOREA-NLK-CNTS-00047996572-ZIWEIDOUSHUFANGSHU 及 [旧原页记录](ZIWEI-KOREA-CNTS-ZIWEIDOUSHUFANGSHU-DIRECT-LATE-ZI-COLLATION-R1.json)。该物件并非南阳堂刻本，抄年和文本传承独立性尚未判明；物件不同不等于完全独立的传承谱系。
- [Commons馆藏替身目录](https://commons.wikimedia.org/wiki/File:CNTS-00047996572_%E7%B4%AB%E5%BE%AE%E6%96%97%E6%95%B8%E6%96%B9%E6%9B%B8.pdf) 实读153页、72.18 MiB、2卷1册、笔写本，编者未详，UCI G701:B-00047996572、KOL200100663。点击公开预览实际见封面题署；第10页据[第三方现代复算报告](https://lhttjdr.github.io/calendar/docs/folk/ziwei) l376–387 为长生阴阳性别法的文字候选，同时该报告提示庚、壬四化及火铃差异。本工程此次没有直接看见第10页，不把第三方转述作为新原叶，不扩展为其他规则裁决。原PDF网页打开、截图接口及第10页预览均未成功，容器请求也失败；不等于原文缺失。
- [越南R.293第2幅](https://lib.nomfoundation.org/collection/1/volume/666/page/2) 实际点击 Image 得既有可见JPEG，再见左半长生与阳男阴女顺行、阴男阳女逆向候选。沿13ZV既有工作释读，仍未取得足够清晰图字及原始文件哈希，不计新增来源或确定五局锚点。不得将喃文抄本未定年代视作早于明刊，也不由方向相同直接推导传承关系。
- 《捷览》1581题名及现代转录、南阳堂明刊本口诀、同本命图、越南抄本、韩国抄本应分别记录；电子转录混编风险沿原专题保持。需要独立明清印本原叶这一未决项，不由一件抄本代替。

## 限域获取设计
固定公开PDF地址与既有PDF SHA-256 b21bbf3e2c7cdada4153f847ff9f359dbb29e71998e1f931417d108b571b23c3。一次只读取源在临时内存/工作区下载上限80 MiB；先核整件PDF哈希及153页，只有一致才渲染零基8、9、10三页（数字页9–11）。不保留或上传整部PDF、不提交图片到仓库，短期artifact仅三幅PNG及回执。目标页10，前后页用于区别长生、博士、四化相邻段落和标题归属。采用PyMuPDF直接渲染，不使用OCR。若取源失败或哈希变化，记为边界，不作新原字结论，不绕过访问控制。下一轮领取实际图像后逐字核长生段及起宫，保留难字，不将字面兼容性当作古本谱系。无权威输入、来源计数、风险、Matrix、传承图谱及产品改动。transmission_impact=NONE。
