"""Check teaching HMM numbers against independent hidden-path enumeration."""
from itertools import product
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
pi = (.6, .4)
A = ((.7, .3), (.4, .6))
B = ((.8, .3), (.2, .9), (.7, .4))

def paths(length):
    for z in product(range(2), repeat=length):
        p = pi[z[0]] * B[0][z[0]]
        for t in range(1, length):
            p *= A[z[t-1]][z[t]] * B[t][z[t]]
        yield z, p

alpha = [[sum(p for z, p in paths(t+1) if z[-1] == j) for j in range(2)] for t in range(3)]
likelihood = sum(alpha[-1])
assert abs(likelihood - .147936) < 1e-12
filtered = [a[0]/sum(a) for a in alpha]
gamma = [[sum(p for z, p in paths(3) if z[t] == j)/likelihood for j in range(2)] for t in range(3)]
xi = [[[sum(p for z, p in paths(3) if z[t] == i and z[t+1] == j)/likelihood for j in range(2)] for i in range(2)] for t in range(2)]
counts = [[sum(x[i][j] for x in xi) for j in range(2)] for i in range(2)]
updated = [[v/sum(row) for v in row] for row in counts]
for t in range(2):
    assert abs(sum(map(sum, xi[t])) - 1) < 1e-12
    for j in range(2):
        assert abs(sum(xi[t][j]) - gamma[t][j]) < 1e-12
        assert abs(sum(xi[t][i][j] for i in range(2)) - gamma[t+1][j]) < 1e-12
assert abs(sum(map(sum, counts)) - 2) < 1e-12

def svg(name, kind):
    return ET.parse(ASSETS / f'hmm-{name}-{kind}.svg').getroot()

def texts(r):
    return '|'.join(e.text or '' for e in r.iter(NS+'text'))

def bars(r):
    return [list(map(float, e.get('values').split(';'))) for e in r.iter(NS+'animate') if e.get('attributeName') == 'width']

def near(actual, expected):
    assert abs(actual - expected) <= .0011, (actual, expected)

for kind in ('motion', 'still'):
    s = texts(svg('forward-sum-product', kind))
    for row in alpha:
        for value in row:
            assert f'{value:.6f}' in s
    assert f'{likelihood:.6f}' in s
    s = texts(svg('filter-smooth', kind))
    for value in filtered + [g[0] for g in gamma]:
        assert f'{value*100:.1f}%' in s
    s = texts(svg('pairwise-posterior', kind))
    for table in (xi if kind == 'motion' else xi[-1:]):
        for row in table:
            for value in row:
                assert f'{value:.3f}' in s
    s = texts(svg('baum-welch-transition', kind))
    for row in counts + updated:
        for value in row:
            assert f'{value:.3f}' in s
for actual, first, last in zip(bars(svg('filter-smooth','motion')), filtered[:2], [g[0] for g in gamma[:2]]):
    near(actual[0], 184*first)
    near(actual[2], 184*last)
for k, actual in enumerate(bars(svg('pairwise-posterior','motion'))):
    i,j=divmod(k,2)
    near(actual[0],151*xi[0][i][j]); near(actual[2],151*xi[1][i][j])
for actual,value in zip(bars(svg('baum-welch-transition','motion')), sum(updated,[])):
    near(actual[2],290*value)
# Static geometry must show the same final values as the animated endpoint.
r = svg('filter-smooth', 'still')
actual = [e for e in r.iter(NS+'rect') if e.get('fill') == '#098d90' and e.get('height') == '24']
assert len(actual) == 6
for t in range(3):
    near(float(actual[2*t].get('width')), 184*filtered[t])
    near(float(actual[2*t+1].get('width')), 184*gamma[t][0])
r = svg('pairwise-posterior', 'still')
actual = [e for e in r.iter(NS+'rect') if e.get('height') == '16' and e.get('fill') != '#e8edf4']
assert len(actual) == 4
for e,value in zip(actual, sum(xi[-1], [])):
    near(float(e.get('width')),151*value)
r = svg('baum-welch-transition', 'still')
actual = [e for e in r.iter(NS+'rect') if e.get('height') == '30' and e.get('fill') != '#e8edf4']
assert len(actual) == 4
for e,value in zip(actual,sum(updated,[])):
    near(float(e.get('width')),290*value)
