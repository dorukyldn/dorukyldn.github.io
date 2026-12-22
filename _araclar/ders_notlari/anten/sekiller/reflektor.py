"""Reflektör hesapları: düzlem ve köşe reflektör (sonsuz: görüntü; sonlu: tel ızgara + moment yöntemi), parabol verimleri. Uzunluklar λ cinsindendir."""
import numpy as np
from mom import Tel, C0
F0 = C0                                # λ = 1 m


def dusey(h):
    """Sonsuz iletken üstünde düşey kısa dipol: yönlülük, serbest uzaydakine göre ışıma direnci."""
    x = 4*np.pi*np.maximum(h, 1e-3); q = 1/3 - np.cos(x)/x**2 + np.sin(x)/x**3; return 2/q, 3/2*q*1.
def yatay(h):
    """Yatay kısa dipol: yönlülük (en büyük yönde) ve ışıma direnci oranı."""
    x = 4*np.pi*np.maximum(np.atleast_1d(h), 2e-3); R = 2/3 - np.sin(x)/x - np.cos(x)/x**2 + np.sin(x)/x**3; m = np.where(x >= np.pi, 1, np.sin(x/2)**2); return 4*m/R, R/(2/3)


def kose(alfa, S, ph, th=np.pi/2):
    """Sonsuz köşe reflektörün dizi çarpanı (açı derece, 180/tam sayı); açıortay ph=0."""
    n = int(round(180/alfa)); k = 2*np.pi*S*np.sin(th); return abs(sum((-1)**i*np.exp(1j*k*np.cos(ph - i*np.pi/n)) for i in range(2*n)))


def izgara(alfa, l, H, S, ar=.1, dip=.47, a=2e-3, ns=14):
    """Tel ızgaralı köşe (alfa=180: düzlem, l yarım genişlik) ve düşey dipol. Dipol (S,0,0)'da."""
    n = max(1, int(round(l/ar))); t = np.radians(alfa/2); y = [([(0, 0, -H/2), (0, 0, H/2)], ns, a)] if H else []
    for i in range(1, n + 1):
        for s in (1, -1): x, z = i*l/n*np.cos(t), s*i*l/n*np.sin(t); y.append(([(x, z, -H/2), (x, z, H/2)], ns, a))
    y.append(([(S, 0, -dip/2), (S, 0, dip/2)], 14, a)); q = Tel(y); d = q.dugum((S, 0, 0)); I = q.coz(F0, d); return q, I, 1/I[d]
def kazanc(q, I):
    D, _ = q.yon(F0, I, np.array([np.pi/2]*2), np.array([0, np.pi]), 31, 48); return 10*np.log10(D[0]), 10*np.log10(D[0]/D[1])


# Parabol -----------------------------------------------------------------
_t = np.linspace(0, 1, 2001)
def _i(y, x): return np.sum((y[1:] + y[:-1])*np.diff(x))/2
def t0(fD): return 2*np.arctan(1/4/fD)
def parabol(n, th0, faz=None):
    """cos^n güç örüntülü besleme (ön yarı uzay): taşma, dağılım verimi, kenar seviyesi (dB, yol farkı dahil)."""
    t = _t*th0; g = np.cos(t)**n; s = 1 - np.cos(th0)**(n + 1); P = _i(g*np.sin(t), t); e = 1 if faz is None else np.exp(1j*faz(t)); u = 2/np.tan(th0/2)**2*abs(_i(np.sqrt(g)*np.tan(t/2)*e, t))**2/P
    return s, u, 10*np.log10(np.cos(th0)**n + 1e-99) + 40*np.log10(np.cos(th0/2))
def us(hpbw): return np.log(.5)/np.log(np.cos(np.radians(hpbw)/2))
_a = (np.arange(160) + .5)*np.pi/160
def J0(x): x = np.asarray(x, float); return np.cos(x[..., None]*np.sin(_a)).mean(-1)
def orun(n, th0, D, th, blok=0.):
    """Eksen simetrik ağız örüntüsü (dB); blok: ortadaki kör bölgenin çap oranı."""
    t = np.linspace(0, 1, 401)*th0; r = np.tan(t/2)/np.tan(th0/2); f = np.cos(t)**(n/2)*np.cos(t/2)**2; w = np.where(r >= blok, 1., 0.); k = np.pi*D*np.sin(th); y = f*w*r; E = np.array([_i(y*J0(q*r), r) for q in k]); return 20*np.log10(abs(E)/_i(y, r) + 1e-6)
