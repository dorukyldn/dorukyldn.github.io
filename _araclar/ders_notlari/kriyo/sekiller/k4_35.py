"""K4-35 şekilleri: gövde direnci ve çarpma iyonlaşmasıyla kıvrım (kink) benzetimi."""
from k4_34 import *


def kink(vd, vg, Rb, vt=.8, K=1.2e-4, A=1.6, B=16., cc=.35, vj=1.0, Uj=.012):
    """Savak akımı (A), gövde gerilimi (V), gövde akımı (A): çarpma akımı Rb'de ve kaynak ekleminde akar."""
    out_ = []
    for v in np.atleast_1d(vd):
        lo, hi = 0., vj + .15
        def f(vb):
            ov = max(vg - vt + cc*vb, 1e-9); ds = min(v, ov); I = K*(ov*ds - ds*ds/2)*(1 + .01*max(v - ov, 0)); x = v - ov; Ib = A*I*np.exp(-B/x) if x > .05 else 0.; return Ib - vb/Rb - 1e-9*np.exp((vb - vj)/Uj)*(Rb > 0), I, Ib
        for _ in range(60):
            m = (lo + hi)/2
            if f(m)[0] > 0: lo = m
            else: hi = m
        out_.append((f(m)[1], m, f(m)[2]))
    return np.array(out_).T


if __name__ == '__main__':
    v = np.linspace(0, 8, 400); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2))
    for vg in (2, 3, 4):
        for R, c, l in ((1e3, ACC, '300 K, $R_B$ = 1 kΩ'), (1e8, COB, '4.2 K, $R_B$ = 100 MΩ')): I, vb, Ib = kink(v, vg, R); ax[0].plot(v, I*1e3, color=c, lw=2.2, label=dec(l) if 0 else (l if LANG == 'en' else l.replace('4.2', '4,2')) if vg == 2 else None); ax[1].plot(v, vb, color=c, lw=2.2 if vg == 3 else 0); print(vg, R, 'I(3),I(5),I(8) mA', np.interp([3, 5, 8], v, I)*1e3, 'vb', np.interp([3, 5, 8], v, vb), 'Ib', np.interp([5, 8], v, Ib))
    ax[0].set_ylabel(T('savak akımı (mA)', 'drain current (mA)')); ax[0].legend(frameon=False, loc='upper left'); ax[0].set_ylim(0, 1.35); ax[1].set_ylabel(T('gövde gerilimi (V), $V_{GS}=3$ V', 'body voltage (V), $V_{GS}=3$ V'))
    for a in ax: a.set_xlabel('$V_{DS}$ (V)'); fmt(a)
    out(fig, 'k4-35-kivrim')
    fig, a = canvas(9, 4.2, 100, 47); a.add_patch(plt.Rectangle((8, 4), 84, 24, fc=COB, alpha=.07, lw=0)); [a.add_patch(plt.Rectangle((x, 18), 20, 10, fc=c, alpha=.35, lw=0)) for x, c in ((8, COB), (72, COB))]; a.add_patch(plt.Rectangle((28, 28), 44, 2.5, fc=MOR, alpha=.25, lw=0)); a.add_patch(plt.Rectangle((28, 30.5), 44, 5, fc=GR, alpha=.45, lw=0)); txt(a, 18, 23, T('kaynak', 'source')); txt(a, 82, 23, T('savak', 'drain')); txt(a, 50, 33, T('kapı', 'gate')); a.annotate('', (67, 26.5), (30, 26.5), arrowprops=dict(arrowstyle='-|>', color=COB, lw=2)); txt(a, 46, 24, T('elektronlar', 'electrons'), COB); a.plot([69], [25.5], marker='*', ms=16, color=ACC); a.annotate('', (53, 9), (67, 23), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=2)); txt(a, 71, 13, T('delikler', 'holes'), ACC); a.annotate('', (29, 17), (49, 10), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.5, ls='--')); a.plot([50, 50], [8, 4], color=BK, lw=1.5); a.add_patch(plt.Rectangle((47.5, -1), 5, 5, fc='none', ec=BK, lw=1.5)); txt(a, 57, 1.5, '$R_B$'); txt(a, 27, 9, '$V_B$ ↑', ACC, 12); a.set_ylim(-3, 40); out(fig, 'k4-35-kesit')
