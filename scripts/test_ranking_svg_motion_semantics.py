import xml.etree.ElementTree as E, math, pathlib, re, subprocess, copy

B=pathlib.Path(__file__).resolve().parents[1]/'docs/assets/concept-animations'
names=['roc-pairwise-auc','pr-ap-rectangles','roc-partial-area','pr-ap-trapezoid-gap','roc-rank-transform','auc-ap-ranking-contrast']; ns='{http://www.w3.org/2000/svg}'
def parse(n):return E.parse(B/(n+'-motion.svg')).getroot()
def val(a,t):
 k=list(map(float,a.get('keyTimes').split(';')));v=[list(map(float,re.split('[, ]+',s))) for s in a.get('values').split(';')];i=max(j for j in range(len(k)-1) if k[j]<=t); u=0 if a.get('calcMode')=='discrete' else (t-k[i])/(k[i+1]-k[i]);return [x+(y-x)*u for x,y in zip(v[i],v[i+1])]
# Dense scan actual animated attributes, not author helper formula.
r=parse('roc-rank-transform'); aa=list(r.iter(ns+'animate')); scores=[.9,.8,.6,.3]
for i in range(10001):
 t=i/10001; xs=[val(a,t)[0] for a in aa];u=2*t if t<=.5 else 2*(1-t)
 assert all(abs(x-(170+244*((1-u)*math.sqrt(s)+u*s**3)))<.006 for x,s in zip(xs,scores));assert xs[0]>xs[1]>xs[2]>xs[3]
r=parse('roc-partial-area');aa=list(r.iter(ns+'animate'))
for i in range(10001):
 t=i/10001; w,x1,x2,bar=[val(a,t)[0] for a in aa]; c=w/300; assert abs(x1-130-w)<1e-9 and x1==x2; area=c-.125;assert abs(bar/130*.875-area)<.000011
# Actual rectangle dimensions normalized by plot size for every discrete state.
r=parse('pr-ap-rectangles');groups=[g for g in r.iter(ns+'g') if g.find(ns+'animate') is not None]
for g,expected in zip(groups,[0,.5,.5,5/6,5/6]):
 rects=[x for x in g.findall(ns+'rect') if float(x.get('x'))>=350];area=sum(float(x.get('width'))*float(x.get('height'))/(210*120) for x in rects);assert abs(area-expected)<1e-9
r=parse('roc-pairwise-auc');groups=[g for g in r.iter(ns+'g') if g.find(ns+'animate') is not None]
for g,wins in zip(groups,[0,1,2,2,3]):
 bars=[x for x in g.findall(ns+'rect') if x.get('fill')=='#258f93']; assert abs(sum(float(x.get('width')) for x in bars)/260-wins/4)<1e-10
# Polygon shoelace, independently reconstructed from literal SVG path coordinates.
r=parse('pr-ap-trapezoid-gap');p=next(p for p in r.iter(ns+'path') if p.get('fill')=='#f2b881');assert p.get('d')=='M367 270V134H469V202L571 179.33333333333334V270Z'
pts=[(367,270),(367,134),(469,134),(469,202),(571,179.33333333333334),(571,270)];area=abs(sum(x*yy-xx*y for (x,y),(xx,yy) in zip(pts,pts[1:]+pts[:1])))/2/(204*136);assert abs(area-19/24)<1e-12

# Verify actual contrast scan marker reaches each row as contributions begin.
r=parse('auc-ap-ranking-contrast');a=next(r.iter(ns+'animateTransform'))
for t,y in zip([.2,.4,.6,.8],[152,190,228,266]):
 assert abs(133+val(a,t)[1]-y)<1e-8, f'scan sync t={t}'
for g in r.iter(ns+'g'):
 a=g.find(ns+'animate')
 if a is None:continue
 rect=g.find(ns+'rect');text=g.find(ns+'text');area=float(text.text[1:]);assert abs(float(rect.get('width'))/180-area)<.00034
 row=(float(rect.get('y'))-145)/38+1;assert abs(float(a.get('keyTimes').split(';')[1])-.2*row)<1e-9
