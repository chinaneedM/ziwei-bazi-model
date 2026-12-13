# 15FF-R11｜元人赵元行星命转数、安命七曜编号与宋禧赠序（候选）
2026-12-13。固定正式父 87fb409ecde5e7b221aedb7dac9ad4ba3086b448 / a6aba59137f4f7ebd259cf822ebcabe8d1b356f2；state1.1701.0，1957来源/386分片，222/222，819/581，69 OPEN含五P0，core CLOSED。实际读取continuity run49122915388/job151108065103 success：逻辑ledger ad8028b092cfbf239900224ff86c729c61ad5a1c/5417728 bytes，registry1957、父69事项保留PASS；分页核验257项Actions中256 success、主CI最后仍in_progress。PR373/372仍open，未改其内容。上一准入后查重387文件1957记录、7命中、无截断，新分片ba64071b629ddb2a00e854c211cb95a2350fdf52六词准确命中；本批不重复计朝鲜四源。既有双史纲及路径名检索未见下列具体人名，但尚非全库语义查重。

## A. 地方志中的数值术式（新候选，明代回述元人）
实际读：
- https://www.shidianguji.com/book/NA02759/chapter/1m69w24f9yqkp l180–186；
- https://www.shidianguji.com/book/HY4707/chapter/1ksl736uaups9 l215–221；
- https://www.shidianguji.com/zh/book/HY4706/chapter/1kt8y16wu366h l341–343；
- https://www.shidianguji.com/zh/book/CADAL01034400/chapter/1l4bnbxmsxc7v l926–934；
- https://www.shidianguji.com/zh/book/NCL9910017268/chapter/1me2acvesb7s6 l12–22。
前两为嘉靖常熟县志卷九技学志传文，标元赵元行，出生年月日转数至时、五行之数、安命所属、以七曜中一星为用；第三为万历常熟县私志卷14星学赵氏转述。第四常昭合志稿卷32增总之、工作读数过七至五除/过九七除；第五民国袁树珊卜人传卷4读数残为生时得五、一火二木等，不能当作完整输入及独立古法，不因截短重建新规则。NA02759保存水一火二木三金四土五日六月七；HY4707有往/生、曰/日，HY4706大/火疑读，CADAL有至字及寿天。NGJ89241199901868425187章1lnlnuc0an4en及CTP594207仅搜索回显，后者直接find失败，不加独立全文核读。清康熙HY4708章1kslhh2vrytd2与HY0388章1k3t45ek8m61x亦仅搜索回显。上下文相似，可能同一方志传承而非多项独立事件。不能从题元证明该技术已有元代实物，更不能从安命一词认定紫微斗数。没有十四主星、五行局起紫微、日干财官映射、星盘原例；独立星命术式候选。

## B. 明刻目标卷实物定位（新候选）
- 台北国图03343，馆目 https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=c2daeb6683b844e58e3e9a669f8d4939fDYzMDQ00.ZNyK62nEyVh13vj8nmR7KLfI0FbQJbBg_4b3D03gzOs_&page=&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE1MzklJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNTM5JScgKSA1.Ngy98Rnx0J_GrSWmUtP3GZZwL8M4fiwqC_pfuyNIBC8_ 搜索回显1539嘉靖己亥、13卷6册、9行18字、翁同龢批本；实际打开 https://commons.wikimedia.org/wiki/File:NCL-03343_常熟縣志.pdf l101–143，712页185.33MB，馆目与镜像同物件，未核第九卷原字。
- 国图02293/14005，实际由类别链接打开 https://commons.wikimedia.org/wiki/File:NLC892-411999005124-14005_嘉靖常熟縣誌_第9冊.pdf l101–151，71页21.71MB、卷之九、嘉靖刻本、9行18字。实际点击原PDF https://upload.wikimedia.org/wikipedia/commons/d/d9/NLC892-411999005124-14005_%E5%98%89%E9%9D%96%E5%B8%B8%E7%86%9F%E7%B8%A3%E8%AA%8C_%E7%AC%AC9%E5%86%8A.pdf 返回Internal Error，未获PDF或目标截图；目录级定位，不以屏幕失败裁原字。
- Harvard T3205 9203.7a DRS50644610 v6卷八九112页90MB，Commons馆目搜索回显首册及卷一二抄配、卷十十一抄补；具体卷九尚未目验，后续先核馆方 IIIF https://iiif.lib.harvard.edu/manifests/view/drs:50644610 与具体叶。不能把三目录当三独立古本文字票。明刊1539馆目是目前可定位的回述层；原版本、叶面、此前常熟志及更早源待查。

