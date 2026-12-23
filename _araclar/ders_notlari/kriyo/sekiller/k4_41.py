"""K4-41 şekilleri: 2B elektron gazı ile kapı-kanal kapasitesi ve eşdeğer devreler."""
from k4_40 import *


def cgc(T, cox=17e-3, cb=1.2e-3, E0=.45, m=.19*2, tail=0.):
    """EF (eV) boyunca VG ve C_gc (F/m²); A2D = g m/(pi hbar²)."""
    U = np.sqrt((k*T/q)**2 + tail**2); A = m*9.109e-31/(np.pi*(1.0546e-34)**2)*q; ef = np.linspace(-14*U - .02, .16, 6000); n = A*U*np.logaddexp(0, ef/U); ci = q*A/(1 + np.exp(np.clip(-ef/U, -500, 500))); psi = ef + E0; return psi + q*n/cox + cb*psi/cox, cox*ci/(cox + cb + ci), n


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); g = np.linspace(.2, 1.1, 901); Y = {}
    for x, c in ((300, ACC), (150, MOR), (50, COB), (4.2, GR)):
        v, y, n = cgc(x, tail=.003); Y[x] = np.interp(g, v, y, left=0); ax[0].plot(g, Y[x]*1e3, color=c, lw=2.3, label=dec(x) + ' K'); ax[1].semilogy(g, np.maximum(np.interp(g, v, n, left=1e3)/1e4, 1e2), color=c, lw=2.3); print(x, 'Cgc .4 .5 .7 1.0', np.interp([.4, .5, .7, 1.], g, Y[x])*1e3, 'n(.4) n(1)', np.interp([.4, 1.], v, n)/1e4)
    d = Y[300] - Y[50]; i = np.where(np.diff(np.sign(d)) != 0)[0]; print('kesişme', g[i], Y[300][i]*1e3)
    ax[0].axhline(17, color=BK, lw=.9, ls=':'); ax[0].text(.22, 15.7, '$C_{ox}$', fontsize=11); ax[0].set_ylabel(T('$C_{GC}$ (mF/m²)', '$C_{GC}$ (mF/m²)')); ax[1].set_ylim(1e6, 1e14); ax[1].set_ylabel(T('elektron yoğunluğu (cm⁻²)', 'electron density (cm⁻²)')); ax[0].legend(frameon=False, loc='lower right')
    for a in ax: a.set_xlabel('$V_G$ (V)'); fmt(a)
    ax[1].set_yticks([1e6, 1e8, 1e10, 1e12, 1e14]); ax[1].set_yticklabels(['$10^{%d}$' % e for e in (6, 8, 10, 12, 14)]); fig.tight_layout(); out(fig, 'k4-41-cgc'); print('A2D*q²', q*.38*9.109e-31/(np.pi*(1.0546e-34)**2)*q*1e3, 'mF/m²', 'A2D cm-2 eV-1', .38*9.109e-31/(np.pi*(1.0546e-34)**2)*q/1e4)
    fig, a = canvas(9.4, 3.5, 106, 39)
    def cap(x, y, l, c=BK): a.plot([x - 5, x + 5], [y + .9]*2, color=c, lw=2); a.plot([x - 5, x + 5], [y - .9]*2, color=c, lw=2); txt(a, x + 10, y, l, c, 11)
    for x, nm, s in ((14, T('birikim', 'accumulation'), 0), (48, T('tükenim', 'depletion'), 1), (82, T('evirtim, yavaş sinyal', 'inversion, slow signal'), 2)):
        txt(a, x, 37, nm, fs=11.5); a.plot([x, x], [34, 27.9], color=BK, lw=1.5); cap(x, 27, '$C_{ox}$')
        if s == 0: a.plot([x, x], [26.1, 5], color=BK, lw=1.5)
        else: a.plot([x, x], [26.1, 14.9], color=BK, lw=1.5); cap(x, 14, '$C_d$', GR if s == 2 else BK); a.plot([x, x], [13.1, 5], color=BK, lw=1.5)
        if s == 2: a.plot([x, x - 14, x - 14], [20, 20, 14.9], color=COB, lw=1.5); a.plot([x - 19, x - 9], [14.9]*2, color=COB, lw=2); a.plot([x - 19, x - 9], [13.1]*2, color=COB, lw=2); a.plot([x - 14, x - 14, x], [13.1, 8, 8], color=COB, lw=1.5); txt(a, x - 23, 17.6, '$C_{inv}$', COB, 11)
        a.plot([x - 4, x + 4], [5, 5], color=BK, lw=2)
    out(fig, 'k4-41-esdeger')
