"""T3-19 şekilleri: h21 ve U'dan fT, fmax okuma; kapı boyu küçülürken parazitlerin payı."""
from t3_18 import *


def ftL(L, gm=.3, v=1e7, cgd=.1e-12, cp=.1e-12, R=1., av=20.):
    """Kapı boyu L (µm): iç ve gerçek fT (GHz). gm S/mm, C F/mm, R = Rs + Rd (Ω·mm)."""
    cgs = gm*L*1e-4/v; ic = v/(2*np.pi*L*1e-4); return ic/1e9, gm/(2*np.pi*((cgs + cgd)*(1 + R*gm/av) + cgd*gm*R + cp))/1e9


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); f = np.logspace(0, 2.3, 200); ft, fm = 36., 114.; a = ax[0]; m = f <= 26
    for F0, c, l in ((ft, COB, '$|h_{21}|$'), (fm, ACC, '$U$')): y = 20*np.log10(F0/f); a.plot(f[m], y[m], color=c, lw=2.6, label=l); a.plot(f[~m], y[~m], color=c, lw=1.4, ls='--'); a.plot([F0], [0], 'o', color=c)
    a.text(ft*1.08, 1.2, '$f_T$', color=COB); a.text(fm*1.08, 1.2, '$f_{max}$', color=ACC); a.axvline(26, color=GR, lw=1, ls=':'); a.text(24, 39, T('ölçüm burada biter', 'measurement ends here'), color=GR, ha='right', fontsize=10); a.set_xscale('log'); a.set_ylim(0, 44); a.set_xlim(1, 200); a.legend(frameon=False, loc=(.05, .1)); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('kazanç (dB)', 'gain (dB)'))
    L = np.logspace(np.log10(.03), 0, 80); a = ax[1]; z = np.array([ftL(l) for l in L]); a.plot(L, z[:, 0], color=GR, lw=2, ls='--', label=T('yalnız kapı altı', 'only under the gate')); a.plot(L, z[:, 1], color=COB, lw=2.5, label=T('parazitlerle', 'with parasitics')); a.set_xscale('log'); a.set_yscale('log'); a.legend(frameon=False); a.set_xlabel(T('kapı boyu (µm)', 'gate length (µm)')); a.set_ylabel('$f_T$ (GHz)'); fmt(*ax); a.set_yticks([20, 50, 100, 200, 500]); a.set_yticklabels(['20', '50', '100', '200', '500']); a.yaxis.set_minor_formatter(plt.NullFormatter()); out(fig, 't3-19-ft'); print([(l, [round(float(q), 1) for q in ftL(l)]) for l in (1, .5, .25, .1, .05)], ftL(.05, R=.3)); print('PAE', [(g, 1 - 10**(-g/10)) for g in (3, 6, 10, 15)])
