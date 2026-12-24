"""Q3-31 şekilleri: ışınım basıncı kuvveti, geri çağırıcı kuvvet ve çift kuyulu potansiyel."""
from q3_30 import *
F_, lam, m_, f_ = 15000., 1e-6, 1e-12, 1e6
k_ = m_*(2*np.pi*f_)**2; hw = lam/4/F_  # yarı genişlik (m)


def kuv(x, P, x0): return 2*P*F_/np.pi/c0/(1 + ((x - x0)/hw)**2)


if __name__ == '__main__':
    print('k N/m', k_, 'yarı genişlik pm', hw*1e12, 'tam', 2*hw*1e12, 'MHz/nm', c0/lam/.01*1e-15, 'g0 Hz', c0/lam/.01*xz(m_, f_))
    x = np.linspace(-100, 200, 300001)*1e-12; s = np.gradient(kuv(x, 1e-6, 0), x); print('1 µW: kuvvet pN', kuv(0, 1e-6, 0)*1e12, 'dolaşan mW', F_/np.pi*1e-3, 'eğim N/m', s.max(), 'frekans kayması %', 50*s.max()/k_, 'eşik µW', k_/s.max())
    x0 = 60e-12; fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.2)); a = ax[0]; u = x*1e12
    for P, c in ((30e-6, GR), (100e-6, COB)): y = kuv(x, P, x0); a.plot(u, y*1e9, color=c, lw=2.3, label=f'{P*1e6:.0f} µW'); i = np.where(np.diff(np.sign(y - k_*x)))[0]; print(P, 'dengeler pm', u[i], 'eğim-k', (np.gradient(y, x) - k_)[i])
    a.plot(u, k_*x*1e9, color=ACC, lw=2, label=T('yay', 'spring')); y = kuv(x, 1e-4, x0); i = np.where(np.diff(np.sign(y - k_*x)))[0]
    for j, n in zip(i, 'ABC'): a.plot(u[j], y[j]*1e9, 'o', color=BK, ms=6); a.text(u[j] + (-9 if n != 'C' else 7), y[j]*1e9 + .17, n, fontsize=12, ha='center')
    a.set_xlim(-40, 130); a.set_ylim(-.3, 4.2); a.set_xlabel(T('ayna konumu (pm)', 'mirror position (pm)')); a.set_ylabel(T('kuvvet (nN)', 'force (nN)')); a.legend(frameon=False, loc='upper left'); b = ax[1]; d = x[1] - x[0]
    for P, c in ((0, ACC), (30e-6, GR), (100e-6, COB)): V = k_*x*x/2 - np.cumsum(kuv(x, P, x0))*d; V = V - V[np.abs(x).argmin()]; b.plot(u, V*1e21, color=c, lw=2.3, label=f'{P*1e6:.0f} µW'); print(P, 'en küçükler', u[1:-1][(V[1:-1] < V[2:]) & (V[1:-1] < V[:-2])])
    b.set_xlim(-60, 130); b.set_ylim(-70, 130); b.set_xlabel(T('ayna konumu (pm)', 'mirror position (pm)')); b.set_ylabel(T(r'potansiyel ($10^{-21}$ J)', r'potential ($10^{-21}$ J)')); b.legend(frameon=False, loc='upper center'); fmt(*ax); out(fig, 'q3-31-yay'); print('kT 4K', kB*4*1e21)
