# 天问 R1｜文天祥、宋濂四柱518400名义组合与现代历法可达性控制（候选）
    
2026-12-18（墨尔本）。父HEAD 3ab855a2a7f524c313af8421d8a6e64fc7822f65 / tree d8bb4868e83e6e2369b3cf5420b717f6e3c41bf3，8627项、无截断。六绑定6/6（台账逻辑SHA经storage/manifest元数据核验），exact push continuity run50100411634 success；13/14 Actions success，主CI run50100411598仍运行。沿用同会话不变R1/R2、五P0、完整NEXT；未独立复组全逻辑台账、未读本次continuity job全文。222/222、2023来源/403分片、819/581、69 OPEN五P0、CLOSED不变。仅候选存档，无权威准入。
    
## 1. 史料与查重边界
    
复用[15BB文山及朝鲜四柱计数](TIANWEN-15BB-WENSHAN-JOSEON-FOURPILLAR-518400-RECEIVED-TEXT-CROSSREAD-R1.md)、[15CF宋濂](TIANWEN-15CF-SONGLIAN-LUMINGBIAN-MING-EARLY-THREE-MING-ELEVEN-LUMINARY-AND-518400-R1.md) §4及续补[计数原影](TIANWEN-15FF-R11-SONG-LIAN-LUMINGBIAN-PRINT-AND-COUNTING-CONTROLS-R1.md)、[组合边界](TIANWEN-15FF-R11-SONG-LIAN-LUMINARY-AND-COMBINATORIAL-BOUNDARIES-R1.md)。既有正式来源EXT-TIANWEN-15CF-SONGLIAN-LUMINGBIAN-SIBU-RECEIVED-V16已经涵盖720×720及同生异命批评；旧研究已枚举518400个抽象字符串并明确未证明实际历日可达性。本轮不重计该成果。
    
