"""P6-38 şekilleri: simetrik yük devresi, I-V eğrisi ve eğimi. beta 200 uA/V^2, |Vtp| 0,45 V, VDD-Vctrl 1,2 V."""
from ortak import *
from p6_36 import pmos
B, VT = 200e-6, .45


def idp(vsg, vsd): vo = np.maximum(vsg - VT, 0); return np.where(vsd < vo, B*(vo*vsd - vsd**2/2), B/2*vo**2)


def sim(v, vc): return idp(vc, v) + idp(v, v)


if __name__ == '__main__':
    fig, a = canvas(4.4, 3.6, 50, 40); L = lambda *p: arr(a, *p, ok=False); L((10, 36), (42, 36)); txt(a, 26, 38.5, '$V_{DD}$'); L((18, 36), (18, 28)); pmos(a, 18, 24); L((18, 20), (18, 12), (34, 12)); L((34, 36), (34, 28)); pmos(a, 34, 24, s=1); L((34, 20), (34, 12)); L((29, 24), (27, 24), (27, 15), (34, 15)); dot(a, 34, 15); txt(a, 12, 24, '$V_{ctrl}$', ha='right'); txt(a, 19.5, 24, '$M_{1}$', ha='left', fs=10); txt(a, 35.5, 24, '$M_{2}$', ha='left', fs=10); L((26, 12), (26, 7)); arr(a, (26, 12), (26, 4)); dot(a, 26, 12); txt(a, 28, 6, '$I_R$', ACC, ha='left'); arr(a, (44, 13), (44, 35), c=COB); txt(a, 45.5, 24, '$V_R$', COB, ha='left'); out(fig, 'p6-38-yuk', False)
    v = np.linspace(0, 1.4, 1401); vc = 1.2; I = sim(v, vc); J = idp(vc, v); Ib = float(sim(np.array(vc), vc)); print('Ib uA', Ib*1e6, 'orta', float(sim(np.array(vc/2), vc))*1e6, 'egim orta uS', B*(vc - 2*VT)*1e6, 'uc', B*(vc - VT)*1e6)
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.9)); ax[0].plot(v, I*1e6, color=COB, lw=2.4, label=T('simetrik yük', 'symmetric load')); ax[0].plot(v, J*1e6, color=GR, lw=1.8, label=T('yalnız $M_1$', '$M_1$ only')); m = np.array([.25, .95]); ax[0].plot(m, sim(m, vc)*1e6, 'o', color=ACC, ms=7); ax[0].plot([.6], [Ib/2*1e6], 's', color=BK, ms=6); ax[0].legend(frameon=False); ax[0].set_ylabel('$I_R$ (µA)'); g = np.gradient(I, v); h = np.gradient(J, v); ax[1].plot(v, g*1e6, color=COB, lw=2.4); ax[1].plot(v, h*1e6, color=GR, lw=1.8); ax[1].plot(m, np.interp(m, v, g)*1e6, 'o', color=ACC, ms=7); ax[1].axvline(.6, color=GR, ls='--', lw=1); ax[1].set_ylabel(T('eğim $1/R$ (µS)', 'slope $1/R$ (µS)')); [q.set_xlabel('$V_R$ (V)') for q in ax]; ax[1].set_ylim(0, 170); fmt(*ax); out(fig, 'p6-38-egri')
    # besleme gürültüsünün fark işaretine sızması: dI = g(V1) - g(V2), dallardaki akımlar Ib/2 -+ dI
    for d in (.1, .25, .4):
        w1, w2 = np.interp([Ib*(.5 - d), Ib*(.5 + d)], I, v); g1, g2 = np.interp([w1, w2], v, g); s = (1 - 2*d, 1 + 2*d); Jm = float(J.max()); u1, u2 = np.interp([Jm/2*.9*s[0], Jm/2*.9*s[1]], J[v <= vc - VT], v[v <= vc - VT]); h1, h2 = np.interp([u1, u2], v, h); print('dI/Ib', d, 'simetrik V', w1, w2, 'g', g1*1e6, g2*1e6, 'fark/ort', (g1 - g2)/(g1 + g2)*2, '| M1 V', u1, u2, 'g', h1*1e6, h2*1e6, 'fark/ort', (h1 - h2)/(h1 + h2)*2)
