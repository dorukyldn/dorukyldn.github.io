"""T9-58 şekilleri: ped parazitli transistörde açık-kısa ayıklaması; dağıtık hatta yöntemin sınırı."""
from t9_57 import *
IC = dict(gm=.05, Cgs=1e-13, Cgd=2e-14, gds=2.5e-3, Cds=3e-14)
inv = np.linalg.inv


def yic(w, gm, Cgs, Cgd, gds, Cds):
    return np.array([[1j*w*(Cgs + Cgd), -1j*w*Cgd], [gm - 1j*w*Cgd, gds + 1j*w*(Cds + Cgd)]])


def y2t(y):
    """Y -> ABCD"""
    return -np.array([[y[1, 1], 1], [y[0, 0]*y[1, 1] - y[0, 1]*y[1, 0], y[0, 0]]])/y[1, 0]


def t2y(t):
    A, B, C, D = t.ravel(); return np.array([[D, B*C - A*D], [-1, A]])/B


def agac(w, C1, C2, C3, L, Ls, R=0.):
    """(paralel Y, seri Z): açık ve kısa yapı"""
    Yp = 1j*w*np.array([[C1 + C3, -C3], [-C3, C2 + C3]]); Zs = 1j*w*np.array([[L + Ls, Ls], [Ls, L + Ls]]) + R*np.array([[1.5, .5], [.5, 1.5]]); return Yp, Zs


def hat(w, l, z=50., e=6.95, C=15e-15):
    """ped sığası + hat"""
    b = w*l*np.sqrt(e)/3e8; return np.array([[1, 0], [1j*w*C, 1]]) @ np.array([[np.cos(b), 1j*z*np.sin(b)], [1j*np.sin(b)/z, np.cos(b)]])


def tersle(t): return np.array([[t[1, 1], t[0, 1]], [t[1, 0], t[0, 0]]])


def ayikla(Y, Yo, Ys): return inv(inv(Y - Yo) - inv(Ys - Yo))


def oku(Y, w): return dict(gm=Y[1, 0].real, Cgs=(Y[0, 0] + Y[0, 1]).imag/w, Cgd=-Y[0, 1].imag/w)


if __name__ == '__main__':
    f = np.logspace(0, np.log10(200), 200); W = 2*np.pi*f*1e9; h = []
    for w in W:
        Yp, Zs = agac(w, 5e-14, 5e-14, 4e-15, 4e-11, 5e-12, .8); Yi = yic(w, **IC); Y = Yp + inv(Zs + inv(Yi)); Yo = Yp; Ys = Yp + inv(Zs); h.append([abs(q[1, 0]/q[0, 0]) for q in (Y, Y - Yo, ayikla(Y, Yo, Ys))])
    h = 20*np.log10(np.array(h)); fig, a = plt.subplots(figsize=(7.8, 3.9))
    for i, (c, l) in enumerate(((ACC, T('ölçülen', 'measured')), (MOR, T('açık çıkarıldı', 'open removed')), (COB, T('açık ve kısa çıkarıldı', 'open and short removed')))): a.semilogx(f, h[:, i], color=c, lw=2.3, label=l); s = np.interp(5, f, h[:, i]); print(l, 'fT', 5*10**(s/20), 'sifir gecisi', f[np.argmax(h[:, i] < 0)])
    a.axhline(0, color=GR, lw=.9); a.set_ylim(-15, 40); a.legend(frameon=False); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('akım kazancı |h₂₁| (dB)', 'current gain |h₂₁| (dB)')); fmt(a); a.set_xticks([1, 10, 100]); a.set_xticklabels(['1', '10', '100']); out(fig, 't9-58-h21')
    w = 2*np.pi*10e9; Yp, Zs = agac(w, 5e-14, 5e-14, 4e-15, 4e-11, 5e-12, .8); Yi = yic(w, **IC); Y = Yp + inv(Zs + inv(Yi)); print('10G', [{k: float(np.round(v*(1e15 if 'C' in k else 1e3), 2)) for k, v in oku(q, w).items()} for q in (Y, Y - Yp, ayikla(Y, Yp, Yp + inv(Zs)))])
    f = np.linspace(1, 110, 200); r = []
    for w in 2*np.pi*f*1e9:
        TL = hat(w, 200e-6); TR = tersle(TL); Yi = yic(w, **IC); Y = t2y(TL @ y2t(Yi) @ TR); Yo = np.diag([TL[1, 0]/TL[0, 0]]*2); zin = TL[0, 1]/TL[1, 1]; Ys = np.diag([1/zin]*2); a1 = oku(ayikla(Y, Yo, Ys), w); a2 = oku(t2y(inv(TL) @ y2t(Y) @ inv(TR)), w); r.append([a1['gm']/.05, a1['Cgs']/1e-13, a2['gm']/.05, a2['Cgs']/1e-13])
    r = 100*np.array(r); fig, a = plt.subplots(figsize=(7.8, 3.8)); a.plot(f, r[:, 0], color=ACC, lw=2.3, label=T('açık–kısa (gₘ ve Cɢs aynı)', 'open–short (gₘ and Cɢs alike)')); a.plot(f, r[:, 2], color=BK, lw=1.8, ls='--', label=T('art arda bağlama', 'cascade')); a.set_ylim(0, 160); a.legend(frameon=False, loc='lower left'); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('bulunan / gerçek (%)', 'found / true (%)')); fmt(a); out(fig, 't9-58-dagitik'); print([(F, np.round([np.interp(F, f, r[:, i]) for i in range(4)], 1)) for F in (5, 10, 28, 40, 60, 100)])
