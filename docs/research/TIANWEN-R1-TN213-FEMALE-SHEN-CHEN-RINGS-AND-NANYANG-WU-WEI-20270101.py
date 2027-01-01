from pathlib import Path
import sys

P = "巳午未申酉戌亥子丑寅卯辰"
Z = "子丑寅卯辰巳午未申酉戌亥"
# Transcribed in paper order. 巳/已/己 normalized within a branch ring.
READ = {"44":("申","丑子亥戌酉申未午巳辰卯寅"),
        "55+56":("辰","酉申未午巳辰卯寅丑子亥戌")}


def models(birth, cells):
    # Enumerate starting palace and direction using the observed labels only.
    return {(start,d) for start in Z for d in (-1,1)
            if all((Z.index(p)-Z.index(start)-d*(Z.index(label)-Z.index(birth)))%12==0
                   for p,label in cells.items())}


def run():
    for key,(b,ring) in READ.items():
        assert len(ring)==12 and set(ring)==set(Z)
        cells=dict(zip(P,ring))
        assert models(b,cells)=={("戌",-1)}
        # Exclude the two target cells, then also drop the ambiguous 巳 form.
        rest = {p:x for p,x in cells.items() if p not in "午未" and x!="巳"}
        assert models(b,rest)=={("戌",-1)}
        assert models(b,{p:cells[p] for p in "午未"})=={("戌",-1)}
        offsets = [(Z.index(cells[p])-Z.index(b))%12 for p in "午未"]
        assert offsets==[4,3]
        at40 = Z[(Z.index(b)+39)%12]
        assert P[ring.index(at40)]=="未"
        print(key, b, '午未',cells["午"],cells["未"],'age 40 label', at40)
    assert Z[(Z.index('子')+39)%12]=='卯'
    assert Z[(Z.index('戌')-39)%12]=='未'
    assert Z[(Z.index('午')+39)%12]=='酉'
    assert Z[(Z.index('戌')+39)%12]=='丑'
    print('PASS: two observed rings, same relative year positions. 子 year remains a projection.')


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
    if len(sys.argv)>1:
        verify_scans(Path(sys.argv[1]))