for suffix in ['motion','still']:
 r=E.parse(B/f'pr-ap-trapezoid-gap-{suffix}.svg').getroot();p=next(p for p in r.iter(ns+'path') if p.get('stroke')=='#b86d3b');assert p.get('d').endswith('V202'), 'final negative threshold vertex missing'
print('Ranking SVG actual geometry and 10,001-time-point regression checks PASS')

# Integer cutoff markers must agree with independently computed ranking scores.
for stem, rows in [('ndcg-cutoff-reversal', [[3,0,0,0,2,2], [2,3,2,0,0,0]]),
                   ('map-missed-relevance', [[1,0,1,0,1,0]])]:
    ndcg = stem.startswith('ndcg')
    motion = parse(stem)
    still = E.parse(B/(stem+'-still.svg')).getroot()
    def dcg(row, k):
        return sum(x/math.log2(i+2) for i,x in enumerate(row[:k]))
    def ap(k, den):
        hits = 0
        total = 0
        for i, v in enumerate(rows[0][:k], 1):
            if v:
                hits += 1
                total += hits/i
        return total/(den or hits)
    for j in range(2):
        scores = [dcg(rows[j], k)/dcg(sorted(rows[j], reverse=True), k)
                  if ndcg else ap(k, 4 if j == 0 else 0) for k in range(1,7)]
        xs = [150+82*i for i in range(6)]
        ys = [round(300-130*((v-.5)*2 if ndcg else v)) for v in scores]
        circle = motion.find(f'.//{ns}circle[@id="score-{j}"]')
        tracks = {a.get('attributeName'): a for a in circle.findall(ns+'animate')}
        for attr, expected in [('cx', xs), ('cy', ys)]:
            track = tracks[attr]
            assert list(map(int, track.get('values').split(';'))) == expected+[expected[0]]
            assert track.get('calcMode') == 'discrete'
            assert track.get('repeatCount') == 'indefinite'
            assert int(still.find(f'.//{ns}circle[@id="score-{j}"]').get(attr)) == expected[-1]
        assert list(motion.iter(ns+'polyline'))[j].get('points') == ' '.join(f'{x},{y}' for x,y in zip(xs,ys))
    cursor = motion.find(f'.//{ns}rect[@id="cutoff"]/{ns}animate')
    assert list(map(int, cursor.get('values').split(';'))) == [123+82*i for i in range(6)]+[123]
print('Ranking cutoff and missed relevance actual SVG tracks PASS')

# Prefix selection and fixed relevance inventory must agree with the cutoff.
for stem in ['ndcg-cutoff-reversal', 'map-missed-relevance']:
    motion = parse(stem)
    still = E.parse(B/(stem+'-still.svg')).getroot()
    prefix = motion.find(f'.//{ns}rect[@id="prefix"]')
    track = prefix.find(ns+'animate')
    widths = [54+82*i for i in range(6)]
    assert int(prefix.get('x')) == 123
    assert list(map(int, track.get('values').split(';'))) == widths+[widths[0]]
    assert track.get('calcMode') == 'discrete'
    assert track.get('keyTimes') == motion.find(f'.//{ns}rect[@id="cutoff"]/{ns}animate').get('keyTimes')
    assert int(still.find(f'.//{ns}rect[@id="prefix"]').get('width')) == widths[-1]
    if stem.startswith('map'):
        for j, rank in enumerate([1,3,5,7]):
            hit = motion.find(f'.//{ns}circle[@id="hit-{j}"]')
            fills = ['#087e78' if k >= rank else '#fff' for k in range(1,7)]
            a = hit.find(ns+'animate')
            assert a.get('attributeName') == 'fill'
            assert a.get('calcMode') == 'discrete'
            assert a.get('keyTimes') == track.get('keyTimes')
            assert a.get('values').split(';') == fills+[fills[0]]
            assert still.find(f'.//{ns}circle[@id="hit-{j}"]').get('fill') == fills[-1]
        assert motion.find(f'.//{ns}circle[@id="hit-3"]').get('stroke-dasharray') == '3 2'
print('Ranking cutoff prefix and relevance inventory PASS')

