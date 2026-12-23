# 天问 R1｜鸡肋编出生字段与小运起岁异读合并候选检查点
2026-12-23。父HEAD c42691ca68f25d9a873dc2213849292f3d90ee76 / tree 745fb16500ca708630b030d5bbc331c75cbaede0。精确push 13 success、13HB source-photo 51280023525 failure（重跑仍URLError timeout），非数据变化；完整恢复门未通过。仅隔离候选，非正式来源准入。前两轮回执 [鸡肋编](https://github.com/chinaneedM/ziwei-bazi-model/pull/392#issuecomment-7984804189)、[小运](https://github.com/chinaneedM/ziwei-bazi-model/pull/392#issuecomment-7984939241)，不重复计已有工作。
## 新增证据差异
实际复读[识典SK2076卷上](https://www.shidianguji.com/book/SK2076/chapter/1llqoji6qzdan) L59、[维基卷上](https://zh.wikisource.org/wiki/雞肋編/卷上) L186、[Gutenberg 27398](https://www.gutenberg.org/cache/epub/27398/pg27398.html) L78，蔡攸均记熙宁十年丁巳某月某日某时，三电子文本不等于三个独立古本。另实际见[嗨网转录](https://higrid.net/show/ancient/78-72.html)及[现代文本PDF第8页](https://pdf.fengshui86.com/wzpdf/4232296.pdf#page=8) L252–257作三月三十日寅时，两者均有朱勔/王寀人名乱码及高度相同的转录痕迹；很可能共享上游，不知具体底本。PDF零基7截图失败，未核原叶或独立版本。保留主读未知月日时与低置信度竞争读法，不直接补齐出生盘，不把缺失值转为事实。十名人物在主读中9条具年月日时，在竞争转录中表面10条；均不能据此认证十个真实完整四柱。无新独立命例，不重复计原9/9年干支复算。前向注明此差异，不删原回执。
## 小运
复读[JDLS0278](https://www.shidianguji.com/zh/book/JDLS0278/chapter/1m31orsyoxvyy) L25，确作女生二歲；与[HY7252卷21](https://www.shidianguji.com/zh/book/HY7252/chapter/1l7jjuze9o4yx)及既有《演繁露》受读一岁相比较。按固定壬申逆一甲子每岁模型，起岁1/2的共同定义域2–61岁全不相同，固定一位偏移；原叶、虚实岁及模型边界沿前回执。非新独立复算，未认定新流派。
## 查重与保存边界
实际读取既有回执，沿用前轮文件树8837条及专题筛查（同一父HEAD），本轮直接核对manifest blob与派生视图绑定，并构造18词R2请求。请求随本文同一隔离提交，因主线仍有失败检查，暂不推进主线或触发正式全库结果。仅准备请求，不宣称零命中、全库消重或已通过正式验收。前一紫堂/杨慎query与本次不同，不复用其零命中。未改变六权威、NEXT、核心、图谱或风险。正式新增0；本轮增量1项蔡攸缺失值的竞争文本，后续待原页和查重。TRANSMISSION_IMPACT=NONE。

## 2026-12-23 后续核验与查重进度
本轮实际取得可复核公开正文：[识典SK2076卷上](https://www.shidianguji.com/zh/book/SK2076/chapter/1llqoji6qzdan) L9/33/59、[维基卷上](https://zh.wikisource.org/wiki/雞肋編/卷上) L130/184–186。两者均载蔡攸熙宁十年丁巳、月日时未知，故原字段缺失保持；非两独立古本。此前所列其他竞争转录、PDF及小运异文在本次未重新取得正文或原页，不视作本轮已证。SK2076 L33确载十二经配十二辰、五行分宫、身命运限；作为跨术数史的文本记述，不证明诊断或预测效能。
新版本学控制：上述两电子正文自序均署绍兴三年二月九日（1133年），但[同书提要](https://www.shidianguji.com/zh/book/SK2076/chapter/1llqoaxnfk1m0) L9和[四库总目](https://www.shidianguji.com/zh/book/SK0000A/chapter/1kgttc4tbdp96)作二月五日，并称有绍兴九年（1139年）事，疑后增。不能把序年定为全书所有段落年代，未据电子文本解决五/九字异文；提要及同系转录不作独立古本票。原叶和两段具体成文时间未证。
查重：主HEAD c42691ca68f25d9a873dc2213849292f3d90ee76、manifest cd019f1247841ab7867f98e9eba302dd13787bfe 不变，主线14成功/1失败。沿[前次24词回执](https://github.com/chinaneedM/ziwei-bazi-model/pull/392#issuecomment-7986324347)实际追加分片44–59（30条）、60–75（22条）、76–91（21条）、92–111跳过97/105/106（66条），65片139条，均校验blob、schema、数组计数，无新命中或合同错误。累计133/408片、338/1393扩展记录、含根985/2040条、134/409文件；先前两个命中保持。112–131批次因工具调用上限无完整回执，全部不计，续从112开始跳过已扫描定向索引。正式来源0、历史风险不关闭、NEXT和权威不变。候选文档更新不是正式准入；新提交CI待独立验证。
