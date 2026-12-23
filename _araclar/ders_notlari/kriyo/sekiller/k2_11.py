"""K2-11 şekilleri: eşik geriliminin bileşenleri, yük dağılımı, geçiş iletkenliği ve gm/ID."""
from k2_10 import *


def esik(NA, T, tox=2e-9):
    """n+ silisyum kapılı NMOS: (phi_ms, 2phi_F, Qd/Cox), V."""
    p = float(phif(NA, T)); return -(aralik(T)/2 + p), 2*p, np.sqrt(4*eS*q*NA*1e6*p)/(eO/tox)


if __name__ == '__main__':
    # 1) yük dağılımı
    fig, a = canvas(8.6, 3.7, 100, 43); y0 = 22; a.plot([4, 98], [y0, y0], color=BK, lw=1.2)
    for x0, x1, c, l in ((4, 26, GR, T('kapı', 'gate')), (26, 40, COB, T('oksit', 'oxide')), (40, 98, ACC, T('p tipi silisyum', 'p-type silicon'))): a.add_patch(plt.Rectangle((x0, 0), x1 - x0, 43, fc=c, alpha=.1, lw=0)); txt(a, (x0 + x1)/2, 40, l, fs=11)
    a.add_patch(plt.Rectangle((23.5, y0), 2.5, 13, fc=COB)); a.add_patch(plt.Rectangle((37.5, y0), 2.5, 4, fc=COB, alpha=.6)); a.add_patch(plt.Rectangle((40, y0 - 6), 36, 6, fc=ACC, alpha=.75)); a.add_patch(plt.Rectangle((40, y0 - 16), 1.6, 16, fc=ACC))
    txt(a, 14, 30, "$Q'_{mT}$", c=COB, fs=12); txt(a, 33, 28.5, "$Q'_{ss}$", c=COB, fs=12); txt(a, 62, 12, "$Q'_{SD}=-eN_Ax_{dT}$", c=ACC, fs=12); txt(a, 43, 5, T('evirtim yükü (eşikte hâlâ küçük)', 'inversion charge (still small at threshold)'), c=ACC, fs=10, ha='left'); a.annotate('', (40, y0 + 2.5), (76, y0 + 2.5), arrowprops=dict(arrowstyle='<->', color=BK)); txt(a, 58, y0 + 5.5, '$x_{dT}$', fs=11.5); out(fig, 'k2-11-yuk')
    # 2) bileşenler
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); TT = (300, 77, 4.2); a = ax[0]
    for i, t in enumerate(TT):
        ms, f2, qd = esik(1e18, t); b = 0
        for v, c, l in ((f2, COB, r'$2\phi_F$'), (qd, MOR, r'$|Q_d|/C_{ox}$')): a.bar(i - .2, v, .36, bottom=b, color=c, alpha=.75, label=l if i == 0 else None); b += v
        a.bar(i + .2, ms, .36, bottom=b, color=GR, alpha=.6, label=r'$\phi_{ms}$ (' + T('eksi', 'negative') + ')' if i == 0 else None); a.plot([i + .02, i + .48], [b + ms]*2, color=ACC, lw=3, label='$V_{TN}$' if i == 0 else None); print(t, [round(z, 3) for z in (ms, f2, qd, ms + f2 + qd)])
    a.set_xticks(range(3)); a.set_xticklabels([dec(t) + ' K' for t in TT]); a.set_ylabel(T('gerilim (V)', 'voltage (V)')); a.set_ylim(0, 2.1); a.legend(frameon=False, fontsize=9.5, ncol=2, loc='upper center'); a.yaxis.set_major_formatter(FMT); [a.spines[z].set_visible(False) for z in ('top', 'right')]
    a = ax[1]; Tt = np.linspace(4.2, 400, 250)
    for NA, c, l in ((3e17, COB, r'3\times10^{17}'), (1e18, ACC, '10^{18}')): y = np.array([sum(esik(NA, t)) for t in Tt]); a.plot(Tt, y, color=c, lw=2.2, label=f'$N_A={l}$ cm$^{{-3}}$'); print(NA, 'egim mV/K 300', np.interp(320, Tt, y)*50 - np.interp(300, Tt, y)*50, y[0], np.interp(300, Tt, y))
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel('$V_{TN}$ (V)'); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 'k2-11-esik')
    # 3) gm
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.6)); o = np.linspace(.05, .8, 200); K = 1e-3; ax[0].plot(o, K*o*1e3, color=ACC, lw=2.3); ax[0].set_title(T('$W/L$ sabit', 'constant $W/L$'), fontsize=11.5); ax[0].set_xlabel('$V_{GS}-V_{TN}$ (V)'); I = np.linspace(0, 320e-6, 200); ax[1].plot(I*1e6, np.sqrt(2*K*I)*1e3, color=ACC, lw=2.3); ax[1].set_title(T('$W/L$ sabit', 'constant $W/L$'), fontsize=11.5); ax[1].set_xlabel(r'$I_D$ (µA)'); ax[2].plot(o, 2*1e-4/o*1e3, color=COB, lw=2.3); ax[2].set_title(T('$I_D$ = 100 µA sabit', 'constant $I_D$ = 100 µA'), fontsize=11.5); ax[2].set_xlabel('$V_{GS}-V_{TN}$ (V)'); ax[0].set_ylabel('$g_m$ (mS)'); fmt(*ax); out(fig, 'k2-11-gm')
    print('gm/ID max', 1/(1.4*.02585), np.log(10)/.01, 'oksit 2nm', eO/2e-9*1e2)
