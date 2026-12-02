"""Regression checks for the two uncertainty-calibration teaching animations.

Run: python scripts/test_uncertainty_motion_semantics.py
No third-party packages required. These checks are deliberately independent of
the visual/browser QA and do not replace it.
"""
from __future__ import annotations

import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"
NS = {"s": "http://www.w3.org/2000/svg"}


def check_temperature() -> None:
    root = ET.parse(ROOT / "temperature-softmax-motion.svg").getroot()
    animations = root.findall(".//s:animate", NS)
    assert animations, "Temperature motion must contain real SVG animations"
    # The bars encode exact softmax values at T=0.5, ... 2.0, ... 0.5.
    bars = [r for r in root.findall(".//s:rect", NS)
            if any(a.get("attributeName") == "height" for a in r.findall("s:animate", NS))]
    assert len(bars) == 3, f"Expected three animated class bars, got {len(bars)}"
    for i, bar in enumerate(bars):
        motion = next(a for a in bar.findall("s:animate", NS)
                      if a.get("attributeName") == "height")
        values = [float(v) for v in motion.attrib["values"].split(";")]
        keys = [float(v) for v in motion.attrib["keyTimes"].split(";")]
        assert len(values) == len(keys) == 81
        assert all(b > a for a, b in zip(keys, keys[1:]))
        assert math.isclose(keys[0], 0) and math.isclose(keys[-1], 1)
        for j, height in enumerate(values):
            t = 0.5 + 1.5 * (min(j, 80 - j) / 40)
            logits = (3., 1., 0.)
            weights = [math.exp(z / t) for z in logits]
            p = weights[i] / sum(weights)
            # Plot height: 148 SVG units for probability 1.
            assert abs(height - 148 * p) < 0.012, (i, j, height, p)
        assert all(abs(values[j] - values[80 - j]) < 0.002 for j in range(41))
    # Ensure bars remain grounded on the same baseline and normalized.
    # Height-only checks miss an SVG y-coordinate regression.
    for j in range(81):
        total = 0.0
        for bar in bars:
            motions = {a.get("attributeName"): a for a in bar.findall("s:animate", NS)}
            assert "y" in motions
            heights = [float(v) for v in motions["height"].get("values").split(";")]
            positions = [float(v) for v in motions["y"].get("values").split(";")]
            assert len(heights) == len(positions) == 81
            assert abs(positions[j] + heights[j] - 260) < 0.002
            assert 0 <= heights[j] <= 148
            total += heights[j]
        assert abs(total - 148) < 0.002
    # Strict ordering means temperature changes confidence, not the argmax.
    for j in range(81):
        heights = []
        for bar in bars:
            a = next(a for a in bar.findall("s:animate", NS)
                     if a.get("attributeName") == "height")
            heights.append(float(a.attrib["values"].split(";")[j]))
        assert heights[0] > heights[1] > heights[2]



def check_temperature_timeline() -> None:
    """The temperature cursor must encode the same samples as all three bars."""
    root = ET.parse(ROOT / "temperature-softmax-motion.svg").getroot()
    bars = [r for r in root.findall(".//s:rect", NS)
            if any(a.get("attributeName") == "height" for a in r.findall("s:animate", NS))]
    cursor = next(c for c in root.findall(".//s:circle", NS)
                  if any(a.get("attributeName") == "cx" for a in c.findall("s:animate", NS)))
    cursor_motion = next(a for a in cursor.findall("s:animate", NS)
                         if a.get("attributeName") == "cx")
    cursor_x = [float(x) for x in cursor_motion.get("values").split(";")]
    timeline = cursor_motion.get("keyTimes")
    assert len(cursor_x) == 81
    assert all(abs(cursor_x[j] - (104 + 427 * min(j, 80-j) / 40)) < 0.002
               for j in range(81))
    for bar in bars:
        animations = {a.get("attributeName"): a for a in bar.findall("s:animate", NS)}
        assert animations["height"].get("keyTimes") == timeline
        assert animations["y"].get("keyTimes") == timeline
        assert animations["height"].get("dur") == cursor_motion.get("dur") == "9s"
        assert animations["y"].get("dur") == "9s"
        assert animations["height"].get("repeatCount") == "indefinite"
        assert animations["y"].get("repeatCount") == "indefinite"
    assert cursor_motion.get("repeatCount") == "indefinite"
    # SVG's initial attributes must agree with the first animation frame:
    # otherwise the fallback/first paint shows an inconsistent probability.
    for bar in bars:
        animations = {a.get("attributeName"): a for a in bar.findall("s:animate", NS)}
        for attr in ("height", "y"):
            first = float(animations[attr].get("values").split(";")[0])
            assert abs(float(bar.get(attr)) - first) < 0.002, attr
    assert abs(float(cursor.get("cx")) - cursor_x[0]) < 0.002


