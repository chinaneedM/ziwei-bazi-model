"""南阳堂卷六四化圈。Python 3.10+，无第三方依赖，无网络调用。"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__)
DATA = json.loads(HERE.with_name(HERE.stem + '-evidence.json').read_bytes())
B = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
S = '紫机日武同廉府阴贪巨相梁杀破昌曲辅弼'
F = '禄权科忌'
ROUTE = '195 201 208 215 225 226 234 241 247'.split()
# Sources are compared as integral tables after the inverse problem.
BOOKS = {
    '南阳堂': '廉破武日 机梁紫阴 同机昌廉 阴同机巨 贪阴弼机 武贪梁曲 日武同相 巨日曲昌 梁紫府武 破巨阴贪',
    '受读全览': '廉破武日 机梁紫阴 同机昌廉 阴同机巨 贪阴弼机 武贪梁曲 日武阴同 巨日曲昌 梁紫府武 破巨阴贪',
    'S08': '廉破武日 机梁紫阴 同机昌廉 阴同机巨 贪阴弼机 武贪梁曲 日武阴同 巨日曲昌 梁紫辅武 破巨阴贪',
    '中州': '廉破武日 机梁紫阴 同机昌廉 阴同机巨 贪阴日机 武贪梁曲 日武府同 巨日曲昌 梁紫府武 破巨阴贪',
}


def ck(ok, context):
    if not ok:
        raise ValueError(context)


def read(folder):
    raw = HERE.with_name(DATA['index']).read_bytes()
    ck(sha256(raw).hexdigest() == DATA['index_sha256'] ==
       '4885c3f592fe54d3b2f1eafb135d28b382f92bbec13287b50dad69086199b43b', '前编索引')
    source = json.loads(raw)
    rows = DATA['rows']
    ck(list(rows) == list(source['years']) and len(rows) == 114, '次序')
    for k, (m, h, z, *f, note) in rows.items():
        ck(1 <= m <= 12 and all(len(v) == 1 and v in B for v in (h, z)), k)
        ck(len(f) == 4 and all(set(v) <= set(B) for v in f), k)
        if k in source['geng']:
            ck([z, *f] == [source['geng'][k][i] for i in ['紫微', *F]], k)
    if folder:
        for n in [76, 77, *range(193, 251)]:
            name = f'nanyang-{n:03}.jpg'
            entry = source['pages'][name]
            raw = (folder / name).read_bytes()
            ck(len(raw) == entry['size'] and sha256(raw).hexdigest() == entry['sha256'], name)
        print('60 JPEG OK')
    return rows, {k: v[0] for k, v in source['years'].items()}


def layout(m, hour, purple):
    h, z = B.index(hour), B.index(purple)
    offsets = [z + j for j in (0, -1, -3, -4, -5, -8)]
    offsets += [4 - z + j for j in (0, 1, 2, 3, 4, 5, 6, 10)]
    offsets += [10 - h, 4 + h, m + 3, 11 - m]
    return dict(zip(S, (B[i % 12] for i in offsets), strict=True))


def identify(rows, stems, verbose=True):
    # All four columns solved separately. No "use each star only once" rule.
    cells = {k: layout(*r[:3]) for k, r in rows.items()}
    clean = [k for k, r in rows.items() if all(len(v) == 1 for v in r[3:7])]
    ck(set(rows) - set(clean) == {'196L', '200L', '204R', '224L', '240R'}, '完整图')
    possible = {k: [{s for s in S if cells[k][s] == v} for v in rows[k][3:7]]
                for k in clean}

    def solve(keys):
        sets = [set.intersection(*(possible[k][i] for k in keys)) for i in range(4)]
        if all(len(a) == 1 for a in sets):
            return ''.join(next(iter(a)) for a in sets)
        return None

    result, groups = {}, {}
    for g in G:
        r = [k for k in clean if stems[k] == g]
        result[g] = solve(r)
        ck(result[g] and all(solve(set(r) - {k}) == result[g] for k in r), g)
        ck(all(solve([k for k in r if k[:3] != p]) == result[g] for p in {k[:3] for k in r}),
           g + '去整幅')
        for size in (1, 2):
            groups[g] = [pair for pair in combinations(r, size) if solve(pair) == result[g]]
            if groups[g]:
                break
        ck(groups[g], g + '最少图')
        if verbose:
            print(g, len(r), result[g], size, len(groups[g]),
                  ' '.join(k for k in r if k[:3] in ROUTE))
    return result, groups, cells


def routes(groups):
    # At the 18-plate lower bound every selected scan must contribute both sides.
    # A selection can extend only if both sides still fit some minimum group.
    n = sum(len(pairs[0]) for pairs in groups.values())
    ck(n == 18, n)
    eligible = {k for pairs in groups.values() for pair in pairs for k in pair}
    mate = {k: k[:3] + ('L' if k.endswith('R') else 'R') for k in eligible}
    parent = {k: g for g, pairs in groups.items() for pair in pairs for k in pair}
    full = {k for k in eligible if mate[k] in eligible}

    def search(left, chosen):
        if not left:
            if all(mate[k] in chosen for k in chosen):
                yield tuple(sorted({k[:3] for k in chosen}))
            return
        need = {mate[k] for k in chosen} - chosen

        def valid(g):
            have = {k for k in need if parent[k] == g}
            for pair in groups[g]:
                if not have.issubset(pair):
                    continue
                if all(k in full and (mate[k] in chosen or mate[k] in pair or
                                      parent[mate[k]] in left.replace(g, '')) for k in pair):
                    yield pair

        options = {g: list(valid(g)) for g in left}
        g = min(left, key=lambda item: len(options[item]))
        for pair in options[g]:
            yield from search(left.replace(g, ''), chosen.union(pair))

    out = set(search(G, set()))
    ck(tuple(ROUTE) in out and all(len(p) == 9 for p in out), '九幅')
    return out

def check_scans(rows, stems, groups, choices):
    # Opposite order: impose only the ten stem counts, cross-check selected routes.
    full = [k for k, r in rows.items() if all(len(v) == 1 for v in r[3:7])]
    scans = [(k, k[:3] + 'L') for k in full if k.endswith('R') and k[:3] + 'L' in full]
    ck(len(scans) == 51, '双图')
    target = tuple(len(groups[g][0]) for g in G)
    use = [tuple(sum(stems[k] == g for k in pair) for g in G) for pair in scans]

    @lru_cache(None)
    def count(i, left):
        if not any(left):
            return 1
        if i >= len(scans) or sum(left) > 2 * (len(scans) - i):
            return 0
        rest = tuple(x - y for x, y in zip(left, use[i]))
        return count(i+1, left) + (count(i+1, rest) if min(rest) >= 0 else 0)

    ck(count(0, target) == 87129, '干数约束')
    ck([pair for pair in groups['辛'] if '197L' in pair] == [('197L', '249R')], '197左')
    ck([sum(p in seq for seq in choices) for p in ('197', '201', '249')] ==
       [0, 37, 120], '癸单解')
    print('满双图幅、干数可行、四十列单解', len(scans), count(0, target), len(choices))


def compare(rows, stems, cells, table):
    n = Counter()
    for k, r in rows.items():
        guess = [cells[k][s] for s in table[stems[k]]]
        n['完整'] += int(r[3:7] == guess)
        for v, exp in zip(r[3:7], guess, strict=True):
            key = '空' if not v else '单合' if v == exp else '多含' if exp in v else '相异'
            n[key] += 1
    return tuple(n[key] for key in ('单合', '多含', '相异', '空', '完整'))


def main():
    parser = ArgumentParser()
    parser.add_argument('--dir', type=Path, help='放有原文件名的60件JPEG的目录')
    args = parser.parse_args()
    rows, stems = read(args.dir)
    ck([sum(bool(r[i]) for r in rows.values()) for i in range(3, 7)] == [111, 111, 112, 111],
       '有读数图数')
    ck(sum(len(v) for r in rows.values() for v in r[3:7]) == 446, '圈数')
    result, groups, cells = identify(rows, stems)
    choices = routes(groups)
    ck(len(choices) == 157 and set.intersection(*map(set, choices)) == {'225'}, '最少幅组合')
    check_scans(rows, stems, groups, choices)
    tables = {n: dict(zip(G, v.split(), strict=True)) for n, v in BOOKS.items()}
    ck(result == tables['南阳堂'], result)
    expected = [(444, 1, 0, 11, 109), (419, 0, 26, 11, 96),
                (412, 0, 33, 11, 89), (408, 0, 37, 11, 88)]
    for (name, table), goal in zip(tables.items(), expected, strict=True):
        got = compare(rows, stems, cells, table)
        print(name, got)
        ck(got == goal, got)
    same = [k for k, st in stems.items() if st == '壬' and cells[k]['府'] == cells[k]['辅']]
    ck(same == ['216L', '227L', '235L', '242R'], same)
    for k, m in [('219L', 2), ('225L', 2), ('243L', 1), ('208L', 12)]:
        alt = dict(cells, **{k: layout(m, *rows[k][1:3])})
        print(k, m, compare(rows, stems, alt, tables['南阳堂']))
    for k, col, value, n in [('219L', 0, 2, 157), ('225L', 0, 2, 126),
                             ('243L', 0, 1, 157), ('211R', 1, '午', 169),
                             ('211R', 1, '申', 169)]:
        trial = {key: list(r) for key, r in rows.items()}
        trial[k][col] = value
        inverse, other, _ = identify(trial, stems, False)
        count = len(routes(other))
        ck(inverse == result and count == n, (k, value))
        print('敏感度', k, value, count)
    for value in ('权', '忌'):
        alt = {k: list(r) for k, r in rows.items()}
        alt['204R'][3 + F.index(value)] += '未'
        print('未淡圈', value, compare(alt, stems, cells, tables['南阳堂']))


if __name__ == '__main__':
    main()
