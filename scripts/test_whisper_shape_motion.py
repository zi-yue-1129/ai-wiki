from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperShapeMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-{stem}-{kind}.svg').getroot()

    def test_centered_frames(self):
        length, fft, hop = 8, 4, 2
        padded = [2, 1, *range(length), 6, 5]
        centers = list(range(0, length+1, hop))
        self.assertEqual(len(centers), 1+length//hop)
        self.assertEqual(len(centers[:-1]), length//hop)
        r = self.root('stft-centered-frames', 'still')
        self.assertEqual([int(e.text) for e in r.iter(NS+'text') if e.get('y')=='149'], padded)
        self.assertEqual([int(e.text) for e in r.iter(NS+'text') if e.get('y')=='270' and e.text!='Center'], centers)
        self.assertEqual([e.text for e in r.iter(NS+'text') if e.get('y')=='231'], ['F0','F1','F2','F3','×'])
        motion = self.root('stft-centered-frames', 'motion')
        scan = next(e for e in motion.iter(NS+'animate') if e.get('attributeName')=='x')
        self.assertEqual(list(map(int,scan.get('values').split(';')))[::2], [79+43*c for c in centers])
        self.assertEqual(172, fft*43)

    def test_encoder_support(self):
        root = self.root('encoder-temporal-stride','motion')
        groups = root.find(f"{NS}g[@class='motion']").findall(NS+'g')
        self.assertEqual(len(groups), 3)
        for j, group in enumerate(groups):
            middle = [h for h in range(6) if abs(h-2*j)<=1]
            first = {f'M{150+80*k} 108L{150+80*h} 163' for h in middle for k in range(6) if abs(k-h)<=1}
            second = {f'M{150+80*h} 199L{150+160*j} 261' for h in middle}
            self.assertEqual({p.get('d') for p in group.findall(NS+'path')}, first|second)
            self.assertEqual(len(group.findall(NS+'circle')),len(first|second))
        self.assertEqual((3000+1)//2,1500)

    def test_assets(self):
        for stem in ('stft-centered-frames','encoder-temporal-stride'):
            for kind in ('motion','still'):
                r=self.root(stem,kind)
                self.assertEqual(r.get('viewBox'),'0 0 640 360')
                ids=[e.get('id') for e in r.iter() if e.get('id')]
                self.assertEqual(len(ids),len(set(ids)))
                animations=list(r.iter(NS+'animate'))
                self.assertEqual(bool(animations),kind=='motion')
                for a in animations:
                    self.assertEqual(a.get('dur'),'12s')
                    self.assertEqual(a.get('repeatCount'),'indefinite')
                    ts=list(map(float,a.get('keyTimes').split(';')))
                    self.assertEqual(ts,sorted(ts))
                    self.assertEqual((ts[0],ts[-1]),(0,1))
                    self.assertEqual(len(ts),len(a.get('values').split(';')))
                for e in r.iter():
                    self.assertNotIn(e.tag.split('}')[-1],('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or k.endswith('href') for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
