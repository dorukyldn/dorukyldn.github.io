"""T6-35 şekilleri: eşik geriliminin kapı boyuyla düşmesi, halo; kapı yalıtkanından tünelleme."""
from t5_34 import *


def lamb(eot, xd=20.):
    """Doğal boy (nm)."""
    return np.sqrt(11.7/3.9*eot*xd)


def dvt(L, eot, VD=.05, xd=20., Vb=.15):
    """Kısa kanalda eşik düşmesi (V)."""
    l = lamb(eot, xd); return (2*Vb + VD)*(np.exp(-L/2/l) + 2*np.exp(-L/l))


def tunel2(t, phi, m):
    """Dikdörtgen engelden geçiş (ln)."""
    return -2*np.sqrt(2*m*9.109e-31*phi*1.602e-19)/1.0546e-34*t*1e-9


if __name__ == '__main__':
    L = np.logspace(np.log10(20), 3, 200); fig, a = plt.subplots(figsize=(7.8, 4)); e = 1.2; h = .10*np.minimum(1, 45/L)
    a.semilogx(L, .35 - dvt(L, e), color=GR, lw=2.2, label=T('düz katkı, $V_{DS}$ = 0,05 V', 'uniform doping, $V_{DS}$ = 0.05 V')); a.semilogx(L, .35 + h - dvt(L, e), color=COB, lw=2.4, label=T('halo, 0,05 V', 'halo, 0.05 V')); a.semilogx(L, .35 + h - dvt(L, e, 1.), color=ACC, lw=2.4, label=T('halo, 1 V', 'halo, 1 V')); a.legend(frameon=False, loc='lower right', fontsize=10.5); a.set_ylim(0, .5); a.set_xlabel(T('kapı boyu (nm)', 'gate length (nm)')); a.set_ylabel(T('eşik gerilimi (V)', 'threshold voltage (V)')); fmt(a); a.set_xticks([20, 50, 100, 300, 1000]); a.set_xticklabels(['20', '50', '100', '300', '1000']); a.minorticks_off(); out(fig, 't6-35-esik')
    for eot in (4., 2., 1.2): l = lamb(eot); print('eot', eot, 'lam', l, '6lam', 6*l, 'DIBL mV/V', [(q, round(1e3*(dvt(q, eot, 1.05) - dvt(q, eot, .05)))) for q in (90, 65, 45, 32)])
    fig, a = plt.subplots(figsize=(7.4, 3.8)); t = np.linspace(.6, 4, 100); a.plot(t, tunel2(t, 3.1, .4)/np.log(10), color=ACC, lw=2.4, label='SiO₂'); a.plot(t, tunel2(t*24/3.9, 1.5, .17)/np.log(10), color=COB, lw=2.4, label=T('HfO₂ (aynı sığa)', 'HfO₂ (same capacitance)')); a.legend(frameon=False); a.set_ylim(-50, 0); a.set_xlabel(T('eşdeğer oksit kalınlığı (nm)', 'equivalent oxide thickness (nm)')); a.set_ylabel(T('geçiş olasılığı, log₁₀', 'transmission, log₁₀')); fmt(a); out(fig, 't6-35-tunel'); print('10 kat icin nm', np.log(10)/-tunel2(1, 3.1, .4), [(q, tunel2(q, 3.1, .4)/2.303, q*24/3.9, tunel2(q*24/3.9, 1.5, .17)/2.303) for q in (1.2, 2.)])
    print('fakirlesme genislik', [(N, np.sqrt(2*11.7*8.854e-14*1.0/(1.602e-19*N))*1e7) for N in (1e17, 1e18, 3e18)])
