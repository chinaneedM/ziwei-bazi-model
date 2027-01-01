"""Bounded LCS comparison of selected received-text 本朝 title sequences.

This is descriptive only. It does not establish a shared physical copy,
direct borrowing, or transmission direction.
"""

NCL_NEIGE = [
    "皇明祖训", "祖训条章", "大明宗谱", "御制诗", "大明宗系", "大明帝纪", "御注道德经", "大诰武臣", "资世通训", "玉音",
    "戒酒文", "圣学心法", "为善阴骘", "孝顺事实", "历代臣鉴",
    "五经四书性理大全", "新编类书", "新编会要", "新编礼书",
    "新编历代故事", "历代君臣事实", "新编相鉴", "新编琴书集成",
    "劝世嘉言", "贞烈事实", "存心录", "精诚录", "忠义录",
    "翊运录", "诸王事要", "历代公主录", "外家积庆图录",
    "外戚事鉴", "功臣铁券", "大明礼制", "大明集礼",
    "洪武七政躔度", "天象类集", "洪武四年七政躔度",
    "天象录", "洪武大统历", "洪武五更中星",
    "洪武五更凌犯", "永乐大统", "永乐七政躔度",
]

MIGE = [
    "皇明祖训", "祖训条章", "大明宝训", "大明宗谱", "大明谱系",
    "大明帝纪", "御制诗集", "御注道德经", "大诰武臣",
    "资世通训", "玉音", "戒酒文", "玉华宝鉴", "圣学心法",
    "为善阴骘", "赐诸蕃书诏敕", "孝顺事实", "孝慈高后传",
    "历代臣鉴", "五经四书性理大全", "新编类书", "仁孝皇后内训",
    "新编会要", "新编礼书", "仁孝皇后梦感经", "历代故事",
    "历代君臣事实", "新编相鉴", "琴书集成", "劝世嘉言",
    "贞烈事实", "存心录", "臣戒录", "翊运录", "历代公主录",
    "诸王事要", "古今列女传", "武臣鉴戒", "储君昭鉴录",
    "文华宝鉴", "戚事鉴", "大明礼制", "大明集礼",
    "礼仪定式", "稽古定制", "冠服图", "朝服图",
    "天象类集", "回回大统历", "七政躔度", "清类天文",
    "今野书纪", "卜事字官制",
]


def lcs(left, right):
    rows, cols = len(left), len(right)
    dp = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            if left[i] == right[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
    i = j = 0
    seq = []
    while i < rows and j < cols:
        if left[i] == right[j]:
            seq.append(left[i])
            i += 1
            j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1
    return dp[0][0], seq


def run():
    score, sequence = lcs(NCL_NEIGE, MIGE)
    assert len(NCL_NEIGE) == 45
    assert len(MIGE) == 53
    assert score == 27
    normalized_ncl = ["历代故事" if x == "新编历代故事" else x for x in NCL_NEIGE]
    normalized_score, normalized_sequence = lcs(normalized_ncl, MIGE)
    assert normalized_score == 28
    assert sequence[-1] == "天象类集"
    print("NCL04973A / CADAL02053257 exact 本朝 selected LCS:", score)
    print("Conditional normalized LCS (新编历代故事 = 历代故事):", normalized_score)
    print("Matched sequence:", "、".join(sequence))
    print("WARNING: selected received-text ranges only; no stemmatic inference.")


if __name__ == "__main__":
    run()
