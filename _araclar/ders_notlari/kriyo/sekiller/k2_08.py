"""K2-08 şekilleri: MOSFET kesiti, engelin kapıyla alçalması, anahtar direnci ve akım bölgeleri."""
from k1_07 import *


def ids(vgs, vds, K=1e-3, vt=.4): ov = np.maximum(vgs - vt, 0); return np.where(vds < ov, K*(ov*vds - vds**2/2), K*ov**2/2)


if __name__ == '__main__':
    # 1) kesit
    fig, a = canvas(9.2, 4.2, 100, 46); a.add_patch(plt.Rectangle((8, 4), 84, 24, fc=COB, alpha=.14, ec=GR)); [a.add_patch(plt.Rectangle((x, 18), 22, 10, fc=ACC, alpha=.42, lw=0)) for x in (14, 64)]; a.add_patch(plt.Rectangle((35, 28), 30, 2.4, fc=GR, alpha=.6, lw=0)); a.add_patch(plt.Rectangle((35, 30.4), 30, 5, fc=BK, alpha=.55, lw=0)); [a.add_patch(plt.Rectangle((x, 28), 12, 3, fc=BK, alpha=.55, lw=0)) for x in (19, 69)]
    a.add_patch(plt.Rectangle((36, 26.7), 28, 1.3, fc=ACC, lw=0))
    for x, y0, l in ((25, 31, T('kaynak (S)', 'source (S)')), (50, 35.4, T('kapı (G)', 'gate (G)')), (75, 31, T('savak (D)', 'drain (D)'))): a.plot([x, x], [y0, 39], color=BK, lw=1.4); txt(a, x, 42, l, fs=11)
    txt(a, 25, 23, 'n+', fs=11.5); txt(a, 75, 23, 'n+', fs=11.5); txt(a, 50, 9, T('p tipi gövde (B)', 'p-type body (B)'), fs=11); a.annotate('', (36, 22), (64, 22), arrowprops=dict(arrowstyle='<->', color=BK)); txt(a, 50, 19.3, T('kanal boyu L', 'channel length L'), fs=10.5); a.annotate(T('oksit', 'oxide'), (64, 29.2), (87, 37), fontsize=10.5, ha='center', arrowprops=dict(arrowstyle='-', color=GR)); a.annotate(T('elektron kanalı', 'electron channel'), (38, 27.3), (14, 36), fontsize=10.5, ha='center', arrowprops=dict(arrowstyle='-', color=GR)); out(fig, 'k2-08-kesit')
    # 2) engel
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True); x = np.linspace(0, 1, 600); s = lambda u: 1/(1 + np.exp(-u/.022))
    for a, vd, l in zip(ax, (0, .6), ('$V_{DS}=0$', '$V_{DS}=' + dec(.6) + '$ V')):
        for b, c, m in ((.6, GR, T('kapalı', 'off')), (.32, COB, T('eşikte', 'at threshold')), (.06, ACC, T('açık', 'on'))): top = b*(s(x - .25) - s(x - .75)) - vd*(s(x - .75) if b > .1 else np.clip((x - .25)/.5, 0, 1)**1.6*(x <= .75) + (x > .75)); a.plot(x, top, color=c, lw=2.2, label=m)
        a.set_title(l, fontsize=11.5); a.set_xticks([.1, .5, .9]); a.set_xticklabels([T('kaynak', 'source'), T('kanal', 'channel'), T('savak', 'drain')]); a.yaxis.set_major_formatter(FMT); [a.spines[z].set_visible(False) for z in ('top', 'right')]
    ax[0].set_ylabel(T('elektronun enerjisi (eV)', 'electron energy (eV)')); ax[0].legend(frameon=False, fontsize=10, loc='upper right'); ax[0].set_ylim(-.7, .85); out(fig, 'k2-08-engel')
    # 3) akım ve direnç
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); v = np.linspace(0, 1.2, 300); a = ax[0]
    for vg, c in ((.6, GR), (.8, COB), (1., MOR), (1.2, ACC)): a.plot(v, ids(vg, v)*1e6, color=c, lw=2.1); a.text(1.21, ids(vg, 1.2)*1e6, dec(vg) + ' V', color=c, va='center', fontsize=10)
    ov = np.linspace(0, .8, 100); a.plot(ov, .5e3*ov**2, color=BK, lw=1, ls='--'); a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel(r'$I_D$ (µA)'); fmt(a); a = ax[1]; vg = np.linspace(.42, 1.2, 300); a.semilogy(vg, 1/(1e-3*(vg - .4)), color=ACC, lw=2.3); a.set_xlabel('$V_{GS}$ (V)'); a.set_ylabel(T('küçük $V_{DS}$ için direnç (Ω)', 'resistance at small $V_{DS}$ (Ω)')); fmt(a); out(fig, 'k2-08-akim')
    for vg in (.6, .8, 1.2): print(vg, ids(vg, 1.2), 1/(1e-3*(vg - .4)))
    print('kapalı sızıntı oranı e^(0.4/nkT)', [(T_, .4/(1.4*k*T_/q)/np.log(10), k*T_/q*np.log(10)*1e3) for T_ in (300, 77, 4.2)])
