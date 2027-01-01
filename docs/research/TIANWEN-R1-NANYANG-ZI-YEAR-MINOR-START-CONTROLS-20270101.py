"""Paper minor-limit labels. The two months only order the dates."""
from pathlib import Path
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
C = ['甲乙丙丁戊己庚辛壬癸'[i%10]+Z[i%12] for i in range(60)]
# page, birth, last year, age, printed 小限, birth month, event month
ROWS = [
    (388,'壬子','丙申',45,'午',12,2),
    (410,'戊子','丙申',69,'午',2,5),
    (416,'甲子','甲戌',71,'申',12,4),
    (419,'丙子','丙寅',51,'子',10,8),
    (434,'甲子','甲寅',51,'子',5,3),
    (465,'壬子','壬寅',51,'子',1,11),
    (469,'庚子','癸亥',84,'酉',1,5),
    (471,'壬子','庚子',49,'戌',10,1),
    (493,'甲子','癸卯',40,'午',1,9),
]


def engine_check():
    from types import SimpleNamespace
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src"))
    from fortune_training.ziwei_chart.temporal import ZiweiTemporalEngine, Sex
    for p,_,_,a,seen,_,_ in ROWS:
        ctx=SimpleNamespace(ziwei_birth_year_branch="子",sex=Sex.FEMALE if p==493 else Sex.MALE)
        got=ZiweiTemporalEngine.minor_limit_frame(ctx,a).active_address.branch
        assert got==("未" if p==493 else seen)
    print("Frozen implementation: 8 matches, 493 未 versus 午")


def run():
    assert len(ROWS)==len({r[0] for r in ROWS})==9
    assert all(b[1]=='子' and (C.index(e)-C.index(b))%60==(a-1)%60
               for _,b,e,a,*_ in ROWS)
    males=ROWS[:-1]
    def starts(rows):
        return {(z,d) for z in Z for d in (-1,1)
                if all(Z[(Z.index(z)+d*(a-1))%12]==obs for _,_,_,a,obs,*_ in rows)}
    assert starts(males)=={('戌',1)}
    assert starts([males[2],males[4]])=={('戌',1)}
    assert starts(ROWS[-1:])=={('酉',-1),('卯',1)}
    assert len({(a-1)%12 for _,_,_,a,*_ in males})==5
    # Phase shifts before / after the birthday, holding printed sex directions.
    def hits(rows,pre,post):
        return [p for p,_,_,a,obs,m,n in rows
                if Z[(10+(-1 if p==493 else 1)*(a-1+(pre if n<m else post)))%12]==obs]
    assert len(hits(males,0,0))==8 and len(hits(males,-1,0))==3
    assert len(hits(males,0,1))==5 and hits(ROWS[-1:],0,1)==[493]
    scores={(a,b):len(hits(ROWS,a,b)) for a in range(12) for b in range(12)}
    assert max(scores.values())==8 and [k for k,v in scores.items() if v==8]==[(0,0)]
    assert not hits(males,1,1)
    print("PASS 9 sexagenary pairs, 5 male offsets, shared birthday shift best 8/9")
    if "--engine" in sys.argv:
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
