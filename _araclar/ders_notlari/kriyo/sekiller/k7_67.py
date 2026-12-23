from k7_66 import *
EC = -.12


def e0p(L, Eb, m=.19): return hb/(2*np.pi)*np.sqrt(8*(Eb - EC)*q0/(m*m0*(L*1e-9)**2))/q0   # parabolik engel, Kemble geçirgenliği


def tayf(L, Eb, t, Vd=.1, E=np.linspace(EC, 1.2, 12001)): x = np.clip((Eb - E)/e0p(L, Eb), -700, 700); D = 1/(1 + np.exp(x)); s = arz(E, t) - arz(E + Vd, t); return E, D*s, s*(E > Eb)


def akim(L, Eb, t): E, j, _ = tayf(L, Eb, t); return np.sum(j)*(E[1] - E[0])


def ssf(L, Eb, t): d = .004; return 2e3*d/np.log10(akim(L, Eb - d, t)/akim(L, Eb + d, t))


LE = {'4 × 10²⁰': 0., '10²⁰': 2.5, '3 × 10¹⁹': 6.}

if __name__ == '__main__':
    t = np.linspace(5, 300, 70); fig, a = plt.subplots(figsize=(8, 4.1))
    for L, c in ((4, ACC), (6, MOR), (9, COB)): y = np.array([akim(L, .3, x) for x in t]); a.semilogy(t, y/y[-1], color=c, lw=2.4, label=f'{L} nm'); print(L, 'Tc', e0p(L, .3)*q0/kb, 'oran 5K', y[0]/y[-1], 'SS', [(x, round(float(ssf(L, .3, x)), 1)) for x in (300, 150, 75, 5)])
    fmt(a); a.set_ylim(3e-4, 2); a.set_yticks([1e-3, 1e-2, .1, 1]); a.set_yticklabels(['10⁻³', '10⁻²', '10⁻¹', '1']); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T("akım, 300 K'e oran", 'current, relative to 300 K')); a.legend(frameon=False, fontsize=10.5, loc='lower right'); out(fig, 'k7-67-kritik')
    fig, a = plt.subplots(figsize=(8, 4.1))
    for (n, d), c in zip(LE.items(), (ACC, MOR, COB)): y = np.array([akim(4 + d, .3, x) for x in t]); a.semilogy(t, y/akim(4, .3, 300), color=c, lw=2.4, label=n + ' cm⁻³'); print(n, 4 + d, 'Tc', e0p(4 + d, .3)*q0/kb, y[0]/y[-1])
    fmt(a); a.set_ylim(1e-7, 3); a.set_yticks([1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁶', '10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('akım (oransal)', 'current (relative)')); a.legend(frameon=False, fontsize=10.5, loc='lower right'); out(fig, 'k7-67-katki')
