"""T8-53 şekilleri: 100+j100 Ω için iki L devresi, abak yolu ve bant; saplama boyu."""
from t8_52 import *

if __name__ == '__main__':
    z = 2 + 2j; y = 1/z; b1, b2 = -np.sqrt(3)/4, np.sqrt(3)/4; fig, a = plt.subplots(figsize=(5.6, 5.6)); abak(a, True)
    for b, c, n in ((b1, ACC, 'A'), (b2, COB, 'B')):
        p = G(1/(y.real + 1j*np.linspace(y.imag, b, 100))); a.plot(p.real, p.imag, color=c, lw=2.6); zz = 1/(y.real + 1j*b); q = G(1 + 1j*np.linspace(zz.imag, 0, 100)); a.plot(q.real, q.imag, color=c, lw=2.6, ls='--'); a.plot(p[-1].real, p[-1].imag, 'o', color=c, ms=8); print(n, 'db', b - y.imag, 'X paralel', -50/(b - y.imag), 'seri', -zz.imag*50)
    for q, t in ((G(z), 'Y'), (0, 'O')): a.plot(np.real(q), np.imag(q), 'o', color=BK, ms=8); txt(a, np.real(q) + .09, np.imag(q) + .06, t.replace('Y', T('yük', 'load')).replace('O', '50 Ω'), BK, 12)
    out(fig, 't8-53-abak')
    w0 = 2*np.pi*5e9; La, Ca = 50/(.4330127 - .25)/w0, 1/(86.60254*w0); Cb, Lb = (.4330127 + .25)/50/w0, 86.60254/w0; print('La nH', La*1e9, 'Ca pF', Ca*1e12, 'Cb', Cb*1e12, 'Lb', Lb*1e9)
    f = np.linspace(2.5, 8, 300); w = 2*np.pi*f*1e9; ZL = 100 + 1j*100*w/w0; ZA = 1/(1/ZL + 1/(1j*w*La)) + 1/(1j*w*Ca); ZB = 1/(1/ZL + 1j*w*Cb) + 1j*w*Lb; th = np.arctan(.683013)*w/w0; ZS = 1/(1/ZL + 1j*np.tan(th)/50) + 1j*w*Lb; fig, a = plt.subplots(figsize=(7.8, 3.8))
    for Z, c, l in ((ZA, ACC, T('A: paralel L, seri C', 'A: shunt L, series C')), (ZB, COB, T('B: paralel C, seri L', 'B: shunt C, series L')), (ZS, MOR, T('B, C yerine açık saplama', 'B with an open stub for C'))): g = 20*np.log10(np.abs((Z - 50)/(Z + 50)) + 1e-4); a.plot(f, g, color=c, lw=2.3, ls='--' if c == MOR else '-', label=l); k = f[g < -10]; print(l, k[0], k[-1])
    a.axhline(-10, color=GR, ls=':'); a.set_ylim(-40, 0); a.legend(frameon=False, fontsize=9, loc='lower right'); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('yansıma (dB)', 'reflection (dB)')); a.yaxis.set_major_formatter(lambda q, p: dec(round(q))); out(fig, 't8-53-bant')
    l = np.arctan(2.5)/2/np.pi; print('saplama -j20', l, [(F, l*lam(F*1e9)) for F in (1, 10, 40)], 'saplama B', np.arctan(.683)/2/np.pi*lam(5e9))
