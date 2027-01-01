"""Importable comparison helpers for bounded Ming-catalogue title-sequence tests.

Descriptive only; no stemmatic inference.
"""

WENYUANGE = [
    "五星秘訣", "虛實五星", "排星要用", "三辰通載", "三辰隱形經",
    "七政續論", "八卦飛星", "步天經", "紫微照膽經", "洞玄經",
    "百中經", "銅板經", "玉函", "消息賦", "變化賦", "中天八卦",
    "紫微千金賦", "紫微真數", "紫堂星數", "黃金尺賦", "天地一覽", "紫微數",
]

LUZHUTANG_2970072 = [
    "三命指迷賦", "蘭臺妙選", "星實", "五星集要", "五星安鑑覽",
    "五星秘訣", "排星要用", "三辰隱形經", "八卦飛星", "紫微照膽經",
    "紫微星數", "紫微數",
]

MIGE_RECEIVED = [
    "子平四訣", "子平淵源", "通變淵源", "洞微淵源", "寸金易鑑",
    "玉照定真經", "三命指迷賦", "鬼谷子遺文", "蘭臺妙選", "星命五總訣",
    "命總樞", "五星集要", "五星鐵體", "五星要覽統宗", "五星秘訣",
    "虛實五星", "排星要用", "三辰通載", "三辰隱形經", "七政緒餘",
    "八卦飛星", "紫微照膽經", "洞徼玉冊易占", "周易古占法", "周易尚占",
]

def longest_common_subsequence(left, right):
    rows, cols = len(left), len(right)
    dp = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            if left[i] == right[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
    i = j = 0
    sequence = []
    while i < rows and j < cols:
        if left[i] == right[j]:
            sequence.append(left[i])
            i += 1
            j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1
    return dp[0][0], sequence

def variant_aware_mige(sequence):
    # Sensitivity scenario only: 七政緒餘 is conditionally mapped to 七政續論.
    return ["七政續論" if item == "七政緒餘" else item for item in sequence]

def run():
    wm = longest_common_subsequence(WENYUANGE, MIGE_RECEIVED)
    lm = longest_common_subsequence(LUZHUTANG_2970072, MIGE_RECEIVED)
    wl = longest_common_subsequence(WENYUANGE, LUZHUTANG_2970072)
    wm_variant = longest_common_subsequence(WENYUANGE, variant_aware_mige(MIGE_RECEIVED))
    assert (wm[0], lm[0], wl[0], wm_variant[0]) == (7, 8, 6, 8)
    assert "紫微照膽經" in WENYUANGE
    assert "紫微照膽經" in LUZHUTANG_2970072
    assert "紫微照膽經" in MIGE_RECEIVED
    print("Exact LCS Wenyuange/Mige:", wm[0], wm[1])
    print("Exact LCS LüzhuTang2970072/Mige:", lm[0], lm[1])
    print("Exact LCS Wenyuange/LüzhuTang2970072:", wl[0], wl[1])
    print("Conditional 七政 variant LCS Wenyuange/Mige:", wm_variant[0], wm_variant[1])
    print("WARNING: selected received-text excerpts only; no borrowing direction or genealogy inferred.")

if __name__ == "__main__":
    run()
