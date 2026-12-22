"""A6-41 şekilleri: sarım sayısına göre yönlülük (moment yöntemi ve ders formülü); çevreye göre eksen oranı ve giriş direnci."""
from ortak import *
from heliks import *
s = np.tan(np.radians(13))

if __name__ == '__main__':
    ns = np.array([3, 4, 6, 8, 10, 14, 20, 30]); D = []
    for n in ns:
        d = [ozet(n, 1., s, x=x, m=12) for x in (.95, 1.05)]; r = ozet(n, 1., s, m=12); D.append(r[1]); k = 12*n*s; print(n, 'D', round(10*np.log10(r[1]), 2), 'Kraus', round(10*np.log10(k), 2), 'oran', round(r[1]/k, 2), 'komşu C', [round(q[1]/(12*n*s*x**3), 2) for q, x in zip(d, (.95, 1.05))], 'HPBW', round(r[3], 1), round(52/np.sqrt(n*s), 1), 'D·HP²', round(r[1]*r[3]**2))
    D = np.array(D); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); a = ax[0]; a.plot(ns, 10*np.log10(12*ns*s), color=GR, lw=2, ls='--', label='12 C² n S / λ³'); a.plot(ns, 10*np.log10(.6*12*ns*s), color=BK, lw=1.8, label=T('formülün 0,6 katı', '0.6 times the formula')); a.plot(ns, 10*np.log10(D), 'o-', color=COB, lw=2.3, ms=6, label=T('moment yöntemi', 'method of moments')); a.set_xlabel(T('sarım sayısı', 'number of turns')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.legend(frameon=False, fontsize=10); a.set_ylim(6, 20)
    x = np.arange(.6, 1.41, .025); R = [ozet(6, 1., s, x=q, m=14) for q in x]; b = ax[1]; ar = np.array([r[2] for r in R]); print('AR<3:', x[ar < 3]); print('R', [(round(q, 2), r[0].round(0), round(10*np.log10(r[1]), 1), round(r[2], 1)) for q, r in zip(x[::2], R[::2])]); b.plot(x, ar, color=COB, lw=2.3); b.axhline(3, color=GR, lw=1, ls='--'); b.set_ylim(0, 15); b.set_xlabel('C / λ'); b.set_ylabel(T('eksende eksen oranı (dB)', 'on-axis axial ratio (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a6-41-yonluluk')
