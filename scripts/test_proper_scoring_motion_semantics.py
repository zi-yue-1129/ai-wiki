"""Check probability-loss SVG coordinates, including between animation keyframes."""
import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"


def check(stem, scale, losses):
    svg = ET.parse(ROOT / "docs/assets/concept-animations" / f"{stem}-motion.svg")
    checked = 0
    for circle in svg.getroot().findall(NS + "circle"):
        animations = {a.get("attributeName"): a for a in circle.findall(NS + "animate")}
        if not animations:
            continue
        x = [float(v) for v in animations["cx"].get("values").split(";")]
        y = [float(v) for v in animations["cy"].get("values").split(";")]
        times = [float(v) for v in animations["cx"].get("keyTimes").split(";")]
        assert animations["cx"].get("keyTimes") == animations["cy"].get("keyTimes")
        assert len(x) == len(y) == len(times) and times[0] == 0 and times[-1] == 1
        assert all(a < b for a, b in zip(times, times[1:]))
        loss = losses[circle.get("fill")]
        for i in range(len(x) - 1):
            for alpha in (0, .25, .5, .75, 1):
                xx = x[i] + alpha * (x[i + 1] - x[i])
                yy = y[i] + alpha * (y[i + 1] - y[i])
                probability = (xx - 86) / 476
                expected = 264 - scale * loss(probability)
                assert abs(yy - expected) < .1, (stem, i, alpha, yy, expected)
                checked += 1
    assert checked > 0
    print(f"{stem}: {checked} keyframe/interpolated coordinates passed")




def check_brier_grouping_and_pooling():
    """Verify actual marker positions, bar widths and shared source hooks."""
    from fractions import Fraction as F
    from html.parser import HTMLParser

    def values(element, attribute):
        track = next((a for a in element if a.get("attributeName") == attribute), None)
        if track is None:
            return [F(element.get(attribute))]
        times = [F(t) for t in track.get("keyTimes").split(";")]
        vals = [F(v) for v in track.get("values").split(";")]
        assert times == [F(t) for t in ("0", ".12", ".24", ".36", ".48", ".60", "1")]
        assert len(vals) == len(times) and track.get("repeatCount") == "indefinite"
        return vals

    assets = ROOT / "docs/assets/concept-animations"
    stems = ("brier-coarse-grouping", "brier-pooling-gap")
    for stem in stems:
        final = None
        for kind in ("motion", "still"):
            root = ET.parse(assets / f"{stem}-{kind}.svg").getroot()
            assert root.get("viewBox") == "0 0 640 360"
            circles = list(root.iter(NS + "circle"))
            assert len(circles) == 2
            xs, ys = [values(e, "cx") for e in circles]
            rects = list(root.iter(NS + "rect"))
            if stem == stems[0]:
                widths = [values(e, "width") for e in rects
                          if e.get("x") == "174" and e.get("fill") in ("#087e78", "#a34e29")]
                assert len(widths) == 2
            else:
                widths = [values(next(e for e in rects if e.get("x") == "279"), "width")]
                pooled = [e for e in rects if e.get("x") == "174" and e.get("fill") == "#087e78" and e.get("width") == "105"]
                assert len(pooled) == 2
            tracks = [xs, ys, *widths]
            assert all(len(t) == (7 if kind == "motion" else 1) for t in tracks)
            for x, y, *w in zip(*tracks):
                a, b = (x-174)/420, (y-174)/420
                assert (a+b)/2 == F(1, 2)
                if stem == stems[0]:
                    assert w[0]/420 == (a*a+(1-b)**2)/2
                    assert w[1]/420 == ((1-a)**2+b*b)/2
                else:
                    assert w[0]/420 == ((a-F(1, 2))**2+(b-F(1, 2))**2)/2
                    assert F(1, 4)+w[0]/420 == ((1-a)**2+(1-b)**2)/2
            if kind == "motion":
                final = [t[-1] for t in tracks]
                initial = [t[0] for t in tracks]
                assert initial == ([216, 552, F("4.2"), F("340.2")] if stem == stems[0] else [384, 384, 0])
                assert final == ([384, 384, 105, 105] if stem == stems[0] else [216, 552, F("67.2")])
            else:
                assert [t[0] for t in tracks] == final

    class Images(HTMLParser):
        def __init__(self):
            super().__init__()
            self.images = []
        def handle_starttag(self, tag, attrs):
            if tag == "img":
                self.images.append(dict(attrs))

    for suffix in (".md", ".zh-TW.md"):
        page = ROOT / ("docs/theory/evaluation/metrics/probabilistic/brier-score" + suffix)
        source = page.read_text(encoding="utf-8")
        assert not any(line.strip() == chr(36) for line in source.splitlines())
        parser = Images()
        parser.feed(source)
        for stem in stems:
            matches = [img for img in parser.images if stem in img.get("data-motion-src", "")]
            assert len(matches) == 1 and matches[0].get("alt", "").strip()
            for attr, kind in (("src", "still"), ("data-still-src", "still"), ("data-motion-src", "motion")):
                assert (page.parent / matches[0][attr]).resolve() == (assets / f"{stem}-{kind}.svg").resolve()
    print("Brier grouping and pooling: exact keyframes, final fallback and bilingual source hooks passed")


