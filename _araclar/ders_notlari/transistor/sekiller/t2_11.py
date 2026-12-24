"""T2-11 şekilleri: IMPATT yapısı ve alanı, dalga biçimleri, iki gecikmenin ürettiği güç."""
from t2_10 import *


def impatt(inj, tr, m=.5, w=0.):
    """Dış akım, 'inj' açısında doğan ve 'tr' boyunca süren blok (derece); RF verimi = -P_rf/P_dc, m = V1/Vdc."""
    a, b = np.radians(inj), np.radians(inj + tr); return m*(np.cos(b) - np.cos(a))/(b - a)


if __name__ == '__main__':
    fig, ax = plt.subplots(3, 1, figsize=(7.6, 5.6), sharex=True, gridspec_kw=dict(height_ratios=(.55, 1, 1))); a = ax[0]; a.axis('off')
    for x0, x1, c, l in ((-.6, 0, COB, 'n⁺'), (0, .8, ACC, 'p'), (.8, 5, GR, T('i (katkısız)', 'i (undoped)')), (5, 5.6, MOR, 'p⁺')): a.add_patch(plt.Rectangle((x0, 0), x1 - x0, 1, fc=c, alpha=.25, lw=0)); a.text((x0 + x1)/2, .5, l, ha='center', va='center', fontsize=11)
    a.text(.4, 1.12, T('çığ', 'avalanche'), ha='center', color=ACC, fontsize=10.5); a.text(2.9, 1.12, T('sürüklenme', 'drift'), ha='center', color=GR, fontsize=10.5); a.set_ylim(0, 1.45); x = np.array([-.6, 0, 0, .8, 5, 5, 5.6]); E = np.array([0, 0, 450, 180, 180, 0, 0]); ax[1].plot(x, E, color=COB, lw=2.3); ax[1].set_ylabel(T('alan (kV/cm)', 'field (kV/cm)')); ax[1].axhline(350, color=ACC, ls='--', lw=1.3); ax[1].text(5.6, 365, T('çığ eşiği', 'avalanche threshold'), color=ACC, ha='right', fontsize=10.5)
    xs = np.linspace(-.6, 5.6, 600); F = np.interp(xs, [-.6, -1e-3, 0, .8, 5, 5.001, 5.6], [0, 0, 450, 180, 180, 0, 0]); V = np.cumsum(F)*(xs[1] - xs[0])*.1; a = ax[2]; a.plot(xs, V, color=COB, lw=2.2, label='Ec'); a.plot(xs, V - 1.1, color=ACC, lw=2.2, label='Ev'); a.annotate('', (4.2, V[460] - 8), (1.2, V[190] - 8), arrowprops=dict(arrowstyle='-|>', color=ACC)); a.text(3.1, V[330] - 24, T('delikler sürüklenir', 'holes drift'), color=ACC, ha='center', fontsize=10.5); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); a.set_xlabel(T('konum (µm)', 'position (µm)')); fmt(ax[1], a); out(fig, 't2-11-yapi'); print('Vdc', V[-1])
    fig, ax = plt.subplots(3, 1, figsize=(7.6, 5), sharex=True); th = np.linspace(0, 720, 2000); ax[0].plot(th, np.sin(np.radians(th)), color=BK, lw=2); ax[0].axhline(0, color=GR, lw=.8)
    n = np.exp(9*(-np.cos(np.radians(th)))) ; ax[1].fill_between(th, 0, n/n.max(), color=ACC, alpha=.35, lw=0); ax[1].plot(th, n/n.max(), color=ACC, lw=2); ax[2].fill_between(th, 0, ((th % 360) > 180)*1., color=COB, alpha=.25, lw=0, step='mid'); ax[2].plot(th, ((th % 360) > 180)*1., color=COB, lw=2)
    for a, l in zip(ax, (T('uç gerilimi', 'terminal\nvoltage'), T('çığda doğan\nyük', 'charge born\nin avalanche'), T('dış devre\nakımı', 'external\ncurrent'))): a.set_ylabel(l, fontsize=10.5); a.set_yticks([]); [a.axvline(k, color=GR, lw=.7, ls=':') for k in range(90, 720, 90)]
    ax[2].set_xticks(range(0, 721, 90)); ax[2].set_xlabel(T('faz (derece)', 'phase (degrees)')); fmt(*ax); [a.set_yticks([]) for a in ax]; out(fig, 't2-11-dalga')
    fig, a = plt.subplots(figsize=(7.8, 3.9)); t = np.linspace(5, 355, 300)
    for i, c, l in ((90, GR, T('çığ gecikmesi yok (90°)', 'no avalanche delay (90°)')), (135, MOR, T('kısmi (135°)', 'partial (135°)')), (180, COB, T('tam çığ gecikmesi (180°)', 'full avalanche delay (180°)'))): e = -100*np.array([impatt(i, k) for k in t]); e = 100*np.array([impatt(i, k) for k in t]); a.plot(t, e, color=c, lw=2.2, label=l); j = np.argmax(e); print(i, 'en iyi gecis', t[j], 'verim', e[j], '180 de', 100*impatt(i, 180))
    a.axhline(0, color=GR, lw=.8); a.set_xlabel(T('geçiş açısı (derece)', 'transit angle (degrees)')); a.set_ylabel(T('RF verimi (%)', 'RF efficiency (%)')); a.set_xticks(range(0, 361, 90)); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 't2-11-verim')
