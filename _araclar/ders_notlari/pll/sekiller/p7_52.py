"""P7-52 şekilleri: savaktan anahtarlanan yük pompası ve kaynaktan anahtarlananla akım karşılaştırması. Modeller p7_51 ile aynı; Vctrl sabit."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
from p7_51 import mos, kol, dusum, VDD, VT, I0, OV


def dusumD(W):
    """Savak anahtarı: kapı VDD, kaynağı Vx = OV; düşüm Vctrl_min - OV. Triyot."""
    b = 1.67e-3*W; ov = VDD - OV - VT; k = ov*ov - 2*I0/b; return ov - np.sqrt(k) if k > 0 else np.nan


def kold(W, vc=.9, Ws=6., ton=200e-12, son=900e-12, dt=2e-14, rampa=20e-12, vx0=0.):
    """DN kolu, savak anahtarlı. Döner t, çıkıştan çekilen akım (kapı kuplajı dahil), fazladan yük, Vx."""
    bsw, bs = 1.67e-3*W, 2*I0/OV**2; Cx = (.3 + .7)*Ws*1e-15 + .7e-15*W; Cgs, Cgd = 1e-15*W, .3e-15*W; vx, g0 = vx0, 0.; n = int(son/dt); I, X = np.zeros(n), np.zeros(n)
    for k in range(n):
        t = k*dt; g = VDD*(min(max(t/rampa, 0), 1) - min(max((t - ton)/rampa, 0), 1)); dg = g - g0; g0 = g; i1 = mos(g, vc, vx, bsw); i2 = mos(VT + OV, vx, 0., bs); vx += (dt*(i1 - i2) + Cgs*dg)/(Cx + Cgs); I[k] = i1 - Cgd*dg/dt; X[k] = vx
    t = np.arange(n)*dt; ref = I0*(1 + .05*OV); return t, I, I.sum()*dt - ref*ton, X


if __name__ == '__main__':
    fig, a = canvas(9, 4.6, 104, 55); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c)
    for x, sav in ((26, 0), (74, 1)):
        L((x - 8, 52), (x + 8, 52)); txt(a, x + 13, 52, '$V_{DD}$'); L((x, 52), (x, 50)); K = [('$V_{bp}$', BK), (r'$\overline{UP}$', ACC), ('DN', ACC), ('$V_{bn}$', BK)]; K = K if sav else [K[1], K[0], K[3], K[2]]
        for (n, c), y, f in zip(K, (46, 36, 20, 10), (pmos, pmos, nmos, nmos)): f(a, x, y, c=c); txt(a, x - 5.8, y, n, c, ha='right')
        L((x, 42), (x, 40)); L((x, 32), (x, 24)); L((x, 16), (x, 14)); L((x, 6), (x, 5)); gnd(a, x, 5); dot(a, x, 28); arr(a, (x, 28), (x + 13, 28)); txt(a, x + 18, 28, '$V_{ctrl}$'); txt(a, x + 2, 41, '$V_y$', GR, ha='left'); txt(a, x + 2, 15, '$V_x$', GR, ha='left'); txt(a, x, 0, T(('kaynaktan', 'savaktan')[sav], ('source switched', 'drain switched')[sav]))
    out(fig, 'p7-52-devre', False)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7)); t, i, q, *_ = kol(2.); ax[0].plot(t*1e12, i*1e6, color=COB, lw=2, label=T('kaynaktan', 'source switched')); print('kaynak W2', q*1e15); t, i, q, X = kold(2.); ax[0].plot(t*1e12, i*1e6, color=ACC, lw=2, label=T('savaktan', 'drain switched')); print('savak W2', q*1e15, 'tepe uA', i.max()*1e6, i.min()*1e6)
    ax[0].axhline(100, color=GR, ls='--', lw=1); ax[0].set_xlim(0, 500); ax[0].set_xlabel(T('zaman (ps)', 'time (ps)')); ax[0].set_ylabel(T('DN akımı (µA)', 'DN current (µA)')); ax[0].legend(frameon=False, fontsize=9.5); V = np.linspace(.35, 1.45, 23)
    for f, c in ((kol, COB), (kold, ACC)): ax[1].plot(V, [f(2., vc=v)[2]*1e15 for v in V], color=c, lw=2)
    ax[1].set_xlabel('$V_{ctrl}$ (V)'); ax[1].set_ylabel(T('fazladan yük (fC)', 'extra charge (fC)')); ax[1].set_ylim(0, None); fmt(*ax); out(fig, 'p7-52-akim')
    print('vc', [(v, round(kol(2., vc=v)[2]*1e15, 2), round(kold(2., vc=v)[2]*1e15, 2)) for v in (.4, .9, 1.4)])
    for w in (.5, 1, 2, 4, 10): print(w, 'dusum mV kaynak', dusum(w)*1e3, 'savak', dusumD(w)*1e3)
