"""Numerical sanity check of constants in PROOF.md (double precision and mpmath).  It proves nothing.

(A) Lemmas 3 and 4 for random and extremal points on the interval [-2,2] and on the unit circle.
(B) Inequality (2): |p'(z_j)| >= exp(k g(a)) for weighted Fekete points on [-2,2]; the resulting value of
    -log(area)/sqrt n against 2 g(a).  Control: with the points not adapted to a (Chebyshev) (2) fails.
(C) Lemma 6 for the points a_i = 5+exp(-i^b): |p| > 1 on the circles, |p'| >= 3^k at the zeros in [-2,2].
(D) Section 6: sum of the weights, G, the ratio of the two sums, the critical values; for n = 4, t = 10 the areas.
    Control: for n = 3 there is no gain (G = 0).
"""
import sys
from math import acosh, cos, exp, log, pi, sqrt

import mpmath as mp
import numpy as np


def fail(msg):
    print("FAIL", msg)
    sys.exit(1)


def lsum(z, t):
    d = np.abs(z[:, None] - z[None, :]) + t
    np.fill_diagonal(d, 1.0)
    return np.log(d).sum(axis=1)


def part_a(rng):
    worst = -1e9
    for m in (2, 5, 20, 80, 200):
        t = float(m) ** -6
        cheb = 2 * np.cos((2 * np.arange(m) + 1) * pi / (2 * m))
        circ = np.exp(2j * pi * np.arange(m) / m)
        for z in (cheb, circ, rng.uniform(-2, 2, m), np.exp(2j * pi * rng.uniform(0, 1, m)), np.zeros(m)):
            s = lsum(z, t)
            bound = m * log(4 * exp(2) * m ** 3) + 3
            worst = max(worst, (s.sum() - bound) / m)
            if s.sum() > bound:
                fail("Lemma 4")
    print("(A) Lemma 4: largest (left side - right side)/m = %.2f < 0" % worst)


def weighted(m, k, a):
    """maximum of sum log|x_i-x_j| + k sum log|x_j-a| on [-2,2]; x = 2 cos(theta), projected Newton on inner points"""
    x = 2 * np.cos(np.pi * np.arange(m - 1, -1, -1) / (m - 1))
    # the point 2 (nearest to a) need not be used; the point -2 always is
    free = np.ones(m, bool)
    free[0] = False
    for _ in range(400):
        d = x[:, None] - x[None, :]
        np.fill_diagonal(d, np.inf)
        g = (1 / d).sum(axis=1) + k / (x - a)
        H = 1 / d ** 2
        np.fill_diagonal(H, -(1 / d ** 2).sum(axis=1) - k / (x - a) ** 2)
        act = free.copy()
        if x[-1] >= 2 and g[-1] > 0:
            act[-1] = False
        idx = np.where(act)[0]
        step = np.zeros(m)
        step[idx] = -np.linalg.solve(H[np.ix_(idx, idx)], g[idx])
        lam = 1.0
        while True:
            y = x + lam * step
            if np.all(np.diff(y) > 0.2 * np.diff(x)) and y[-1] <= 2 + 1e-15:
                break
            lam /= 2
            if lam < 1e-6:
                y = x + lam * step
                y[-1] = min(y[-1], 2.0)
                break
        x = y
        if lam == 1.0 and np.abs(step).max() < 1e-12:
            return x
    fail("Newton iteration did not converge")


def part_b():
    for a in (2.5, 4.0):
        g = acosh(a / 2)
        row = []
        for n in (25, 100, 400, 900):
            k = int(np.ceil(sqrt(n)))
            m = n - k
            x = weighted(m, k, a)
            ld = lsum(x, 0.0) + k * np.log(np.abs(x - a))
            if ld.min() < k * g - 1e-8:
                fail("(2) for a = %s, n = %d" % (a, n))
            # leading terms of the area: circles at the z_j and the component at a
            rad = -np.log(np.abs(a - x)).sum() / k
            la = np.logaddexp.reduce(np.append(log(pi) - 2 * ld, log(pi) + 2 * rad))
            row.append(-la / sqrt(n))
        print("(B) a = %.1f: min |p'| >= exp(k g); -log(sum of leading terms)/sqrt n for n = 25, 100, 400, 900:" % a,
              " ".join("%.3f" % v for v in row), " limit 2g = %.3f" % (2 * g))
        if not all(abs(row[i + 1] - 2 * g) < abs(row[i] - 2 * g) for i in range(3)):
            fail("no approach to 2g")
    n, k, a = 400, 20, 2.5
    m = n - k
    x = 2 * np.cos((2 * np.arange(m) + 1) * pi / (2 * m))
    ld = lsum(x, 0.0) + k * np.log(np.abs(x - a))
    if ld.min() >= k * acosh(a / 2):
        fail("control of (2)")
    print("(B) control: with Chebyshev points (2) fails: %.2f < %.2f" % (ld.min(), k * acosh(a / 2)))