# The two endpoint conventions reverse model preference without moving any ranks.
def test_ranking_gain_and_query_weight_tracks():
    params = [i/20 for i in range(21)] + [i/20 for i in range(19,-1,-1)]
    for stem in ('ndcg-gain-convention', 'map-query-weighting'):
        root = parse(stem)
        still = E.parse(B/(stem+'-still.svg')).getroot()
        def check(id_, attr, expected):
            elem = root.find(f'.//{ns}rect[@id="{id_}"]')
            anim = next(a for a in elem.findall(ns+'animate') if a.get('attributeName') == attr)
            values = list(map(float, anim.get('values').split(';')))
            assert len(values) == 41 and anim.get('dur') == '10s'
            assert anim.get('repeatCount') == 'indefinite'
            assert values[0] == values[-1]
            assert all(abs(a-b) < 0.00006 for a,b in zip(values, expected))
            assert abs(float(still.find(f'.//{ns}rect[@id="{id_}"]').get(attr))-expected[20]) < 0.00006
        if stem.startswith('ndcg'):
            def dcg(row, u):
                return sum(((1-u)*g+u*(2**g-1))/math.log2(i+2) for i,g in enumerate(row))
            for g in range(4):
                check(f'gain-{g}', 'width', [66*((1-u)*g+u*(2**g-1))/7 for u in params])
            rows = [[0,3,2,1],[1,2,0,3]]
            for j,row in enumerate(rows):
                check(f'score-{j}', 'width', [464*dcg(row,u)/dcg([3,2,1,0],u) for u in params])
            assert dcg(rows[0],0) < dcg(rows[1],0) and dcg(rows[0],1) > dcg(rows[1],1)
        else:
            check('weight-1','width',[464*(.5-.3*u) for u in params])
            check('weight-2','width',[464*(.5+.3*u) for u in params])
            check('weight-2','x',[112+464*(.5-.3*u) for u in params])
            check('score-0','width',[464*(.625-.225*u) for u in params])
            check('score-1','width',[232 for u in params])
    print('Ranking gain and query weighting actual SVG tracks PASS')
test_ranking_gain_and_query_weight_tracks()

# Tied-score examples: discrete permutations and threshold-grouped AP.
def test_tied_ranking_tracks():
    from itertools import permutations
    for stem in ('ndcg-tied-cutoff', 'map-tied-threshold'):
        nd = stem.startswith('ndcg')
        root = parse(stem)
        still = E.parse(B/(stem+'-still.svg')).getroot()
        rows = ([tuple(p)+(2,) for p in permutations((3,1,0))] if nd
                else [(1,0,0,1),(0,1,0,1),(0,0,1,1)])
        n = len(rows)
        def by_id(r, id_):
            return next(e for e in r.iter() if e.get('id') == id_)
        def rank_score(row):
            if nd:
                return sum(g/math.log2(i+2) for i,g in enumerate(row[:2]))/(3+2/math.log2(3))
            return sum(sum(row[:i])/i for i in range(1,5) if row[i-1])/2
        scores = [rank_score(row) for row in rows]
        width = min(62,396/n-12)
        cursor = by_id(root,'cursor').find(ns+'animate')
        assert cursor.get('calcMode') == 'discrete' and cursor.get('dur') == '12s'
        assert cursor.get('repeatCount') == 'indefinite'
        times = list(map(float,cursor.get('keyTimes').split(';')))
        assert len(times) == n+1 and all(abs(t-i/n)<.00006 for i,t in enumerate(times))
        xs = [152+396/n*(i+.5)-width/2-4 for i in range(n)]
        assert list(map(float,cursor.get('values').split(';'))) == xs+[xs[0]]
        assert float(by_id(still,'cursor').get('x')) == xs[-1]
        for i,(row,v) in enumerate(zip(rows,scores)):
            bar = by_id(root,f'order-{i}')
            assert abs(float(bar.get('height'))/88-v)<.000001
            assert abs((285-float(bar.get('y')))/88-v)<.000001
            for j,grade in enumerate(row):
                group = by_id(root,f'rank-{j}-grade-{grade}')
                track = group.find(ns+'animate')
                assert track.get('keyTimes') == cursor.get('keyTimes')
                assert track.get('calcMode') == 'discrete'
                assert track.get('dur') == '12s' and track.get('repeatCount') == 'indefinite'
                values = list(map(int,track.get('values').split(';')))
                expected = [int(r[j]==grade) for r in rows]
                assert values == expected+[expected[0]]
                assert int(by_id(still,group.get('id')).get('opacity')) == expected[-1]
        avg = sum(scores)/n
        mean_line = next(e for e in root.iter(ns+'line') if e.get('stroke-dasharray') == '5 3')
        assert abs((285-float(mean_line.get('y1')))/88-avg)<.000001
        if not nd:
            threshold_ap = .5*(1/3)+.5*(2/4)
            line = next(e for e in root.iter(ns+'line') if e.get('stroke-dasharray') == '2 3')
            assert abs((285-float(line.get('y1')))/88-threshold_ap)<.000001
            assert abs(avg-5/9)<1e-12
        for suffix in ('','.zh-TW'):
            page = B.parents[1]/'theory/evaluation/metrics/ranking'/(('ndcg' if nd else 'map')+suffix+'.md')
            assert stem+'-motion.svg' in page.read_text(encoding='utf-8')
            assert stem+'-still.svg' in page.read_text(encoding='utf-8')