def check_brier_skill_and_multiclass():
    """Check sampled SVG geometry against independent rational arithmetic."""
    from fractions import Fraction as F
    from html.parser import HTMLParser

    assets = ROOT / "docs/assets/concept-animations"
    steps = [F(i, 10) for i in range(11)] + [F(1)]

    def verify(stem, expected):
        motion = ET.parse(assets / f"{stem}-motion.svg").getroot()
        still = ET.parse(assets / f"{stem}-still.svg").getroot()
        for root in (motion, still):
            assert root.get("viewBox") == "0 0 640 360"
            ids = [e.get("id") for e in root.iter() if e.get("id")]
            assert len(ids) == len(set(ids))
        for (identifier, attr), vals in expected.items():
            node = next(e for e in motion.iter() if e.get("id") == identifier)
            fallback = next(e for e in still.iter() if e.get("id") == identifier)
            track = node.find(NS + "animate")
            if track is None:
                actual = [F(node.get(attr))] * len(steps)
            else:
                assert track.get("attributeName") == attr
                assert track.get("repeatCount") == "indefinite" and track.get("dur") == "10s"
                assert [F(t) for t in track.get("keyTimes").split(";")] == [F(i*7,100) for i in range(11)] + [F(1)]
                actual = [F(v) for v in track.get("values").split(";")]
            assert len(actual) == len(vals) == len(steps)
            assert all(abs(a-b) <= F(1,1000000) for a,b in zip(actual, vals))
            assert F(fallback.get(attr)) == actual[-1]
        assert not list(still.iter(NS + "animate"))

    q = [F(1,20) + F(9,20)*s for s in steps]
    baseline = [v*(1-v) for v in q]
    assert baseline[0] == F(19,400) and baseline[-1] == F(1,4)
    verify("brier-skill-prevalence", {
        ("prevalence", "cx"): [190+400*v for v in q],
        ("reference", "width"): [1600*v for v in baseline],
        ("model", "width"): [F(64)]*len(steps),
        ("skill", "width"): [400*(1-F(1,25)/v) for v in baseline],
    })
    p = [(F(3,5), F(2,5)-F(1,5)*s, F(1,5)*s) for s in steps]
    assert all(sum(row)==1 for row in p)
    losses = [[(v-int(i==0))**2 for i,v in enumerate(row)] for row in p]
    assert sum(losses[0]) == F(8,25) and sum(losses[-1]) == F(6,25)
    expected = {("sum","width"): [1065*sum(row) for row in losses]}
    for i, k in enumerate("ABC"):
        expected[("p-"+k, "width")] = [row[i]*200 for row in p]
        expected[("l-"+k, "width")] = [row[i]*445 for row in losses]
    verify("brier-multiclass-redistribution", expected)

    class Images(HTMLParser):
        def __init__(self):
            super().__init__()
            self.images = []
        def handle_starttag(self, tag, attrs):
            if tag == "img":
                self.images.append(dict(attrs))

    for suffix in (".md", ".zh-TW.md"):
        page = ROOT / ("docs/theory/evaluation/metrics/probabilistic/brier-score"+suffix)
        source = page.read_text(encoding="utf-8")
        assert not any(line.strip() == chr(36) for line in source.splitlines())
        assert source.count(chr(36)*2) % 2 == 0
        parser = Images()
        parser.feed(source)
        for stem in ("brier-skill-prevalence", "brier-multiclass-redistribution"):
            matches = [img for img in parser.images if stem in img.get("data-motion-src", "")]
            assert len(matches) == 1 and matches[0].get("alt", "").strip()
            for attr, kind in (("src", "still"), ("data-still-src", "still"), ("data-motion-src", "motion")):
                assert (page.parent / matches[0][attr]).resolve() == (assets / f"{stem}-{kind}.svg").resolve()
    print("Brier skill and multiclass: keyframes, final fallback and bilingual source hooks passed")


if __name__ == "__main__":
    check_brier_skill_and_multiclass()
    check_brier_grouping_and_pooling()
    check("brier-expected-risk", 182, {
        "#007f85": lambda p: (1 - p) ** 2,
        "#c36d33": lambda p: p ** 2,
        "#7456ae": lambda p: (p - .7) ** 2 + .21,
    })
    check("log-loss-tail-penalty", 182 / 5, {
        "#007f85": lambda p: (1 - p) ** 2,
        "#c65070": lambda p: -math.log(p),
    })
    assert math.isclose(.7 * .3, .21)
    assert math.isclose(-math.log(.01), 4.605170185988091)
