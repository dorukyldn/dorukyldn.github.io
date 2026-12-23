from k7_65 import *
hb = 1.054571817e-34; m0 = 9.1093837e-31


def wkb(L, phi, m=.19): return np.exp(-2*L*1e-9*np.sqrt(2*m*m0*phi*q0)/hb)


def arz(E, t): kt = kb*t/q0; return kt*np.logaddexp(0, -E/kt)


if __name__ == '__main__':
    L = np.linspace(2, 14, 200); fig, a = plt.subplots(figsize=(8, 4.1))
    for p, c in ((.1, ACC), (.2, MOR), (.3, COB)): a.semilogy(L, wkb(L, p), color=c, lw=2.4, label=f'{dec(p)} eV'); print(p, [(l, wkb(l, p)) for l in (4, 6, 9, 14)])
    print('agir kutle .92', wkb(6, .3, .92), 'E1 2nm', (hb*np.pi)**2/(2*.92*m0*(2e-9)**2)/q0, '6nm', (hb*np.pi)**2/(2*.92*m0*(6e-9)**2)/q0)
    fmt(a); a.set_yticks([1e-18, 1e-12, 1e-6, 1]); a.set_yticklabels(['10⁻¹⁸', '10⁻¹²', '10⁻⁶', '1']); a.set_xlabel(T('engel boyu (nm)', 'barrier length (nm)')); a.set_ylabel(T('tünelleme olasılığı', 'tunnelling probability')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-66-tunel')
    t = np.linspace(4, 300, 300); fig, a = plt.subplots(figsize=(8, 4.1))
    for E, c, l in ((-.15, COB, T('Fermi düzeyinin 150 meV altı', '150 meV below the Fermi level')), (0, MOR, T('Fermi düzeyinde', 'at the Fermi level')), (.15, ACC, T('Fermi düzeyinin 150 meV üstü', '150 meV above the Fermi level'))): y = np.array([arz(E, x) for x in t])/arz(E, 300); a.semilogy(t, np.maximum(y, 1e-30), color=c, lw=2.4, label=l); print(E, [(x, arz(E, x)/arz(E, 300)) for x in (4.2, 77, 150)])
    fmt(a); a.set_ylim(1e-7, 3); a.set_yticks([1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁶', '10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T("elektron arzı, 300 K'e oran", 'electron supply, relative to 300 K')); a.legend(frameon=False, fontsize=10, loc='lower right'); out(fig, 'k7-66-arz')
