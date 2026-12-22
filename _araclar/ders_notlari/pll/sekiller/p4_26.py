"""P4-26 şekilleri: ölü bölge karakteristiği, düzeltilmiş PFD dalgaları, ölü bölgede faz gezinmesi ve etkin titreme."""
from ortak import *


def gez(z, K, sig, sap, n=40000, T_=1., seed=1, q=16.):
    """Ayrık doğrusal döngü + ölü bölge +-z (periyot). sig: VCO'nun çevrim başına rastgele yürüyüşü, sap: çevrim başına sabit sızıntı (integral yolunda)."""
    g = np.random.default_rng(seed).normal(0, sig, n); e = 0.; u = 0.; E = np.zeros(n)
    for i in range(n):
        x = e if abs(e) > z else 0.; u += K*K/q*x - sap; e += g[i] - K*x - u; E[i] = e
    return E


if __name__ == '__main__':
    x = np.linspace(-1, 1, 1601); z = .12; r = .03; y = np.where(abs(x) < z, 0, np.where(abs(x) < z + r, np.sign(x)*(abs(x) - z)/r*(z + r), x)); fig, a = plt.subplots(figsize=(7.6, 3.8)); a.plot(x*360, x, '--', color=GR, lw=1.7, label=T('ideal', 'ideal')); a.plot(x*360, y, color=ACC, lw=2.4, label=T('kısa darbeleri kaçıran pompa', 'pump missing short pulses')); a.axvspan(-z*360, z*360, color=ACC, alpha=.1); a.axhline(0, color=BK, lw=.8); a.set_xticks(range(-360, 361, 90)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel('$\\overline{i_{cp}}/I_{CP}$'); a.text(0, .62, T('ölü bölge', 'dead zone'), color=ACC, ha='center', fontsize=11); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'p4-26-bolge')
    fig, ax = plt.subplots(5, 1, figsize=(8.4, 5.4), sharex=True); t = np.linspace(-.05, 3.4, 9000); P = lambda E, w: np.array([any((s <= v) & (v < s + d) for s, d in zip(E, w)) for v in t])*1.; re = np.arange(4.); er = np.array([.16, .05, 0, -.05]); ve = re + er; td = .14; b = np.maximum(re, ve) + td
    for a, y, c, l in zip(ax, (P(re, [.45]*4), P(ve, [.45]*4), P(re, b - re), P(ve, b - ve), P(re, b - re) - P(ve, b - ve)), (COB, ACC, COB, ACC, BK), ('R', 'V', 'UP', 'DN', '$i_{cp}/I_{CP}$')): a.plot(t, y, color=c, lw=1.9); a.set_ylabel(l, rotation=0, labelpad=26, va='center'); a.set_ylim(*((-1.2, 1.25) if a is ax[4] else (-.2, 1.25)))
    for a in ax[2:4]:
        for s, q in zip(b, np.maximum(re, ve)): a.axvspan(q, s, color=GR, alpha=.25)
    ax[4].set_xlabel(T('zaman / $T_R$', 'time / $T_R$')); ax[4].set_xlim(-.1, 3.4); fmt(*ax); out(fig, 'p4-26-dalga')
    K = 2*np.pi*.02; sig = 1e-4; fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7), gridspec_kw=dict(width_ratios=[1.5, 1]))
    for z, c in ((5e-3, ACC), (0, COB)): E = gez(z, K, sig, 0); ax[0].plot(E[2000:5000]*1e4, color=c, lw=1.2, label=T('ölü bölge ±50 ps', 'dead zone ±50 ps') if z else T('ölü bölge yok', 'no dead zone')); print(z, 'rms ps', E[1000:].std()*1e4)
    Z = np.array([0, 1, 2, 5, 10, 20, 50, 100])*1e-4; R = [np.sqrt(np.mean([(gez(v, K, sig, 0, seed=s)[1000:]**2).mean() for s in (1, 2, 3)])) for v in Z]; print(np.c_[Z*1e4, np.array(R)*1e4, Z/np.sqrt(3)*1e4]); ax[1].plot(Z*1e4, np.array(R)*1e4, 'o-', color=ACC, lw=2); ax[1].set_xlabel(T('ölü bölge ± (ps)', 'dead zone ± (ps)')); ax[1].set_ylabel(T('etkin titreme (ps)', 'rms jitter (ps)')); ax[0].set_xlabel(T('referans çevrimi', 'reference cycle')); ax[0].set_ylabel(T('zaman hatası (ps)', 'time error (ps)')); ax[0].legend(frameon=False, loc='upper right', ncol=2, bbox_to_anchor=(1, 1.15), fontsize=9.5); fmt(*ax); out(fig, 'p4-26-titreme')