def check_conformal() -> None:
    root = ET.parse(ROOT / "conformal-quantile-motion.svg").getroot()
    labels = " ".join((t.text or "") for t in root.findall(".//s:text", NS))
    scores = (0.08, 0.13, 0.21, 0.29, 0.35, 0.41, 0.54, 0.68)
    assert all(f"{v:.2f}" in labels for v in scores)
    n, alpha = len(scores), 0.25
    rank = math.ceil((n + 1) * (1 - alpha))
    assert rank == 7 and scores[rank - 1] == 0.54
    candidates = {"A": 0.19, "B": 0.48, "C": 0.71}
    assert {k for k, v in candidates.items() if v <= scores[rank - 1]} == {"A", "B"}
    for score in candidates.values():
        assert f"{score:.2f}" in labels
    # Ensure the threshold and set-membership outcomes are genuinely animated,
    # rather than presenting a static completed answer at every time point.
    animated = root.findall(".//s:animate", NS)
    assert len(animated) >= 10
    assert any(a.get("attributeName") == "stroke-dashoffset" for a in animated)
    assert any(a.get("attributeName") == "opacity" for a in animated)
    assert "prefers-reduced-motion" in (root.find("s:style", NS).text or "")



def check_conformal_geometry() -> None:
    """Calibration positions must encode their scores on one common axis."""
    root = ET.parse(ROOT / "conformal-quantile-motion.svg").getroot()
    circles = [c for c in root.findall(".//s:circle", NS)
               if c.get("cy") == "155"]
    scores = (0.08, 0.13, 0.21, 0.29, 0.35, 0.41, 0.54, 0.68)
    assert len(circles) == len(scores), len(circles)
    positions = [float(c.get("cx")) for c in circles]
    assert positions == sorted(positions)
    # The schematic uses x = 65 + 678.75 * nonconformity score.
    for x, score in zip(positions, scores):
        assert abs(x - (65 + 678.75 * score)) < 0.11, (x, score)
    threshold = next(p for p in root.findall(".//s:path", NS)
                     if p.get("stroke-dashoffset") == "40")
    assert threshold.get("d") == "M431.5 105V145"
    assert abs(positions[6] - 431.5) < 0.11
    # Each successive calibration marker is revealed no earlier than
    # the previous one.  A regression must not reorder the sample.
    reveal = []
    for circle in circles:
        opacity = next(a for a in circle.findall("s:animate", NS)
                       if a.get("attributeName") == "opacity")
        times = [float(t) for t in opacity.get("keyTimes").split(";")]
        assert opacity.get("dur") == "10s"
        assert opacity.get("repeatCount") == "indefinite"
        reveal.append(times[1])
    assert reveal == sorted(reveal)
    assert reveal[0] >= 0 and reveal[-1] < 1
    # Causal sequence: the quantile cannot appear until every calibration
    # score has been revealed; candidate decisions follow the quantile.
    threshold = next(a for a in root.findall(".//s:animate", NS)
                     if a.get("attributeName") == "stroke-dashoffset")
    threshold_times = [float(t) for t in threshold.get("keyTimes").split(";")]
    assert threshold_times[1] >= reveal[-1], (threshold_times, reveal[-1])
    candidate_times = []
    for text in root.findall(".//s:text", NS):
        if (text.text or "").strip() not in ("IN", "OUT"):
            continue
        opacity = next(a for a in text.findall("s:animate", NS)
                       if a.get("attributeName") == "opacity")
        candidate_times.append(float(opacity.get("keyTimes").split(";")[1]))
    assert len(candidate_times) == 3
    assert min(candidate_times) >= threshold_times[2]
    summary = next(t for t in root.findall(".//s:text", NS)
                   if "Set =" in (t.text or ""))
    summary_motion = next(a for a in summary.findall("s:animate", NS)
                          if a.get("attributeName") == "opacity")
    summary_times = [float(t) for t in summary_motion.get("keyTimes").split(";")]
    assert summary_times[1] >= max(candidate_times)
    # The threshold badge and label must not disclose the result before the
    # quantile line, and the completed set must remain hidden until decisions.
    threshold_label = next(t for t in root.findall(".//s:text", NS)
                           if (t.text or "").strip() == "q = 0.54")
    label_motion = next(a for a in threshold_label.findall("s:animate", NS)
                        if a.get("attributeName") == "opacity")
    label_times = [float(t) for t in label_motion.get("keyTimes").split(";")]
    assert label_times[1] >= reveal[-1]
    assert label_times[2] >= threshold_times[2]
    assert summary_times[1] >= threshold_times[2]
    # Each candidate's visible decision must match its illustrative score.
    decisions = []
    for t in root.findall(".//s:text", NS):
        if (t.text or "").strip() in ("IN", "OUT"):
            decisions.append((t.text or "").strip())
    assert decisions == ["IN", "IN", "OUT"], decisions
    # Candidate outcomes must be genuinely concealed before the quantile is known.
    # A pale IN/OUT label or tinted decision pill leaks the result prematurely.
    decision_text = [t for t in root.findall(".//s:text", NS)
                     if (t.text or "").strip() in ("IN", "OUT")]
    assert len(decision_text) == 3
    for t in decision_text:
        assert float(t.get("opacity", "1")) == 0, t.text
        motion = next(a for a in t.findall("s:animate", NS)
                      if a.get("attributeName") == "opacity")
        values = [float(v) for v in motion.get("values").split(";")]
        times = [float(v) for v in motion.get("keyTimes").split(";")]
        assert values[:2] == [0, 0] and values[-1] == 1
        assert times[1] >= threshold_times[2]
    pills = [r for r in root.findall(".//s:rect", NS)
             if r.get("width") == "62" and r.get("height") == "29"]
    assert len(pills) == 3
    for pill in pills:
        assert float(pill.get("opacity", "1")) == 0
        motion = next(a for a in pill.findall("s:animate", NS)
                      if a.get("attributeName") == "opacity")
        values = [float(v) for v in motion.get("values").split(";")]
        times = [float(v) for v in motion.get("keyTimes").split(";")]
        assert values[:2] == [0, 0] and values[-1] == 1
        assert times[1] >= threshold_times[2]



