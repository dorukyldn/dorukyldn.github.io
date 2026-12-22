"""P4-30 şekilleri: erken/geç bakışımsızlığı, UP/DN akım uyumsuzluğunda kilit kayması, uyumsuzluk ve sızıntı çıkıntıları."""
from ortak import *
from p4_25 import cp
from p4_27 import FR, KV, I, IL, Z


def cikinti(d, tov, C2=42.7e-12, k=1):
    """IUP = (1+d) IDN. DN dt önce açılır, sonra ikisi tov boyunca. Akımın k. harmoniğinden çıkıntı (dBc)."""
    dt = d*tov; f = k*FR; w = 2*np.pi*f; P = lambda a, b: (np.exp(-1j*w*a) - np.exp(-1j*w*b))/(1j*w); q = -I*P(0, dt) + d*I*P(dt, dt + tov); return dt, 20*np.log10(KV*2*FR*abs(q)*abs(Z(f, C2))/(2*f))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.7), sharey=True)
    for a, r in zip(ax, (.02, .1)):
        K = 2*np.pi*r
        for s, c, l in ((1, COB, T('V geç', 'V late')), (-1, ACC, T('V erken', 'V early'))): _, E = cp(K, K/1e4, 9 if r > .05 else 25, 0., s*.05); y = E*s/.05 if s > 0 else np.r_[1, E*s/.05][:-1]; a.plot(y, 'o-', color=c, ms=4, lw=1.7, label=l); print(r, s, 'oran', E[1]/E[0], '1/(1+K)', 1/(1 + K), '1-K', 1 - K)
        a.set_title('$f_u/f_R$ = ' + dec(r), fontsize=11); a.set_xlabel(T('referans çevrimi', 'reference cycle'))
    ax[0].set_ylabel(T('|faz hatası| / başlangıç', '|phase error| / initial')); ax[0].legend(frameon=False); fmt(*ax); out(fig, 'p4-30-yon')
    d, to = .25, .5; dt = d*to; t = np.linspace(-.2, 1, 6000); D = ((t >= 0) & (t < dt + to))*1.; U = ((t >= dt) & (t < dt + to))*1.; i = (1 + d)*U - D; fig, ax = plt.subplots(3, 1, figsize=(8, 4.2), sharex=True)
    for a, y, c, l in zip(ax, (U, D, i), (COB, ACC, BK), ('UP', 'DN', '$i_{cp}/I_{DN}$')): a.plot(t, y, color=c, lw=2); a.set_ylabel(l, rotation=0, labelpad=26, va='center')
    ax[2].fill_between(t, 0, i, where=i > 0, color=COB, alpha=.25); ax[2].fill_between(t, 0, i, where=i < 0, color=ACC, alpha=.25); ax[2].text(dt + to/2, .45, T('eşit alanlar', 'equal areas'), ha='center', fontsize=10); ax[2].axhline(0, color=GR, lw=.7); ax[2].set_xlabel(T('zaman (ns)', 'time (ns)')); fmt(*ax); out(fig, 'p4-30-kayma')
    to = np.logspace(-10, -8, 60); fig, a = plt.subplots(figsize=(8, 3.9)); 
    for d, c in ((.02, GR), (.05, COB), (.2, ACC)): a.semilogx(to*1e9, [cikinti(d, x)[1] for x in to], color=c, lw=2.2, label=T('uyumsuzluk %', 'mismatch ') + dec(round(d*100)) + ('' if LANG == 'tr' else '%'))
    s = 20*np.log10(KV*2*IL*abs(Z(FR, 42.7e-12))/(2*FR)); a.axhline(s, color=BK, ls='--', lw=1.3); a.text(.11, s + 2, T('10 nA sızıntı', '10 nA leakage'), fontsize=10); a.set_xlabel(T('UP–DN örtüşmesi (ns)', 'UP–DN overlap (ns)')); a.set_ylabel(T('$f_R$ çıkıntısı (dBc)', 'spur at $f_R$ (dBc)')); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'p4-30-cikinti')
    for d in (.02, .05, .2):
        for x in (.2e-9, 1e-9, 5e-9): print(d, x, cikinti(d, x), 'derece', 360*d*x*FR)
