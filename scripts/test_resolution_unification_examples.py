import unittest

def var(name): return ('var',name)
def term(name,*args): return (name,*args)
def isvar(t): return t[0]=='var'
def subst(t,s):
    if isvar(t): return subst(s[t],s) if t in s else t
    return (t[0],*(subst(a,s) for a in t[1:]))
def occurs(v,t): return v==t or (not isvar(t) and any(occurs(v,a) for a in t[1:]))
def unify(left,right):
    s={}; pending=[(left,right)]
    while pending:
        a,b=pending.pop(0); a,b=subst(a,s),subst(b,s)
        if a==b: continue
        if isvar(b) and not isvar(a): a,b=b,a
        if isvar(a):
            if occurs(a,b): return None
            s[a]=b
        elif isvar(b) or a[0]!=b[0] or len(a)!=len(b): return None
        else: pending.extend(zip(a[1:],b[1:]))
    return {v:subst(t,s) for v,t in s.items()}

class Examples(unittest.TestCase):
    def test_resolution(self):
        x,y=var('x'),var('y'); a,b=term('a'),term('b')
        p,q=term('P',x,term('f',y)),term('P',a,term('f',b))
        s=unify(p,q); self.assertEqual(s,{x:a,y:b}); self.assertEqual(subst(p,s),subst(q,s))
        self.assertEqual([subst(t,s) for t in (term('Q',x),term('R',b))],[term('Q',a),term('R',b)])
    def test_occurs_check(self):
        x,y=var('x'),var('y'); self.assertIsNone(unify(term('P',x,x),term('P',y,term('f',y))))
        self.assertIsNotNone(unify(term('P',x,x),term('P',y,y)))


    def test_factoring(self):
        x,a=var('x'),term('a')
        clause=(term('P',x),term('P',a),term('Q',x))
        s=unify(clause[0],clause[1]); self.assertEqual(s,{x:a})
        self.assertEqual({subst(t,s) for t in clause},{term('P',a),term('Q',a)})

    def test_standardize_apart(self):
        x,y=var('x'),var('y')
        left,right=term('P',x),term('P',term('f',x))
        self.assertIsNone(unify(left,right))
        renamed=subst(right,{x:y})
        s=unify(left,renamed); self.assertEqual(s,{x:term('f',y)})
        self.assertEqual(subst(left,s),subst(renamed,s))
        self.assertEqual([subst(t,s) for t in (term('Q',x),subst(term('R',x),{x:y}))],[term('Q',term('f',y)),term('R',y)])

if __name__=='__main__': unittest.main()
