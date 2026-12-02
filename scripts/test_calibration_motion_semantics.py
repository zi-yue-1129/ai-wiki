"""Independent arithmetic and causal rendering checks for calibration examples."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as E
N='{http://www.w3.org/2000/svg}'
A=Path(__file__).resolve().parents[1]/'docs/assets/concept-animations'
def root(stem,kind='motion'):return E.parse(A/f'{stem}-{kind}.svg').getroot()
def sample(a,t):
 ts=list(map(float,a.get('keyTimes').split(';')));vs=list(map(float,a.get('values').split(';')))
 i=next((i for i in range(len(ts)-1) if ts[i]<=t<ts[i+1]),len(ts)-2)
 return vs[i]+(t-ts[i])/(ts[i+1]-ts[i])*(vs[i+1]-vs[i])
class Calibration(unittest.TestCase):
 def test_ece_arithmetic_and_bar_geometry(self):
  for kind in ['motion','still']:
   r=root('ece-binned-calibration',kind); total=0
   for i,(n,k,c) in enumerate([(10,2,.25),(20,8,.55),(10,6,.85)]):
    acc=k/n;gap=abs(c-acc);term=n/40*gap;total+=term
    for x,v,col in [(142+185*i,c,'#d6edf5'),(151+185*i,acc,'#f0b15b')]:
     b=next(e for e in r.iter(N+'rect') if e.get('x')==str(x) and e.get('fill')==col)
     self.assertAlmostEqual(float(b.get('height')),163*v);self.assertAlmostEqual(float(b.get('y')),275-163*v)
    texts=[e.text for e in r.iter(N+'text')]
    self.assertIn(f'{term:.4f}',texts);self.assertIn(f'Δ {gap:.2f}',texts)
   self.assertAlmostEqual(total,.15);self.assertIn(f'{total:.4f}',texts)
 def test_weighted_highlight_visible_and_after_gap(self):
  r=root('ece-binned-calibration');nodes=list(r);panel=next(e for e in nodes if e.get('x')=='37')
  for i in range(3):
   gap=next(e for e in nodes if e.get('x')==str(128+185*i));term=next(e for e in nodes if e.get('x')==str([135,242,352][i]))
   self.assertLess(nodes.index(panel),nodes.index(term))
   ga=gap.find(N+'animate');ta=term.find(N+'animate');start=i/3
   self.assertGreater(sample(ga,start+.08),.9);self.assertEqual(sample(ta,start+.08),0)
   self.assertGreater(sample(ta,start+.23),.7)
   guide=next(e for e in nodes if e.get('id')==f'weighted-guide-{i}')
   cy=next(a for a in guide if a.get('attributeName')=='cy')
   self.assertAlmostEqual(sample(cy,start+.20),348)
 def test_ensemble_mean_range_and_forward_only_arrival(self):
  for kind in ['motion','still']:
   r=root('deep-ensemble-spread',kind);circles=list(r.iter(N+'circle'))
   for j,ps in enumerate([(.72,.76,.8),(.2,.5,.8)]):
    mean=sum(ps)/3
    self.assertIn(f'μ={mean:.2f}',[e.text for e in r.iter(N+'text')])
    rng=next(e for e in r.iter(N+'rect') if e.get('y')==str(138+j*143))
    self.assertAlmostEqual(float(rng.get('x')),172+433*min(ps));self.assertAlmostEqual(float(rng.get('width')),433*(max(ps)-min(ps)))
    for e,p in zip(circles[j*3:j*3+3],ps):
     if kind=='still':self.assertAlmostEqual(float(e.get('cx')),172+433*p)
     else:
      a=e.find(N+'animate');vs=list(map(float,a.get('values').split(';')))
      self.assertEqual(vs,sorted(vs));self.assertAlmostEqual(vs[-1],172+433*p)
      for t in [.42,.5,.9,.999]:self.assertAlmostEqual(sample(a,t),172+433*p)
    if kind=='motion':
     self.assertEqual(sample(rng.find(N+'animate'),.42),0)
     label=next(e for e in r.iter(N+'text') if e.text==f'μ={mean:.2f}')
     self.assertEqual(sample(label.find(N+'animate'),.42),0)
 def test_bilingual_hooks_and_boundaries(self):
  D=A.parents[1]/'theory/paradigms/probabilistic/uncertainty-calibration'
  for topic in ['expected-calibration-error','deep-ensembles']:
   for lang in ['', '.zh-TW']:
    s=(D/f'{topic}{lang}.md').read_text();self.assertIn('<img data-source-asset-urls',s);self.assertIn('data-still-src=',s);self.assertIn('tabindex="0"',s)

 def test_temperature_inverse_nll_and_confidence_order(self):
  from math import exp, log, log1p
  for kind in ['motion','still']:
   r=root('temperature-inverse-nll',kind)
   c=next(r.iter(N+'circle'))
   def seq(e,a):
    return [float(v) for v in next(x for x in e if x.get('attributeName')==a).get('values').split(';')] if kind=='motion' else [float(e.get(a))]
   bx=seq(c,'cx'); by=seq(c,'cy')
   bar=next(e for e in r.iter(N+'rect') if e.get('x')=='445' and e.get('fill')=='#2864a0')
   widths=seq(bar,'width')
   self.assertEqual(len(bx),len(by));self.assertEqual(len(bx),len(widths))
   for x,y,w in zip(bx,by,widths):
    beta=(x-78)/106
    p=1/(1+exp(-beta*log(3)))
    loss=log1p(exp(-beta*log(3)))+beta*log(3)/4
    self.assertAlmostEqual(y,268-450*(loss-.5),delta=.002)
    self.assertAlmostEqual(w,150*p,delta=.002)
   self.assertAlmostEqual(bx[-1],184);self.assertAlmostEqual(widths[-1],112.5)
   r=root('temperature-confidence-order',kind)
   dots=list(r.iter(N+'circle'))
   self.assertEqual(len(dots),2)
   curves=[lambda t:1/(1+2*exp(-1/t)),lambda t:1/(1+exp(-.5/t)+exp(-4/t))]
   bars=[next(e for e in r.iter(N+'rect') if e.get('x')=='445' and e.get('fill')==color) for color in ['#2864a0','#a34e29']]
   for dot,fn,bar in zip(dots,curves,bars):
    xs,ys,ws=seq(dot,'cx'),seq(dot,'cy'),seq(bar,'width')
    self.assertEqual(len(xs),len(ys));self.assertEqual(len(xs),len(ws))
    for x,y,w in zip(xs,ys,ws):
     t=.25+(x-78)*3.75/318
     self.assertAlmostEqual(y,268-180*fn(t),delta=.003)
     self.assertAlmostEqual(w,150*fn(t),delta=.003)
   self.assertGreater(curves[0](.25),curves[1](.25))
   self.assertLess(curves[0](4),curves[1](4))
  from html.parser import HTMLParser
  class Images(HTMLParser):
   def __init__(self):
    super().__init__();self.images=[]
   def handle_starttag(self,tag,attrs):
    if tag=='img': self.images.append(dict(attrs))
  D=A.parents[1]/'theory/paradigms/probabilistic/uncertainty-calibration'
  for lang in ['', '.zh-TW']:
   page=D/f'temperature-scaling{lang}.md';s=page.read_text()
   # Avoid relying on a bare delimiter literal in generated source.
   delimiter=chr(36)
   self.assertFalse(any(line.strip()==delimiter for line in s.splitlines()))
   self.assertEqual(sum(line.strip()==delimiter*2 for line in s.splitlines()),2)
   parser=Images();parser.feed(s)
   for stem in ['temperature-inverse-nll','temperature-confidence-order']:
    matches=[e for e in parser.images if stem in e.get('data-motion-src','')]
    self.assertEqual(len(matches),1);e=matches[0];self.assertTrue(e.get('alt','').strip())
    for attr,suffix in [('src','still'),('data-still-src','still'),('data-motion-src','motion')]:
     self.assertEqual((page.parent/e[attr]).resolve(),(A/f'{stem}-{suffix}.svg').resolve())

if __name__=='__main__':unittest.main()
