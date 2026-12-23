"""K5-47 şekilleri: iletim kapısının orta gerilim sorunu, spur ile kapı hatası, soğutma bütçesi."""
from k5_46 import *


if __name__ == '__main__':
    v = np.linspace(0, .9, 500); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]
    for x, vt, m, c, t0 in ((300, .33, 1., ACC, 0), (4.2, .46, 2.5, COB, .004)):
        U = 1.25*np.sqrt((k*x/q)**2 + t0**2); g = m*4e-3*(U*np.logaddexp(0, (.9 - v - vt)/U) + .5*U*np.logaddexp(0, (v - vt)/U)); a.semilogy(v, 1/g/1e3, color=c, lw=2.4, label=dec(x) + ' K'); print(x, 'uç ohm', 1/g[0], 1/g[-1], 'en büyük', (1/g).max(), '@', v[(1/g).argmax()])
    a.set_xlabel(T('giriş gerilimi (V), $V_{DD}=0{,}9$ V', 'input voltage (V), $V_{DD}=0.9$ V')); a.set_ylabel(T('iletim direnci (kΩ)', 'on-resistance (kΩ)')); a.legend(frameon=False); fmt(a); a.set_yticks([.1, 1, 10, 100]); a.set_yticklabels([dec(z) for z in (.1, 1, 10, 100)]); a = ax[1]; s = np.linspace(-70, -20, 200); e = np.pi**2/4*10**(s/10); a.semilogy(s, e, color=MOR, lw=2.4)
    for t in (1e-3, 1e-4, 1e-5): z = 10*np.log10(t*4/np.pi**2); dot(a, z, t); a.text(z + 1.5, t*.55, '%' + dec(round(100*(1 - t), 3)) if (T(1, 0) == 1) else dec(round(100*(1 - t), 3)) + ' %', fontsize=10); print(t, z)
    fmt(a); a.set_yticks([1e-7, 1e-5, 1e-3, 1e-1]); a.set_yticklabels(['10⁻⁷', '10⁻⁵', '10⁻³', '0,1' if (T(1, 0) == 1) else '0.1']); a.set_xlabel(T('referans yan çizgisi (dBc)', 'reference spur (dBc)')); a.set_ylabel(T('kapı hatası $1-F$', 'gate error $1-F$')); fig.tight_layout(); out(fig, 'k5-47-gecis')
    lab = [(T('4 K katı', '4 K stage'), 1.5), (T('1 K katı', '1 K stage'), 30e-3), (T('0,1 K katı', '0.1 K stage'), 400e-6), (T('0,02 K katı', '0.02 K stage'), 20e-6)]; fig, a = plt.subplots(figsize=(7.8, 3.4)); y = np.arange(4)[::-1]; a.barh(y, [w for _, w in lab], color=[ACC, MOR, COB, COB], height=.55, left=1e-6); a.set_xscale('log'); fmt(a); a.set_yticks(y); a.set_yticklabels([n for n, _ in lab]); a.set_xticks([1e-6, 1e-3, 1]); a.set_xticklabels(['1 µW', '1 mW', '1 W']); a.minorticks_off(); a.set_xlabel(T('soğutma gücü (temsilî büyük soğutucu)', 'cooling power (typical large refrigerator)')); out(fig, 'k5-47-butce')
