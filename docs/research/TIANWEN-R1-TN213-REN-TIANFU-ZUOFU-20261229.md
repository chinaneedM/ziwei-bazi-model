# TN213第44幅壬干府辅分宫：从四化口诀到实盘的条件识别

2026-12-29｜天问·紫微源流考｜非权威候读，不新增独立物件、来源准入或传承边。本批承接[同宫试验](TIANWEN-R1-TN213-SIHUA-SAME-CELL-IDENTIFIABILITY-20261229.md)，补足其壬年缺项。第44幅已见[旧名录证据表](TIANWEN-R1-TN213-LIST-BIRTH-ENTRIES-AND-GUISI-DATE-20261228-evidence.json) charts 中的壬申输入；本次不是首次发现图幅，而是增加有辨别力的四化对照。

## 1. 实际读取

经馆方查看器的 Image 链接实际渲染图像，列出图序及显示地址，均为原馆数字替身，非本地原文件校验。
- TN208 [21](https://lib.nomfoundation.org/collection/4/volume/1510/page/21)（[图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-021.jpg)）：左末四化题连本生年。 [22](https://lib.nomfoundation.org/collection/4/volume/1510/page/22)（[图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-110/jpeg/tnvnpf-110-022.jpg)）：壬行“梁紫府武”候读，府不换辅；辛行巨日曲昌。庚行前段日武同较易辨，后部不定字。
- TN213 [44](https://lib.nomfoundation.org/collection/4/volume/1515/page/44)（[图](https://lib.nomfoundation.org/site_media/nom/TNVNPF_II/tnvnpf-115/jpeg/tnvnpf-115-044.jpg)）：中央年题壬申。只取年干、星名和标签所在纸格，不抄姓名或全生辰。
- 对照重看[40](https://lib.nomfoundation.org/collection/4/volume/1515/page/40)、[45](https://lib.nomfoundation.org/collection/4/volume/1515/page/45)、[59](https://lib.nomfoundation.org/collection/4/volume/1515/page/59)的馆图。40疑忌保留，45、59原有结果不重复作新证。
- 本地尝试下载44的直接JPEG失败，未获得原文件SHA256/字节数；目视读数为可再核的候读。2013是数字化年，不能作抄期。

T1..T4、B1..B4分别为顶行、底行从左到右，R1/R2为右中两格由上而下。只记录纸格，不把纸格当成内圈地支，不由产品星序回填原图。

| 第44幅字段 | 读到的格 |
|---|---|
| 天梁、化禄 | B4 |
| 紫微、化权 | R2 |
| 天府、武曲、化科、化忌 | T2 |
| 左辅 | B1 |

天府与武曲在同一格，但左辅在另一格。因此在固定生年、四化标签为本命同层且工作读数成立的条件下，候选F（梁禄紫权府科武忌）四项相容；候选A（梁禄紫权辅科武忌）三项相容、科不相容。此为同图反证，非独立历史门派票，也非预测命中率。若只枚举星与标签的格位关系，T2内科忌交换仍得两种配对；不能把4/4偷换为唯一星名归属。口诀为府科武忌提供独立于该次格位运算的文字约束，馆藏对象之间是否独立未知。

## 2. 反事实复算

[脚本](TIANWEN-R1-TN213-REN-TIANFU-ZUOFU-20261229.py)仅Python标准库，已本地执行正常与-O，两次输出相同；SHA256 3f1b3bd9a5299334dfbf1ee1a0ef5f9e1e1571730d2177537978fac6a484b53c，Git blob 45ce8f71e5faf85b0d90c426cae23627b3b5bf2a。验收候选F与A、无科字、假定辅同格、科字改在B1、辛45/59与庚40疑忌反事实。无科字不再排除A；辅同格不能区分；科若实在B1则结论反向。40中同阴同T2而疑忌在T4，若确认同层真字，科忌互换也不能解释；不能为现代口诀强行补字或把不同层标记合并。

## 3. 证据治理

父HEAD 7b4d75f1b15eb8b7255994c58b3cc6ebcb6a9dae，tree 010d51b6b50a44803b82d6286882ba1eec55b883，research tree 4ebc6f299456818a90ae60991e9346d9a65adf72（3436项未截断）。连续性run52341372820/job161885301258成功；SHARDED逻辑台账 a53d6d3c3a82767255a93e513534fd7e9e3732bf /5792865 bytes，69 OPEN父检查保留全部；当前权威绑定均未变。父请求 tianwen-tn213-sihua-same-cell-20261229 查询409文件、2040记录、一文件命中，未截断；实际打开命中15R分片，复用 TN208 EXT-TIANWEN-15R-VNPF-TN208-ANXINGZIWEI-57P 与 TN213 EXT-TIANWEN-15R-VNPF-TN213-CHARTS-90V61，不另计数字图。检索实际树TN208/TN213及越南命图相关文件，复核原页阶段/全局表旧记录、12-27四化同宫、12-28名录证据和12-29候读；第44幅本身非新物件，新增仅府辅分宫反证。目标字面查重随本批合并请求，不以此前未匹配44页URL证明全历史首见。

保留未决：T2科忌字与星名邻接的逐笔复核、庚40与51/52同输入图的层次、另一个独立壬年盘或更早明确刊本、四化诀抄期与依赖、馆方原文件字节。仅限本物件中F优于A；不判定四化表普遍正误、起源或流派权重。全套排盘CLOSED。TRANSMISSION_IMPACT=NONE。

### 2026-12-29 同批远端复验回执（前向补充）

提交 907fe8e7ca10c3bd1f1f2e9e56df6cc653f84dc0 的 run52343883233/job161893900836 实查成功。查询 tianwen-ren-fu-huangshang-hetu-20261229，全部409文件、2040条，1文件命中且未截断；命中15R已登记越南两物件所在分片，TN208、TN213两词。黄裳/河图等特定检索词在该查询无命中不等于历史首见或没有同义已研究材料；不升级为正式来源登记。逻辑台账 SHARDED PASS，69个原有事项全部保留，五P0与六绑定未改；该提交综合CI最后实查13成功、1运行。

脚本发布后发现本地测试版本和远端版本在主入口前相差一个空行，原文§2的散列属于本地初测版本。实际远端blob为 4e2285c27385d6ab0f87a06000906788203d3028，2481 UTF-8字节，SHA256 9b933e4a2a0ca14f7c99e1e5ac2cb60eb4633055883e59f0663af9379c2b459c。按远端文本重建后用 git hash-object 确认与真实blob一致，再执行正常及-O，两者PASS且输出与初测一致；此回执取代§2中初测散列作为远端脚本的身份。不修改脚本、历史证据等级或研究结果。
