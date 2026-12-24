"""T6-40 şekilleri: RESURF alan profili ve doz sınırı; savak sığasının gerilimle değişimi."""
from t6_39 import *
ES = 11.7*8.854e-14; Q = 1.602e-19; EC = 3e5


def v1d(N):
    return ES*EC**2/2/Q/N


def vdik(N, x, NA):
    """Kalınlığı x (cm) olan n katmanını dikeyde bitiren gerilim."""
    return Q*N*x*x/2/ES*(1 + N/NA)


if __name__ == '__main__':
    N = ES*EC**2/2/Q/65; w = 2*65/EC*1e4; print('klasik N', N, 'w um', w, 'doz 1um', N*1e-4, 'resurf L', 65/EC*1e4)
    fig, a = plt.subplots(figsize=(7.8, 3.7)); a.fill_between([0, w], [30, 0], color=COB, alpha=.3, lw=0); a.plot([0, w], [30, 0], color=COB, lw=2.3, label=T('klasik: üçgen', 'classic: triangle')); a.fill_between([0, w/2], [30, 30], color=ACC, alpha=.25, lw=0); a.plot([0, w/2, w/2], [30, 30, 0], color=ACC, lw=2.3, label=T('RESURF: düz', 'RESURF: flat')); a.legend(frameon=False); a.set_ylim(0, 34); a.set_xlim(0, 5); a.set_xlabel(T('sürüklenme bölgesi (µm)', 'drift region (µm)')); a.set_ylabel(T('yanal alan (V/µm)', 'lateral field (V/µm)')); fmt(a); out(fig, 't6-40-alan')
    fig, a = plt.subplots(figsize=(7.8, 3.9)); d = np.logspace(11.3, 12.7, 200); a.loglog(d/1e12, v1d(d/1e-4), color=COB, lw=2.3, label=T('yanal çığ', 'lateral avalanche'))
    for NA, c in ((1e15, MOR), (1e16, ACC)):
        a.loglog(d/1e12, vdik(d/1e-4, 1e-4, NA), color=c, lw=2.3, label=T('dikey fakirleşme, p ', 'vertical depletion, p ') + ('10¹⁵' if NA == 1e15 else '10¹⁶')); x = brentq(lambda q: vdik(q/1e-4, 1e-4, NA) - v1d(q/1e-4), 1e11, 5e12); a.plot(x/1e12, v1d(x/1e-4), 'o', color=BK, ms=7); print(NA, 'doz siniri', x, v1d(x/1e-4))
    print('ust sinir', ES*EC/Q)
    a.set_xticks([.2, .5, 1, 2, 5]); a.set_xticklabels([dec(v) for v in (.2, .5, 1, 2, 5)]); a.set_yticks([1, 10, 100]); a.set_yticklabels(['1', '10', '100']); a.minorticks_off(); a.set_ylim(1, 1000); a.legend(frameon=False, loc='lower right'); a.set_xlabel(T('doz (10¹² cm⁻²)', 'dose (10¹² cm⁻²)')); a.set_ylabel(T('gerilim (V)', 'voltage (V)')); out(fig, 't6-40-doz')
    r = lambda L, D: L*1e-4/(Q*1200*D)*10; print('R ohm.mm klasik', r(w, N*1e-4), 'resurf', r(w/2, 1.3e12)); C = lambda V: (1 + V/.7)**-.5
    V = np.linspace(2, 54, 1000); t = np.linspace(0, 2*np.pi, 2000); v = 28 + 26*np.sin(t); print('Cds orani 2V/28V/54V', [round(C(q)/C(28), 2) for q in (2, 28, 54)], 'ort', C(v).mean()/C(28))
