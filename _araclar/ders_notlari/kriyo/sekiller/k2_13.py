"""K2-13 şekilleri: kanal boyu modülasyonu, çıkış direnci, küçük işaret modeli, gövde yüklenmesi (kink)."""
from k2_12 import *

if __name__ == '__main__':
    # 1) kısılan kanal
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.4))
    for a, xp, l in zip(ax, (66, 57), (T('doymanın başında', 'at the edge of saturation'), T('$V_{DS}$ daha büyük', 'larger $V_{DS}$'))):
        a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 46); a.set_aspect('equal'); a.add_patch(plt.Rectangle((4, 2), 92, 28, fc=COB, alpha=.12, ec=GR))
        for x0 in (10, 66): a.add_patch(plt.Rectangle((x0, 18), 24, 12, fc=ACC, alpha=.45, lw=0)); txt(a, x0 + 12, 24, 'n+', fs=10.5)
        a.add_patch(plt.Rectangle((34, 30), 32, 2, fc=GR, alpha=.7, lw=0)); a.add_patch(plt.Rectangle((34, 32), 32, 4.5, fc=BK, alpha=.5, lw=0)); a.fill([34, 34, xp], [30, 25.5, 30], color=ACC, lw=0); txt(a, 50, 42, l, fs=11.5); a.annotate('', (34, 13), (xp, 13), arrowprops=dict(arrowstyle='<->', color=BK)); txt(a, (34 + xp)/2, 9, '$L$' if xp > 60 else "$L'=L-\\Delta L$", fs=11)
        if xp < 60: a.plot([xp, xp], [12, 30], color=GR, lw=1, ls='--'); a.plot([66, 66], [12, 30], color=GR, lw=1, ls='--')
    out(fig, 'k2-13-kanal')
    # 2) I-V
    v = np.linspace(0, 2, 400); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4), sharey=True)
    for a, lam, l in zip(ax, (.2, .1), (T('$L$ (λ = ', '$L$ (λ = ') + dec(.2) + ' V$^{-1}$)', T('$2L$ ve $2W$ (λ = ', '$2L$ and $2W$ (λ = ') + dec(.1) + ' V$^{-1}$)')):
        for vg, c in ((.6, GR), (.8, COB), (1., ACC)): a.plot(v, ids(vg, v)*(1 + lam*v)*1e6, color=c, lw=2.2, label='$V_{GS}$ = ' + dec(vg) + ' V'); a.plot(v, ids(vg, v)*1e6, color=c, lw=1, ls='--')
        a.set_xlabel('$V_{DS}$ (V)'); a.set_title(l, fontsize=11.5); fmt(a)
    ax[0].set_ylabel(r'$I_D$ (µA)'); ax[0].legend(frameon=False, fontsize=9.5, loc='upper left'); ax[0].set_ylim(0, 300); out(fig, 'k2-13-iv')
    # 3) küçük işaret
    fig, a = canvas(9.4, 3.5, 100, 37); top, bot = 28, 8
    a.plot([4, 16], [top, top], color=BK, lw=1.6); a.plot([4], [top], 'o', mfc='none', mec=BK, ms=7); txt(a, 4, 33, 'G', fs=12); a.plot([4, 94], [bot, bot], color=BK, lw=1.6); a.plot([38, 94], [top, top], color=BK, lw=1.6); a.plot([94], [top], 'o', mfc='none', mec=BK, ms=7); txt(a, 94, 33, 'D', fs=12); a.plot([4], [bot], 'o', mfc='none', mec=BK, ms=7); txt(a, 4, 3, 'S', fs=12); txt(a, 16, 23, '+', fs=12); txt(a, 16, 18, '$v_{gs}$', fs=12); txt(a, 16, 13, '−', fs=12)
    for x, l, c in ((38, '$g_mv_{gs}$', ACC), (60, '$g_{mb}v_{bs}$', COB)): a.plot([x, x], [top, 22.5], color=BK, lw=1.6); a.plot([x, x], [13.5, bot], color=BK, lw=1.6); a.plot([x, x + 4.5, x, x - 4.5, x], [22.5, 18, 13.5, 18, 22.5], color=c, lw=1.7); arr(a, (x, 21), (x, 15.2), c=c); txt(a, x + 10.5, 18, l, c=c, fs=11.5)
    a.plot([80, 80], [top, 23], color=BK, lw=1.6); a.plot([80, 80], [13, bot], color=BK, lw=1.6); z = np.linspace(23, 13, 13); a.plot(80 + np.r_[0, 1.7*(-1)**np.arange(11), 0], z, color=BK, lw=1.6); txt(a, 90, 18, '$r_o=1/(\\lambda I_D)$', fs=11); out(fig, 'k2-13-model')
    # 4) kink
    fig, a = plt.subplots(figsize=(8, 3.9)); v = np.linspace(0, 3, 600)
    for vg, c in ((.8, COB), (1., ACC)): vb = .75/(1 + np.exp(-(v - 1.9)/.09)); dv = .4*(np.sqrt(1.12 - vb) - np.sqrt(1.12)); y = np.array([ids(vg, x, vt=.4 + d) for x, d in zip(v, dv)])*(1 + .05*v)*1e6; a.plot(v, ids(vg, v)*(1 + .05*v)*1e6, color=c, lw=1.1, ls='--'); a.plot(v, y, color=c, lw=2.3, label='$V_{GS}$ = ' + dec(vg) + ' V'); print('kink ΔV', dv[-1], y[-1]/(ids(vg, 3.)*1.15e6))
    a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel(r'$I_D$ (µA)'); a.legend(frameon=False); fmt(a); out(fig, 'k2-13-kink')
    print('eta', .4/(2*np.sqrt(.7)), 'ro', 1/(.1*45e-6), 'gain', .3e-3/(.1*45e-6), 'eta4K', .4/(2*np.sqrt(1.12)))
