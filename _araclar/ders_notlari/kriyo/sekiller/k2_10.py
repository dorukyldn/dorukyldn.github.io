"""K2-10 şekilleri: kanal boyunca gerilim ve yük, ID–VG, Fermi potansiyeli ve tükenim derinliği."""
from k2_09 import *


def phif(NA, T):
    """p tipinde gövdenin Fermi potansiyeli (V); donma dahil (akseptör 45 meV, g=4)."""
    vt = k*T/q; NV = nler(T)[1]; lp1 = np.log(NV/4) - .045/vt; r = 4*np.exp(np.clip(np.log(NA) - lp1, -600, 600)); lp = np.log(2*NA) - np.log1p(np.sqrt(1 + r)) if r < 1e200 else .5*(np.log(NA) + lp1); return vt*(lp - ln_ni(T))


if __name__ == '__main__':
    # 1) kanal boyunca
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); x = np.linspace(0, 1, 800); ov = .6
    for vd, c in ((.1, GR), (.35, COB), (.6, ACC)): i = ov*vd - vd**2/2; V = ov - np.sqrt(np.maximum(ov**2 - 2*i*x, 0)); ax[0].plot(x, V, color=c, lw=2.2, label='$V_{DS}$ = ' + dec(vd) + ' V'); ax[1].plot(x, (ov - V)/ov, color=c, lw=2.2)
    ax[0].set_ylabel(T('kanal gerilimi $V(x)$ (V)', 'channel voltage $V(x)$ (V)')); ax[1].set_ylabel(T('elektron yükü (kaynağa göre)', 'electron charge (relative to source)')); ax[0].legend(frameon=False, fontsize=10); ax[1].set_ylim(0, 1.05)
    for a in ax: a.set_xlabel(T('$x/L$ (0: kaynak, 1: savak)', '$x/L$ (0: source, 1: drain)'))
    fmt(*ax); out(fig, 'k2-10-kanal')
    # 2) ID-VG
    fig, a = plt.subplots(figsize=(7.8, 4)); vg = np.linspace(0, 1.2, 600); vt = k*300/q; n = 1.4
    def ekv(vg, vd, th=.4): f_ = lambda u: np.log1p(np.exp(u/2))**2; vp = (vg - th)/n; return 1e-3*2*n*vt**2*(f_(vp/vt) - f_((vp - vd)/vt))
    for vd, c in ((.05, COB), (1., ACC)): a.plot(vg, ekv(vg, vd)*1e6, color=c, lw=2.2, label='$V_{DS}$ = ' + dec(vd) + ' V')
    y = ekv(vg, .05)*1e6; g = np.gradient(y, vg); j = np.argmax(g); a.plot(vg, np.maximum(y[j] + g[j]*(vg - vg[j]), -5), color=COB, lw=1, ls='--'); print('teğet kesişi', vg[j] - y[j]/g[j]); a.set_ylim(0, 60); a.set_xlabel('$V_{GS}$ (V)'); a.set_ylabel(r'$I_D$ (µA)'); a.legend(frameon=False); fmt(a); out(fig, 'k2-10-idvg')
    # 3) phiF ve xdT
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); Tt = np.linspace(4, 400, 400)
    for NA, c, l in ((1e16, COB, '10^{16}'), (1e18, ACC, '10^{18}')): ax[0].plot(Tt, [phif(NA, t) for t in Tt], color=c, lw=2.2, label=f'$N_A={l}$ cm$^{{-3}}$')
    ax[0].plot(Tt, [aralik(t)/2 for t in Tt], color=GR, lw=1.2, ls='--', label='$E_G/2$'); ax[0].set_xlabel(T('sıcaklık (K)', 'temperature (K)')); ax[0].set_ylabel(r'$\phi_F$ (V)'); ax[0].legend(frameon=False, fontsize=10); ax[0].set_ylim(.2, .65); NN = np.logspace(14.5, 19, 100); xd = lambda N, T_: np.sqrt(4*eS*phif(N, T_)/(q*N*1e6))*1e9
    for T_, c in ((300, ACC), (4.2, COB)): ax[1].loglog(NN, [xd(N, T_) for N in NN], color=c, lw=2.2, label=dec(T_) + ' K')
    ax[1].set_xlabel(T('gövde katkısı $N_A$ (cm$^{-3}$)', 'body doping $N_A$ (cm$^{-3}$)')); ax[1].set_ylabel(T('en büyük tükenim derinliği (nm)', 'maximum depletion depth (nm)')); ax[1].legend(frameon=False); fmt(ax[0]); out(fig, 'k2-10-fermi')
    for NA in (1e16, 1e17, 1e18): print(NA, [(t, round(float(phif(NA, t)), 3), round(float(xd(NA, t)), 1)) for t in (300, 77, 4.2)])
    print('kitap phi', .025852*np.log(1e16/1.5e10), np.sqrt(4*eS*.3473/(q*1e22))*1e6); mu, L, o = .03, 1e-6, .3
    for L in (1e-6, 1e-7): print('L', L, 'tau ps', 4/3*L*L/(mu*o)*1e12, 'fT GHz', 1.5*mu*o/(2*np.pi*L*L)/1e9, 'ort. alan V/cm', o/L/100)
