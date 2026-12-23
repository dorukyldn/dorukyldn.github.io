"""K3-17 şekilleri: üç bölge, Fermi düzeyinin sıcaklıkla yolu, iletkenlik ve telafi."""
from k3_16 import *


def arora(N, T, tip='n'):
    """Arora hareketlilik modeli, cm2/Vs (200 K altında yalnız nitel)."""
    t = T/300; a, b, c, d = (88, 7.4e8, 2.33, 1.26e17) if tip == 'n' else (54.3, 1.36e8, 2.23, 2.35e17); return a*t**-.57 + b*T**-c/(1 + N/(d*t**2.4)*.88*t**-.146)


def telafi(ND, NA, T, Ed=.045):
    """Telafili n tipi: n (cm-3), n(n+NA)/(ND-NA-n)=n1."""
    n1 = nler(T)[0]/2*np.exp(-Ed/(k*T/q)); b = n1 + NA; c = n1*(ND - NA); return 2*c/(b + np.sqrt(b*b + 4*c))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; t = 1/np.linspace(1/700, 1/22, 500); N = 5e14; y = np.array([donma(N, x) for x in t]); a.semilogy(1000/t, y, color=ACC, lw=2.4, label='$n$'); a.semilogy(1000/t, [np.exp(ln_ni(x)) for x in t], color=BK, lw=1.2, ls=':', label='$n_i$'); a.set_ylim(1e10, 1e17); a.set_xlabel('1000/T (1/K)'); a.set_ylabel(T('elektron (cm$^{-3}$)', 'electrons (cm$^{-3}$)')); a.legend(frameon=False, loc='lower left')
    for x, l in ((2.6, T('katkısız', 'intrinsic')), (11.5, T('katkılı', 'extrinsic')), (33, T('donma', 'freeze-out'))): a.text(x, 3e15 if x > 3 else 3e16, l, fontsize=10.5, ha='center' if x > 3 else 'left')
    fmt(a); a = ax[1]; t = np.linspace(10, 600, 600)
    for N, c, l in ((1e14, GR, '10^{14}'), (1e16, ACC, '10^{16}'), (1e18, COB, '10^{18}')): a.plot(t, [-(k*x/q)*np.log(nler(x)[0]/donma(N, x)) for x in t], color=c, lw=2.2, label=f'$N_D={l}$')
    a.axhline(0, color=BK, lw=1.2); a.axhline(-.045, color=MOR, lw=1.2, ls='--'); a.text(440, -.035, '$E_D$', color=MOR); a.text(20, .012, '$E_C$'); a.plot(t, [-aralik(x)/2 + .5*(k*x/q)*np.log(nler(x)[1]/nler(x)[0]) for x in t], color=GR, lw=1.1, ls=':'); a.text(20, -.55, '$E_{Fi}$', color=GR); a.set_ylim(-.62, .06); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel('$E_F-E_C$ (eV)'); a.legend(frameon=False, fontsize=9.5, loc='lower left', bbox_to_anchor=(0, .14)); fmt(a); out(fig, 'k3-17-bolge')
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; t = np.linspace(20, 500, 500)
    for N, c, l in ((1e15, GR, '10^{15}'), (1e16, ACC, '10^{16}'), (1e17, COB, '10^{17}')): s = np.array([q*donma(N, x)*arora(N, x) for x in t]); a.semilogy(t, s, color=c, lw=2.2, label=f'$N_D={l}$'); print(N, 'tepe', t[s.argmax()], s.max(), '300', q*donma(N, 300)*arora(N, 300))
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel('$\\sigma$ (S/cm)'); a.set_ylim(1e-3, 1e2); a.legend(frameon=False, fontsize=10); fmt(a); a = ax[1]; t = 1/np.linspace(1/100, 1/12, 400)
    for NA, c, l in ((0, ACC, '$N_A=0$'), (1e15, COB, '$N_A=10^{15}$')): a.semilogy(1000/t, [telafi(1e16 + NA, NA, x) for x in t], color=c, lw=2.2, label=l); print('NA', NA, [(x, telafi(1e16 + NA, NA, x)) for x in (77, 40, 20, 15)])
    a.set_xlabel('1000/T (1/K)'); a.set_ylabel('$n$ (cm$^{-3}$)'); a.legend(frameon=False); fmt(a); out(fig, 'k3-17-iletken')
    for x in (300, 200, 100, 50, 20): print(x, 'EC-EF 1e16', (k*x/q)*np.log(nler(x)[0]/donma(1e16, x)))
    lo, hi = 1.1e17, 9e17
    for _ in range(50): m = (lo + hi)/2; lo, hi = (m, hi) if q*(m - 1e17)*arora(m + 1e17, 300) < 16 else (lo, m)
    print('ND', lo, 'mu', arora(lo + 1e17, 300), 'kitap', q*400*2.5e17)
