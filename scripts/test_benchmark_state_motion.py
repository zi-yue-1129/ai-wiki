"""Check word-alignment and final-state teaching examples against their SVGs."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = {'s': 'http://www.w3.org/2000/svg'}


def canvas(stem, kind='motion'):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot().find('s:g', NS)


def labels(group):
    return [node.text for node in group.findall('s:text', NS)]


class BenchmarkStateMotion(unittest.TestCase):
    def states(self, stem, count):
        groups = canvas(stem).findall('s:g', NS)
        self.assertEqual(len(groups), count)
        for i, group in enumerate(groups):
            anim = group.find('s:animate', NS)
            self.assertEqual(anim.get('values').split(';'),
                             ['1' if j % count == i else '0' for j in range(count+1)])
        self.assertEqual(labels(canvas(stem, 'still')),
                         labels(canvas(stem)) + labels(groups[-1]))
        return groups

    def test_word_alignment(self):
        stem = 'librispeech-wer-alignment'
        words = labels(canvas(stem))[3:13]
        ref, hyp = words[::2], words[1::2]
        operations = ['Ins' if a == '—' else 'Del' if b == '—' else
                      'Match' if a == b else 'Sub' for a, b in zip(ref, hyp)]
        self.assertEqual(operations, ['Match', 'Sub', 'Del', 'Match', 'Ins'])
        a, b = [w for w in ref if w != '—'], [w for w in hyp if w != '—']
        row = list(range(len(b)+1))
        for i, x in enumerate(a, 1):
            new = [i]
            for j, y in enumerate(b, 1):
                new.append(min(row[j]+1, new[-1]+1, row[j-1]+(x != y)))
            row = new
        self.assertEqual(row[-1], 3)
        for i, group in enumerate(self.states(stem, 7)):
            prefix = operations[:i]
            counts = [prefix.count(op) for op in ('Sub', 'Del', 'Ins')]
            self.assertEqual(labels(group)[:len(prefix)], prefix)
            self.assertEqual(labels(group)[len(prefix)+1:len(prefix)+6:2], list(map(str, counts)))
            self.assertEqual(labels(group)[-1], f'{sum(counts)/len(a):.0%}')

    def test_web_state_gates(self):
        stem = 'webarena-state-checks'
        groups = self.states(stem, 6)
        for i, group in enumerate(groups):
            text = labels(group)
            quantities = [0, 0] if i == 0 else [1, 1] if i == 1 else [1, 2]
            self.assertEqual([t for t in text if t == 'Empty' or t.startswith('Qty ') and t[-1].isdigit()],
                             [f'Qty {q}' if q else 'Empty' for q in quantities])
            self.assertEqual(text.count('Done'), 2 if i >= 3 else 0)
        self.assertEqual(labels(groups[-1]),
                         ['Qty 1', 'Done', 'Item ✓', 'Qty ×', 'FAIL · 0',
                          'Qty 2', 'Done', 'Item ✓', 'Qty ✓', 'PASS · 1'])


if __name__ == '__main__':
    unittest.main()
