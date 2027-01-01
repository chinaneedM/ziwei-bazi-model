# 《星学枢要》四月寅时与甲子月寅时，安命遇到“太阳先过月将”怎么办

2027-01-01｜紫微源流考，兼校八字命宫参照。父 44d45e6c6b5cbfe4addbae8b017be48b7da8fc4a，研究树 b8308ac6268e727a6bc518c84a2e8eb9ce1ab865。按 ANMING、太阳、月将、四月寅时、甲子月寅时、起通回查两史、图谱、旧专题、正文和 JSON。23词查询根及408分片2040条，命中17文件未截断。复用[15AU 跨书原例](TIANWEN-15AU-YUANHAI1600-XUDAOZANG1607-CROSS-SYSTEM-ANMING-MECHANICAL-BRIDGE-R1.md)、[15CH 宫度问题](TIANWEN-15CH-XINGMING-ZONGKUO-PALACE-DEGREE-AND-ATTRIBUTION-R1.md)、[起通旧辨](TIANWEN-R1-YUANHAI-QITONG-MONTH-STEM-YEAR-STEM-REFERENCE-20270101.md)、[PR395 补证](TIANWEN-R1-PR395-RESEARCH-SUPPLEMENTS-ARCHIVE-20261231.md)。新增同一册的两处实读、小注和两例的辨别能力。算法同形、年干疑问均已有讨论。

## 夹注在什么位置

沿用[内阁文库370-0040第27册](https://upload.wikimedia.org/wikipedia/commons/3/31/NAJDA-370-0040_%E7%99%BE%E5%AE%B6%E5%90%8D%E6%9B%B8_27.pdf#page=69)《新刻星學樞要》卷上。[第76幅](https://upload.wikimedia.org/wikipedia/commons/3/31/NAJDA-370-0040_%E7%99%BE%E5%AE%B6%E5%90%8D%E6%9B%B8_27.pdf#page=76)末遁月，[第77幅](https://upload.wikimedia.org/wikipedia/commons/3/31/NAJDA-370-0040_%E7%99%BE%E5%AE%B6%E5%90%8D%E6%9B%B8_27.pdf#page=77)右先遁时并列掌诀，左半起安命法，继起胎法。安命先子上正月，亥二月，戌三月。例中四月在酉，在酉标出生的寅时，向前一位到戌标卯，遂安命戌。戌宫坐命下双行小字，接读作「其法又以節氣遲早，若太陽先過月將，當以太陽為準，不拘此」。断句为今加。放大左半可见「月」在小字右行末，「將」在左行首，后接「當以」。不可把两行误接成“过月宫”，也不把此注挪到起胎。

[第78幅](https://upload.wikimedia.org/wikipedia/commons/3/31/NAJDA-370-0040_%E7%99%BE%E5%AE%B6%E5%90%8D%E6%9B%B8_27.pdf#page=78)起通首例又见甲子月寅时卯上安命。月支子按正月建寅是十一月，起点寅，标寅至卯，命卯。两例都没有实年、日及太阳实躔，不能用来验证触发小注的日期。[《星學正傳》同章 NA09025](https://www.shidianguji.com/book/NA09025/chapter/1m6t72khnkx86) 电子层 L16–26在逢卯安命后接太阴安身，L42–46又见甲子月例。该段没有显示上述夹注，不能推整书不用。亦不能把太阴安身移填到《枢要》这里。

## 仅凭两条原例，哪些条件能确定

取子为0，月序 m 从1起，时支 h。在名义月起点 1−m 上标 h，顺行至卯得 4−m−h（模12）。倒置为标卯数到生时，四月寅时会落申，十一月寅时会落丑。两种走法在144个组合中仍有24个重合，只发生在卯、酉时。

进一步暂不读口诀，在 a×月序+b×时支+c 的1728种模12写法中，两例月差7、命差−7，7与12互素，足以锁定 a 为−1。两例都是寅时，b 的12种取法却全部能配出常数。若同书再有正月酉时命午这样的异时例，时差7才足以筛至唯一的 (11,11,4)。该例取自15CH所录他书，仅作选例演示，不把异书拼成同一体系的证明。

若太阳所指起点比月序位置少一宫，其他步骤保持，则酉改申，四月例由戌到酉。寅改丑，十一月例由卯到寅。十二种起点偏差各验144组，输出逐一等量偏移。这只是“以太阳为准”按换起点理解的结果。原注没有给具体太阳度、历元、节或中气换界、闰月或太阳迟过的反向处理，不能据此统一八字月柱、六壬换将和两系斗数安命。后续有带日时与明确过将位置的实案才重开日期判断。

[影像清单](TIANWEN-R1-XINGXUE-SHUYAO-ANMING-SOLAR-MONTH-GENERAL-20270101-evidence.json)标出本册来源、整件和图像流摘要。[复算](TIANWEN-R1-XINGXUE-SHUYAO-ANMING-SOLAR-MONTH-GENERAL-20270101.py)可直接用 Python 3 执行。另传含 b27.pdf 的目录，安装 PyMuPDF 后可校验各页身份，文字须人工复核。 六权威、NEXT、69 OPEN 五P0及排盘核心 CLOSED 不动。TRANSMISSION_IMPACT=NONE。