def check_github_fallback_parity() -> None:
    """GitHub stills must encode the same numerical result as the motion."""
    animated = ET.parse(ROOT / "temperature-softmax-motion.svg").getroot()
    still = ET.parse(ROOT / "temperature-softmax-still.svg").getroot()
    motion_bars = [r for r in animated.findall(".//s:rect", NS)
                   if any(a.get("attributeName") == "height"
                          for a in r.findall("s:animate", NS))]
    still_bars = [r for r in still.findall(".//s:rect", NS)
                  if r.get("width") == "76" and r.get("rx") == "5"]
    assert len(motion_bars) == len(still_bars) == 3
    for i, (motion_bar, still_bar) in enumerate(zip(motion_bars, still_bars)):
        weights = [math.exp(z) for z in (3., 1., 0.)]
        expected = 148 * weights[i] / sum(weights)
        height = float(still_bar.get("height"))
        assert abs(height - expected) < 0.002, (i, height, expected)
        assert abs(float(still_bar.get("y")) + height - 260) < 0.002
        # The static fallback is T=1, not the motion's first T=0.5 frame.
    cursor = next(c for c in still.findall(".//s:circle", NS)
                  if c.get("r") == "11")
    assert abs(float(cursor.get("cx")) - (104 + 427 / 3)) < 0.002
    assert not still.findall(".//s:animate", NS)

    conformal = ET.parse(ROOT / "conformal-quantile-still.svg").getroot()
    labels = " ".join((t.text or "") for t in conformal.findall(".//s:text", NS))
    for expected in ("q = 0.54", "Set = {A, B}", "s = 0.19",
                     "s = 0.48", "s = 0.71", "IN", "OUT"):
        assert expected in labels, expected
    assert labels.count("IN") == 2 and labels.count("OUT") == 1
    circles = [c for c in conformal.findall(".//s:circle", NS)
               if c.get("cy") == "155"]
    assert len(circles) == 8
    assert all(float(c.get("opacity", "1")) == 1 for c in circles)
    threshold = next(p for p in conformal.findall(".//s:path", NS)
                     if p.get("d") == "M431.5 105V145")
    assert threshold.get("stroke-dashoffset") == "0"
    assert not conformal.findall(".//s:animate", NS)
    for doc in (still, conformal):
        assert doc.get("role") == "img"
        assert doc.get("aria-labelledby") == "title desc"
        assert doc.find("s:title", NS) is not None
        assert doc.find("s:desc", NS) is not None


