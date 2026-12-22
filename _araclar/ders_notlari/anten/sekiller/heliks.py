"""Heliks anten için ince tel moment yöntemi (mom.py üstüne): sonsuz toprak görüntüyle, küçük toprak radyal tellerle.

Uzunluklar dalga boyu cinsinden; çözüm frekansı x·F1 (x = 1 tasarım frekansı, λ = 1 birim).
"""
import numpy as np
from mom import Tel, C0


def egri(n, C, S, m=20, z0=0., yon=1, bas=0.):
    """n sarım: çevre C, adım S (λ). → noktalar."""
    N = int(round(n*m)); t = np.arange(N + 1)/m; R = C/2/np.pi; a = bas + yon*2*np.pi*t; return np.c_[R*np.cos(a), R*np.sin(a), z0 + S*t]


def sonsuz(n, C, S, a=.005, m=20, z0=.02, **k):
    """Sonsuz toprak üstünde heliks (çevreden besleme, z0 boyunda dik başlangıç): görüntüsüyle birlikte tek tel. → (Tel, besleme düğümü)."""
    P = egri(n, C, S, m, z0=z0, **k); q = max(1, int(round(z0/(C/m)))); P = np.r_[np.c_[np.repeat(P[:1, :2], q, 0), z0*np.arange(q)/q], P] if z0 else P; Q = P*[1, 1, -1]; T = Tel([(np.r_[Q[::-1], P[1:]], [1]*(2*len(P) - 2), a)]); return T, T.dugum(P[0])


def kucuk(n, C, S, Rg, a=.003, m=12, q=8, z0=None):
    """Küçük daire toprak (q radyal tel + çember) üstünde ortadan beslenen heliks. → (Tel, besleme düğümü)."""
    z0 = z0 or C/m; R = C/2/np.pi; P = egri(n, C, S, m, z0=z0); nr = max(1, int(round(R/z0))); Y = [([(0, 0, 0), (0, 0, z0), (R, 0, z0)], [1, nr], a), (P, [1]*(len(P) - 1), a)]; f = np.arange(q + 1)*2*np.pi/q; r = np.c_[Rg*np.cos(f), Rg*np.sin(f), 0*f]; r[-1] = r[0]; ng = max(2, int(round(Rg/z0)))
    Y += [([(0, 0, 0), r[i]], ng, .0015) for i in range(q)] + [([r[i], r[i + 1]], max(1, int(round(np.linalg.norm(r[1] - r[0])/z0))), .0015) for i in range(q)]; T = Tel(Y); return T, T.dugum((0, 0, z0))


def eksen(T, I, x):
    """Eksen (+z) yönünde (sağ/sol dairesel bileşenlerden) eksen oranı (dB) ve baskın bileşen kesri."""
    e, p = T.uzak(x*C0, I, np.array([1e-6]), np.array([0.])); r, l = abs(e + 1j*p)[0], abs(e - 1j*p)[0]; return 20*np.log10((r + l)/max(abs(r - l), 1e-9)), max(r, l)**2/(r*r + l*l)


def ozet(n, C, S, x=1., a=.005, m=20):
    """→ Z (toprağa karşı), eksendeki yönlülük (toplam, sayı), eksen oranı dB, HPBW (iki düzlem ort., derece)."""
    T, g = sonsuz(n, C, S, a, m); I = T.coz(x*C0, g); Z = 1/I[g]/2; th = np.linspace(0, np.pi/2, 181); D = np.mean([T.yon(x*C0, I, th, f)[0] for f in (0., np.pi/2)], 0)*2; ar, k = eksen(T, I, x); h = th[np.argmax(D < D[0]/2)] if (D < D[0]/2).any() else np.pi/2; return Z, D[0], ar, np.degrees(2*h), D


if __name__ == '__main__':
    import time
    S = np.tan(np.radians(13))
    for m in (12, 20, 30): t = time.time(); r = ozet(6, 1., S, m=m); print('m', m, r[0].round(1), 10*np.log10(r[1]), r[2], r[3], round(time.time() - t, 2))
    for n in (4, 6, 8, 10, 15, 20):
        r = ozet(n, 1., S, m=14); k = 12*n*S; print('n', n, 'Z', r[0].round(0), 'D dB', round(10*np.log10(r[1]), 2), 'Kraus', round(10*np.log10(k), 2), 'oran', round(r[1]/k, 2), 'AR', round(r[2], 2), 'HPBW', round(r[3], 1), 'Kraus', round(52/np.sqrt(n*S), 1))
