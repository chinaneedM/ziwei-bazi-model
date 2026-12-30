"""卷三昼夜气象。只检查有限文字条件与模型是否可分。--dir 可核原件。"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def check(test, name):
    if not test:
        raise ValueError(name)


def audit(folder):
    data = json.loads(Path(__file__).with_name(Path(__file__).stem + '-evidence.json').read_text(encoding='utf-8'))
    items = data['images']
    check(len(items) == 5, 'copies')
    n, q, k, c, g = [items[key]['reading'] for key in
                     ('209348.pdf', '114408.pdf', 'k3.pdf', 'cnt.pdf', 'gc1.pdf')]
    check(k == c == g == ['使水','故','祿','無','只','無','祿鬼'], 'block')
    check(n == ['使水','敗','六','先','只','無','鬼祿'] and
          q == ['使鬼水','敗','六','先','則','無','鬼祿'], 'N/Q')
    if folder is None:
        return
    import fitz
    count = 0
    for name, item in items.items():
        path = folder / name
        check(path.stat().st_size == item['bytes'] and
              sha256(path.read_bytes()).hexdigest() == item['sha256'], name)
        with fitz.open(path) as doc:
            check(len(doc) == item['total'], name)
            for page, loc in item['pages'].items():
                img, = doc[int(page)-1].get_images()
                check((img[0], img[2], img[3], img[8]) ==
                      tuple(loc[k] for k in ('xref','width','height','filter')), (name, page))
                raw = doc.xref_stream_raw(img[0])
                check(len(raw) == loc['bytes'] and sha256(raw).hexdigest() == loc['sha256'], (name, page))
                count += 1
    check(count == 12, 'image count')
    print('5 PDFs / 12 compressed image streams PASS')


STEMS, WX = '甲乙丙丁戊己庚辛壬癸', '木火土金水'
# 先所见、后某人。昼夜的官鬼字样只读七对。末一对分开。
CASES = {'甲戊':'鬼官','乙己':'官鬼','丙庚':'鬼官','丁辛':'官鬼',
         '戊壬':'鬼官','辛乙':'官鬼','壬丙':'鬼官','癸丁':'非?'}
PHASE = ('木土','金木','火水','木火','土火','土土','金金','水金','水木','火水')
CONTROL = {'木土','火金','土水','金木','水火'}


def element(i, h, vary):
    return (i + 2) % 5 if vary and i % 2 != h else i // 2


def compute(pair, h, mask):
    a, b = map(STEMS.index, pair)
    u, v = element(a, h, mask & 1), element(b, h, mask & 2)
    first = (v - u) % 5 == 2
    direct = (PHASE[a][h] if mask & 1 else WX[a//2]) + (PHASE[b][h] if mask & 2 else WX[b//2])
    check(first == (direct in CONTROL), (pair,h,mask))
    return first


def main():
    cli = ArgumentParser()
    cli.add_argument('--dir', type=Path)
    audit(cli.parse_args().dir)
    for i in range(10):
        check(''.join(WX[element(i,h,True)] for h in range(2)) == PHASE[i], i)
    check(all((STEMS.index(p[1])-STEMS.index(p[0])) % 10 == 4 for p in CASES), 'offset')
    rows = {(''.join(p), h): tuple(compute(''.join(p),h,m) for m in range(4))
            for p in product(STEMS,repeat=2) for h in range(2)}
    known = {(p,h): tag == '鬼' for p,tags in CASES.items() for h,tag in enumerate(tags) if tag != '?'}
    diff = {k for k,r in rows.items() if r[1] != r[3]}
    check(len(rows) == 200 and len(known) == 15, 'sizes')
    check(not diff.intersection((p,h) for p in CASES for h in range(2)), 'seen split')
    check(Counter(h for p,h in diff) == {0:16,1:16}, 'full split')
    check(rows['乙丁',0][1::2] == (False,True) and rows['庚甲',1][1::2] == (True,False), 'tests')
    for x in ('己','庚'):
        check(PHASE[STEMS.index(x)][0] == PHASE[STEMS.index(x)][1], 'invariants')
    for mask in range(4):
        fail = {p+str(h) for (p,h),actual in known.items() if rows[p,h][mask] != actual}
        check(len(fail) == (8,0,2,0)[mask], 'mask failures')
        if mask == 2:
            check(fail == {'乙己0','丙庚1'}, 'owner only')
        print(mask, len(known)-len(fail), '/15', sorted(fail))
    for yin, female, present in product(range(2), repeat=3):
        # 另一读法按四行各取“无/犯”两格。女反求用交换昼夜假设。
        check('昼夜'[yin ^ female ^ present] ==
              ('昼夜','夜昼','夜昼','昼夜')[2*yin+female][present], 'conditions')
    print('split 32/200, day 16, night 16. 8 conditional states PASS')


if __name__ == '__main__':
    main()