def check_motion_accessibility_and_safety() -> None:
    """Reject unsafe SVG dependencies and inaccessible looping motion.

    This is structural protection, not a substitute for browser screenshots.
    """
    for filename in ("temperature-softmax-motion.svg", "conformal-quantile-motion.svg"):
        root = ET.parse(ROOT / filename).getroot()
        assert root.get("role") == "img", filename
        assert root.get("aria-labelledby") == "title desc", filename
        for name in ("title", "desc"):
            element = root.find(f"s:{name}", NS)
            assert element is not None and (element.text or "").strip(), (filename, name)
            assert element.get("id") == name, (filename, name)
        style = root.find("s:style", NS)
        assert style is not None
        css = "".join(style.itertext())
        assert "prefers-reduced-motion" in css and "animate" in css, filename
        for node in root.iter():
            tag = node.tag.rsplit("}", 1)[-1]
            assert tag not in ("script", "foreignObject", "image"), (filename, tag)
            for key, value in node.attrib.items():
                attr = key.rsplit("}", 1)[-1].lower()
                assert not attr.startswith("on"), (filename, attr)
                if attr in ("href", "src"):
                    assert value.startswith("#"), (filename, attr, value)
            if tag != "animate":
                continue
            assert node.get("repeatCount") == "indefinite", filename
            assert node.get("dur") in ("9s", "10s"), filename
            times = [float(v) for v in node.get("keyTimes", "").split(";")]
            values = node.get("values", "").split(";")
            assert len(times) == len(values) >= 2, (filename, tag)
            assert abs(times[0]) < 1e-9 and abs(times[-1] - 1) < 1e-9
            assert all(0 <= a < b <= 1 for a, b in zip(times, times[1:])), filename


def check_ensemble_decomposition(root=ROOT):
    """Validate actual geometry and sequencing, independently of the SVG generator."""
    ns = {"s": "http://www.w3.org/2000/svg"}
    h = -sum(p * math.log2(p) for p in (.1, .9))
    for stem, expected in [('ensemble-regression-variance', [(2, 0), (1, 1)]), ('ensemble-predictive-entropy', [(1, 0), (h, 1-h)])]:
        for suffix in ('motion', 'still'):
            svg = ET.parse(root / f'{stem}-{suffix}.svg').getroot()
            scale = 128 if 'variance' in stem else 256
            for i, (within, between) in enumerate(expected):
                a, b = [svg.find(f".//s:rect[@id='{name}-{i}']", ns) for name in ('within', 'between')]
                for bar, value in ((a, within), (b, between)):
                    width = float(bar.get('width'))
                    assert abs(width - scale*value) < .001
                    track = bar.find('s:animate', ns)
                    if suffix == 'motion' and width:
                        assert track is not None and track.get('attributeName') == 'width'
                        assert list(map(float, track.get('values').split(';'))) == [0, 0, width, width]
                        times = list(map(float, track.get('keyTimes').split(';')))
                        assert times == ([0, .1, .38, 1] if bar is a else [0, .43, .70, 1])
                    else:
                        assert track is None
                assert abs(float(a.get('x')) + float(a.get('width')) - float(b.get('x'))) < .001
                assert abs(float(a.get('width')) + float(b.get('width')) - 256) < .001
            if 'variance' in stem:
                markers = svg.findall('.//s:circle', ns)
                intervals = [l for l in svg.findall('.//s:line', ns) if l.get('stroke-width') == '4']
                assert len(markers) == len(intervals) == 4
                for c, line, mu, var in zip(markers, intervals, (0, 0, -1, 1), (2, 2, 1, 1)):
                    assert abs(float(c.get('cx')) - (155+46*mu)) < .001
                    assert abs(float(line.get('x2'))-float(line.get('x1'))-92*math.sqrt(var)) < .001
            else:
                inputs = [r for r in svg.findall('.//s:rect', ns) if r.get('fill') == '#2864a0']
                assert len(inputs) == 4
                for rect, p in zip(inputs, (.5, .5, .1, .9)):
                    assert abs(float(rect.get('width')) / 194 - p) < 1e-9