[识典SBCK258禄命辨](https://www.shidianguji.com/book/SBCK258/chapter/SBCK258_219) l6复读名义计数及同生异命论证。[国图35832数字PDF](https://upload.wikimedia.org/wikipedia/commons/0/0b/NLC511-023031404035702-35832_宋學士文集（二）.pdf) 提取层l1903–1933有严重OCR（十二/十一曜、数句重复与残缺等），对零基152、153截图均失败，不裁其字形或将其登记为独立新古本。原影以既有15CF核读报告为限，不重新宣称本次目见。
    
实际tree筛查518400/COMBINATOR/COUNTING/REACHAB/PILLAR-COUNT/IDENTICAL-PILLAR等并读上述相关专题、八字史纲、15FF总检查点、既有命理约言同柱小运专题。未完成全库同义检索及403分片查重，保持可能重复候选；不称全库首次。
    
## 2. 现代条件模型的实质增量
    
定义公历、固定UTC+8而非历史地方钟时；以太阳视黄经315°立春换年，此后每30°换月（十二节）。十干十二支派生按常见五虎遁/五鼠遁；年月由年序(公元年-4) mod60及月序m=0..11唯一确定，日时由日序及子至亥唯一确定，所以以四整数编码等价于完整八字字符串。日序采用(JDN+49) mod60，验1949-10-01及2019-01-27两甲子锚。分别采用民用00:00换日（同日早晚子同日干）及23:00换日（晚子归次日）；时支区间从23:00–01:00子时依次每两小时，子在民用日界两段。无真太阳时、夏令时、闰秒或历史历书修订。用pyswisseph 2.10.03 Moshier模式，UT太阳视黄经求根（30步二分，12日初始夹逼并检查异号）；不把现代天文回算代替古代官方历法。
    
公开计算背景：[Swiss Ephemeris程序接口](https://www.astro.com/swisseph/swephprg.htm)、[干支纪日及JD说明](https://ytliu0.github.io/ChineseCalendar/sexagenary)。只作本条件模型说明，不作为古代命书来源准入。
    
以1900年立春为固定起点，每60年累计记录；遍历节气月与每个民用日的全部13段时支区间的正长度交集，非仅在每日午时或固定整点抽样。因此在数值求根精度之内，交节落在时辰中也保留两侧可达组合。实际容器Python运行两次（600年及240年截取复验），前240年统计一致：
    
|截止立春（不含）|累计年数|00:00换日可达|23:00换日可达|
|---|---:|---:|---:|
|1960|60|264356|263695|
|2020|120|389919|389259|
|2080|180|514050|513727|
|2140|240|518400|518400|
    
首次在逐年截止的累计统计中达到上界均为2140立春（不宣称确定最后缺失组合的精确时刻）。首两段60年单独覆盖分别为264356/264355（00:00）及263695/263695（23:00），两段交集分别为138792及138131；核并集公式得389919及389259。600年运行至2500立春，两政策仍均为518400。故名义干支上界在此特定现代长区间模型可达到，但单一60年周期不能遍历全部组合。1900至2140的结果不可推广成所有任意240年窗口必满，不能把1900前后现代回算当成宋元实际历书。
    
## 3. 实际复算核心（Python）
    
```python
import swisseph as s, math
s.set_ephe_path('')
def crossing(y,m):
    target=(315+30*m)%360
    guess=s.julday(y,2,4,4)+m*30.44
    def delta(t):
        x,fl=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)
        assert fl&s.FLG_MOSEPH
        return (x[0]-target+180)%360-180
    a,b=guess-6,guess+6
    assert delta(a)<0<delta(b)
    for _ in range(30):
        c=(a+b)/2
        if delta(c)<0:a=c
        else:b=c
    return (a+b)/2+8/24
bins=[(0,1,0)]+[(2*i-1,2*i+1,i) for i in range(1,12)]+[(23,24,0)]
assert (int(s.julday(1949,10,1,12))+49)%60==0
assert (int(s.julday(2019,1,27,12))+49)%60==0
for policy in ('midnight','23:00'):
    seen=set(); block=set(); blocks=[]; sample=None
    a=crossing(1900,0)
    for y in range(1900,2140):
        for m in range(12):
            b=crossing(y,m+1) if m<11 else crossing(y+1,0)
            ym=((y-4)%60)*12+m
            for n in range(math.floor(a+0.5),math.ceil(b+0.5)):
                start=n-0.5
                for lo,hi,hh in bins:
                    if max(a,start+lo/24)<min(b,start+hi/24):
                        d=(n+49+(policy=='23:00' and lo==23))%60
                        code=ym*720+d*12+hh
                        seen.add(code);block.add(code)
            a=b
        if len(seen)==518400 and sample is None:
            sample=y+1
            print('first full through lichun',sample)
        if (y-1899)%60==0:
            print(y+1,len(seen),len(block))
            if len(blocks)<2:blocks.append(block.copy())
            block.clear()
    print('intersection',len(blocks[0]&blocks[1]))
    assert len(seen)==518400
```
    
结果只是条件式可达空间和同一换日政策的形式反例；未执行独立天文库对算、古历适配、实际出生人口频率或命运预测检验。不据计数判断古书作者明确采用现代五虎遁/五鼠遁，不推出日干财官或紫微星曜传承。
    
## 4. 续接
    
本轮1组有效候选（实际历法条件可达性，非重算旧笛卡尔积）。其他搜索返回已登《三命》《渊海》及方回《桐江续集》、赵江红2023、秦光永2025；复用15FF-R11方回赵文社会史专题，不将重复内容列新成果。《送毕用虎谈星命》卷27受读仅有干支五星及儒家谱系陈述，不足日干财官；未扩成外围专题。独立宋元日干术式、早期紫微安星原叶仍未取得；继续其余有独立证据价值的方向。所有NEXT、五P0不变，TRANSMISSION_IMPACT=NONE；不改权威、运行时或预测边界。
