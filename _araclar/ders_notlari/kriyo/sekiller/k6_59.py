from k6_58 import *

if __name__ == '__main__':
    t = np.linspace(0, 10, 2000); vp = np.where(t < 1, 0, np.where(t < 5, 2, np.where(t < 8.5, 1, 0))); s = .55*vp/2
    lev = lambda ts: np.where((t > 1.5) & (t < ts), -1., 0.); a1 = s + .55*lev(8.6); a2 = s + .55*(lev(6) + np.where((t > 6.9) & (t < 8.6), -1., 0))
    fig, ax = plt.subplots(2, 1, figsize=(8.4, 5.2), sharex=True); ax[0].plot(t, vp, color=BK, lw=2.2); ax[1].plot(t, a1 + 1.1, color=COB, lw=2.2); ax[1].plot(t, a2, color=ACC, lw=2.2)
    for x, l in ((3, T('yükle ve bekle', 'load and wait')), (6.75, T('oku', 'read')), (9.3, T('boşalt', 'empty')), (.45, T('boş', 'empty'))): ax[0].text(x, 2.3, l, ha='center', fontsize=11)
    ax[1].text(10.1, 1.1, T('alt düzey:\nbasamak yok', 'lower level:\nno step'), color=COB, fontsize=10, va='center'); ax[1].text(10.1, 0, T('üst düzey:\nbasamak', 'upper level:\nstep'), color=ACC, fontsize=10, va='center')
    for a in ax:
        fmt(a); a.set_xticks([]); a.set_yticks([]); a.set_xlim(0, 11.8)
        for x in (1, 5, 8.5): a.axvline(x, color=GR, lw=.9, ls=':')
    ax[0].set_ylim(-.2, 2.8); ax[0].set_ylabel(T('kapı gerilimi', 'gate voltage')); ax[1].set_ylabel(T('algılayıcı akımı', 'sensor current')); ax[1].set_xlabel(T('zaman', 'time')); fig.tight_layout(); out(fig, 'k6-59-darbe')
    te = np.geomspace(.02, 5, 300); fig, a = plt.subplots(figsize=(8, 4)); er = lambda ez, t: 1/(1 + np.exp(np.minimum(ez/(2*t), 700)))
    for B, c in ((.5, MOR), (1, COB), (5, ACC)): ez = 1.3447*B; a.loglog(te, er(ez, te), color=c, lw=2.3, label=f'{str(B).replace(".", "," if T(1, 0) == 1 else ".")} T'); print(B, ez, [(x, er(ez, x)) for x in (.1, .3, 1, 4)])
    fmt(a); a.set_ylim(1e-6, 1); a.set_xticks([.1, 1]); a.set_xticklabels(['100 mK', '1 K']); a.set_yticks([1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁶', '10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('elektron sıcaklığı', 'electron temperature')); a.set_ylabel(T('yanlış tünelleme olasılığı', 'false tunnelling probability')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-59-sicak')
