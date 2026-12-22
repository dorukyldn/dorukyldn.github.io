"""A2-08 şekilleri: sonsuz küçük dipolün alan terimleri, kısa dipolün empedansı (formül ve moment yöntemi)."""
from ortak import *
from mom import Tel, dipol, C0
F0 = 3e8; l = C0/F0


def Z(L, a=1e-4, n=40): t = dipol(L*l, a*l, n); return t.Zg(F0, t.dugum((0, 0, 0)))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 4)); r = np.logspace(-2, 1, 300); x = 2*np.pi*r
    for y, c, n in ((1/x**3, ACC, r'$1/r^3$'), (1/x**2, BK, r'$1/r^2$'), (1/x, COB, r'$1/r$')): ax[0].loglog(r, y, color=c, lw=2.1, label=n)
    ax[0].axvline(1/2/np.pi, color=GR, ls='--', lw=1.2); ax[0].text(.175, 3e3, r'$r=\lambda/2\pi$', fontsize=10, color=GR); ax[0].set_xlabel(T('uzaklık r / λ', 'distance r / λ')); ax[0].set_ylabel(T(r'$E_\theta$ terimleri (göreli)', r'terms of $E_\theta$ (relative)')); ax[0].legend(frameon=False, fontsize=10.5, loc='lower left'); ax[0].set_ylim(1e-5, 1e4)
    L = np.linspace(.02, .5, 25); z = np.array([Z(q) for q in L]); ax[1].semilogy(L, z.real, color=COB, lw=2.3, label=T('R, sayısal', 'R, numerical')); ax[1].semilogy(L, 20*np.pi**2*L**2, color=COB, lw=1.4, ls='--', label=r'$20\pi^2(L/\lambda)^2$'); q = z.imag < 0; ax[1].semilogy(L[q], -z.imag[q], color=ACC, lw=2.3, label=T('−X, sayısal', '−X, numerical'))
    ax[1].set_ylim(.05, 2e4); ax[1].set_xlabel(T('boy L / λ', 'length L / λ')); ax[1].set_ylabel('Ω'); ax[1].legend(frameon=False, fontsize=9.5, loc='upper right', bbox_to_anchor=(1, .93)); fmt(ax[1]); out(fig, 'a2-08-hesap')
    for d in (.5, 1, 2): k = 2*np.pi*d; print('r/lam', d, abs(1 + 1/(1j*k) - 1/k**2))
    z = Z(.1); g = (z - 50)/(z + 50); print('0,1', z, '1-G2', 1 - abs(g)**2, 10*np.log10(1 - abs(g)**2), 'Q', abs(z.imag)/z.real, 'Z .25', Z(.25), 'formül', 20*np.pi**2/16)
    Rs = (np.pi*1e8*4e-7*np.pi/5.8e7)**.5; Rt = Rs*.3/(2*np.pi*3e-4)/3; Rb = abs(z.imag)/200; print('bakır R', Rt, 'verim', z.real/(z.real + Rt), 'bobin', Rb, z.real/(z.real + Rt + Rb), 10*np.log10(z.real/(z.real + Rt + Rb)))
    for W in (.02, .05, .1): t = Tel([([(0, 0, -.05*l), (0, 0, .05*l)], 20, 1e-4*l)] + [([(0, 0, s*.05*l), (W*l*np.cos(p), W*l*np.sin(p), s*.05*l)], 10, 1e-4*l) for s in (1, -1) for p in (0, np.pi/2, np.pi, 3*np.pi/2)]); print('uç yükü', W, t.Zg(F0, t.dugum((0, 0, 0))), 'düzgün 80π²', 80*np.pi**2*.01)
