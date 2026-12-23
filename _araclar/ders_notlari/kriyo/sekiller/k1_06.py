"""K1-06 şekilleri: k uzayında sayım, durum yoğunluğu, Fermi–Dirac fonksiyonu, 3B ve 2B durum yoğunluğu."""
from k1_05 import *
h_ = 2*np.pi*hb; MN = 1.08; MP = .56


def g3(E, m): return 4*np.pi*(2*m*m0)**1.5/h_**3*np.sqrt(np.clip(E, 0, None)*q)*q/1e6   # 1/(cm3 eV)


def fd(E, T): return 1/(1 + np.exp(np.clip(E/(k*T/q), -400, 400)))                        # E: E-EF, eV


def nler(T): return 2*(2*np.pi*MN*m0*k*T/h_**2)**1.5/1e6, 2*(2*np.pi*MP*m0*k*T/h_**2)**1.5/1e6


def aralik(T): return 1.17 - 4.73e-4*T*T/(T + 636)


if __name__ == '__main__':
    # 1) k uzayında sayım
    fig, a = plt.subplots(figsize=(4.9, 4.9)); R = 7.5; nx, ny = np.meshgrid(np.arange(1, 10), np.arange(1, 10)); r = np.hypot(nx, ny); a.plot(nx[r <= R], ny[r <= R], 'o', color=COB, ms=6); a.plot(nx[r > R], ny[r > R], 'o', mfc='none', mec=GR, ms=6)
    t = np.linspace(0, np.pi/2, 100)
    for s, c in ((R, ACC), (R + 1, ACC)): a.plot(s*np.cos(t), s*np.sin(t), color=c, lw=1.6, ls='-' if s == R else '--')
    a.set_xlim(0, 9.6); a.set_ylim(0, 9.6); a.set_aspect('equal'); a.set_xlabel('$n_x$'); a.set_ylabel('$n_y$'); fmt(a); out(fig, 'k1-06-sayim')
    # 2) durum yoğunluğu
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.2)); a = ax[0]; e = np.linspace(0, .4, 300); a.plot(g3(e, MN)/1e21, 1.12 + e, color=ACC, lw=2.3); a.plot(g3(e, MP)/1e21, -e, color=COB, lw=2.3); a.axhspan(0, 1.12, color=GR, alpha=.12, lw=0); a.text(1.6, .56, T('yasak aralık: durum yok', 'gap: no states'), ha='center', va='center', fontsize=10.5); a.set_xlim(0, 5); a.text(4.1, 1.24, '$g_C(E)$', color=ACC); a.text(2.6, -.33, '$g_V(E)$', color=COB); a.set_xlabel(T('durum yoğunluğu ($10^{21}$ cm$^{-3}$eV$^{-1}$)', 'density of states ($10^{21}$ cm$^{-3}$eV$^{-1}$)')); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); fmt(a)
    a = ax[1]; e = np.linspace(-.2, .2, 2001)
    for Tt, c in ((300, ACC), (77, MOR), (4.2, COB)): a.plot(e*1e3, fd(e, Tt), color=c, lw=2.1, label=dec(Tt) + ' K')
    a.axvline(0, color=GR, lw=.8, ls=':'); a.set_xlabel(r'$E-E_F$ (meV)'); a.set_ylabel('$f(E)$'); a.legend(frameon=False); fmt(a); out(fig, 'k1-06-yogunluk')
    # 3) 3B / 2B
    fig, a = plt.subplots(figsize=(8, 3.9)); e = np.linspace(0, .16, 2000); g2 = 2*.19*m0/(np.pi*hb**2)*q/1e4; El = np.array([0, .028, .049, .066, .081, .095, .108, .12, .132, .143, .153]) + .012
    s = sum(np.where(e >= x, g2, 0) for x in El[:7]); a.plot(e*1e3, s/1e14, color=ACC, lw=2.2, label=T('ince kanal (2B): basamaklar', 'thin channel (2D): steps')); y = np.sqrt(e/.12)*7*g2/1e14; a.plot(e*1e3, y, color=GR, lw=1.6, ls='--', label=T('hacim (3B): karekök (ölçeksiz)', 'bulk (3D): square root (not to scale)')); a.set_xlim(0, 125); a.set_ylim(0, 12); a.set_xlabel(T('enerji (meV)', 'energy (meV)')); a.set_ylabel(T('2B durum yoğunluğu\n($10^{14}$ cm$^{-2}$eV$^{-1}$)', '2D density of states\n($10^{14}$ cm$^{-2}$eV$^{-1}$)')); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 'k1-06-iki')
    print('g2', g2); I = lambda Tt, m=MN: 4*np.pi*(2*m*m0)**1.5/h_**3*2/3*(k*Tt)**1.5/1e6
    print('N kT', [(Tt, I(Tt)) for Tt in (300, 77, 4.2)]); from math import comb; print([comb(10, i) for i in range(11)]); print('f', [(Tt, fd(.01, Tt)) for Tt in (300, 77, 4.2)], 'gen 10-90 meV', [2*np.log(9)*k*Tt/q*1e3 for Tt in (300, 77, 4.2, .02)])
