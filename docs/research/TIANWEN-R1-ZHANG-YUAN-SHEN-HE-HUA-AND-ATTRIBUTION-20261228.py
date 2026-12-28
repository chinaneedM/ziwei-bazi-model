"""Audit of scoped readings. Run in place with Python 3.9+.
With --images DIR, also check the returned image bytes in DIR/<key>.
No network access or chart engine required.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

HERE = Path(__file__).resolve()
STEM = HERE.stem
G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(G[i % 10] + Z[i % 12] for i in range(60))
SLOTS = "年月日时"
PREVIOUS = "TIANWEN-R1-CHAO-ZHU-SONG-MONTH-CONTROLS-20261228-evidence.json"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def load(name):
    return json.loads(HERE.with_name(name).read_text(encoding="utf-8"))


def column(start, offset, branch):
    return G[(G.index(start) + offset) % 10] + branch


def chart(p):
    require(len(p) == 8 and all(p[i:i+2] in CYCLE for i in range(0, 8, 2)), p)
    y, m, d, h = [p[i:i+2] for i in range(0, 8, 2)]
    month = column("丙戊庚壬甲"[G.index(y[0]) % 5], (Z.index(m[1])-2) % 12, m[1])
    hour = column("甲丙戊庚壬"[G.index(d[0]) % 5], Z.index(h[1]), h[1])
    require((month, hour) == (m, h), ("month/hour", p, month, hour))
    return p[::2]


def placements(stems, pair):
    a, b = pair
    require(abs(G.index(a)-G.index(b)) == 5, pair)
    return [SLOTS[i] + SLOTS[j] for i in range(4) for j in range(i+1, 4)
            if {stems[i], stems[j]} == {a, b}]


def pattern(s):
    if s.count("辛") == 2 and s.count("丙") == 1:
        return "".join(c if c in "辛丙" else "·" for c in s)
    return None


def enumerate_forms():
    # Month branch offsets are from 寅, double-hours from 子. No real dates assumed.
    bins = Counter()
    count = 0
    for y, m, d, h in product(range(60), range(12), range(60), range(12)):
        count += 1
        s = G[y % 10] + G[(2*y+2+m) % 10] + G[d % 10] + G[(2*d+h) % 10]
        k = pattern(s)
        if k:
            bins[k] += 1
    # Independent lookup tables, collapsing six year and six day branches.
    yy = Counter(g + G[(G.index("丙戊庚壬甲"[i % 5])+m) % 10]
                 for i, g in enumerate(G) for m in range(12))
    dd = Counter(g + G[(G.index("甲丙戊庚壬"[i % 5])+h) % 10]
                 for i, g in enumerate(G) for h in range(12))
    cross = Counter()
    for a, b in product(yy, dd):
        k = pattern(a+b)
        if k:
            cross[k] += 36*yy[a]*dd[b]
    require(count == 518400 and bins == cross, "cross-count")
    require(len(bins) == 12 and sum(bins.values()) == 5508, "density")
    require([bins[k] for k in ("辛丙辛·", "辛辛丙·", "·丙辛辛", "辛辛·丙")] ==
            [360, 720, 360, 720], "four diagram rows")
    return bins


def verify(data, images):
    require(data["authority"] == "SCOPED_READING_ONLY", "scope")
    q = data["dedup"]
    require((q["commit"], q["status"], q["files"], q["records"], len(q["hits"]),
             q["truncated"]) == (data["parent"], "PASS", 409, 2040, 3, False), "receipt")
    require(q["request_blob_sha"] == "50a8989429f0ce77d2cfe7b9d3ea19d9b63851f2", "q4")
    index = {f["key"]: f for f in data["facsimiles"]}
    require(len(index) == len(set(f["sha256"] for f in index.values())) ==
            len(data["facsimiles"]) == 32, "index")
    for key, f in index.items():
        url = f["url"]
        parsed = urlsplit(url)
        require(parsed.scheme == "https" and parsed.hostname in
                ("thumb.wikimedia.org", "upload.wikimedia.org") and
                not any(c.isspace() for c in url), key)
        n = int(key[1:])
        if key[0] in "AB":
            require(f["source"] == url + "#page=" + str(n+1), key)
        else:
            require("/page" + str(n) + "-" in url and url.endswith(".jpg"), key)
            tail = f["source"].split("File:")[-1].split("Page:")[-1].split("/")[0]
            require(tail in unquote(url), key)
        require(f["bytes"] > 0 and len(bytes.fromhex(f["sha256"])) == 32, key)
        if images:
            raw = (images / key).read_bytes()
            require(len(raw) == f["bytes"] and sha256(raw).hexdigest() == f["sha256"], key)
    old = load(PREVIOUS)
    repair = {x["key"]: x["url"].split(")\n")[0] for x in old["facsimiles"]
              if "\n" in x.get("url", "")}
    require(len(repair) == 7 and repair == data["previous_url_fix"] and
            all(u.endswith(".pdf.jpg") and "\n" not in u for u in repair.values()), "url fixes")
    cases = data["cases"]
    key = json.dumps(cases, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    require(sha256(key.encode()).hexdigest() == "cd71f60217ad1660aa9e8944f5ef44c1429986d8b81100374801c91b7fd4faeb", "frozen case transcriptions")
    rows = {c["id"]: c for c in cases}
    require(len(rows) == len(cases) == 12, "case identity")
    for c in cases:
        chart(c["pillars"])
        require(set(c["witness"]) <= index.keys(), c["id"])
    expected = [["年月", "月日"], ["年日", "月日"], ["月日", "月时"],
                ["年时", "月时"], ["年日"], ["年月", "月日"], ["年月", "年时"]]
    require([placements(c["pillars"][::2], c["pair"]) for c in cases[:7]] == expected, "pairs")
    require([len(placements(c["pillars"][::2], c["pair"])) for c in cases[7:]]
            == [2, 1, 2, 0, 0], "controls")
    require([c["pillars"][2:4] for c in cases[:2]] == ["丙申", "辛丑"], "months")
    require(rows["归禄逢二德"]["pillars"][5::2] == "寅寅", "two hidden locations")
    require(rows["张学士"]["pillars"][4:] == "辛卯己亥" and
            rows["张邦昌"]["pillars"][4:] == "辛丑己亥", "heading")
    require(rows["张主事"]["pillars"][4:] == rows["李知府"]["pillars"][4:] ==
            "丁巳壬寅", "quotation control")
    require(column("戊", 5, "巳") == "癸巳", "dual-label sensitivity")
    require([g for i, g in enumerate(G) if G[(2*i+5) % 10] == "辛"] == ["乙", "庚"], "hour")
    diagram = ElementTree.parse(HERE.with_suffix(".svg"))
    for i, case in enumerate(cases[:4]):
        node = diagram.find(".//*[@id='row" + str(i) + "']")
        values = [e.text for e in node.findall(".//*[@class='pillar']")]
        require("".join(values) == case["pillars"], "diagram " + case["id"])
    require(enumerate_forms() == data["formal_counts"], "formal bins")
    print("PASS 12 charts / 32 descriptors / 4 diagram rows / 5508 of 518400 formal strings",
          "| verified 32 returned files" if images else "| external image bytes not rechecked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--images", type=Path)
    verify(load(STEM + "-evidence.json"), parser.parse_args().images)
