"""K3-16 şekilleri: Fermi geçişinin genişliği, iyonlaşma oranı."""
from k3_15 import *


def iyon(N, T, Ed=.045, g=4, tip='p'):
    """İyonlaşmış katkı oranı (tek yük türü, Boltzmann)."""
    n1 = nler(T)[1 if tip == 'p' else 0]/g*np.exp(-Ed/(k*T/q)); return 2/(1 + np.sqrt(1 + 4*N/n1)) if n1 > 1e-280 else 0.


def t90(N, **a):
    lo, hi = 20., 800.
    for _ in range(60): m = (lo + hi)/2; lo, hi = (m, hi) if iyon(N, m, **a) < .9 else (lo, m)
    return lo


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); e = np.linspace(-150, 150, 3001); a = ax[0]
    for t, c in ((300, ACC), (77, MOR), (4.2, COB)): a.plot(e, fd(e/1e3, t), color=c, lw=2.2, label=dec(t) + ' K')
    a.axhline(.5, color=GR, lw=.8, ls=':'); a.set_xlabel('$E-E_F$ (meV)'); a.set_ylabel('$f(E)$'); a.legend(frameon=False); fmt(a); a = ax[1]; t = np.geomspace(.01, 300, 200); w = 2*np.log(9)*k*t/q; a.loglog(t, w*1e3, color=ACC, lw=2.3)
    for f0, l in ((5e9, '5 GHz'), (2e10, '20 GHz')): a.axhline(h*f0/q*1e3, color=COB, lw=1.2, ls='--'); a.text(20, h*f0/q*1e3*1.15, 'hf, ' + l, color=COB, fontsize=10)
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('%90–%10 geçiş genişliği (meV)', '90%–10% width (meV)')); fmt(a); out(fig, 'k3-16-fermi')
    fig, a = plt.subplots(figsize=(8.4, 4)); t = np.linspace(15, 400, 500)
    for N, c, l in ((1e14, GR, '10^{14}'), (1e16, ACC, '10^{16}'), (1e17, COB, '10^{17}'), (1e18, MOR, '10^{18}')): a.plot(t, [100*iyon(N, x) for x in t], color=c, lw=2.2, label=f'$N_A={l}$'); print('T90', N, t90(N), '300K', iyon(N, 300), '77', iyon(N, 77), '30', iyon(N, 30))
    a.axhline(90, color=GR, lw=.9, ls=':'); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('iyonlaşan katkı (%)', 'ionised dopants (%)')); a.legend(frameon=False, title='cm$^{-3}$'); fmt(a); out(fig, 'k3-16-iyon')
    for x in (300, 100, 77, 4.2, .02): print(x, 'genişlik meV', 2*np.log(9)*k*x/q*1e3, 'GHz', 2*np.log(9)*k*x/h/1e9)
    for x in (300, 200, 100): print(x, 'log ni Si', ln_ni(x)/np.log(10))
