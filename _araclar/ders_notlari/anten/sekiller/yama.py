"""Dikdörtgen mikroşerit yama için boşluk/iletim hattı modeli (ders kitabı formülleri; uzunluklar metre, frekans Hz).

Q ve verim: ince taban malzemesinde ışıma, yüzey dalgası, dielektrik ve iletken kayıplarının kapalı biçimli toplamı.
"""
import numpy as np
C0 = 299792458.; ETA = 376.73; SIG = 5.8e7


def ee(er, W, h): return (er + 1)/2 + (er - 1)/2/np.sqrt(1 + 10*h/W)


def ee_ham(er, W, h): return (er + 1)/2 + (er - 1)/2/np.sqrt(1 + 12*h/W)


def dL(er, W, h): e = ee_ham(er, W, h); u = W/h; return .412*h*(e + .3)*(u + .264)/(e - .258)/(u + .8)


def dLb(er, W, h): return .9*h if er == 1 else h/np.sqrt(ee(er, W, h))


def f0(er, W, L, h, m=1): return m*C0/2/(L + 2*dL(er, W, h))/np.sqrt(ee_ham(er, W, h))


def boy(er, W, h, f, d=dLb): return C0/2/f/np.sqrt(ee(er, W, h)) - 2*d(er, W, h)


def Q(er, W, L, h, f, td=0., sig=SIG):
    """→ (Q, ışıma verimi, kenar direnci, VSWR<2 bağıl band). Yüzey dalgası dahildir."""
    k = 2*np.pi*f/C0; H = h*f/C0; Rs = np.sqrt(np.pi*f*4e-7*np.pi/sig); c1 = 1 - 1/er + .4/er**2; a2, a4, c2 = -.16605, .00761, -.0914153
    p = 1 + a2/10*(k*W)**2 + (a2**2 + 2*a4)*3/560*(k*W)**4 + c2/5*(k*L)**2 + a2*c2/70*(k*W*k*L)**2; eh = 1/(1 + .75*np.pi*k*h/c1*(1 - 1/er)**3)
    qr = 16/3*p*c1/er*H*W/L; ql = td + Rs/np.pi/ETA/H; q = qr/eh + ql; return 1/q, qr/q, 4/np.pi*ETA*L/W*H/q, q/np.sqrt(2)


def alan(L, W, f, th, ph):
    """İki yarık modeli, sonsuz toprak: (|Eθ|, |Eφ|); φ = 0 E düzlemidir."""
    k = 2*np.pi*f/C0; s = np.sin(th); A = np.cos(k*L/2*s*np.cos(ph))*np.sinc(k*W/2/np.pi*s*np.sin(ph)); return abs(A*np.cos(ph)), abs(A*np.cos(th)*np.sin(ph))


def D(L, W, f): t = (np.arange(180) + .5)*np.pi/360; p = (np.arange(180) + .5)*np.pi/90; T, P = np.meshgrid(t, p); a, b = alan(L, W, f, T, P); return 4*np.pi/((a*a + b*b)*np.sin(T)).sum()/(np.pi/360*np.pi/90)
