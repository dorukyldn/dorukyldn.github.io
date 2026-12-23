"""K5-45 şekilleri: seçici ile hat sayısı, dolaştırıcının geri gürültüyü kesmesi."""
from k5_44 import *


if __name__ == '__main__':
    N = 2.**np.arange(1, 13); fig, a = plt.subplots(figsize=(7.8, 4.1)); y = {T('her kübite ayrı hat', 'one line per qubit'): (N, ACC), T('8 kübit bir hatta (frekans paylaşımı)', '8 qubits per line (frequency sharing)'): (np.ceil(N/8), MOR), T('seçici: 1 sinyal + $\\log_2 N$ adres', 'multiplexer: 1 signal + $\\log_2 N$ address'): (1 + np.log2(N), COB)}
    for l, (v, c) in y.items(): a.loglog(N, v, 'o-', color=c, lw=2.2, ms=4, label=l); print(l, v[-3:], N[-3:])
    fmt(a); a.set_xticks([10, 100, 1000]); a.set_xticklabels(['10', '100', '1000']); a.set_yticks([1, 10, 100, 1000]); a.set_yticklabels(['1', '10', '100', '1000']); a.minorticks_off(); a.set_xlabel(T('kübit sayısı', 'number of qubits')); a.set_ylabel(T('okuma hattı sayısı', 'number of readout lines')); a.legend(frameon=False, fontsize=10); out(fig, 'k5-45-hat')
    fig, a = canvas(9.6, 3.6, 106, 40); a.add_patch(plt.Rectangle((2, 15), 17, 11, fc='none', ec=ACC, lw=1.7)); txt(a, 10.5, 20.5, T('kübit', 'qubit'), ACC, 11.5)
    for x in (39, 66): a.add_patch(plt.Circle((x, 20.5), 8, fc='none', ec=BK, lw=1.7)); th = np.linspace(2.6, -.6, 60); a.plot(x + 4.6*np.cos(th), 20.5 + 4.6*np.sin(th), color=COB, lw=1.8); a.annotate('', (x + 4.6*np.cos(-.75), 20.5 + 4.6*np.sin(-.75)), (x + 4.6*np.cos(-.5), 20.5 + 4.6*np.sin(-.5)), arrowprops=dict(arrowstyle='-|>', color=COB, lw=1.6)); a.plot([x, x], [12.5, 7.6], color=BK, lw=1.5); a.add_patch(plt.Rectangle((x - 2, 1.8), 4, 5.8, fc='none', ec=BK, lw=1.4)); txt(a, x + 8.5, 4.7, '50 Ω', GR, 10)
    a.plot([88, 88, 102, 88], [13, 28, 20.5, 13], color=BK, lw=1.7); txt(a, 92, 20.5, 'LNA', BK, 9.5); arr(a, (19, 20.5), (31, 20.5)); arr(a, (47, 20.5), (58, 20.5)); arr(a, (74, 20.5), (88, 20.5)); txt(a, 53, 34.5, T('sinyal →', 'signal →'), COB, 11); txt(a, 81, 34.5, T('← geri gürültü', '← backward noise'), ACC, 11); a.annotate('', (69.5, 11), (87, 15.5), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.6, ls='--')); out(fig, 'k5-45-dolas')
    nb = lambda t, f=6e9: 1/np.expm1(6.626e-34*f/(k*t)); print('foton', [(t, float(nb(t))) for t in (4.2, .1, .02, .01)], 'bir izolatör', nb(4.2)*.01, 'iki', nb(4.2)*1e-4)
