"""Rastgele biçimli yama için iki boyutlu boşluk çözücüsü (sonlu fark): manyetik duvar kenar, kısa devre düğümleri, yarıklar.

coz(maske, kısa, d) → (k₀·√εe öz değerleri, gerilim haritaları). Kenar gerilimlerinden sonsuz toprak üstünde ışıma, Q, verim ve yönlülük.
Tek düğümlük kısa devre, yarıçapı yaklaşık 0,2·d olan bir pime karşılık gelir. Uzunluklar metre.
"""
import numpy as np
from yama import C0, ETA, SIG
E0 = 8.8541878e-12


def izgara(gen, yuk, d):
    """Hücre merkezleri: (X, Y), gen × yuk dikdörtgeni, merkezde (0, 0)."""
    n, m = int(round(gen/d)), int(round(yuk/d)); return np.meshgrid((np.arange(n) - (n - 1)/2)*d, (np.arange(m) - (m - 1)/2)*d)


def coz(M, kisa, d, n=2):
    """M: metal maskesi, kisa: kısa devre maskesi (düğüm V = 0). En küçük n sıfırdan farklı öz değer."""
    ic = M & ~kisa; no = -np.ones(M.shape, int); no[ic] = np.arange(ic.sum()); N = ic.sum(); A = np.zeros((N, N))
    for ax in (0, 1):
        a, b = (slice(None, -1), slice(1, None)); s1 = (a, slice(None)) if ax == 0 else (slice(None), a); s2 = (b, slice(None)) if ax == 0 else (slice(None), b)
        i, j = no[s1].ravel(), no[s2].ravel(); o = (M[s1] & M[s2]).ravel(); t = o & (i >= 0) & (j >= 0); np.add.at(A, (i[t], i[t]), 1); np.add.at(A, (j[t], j[t]), 1); A[i[t], j[t]] -= 1; A[j[t], i[t]] -= 1
        for p, q in ((i, j), (j, i)): t = o & (p >= 0) & (q < 0); np.add.at(A, (p[t], p[t]), 1)
    w, v = np.linalg.eigh(A); b = 0 if kisa.any() else 1; R = []
    for q in range(b, b + n): V = np.full(M.shape, np.nan); V[M] = 0.; V[ic] = v[:, q]; R.append(V/np.nanmax(abs(V)))
    return np.sqrt(np.maximum(w[b:b + n], 0))/d, R


def kenar(M, V, X, Y, d):
    """Kenar parçaları: orta noktalar ve gerilim × teğet (saat yönünün tersi)."""
    P, K = [], []; Z = np.pad(M, 1); W = np.nan_to_num(V)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        k = M & ~Z[1 + dy:Z.shape[0] - 1 + dy, 1 + dx:Z.shape[1] - 1 + dx]; P.append(np.c_[X[k] + dx*d/2, Y[k] + dy*d/2]); K.append(W[k][:, None]*np.array([-dy, dx])*d)
    return np.concatenate(P), np.concatenate(K)


def isi(M, V, X, Y, d, f, h, er, td=0., n=36, metal=None):
    """→ dict(D (dB, en büyük), dik (dB), Qr, eta, Q, bant (VSWR<2 bağıl), th, E, H düzlemi)."""
    P, K = kenar(M, V, X, Y, d); k = 2*np.pi*f/C0; t = (np.arange(n) + .5)*np.pi/2/n; p = (np.arange(2*n) + .5)*np.pi/n; T_, F = np.meshgrid(t, p)

    def alan(T_, F): s = np.sin(T_); f_ = np.exp(1j*k*((s*np.cos(F))[..., None]*P[:, 0] + (s*np.sin(F))[..., None]*P[:, 1])); a, b = f_@K[:, 0], f_@K[:, 1]; return abs((a*np.cos(F) + b*np.sin(F))*np.cos(T_))**2 + abs(b*np.cos(F) - a*np.sin(F))**2
    U = alan(T_, F)*4*k*k/32/np.pi**2/ETA; Pr = (U*np.sin(T_)).sum()*np.pi/2/n*np.pi/n; We = E0*er/2/h*np.nansum(V**2)*d*d; w = 2*np.pi*f; Qr = w*We/Pr; Rs = np.sqrt(np.pi*f*4e-7*np.pi/SIG); Ql = td + 2*Rs/(w*4e-7*np.pi*h); q = 1/Qr + Ql
    u0 = alan(np.array([0.]), np.array([0.]))[0]*4*k*k/32/np.pi**2/ETA; return dict(D=10*np.log10(4*np.pi*U.max()/Pr), dik=10*np.log10(4*np.pi*u0/Pr + 1e-12), Qr=Qr, eta=1/Qr/q, Q=1/q, bant=q/np.sqrt(2), alan=alan)
