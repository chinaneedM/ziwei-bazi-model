"""徐题署本四路页图索引及人工读字复算。默认离线，--page S79 可打印原定位与图链。"""

import argparse
from itertools import combinations

# 文件名、Commons 图路径前缀、实际取得的缩图名义宽度（按数字幅）
FILES = {
    'W': ('文淵閣四庫全書_0809冊.djvu', 'a/a2', dict.fromkeys((164, 172, 173, 174), 1280)),
    'M': ('NLC892-412000005065-5567_墨海金壺_第116冊.pdf', 'a/a5',
          {4: 1280, 5: 1280, 6: 1280, 27: 1280, 28: 960, 31: 1280}),
}
for key, name, prefix in [
    ('S', 'CADAL08000350_守山閣叢書·子部·李虛中命書_珞琭子三命消息賦注.djvu', '8/84'),
    ('B', 'CADAL01036329_補守山閣叢書·李虛中命書補守山閣叢書·珞琭子賦注補守山閣叢書·珞琭子賦注.djvu', '4/4d'),
]:
    widths = dict.fromkeys((76, 77, 78, 79, 80, 122, 123, 124, 129, 130), 960)
    widths[124] = 1920
    FILES[key] = (name, prefix, widths)


def locators():
    for work, (name, prefix, widths) in FILES.items():
        for page, width in widths.items():
            if work == 'W':
                ref = f'https://zh.wikisource.org/wiki/Page:{name}/{page}'
            else:
                ref = f'https://commons.wikimedia.org/w/index.php?page={page}&title=File:{name}'
            img = (f'https://thumb.wikimedia.org/wikipedia/commons/thumb/{prefix}/'
                   f'{name}/page{page}-{width}px-{name}.jpg')
            yield f'{work}{page}', (ref, img)


# 人工录自四路影件，依次取长生后用字、枚举词序、天元所属和实例用词。排除异体差。
READINGS = {
    'W164': ('官長生官庫官', '或有官印', '甲日天元屬木', '取金為官印'),
    'M6':   ('官長生官庫官', '或有印官', '甲日天元屬水', '取金為官印'),
    'S79':  ('官長生官庫官', '或有印官', '甲日天元屬水', '取金為官印'),
    'B79':  ('官長生庫庫官', '或有印官', '甲日天元屬水', '取金為官印'),
}
FIELDS = ('长生后字', '枚举词序', '甲日所属', '实例用词')


def main():
    index = dict(locators())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--page', choices=sorted(index))
    page = parser.parse_args().page
    if page:
        print(*index[page], sep='\n')
        return
    if len(index) != 30 or not READINGS.keys() <= index.keys():
        raise ValueError('页图索引遗漏')
    # 只验证实际抽读范围内的幅位匹配。右半取 2m+67，左半取 2m+68。
    pairs = [(4, '左', 76), (5, '右', 77), (5, '左', 78), (6, '右', 79),
             (6, '左', 80), (27, '左', 122), (28, '右', 123), (28, '左', 124),
             (31, '右', 129), (31, '左', 130)]
    for m, side, n in pairs:
        if n != 2*m + (67 if side == '右' else 68) or not {
            f'M{m}', f'S{n}', f'B{n}'
        } <= index.keys():
            raise ValueError((m, side, n))
    print(f'索引 {len(index)} 幅，墨海与两守山核读对应 {len(pairs)} 处')
    for a, b in combinations(READINGS, 2):
        diff = [f for f, x, y in zip(FIELDS, READINGS[a], READINGS[b]) if x != y]
        print(a, b, '、'.join(diff) or '四处同读')


if __name__ == '__main__':
    main()
