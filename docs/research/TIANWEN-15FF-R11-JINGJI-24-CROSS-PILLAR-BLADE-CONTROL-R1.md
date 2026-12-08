# 天问15FF-R11｜五行精纪卷24：羊刃跨柱参照与刃头财鬼（候选）

2026-12-08。基线HEAD 2be32f8fb61d69e7e255a0348e8b632435ccaea8／tree b01b02ca70e087d6d930ca4314b45215f06c378c。精确HEAD20 Actions 19 success，clean-training-system in_progress，continuity 48003065119 success。复用同会话已读R1/R2治理、六权威绑定和五P0，view fcd73d5f854d23de3964586872cb11429b28c310不变；本轮未连接器独立重组21片，不能称本地完整校验。state1.1662.0、1752/349、222/222、819/581、63 OPEN五P0、core CLOSED。复用卷三月干与卷十八年食神研究，不重复计其原页。

## 一、受读范围和术式

实际打开[NGJ892411999013122114408 卷24](https://www.shidianguji.com/zh/book/NGJ892411999013122114408/chapter/1lmyjahe7uzw3) l88–150、[NGJ8922621209348 卷24](https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvy0aswzk) l262–411、[恬裕斋抄本题署电子入口7533808921945833506](https://www.shidianguji.com/book/7533808921945833506/chapter/1l9qoaq5dm4aa) l28–38。三者受读可能涉及同一物件、抄写或转录关系，未核实各目标原页及底本身份，不计三独立古本。[CText 336893](https://ctext.org/wiki.pl?chapter=336893&if=en&remap=gb) 本轮实际打开失败。另见[维基参考固定修订转载说明](https://changxianyi.com/guji/wuxing-jingji/wiki-supplement-063/v24-part-02/) 及[另一现代受读](https://asklingxi.com/zh-tw/books/wuxing-jingji/24-jiesha/01-jiesha)，不是新增物理票。

卷末卯年日时甲为朝元例；日干就时上作刃；如时就日支作刃（现代受读显写时干）；年干临时支作刃。拆为日干→年支、时干→年支、日干→时支、时干→日支（由对称句推定，待原页）、年干→时支，不将所有参照统一为日干。NGJ及恬裕斋电子入口皆有时就日支字面，不把后出补字“时干”视为原字。现代转载另有阴人年干就日支作刃一句，以上两NGJ所见目标段未见，不作已核旧本术式。沈芝源髓为受读引题，不凭此确定引书原成文年代。紫微太乙局在此仅被引为羊刃对冲飞刃；不因名称而认定成熟紫微斗数安星或等同其他紫微书。

## 二、条件重放（非古代实际生辰或效验）

采用卷中禄前一辰解释，取通常十干禄支数组（子=0）[2,3,5,6,5,6,8,9,11,0]，加1 mod12 得甲卯乙辰丙午丁未戊午己未庚酉辛戌壬子癸丑。希尹解释明确列八个非土干，戊己用同卷诸表支持的工作补值，非希尹原句全十干；不把阴干帝旺定义或现代五阳干限定偷换入此受读。时干使用现代通行五鼠遁作条件控制，非断定古法全部一致。实际JS遍历：
```js
const lu=[2,3,5,6,5,6,8,9,11,0],blade=lu.map(x=>(x+1)%12);
let n=[0,0,0,0];
for(let d=0;d<60;d++)for(let h=0;h<12;h++){
  const ds=d%10,db=d%12,hs=(2*(ds%5)+h)%10;
  const a=blade[ds]===h,b=blade[hs]===db;
  n[2*Number(a)+Number(b)]++;
}
```
执行结果：[605,55,55,5]（均否、仅反向、仅日→时、均是），两轴各60/720，交集5。例：甲子日丁卯时仅日→时；甲子日壬申时仅时→日；庚辰日乙酉时两者成立；甲子日甲子时两者皆不成立。不能把单向术式与反向术式互换，亦不当真实出生频率或吉凶验证。

## 三、受读异文与进一步边界

刃头财条中己人癸亥，两NGJ与第三电子入口均如此；与同卷己未自刃、己人乙未刃头鬼、禄前一辰候选不一致，保留癸亥，不径改癸未。刃头鬼戊人甲午一入口可读、另一入口作甲杵；字形待原叶。卷中一般飞刃为对冲，与重复二甲三甲遇卯亦称飞刃的条目分立；真刃、偏刃、连珠刃、血刃不并为一个现代标签。此次未校古叶，未宣布古规则应进入产品。术式和病灾等历史解释分离，不作医学或预测效验主张。

发15词全库字面查重请求，待精确HEAD回执及物件语义核验，不提前准入或把既有精纪抄本重复登记。该章受读已提供多参照轴机械证据，但未获宋元同期原叶，不定术式首创时间、不新增直接传承边、不裁原字或修改算法。全部63 OPEN五P0保持；TRANSMISSION_IMPACT=NONE。NEXT：领取查重，尽可能复用既有2621/06857取图证据定位卷24，仅在有目标原叶时再做有限核对；随后继续独立早期紫微与宋元日干操作，广度阶段不终验。


## 四、2026-12-08｜字面查重回执与既有物件目标册定位

基线HEAD 84bf745ef6e1b47abac059b3a165cdf21659359a，tree 225815e11e3a56368a2ee39f2e449d0040afd773；20 Actions 19 success、clean-training-system in_progress。[continuity 48004313195/job147266735831](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48004313195/job/147266735831) 实际日志精确HEAD SHARDED PASS，逻辑台账820c0553cd6a046dabbf689712cd70753aa34225／4777543 bytes、registry1752/349、R2 view6803 bytes PASS、state1.1662.0。六权威输入未更动；同会话复用已读治理与P0，未独立重组21片。

```json
{"query_id":"15ff-r11-jingji-24-cross-pillar-blade-20261208","checkpoint_id":"TW-CHECKPOINT-15FF-R11-TAOKAI-YEAR-DAY-ADMISSION-20261208","request_blob_sha":"1553807d05b34b7696990812249a41cbdceb68ee","registry_manifest_blob_sha":"ff8bcfc57ddd9782cd11ccb1254fa8badc0d9441","status":"PASS","scope":"ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY","files":350,"records":1752,"matching_files":0,"per_term_matching_files":{"1lmyjahe7uzw3":0,"1lnvyvy0aswzk":0,"1l9qoaq5dm4aa":0,"7533808921945833506":0,"NGJ8922621209348":0,"NGJ892411999013122114408":0,"沈芝源髓":0,"紫微太乙局":0,"朝元羊刃":0,"刃頭財":0,"刃头财":0,"刃頭鬼":0,"刃头鬼":0,"日干就時上作刃":0,"日干就时上作刃":0},"hits":[],"truncated":false}
```

15词零字面命中不是新物件证明。复用既登2621和06857，不为新卷册重复登记物件。实际打开[Commons分类目录](https://commons.wikimedia.org/wiki/Category:五行精紀) l119–136、[2621第4册](https://commons.wikimedia.org/wiki/File:NLC892-2621-209417_五行精紀_第4冊.pdf) l107–136（卷17–22），[第5册209455](https://commons.wikimedia.org/wiki/File:NLC892-2621-209455_五行精紀_第5冊.pdf) l106–136（77幅、14.48MB、抄本10行24字、卷23–28、年代不详）。[06857第三册114453](https://commons.wikimedia.org/wiki/File:NLC892-411999013122-114453_五行精紀_第3冊.pdf) l106–159、229–247（110幅、卷16–24、恬裕斋清抄本、善本号06857、37007952 bytes、馆页SHA1 8a70c35c5a20a9fb68108615f0421e354ea145d4）；[第4册114503](https://commons.wikimedia.org/wiki/File:NLC892-411999013122-114503_五行精紀_第4冊.pdf) l106–141（卷25–33）排除错册。以上仅目录定位，未见具体羊刃页。

实际点击2621第5册Original file（40）被web访问层拒绝，未取得PDF可截图对象；参照卷三已成功的固定只读取源流程，复制既有locator并仅改为第5册固定公开URL、77幅控制、20MiB限额、最多13张定位联络表、原图SHA256回执、无OCR、不保存完整PDF、3天临时artifact、仅自身路径触发且contents:read。不在未核具体页前批量高清渲染，不同时扩大到较大的06857。此提交仅请求取源；需实际取得回执、artifact校验及目读后才提升具体页证据，不将CI结束或低清图视作原字裁定。若取源失败，记录实际边界并转其他独立术式，不无限重复。没有新增正式来源、图谱边、风险关闭或算法改变，63 OPEN五P0、core CLOSED保持；TRANSMISSION_IMPACT=NONE。


## 五、2026-12-08｜2621定位影像实际领取及限定高清范围

基线HEAD a934722580da398f7ea8a2c1afab005231192822／tree e48e8ef2bdf9dbeb2461a23d62852a7c42c56ef7，精确HEAD 21 Actions 20 success、clean-training-system in_progress，continuity 48005341667 success；同会话R2 view不变，未独立重组21片。取源[run48005341722/job147270116864](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/48005341722/job/147270116864) success，HTTP200，PDF 15186181 bytes、77幅、SHA256 8bd7b86a2788155cdc76ed91673192cd4ba3b134ff56b9891e30cda8dc116559，原固定URL未改。artifact16143690996（6497461 bytes）实际下载解压，13张JPEG逐张重算SHA256与receipt相同；未见嵌入文字匹配不能作缺文证明。

实际目读atlas-13（13–18幅，13左见五行精纪卷之二十四、劫杀例，非前一卷）、atlas-19（19–24幅，20右见论羊刃及真羊刃、20左见刃头财，21右见续条与刃头鬼，21左至22见飞刃及羊刃诸论，23右左为末段含跨柱参照候选，24左见卷二十五论三刑）。atlas-13 SHA256 47f2e04996562a2e630a85f6915b7d0c284bc4b416c43a9e9d8ab04c21ae3200；atlas-19 SHA256 3e71fa83204eaa343031c62a67b90339d448ae809556538336c6c5742ed13724。依据图面标题与段落相对位置锁定20–23四幅；缩略图只定位，不作己人癸亥/癸未、甲午/甲杵、时干补字、其他疑句的原字终裁。

本次复制卷三成功的固定四页流程，严格绑定上述PDF SHA256、77幅和20MiB限额，只渲染1-based 20–23（zero-based 19–22），最大边3200像素，不OCR、不留完整PDF、不提交原图、临时artifact3天，仅自身路径触发、contents:read。需实际领取四PNG、重算SHA、目读并必要时原像素裁切后才作原字分级。此次为同一已登记物件局部取证，不另计独立古本、正式来源或传承边；不改变算法、权威输入、63 OPEN五P0与core CLOSED。TRANSMISSION_IMPACT=NONE。NEXT：领取四幅高清图，按卷24既有条件重放、原字与推定分层；若2621确证疑文，再考虑06857同段的有限对勘，不无限重复。
