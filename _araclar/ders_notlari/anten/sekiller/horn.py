"""Horn hesapları: karesel faz hatalı ağızda yönlülük ve örüntü (dikdörtgen ve daire), piramit horn. Uzunluklar λ cinsindendir."""
import numpy as np
u = np.linspace(-1, 1, 4001)
def _i(y, x): return np.sum((y[..., 1:] + y[..., :-1])*np.diff(x)/2, -1)
def verim(s, dag='E'):
    """Tek düzlemde faz verimi; s = kenardaki yol farkı (λ). dag 'E' düzgün, 'H' kosinüs."""
    f = np.ones_like(u) if dag == 'E' else np.cos(np.pi*u/2); return abs(_i(f*np.exp(-2j*np.pi*s*u*u), u))**2/_i(f, u)**2
ET = 8/np.pi**2                       # TE10 genlik verimi
def desen(w, s, th, f=None):
    """w genişlikli ağzın tek düzlem örüntüsü (eksende faz hatasız değere göre), f(u) dağılımı."""
    f = np.ones_like(u) if f is None else f; q = np.exp(1j*np.pi*w*np.sin(th)[:, None]*u); return abs(_i(f*np.exp(-2j*np.pi*s*u*u)*q, u))/abs(_i(f, u))
def piramit(A, B, a, b, L, lam=1.):
    """Boyundan ağza L; kenar yol farkları ve yönlülük."""
    RE, RH = L*B/(B - b), L*A/(A - a); s, t = B*B/8/RE/lam, A*A/8/RH/lam; e = ET*verim(s)*verim(t, 'H'); return s, t, e, 4*np.pi*A*B/lam**2*e
_t = (np.arange(400) + .5)*np.pi/400
def J(n, x): x = np.asarray(x, float); return np.cos(n*_t - x[..., None]*np.sin(_t)).mean(-1)
r = np.linspace(0, 1, 1201)
def konik(d, L, kip='TE11'):
    """Daire ağız, çap d, eğik boy L (λ): yönlülük."""
    s = d*d/8/L; ph = np.exp(-2j*np.pi*s*r*r); p = 1.8412; c = J(0, p*r); x = J(2, p*r); g = _i(c*r*ph, r)*2*np.pi; P = 2*np.pi*_i((c*c + x*x)*r, r); return 4*np.pi*(d/2)**2*abs(g)**2/P, s
_n = 121; _x = np.linspace(-1, 1, _n); X, Y = np.meshgrid(_x, _x); R = np.hypot(X, Y); F = np.arctan2(Y, X); ic = R <= 1
def agiz(kip, tm=0.):
    """Daire ağızda Ex, Ey (Ey ana): TE11 + tm·TM11 ya da oluklu HE11."""
    if kip == 'HE11': return 0*X, np.where(ic, J(0, 2.4048*R), 0)
    p = 1.8412*R; j0, j2 = J(0, p), J(2, p); ey = j0 - j2*np.cos(2*F)*-1; ex = j2*np.sin(2*F)*-1*-1
    # TE11: Hz ~ J1 cosφ -> E = z×grad Hz ; y kutuplu: Ey = J0 - J2 cos2φ, Ex = J2 sin2φ (x-eksenine göre)
    ey = j0 - j2*np.cos(2*F); ex = j2*np.sin(2*F); q = 3.8317*R; k0, k2 = J(0, q), J(2, q)
    # TM11: Ez ~ J1 sinφ -> E = grad : Ey = J0 + J2 cos2φ, Ex = -J2 sin2φ
    return np.where(ic, ex + tm*(-k2*np.sin(2*F)), 0), np.where(ic, ey + tm*(k0 + k2*np.cos(2*F)), 0)
def daire(E, d, s, th):
    """E ve H düzlemi örüntüleri (dB, eksene göre) ve ağız yönlülüğü."""
    ph = np.exp(-2j*np.pi*s*R*R); o = []
    for v in (Y, X): o.append(np.array([abs((E[1]*ph*np.exp(1j*np.pi*d*np.sin(t)*v)).sum()) for t in th]))
    P = (abs(E[0])**2 + abs(E[1])**2).sum(); dA = (_x[1]*1. - _x[0])**2*(d/2)**2; D = 4*np.pi*dA*abs((E[1]*ph).sum())**2/P; return [20*np.log10(q/o[0][0] + 1e-6) for q in o], D
