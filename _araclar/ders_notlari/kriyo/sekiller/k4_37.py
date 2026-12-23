"""K4-37 şekilleri: geçiş iletkenliğinin üç bölgesi ve gm/ID (Ns'ye bağlı hareketlilik modeli)."""
from k4_36 import *
from k4_30 import mob


def kanal(vg, T, vt, cox=17.3e-3, n=1.3, vds=.05):
    """W/L = 1 başına doğrusal bölge akımı (A) ve gm (S)."""
    U = np.sqrt((k*T/q)**2 + .0035**2); Ns = 2*n*cox*U/q*np.log1p(np.exp((vg - vt)/(2*n*U))); mu = np.array([mob(max(x*1e-4, 1e8), T)[0] if isinstance(mob(1e12, T), tuple) else mob(max(x*1e-4, 1e8), T) for x in Ns])*1e-4; I = q*Ns*mu*vds; return I, np.gradient(I, vg)


if __name__ == '__main__':
    vg = np.linspace(0, 1.6, 1200); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1))
    for x, vt, c in ((300, .35, ACC), (77, .44, GR), (4.2, .47, COB)):
        I, g = kanal(vg, x, vt); ax[0].plot(vg, I*1e6, color=c, lw=2.3, label=dec(x) + ' K'); ax[1].plot(vg, g*1e6, color=c, lw=2.3); i = g.argmax(); print(x, 'gm tepe µS', g[i]*1e6, '@', vg[i], 'gm(1.2)', np.interp(1.2, vg, g)*1e6, 'gm(1.6)', g[-2]*1e6, 'gm(.35)', np.interp(.35, vg, g)*1e6, 'I tepe', vg[I.argmax()])
    ax[0].set_ylabel(T('$I_D$ (µA, $W/L=1$)', '$I_D$ (µA, $W/L=1$)')); ax[1].set_ylabel(T('$g_m$ (µS, $W/L=1$)', '$g_m$ (µS, $W/L=1$)')); ax[0].legend(frameon=False)
    for a in ax: a.set_xlabel('$V_{GS}$ (V)'); a.axhline(0, color=BK, lw=.8); fmt(a)
    m = ax[1].get_ylim()[1]
    for v in (.4, .72): ax[1].axvline(v, color=BK, lw=.9, ls=':')
    for v, s in ((.2, '1'), (.56, '2'), (1.2, '3')): ax[1].text(v, m*.94, s, ha='center', fontsize=12)
    fig.tight_layout(); out(fig, 'k4-37-gm')
    fig, a = plt.subplots(figsize=(7.6, 4.1)); v2 = np.linspace(-.1, 1.4, 3000)
    for x, vt, c in ((300, .35, ACC), (77, .44, GR), (4.2, .47, COB)): I, g = kanal(v2, x, vt); r = g/I; m = (I > 1e-12) & (r > .8); a.loglog(I[m]*1e6, r[m], color=c, lw=2.3, label=dec(x) + ' K'); o = np.argsort(I[:v2.size//1]); print(x, 'gm/ID en çok', r[m].max(), [(y, round(float(np.interp(y*1e-6, I[o], r[o])), 1)) for y in (.001, .01, .1, 1, 3)])
    fmt(a); a.set_xlabel(T('$I_D$ (µA, $W/L=1$)', '$I_D$ (µA, $W/L=1$)')); a.set_ylabel(T('$g_m/I_D$ (1/V)', '$g_m/I_D$ (1/V)')); a.set_ylim(1, 400); a.set_yticks([1, 10, 100]); a.set_yticklabels(['1', '10', '100']); a.set_xticks([1e-6, 1e-4, 1e-2, 1]); a.set_xticklabels(['1 pA', '100 pA', '10 nA', '1 µA']); a.legend(frameon=False); out(fig, 'k4-37-gmid')
