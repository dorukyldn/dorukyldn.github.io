from k6_56 import *

if __name__ == '__main__':
    r = np.geomspace(1e4, 1e10, 300); fig, a = plt.subplots(figsize=(8, 4)); a.loglog(r, r, color=GR, lw=1.3, ls='--', label=T('ideal', 'ideal'))
    for d, c, l in ((1e-6, ACC, T('dirençle söndürme, 1 µs', 'resistor quenching, 1 µs')), (2e-8, COB, T('etkin söndürme, 20 ns', 'active quenching, 20 ns'))): a.loglog(r, r/(1 + r*d), color=c, lw=2.4, label=l); print(d, [(x, x/(1 + x*d)) for x in (1e5, 1e6, 1e7)])
    fmt(a); a.set_xticks([1e4, 1e6, 1e8, 1e10]); a.set_xticklabels(['10⁴', '10⁶', '10⁸', '10¹⁰']); a.set_yticks([1e4, 1e6, 1e8]); a.set_yticklabels(['10⁴', '10⁶', '10⁸']); a.minorticks_off(); a.set_ylim(5e3, 3e9); a.set_xlabel(T('gelen foton (1/s)', 'arriving photons (1/s)')); a.set_ylabel(T('sayılan (1/s)', 'counted (1/s)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-57-sayim')
    t = np.linspace(60, 300, 300); kv = 8.617e-5; g = 1e3*(t/300)**2*np.exp(-.56/kv*(1/t - 1/300)); tn = 5; fig, ax = plt.subplots(1, 2, figsize=(10.2, 3.9))
    ax[0].semilogy(t, g + tn, color=COB, lw=2.4); ax[0].semilogy(t, g, color=GR, lw=1.4, ls='--'); ax[0].axhline(tn, color=ACC, lw=1.4, ls=':'); ax[0].text(262, 7.5, T('tünelleme', 'tunnelling'), fontsize=10, ha='right', color=ACC) if False else ax[0].text(120, 8, T('tünelleme tabanı', 'tunnelling floor'), fontsize=10); ax[0].text(248, 1.6, T('ısıl üretim', 'thermal generation'), fontsize=10); ax[0].set_ylim(.5, 3e3); ax[0].set_yticks([1, 10, 100, 1000]); fmt(ax[0]); ax[0].set_yticks([1, 10, 100, 1000]); ax[0].set_yticklabels(['1', '10', '100', '1000']); ax[0].set_ylabel(T('karanlık sayım (1/s)', 'dark counts (1/s)'))
    tr = 1e-8*np.exp(.1/kv*(1/t - 1/300)); ax[1].semilogy(t, tr, color=MOR, lw=2.4); fmt(ax[1]); ax[1].set_yticks([1e-8, 1e-6, 1e-4, 1e-2]); ax[1].set_yticklabels(['10 ns', '1 µs', '100 µs', '10 ms']); ax[1].set_ylabel(T('tuzaktan salınma süresi', 'trap release time'))
    for a in ax: a.set_xlabel(T('sıcaklık (K)', 'temperature (K)'))
    fig.tight_layout(); out(fig, 'k6-57-karanlik'); print([(x, float(np.interp(x, t, g)), float(np.interp(x, t, tr))) for x in (300, 250, 200, 77)])