def check_ensemble_source_and_reveal() -> None:
    """The bilingual pages must show both equations and share the same assets."""
    import re
    docs = ROOT.parents[1]
    folder = docs / "theory/paradigms/probabilistic/uncertainty-calibration"
    stems = ("ensemble-regression-variance", "ensemble-predictive-entropy")
    equations = (
        r"\operatorname{Var}(Y\mid x)&=\frac{1}{M}\sum_m\sigma_m^2",
        r"&\quad+\frac{1}{M}\sum_m(\mu_m-\bar\mu)^2.",
        r"H(\bar q)&=\frac{1}{M}\sum_m H(q_m)",
        r"&\quad+\frac{1}{M}\sum_m D_{\mathrm{KL}}(q_m\Vert\bar q).",
    )
    for name in ("deep-ensembles.md", "deep-ensembles.zh-TW.md"):
        text = (folder / name).read_text(encoding="utf-8")
        assert not re.search(r"(?m)^[ \t]*\$[ \t]*$", text), name
        blocks = re.findall(r"(?ms)^\$\$[ \t]*\n(.*?)^\$\$[ \t]*$", text)
        for equation in equations:
            assert sum(equation in block for block in blocks) == 1, (name, equation)
        for stem in stems:
            prefix = "../../../../assets/concept-animations/"
            still = prefix + stem + "-still.svg"
            motion = prefix + stem + "-motion.svg"
            tags = re.findall(r"<img\b[^>]*>", text)
            matching = [tag for tag in tags if f'data-motion-src="{motion}"' in tag]
            assert len(matching) == 1, (name, stem)
            tag = matching[0]
            attrs = dict(re.findall(r'\s+([\w-]+)="([^"]*)"', tag))
            assert attrs.get("src") == attrs.get("data-still-src") == still
            assert attrs.get("data-motion-src") == motion
            assert attrs.get("alt", "").strip(), (name, stem)
            assert attrs.get("width") == "640" and attrs.get("height") == "360"
            assert f"]({still})" in text, (name, stem)
            for target in (still, motion):
                assert (folder / target).is_file(), (name, target)

    for stem in stems:
        motion = ET.parse(ROOT / f"{stem}-motion.svg").getroot()
        still = ET.parse(ROOT / f"{stem}-still.svg").getroot()
        for svg in (motion, still):
            assert svg.get("viewBox") == "0 0 640 360"
            assert svg.get("aria-labelledby") == "title desc"
            ids = [n.get("id") for n in svg.iter() if n.get("id")]
            assert len(ids) == len(set(ids))
            for node in svg.iter():
                assert node.tag.rsplit("}", 1)[-1] not in ("script", "foreignObject", "image")
                assert all(not key.rsplit("}", 1)[-1].lower().startswith("on") for key in node.attrib)
        groups = [g for g in motion.findall(".//s:g", NS) if g.find("s:animate", NS) is not None]
        assert len(groups) == 2, stem
        still_text = [(t.text or "").strip() for t in still.findall(".//s:text", NS)]
        for group in groups:
            anim = group.find("s:animate", NS)
            assert anim.get("attributeName") == "opacity"
            assert anim.get("values") == "0;0;1;1"
            keys = list(map(float, anim.get("keyTimes").split(";")))
            assert keys[0] == 0 and keys[-1] == 1 and keys[1] >= .70
            assert all(a < b for a, b in zip(keys, keys[1:]))
            assert anim.get("dur") == "10s" and anim.get("repeatCount") == "indefinite"
            label = (group.find("s:text", NS).text or "").strip()
            assert still_text.count(label) == 1, (stem, label)
        assert not still.findall(".//s:animate", NS)



