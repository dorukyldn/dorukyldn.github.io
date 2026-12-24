"""T4-25 şekilleri: pHEMT kuyusu ve bandı, kritik kalınlık."""
from t4_24 import *


def hkrit(x, k=4., b=.4, nu=.31):
    """InGaAs/GaAs için kritik kalınlık (nm); k = 8 açık katman, 4 iki yanı kapalı."""
    f = .0717*x; A = b*(1 - nu/4)/(k*np.pi*f*(1 + nu)*.5); h = 20.
    for _ in range(300): h = max(A*(np.log(max(h, b)/b) + 1), b)
    return h


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; x = np.linspace(.05, .5, 100)
    for k, c, l in ((4, COB, T('üstü kapalı kanal', 'capped channel')), (8, GR, T('açık katman', 'open layer'))): a.plot(100*x, [hkrit(z, k) for z in x], color=c, lw=2.4, label=l); print(k, [(z, round(hkrit(z, k), 1)) for z in (.1, .15, .2, .25, .3, .53)])
    a.plot([20], [12], 'o', color=ACC); a.text(21, 13.4, T('tipik pHEMT', 'typical pHEMT'), color=ACC); a.set_ylim(0, 45); a.set_xlabel(T('indiyum (%)', 'indium (%)')); a.set_ylabel(T('kritik kalınlık (nm)', 'critical thickness (nm)')); a.legend(frameon=False)
    a = ax[1]; e = 12.9*8.854e-14/1.602e-19; n1, n2 = 2.3e12, 1.2e12; w = 12.; y0 = -.09; F1 = n1/e*1e-7; F2 = n2/e*1e-7; z = np.linspace(0, w, 60); q = (n1 + n2)/e*1e-7/w; Vw = y0 + F1*z - q*z**2/2; X = np.r_[0, 22, 25, 25, 25 + z, 25 + w, 25 + w + 3, 25 + w + 45]; b = y0 + .35; c0 = b - F1*3; Y = np.r_[.8, c0, b, y0, Vw, Vw[-1] + .35, Vw[-1] + .35 - F2*3, .55]; a.plot(X, Y, color=COB, lw=2.3); a.axhline(0, color=ACC, lw=1.3, ls=':'); a.text(82, .03, '$E_F$', color=ACC, ha='right')
    for u, l, k in ((11, 'AlGaAs', GR), (31, 'InGaAs', COB), (62, 'AlGaAs', GR)): a.text(u, -.24, l, ha='center', color=k, fontsize=10.5)
    for u, v in ((22, c0), (40, Vw[-1] + .35 - F2*3)): a.annotate(T('delta', 'delta'), (u, v), (u + 6, v + .42), color=ACC, arrowprops=dict(arrowstyle='-', color=ACC, lw=.8), fontsize=10.5)
    a.set_ylim(-.32, .95); a.set_xlabel(T('derinlik (nm)', 'depth (nm)')); a.set_ylabel(T('iletim bandı (eV)', 'conduction band (eV)')); fmt(*ax); out(fig, 't4-25-kuyu'); print('ust sinir', nust(dEc=.18)/1e12, nust(dEc=.35, m=.06)/1e12); print('Rsh', [1/(1.602e-19*n*m) for n, m in ((1.3e12, 8000), (3.5e12, 5000))], 'I', [1.602e-19*n*v*.1 for n, v in ((1.3e12, 1.3e7), (3.5e12, 1.5e7))])
