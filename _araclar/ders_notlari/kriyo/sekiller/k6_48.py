from k5_47 import *
h6 = 6.62607015e-34; kb = 1.380649e-23


def uyar(f, t): return 1/(1 + np.exp(np.minimum(h6*f/(kb*np.asarray(t, float)), 700)))


if __name__ == '__main__':
    t = np.geomspace(.005, 300, 500); fig, a = plt.subplots(figsize=(8, 4.2))
    for f, c in ((5e9, COB), (20e9, MOR), (50e9, ACC)):
        a.loglog(t, uyar(f, t), color=c, lw=2.3, label=f'{f/1e9:.0f} GHz'); print(f, h6*f/kb, [(x, float(uyar(f, x))) for x in (.01, .02, .05, .1, 1, 4.2)])
    a.axhline(.5, color=GR, lw=1, ls=':'); fmt(a); a.set_ylim(1e-6, 1); a.set_xticks([.01, .1, 1, 10, 100]); a.set_xticklabels([T('10 mK', '10 mK'), '100 mK', '1 K', '10 K', '100 K']); a.set_yticks([1e-6, 1e-4, 1e-2, .5]); a.set_yticklabels(['10⁻⁶', '10⁻⁴', '%1' if T(1, 0) == 1 else '1%', '%50' if T(1, 0) == 1 else '50%']); a.set_xlabel(T('sıcaklık', 'temperature')); a.set_ylabel(T('1 durumunda bulunma olasılığı', 'probability of being in state 1')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-48-isil')
    fig, a = plt.subplots(figsize=(8, 3.9)); n = np.arange(5, 71); b = 16*2.**n; a.semilogy(n, b, color=COB, lw=2.4)
    for y, l in ((16e9, T('dizüstü bellek (16 GB)', 'laptop memory (16 GB)')), (1e16, T('en büyük bilgisayarlar (~10 PB)', 'largest computers (~10 PB)'))): a.axhline(y, color=GR, lw=1.2, ls='--'); a.text(5, y*2.2, l, fontsize=10); print(l, np.log2(y/16))
    fmt(a); a.set_yticks([1e3, 1e9, 1e15, 1e21]); a.set_yticklabels(['1 kB', '1 GB', '1 PB', '1 ZB']); a.set_xlabel(T('kübit sayısı', 'number of qubits')); a.set_ylabel(T('durumu saklamak için bellek', 'memory to store the state')); out(fig, 'k6-48-bellek')