for p in (ROOT/'docs/theory/paradigms/probabilistic/graphical-models').glob('hidden-markov-models*.md'):
    s=p.read_text()
    assert '<div style="width:800px">' not in s
    assert s.count('width:640px;min-width:640px;max-width:none;height:auto') == 10
    for table in xi + [counts]:
        for row in table:
            for value in row:
                assert f'{value:.6f}' in s
    for row in updated:
        for value in row:
            assert f'{value:.4f}' in s
print('HMM: 8-path likelihood, filtering, smoothing, pairwise marginals, EM counts, SVG scales and bilingual figures passed')

# A lone dollar delimiter across lines is rendered literally by Markdown.
import re
for p in (Path(__file__).resolve().parents[1] / "docs/theory/paradigms/probabilistic/graphical-models").glob("hidden-markov-models*.md"):
    source = p.read_text()
    assert not re.search(r"^[ \t]*\$(?!\$)[ \t]*$", source, re.M), p
    # Validate the three new display blocks, not just the absence of lone dollars.
    # Keep the test independent of the translated headings.
    expected = (
        r'c_t=\sum_j u_t(j),\qquad f_t(j)=u_t(j)/c_t,',
        r'\log p(x_{1:T})=\sum_{t=1}^T\log c_t.',
        r'J=\begin{bmatrix}0&0.30&0.28\\0.25&0&0\\0.17&0&0\end{bmatrix}.',
    )
    blocks = re.findall(r'^[ \t]*\$\$[ \t]*\n(.*?)\n[ \t]*\$\$[ \t]*$', source, re.M | re.S)
    for equation in expected:
        assert blocks.count(equation) == 1, (p, equation)

# Scaled forward messages: compare geometry to actual normalized recursion.
def track_values(root, ident):
    node = next(e for e in root.iter() if e.get('id') == ident)
    anim = node.find(NS + 'animate')
    return float(node.get('width')), [float(v) for v in anim.get('values').split(';')] if anim is not None else []

checkpoints = [1, 1, 2, 4, 8, 100, 324, 324]
fwd = [.9, .1]
history = {1: fwd}
for step in range(2, 325):
    raw = [.1 * (.75*fwd[0]+.25*fwd[1]), .1 * (.25*fwd[0]+.75*fwd[1])]
    fwd = [x/sum(raw) for x in raw]
    history[step] = fwd
assert float('1e-324') == 0.0
for ident, expected in [('log-mass', [576*k/324 for k in checkpoints])] + [
    (f'state-{j}', [440*history[k][j] for k in checkpoints]) for j in range(2)
]:
    end, actual = track_values(svg('forward-scaling', 'motion'), ident)
    assert len(actual) == len(expected)
    for a, b in zip(actual, expected):
        near(a, b)
    near(end, expected[-1])
    near(track_values(svg('forward-scaling', 'still'), ident)[0], expected[-1])

# Independent enumeration of the two-step posterior; separate marginal modes
# are incompatible even though each state is the unique marginal maximizer.
initial = [.58, .25, .17]
trans = [[0, 15/29, 14/29], [1,0,0], [1,0,0]]
joint = [[initial[i]*trans[i][j] for j in range(3)] for i in range(3)]
row_sums = [sum(row) for row in joint]
col_sums = [sum(row[j] for row in joint) for j in range(3)]
assert joint[max(range(3), key=row_sums.__getitem__)][max(range(3), key=col_sums.__getitem__)] == 0
assert max((joint[i][j], i, j) for i,j in product(range(3), repeat=2)) == (.30, 0, 1)
for prefix, scale, values in [('row', 204, row_sums), ('col', 70, col_sums)]:
    for i, value in enumerate(values):
        end, actual = track_values(svg('marginal-map-conflict','motion'), f'{prefix}-{i}')
        assert len(actual) == 5
        for a, b in zip(actual, [0, 0, scale*value, scale*value, scale*value]):
            near(a, b)
        near(end, scale*value)
        near(track_values(svg('marginal-map-conflict','still'), f'{prefix}-{i}')[0], scale*value)
