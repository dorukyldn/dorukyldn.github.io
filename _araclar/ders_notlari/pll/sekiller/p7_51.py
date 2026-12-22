"""P7-51 şekilleri: kaynaktan anahtarlanan yük pompası, anahtar genişliğinin gerilim aralığına ve yük hatasına etkisi. VDD 1,8 V, ICP 100 uA, Vt 0,45 V, akım kaynağı aşım gerilimi 0,2 V; anahtar beta = 1,67 mA/V^2 her 1 um (PMOS yarısı), Cgs 1 fF/um, Cgd ve Cdb 0,3 + 0,7 fF/um."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
VDD, VT, I0, OV = 1.8, .45, 100e-6, .2


def mos(vg, vd, vs, b, lam=.05):
    lo, hi = np.minimum(vd, vs), np.maximum(vd, vs); ov = np.maximum(vg - lo - VT, 0); d = np.minimum(hi - lo, ov); return np.sign(vd - vs)*b*(ov*d - d*d/2)*(1 + lam*(hi - lo))


def dusum(W, kp=1.):
    """Anahtarın ICP'deki gerilim düşümü."""
    b = 1.67e-3*W*kp; ov = VDD - VT; return ov - np.sqrt(ov*ov - 2*I0/b)


def kol(W, vc=.9, kp=1., Ws=6., ton=200e-12, son=900e-12, dt=2e-14, rampa=20e-12):
    """Bir kolun (NMOS dilinde) sabit vc'deki çıkışa verdiği akım. kp: hareketlilik oranı; PMOS için genişlikler 1/kp katı. Döner: t, i, fazla yük (C)."""
    W, Ws = W/kp, Ws/kp; bsw = 1.67e-3*W*kp; bs = 2*I0/OV**2; vsw = dusum(W*1., kp); vb = VT + OV + vsw; Cx = (1 + .7 + .3)*Ws*1e-15 + (.3 + .7)*W*1e-15; Cf = .3e-15*W; Cgo = .3e-15*Ws; vx = vb - VT; g0 = 0.; n = int(son/dt); I = np.zeros(n)
    for k in range(n):
        t = k*dt; g = VDD*(min(max(t/rampa, 0), 1) - min(max((t - ton)/rampa, 0), 1)); i1 = mos(vb, vc, vx, bs, .05); i2 = mos(g, vx, 0., bsw); vx += (dt*(i1 - i2) + Cf*(g - g0))/(Cx + Cf); g0 = g; I[k] = i1
    ref = mos(vb, vc, vsw, bs, .05); t = np.arange(n)*dt; return t, I, I.sum()*dt - ref*ton, Cx, vb


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.9, 108, 58); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); L((8, 54), (96, 54)); txt(a, 100, 54, '$V_{DD}$')
    def kolu(x, ad, g0, g1): L((x, 54), (x, 52)); pmos(a, x, 48, c=ACC); pmos(a, x, 38); L((x, 44), (x, 42)); txt(a, x - 5.8, 48, g0, ACC, ha='right'); (txt(a, x - 5.8, 38, g1, ha='right') if g1 else None)
    kolu(18, '', '0', None); L((18, 34), (18, 17)); txt(a, 23, 14, '$I_{CP}$', ha='left'); a.add_patch(plt.Circle((18, 14), 3, fc='none', ec=BK, lw=1.5)); arr(a, (18, 16), (18, 12)); L((18, 11), (18, 6)); gnd(a, 18, 6); dot(a, 18, 32); L((13, 38), (9, 38), (9, 32), (18, 32)); L((18, 32), (30, 32), (30, 38)); dot(a, 30, 38)
    L((30, 38), (43, 38)); kolu(48, '', '0', None); L((48, 34), (48, 26)); nmos(a, 48, 22); nmos(a, 48, 12, c=ACC); L((48, 18), (48, 16)); L((48, 8), (48, 6)); gnd(a, 48, 6); txt(a, 42.2, 12, '$V_{DD}$', ACC, ha='right'); dot(a, 48, 30); L((48, 30), (39, 30), (39, 22), (43, 22)); dot(a, 48, 28); L((48, 28), (62, 28), (62, 22)); txt(a, 66, 22.0, '$V_{bn}$', ha='left'); L((62, 22), (65, 22))
    kolu(86, '', r'$\overline{UP}$', '$V_{bp}$'); L((86, 34), (86, 26)); nmos(a, 86, 22); nmos(a, 86, 12, c=ACC); L((86, 18), (86, 16)); L((86, 8), (86, 6)); gnd(a, 86, 6); txt(a, 80.2, 12, 'DN', ACC, ha='right'); txt(a, 80.2, 22, '$V_{bn}$', ha='right'); dot(a, 86, 30); arr(a, (86, 30), (97, 30)); txt(a, 102, 30, '$V_{ctrl}$'); txt(a, 88, 43, '$V_y$', GR, ha='left'); txt(a, 88, 17, '$V_x$', GR, ha='left'); txt(a, 33, 1, T('kutuplama kopyası', 'bias replica')); txt(a, 86, 1, T('yük pompası', 'charge pump')); out(fig, 'p7-51-devre', False)
    W = np.geomspace(.5, 40, 25); fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8)); lo = dusum(W) + OV; hi = VDD - lo; ax[0].fill_between(W, lo, hi, color=COB, alpha=.2, lw=0); ax[0].plot(W, lo, color=COB, lw=2); ax[0].plot(W, hi, color=COB, lw=2); ax[0].text(4, .9, T('akım kaynakları\ndoyumda', 'current sources\nsaturated'), ha='center', va='center', color=COB); ax[0].set_xscale('log'); ax[0].set_ylim(0, 1.8); ax[0].set_ylabel('$V_{ctrl}$ (V)'); ax[0].set_xlabel(T('NMOS anahtar genişliği (µm)', 'NMOS switch width (µm)'))
    q = np.array([[kol(w)[2], kol(w, kp=.5)[2]] for w in W])*1e15; ax[1].plot(W, q[:, 0], color=ACC, lw=2, label='DN'); ax[1].plot(W, q[:, 1], color=COB, lw=2, label='UP'); ax[1].set_xscale('log'); ax[1].legend(frameon=False); ax[1].set_ylabel(T('fazladan yük (fC)', 'extra charge (fC)')); ax[1].set_xlabel(T('NMOS anahtar genişliği (µm)', 'NMOS switch width (µm)'))
    from matplotlib.ticker import FixedLocator, NullLocator
    for x in ax: x.xaxis.set_major_locator(FixedLocator([.5, 2, 10, 40])); x.xaxis.set_minor_locator(NullLocator()); x.xaxis.set_major_formatter(FMT)
    fmt(*ax); out(fig, 'p7-51-boyut')
    fig, a = plt.subplots(figsize=(8.4, 3.6))
    for w, c in ((1, COB), (10, ACC)): t, i, dq, cx, vb = kol(w); a.plot(t*1e12, i*1e6, color=c, lw=2, label=dec(w) + ' µm')
    a.axhline(100, color=GR, ls='--', lw=1); a.set_xlabel(T('zaman (ps)', 'time (ps)')); a.set_ylabel(T('DN akımı (µA)', 'DN current (µA)')); a.legend(frameon=False, title=T('anahtar', 'switch')); a.set_xlim(0, 600); fmt(a); out(fig, 'p7-51-akim')
    for w in (1, 10): u, d = kol(w, kp=.5), kol(w); print(w, 'dusum mV', dusum(w)*1e3, 'aralik', dusum(w) + OV, VDD - OV - dusum(w), 'fazla fC DN UP', d[2]*1e15, u[2]*1e15, 'fark', (u[2] - d[2])*1e15, 'ps', (u[2] - d[2])/I0*1e12, 'Cx fF', d[3]*1e15, u[3]*1e15, 'tahmin', d[3]*1e15*(d[4] - VT - dusum(w)))
