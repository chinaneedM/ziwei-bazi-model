# 天问 R1｜越南 TNVNPF-110《安星紫㣲錦宅》原页替身及安星复算候选

日期：2026-12-18（墨尔本）。基线 HEAD `a9e570599a44c7f66630b0766e4f0741c15d58b4`，tree `1b7c0ab7bf28181dee94b13bfdceb79323cf687e`。沿用完整 NEXT、五 P0、69 OPEN、2023 正式来源/403 分片、222/222 矩阵、819/581 图谱、core CLOSED。精确 HEAD 13/14 Actions 已通过，主 CI 50241272027 仍运行时本稿仅为本地候选，不正式准入。全库语义查重未完成；不声称新增正式史料。

## 1. 物件与载体身份

- [喃字保护基金会目录](https://lib.nomfoundation.org/collection/4/volume/1510/)：题安星紫㣲錦宅，TNVNPF-110，匿名、无刊写日期、27×14cm、57页、手写、2013数字化；位于 Chùa Thắng Nghiêm Shaman 导航。目录的 Bạ Tịch / Public Registers 分类不是术式分类的决定证据。
- [Digitizing Việt Nam 目录](https://www.digitizingvietnam.com/en/our-collections/han-nom-collection/d8-xtfb-1d55)：同题、越南来源、汉文抄本、无日期、57页、27×14cm、Columbia 目录号15759210。与基金会目录相符，视为同物件的关联目录候选，而非独立两古本。
- [Việt Điển 页1](https://viet-dien.com/read/568/1)：目录引用同一馆号，页面导航56、实物描述57；1667–1957明确是收藏总体年代范围，不是本抄本抄写年代。其未校OCR及第一页图像下载故障不可作原字证据。[Columbia对象](https://dlc.library.columbia.edu/resolve/10.7916/d8-xtfb-1d55)实际访问遭拒；不绕过访问限制。
- 另一越南馆目《安十二宮諸星》[biblionumber=59289](https://thuvien.hcmussh.edu.vn/cgi-bin/koha/opac-detail.pl?biblionumber=59289&shelfbrowse_itemnumber=46940)访问失败，暂为线索，不与本物件合并。

## 2. 实际核读的原始扫描替身

均经馆方网页实际打开其链接并见图，未取得原始JPEG字节；对第10幅直接下载尝试失败，故不声称 SHA-256、原件实检或全页精校。页码采用站方数字图像序号，非古籍叶码。

|图号|图像地址（馆方）|可确认范围|
|---|---|---|
|3|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-003.jpg|紫微斗數、安陰陽命法，甲丙戊庚壬为阳、乙丁己辛癸为阴，六十甲子五行条|
|5|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-005.jpg|纳音表续页；疑字不定|
|6|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-006.jpg|安身命法；寅起正月顺至本生月，起子时逆至生时安命，顺至生时安身；十二宫不拘男女俱逆|
|7|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-007.jpg|定局例及五虎遁，纳音确定五行局；细字旁注与个别字暂不裁|
|8|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-008.jpg|局数例续、纳音记诵图文及安紫微天府法标题|
|9|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-009.jpg|紫府相对布置图、紫在卯府在丑例，五行局起例|
|10|https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-010.jpg|金四局、木三局生日定位图|

第6图宫序：命、兄弟、妻妾、子息、财帛、疾厄、迁移、奴仆、官禄、田宅、福德、父母（按清晰文字规范转写，非外交式逐字录文）。第4图导航未成功打开，不能当已读。其余图未全面核读。

## 3. 局数与安星的限域复算

宫支以子=0…亥=11。通行十四主星安紫微计算作为对照候选：`q=ceil(d/n), r=q*n-d, p=(2+q-1+(-r if r%2 else r))%12`，n为局数、d为生日。

第10图在底边、右侧等清晰格目人工辨识的子集如下（数字规范转写；不以公式反填未核字）。

|局|宫|图示日期|计算日期|
|---|---|---|---|
|金四|寅|4,7,13|4,7,13|
|金四|丑|3,9|3,9|
|金四|子|5|5|
|金四|酉|22|22|
|金四|戌|26|26|
|金四|申|18,28|18,28|
|木三|寅|3,5|3,5|
|木三|子|25|25|
|木三|卯|6,8|6,8|
|木三|酉|16,24,26|16,24,26|
|木三|戌|19,27,29|19,27,29|
|木三|亥|22,30|22,30|

12个格合计23个明确日期（10+13）与计算一致；未按全部60日期完成逐字图像校核，不把完整计算表当图中读数。第9图卯→丑，符合现代紫府镜像 `f=(4-p)%12`，但未逐格精校全部图，不以单例确定所有历史规则。第6图以寅起正月月序和子时为零偏移，可写命宫 `(2+m-1-h)%12`、身宫 `(2+m-1+h)%12`，仅解释明示顺逆规则，不涉及闰月、晚子时、地方时或日界。

## 4. 查重和证据上限

实查远端 tree 的 VIETNAM/HANNOM/HAN-NOM/VOLKOV/TNVNPF/CAM.?TRACH/NOMFOUNDATION/COLUMBIA 路径；既有 TN208、TN213、R293 及 A868/VHb166 研究不重复计算。本次核根 registry 未见 tnvnpf-110、15759210、d8-xtfb-1d55、安星紫㣲錦宅、安星紫微錦宅、/volume/1510；59289有字面命中而未判语义，不作新增判断。13ZV、15FF-R11-VIETNAM-A868-VHB166及上游总检查点已定向查同一标识，未见对应本物件的直接命中。403分片及全历史同义专题未全部核对，仍可能已有登记。

此对象提供实际安星表与命身规则的证据候选，不只题名。其与十四主星体系相容；抄写时代、底本祖源、与南阳堂或其他刊本依赖关系均未知。2013数字化、收藏范围和书目更新不得当成古本日期；不宣称宋元原本或独立早期谱系，不建立直接传承边。下一步先全库精确查询及语义消歧，取得图像字节和页10全部格、后续其他局表，比较具体异文及其他馆藏，必要时再登记。未决、CLOSED和预测范围不变。TRANSMISSION_IMPACT=NONE（待证）。