"""Original arithmetic/temporal fixtures for native ML guidance, not MQL5 tests."""
import math
import unittest


class NativeMLContractFixtures(unittest.TestCase):
    def test_strict_window(self):
        def rows(end, n=5, h=2):
            window = list(range(end - n + 1, end + 1))
            return [i for i in window if i + h <= end]
        self.assertEqual(rows(109), [105, 106, 107])
        self.assertEqual(rows(110), [106, 107, 108])

    def test_candle_and_impulse(self):
        o, h, l, c = 100, 106, 94, 102
        r = h - l
        body, upper, lower = abs(c-o), h-max(o,c), min(o,c)-l
        self.assertEqual((body, upper, lower), (2, 4, 6))
        self.assertAlmostEqual((body+upper+lower)/r, 1)
        self.assertAlmostEqual((c-l)/r, 2/3)
        self.assertAlmostEqual(min(upper,lower)/max(upper,lower), 2/3)
        changes = [3, -2, 4]
        self.assertAlmostEqual(abs(sum(changes))/sum(map(abs,changes)), 5/9)

    def test_knn(self):
        samples = [(0,0), (1,1), (3,1)]
        selected = sorted(enumerate(samples), key=lambda p: ((p[1][0]-1.2)**2,p[0]))[:2]
        self.assertEqual([i for i,_ in selected], [1,0])
        self.assertAlmostEqual(sum(pair[1] for _,pair in selected)/2, .5)

    def test_logistic_update(self):
        x = [2,-1]
        p, eta = .5, .1
        w = [eta*(1-p)*v for v in x]
        b = eta*(1-p)
        self.assertEqual(w, [.1,-.05])
        self.assertAlmostEqual(sum(a*v for a,v in zip(w,x))+b, .3)

    def test_logistic_fused_gradient(self):
        def loss(z):
            return max(z,0)-z+math.log1p(math.exp(-abs(z)))
        eps = 1e-5
        gradient = (loss(eps)-loss(-eps))/(2*eps)
        self.assertAlmostEqual(loss(0),math.log(2))
        self.assertAlmostEqual(gradient,-.5,places=8)
        self.assertTrue(math.isfinite(loss(1000)))
        self.assertTrue(math.isfinite(loss(-1000)))

    def test_scaler_reparameterization(self):
        w,b,mu,s = 2.,.4,3.,4.
        new_mu,new_s,x = 5.,2.,11.
        raw = w/s
        new_w,new_b = raw*new_s,b+raw*(new_mu-mu)
        self.assertAlmostEqual(w*(x-mu)/s+b,new_w*(x-new_mu)/new_s+new_b)

    def test_ridge_mean_loss(self):
        x,y,lam = [-1,1],[-2,2],1
        w = sum(a*b for a,b in zip(x,y))/(sum(a*a for a in x)+len(x)*lam)
        self.assertAlmostEqual(w,1)
        self.assertAlmostEqual(sum(a*(a*w-b) for a,b in zip(x,y))+len(x)*lam*w,0)

    def test_first_barrier(self):
        quotes=[100.0,99.1,102.4]
        first=next(q for q in quotes if q<=99.2 or q>=102.2)
        self.assertAlmostEqual(first,99.1)
        self.assertAlmostEqual((first-100.2)/(100.2-99.2),-1.1)

    def test_centroid_permutation(self):
        old=[-2,2]
        new=[2.1,-1.9]
        mapping=[min(range(2),key=lambda j: abs(a-new[j])) for a in old]
        self.assertEqual(mapping,[1,0])

    def test_brier(self):
        p,y=[.8,.3],[1,0]
        self.assertAlmostEqual(sum((a-b)**2 for a,b in zip(p,y))/2,.065)
        self.assertAlmostEqual(sum((.5-b)**2 for b in y)/2,.25)


if __name__ == "__main__":
    unittest.main()
