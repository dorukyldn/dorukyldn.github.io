"""P6-46 şekilleri: düzenleyicinin Vctrl ve besleme aktarımları, iki baskın kutup seçimi. Devre p6_45 (PMOS yük, PMOS kaynak)."""
from ortak import *
from p6_45 import yapi, GI, GP, RA, RP, RV
db = lambda q: 20*np.log10(abs(q)); RO = 1/(1/RP + 1/RV); ra = RA/2; T0 = GI*ra*GP*RO
if __name__ == '__main__':
    f = np.logspace(4, 10, 400); print('T0', T0, db(T0), 'alfa', db(RV/(RV + RP))); D = (('$f_a$', COB, 1e-12, .3e-12), ('$f_o$', ACC, 20e-15, 1e-9)); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9)); R = {}
    for i, (n, c, Ca, Co) in enumerate(D):
        fa, fo = 1/(2*np.pi*ra*Ca), 1/(2*np.pi*RO*Co); s = 1j*f; Lg = T0/(1 + s/fa)/(1 + s/fo); k = np.argmin(abs(abs(Lg) - 1)); print(n, 'fa MHz', fa/1e6, 'fo MHz', fo/1e6, 'fu MHz', f[k]/1e6, 'PM', 180 + np.degrees(np.angle(Lg[k])))
        H = np.array([yapi('p', 'p', q, Ca, Co, 0, 1)[0] for q in f]); G = np.array([yapi('p', 'p', q, Ca, Co)[0] for q in f]); E = RV/(RV + RP)*(1 + s/fa)/((1 + s/fa)*(1 + s/fo) + T0); l = T(f'{n} baskın', f'{n} dominant'); ax[0].semilogx(f, db(H), color=c, lw=2.2, label=l); ax[1].semilogx(f, db(G), color=c, lw=2.2, label=l); ax[1].semilogx(f, db(E), ':', color=c, lw=1.3); bw = f[np.nonzero(db(H) > db(H[0]) - 3)[0][-1]]; print('bant MHz', bw/1e6, 'tepe H', db(H).max(), 'PSR DC', db(G[0]), 'formul', db(E[0]), 'tepe', db(G).max(), f[np.argmax(abs(G))]/1e6); R[i] = G
        for q in (1e5, 1e6, 1e7, 1e8): g = abs(yapi('p', 'p', q, Ca, Co)[0]); df = 4.2e9*g*10e-3; print('  %g Hz' % q, db(g), 'df kHz', df/1e3, 'cikinti dBc', 20*np.log10(df/2/q))
    ax[0].set_ylabel(r'$V_{DD,VCO}/V_{ctrl}$ (dB)'); ax[1].set_ylabel(r'$V_{DD,VCO}/v_{dd}$ (dB)'); ax[0].set_ylim(-40, 12); ax[1].set_ylim(-85, -15); ax[1].legend(frameon=False, loc='lower right'); [q.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')) for q in ax]; [q.set_xticks([1e4, 1e6, 1e8, 1e10]) for q in ax]; fmt(*ax); out(fig, 'p6-46-aktarim')
    for g in (.8e-3*RP/(1 + RP/RV),): print('duzenleyicisiz', db(g), 'df 10mV MHz', 4.2e9*g*10e-3/1e6)