for p in (ROOT/'docs/theory/paradigms/probabilistic/graphical-models').glob('hidden-markov-models*.md'):
    source = p.read_text()
    for stem in ('hmm-forward-scaling', 'hmm-marginal-map-conflict'):
        for attr, kind in [('src','still'),('data-motion-src','motion'),('data-still-src','still')]:
            assert f' {attr}="../../../../assets/concept-animations/{stem}-{kind}.svg"' in source
        assert f'](../../../../assets/concept-animations/{stem}-still.svg)' in source
print('HMM scaling and incompatible marginal decoding: SVG tracks and bilingual source links passed')

# Emission M-step: enumerate all eight paths under a valid categorical HMM.
from fractions import Fraction as F
obs = (0,1,0)
trans = ((F(3,4),F(1,4)),(F(1,4),F(3,4)))
emit = ((F(4,5),F(1,5)),(F(1,5),F(4,5)))
weighted = []
for path in product(range(2),repeat=3):
    mass = F(1,2)*emit[path[0]][obs[0]]
    for t in range(1,3):
        mass *= trans[path[t-1]][path[t]]*emit[path[t]][obs[t]]
    weighted.append((path,mass))
z = sum(p for _,p in weighted)
g = [[sum(p for path,p in weighted if path[t]==j)/z for t in range(3)] for j in range(2)]
assert z == F(73,800)
def check_track(stem, ident, attr, expected):
    for kind in ('motion','still'):
        node = next(e for e in svg(stem,kind).iter() if e.get('id')==ident)
        assert abs(float(node.get(attr))-float(expected[-1]))<1e-5, (ident,attr,kind)
        if kind=='motion':
            a = next(e for e in node.findall(NS+'animate') if e.get('attributeName')==attr)
            values = list(map(float,a.get('values').split(';')))
            assert len(values)==len(expected)
            for x,y in zip(values,expected):
                assert abs(x-float(y))<1e-5,(ident,attr,x,y)
for j,(u,v,w) in enumerate(g):
    xs=[0,0,u,u,u,u,u+w,u+w]
    ys=[0,0,0,0,v,v,v,v]
    check_track('emission-soft-counts',f'count-x-{j}','width',[100*x for x in xs])
    check_track('emission-soft-counts',f'count-y-{j}','width',[100*y for y in ys])
    check_track('emission-soft-counts',f'count-y-{j}','x',[60+100*x for x in xs])
    p=250*(u+w)/(u+v+w)
    check_track('emission-soft-counts',f'prob-x-{j}','width',[0,0,p,p])
    check_track('emission-soft-counts',f'prob-y-{j}','width',[0,0,250-p,250-p])
    check_track('emission-soft-counts',f'prob-y-{j}','x',[358,358,358+p,358+p])
# Duration survival is analytic; geometric mean = fixed duration = 3.
for d in range(1,7):
    for j,p in enumerate((F(2,3)**(d-1),F(int(d<=3)))):
        h=156*p
        check_track('duration-survival',f'survive-{j}-{d}','height',[0,0,h,h])
        check_track('duration-survival',f'survive-{j}-{d}','y',[264,264,264-h,264-h])
for p in (ROOT/'docs/theory/paradigms/probabilistic/graphical-models').glob('hidden-markov-models*.md'):
    source=p.read_text()
    for stem in ('hmm-emission-soft-counts','hmm-duration-survival'):
        for attr,kind in [('src','still'),('data-motion-src','motion'),('data-still-src','still')]:
            assert f' {attr}="../../../../assets/concept-animations/{stem}-{kind}.svg"' in source
        assert f'](../../../../assets/concept-animations/{stem}-still.svg)' in source
    blocks=re.findall(r'^[ \t]*\$\$[ \t]*\n(.*?)\n[ \t]*\$\$[ \t]*$',source,re.M|re.S)
    for equation in (
        r'C_{jk}=\sum_{t=1}^T\gamma_t(j)\mathbf{1}[x_t=k],\qquad'+'\n'+r'B_j^{\mathrm{new}}(k)=\frac{C_{jk}}{\sum_l C_{jl}}.',
        r'P(D\ge d)=A_{jj}^{d-1},\qquad'+'\n'+r'P(D=d\mid D\ge d)=1-A_{jj}.',
    ):
        assert blocks.count(equation)==1,(p,equation)
