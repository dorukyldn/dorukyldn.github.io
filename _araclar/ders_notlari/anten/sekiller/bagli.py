"""Bağlı rezonatör modeli: beslenen yama + ışıyan parazitik yamalar (geniş bantlı yama dersleri).

y(f) = 1 + jQ₁x₁ + Σ κ²/(1 + jQₙxₙ),  xₙ = f/fₙ − fₙ/f;  κ = k·√(Q₁Qₙ) (kritik bağlaşım κ = 1);  Zgir = R/y.
"""
import numpy as np


def x(f, f0): return f/f0 - f0/f


def zgir(f, R, f1, Q1, par=(), Z0=50.):
    """par: (fₙ, Qₙ, κₙ) listesi. → Z/Z0"""
    y = 1 + 1j*Q1*x(f, f1)
    for fn, qn, kn in par: y = y + kn**2/(1 + 1j*qn*x(f, fn))
    return R/Z0/y


def vswr(z): g = abs((z - 1)/(z + 1)); return (1 + g)/(1 - g + 1e-12)


def band(f, s, S=2.):
    """En geniş kesintisiz VSWR < S aralığı → (alt, üst)."""
    m = np.concatenate(([0], (s < S).astype(int), [0])); d = np.diff(m); a, b = np.where(d == 1)[0], np.where(d == -1)[0] - 1
    if not len(a): return 0., 0.
    i = np.argmax(f[b] - f[a]); return f[a[i]], f[b[i]]


def eniyi(Q, n, S=2., N=3000, tur=5, tohum=1, F=None):
    """n parazitik grupla en geniş bandı arar (rastgele + daralan arama). → (band/f, [R, fₙ/f₁…, κₙ…])"""
    rg = np.random.default_rng(tohum); f = np.linspace(1 - 5/Q, 1 + 5/Q, 900); lo = np.array([.5] + [-3.]*n + [.3]*n); hi = np.array([7.] + [3.]*n + [4.5]*n); en = (0, None); w = hi - lo
    P = lo + rg.random((N, 2*n + 1))*w
    for t in range(tur*3):
        for p in P:
            b = band(f, vswr(zgir(f, p[0], 1, Q, [(1 + p[1 + i]/Q, Q, p[1 + n + i]) for i in range(n)], 1.)), S); v = b[1] - b[0]
            if v > en[0]: en = (v, p)
        w = w*.55; P = np.clip(en[1] + (rg.random((N//4, 2*n + 1)) - .5)*w, lo, hi)
    return en


def gerilim(f, fn, Qn, kn): """Parazitik yamanın beslenen yamaya göre genliği (sığal aralık: rezonansın altında aynı, üstünde ters faz)."""; return -1j*kn/(1 + 1j*Qn*x(f, fn))
