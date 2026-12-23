"""K4-30 şekilleri: evirtim katmanında hareketlilik, üç saçılma ve genel bağıntı."""
from k4_29 import *


def mob(Ns, T, Ndep=1.5e12, n0=5000.):
    """(toplam, coulomb, fonon, pürüz) cm²/Vs; temsilî katsayılar. Ns: 1/cm²."""
    E = q*(Ndep + Ns/2)*1e4/eS/1e8; ph = 450*E**-.3*(T/300)**-1.75; sr = 1100*E**-2.6; co = n0*(Ns/1e12)*(.35 + .65*T/300); return 1/(1/ph + 1/sr + 1/co), co, ph, sr


if __name__ == '__main__':
    Ns = np.geomspace(1e11, 2e13, 500); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2)); a = ax[0]
    for x, c in ((300, ACC), (77, MOR), (4.2, COB)): y = mob(Ns, x)[0]; a.semilogx(Ns, y, color=c, lw=2.4, label=dec(x) + ' K'); j = y.argmax(); print(x, 'tepe', y[j], Ns[j], '1e13:', np.interp(1e13, Ns, y), '3e11', np.interp(3e11, Ns, y))
    a.set_xlabel(T('evirtim yoğunluğu (cm⁻²)', 'inversion density (cm⁻²)')); a.set_ylabel(T('hareketlilik (cm²/V·s)', 'mobility (cm²/V·s)')); a.legend(frameon=False); fmt(a); a = ax[1]
    x = np.linspace(0, 8, 500)
    for n, c in ((2, ACC), (2.5, MOR), (3, COB)): y = x**(n - 2)/(1 + x**(n - 1)); a.plot(x, y, color=c, lw=2.4, label='$n=' + dec(n).replace(',', '{,}') + '$'); print(n, 'maks', y.max(), x[y.argmax()])
    a.set_xlabel('$\\theta\\,(V_G-V_T)$'); a.set_ylabel('$\\mu_{eff}/\\mu_g$'); a.legend(frameon=False); fmt(a); out(fig, 'k4-30-hareket')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
    for a, x in zip(ax, (300, 4.2)):
        r = mob(np.array([4e11, 1e13]), x); s = np.array([1/r[1], 1/r[2], 1/r[3]])*r[0]*100; b = np.zeros(2); print(x, s)
        for u, c, l in zip(s, (COB, ACC, MOR), (T('Coulomb', 'Coulomb'), T('fonon', 'phonon'), T('yüzey pürüzü', 'surface roughness'))): a.bar([0, 1], u, bottom=b, color=c, width=.55, label=l); b += u
        a.set_title(dec(x) + ' K', fontsize=11.5); fmt(a); a.set_xticks([0, 1]); a.set_xticklabels([T('zayıf\nevirtim', 'weak\ninversion'), T('güçlü\nevirtim', 'strong\ninversion')])
    ax[0].set_ylabel(T('direncin payı (%)', 'share of resistance (%)')); ax[1].legend(frameon=False, loc='upper left', bbox_to_anchor=(1, 1)); out(fig, 'k4-30-pay')
