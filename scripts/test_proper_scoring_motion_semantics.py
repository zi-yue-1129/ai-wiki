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



def check_log_loss_decomposition_and_gradient():
    assets = ROOT / "docs/assets/concept-animations"
    stems = ("log-loss-entropy-kl", "log-loss-logit-gradient")
    for stem in stems:
        moving = ET.parse(assets / f"{stem}-motion.svg").getroot()
        still = ET.parse(assets / f"{stem}-still.svg").getroot()
        assert moving.get("viewBox") == still.get("viewBox") == "0 0 640 360"

        def track(id_, attr):
            e = moving.find(f'.//*[@id="{id_}"]')
            f = still.find(f'.//*[@id="{id_}"]')
            a, = [a for a in e.findall(NS + "animate") if a.get("attributeName") == attr]
            vals = list(map(float, a.get("values").split(";")))
            times = list(map(float, a.get("keyTimes").split(";")))
            assert len(vals) == len(times) == 23 and times[0] == 0 and times[-1] == 1
            assert all(x < y for x, y in zip(times, times[1:]))
            assert a.get("dur") == "10s" and a.get("repeatCount") == "indefinite"
            assert float(e.get(attr)) == vals[0] and float(f.get(attr)) == vals[-1]
            return vals, times

        def near(actual, expected):
            assert abs(actual - expected) < .02, (stem, actual, expected)

        if stem == stems[0]:
            w, times = track("forecast", "width")
            kl, kt = track("kl", "width")
            assert times == kt
            entropy = -.75 * math.log(.75) - .25 * math.log(.25)
            for a, b, t in zip(w, kl, times):
                p = .25 + .5 * max(0, min(1, (t - .12) / .66))
                near(a, 420 * p)
                near(b, 350 * (-.75 * math.log(p) - .25 * math.log(1-p) - entropy))
        else:
            p = [track(f"p{i}", "width") for i in range(3)]
            g = [track(f"g{i}", "width") for i in range(3)]
            x = [track(f"g{i}", "x") for i in range(3)]
            assert all(v[1] == p[0][1] for v in p + g + x)
            for j, t in enumerate(p[0][1]):
                a = max(0, min(1, (t - .12) / .66))
                probs = [.2 + .6*a, .5 - .375*a, .3 - .225*a]
                grads = [v - (i == 0) for i, v in enumerate(probs)]
                near(sum(v[0][j] / 220 for v in p), 1)
                near(sum((-1 if i == 0 else 1) * v[0][j] / 128 for i, v in enumerate(g)), 0)
                for i in range(3):
                    near(p[i][0][j], 220*probs[i])
                    near(g[i][0][j], 128*abs(grads[i]))
                    near(x[i][0][j], 466+128*min(0, grads[i]))
        for suffix in (".md", ".zh-TW.md"):
            page = ROOT / ("docs/theory/evaluation/metrics/probabilistic/log-loss" + suffix)
            source = page.read_text(encoding="utf-8")
            prefix = "../../../../assets/concept-animations/" + stem
            for attr, kind in (("src", "still"), ("data-still-src", "still"), ("data-motion-src", "motion")):
                assert f' {attr}="{prefix}-{kind}.svg"' in source
            assert source.count(' data-motion-src="' + prefix + '-motion.svg"') == 1
    print("Expected NLL and softmax logit gradient tracks: passed")


def check_log_loss_shift_and_weighting(assets):
    count = 0
    for stem in ('log-loss-shift-invariance', 'log-loss-class-weighting'):
        m = ET.parse(assets / f'{stem}-motion.svg').getroot()
        s = ET.parse(assets / f'{stem}-still.svg').getroot()
        def elem(root, id_):
            return root.find(f'.//*[@id="{id_}"]')
        def near(a, b, tol=.002):
            nonlocal count
            assert abs(a-b) < tol, (stem, a, b)
            count += 1
        def track(id_, attr):
            e = elem(m, id_)
            a, = [a for a in e.findall(NS+'animate') if a.get('attributeName') == attr]
            values = list(map(float, a.get('values').split(';')))
            times = list(map(float, a.get('keyTimes').split(';')))
            assert len(values) == len(times) == 23 and times[0] == 0 and times[-1] == 1
            assert all(x < y for x, y in zip(times, times[1:]))
            assert a.get('dur') == '10s' and a.get('repeatCount') == 'indefinite'
            near(float(e.get(attr)), values[0]); near(float(elem(s,id_).get(attr)),values[-1])
            return values, times
        def progress(t):
            return max(0,min(1,(t-.12)/.66))
        if stem.endswith('invariance'):
            tracks = [track(f'z{i}', 'cx') for i in range(3)]
            assert all(t[1] == tracks[0][1] for t in tracks)
            for j,t in enumerate(tracks[0][1]):
                z = [(v[0][j]-180)/39-2 for v in tracks]
                shifted = [v-max(z) for v in z]
                total = sum(math.exp(v) for v in shifted)
                for i in range(3):
                    near(z[i],-i+8*progress(t))
                    near(float(elem(m,f'center{i}').get('cx')),180+39*(shifted[i]+2))
                    near(float(elem(m,f'p{i}').get('width')),390*math.exp(shifted[i])/total)
                near(math.log(total), .4076059644)
        else:
            mass, times = track('mass','width')
            neg, nt = track('negative','x')
            opt, ot = track('optimal','width')
            assert times == nt == ot
            near(float(elem(m,'negative').get('width')),180)
            for a,b,c,t in zip(mass,neg,opt,times):
                w = 1+3*progress(t)
                near(a,360*.2*w/1.6)
                near(b,210+a)
                near(c,360*.2*w/(.2*w+.8))
        for suffix in (".md", ".zh-TW.md"):
            page = ROOT / ("docs/theory/evaluation/metrics/probabilistic/log-loss" + suffix)
            source = page.read_text(encoding="utf-8")
            prefix = "../../../../assets/concept-animations/" + stem
            for attr, kind in (("src", "still"), ("data-still-src", "still"), ("data-motion-src", "motion")):
                assert source.count(f' {attr}="{prefix}-{kind}.svg"') == 1
            assert not any(line.strip() == chr(36) for line in source.splitlines())
    print(f'Log-loss shift and weighting: {count} numeric checks passed')

if __name__ == "__main__":
    check_log_loss_shift_and_weighting(ROOT / "docs/assets/concept-animations")
    check_log_loss_decomposition_and_gradient()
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