test_tied_ranking_tracks()
print('Tied ranking actual SVG tracks PASS')


# The evaluation reference pool and cross-query score alignment are separate choices.
def test_reference_pool_and_cross_query_score_tracks():
    discount = 1 / math.log2(3)
    numerator = 1 + discount
    ideals = [numerator, 2 + discount, 3 + 2 * discount]
    ranks = [[.8, .7, .5, .4], [.8, .7, .75, .65], [.8, .7, .95, .85]]
    orders = [sorted(range(4), key=lambda i: -row[i]) for row in ranks]
    pooled = [sum(sum(j % 2 == 0 for j in order[:i+1]) / (i+1)
                  for i, j in enumerate(order) if j % 2 == 0) / 2 for order in orders]
    for stem, expected, endpoint, page_name in (
        ('ndcg-candidate-pool', {'dcg': [330*numerator/5]*3,
            'idcg': [330*v/5 for v in ideals], 'ndcg': [330*numerator/v for v in ideals]}, 2, 'ndcg'),
        ('map-pooled-score-shift', {'map': [330]*3,
            'pooled': [330*v for v in pooled]}, 1, 'map'),
    ):
        root = parse(stem)
        still = E.parse(B/(stem+'-still.svg')).getroot()
        def by_id(r, id_):
            return next(e for e in r.iter() if e.get('id') == id_)
        def check(id_, attr, values, tag='animate'):
            track = by_id(root, id_).find(ns+tag)
            assert track.get('attributeName') == attr
            assert track.get('calcMode') == 'discrete'
            assert track.get('dur') == '12s' and track.get('repeatCount') == 'indefinite'
            assert track.get('keyTimes') == '0;0.33333;0.66667;1'
            raw = track.get('values').split(';')
            assert raw[0] == raw[-1] and len(raw) == 4
            actual = [float(v.split()[0]) for v in raw[:-1]]
            assert all(abs(a-b) < .00001 for a,b in zip(actual, values))
            fixed = by_id(still, id_).get(attr)
            if attr == 'transform':
                fixed = fixed.split('(')[1].split()[0]
            assert abs(float(fixed)-values[endpoint]) < .00001
        for id_, values in expected.items():
            check(id_, 'width', values)
        if page_name == 'ndcg':
            for j in range(2):
                check(f'pool-{j}', 'opacity', [int(i>j) for i in range(3)])
        else:
            for j in range(4):
                check(f'score-{j}', 'cx', [180+350*row[j] for row in ranks])
                check(f'rank-{j}', 'transform', [180+94*order.index(j) for order in orders], 'animateTransform')
            assert all(row[0]>row[1] and row[2]>row[3] for row in ranks)
        for suffix in ('', '.zh-TW'):
            page = B.parents[1]/'theory/evaluation/metrics/ranking'/(page_name+suffix+'.md')
            text = page.read_text(encoding='utf-8')
            assert stem+'-motion.svg' in text and stem+'-still.svg' in text
test_reference_pool_and_cross_query_score_tracks()
print('Reference pool and cross-query pooled AP actual SVG tracks PASS')
