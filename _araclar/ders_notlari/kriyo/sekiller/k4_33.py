"""K4-33 şekilleri: hareketliliğin sıcaklığa bağlılığı ve kaynaktaki geri saçılma."""
from k4_32 import *


def geri(T, r300=.45, us=1.3):
    """Doyma geri saçılma katsayısı r = 1/(1 + lambda/l); lambda ~ T^-us, l ~ kT."""
    x = (1/r300 - 1)*(T/300)**-(us + 1.); return 1/(1 + x)


if __name__ == '__main__':
    t = np.geomspace(4.2, 300, 200); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2)); a = ax[0]
    for N, c in ((5e11, GR), (3e12, COB), (1e13, ACC)): y = np.array([mob(N, x)[0] for x in t]); a.loglog(t, y, color=c, lw=2.3, label=f'${N/10**int(np.log10(N)):.0f}\\times10^{{{int(np.log10(N))}}}$'.replace('1\\times', '')); print(f'{N:.0e}', [(x, round(float(np.interp(x, t, y)))) for x in (4.2, 77, 150, 300)], 'eğim 200-300', np.log(np.interp(300, t, y)/np.interp(200, t, y))/np.log(1.5))
    a.set_xticks([4.2, 20, 77, 300]); a.set_xticklabels([dec(4.2), '20', '77', '300']); a.set_yticks([300, 1000, 3000]); a.set_yticklabels(['300', '1000', '3000']); a.minorticks_off(); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('kanal hareketliliği (cm²/V·s)', 'channel mobility (cm²/V·s)')); a.legend(frameon=False, title=T('evirtim (cm⁻²)', 'inversion (cm⁻²)')); a.spines[['top', 'right']].set_visible(False); a = ax[1]
    for s, c, l in ((1.3, COB, T('$\\lambda$ yalnız fononla sınırlı', '$\\lambda$ limited by phonons only')), (0., ACC, T('$\\lambda$ sabit (yalnız kaynaktaki bölge kısalır)', '$\\lambda$ constant (only the source region shrinks)'))): B = np.array([(1 - geri(x, us=s))/(1 + geri(x, us=s)) for x in t]); a.plot(t, B, color=c, lw=2.3, label=l); print(s, 'r,B', [(x, round(geri(x, us=s), 3), round(float(np.interp(x, t, B)), 3)) for x in (4.2, 77, 300)])
    a.set_ylim(0, 1.25); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('balistik verim $B_{sat}$', 'ballistic efficiency $B_{sat}$')); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'k4-33-hareket')
    fig, a = canvas(8.8, 3.9, 100, 44); x = np.linspace(8, 94, 400); y = np.where(x < 24, 20 + 14*np.exp(-((x - 24)/5)**2), 34 - 26*(1 - np.exp(-np.clip(x - 24, 0, None)/22)) - .05*np.clip(x - 24, 0, None)); a.plot(x, y, color=BK, lw=2.2); a.plot([24, 36], [27.2, 27.2], color=GR, lw=1); a.plot([24, 24], [22, 40], color=GR, lw=1, ls=':'); a.plot([32.5, 32.5], [22, 40], color=GR, lw=1, ls=':'); txt(a, 28.3, 20, '$\\ell$', fs=13); txt(a, 45, 27.5, '$kT/q$', GR); a.annotate('', (31, 38), (18, 38), arrowprops=dict(arrowstyle='-|>', color=COB, lw=2)); txt(a, 12, 38, '1', COB, 12); a.annotate('', (18, 35.5), (30, 35.5), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=2)); txt(a, 12, 34.5, '$r$', ACC, 12); a.annotate('', (52, 38), (35, 38), arrowprops=dict(arrowstyle='-|>', color=COB, lw=2)); txt(a, 59, 38, '$1-r$', COB, 12); txt(a, 14, 15.5, T('kaynak', 'source')); txt(a, 87, 13, T('savak', 'drain')); out(fig, 'k4-33-geri')
