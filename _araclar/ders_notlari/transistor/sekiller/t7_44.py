"""T7-44 şekilleri: karma-π eşdeğeri; akım kazancının frekansla düşüşü."""
from t7_43 import *


def direnc(a, x, y0, y1, ad, sol=False):
    a.plot([x, x], [y0, y1], color=BK, lw=1.4, zorder=1); m = (y0 + y1)/2; a.add_patch(plt.Rectangle((x - 1.1, m - 3), 2.2, 6, fc='#ffffff', ec=BK, lw=1.4, zorder=2)); a.text(x + (-2 if sol else 2), m, ad, ha='right' if sol else 'left', va='center', fontsize=11, color=BK)


def siga(a, x, y0, y1, ad):
    m = (y0 + y1)/2; a.plot([x, x], [y0, m - .8], color=BK, lw=1.4); a.plot([x, x], [m + .8, y1], color=BK, lw=1.4)
    for s in (-.8, .8): a.plot([x - 2, x + 2], [m + s]*2, color=BK, lw=2)
    a.text(x + 2.8, m, ad, ha='left', va='center', fontsize=11, color=BK)


if __name__ == '__main__':
    fig, a = canvas(9, 3.6, 100, 40); a.plot([4, 38], [30, 30], color=BK, lw=1.4); a.plot([44, 92], [30, 30], color=BK, lw=1.4); a.plot([4, 92], [6, 6], color=BK, lw=1.4)
    a.plot([38, 40.2], [30, 30], color=BK, lw=1.4); a.plot([41.8, 44], [30, 30], color=BK, lw=1.4)
    for x in (40.2, 41.8): a.plot([x, x], [27.5, 32.5], color=BK, lw=2)
    a.add_patch(plt.Rectangle((9, 28.6), 6, 2.8, fc='#ffffff', ec=BK, lw=1.4, zorder=3)); txt(a, 12, 34, 'Rb', BK, 11); txt(a, 41, 35, 'Cµ', BK, 11); direnc(a, 22, 6, 30, 'rπ'); siga(a, 31, 6, 30, 'Cπ'); direnc(a, 76, 6, 30, 'ro')
    a.plot([58, 58], [6, 30], color=BK, lw=1.4, zorder=1); a.add_patch(plt.Polygon([(58, 24), (62, 18), (58, 12), (54, 18)], fc='#ffffff', ec=ACC, lw=1.8, zorder=2)); a.annotate('', (58, 14), (58, 22), arrowprops=dict(arrowstyle='-|>', color=ACC), zorder=3); txt(a, 67, 18, 'gm·v', ACC, 11)
    for x, y, t in ((2, 30, 'B'), (95, 30, 'C'), (48, 2, 'E')): txt(a, x, y, t, BK, 12)
    out(fig, 't7-44-devre')
    I, tF, Cje, Cmu, b = 5e-3, 1e-12, 40e-15, 10e-15, 100; gm = I/VT; Cp = gm*tF + Cje; ft = gm/2/np.pi/(Cp + Cmu); f = np.logspace(7.5, 11.6, 300); h = b/np.sqrt(1 + (f*b/ft)**2); print('gm mS', gm*1e3, 'rpi', b/gm, 'Cpi fF', Cp*1e15, 'ft', ft/1e9, 'fb', ft/b/1e9)
    fig, a = plt.subplots(figsize=(7.8, 3.8))
    for q, c in ((100, COB), (300, ACC)): a.semilogx(f/1e9, 20*np.log10(q/np.sqrt(1 + (f*q/ft)**2)), color=c, lw=2.3, label=f'β = {q}'); a.plot(ft/q/1e9, 20*np.log10(q) - 3, 'o', color=c)
    a.axhline(0, color=GR, ls='--'); a.set_ylim(-10, 56); a.legend(frameon=False); a.set_xticks([.1, 1, 10, 100]); a.set_xticklabels([dec(v) for v in (.1, 1, 10, 100)]); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('akım kazancı |h₂₁| (dB)', 'current gain |h₂₁| (dB)')); a.yaxis.set_major_formatter(lambda q, p: dec(round(q))); out(fig, 't7-44-kazanc')
    for F in (2, 5, 10, 30, 60): print(F, 'GHz', [round(q/np.sqrt(1 + (F*1e9*q/ft)**2), 1) for q in (100, 300)])
    for I in (.1, .5, 1, 2, 5, 10): g = I*1e-3/VT; print(I, 'mA ft', g/2/np.pi/(g*tF + 50e-15)/1e9, 'Re=4 gm', g*1e3, g/(1 + g*4)*1e3)
