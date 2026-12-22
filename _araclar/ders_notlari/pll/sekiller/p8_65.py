"""P8-65 şekli: aynı hedefe üç yapı, titreme bütçesi (fs). Analog değerler P7-58'den, sayısal ve karma p8_hesap'tan."""
from ortak import *
from p8_hesap import *
if __name__ == '__main__':
    r, b, v = 328., 147., s_bir(1e6)*1e15; dac = dsm(16e6, FO/2, 2, fp=1e7)*1e15; t5 = s_tdc(5e-12, 1e6)*1e15; t1 = s_tdc(1e-12, 1e6)*1e15; bb = 1.04e-12*np.sqrt(np.pi/2 - 1)*np.sqrt(12); tb = s_tdc_i(bb, 1e6)*1e15; print('1 bit eşdeğer LSB', bb, tb)
    S = {T('yük pompalı', 'charge pump'): (r, b, 356, 0, 0, 286, 864), T('sayısal, 5 ps TDC', 'digital, 5 ps TDC'): (r, b, v, t5, dac, 0, 0), T('sayısal, 1 ps TDC', 'digital, 1 ps TDC'): (r, b, v, t1, dac, 0, 0), T('karma, 1 bit TDC', 'hybrid, 1-bit TDC'): (r, b, v, tb, dac, 0, 0)}
    ad = [T('referans', 'reference'), T('bölücü', 'divider'), 'VCO', 'TDC', 'DAC', T('yük pompası', 'charge pump'), T('direnç', 'resistor')]; ren = [GR, '#bbbbbb', ACC, COB, '#8fb0ff', '#e0a030', '#30a080']; fig, ax = plt.subplots(figsize=(8.6, 3.8)); al = np.zeros(4); M = np.array(list(S.values()))**2/1e6
    for j in range(7): ax.barh(range(4), M[:, j], left=al, color=ren[j], height=.6, label=ad[j]); al += M[:, j]
    for i, x in enumerate(al): ax.text(x + .015, i, f'{x**.5*1e3:.0f} fs', va='center', fontsize=10.5); print(list(S)[i], x**.5*1e3)
    ax.set_yticks(range(4)); ax.set_yticklabels(list(S)); ax.invert_yaxis(); ax.set_xlim(0, 1.3); ax.set_xlabel(T('titreme varyansı (ps²)', 'jitter variance (ps²)')); ax.legend(frameon=False, fontsize=9, ncol=2, loc='lower right'); ax.xaxis.set_major_formatter(FMT)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    out(fig, 'p8-65-butce'); print('dac', dac)
