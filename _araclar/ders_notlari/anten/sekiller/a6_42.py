"""A6-42 şekli: heliks dizilerinde aralık (eleman alanı moment yöntemiyle, bağlaşım yok); beslenmeyen üst parçanın katkısı."""
from ortak import *
from heliks import *
s = np.tan(np.radians(13))


def alan(n, nt=76, nf=72, m=12):
    T_, g = sonsuz(n, 1., s, .005, m); I = T_.coz(C0, g); x, w = np.polynomial.legendre.leggauss(nt); u, w = (x + 1)/2, w/2; f = np.arange(nf)*2*np.pi/nf; U, F = np.meshgrid(u, f, indexing='ij'); e, p = T_.uzak(C0, I, np.arccos(U), F); P = abs(e)**2 + abs(p)**2; e0, p0 = T_.uzak(C0, I, np.array([1e-6]), np.array([0.])); return U, F, w, P, (abs(e0)**2 + abs(p0)**2)[0]


def dizi(E, N, d):
    U, F, w, P, P0 = E; k = 2*np.pi; st = np.sqrt(1 - U*U); q = (np.arange(N) - (N - 1)/2)*d; af = abs(np.exp(1j*k*(st*np.cos(F))[..., None]*q).sum(-1)*np.exp(1j*k*(st*np.sin(F))[..., None]*q).sum(-1))**2; return 4*np.pi*P0*N**4/((P*af).sum(1)@w*2*np.pi/F.shape[1])


if __name__ == '__main__':
    r = np.arange(.3, 3.01, .05); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7), gridspec_kw=dict(width_ratios=[1.25, 1])); a = ax[0]; tek = {}
    for n, N, c in ((20, 2, COB), (9, 3, BK), (5, 4, ACC)):
        E = alan(n, nt=60 if n < 20 else 76); D0 = dizi(E, 1, 0.); d = r[r < 2.3 if n < 20 else r > .5]; D = 10*np.log10([dizi(E, N, q) for q in d]); rk = np.sqrt(12*n*s/4/np.pi); rm = np.sqrt(D0/4/np.pi); f = lambda q: 10*np.log10(dizi(E, N, q)); print(n, N, 'tek', 10*np.log10(D0), 'aralık ders', rk, f(rk), 'bizim', rm, f(rm), 'en iyi', d[D.argmax()], D.max(), 'ideal toplam', 10*np.log10(D0*N*N)); a.plot(d, D, color=c, lw=2.3, label=f'{N}×{N}, ' + T(f'{n} sarım', f'{n} turns')); a.plot([rm], [f(rm)], 'o', color=c, ms=7)
    a.set_xlabel(T('merkezler arası uzaklık (λ)', 'centre-to-centre distance (λ)')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.legend(frameon=False, fontsize=10, loc='lower right')
    b = ax[1]; r80 = ozet(80, 1., s, m=10); print('80 sarım', 10*np.log10(r80[1]), r80[2])
    g = []
    for bos in (0, 1, 2, 3):  # 5 beslenen + 5 serbest sarım, aradan bos/12 sarım kesik
        P = egri(10, 1., s, 12, z0=.02); A, B = P[:61], P[60 + bos:]; M = np.array([1, 1, -1]); q = np.r_[P[:1]*[1, 1, 0], A]; parca = [(np.r_[(q*M)[::-1], q[1:]], [1]*(2*len(q) - 2), .005)] + ([(B, [1]*(len(B) - 1), .005), (B*M, [1]*(len(B) - 1), .005)] if bos else []); parca = parca if bos else [(np.r_[(np.r_[P[:1]*[1, 1, 0], P]*M)[::-1], P], [1]*(2*len(P)), .005)]; T_ = Tel(parca); I = T_.coz(C0, T_.dugum(P[0]*[1, 1, 0])); D = 2*T_.yon(C0, I, np.array([0.]), 0.)[0][0]; ar = eksen(T_, I, 1.)[0]; print('kesik', bos, 10*np.log10(D), 'AR', ar); g.append(10*np.log10(D))
    d5 = 10*np.log10(ozet(5, 1., s, m=12)[1]); print('5 sarım', d5); v = [d5, g[1], g[0]]; b.bar([0, 1, 2], v, color=[GR, ACC, COB], width=.6); b.set_xticks([0, 1, 2], T(['5 sarım', '5 + 5\nkopuk', '10 sarım\nbütün'], ['5 turns', '5 + 5\nbroken', '10 turns\nintact']), fontsize=10); b.set_ylim(6, 13); b.set_ylabel(T('eksende yönlülük (dB)', 'on-axis directivity (dB)'))
    for i, q in enumerate(v): txt(b, i, q + .3, dec(round(q, 1), 1), fs=11)
    fmt(a); [b.spines[k].set_visible(False) for k in ('top', 'right')]; fig.subplots_adjust(wspace=.25); out(fig, 'a6-42-dizi')