def part_c():
    mp.mp.dps = 60
    done = 0
    for b in (0.5, 1.0, 2.0):
        for M, ell in ((1, 3), (2, 2), (4, 1), (4, 3), (6, 2)):
            pts = [5 + mp.exp(-mp.mpf(i) ** b) for i in range(1, M + 1)]
            S = max([sum(mp.log(2 / abs(u - v)) for v in pts if v != u) for u in pts])
            n = int(max(8 * ell * S, 2 * M * ell, 10)) + 1
            m = n - M * ell
            zs = [2 * mp.cos((2 * j + 1) * mp.pi / (2 * m)) for j in range(m)]
            rho = mp.exp(-mp.mpf(n) / (5 * ell))
            for u in pts:
                for q in range(8):
                    z = u + rho * mp.expjpi(mp.mpf(q) / 4)
                    v = sum(mp.log(abs(z - w)) for w in zs) + ell * sum(mp.log(abs(z - w)) for w in pts)
                    if v <= 0:
                        fail("Lemma 6, circle")
            for x in zs:
                v = sum(mp.log(abs(x - w)) for w in zs if w != x) + ell * sum(mp.log(abs(x - w)) for w in pts)
                if v < M * ell * mp.log(3):
                    fail("Lemma 6, derivative")
            done += 1
    print("(C) Lemma 6: %d configurations at the smallest admissible n" % done)


def fekete(n):
    c = np.zeros(n)
    c[-1] = 1
    inner = np.sort(np.polynomial.legendre.legroots(np.polynomial.legendre.legder(c)))
    x = np.concatenate(([-1.0], inner, [1.0]))
    return x, np.polynomial.legendre.legval(x, c)


def dsum(x):
    return np.exp(-2 * lsum(x, 0.0)).sum()


def area(zeros, deg=12):
    """area of the lemniscate with isolated components: pi sum k |c_k|^2 for the inverse branches"""
    tot = mp.mpf(0)
    for z0 in zeros:
        p = [mp.mpf(1)]
        for w in zeros:
            if w != z0:
                q = [mp.mpf(0)] * (len(p) + 1)
                for i, v in enumerate(p):
                    q[i] += v * (z0 - w)
                    q[i + 1] += v
                p = q
        series = [mp.mpf(0)] + p + [mp.mpf(0)] * deg
        inv = [mp.mpf(0), 1 / series[1]]
        for d in range(2, deg):
            pw, coef = [mp.mpf(1)] + [mp.mpf(0)] * d, mp.mpf(0)
            for i in range(1, d + 1):
                new = [mp.mpf(0)] * (d + 1)
                for u in range(d + 1):
                    for v in range(1, min(len(inv), d + 1 - u)):
                        new[u + v] += pw[u] * inv[v]
                pw = new
                if i >= 2:
                    coef += series[i] * pw[d]
            inv.append(-coef / series[1])
        tot += mp.pi * sum(i * inv[i] ** 2 for i in range(1, deg))
    return tot


def part_d():
    least = 1e9
    for n in range(3, 41):
        N = n - 1
        x, P = fekete(n)
        w = P ** -2
        W = w.sum()
        if abs(W / (n * (n - 1)) - 1) > 1e-9:
            fail("sum of weights")
        k = n - 2
        G = sum((w[j] - 1) / (x[k] - x[j]) for j in range(k))
        if n == 3:
            if abs(G) > 1e-12:
                fail("control n = 3")
            continue
        if G < n * (n - 3) / 2 - 1e-9 or w[k] > n + 1 + 1e-9 or np.diff(x).min() < 1 / N ** 2:
            fail("G, w_k or gap, n = %d" % n)
        h = G / (8 * N ** 4 * W)
        y = x.copy()
        y[k] += h
        gain = 1 - dsum(y) / dsum(x)
        if gain < (1 - 1e-6) * G ** 2 / (8 * N ** 4 * W ** 2):
            fail("gain, n = %d" % n)
        least = min(least, gain * 288 * N ** 4)
        for pts in (2 * x, 2 * y):
            for u, v in zip(pts[:-1], pts[1:]):
                s = np.linspace(u, v, 41)[1:-1]
                if np.exp(np.log(np.abs(s[:, None] - pts[None, :])).sum(axis=1).max()) < 3 / (8 * N ** 2):
                    fail("critical value")
    print("(D) n = 4..40: gain of the sum times 288 N^4 >= %.2f; weights, G, gaps, critical values as stated; n = 3: G = 0" % least)
    mp.mp.dps = 40
    t = mp.mpf(10)
    s5 = mp.sqrt(5)
    f = area([-2 * t, -2 * t / s5, 2 * t / s5, 2 * t])
    hh = mp.mpf(1) / 1000
    p = area([-2 * t, -2 * t / s5, 2 * t * (1 / s5 + hh), 2 * t])
    q = area([-2 * t, -t, t, 2 * t])
    print("(D) n = 4, K = [-20,20]: area for the Fekete polynomial / pi = %s, inner point moved: %s, zeros +-20, +-10: %s"
          % tuple(mp.nstr(v / mp.pi, 8) for v in (f, p, q)))
    if not (q < p < f):
        fail("areas")


def main():
    part_a(np.random.default_rng(1040))
    part_b()
    part_c()
    part_d()
    print("check OK")


main()
