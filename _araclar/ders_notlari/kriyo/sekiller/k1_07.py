"""K1-07 şekilleri: durum çarpı olasılık, katkısız taşıyıcı, donma."""
from k1_06 import *


def ln_ni(T):
    a, b = nler(T); return .5*np.log(a*b) - aralik(T)/(2*k*T/q)


def donma(Nd, T, Ed=.045):
    """n (cm^-3), Boltzmann, g=2; ısıl çiftler de katılır."""
    Nc = nler(T)[0]; n1 = Nc/2*np.exp(-Ed/(k*T/q)); n = 2*Nd/(1 + np.sqrt(1 + 4*Nd/n1)) if n1 > 1e-290 else 0; ni = np.exp(ln_ni(T)); return n/2 + np.sqrt((n/2)**2 + ni**2)


if __name__ == '__main__':
    # 1) g*f çarpımı
    fig, ax = plt.subplots(1, 3, figsize=(10, 4.2), sharey=True); Eg = 1.12; EF = .9; kT = k*300/q; ec = np.linspace(0, .35, 400); ev = np.linspace(0, .35, 400); a = ax[0]
    a.plot(g3(ec, MN)/1e21, Eg + ec, color=ACC, lw=2.2); a.plot(g3(ev, MP)/1e21, -ev, color=COB, lw=2.2); a.set_xlabel(T('durum: $g(E)$', 'states: $g(E)$')); e = np.linspace(-.35, Eg + .35, 900); ax[1].plot(fd(e - EF, 300), e, color=BK, lw=2); ax[1].set_xlabel(T('olasılık: $f(E)$', 'probability: $f(E)$'))
    n = g3(ec, MN)*fd(Eg + ec - EF, 300); p = g3(ev, MP)*(1 - fd(-ev - EF, 300)); ax[2].fill_betweenx(Eg + ec, 0, n/n.max(), color=ACC, alpha=.45, lw=0); ax[2].fill_betweenx(-ev, 0, p/n.max(), color=COB, alpha=.5, lw=0); ax[2].set_xlabel(T('elektron: $g\\cdot f$', 'electrons: $g\\cdot f$')); ax[2].text(.45, -.2, T('delik: çizilemeyecek\nkadar az', 'holes: too few\nto draw'), color=COB, fontsize=10); print('n/p oranı', n.sum()/p.sum())
    for b in ax:
        for yy, l in ((0, '$E_V$'), (Eg, '$E_C$')): b.axhline(yy, color=GR, lw=.8)
        b.axhline(EF, color=GR, lw=.9, ls='--'); b.set_xticks([])
    ax[0].set_yticks([0, EF, Eg]); ax[0].set_yticklabels(['$E_V$', '$E_F$', '$E_C$']); [b.spines[s].set_visible(False) for b in ax for s in ('top', 'right')]; out(fig, 'k1-07-carpim')
    # 2) ni(T)
    fig, a = plt.subplots(figsize=(8.2, 4)); Tt = np.linspace(20, 500, 600); a.plot(Tt, [ln_ni(x)/np.log(10) for x in Tt], color=ACC, lw=2.3); a.axhline(0, color=GR, lw=.9, ls='--'); a.text(330, -11, T('kesikli çizgi: cm³ başına 1 çift', 'dashed: 1 pair per cm³'), fontsize=10.5); a.set_ylim(-60, 20); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(r'$\log_{10} n_i$ (cm$^{-3}$)'); fmt(a); out(fig, 'k1-07-ni')
    # 3) donma
    fig, a = plt.subplots(figsize=(8.4, 4.3)); Tt = np.linspace(14, 700, 1500)
    for Nd, c, l in ((1e14, GR, '10^{14}'), (1e16, ACC, '10^{16}'), (1e17, COB, '10^{17}')): a.semilogy(Tt, [donma(Nd, x) for x in Tt], color=c, lw=2.2, label=f'$N_D = {l}$ cm$^{{-3}}$')
    a.semilogy(Tt, [np.exp(ln_ni(x)) for x in Tt], color=BK, lw=1.2, ls=':', label='$n_i$'); a.set_ylim(1e8, 1e18); a.set_xlim(0, 700); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('elektron (cm$^{-3}$)', 'electrons (cm$^{-3}$)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fmt(a); out(fig, 'k1-07-donma')
    for x in (400, 300, 250, 200, 100, 77, 40, 20, 4.2): print(x, 'NC NV %.3g %.3g' % nler(x), 'log ni', ln_ni(x)/np.log(10), 'iyon 1e16', donma(1e16, x)/1e16, 'iyon 1e17', donma(1e17, x)/1e17)
    lit = lambda T: np.sqrt(2.8e19*1.04e19*(T/300)**3)*np.exp(-1.12/(2*k*T/q)); print('kitap', lit(250), lit(400), lit(300)); print('f(3kT)', fd(3*kT, 300))
    n1 = nler(4.2)[0]/2; print('log10 n 4.2K Nd=1e16', (.5*(np.log(1e16*n1) - .045/(k*4.2/q)))/np.log(10)); print('EC-EF 300 1e16', kT*np.log(nler(300)[0]/1e16))
