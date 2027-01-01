from pathlib import Path
import sys

G,Z='甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
cycle=[G[i%10]+Z[i%12] for i in range(60)]


def paircheck(x):
    assert all(a in cycle for a in x)
    y,m,d,h=x
    gm = (2*G.index(y[0])+2+(Z.index(m[1])-2)%12)%10
    gh = (2*G.index(d[0])+Z.index(h[1]))%10
    return G[gm]+m[1],G[gh]+h[1]


def direct(i):
    # Male, from the pillar with same stem and opposite branch.
    return (i+30+(1 if i%2==0 else -1))%60


def run():
    wu = '己卯 壬申 己巳 甲戌'.split()
    other = '己卯 甲申 己巳 甲戌'.split()
    teng = '乙丑 壬午 乙丑 壬午'.split()
    assert paircheck(wu)==paircheck(other)==('壬申','甲戌')
    assert paircheck(teng)==('壬午','壬午')
    edits=[]
    for i in range(4):
        for g in G:
            x=other.copy()
            x[i]=g+x[i][1]
            if x[i]!=other[i] and x[i] in cycle and paircheck(x)==(x[1],x[3]):
                edits.append((i,x[i]))
    assert edits==[(0,'乙卯'),(1,'壬申')]
    print('one stem edits',edits)
    assert {cycle[direct(i)] for i in [0,1]}=={'乙未','甲午'}
    assert cycle[direct(0)]=='乙未' and cycle[direct(1)]=='甲午'
    assert all(direct(direct(i))==i for i in range(60))
    assert all(cycle[direct(i)][0]==G[(i%10)^1] for i in range(60))
    left = {i for i in range(60) if cycle[i][1] in '子丑'}
    fixed = {i:cycle.index('乙未' if i%12==0 else '甲午') for i in left}
    assert sum(fixed[i]==direct(i) for i in left)==2
    for x in [wu,other,teng]:
        out=[]
        for i in [0,2]:
            p=cycle[direct(cycle.index(x[i]))]
            assert p[1]==x[i+1][1] and p!=x[i+1]
            out.append((p,x[i+1]))
        print(x,out)
    assert {p for p in cycle if p[1]=='午'}-{'甲午'}=={'丙午','戊午','庚午','壬午'}
    assert {p for p in cycle if p[1]=='未'}-{'乙未'}=={'丁未','己未','辛未','癸未'}


def verify_scans(folder):
    import fitz
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if 'decoder' in book:
            from subprocess import check_output
            path = folder / (tag + '.djvu')
            assert path.stat().st_size == book['bytes']
            assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
            assert int(check_output(['djvused',str(path),'-e','n'])) == book['pages']
            for r in book['images']:
                raw = check_output(['ddjvu','-page='+str(r['page']),'-format=pgm',str(path),'-'])
                assert (len(raw),sha256(raw).hexdigest()) == (r['pgm_bytes'],r['pgm_sha256'])
            print(tag, len(book['images']), 'verified')
            continue
        path = folder / (tag + '.pdf')
        assert path.stat().st_size == book['bytes']
        assert sha256(path.read_bytes()).hexdigest() == book['source_sha256']
        with fitz.open(path) as pdf:
            assert len(pdf) == book['pages']
            for r in book['images']:
                image, = (im for im in pdf[r['page']-1].get_images() if im[0] == r['xref'])
                assert (image[0], image[2], image[3], image[8]) == (
                    r['xref'], r['width'], r['height'], r['encoding'])
                data = pdf.xref_stream_raw(image[0])
                assert (len(data), sha256(data).hexdigest()) == (
                    r['encoded_bytes'], r['stream_sha256'])
        print(tag, len(book['images']), 'verified')


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    run()
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
