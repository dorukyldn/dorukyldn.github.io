"""İnce tel moment yöntemi (karma potansiyel, düğümlerde akım darbesi, segmentlerde yük darbesi).

Tel(yollar) ile geometri kurulur: yollar = [(noktalar, segment sayısı, yarıçap), ...]. Aynı koordinattaki uçlar bağlanır,
ikiden çok telin buluştuğu düğümler de olur. Toprak düzlemi için yapının kendisi z=0'a göre aynalanıp empedans ikiye bölünür.
"""
import numpy as np

E0, M0, C0 = 8.8541878e-12, 4e-7*np.pi, 299792458.
GX, GW = np.polynomial.legendre.leggauss(4)


class Tel:
    def __init__(s, yollar):
        A, B, a = [], [], []
        for P, n, r in yollar:
            P = np.asarray(P, float); L = np.linalg.norm(np.diff(P, axis=0), axis=1); ns = np.maximum(1, np.round(n*L/L.sum()).astype(int)) if np.isscalar(n) else np.asarray(n)
            for i, m in enumerate(ns): t = np.linspace(0, 1, m + 1)[:, None]; q = P[i] + t*(P[i + 1] - P[i]); A += list(q[:-1]); B += list(q[1:]); a += [r]*m
        s.A, s.B, s.a = np.array(A), np.array(B), np.array(a); s.D = np.linalg.norm(s.B - s.A, axis=1); s.M = (s.A + s.B)/2
        dug = {}
        for i in range(len(s.D)):
            for uc, p in ((0, s.A[i]), (1, s.B[i])): dug.setdefault(tuple(np.round(p/s.D.min()*1e3).astype(int)), []).append((i, uc, p))
        s.baz = [(v[0][0], w[0], v[0][2]) for v in dug.values() for w in v[1:]]
        s.p = np.array([b[0] for b in s.baz]); s.q = np.array([b[1] for b in s.baz]); s.N = np.array([b[2] for b in s.baz])

    def dugum(s, nokta): return int(np.argmin(np.linalg.norm(s.N - np.asarray(nokta, float), axis=1)))

    @staticmethod
    def cek(O, A, B, a, k):
        """Gözlem noktaları O, kaynak doğru parçaları A->B: ∫ exp(-jkR)/R dl (durağan kısım analitik)."""
        L = np.linalg.norm(B - A, axis=1); u = (B - A)/L[:, None]; d = O[:, None] - A[None]; z = (d*u).sum(-1); r2 = np.maximum((d*d).sum(-1) - z*z, 0) + a*a; r = np.sqrt(r2)
        S = np.arcsinh((L - z)/r) + np.arcsinh(z/r)
        for x, w in zip(GX, GW): t = L*(x + 1)/2; R = np.sqrt((t - z)**2 + r2); S = S + w*L/2*(np.exp(-1j*k*R) - 1)/R
        return S

    def Z(s, f, yuk=None):
        w = 2*np.pi*f; k = w/C0; P = s.cek(s.M, s.A, s.B, s.a, k)/s.D; p, q = s.p, s.q
        h1, h2 = s.N - s.M[p], s.M[q] - s.N; T = h1 + h2
        G1, G2 = s.cek(s.N, s.M[p], s.N, s.a[p], k), s.cek(s.N, s.N, s.M[q], s.a[q], k); u1 = h1/np.linalg.norm(h1, axis=1)[:, None]; u2 = h2/np.linalg.norm(h2, axis=1)[:, None]
        V = (T@u1.T)*G1 + (T@u2.T)*G2; F = P[np.ix_(p, p)] - P[np.ix_(p, q)] - P[np.ix_(q, p)] + P[np.ix_(q, q)]
        Z = 1j*w*M0/4/np.pi*V + F/(1j*w*4*np.pi*E0)
        if yuk:
            for i, z in yuk.items(): Z[i, i] += z
        return Z

    def coz(s, f, besleme, yuk=None):
        """besleme: {düğüm: gerilim} ya da tek düğüm. Akım vektörü döner."""
        V = np.zeros(len(s.p), complex); b = besleme if isinstance(besleme, dict) else {besleme: 1.}
        for i, v in b.items(): V[i] = v
        return np.linalg.solve(s.Z(f, yuk), V)

    def Zg(s, f, dugum): return 1/s.coz(f, dugum)[dugum]

    def uzak(s, f, I, th, ph):
        """Uzak alan (Eθ, Eφ) x r; th, ph aynı biçimli diziler (radyan)."""
        k = 2*np.pi*f/C0; th, ph = np.broadcast_arrays(th, ph); st, ct, sp, cp = np.sin(th), np.cos(th), np.sin(ph), np.cos(ph)
        r = np.stack([st*cp, st*sp, ct], -1); et = np.stack([ct*cp, ct*sp, -st], -1); ep = np.stack([-sp, cp, 0*sp], -1); h1, h2 = s.N - s.M[s.p], s.M[s.q] - s.N; c1, c2 = s.N - h1/2, s.N + h2/2
        W = (I*np.exp(1j*k*r@c1.T))@h1 + (I*np.exp(1j*k*r@c2.T))@h2; c = -1j*k*376.73/4/np.pi; return c*(W*et).sum(-1), c*(W*ep).sum(-1)

    def yon(s, f, I, th, ph, n=61, m=72):
        """Verilen yönlerde yönlülük (sayı) ve ışıma direnci hesabı için toplam güç: D, Prad."""
        x, w = np.polynomial.legendre.leggauss(n); P = np.arange(m)*2*np.pi/m; T, F = np.meshgrid(np.arccos(x), P, indexing='ij'); a, b = s.uzak(f, I, T, F); U = (abs(a)**2 + abs(b)**2)/2/376.73; Pr = (U*w[:, None]).sum()*2*np.pi/m
        a, b = s.uzak(f, I, th, ph); return 4*np.pi*(abs(a)**2 + abs(b)**2)/2/376.73/Pr, Pr


def dipol(L, a, n=41): return Tel([([(0, 0, -L/2), (0, 0, L/2)], n + n % 2, a)])


if __name__ == '__main__':
    l = C0/3e8
    for a in (1e-5, 1e-3, 5e-3): t = dipol(.5*l, a*l, 60); I = t.coz(3e8, t.dugum((0, 0, 0))); D, P = t.yon(3e8, I, np.pi/2, 0.); i = t.dugum((0, 0, 0)); print(a, 'Z', 1/I[i], 'D', D, 'Rışıma', 2*P/abs(I[i])**2)
    n = 60; F = np.linspace(0, 2*np.pi, n + 1); R = l/2/np.pi*1.; q = Tel([(np.c_[R*np.cos(F), R*np.sin(F), 0*F], [1]*n, 1e-3*l)]); print('halka C=λ', q.Zg(3e8, q.dugum((R, 0, 0))))
    d = .01*l; L = .47*l; g = Tel([([(0, 0, 0), (0, 0, L/2), (d, 0, L/2), (d, 0, -L/2), (0, 0, -L/2), (0, 0, 0)], [23, 1, 46, 1, 23], 1e-3*l)]); print('katlanmış', g.Zg(3e8, g.dugum((0, 0, 0))), 'tek', dipol(L, 1e-3*l, 46).Zg(3e8, 22))
    t = dipol(.1*l, 1e-4*l, 40); print('0,1λ', t.Zg(3e8, t.dugum((0, 0, 0))), '20π²:', 20*np.pi**2*.01)