print('HMM emission soft counts and state duration survival: tracks and bilingual source passed')


# Feasible posterior decoding: independent marginals and positive paths.
joint={(0,1):F(21,100),(0,2):F(20,100),(0,3):F(19,100),
       (1,0):F(25,100),(2,0):F(15,100)}
assert sum(joint.values())==1
row=[sum(v for (i,j),v in joint.items() if i==k) for k in range(4)]
col=[sum(v for (i,j),v in joint.items() if j==k) for k in range(4)]
scores={ij:row[ij[0]]+col[ij[1]] for ij in joint}
assert (max(range(4),key=row.__getitem__),max(range(4),key=col.__getitem__)) not in joint
assert max(joint,key=joint.__getitem__)==(1,0)
assert max(scores,key=scores.__getitem__)==(0,1)
for k,ij in enumerate(joint):
    for prefix,value,scale in [('joint',joint[ij],F(1400,3)),('matches',scores[ij],140)]:
        w=value*scale
        check_track('feasible-posterior-decoding',f'{prefix}-{k}','width',[0,0,w,w])

# Derive Gaussian responsibilities and verify actual mean/spread and area tracks.
import math
observations=(0,2,4)
old_variance=8/math.log(3)
resp=[]
for x in observations:
    density=[math.exp(-(x-mu)**2/(2*old_variance)) for mu in (0,4)]
    resp.append([v/sum(density) for v in density])
for j,expected in enumerate(((.75,.5,.25),(.25,.5,.75))):
    weights=[v[j] for v in resp]
    for i,(actual,w) in enumerate(zip(weights,expected)):
        assert math.isclose(actual,w,abs_tol=1e-12)
        radius=18*math.sqrt(w)
        check_track('gaussian-emission-update',f'weight-{j}-{i}','r',[0,0,radius,radius])
    partial=[]
    for n in (1,2,3):
        mass=sum(weights[:n])
        mu=sum(x*w for x,w in zip(observations[:n],weights[:n]))/mass
        variance=sum(w*(x-mu)**2 for x,w in zip(observations[:n],weights[:n]))/mass
        sd=math.sqrt(variance)
        partial.append((100+100*(mu-sd),100+100*mu,100+100*(mu+sd)))
    assert math.isclose(mu,(4+4*j)/3,abs_tol=1e-12)
    assert math.isclose(variance,20/9,abs_tol=1e-12)
    for ident,attr,k in [(f'spread-{j}','x1',0),(f'mean-{j}','cx',1),(f'spread-{j}','x2',2)]:
        values=[p[k] for p in partial]
        check_track('gaussian-emission-update',ident,attr,[v for v in values for _ in range(2)])

for p in (ROOT/'docs/theory/paradigms/probabilistic/graphical-models').glob('hidden-markov-models*.md'):
    source=p.read_text()
    for stem in ('hmm-feasible-posterior-decoding','hmm-gaussian-emission-update'):
        for attr,kind in [('src','still'),('data-motion-src','motion'),('data-still-src','still')]:
            assert f' {attr}="../../../../assets/concept-animations/{stem}-{kind}.svg"' in source
        assert f'](../../../../assets/concept-animations/{stem}-still.svg)' in source
    blocks=re.findall(r'^[ \t]*\$\$[ \t]*\n(.*?)\n[ \t]*\$\$[ \t]*$',source,re.M|re.S)
    for equation in (
        r'S(\hat z)=\sum_{t=1}^T\gamma_t(\hat z_t),\qquad'+'\n'+r'\mathbb E[L_{\mathrm{Hamming}}(z,\hat z)\mid x]=T-S(\hat z).',
        r'\mu_j^{\mathrm{new}}=\frac{\sum_t\gamma_t(j)x_t}{\sum_t\gamma_t(j)},\qquad'+'\n'+r'(\sigma_j^2)^{\mathrm{new}}=\frac{\sum_t\gamma_t(j)(x_t-\mu_j^{\mathrm{new}})^2}{\sum_t\gamma_t(j)}.',
    ):
        assert blocks.count(equation)==1,(p,equation)
print('HMM feasible posterior decoding and Gaussian emission moments: tracks and bilingual source passed')
