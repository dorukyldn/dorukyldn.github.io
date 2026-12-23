from k7_60 import *


def ft_akim(I, tt, mu, gs, C=.69e-15, n=1.15): u = kb*tt/q0; isp = 2*n*5.3e-4*mu*55*u**2; ic = I/isp; g = I/(n*u)*2/(1 + np.sqrt(1 + 4*ic)); g = 1/(1/g + 1/gs); return g/(2*np.pi*C), g


if __name__ == '__main__':
    f = np.geomspace(1e9, 1e12, 200); fig, a = plt.subplots(figsize=(8, 4.1))
    for ft, c, l in ((367, ACC, '300 K'), (494, COB, T('5,5 K', '5.5 K'))): y = 20*np.log10(ft*1e9/f); m = f <= 35e9; a.semilogx(f[m], y[m], color=c, lw=3, label=l); a.semilogx(f[~m], y[~m], color=c, lw=1.5, ls='--'); a.plot(ft*1e9, 0, 'o', color=c, ms=7)
    a.axhline(0, color=BK, lw=.9); a.axvspan(1e9, 35e9, color=GR, alpha=.13, lw=0); a.text(5.5e9, 3, T('ölçülen bölge', 'measured region'), ha='center', fontsize=10.5); fmt(a); a.set_xticks([1e9, 1e10, 1e11, 1e12]); a.set_xticklabels(['1 GHz', '10 GHz', '100 GHz', '1 THz']); a.set_ylim(-8, 56); a.set_xlabel(T('frekans', 'frequency')); a.set_ylabel('$|h_{21}|$ (dB)'); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-61-ft')
    I = np.geomspace(1e-7, 1e-3, 400); fig, a = plt.subplots(figsize=(8, 4.1))
    for tt, mu, gs, c, l in ((300, 1, 1.95e-3, ACC, '300 K'), (45, 2, 2.35e-3, COB, T('4 K (etkin 45 K)', '4 K (effective 45 K)'))): y, g = ft_akim(I, tt, mu, gs); a.loglog(I*1e6, y/1e9, color=c, lw=2.4, label=l); i6 = I[np.argmax(y > 60e9)]; print(l, '60 GHz akim uA/um', i6*1e6, 'uç', y[-1]/1e9); a.plot(i6*1e6, 60, 'o', color=c, ms=7)
    a.axhline(60, color=GR, lw=1.2, ls='--'); a.text(.11, 68, T('60 GHz = 10 × 6 GHz', '60 GHz = 10 × 6 GHz'), fontsize=10); fmt(a); a.set_xticks([.1, 1, 10, 100, 1000]); a.set_xticklabels([dec(.1), '1', '10', '100', '1000']); a.set_yticks([1, 10, 100]); a.set_yticklabels(['1', '10', '100']); a.set_xlabel(T('akım (µA/µm)', 'current (µA/µm)')); a.set_ylabel('$f_T$ (GHz)'); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-61-akim')
