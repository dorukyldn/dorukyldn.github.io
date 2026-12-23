"""K1-05 şekilleri: sürüklenme hızı, eğrilik ve etkin kütle, k uzayında kayma, doğrudan ve dolaylı bant aralığı."""
from k1_04 import *


def hiz(E, mu, vs, b): return mu*E/(1 + (mu*E/vs)**b)**(1/b)


if __name__ == '__main__':
    # 1) sürüklenme hızı (E: V/cm, hız cm/s)
    E = np.logspace(1, 5.3, 300); fig, a = plt.subplots(figsize=(8.4, 4.1))
    for mu, vs, b, c, l in ((1400, 1.03e7, 1.3, ACC, '300 K'), (2e4, 1.26e7, 1., COB, '77 K')): a.loglog(E, hiz(E, mu, vs, b), color=c, lw=2.2, label=l); a.loglog(E, mu*E, color=c, lw=1, ls=':'); print(l, 'Ec', vs/mu, hiz(1e3, mu, vs, b), hiz(1e4, mu, vs, b))
    a.set_ylim(1e4, 3e7); a.set_xlim(10, 2e5); a.set_xlabel(T('elektrik alanı (V/cm)', 'electric field (V/cm)')); a.set_ylabel(T('sürüklenme hızı (cm/s)', 'drift velocity (cm/s)')); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'k1-05-hiz')
    # 2) eğrilik
    kk = np.linspace(-.8, .8, 400); fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]
    for m, c in ((.067, ACC), (.26, COB), (1, GR)): e = (hb*kk*1e9)**2/(2*m*m0)/q*1e3; a.plot(kk, e, color=c, lw=2.2, label=f'$m^*$ = {dec(m)} $m_0$')
    a.set_ylim(0, 150); a.set_xlabel('$k$ (nm$^{-1}$)'); a.set_ylabel(T('enerji (meV)', 'energy (meV)')); a.legend(frameon=False, fontsize=10, loc='upper center'); fmt(a)
    # 3) k uzayında kayma
    a = ax[1]; m = .26; e = lambda u: (hb*u*1e9)**2/(2*m*m0)/q*1e3; a.plot(kk, e(kk), color=GR, lw=1.6); s = .06; u = np.linspace(-.36, .36, 13); a.plot(u + s, e(u + s), 'o', color=COB, ms=6, label=T('alan varken', 'with a field')); a.plot(u, e(u) - 9, 'o', mfc='none', mec=ACC, ms=5, label=T('alan yokken', 'without a field'))
    a.set_ylim(-14, 95); a.set_xlabel('$k$ (nm$^{-1}$)'); a.legend(frameon=False, fontsize=10, loc='upper center'); fmt(a); out(fig, 'k1-05-kutle')
    # 4) doğrudan ve dolaylı
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 4), sharey=True); x = np.linspace(-1, 1, 500); V = -.9*x**2*(1 - .35*x**2)
    for i, (a, C, l) in enumerate(zip(ax, (1.42 + 2.2*x**2*(1 - .45*x**2), 1.12 + 2.3*np.minimum((x - .72)**2, (x + .72)**2)*1.35), (T('doğrudan: k aynı', 'direct: same k'), T('dolaylı: k değişir', 'indirect: k changes')))):
        if i: C = 1.12 + 3.1*(x**2 - .72**2)**2*1.6
        a.plot(x, C, color=ACC, lw=2.4); a.plot(x, V, color=COB, lw=2.4); xc = .72*i; j = np.argmin(abs(x - xc)); a.plot([xc], [C[j]], 'o', color=ACC, ms=8); a.plot([0], [0], 'o', mfc='none', mec=COB, ms=9, mew=2)
        if i: a.annotate('', (0.0, 1.12), (.68, 1.12), arrowprops=dict(arrowstyle='->', color=GR, lw=1.4)); a.text(.33, .9, T('fonon', 'phonon'), color=GR, ha='center', fontsize=10)
        a.annotate('', (0, .08), (0, (1.12 if i else 1.36)), arrowprops=dict(arrowstyle='->', color=BK, lw=1.4)); a.text(.05, .45, T('foton', 'photon'), fontsize=10); a.set_title(l, fontsize=11.5); a.set_xticks([0]); a.set_xlabel('$k$'); a.set_ylim(-.7, 2.7); a.yaxis.set_major_formatter(FMT); [a.spines[s].set_visible(False) for s in ('top', 'right')]
    ax[0].set_ylabel(T('enerji (eV)', 'energy (eV)')); out(fig, 'k1-05-aralik')
    ta = .14*.26*m0/q; vt = np.sqrt(3*k*300/(.26*m0)); print('τ', ta, 'vth', vt, 'mfp nm', ta*vt*1e9, 'vd 1kV/cm', .14*1e5, 'oran', .14*1e5/vt, 'J', q*1e22*.14*1e5/1e4, 'Δk 1/nm', .26*m0*.14*1e5/hb/1e9, 'foton k', 1.42*q/(hb*2.998e8)/1e9, 'bölge', np.pi/.543)