## C. 七曜编号、跨术数共有数与算法歧义（新机械反控制）
《尚书·洪范》https://zh.wikisource.org/wiki/尚書/洪範 搜索回显五行水1火2木3金4土5，和地方志可辨前五号相同，非五行相生循环次序；六日七月作为日月曜编号，非农历六月七月、七曜星期序。此仅坐标相同，不证赵氏直取洪范，也不合并梅花取八卦数、六壬月将或紫微五行局。

实用JS对正整数1..60进行条件反控制，不把N认定为出生年月日时如何相加或历史合法范围。A：若N>9先减7，否则若N>7减5，循环至1..7；B：先用>7减5，循环（因此>9规则失效，仅作错误优先级反控制）；C：先>7减5再>9减7，各至多一次；D：标准七取余1..7。实际结果 {"domain":"arbitrary positive integers 1..60, not reconstructed birth inputs","highVsLow":44,"highVsMod7":16,"singlePassOutside1to7":43}。样本：
| N | A | B | C | D |
|---:|---:|---:|---:|---:|
|8|3|3|3|1|
|9|4|4|4|2|
|10|3|5|5|3|
|13|6|3|8|6|
|14|7|4|9|7|
|15|3|5|3|1|
|20|6|5|8|6|
|60|4|5|48|4|
A/B均收敛至七号，但44/60不相同；C有43/60超出编号范围；A与D有16/60不相同。N=10的A=3/B=5，可能分别落木/土。故即使原字确定，条件优先级、重复次数、初始数值和零值规则仍不足；不能补成标准模七或运行算法。尚无实际古例输入输出校验，未新增产品规则。

## D. 元末宋禧《赠程隐微序》（新独立接受史候选）
实际读 https://www.shidianguji.com/zh/book/SK2876/chapter/1m1ewzygr3d3d l5–6：金华程隐微晚年为术家，所见电子字绪形五星（疑字不改）；宋禧引韩愈李虚中墓志的名望、年时说与服食身故叙事，再对术者自身不能预知寿数提出质疑。韩集东雅堂卷28及别本韩文考异卷28搜索回显原句先处其年时及生年月日、学者传法卒然失之；宋禧不是唐人第二独立证据，省略原墓志出生字段，不可据年时概括裁为四柱。其程氏叙事与韩文引用应分开；作者不知程氏术是否比李氏高，百不失一二为修辞或传闻，非统计准确率。CTP提要248958搜索回显宋禧至正庚寅1350乡试、洪武修元史、四库馆臣从永乐大典辑文并称各题年月皆至正间；此是编纂者年代报告，未获该序具体日期（识典标题未显示）、原永乐大典叶或古抄本。不得把归属元、辑佚及实际成文年混同，不因五星等词归为紫微斗数。

## E. 范围及下一步
实质新候选四组（赵元行原传文/依存反控制、两具体藏本及哈佛路线、数字条件反控制、宋禧赠序）；本轮尚未正式准入，查重24词limit20；洪范等通用词可能多匹配，若截断按身份词细分，不误判零命中。查重后优先证实最早明刊卷九原字与独立方志源、宋禧序原辑年月，之后仅准入有明确新增范围的记录。五P0及所有旧风险保留；无核心、图谱、matrix、正式计数变动；TRANSMISSION_IMPACT=NONE。非历史终验。