def check_ensemble_error_correlation_and_pooling() -> None:
    """Check actual bar geometry, averaging coordinates, and causal reveal."""
    for suffix in ("motion", "still"):
        error = ET.parse(ROOT / f"ensemble-correlated-errors-{suffix}.svg").getroot()
        pooling = ET.parse(ROOT / f"ensemble-probability-logit-pooling-{suffix}.svg").getroot()
        for m in (1, 2, 4, 8):
            baseline = error.find(f".//s:rect[@id='independent-{m}']", NS)
            extra = error.find(f".//s:rect[@id='correlated-{m}']", NS)
            assert math.isclose(float(baseline.get("width")) / 380, 1 / m)
            if m == 1:
                assert extra is None
            else:
                assert math.isclose(float(extra.get("width")) / 380, .5 * (1 - 1/m))
                assert math.isclose(float(extra.get("x")), float(baseline.get("x")) + float(baseline.get("width")))
                if suffix == "motion":
                    a, b = baseline.find("s:animate", NS), extra.find("s:animate", NS)
                    assert float(a.get("keyTimes").split(";")[2]) < float(b.get("keyTimes").split(";")[1])
                    assert float(b.get("values").split(";")[2]) == float(extra.get("width"))
            if suffix == "motion":
                a = baseline.find("s:animate", NS)
                assert list(map(float, a.get("values").split(";"))) == [0, 0, 380/m, 380/m]
        p = (.9, .5)
        log_odds = tuple(math.log(x/(1-x)) for x in p)
        outcomes = (sum(p)/2, 1/(1+math.exp(-sum(log_odds)/2)))
        for i, value in enumerate(outcomes):
            bar = pooling.find(f".//s:rect[@id='output-{i}']", NS)
            assert math.isclose(float(bar.get("width")) / 180, value)
            if suffix == "motion":
                a = bar.find("s:animate", NS)
                assert list(map(float, a.get("values").split(";"))) == [0, 0, 180*value, 180*value]
        markers = [c for c in pooling.findall(".//s:circle", NS) if c.get("r") == "6"]
        assert len(markers) == 4
        for i, start in enumerate((315, 199, 344, 54)):
            c = markers[i]
            expected = 257 if i < 2 else 199
            assert float(c.get("cx")) == expected
            if suffix == "motion":
                a = c.find("s:animate", NS)
                assert list(map(float, a.get("values").split(";"))) == [start, start, expected, expected]
                bar = pooling.find(f".//s:rect[@id='output-{i//2}']/s:animate", NS)
                assert float(a.get("keyTimes").split(";")[2]) < float(bar.get("keyTimes").split(";")[1])
        if suffix == "still":
            assert not error.findall(".//s:animate", NS)
            assert not pooling.findall(".//s:animate", NS)
    folder = ROOT.parents[1] / "theory/paradigms/probabilistic/uncertainty-calibration"
    for name in ("deep-ensembles.md", "deep-ensembles.zh-TW.md"):
        source = (folder / name).read_text(encoding="utf-8")
        for stem in ("ensemble-correlated-errors", "ensemble-probability-logit-pooling"):
            still = "../../../../assets/concept-animations/" + stem + "-still.svg"
            motion = "../../../../assets/concept-animations/" + stem + "-motion.svg"
            assert source.count(f'data-motion-src="{motion}"') == 1
            assert source.count(f'data-still-src="{still}"') == 1
            assert f"]({still})" in source

if __name__ == "__main__":
    check_ensemble_error_correlation_and_pooling()
    check_ensemble_decomposition()
    check_ensemble_source_and_reveal()
    check_temperature()
    check_temperature_timeline()
    check_conformal()
    check_conformal_geometry()
    check_github_fallback_parity()
    check_motion_accessibility_and_safety()
    print("Uncertainty animation numerical and structural regression: PASS")
