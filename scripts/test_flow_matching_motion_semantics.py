"""Independent interpolation/Bezier checks; toy paths are not learned ODE samples."""
from pathlib import Path
import unittest,re,math,xml.etree.ElementTree as E
N='{http://www.w3.org/2000/svg}';A=Path(__file__).resolve().parents[1]/'docs/assets/concept-animations'
def root(stem,kind='motion'):return E.parse(A/f'{stem}-{kind}.svg').getroot()
def point(poly,t):
 ps=list(poly)
 while len(ps)>1:ps=[tuple((1-t)*a+t*b for a,b in zip(p,q)) for p,q in zip(ps,ps[1:])]
 return ps[0]
class Flow(unittest.TestCase):
 def test_cfm_cursor_and_constant_velocity(self):
  r=root('cfm-conditional-bridge');markers=[e for e in r.iter(N+'circle') if e.get('class')=='moving']
  for circle,(x0,x1) in zip(markers,[(2.05,2.30),(1.29,.72),(.33,1.59)]):
   anims={a.get('attributeName'):a for a in circle};self.assertEqual(set(anims),{'cx','cy'})
   for k in range(1001):
    t=k/1000;xs=list(map(float,anims['cx'].get('values').split(';')));ys=list(map(float,anims['cy'].get('values').split(';')))
    self.assertAlmostEqual(xs[0]*(1-t)+xs[1]*t,90+385*t)
    self.assertAlmostEqual((350-(ys[0]*(1-t)+ys[1]*t))/100,(1-t)*x0+t*x1)
   for a in anims.values():self.assertEqual(a.get('keyTimes'),'0;1');self.assertEqual(a.get('dur'),'9s')
  for a in r.iter(N+'animate'):
   if a.get('attributeName') in ['x1','x2']:self.assertEqual(a.get('values'),'90;475');self.assertEqual(a.get('keyTimes'),'0;1')
 def test_cfm_still_at_shared_time(self):
  r=root('cfm-conditional-bridge','still');cs=[e for e in r.iter(N+'circle') if e.get('r')=='10']
  for e,(a,b) in zip(cs,[(145,120),(221,278),(317,191)]):
   self.assertAlmostEqual(float(e.get('cx')),90+385*.575,delta=.0051);self.assertAlmostEqual(float(e.get('cy')),a+(.575)*(b-a),delta=.0051)
 def test_reflow_exact_time_coordinates_and_midpoint(self):
  curves=[[(66,190),(135,100),(243,256),(330,173)],[(66,295),(139,222),(244,357),(330,280)]]
  r=root('rectified-reflow-coupling');cs=[e for e in r.iter(N+'circle') if e.get('class')=='moving']
  for i,e in enumerate(cs):
   p=curves[i//2]
   for j,a in enumerate(e):
    vals=list(map(float,a.get('values').split(';')));ts=list(map(float,a.get('keyTimes').split(';')));self.assertEqual(len(vals),201)
    for t,v in zip(ts,vals):
     expected=point(p,t)[j] if i%2==0 else (1-t)*p[0][j]+t*p[-1][j]+(366 if j==0 else 0)
     self.assertAlmostEqual(v,expected,delta=.00000051)
    for k in range(1000):
     t=k/1000;seg=min(int(t*200),199);f=t*200-seg;rendered=vals[seg]*(1-f)+vals[seg+1]*f
     expected=point(p,t)[j] if e in cs[::2] else (1-t)*p[0][j]+t*p[-1][j]+(366 if j==0 else 0)
     self.assertAlmostEqual(rendered,expected,delta=.005)
  for kind in ['motion','still']:
   rr=root('rectified-reflow-coupling',kind);rest=[e for e in rr.iter(N+'circle') if e.get('class')=='rest'] if kind=='motion' else [e for e in rr.iter(N+'circle') if e.get('r')=='10']
   self.assertEqual(len(rest),4)
   for i,e in enumerate(rest):
    p=curves[i//2];expected=point(p,.5) if i%2==0 else ((p[0][0]+p[-1][0])/2+366,(p[0][1]+p[-1][1])/2)
    self.assertAlmostEqual(float(e.get('cx')),expected[0]);self.assertAlmostEqual(float(e.get('cy')),expected[1])
 def test_bilingual_source_hooks_and_time_caveats(self):
  d=A.parents[1]/'theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching'
  for topic in ['conditional-flow-matching','rectified-flow']:
   for suffix in ['', '.zh-TW']:
    s=(d/f'{topic}{suffix}.md').read_text();self.assertIn('<img data-source-asset-urls',s);self.assertIn('data-still-src=',s);self.assertIn('tabindex="0"',s);self.assertIn('$t=0.5',s)
 def test_long_equations_use_bilingual_display_blocks(self):
  d=A.parents[1]/'theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching'
  for topic in ['conditional-flow-matching','rectified-flow']:
   texts=[(d/f'{topic}{suffix}.md').read_text() for suffix in ['', '.zh-TW']]
   for s in texts:
    inline=re.findall(r'\\\((.*?)\\\)',s)
    self.assertFalse(any(len(x)>55 for x in inline))
    self.assertFalse(any('RectFlow' in x or '\\mathbb E' in x for x in inline))
   normalize=lambda s: re.sub(r'\s+','',s)
   self.assertEqual([normalize(x) for x in re.findall(r'\$\$(.*?)\$\$',texts[0],re.S)], [normalize(x) for x in re.findall(r'\$\$(.*?)\$\$',texts[1],re.S)])

class CouplingAndBridge(unittest.TestCase):
 def test_otcfm_pair_markers_and_costs(self):
  r=root('otcfm-minibatch-coupling'); moving=next(g for g in r.iter(N+'g') if g.get('class')=='moving')
  markers=list(moving.iter(N+'circle')); self.assertEqual(len(markers),4)
  pairs=[(0,5),(4,1),(0,1),(4,5)]
  for i,(marker,(x0,x1)) in enumerate(zip(markers,pairs)):
   a={e.get('attributeName'):e for e in marker.iter(N+'animate')}; self.assertEqual(set(a),{'cx','cy'})
   left=59 if i<2 else 367
   self.assertEqual([float(v) for v in a['cx'].get('values').split(';')],[left,left+211,left+211])
   self.assertEqual([float(v) for v in a['cy'].get('values').split(';')],[264-32*x0,264-32*x1,264-32*x1])
   for e in a.values():
    self.assertEqual([float(t) for t in e.get('keyTimes').split(';')],[0,.8,1]); self.assertEqual(e.get('dur'),'10s'); self.assertEqual(e.get('repeatCount'),'indefinite')
  self.assertEqual(sum((b-a)**2 for a,b in pairs[:2])/2,17)
  self.assertEqual(sum((b-a)**2 for a,b in pairs[2:])/2,1)
  self.assertEqual([(a+b)/2 for a,b in pairs[:2]],[2.5,2.5])
  targets=[b-a for a,b in pairs[:2]]
  mean=sum(targets)/2
  self.assertEqual(mean,1); self.assertEqual(sum((u-mean)**2 for u in targets)/2,16)
 def test_interpolant_marker_samples(self):
  r=root('interpolant-noise-bridge'); moving=next(g for g in r.iter(N+'g') if g.get('class')=='moving')
  markers=list(moving.iter(N+'circle')); self.assertEqual(len(markers),3)
  for marker,z in zip(markers,[-1,0,1]):
   a={e.get('attributeName'):e for e in marker.iter(N+'animate')}; self.assertEqual(set(a),{'cx','cy'})
   for axis,e in a.items():
    times=[float(t) for t in e.get('keyTimes').split(';')]; vals=[float(v) for v in e.get('values').split(';')]
    self.assertEqual(len(times),22); self.assertEqual(len(times),len(vals)); self.assertEqual(e.get('dur'),'10s'); self.assertEqual(e.get('repeatCount'),'indefinite')
    for k,(clock,v) in enumerate(zip(times,vals)):
     t=min(k/20,1); self.assertAlmostEqual(clock,min(.04*k,.8) if k<21 else 1)
     expected=80+480*t if axis=='cx' else 188-90*(-1+2*t+2.4*t*(1-t)*z)
     self.assertAlmostEqual(v,expected,delta=.0051)
 def test_interpolant_bilingual_mobile_equation_source(self):
  d=A.parents[1]/'theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching'
  pages=[(d/f'stochastic-interpolants{suffix}.md').read_text() for suffix in ['', '.zh-TW']]
  for s in pages:
   self.assertFalse(any(len(x)>55 for x in re.findall(r'\\\((.*?)\\\)',s)))
   self.assertNotRegex(s,r'\\\([^)]*\\mathcal L_[bs]')
  normalize=lambda s: re.sub(r'\s+','',s)
  blocks=[[normalize(x) for x in re.findall(r'\$\$(.*?)\$\$',s,re.S)] for s in pages]
  self.assertEqual(blocks[0],blocks[1]); self.assertEqual(len(blocks[0]),9)

 def test_new_walkthrough_display_math_contract(self):
  d=A.parents[1]/'theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching'
  cases=[
   ('minibatch-ot-flow-matching',2,r'\begin{aligned}p(x)&=\frac{1}{1+\exp(8(x-2.25))},\\v^*(x)&=5p(x)-3(1-p(x)).\end{aligned}'),
   ('stochastic-interpolants',9,r'\begin{aligned}J&=(b+\varepsilon s)\rho-\varepsilon\partial_x\rho\\&=b\rho.\end{aligned}'),
  ]
  for topic,count,expected in cases:
   with self.subTest(topic=topic):
    all_blocks=[]
    for suffix in ['', '.zh-TW']:
     page=(d/f'{topic}{suffix}.md').read_text()
     self.assertNotRegex(page,r'(?m)^\s*\$\s*$')
     blocks=[re.sub(r'\s+','',x) for x in re.findall(r'\$\$(.*?)\$\$',page,re.S)]
     self.assertEqual(len(blocks),count)
     self.assertIn(re.sub(r'\s+','',expected),blocks)
     all_blocks.append(blocks)
    self.assertEqual(all_blocks[0],all_blocks[1])



class PlanAndFields(unittest.TestCase):
 def moving(self,stem):
  return next(g for g in root(stem).iter(N+'g') if g.get('class')=='moving')
 def vals(self,e,attr):
  a=next(a for a in e.iter(N+'animate') if a.get('attributeName')==attr)
  self.assertEqual(a.get('keyTimes'),'0;0.8;1')
  self.assertEqual(a.get('dur'),'10s')
  self.assertEqual(a.get('repeatCount'),'indefinite')
  v=list(map(float,a.get('values').split(';')))
  self.assertEqual(v[1],v[2])
  return v
 def lerp(self,v,t):return (1-t)*v[0]+t*v[1]
 def test_plan_marginals_and_cost(self):
  g=self.moving('otcfm-plan-marginals');bars=list(g.findall(N+'rect'))
  self.assertEqual(len(bars),4)
  cost=self.vals(g.find(N+'circle'),'cy')
  for i in range(101):
   t=i/100
   p=[self.lerp(self.vals(e,'width'),t)/220 for e in bars]
   self.assertTrue(all(v>=0 for v in p))
   for mass in [p[0]+p[1],p[2]+p[3],p[0]+p[2],p[1]+p[3]]:
    self.assertAlmostEqual(mass,.5)
   self.assertAlmostEqual(sum(m*c for m,c in zip(p,[1,25,9,1])),17-16*(self.lerp(cost,t)-111)/155)
 def test_score_and_velocity_spatial_probe(self):
  g=self.moving('interpolant-score-velocity')
  lines={e.get('marker-end'):e for e in g.findall(N+'line') if e.get('marker-end')}
  for i in range(101):
   t=i/100
   for name in ['vhead','shead']:
    e=lines[f'url(#{name})']
    x1=self.lerp(self.vals(e,'x1'),t);x2=self.lerp(self.vals(e,'x2'),t)
    x=(x1-320)/150
    self.assertAlmostEqual((x2-x1)/28,2 if name=='vhead' else -x/.36,delta=2e-6)


class NoisyRegressionAndCurrent(unittest.TestCase):
 def moving(self,stem):
  return next(g for g in root(stem).iter(N+'g') if g.get('class')=='moving')
 def vals(self,e,attr):
  a=next(a for a in e.iter(N+'animate') if a.get('attributeName')==attr)
  t=list(map(float,a.get('keyTimes').split(';'))); v=list(map(float,a.get('values').split(';')))
  self.assertEqual(t,[i/20 for i in range(17)]+[1])
  self.assertEqual(len(v),18); self.assertEqual(v[-1],v[-2])
  self.assertEqual(a.get('dur'),'10s'); self.assertEqual(a.get('repeatCount'),'indefinite')
  return v[:17]
 def test_noisy_regression_keyframes(self):
  g=self.moving('otcfm-noisy-regression'); cursor=g.find(N+'line'); red,blue=g.findall(N+'rect'); dot=g.find(N+'circle')
  for i,(x,br,rr,rx,v) in enumerate(zip(self.vals(cursor,'x1'),self.vals(blue,'width'),self.vals(red,'width'),self.vals(red,'x'),self.vals(dot,'cx'))):
   x=(x-120)/100; p=1/(1+math.exp(8*(x-2.25)))
   self.assertAlmostEqual(x,1.25+i/8,delta=1e-7)
   self.assertAlmostEqual(br/400,p,delta=2e-7)
   self.assertAlmostEqual((br+rr)/400,1,delta=3e-7)
   self.assertAlmostEqual(rx,175+br,delta=2e-4)
   self.assertAlmostEqual((v-325)/50,-3+8*p,delta=2e-6)
 def test_current_balance_keyframes(self):
  g=self.moving('interpolant-current-balance'); cursor=g.find(N+'line'); drift,diff,net=g.findall(N+'rect')
  for i,(x,d,w,u,j) in enumerate(zip(self.vals(cursor,'x1'),self.vals(drift,'width'),self.vals(diff,'width'),self.vals(diff,'x'),self.vals(net,'width'))):
   x=(x-320)/150; d=d/90; diffval=(w if u>=310 else -w)/90; j=j/90
   self.assertAlmostEqual(x,-1+i/8,delta=1e-7)
   self.assertAlmostEqual(d,2-x,delta=1e-7)
   self.assertAlmostEqual(diffval,x,delta=1e-7)
   self.assertAlmostEqual(j,d+diffval,delta=1e-7)
   self.assertEqual(j,2)


class GaussianAndEuler(unittest.TestCase):
 def element(self,r,id):
  return next(e for e in r.iter() if e.get('id')==id)
 def anim(self,r,id,attr):
  a=next(e for e in self.element(r,id) if e.get('attributeName')==attr)
  self.assertEqual(a.get('dur'),'10s')
  self.assertEqual(a.get('repeatCount'),'indefinite')
  v=list(map(float,a.get('values').split(';')))
  t=list(map(float,a.get('keyTimes').split(';')))
  self.assertEqual(len(v),len(t))
  self.assertEqual(v[-1],v[-2])
  return v,t
 def test_gaussian_conditional_contraction(self):
  r=root('cfm-gaussian-contraction')
  def interp(id,attr,t):
   v,ts=self.anim(r,id,attr)
   self.assertEqual(ts,[0,.8,1])
   return (1-t)*v[0]+t*v[1]
  for i in range(101):
   t=i/100
   for z in [-1,0,1]:
    id='z'+str(z+1)
    self.assertAlmostEqual((interp(id,'cx',t)-80)/350,t)
    self.assertAlmostEqual((245-interp(id,'cy',t))/65,2*t+(1-.75*t)*z)
   self.assertAlmostEqual(interp('scale','height',t)/200,1-.75*t)
   self.assertAlmostEqual(interp('scale','y',t)+interp('scale','height',t),310)
 def test_euler_step_nodes_and_exact_curve(self):
  r=root('rectified-euler-error')
  v,t=self.anim(r,'four','cy')
  self.assertEqual(t,[0,.2,.4,.6,.8,1])
  self.assertEqual(len(v),6)
  for k,y in enumerate(v[:5]):
   self.assertAlmostEqual((280-y)/195,k*(k-1)/16)
  v,t=self.anim(r,'exact','cy')
  self.assertEqual(t,[i/20 for i in range(17)]+[1])
  self.assertEqual(len(v),18)
  for k,y in enumerate(v[:17]):
   self.assertAlmostEqual((280-y)/195,(k/16)**2,delta=3e-7)
  self.assertEqual(self.anim(r,'straight','cy'),([280,85,85],[0,.8,1]))
  self.assertEqual(self.element(r,'one').get('cy'),'280')
 def test_gaussian_euler_walkthrough_display_math(self):
  d=A.parents[1]/'theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching'
  for topic,eq in [('conditional-flow-matching',r'x_t=2t+(1-0.75t)z.'),('rectified-flow',r'x_{k+1}=x_k+\frac1N v(k/N).')]:
   for suffix in ['', '.zh-TW']:
    page=(d/f'{topic}{suffix}.md').read_text()
    self.assertNotRegex(page,r'(?m)^\s*\$\s*$')
    blocks=[re.sub(r'\s+','',x) for x in re.findall(r'\$\$(.*?)\$\$',page,re.S)]
    self.assertIn(re.sub(r'\s+','',eq),blocks)

if __name__=='__main__':unittest.main()
