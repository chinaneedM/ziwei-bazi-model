"""Observed pairs are independent of birth / death captions in this check."""
import sys
from pathlib import Path

Z = '子丑寅卯辰巳午未申酉戌亥'
STEMS = '甲乙丙丁戊己庚辛壬癸'
STARTS = {'申子辰':'戌','巳酉丑':'未','寅午戌':'辰','亥卯未':'丑'}
# page -> actual 太歲, 小限. No substitution of the caption at p494.
SEEN = {388:'申午',410:'申午',416:'戌申',419:'寅子',434:'寅子',465:'寅子',
        469:'亥酉',471:'子戌',491:'酉酉',492:'丑丑',493:'卯午'}


def pairs(d):
    output = set()
    for group, start in STARTS.items():
        for branch in group:
            y, s = Z.index(branch), Z.index(start)
            assert s==(10-3*y)%12
            for n in range(12):
                output.add(Z[(y+n)%12]+Z[(s+d*n)%12])
    return output


def blades(stem):
    lu=Z.index("寅卯巳午巳午申酉亥子"[STEMS.index(stem)])
    return Z[(lu+1)%12]+Z[(lu-1)%12]


def engine_check():
    from types import SimpleNamespace
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
    from fortune_training.ziwei_chart.temporal import ZiweiTemporalEngine, Sex
    for sex,d in ((Sex.MALE,1),(Sex.FEMALE,-1)):
        real=set()
        for y,b in enumerate(Z):
            ctx=SimpleNamespace(sex=sex,ziwei_birth_year_branch=b)
            for k in range(12):
                got=ZiweiTemporalEngine.minor_limit_frame(ctx,k+1).active_address.branch
                real.add(Z[(y+k)%12]+got)
        assert real==pairs(d)
    print('Engine minor-limit comparison: two sets agree')


def run():
    forward, reverse=pairs(1),pairs(-1)
    assert len(forward)==36 and len(reverse)==72 and forward<reverse
    assert reverse=={x+y for i,x in enumerate(Z) for j,y in enumerate(Z) if (j-i)%2==0}
    assert {p for p,s in SEEN.items() if s not in reverse}=={493}
    assert all(s in forward for p,s in SEEN.items() if p<491)
    assert {s[1] for s in reverse if s[0]=='卯'}==set('丑卯巳未酉亥')
    assert {s[1] for s in forward if s[0]=='卯'}==set('丑巳酉')
    # 甲子 start at 戌, each possible annual branch checked in both directions.
    assert [Z[k] for k in range(12) if Z[(10-k)%12]=='午']==['辰']
    assert [Z[k] for k in range(12) if Z[(10+k)%12]=='午']==['申']
    assert blades('甲')=='卯丑' and blades('癸')=='丑亥'
    choices=[STEMS[k%10]+Z[k%12] for k in range(60)
             if Z[k%12]=='卯' and set(blades('甲')) & set(blades(STEMS[k%10]))]
    assert choices==['癸卯']
    print('PASS: distinct pairs forward 36 reverse 72. 卯午 impossible, overlap conditional:', choices)
    if '--engine' in sys.argv:
        engine_check()


def verify_scans(folder):
    import json
    from hashlib import sha256
    manifest = Path(__file__).with_name(Path(__file__).stem + '-evidence.json')
    for tag, book in json.loads(manifest.read_text(encoding='utf8')).items():
        if tag.endswith(('.jpg','.webp','.json')):
            data = (folder/tag).read_bytes()
            assert len(data)==book['bytes'] and sha256(data).hexdigest()==book['sha256']
            if tag.endswith('.json'):
                canvases = json.loads(data)['sequences'][0]['canvases']
                assert len(canvases)==book['count']
                for row in book['canvases']:
                    c = canvases[row['canvas']-1]
                    assert c['@id']==row['id']
                    assert c['images'][0]['resource']['@id']==row['url']
            else:
                from PIL import Image
                with Image.open(folder/tag) as im:
                    assert list(im.size)==book['wh']
                    im.verify()
            print(tag, 'verified')
            continue
        assert tag in ('nyp','mz73','cx73','pei73')
        import fitz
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
    if len(sys.argv)>1 and sys.argv[1]!='--engine':
        verify_scans(Path(sys.argv[1]))
