"""P2-15 şekilleri: çekmenin spektrumla anlatımı; döngüdeki ek faz gecikmesinin çekme gerilimine etkisi."""
from ortak import *


def meanVe(d, th, h=.004, T_=400.):
    """phi' = d - sin(phi(t - tau)); tau = th/d (vuru frekansında th radyan gecikme). K=1. Ortalama sin(phi)."""
    n = int(T_/h); m = np.maximum((th/d/h).round().astype(int), 0); P = np.zeros((n + 1, len(th))); I = np.arange(len(th)); S = 0.
    for i in range(n):
        j = i - m; P[i + 1] = P[i] + h*(d - np.sin(np.where(j >= 0, P[np.maximum(j, 0), I], 0)))
    k = n//4; return np.array([np.mean(d - (P[-1, q] - P[k, q])/((n + 1 - k)*h)) for q in I])


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.3)); D = 1.; F = 4.
    def st(a, x, y, t, c=COB): a.annotate('', (x, y), (x, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4)); a.text(x, y + .04, t, ha='center', fontsize=11.5, color=c)
    st(ax[0], D, .8, r'$\Delta\omega$'); st(ax[1], F, 1., r'$\omega_{free}$', GR); st(ax[1], F - D, .4, r'$\omega_{free}-\Delta\omega$'); st(ax[1], F + D, .4, r'$\omega_{in}$', ACC); st(ax[2], 0, .55, 'DC', ACC); st(ax[2], D, .8, r'$\Delta\omega$'); st(ax[2], 2*D, .45, r'$2\Delta\omega$')
    for a, t, l in zip(ax, (T('1) $V_e$: ilk tur', '1) $V_e$: first pass'), T('2) VCO çıkışı', '2) VCO output'), T('3) $V_e$: ikinci tur', '3) $V_e$: second pass')), ((-.5, 3), (2.2, 5.8), (-.5, 3))): a.set_title(t, fontsize=11.5); a.set_xlim(*l); a.set_ylim(0, 1.25); a.set_yticks([]); a.set_xticks([]); a.set_xlabel(r'$\omega$'); fmt(a); a.spines['left'].set_visible(False)
    out(fig, 'p2-15-spektrum')
    d = 5.; th = np.radians(np.arange(0, 361, 15)); V = .5*meanVe(d, th); x = np.linspace(0, 360, 300); fig, a = plt.subplots(figsize=(7.8, 3.8)); a.plot(x, 250/d*np.cos(np.radians(x)), color=COB, lw=2.2, label=T('yan bant hesabı', 'sideband formula')); a.plot(np.degrees(th), V*1e3, 'o', color=ACC, ms=6, label=T('benzetim', 'simulation')); a.axhline(0, color=GR, lw=.8)
    a.set_xticks(range(0, 361, 90)); a.set_xlabel(T('vuru frekansında ek gecikme (°)', 'extra lag at the beat frequency (°)')); a.set_ylabel(T('çekme gerilimi (mV)', 'pull-in voltage (mV)')); a.legend(frameon=False, loc='upper center'); fmt(a); out(fig, 'p2-15-gecikme')
    for k in (0, 3, 6, 9, 12): print(np.degrees(th[k]), V[k]*1e3, 50*np.cos(th[k]))
    x = np.array([1.2, 1.5, 2, 3, 5]); print(np.c_[x, .5*(x - np.sqrt(x*x - 1)), .25/x, 1/(2*x)])
