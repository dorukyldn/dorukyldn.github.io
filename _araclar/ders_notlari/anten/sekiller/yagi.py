"""Yagi-Uda ve log-periyodik dipol dizisi (moment yöntemi). Dipoller z yönünde, dizi x ekseninde, ışıma +x yönünde."""
import numpy as np
from mom import *
C0 = 299792458.

def dizi(L, x, a, n=14):
    """L boyları, x konumları, a yarıçapları (m): Tel ve orta düğümler."""
    a = np.broadcast_to(a, len(L)); t = Tel([([(q, 0, -l/2), (q, 0, l/2)], n, r) for l, q, r in zip(L, x, a)]); return t, [t.dugum((q, 0, 0)) for q in x]

def yagi(L, x, a, surulen=1, f=C0, n=14):
    """λ cinsinden Yagi (f = c iken λ = 1 m): Zg, D ileri, ön/arka (dB), eleman akımları."""
    t, g = dizi(L, x, a, n); I = t.coz(f, g[surulen]); D, _ = t.yon(f, I, np.pi/2, np.array([0., np.pi]), 25, 24); return 1/I[g[surulen]], D[0], 10*np.log10(D[0]/D[1]), I[g]/I[g[surulen]]

def lpda(L, x, a, f, Z0=100., n=18):
    """Kısa uçtan (son eleman) çapraz hatla beslenen log-periyodik dizi: Zg, D ileri, ön/arka, eleman akımları."""
    t, g = dizi(L, x, a, n); G = np.linalg.inv(t.Z(f)); Y = G[np.ix_(g, g)].copy(); k = 2*np.pi*f/C0
    for i in range(len(L) - 1):
        d = abs(x[i + 1] - x[i]); s = -1j/Z0/np.tan(k*d); m = -1j/Z0/np.sin(k*d)  # çapraz bağlantı: karşılıklı terimin işareti ters
        Y[i, i] += s; Y[i + 1, i + 1] += s; Y[i, i + 1] += m; Y[i + 1, i] += m
    J = np.zeros(len(L), complex); J[-1] = 1; V = np.linalg.solve(Y, J); I = G[:, g]@V; D, _ = t.yon(f, I, np.pi/2, np.array([0., np.pi]), 31, 36); return V[-1], D[0], 10*np.log10(D[0]/D[1]), I[g]

def logper(tau, sig, f1, f2, geri=0, ileri=0, cap=125.):
    """f1–f2 (Hz) için boylar ve konumlar; geri/ileri: bandın dışına eklenen eleman sayısı. Işıma kısa uca (+x) doğrudur."""
    L = [C0/f1/2/tau**geri]; n = int(np.ceil(np.log(f1/f2)/np.log(tau))) + geri + ileri
    for _ in range(n): L.append(L[-1]*tau)
    L = np.array(L); x = np.r_[0, np.cumsum(2*sig*L[:-1])]; return L, x, L/cap/2
