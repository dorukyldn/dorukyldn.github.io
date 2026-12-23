from k7_64 import *
TK = np.array([2, 4, 10, 20, 50, 77, 100, 200, 300, 400.]); KO = np.array([.07, .1, .12, .17, .36, .5, .65, 1.1, 1.38, 1.5])   # SiO2, W/mK, temsilî


def kanal(T0, P, t=25e-9, A=.3e-12):   # 1 um genişlik için yayılmalı etkin alan
    x = np.linspace(T0, 480, 20000); q = np.r_[0, np.cumsum(np.interp((x[1:] + x[:-1])/2, TK, KO)*np.diff(x))]*A/t; return np.interp(P, q, x)


if __name__ == '__main__':
    f = np.geomspace(1e4, 1e11, 500); R = np.array([4, 2.5, 1.5, .8])*1e4; tau = np.array([3e-7, 3e-8, 4e-9, 5e-10]); z = sum(r/(1 + 2j*np.pi*f*x) for r, x in zip(R, tau)); fig, a = plt.subplots(figsize=(8, 4.1)); Vd, g = .8, 6e-5
    for dIdT, I, c, l in ((1.2e-7, 6e-5, ACC, T('kesişmenin altında', 'below the crossing')), (0, 1.1e-4, BK, T('kesişmede', 'at the crossing')), (-1.2e-7, 1.7e-4, COB, T('kesişmenin üstünde', 'above the crossing'))): y = (g + dIdT*z*I)/(1 - dIdT*z*Vd); a.semilogx(f, y.real*1e6, color=c, lw=2.4, label=l); print(l, y.real[0]*1e6, y.real[-1]*1e6)
    fmt(a); a.set_xticks([1e4, 1e6, 1e8, 1e10]); a.set_xticklabels(['10 kHz', '1 MHz', '100 MHz', '10 GHz']); a.set_xlabel(T('frekans', 'frequency')); a.set_ylabel(T('çıkış iletkenliği (µS)', 'output conductance (µS)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-65-gds')
    P = np.linspace(0, 500e-6, 200); fig, a = plt.subplots(figsize=(8, 4.1))
    for T0, c in ((300, ACC), (77, MOR), (4.2, COB)): y = kanal(T0, P); a.plot(P*1e6, y - T0, color=c, lw=2.4, label=(str(T0).replace('.', ',') if T(1, 0) else str(T0)) + T(" K'lik taban", ' K base')); print(T0, [(p, round(float(kanal(T0, p*1e-6)), 1)) for p in (10, 50, 100, 500)])
    fmt(a); a.set_ylim(0, None); a.set_xlabel(T('güç (µW/µm)', 'power (µW/µm)')); a.set_ylabel(T('kanal ısınması (K)', 'channel heating (K)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-65-isinma')
