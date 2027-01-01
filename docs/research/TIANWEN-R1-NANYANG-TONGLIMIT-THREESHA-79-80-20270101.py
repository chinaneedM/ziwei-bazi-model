"""南阳堂卷三。条件推演与有名星的可识别性，不生成正式星表。"""
from itertools import product, permutations
from pathlib import Path
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
H = '命兄妻子财疾迁奴官田福父'
GROUPS = [('寅午戌','亥卯未','亥子丑'), ('申子辰','巳酉丑','巳午未'),
          ('亥卯未','申子辰','申酉戌'), ('巳酉丑','寅午戌','寅卯辰')]


def childhood():
    first = [-H.index(p) % 12 for p in '命财疾妻福官']
    assert first == [0,8,7,10,2,4]
    for anchor in range(12):
        sixth = (anchor + first[-1]) % 12
        following = [(sixth + dt) % 12 for dt in range(10)]
        assert following[8] == anchor
        assert H[(anchor-following[9]) % 12] == '父'
        assert all((sixth + 9*k) % 12 != anchor for k in range(12))
        assert all((anchor + 3 + 9*k) % 12 == anchor for k in (1,5,9))
    end = {a:(4+a-6) % 12 for a in range(6,16)}
    print('6..15', ''.join(H[-v % 12] for v in end.values()))
    paths = [s for s in product([0,1],repeat=9) if (4+sum(s)) % 12 == 0]
    assert len(paths) == 9
    assert {s.index(0)+7 for s in paths} == set(range(7,16))
    assert all((4+sum(s)) % 12 != 0 for s in product([-1,1],repeat=9))
    assert {a for a in range(7,16) if end[a] == 0} == {14}
    print('single hold arrivals', [s.index(0)+7 for s in paths])


def named():
    assert sorted(''.join(g[0] for g in GROUPS)) == sorted(Z)
    fixed, rotated = {}, {}
    for years, target, other in GROUPS:
        assert set(target) & set(other) == {target[0]} == {other[0]}
        assert target[0] in '寅申巳亥'
        for i,y in enumerate(years):
            f = Z.index(y)
            angles = ''.join(Z[(f+k)%12] for k in (-3,1,5))
            assert angles == target[i:] + target[:i]
            fixed[y], rotated[y] = target, angles
    assert all(set(fixed[y]) == set(rotated[y]) for y in Z)
    same = [y for y in Z if fixed[y] == rotated[y]]
    assert set(same) == set('寅申巳亥')
    assert sum(a!=b for y in Z for a,b in zip(fixed[y],rotated[y])) == 24
    print('申子辰', [(y,fixed[y],rotated[y]) for y in '申子辰'])
    # A distinct permutation for each of four lines, held fixed within each line.
    choices = [list(permutations(t)) for y,t,o in GROUPS]
    assignments = list(product(*choices))
    assert len(assignments) == 1296
    for n in range(5):
        survive = [m for m in assignments if all(m[j][0] == GROUPS[j][1][0] for j in range(n))]
        assert len(survive) == 2**n * 6**(4-n)
    assert len([m for m in survive if all(m[j][1] == GROUPS[j][1][1] for j in range(4))]) == 1
    # No two consecutive addresses on a 12-ring can both be in any one target.
    assert not any({Z[k], Z[(k+d)%12]} <= set(t)
                   for _,t,_ in GROUPS for k in range(12) for d in (-1,1))


def run():
    childhood()
    named()


def verify_scans(folder):
    import json
    import hashlib
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    prior = manifest.with_name('TIANWEN-R1-NANYANG-AN-LUSHAN-KONG-YUNFU-20261230-evidence.json')
    old = json.loads(prior.read_text(encoding='utf8'))['sources']
    data = json.loads(manifest.read_text(encoding='utf8'))
    assert [v['page'] for v in data.values()] == [73,74,77,79,80]
    for name, meta in data.items():
        ident = f"{meta['page']:03d}"
        assert name == 'ny' + ident + '.jpg'
        assert meta['url'].endswith('/nanyang-' + ident + '.jpg')
        assert all(meta[k] == old['A' + ident + '.jpg'][k] for k in ('url','bytes','wh','sha256'))
        if folder is not None:
            content = (folder / name).read_bytes()
            assert len(content) == meta['bytes']
            assert hashlib.sha256(content).hexdigest() == meta['sha256']
    print(len(data), 'prior fingerprints matched', 'and files checked' if folder else '')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    run()
    verify_scans(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
