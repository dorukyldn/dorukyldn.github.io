"""P6-42 şekilleri: geri besleme dirençli ve yığılmış (kaskod) öz kutuplu tampon. Evirici modeli p6_39, halka 1,2 V beslemeli; ilk tampon eviricisi halkadakiyle aynı boyda."""
from ortak import *
from p4_24 import gnd, res, cap
from p6_36 import nmos, pmos
from p6_39 import frek, idm, evir, C0, VDD
GM, GD = 490.5e-6, 10.1e-6


def zin(f, Rf, w=1., Cy=C0):
    """Geri besleme dirençli eviricinin giriş empedansı (Cp hariç)."""
    zo = 1/(w*GD + 2j*np.pi*f*Cy); return (Rf + zo)/(1 + w*GM*zo)


def koş(Rf, w, Cp, vh=1.2, Cac=20e-15, T=4e-9, dt=5e-14):
    """Rf dizisi (0: savak kapıya kısa devre). w: öz kutuplu eviricinin eşdeğer genişliği."""
    m = len(Rf); x = np.zeros((m, 3)); x[:, 1] = vh; vx = np.full(m, .9); vy = vx.copy(); K = int(T/dt); X = np.zeros((3, K, m)); D = (C0 + Cac)*(Cac + Cp) - Cac**2; ks = Rf == 0; G = np.where(ks, 0, 1/np.where(ks, 1, Rf))
    for k in range(K):
        i = evir(np.roll(x, 1, 1), x, vh); ix = np.where(ks, w*evir(vx, vx, VDD), (vy - vx)*G); da = ((Cac + Cp)*i[:, 0] + Cac*ix)/D; dx = (Cac*i[:, 0] + (C0 + Cac)*ix)/D
        vy = np.where(ks, vx, vy + dt*(w*evir(vx, vy, VDD) - (vy - vx)*G)/C0); x[:, 1:] += dt*i[:, 1:]/C0; x[:, 0] += dt*da; vx = vx + dt*dx; X[:, k] = x[:, 0], vx, vy
    return np.arange(K)*dt, X


if __name__ == '__main__':
    f = np.logspace(6, 10.7, 300); fig, a = plt.subplots(figsize=(8, 3.9)); a.axhline(1/(GM + GD)/1e3, color=GR, lw=2, label=T('kısa devre (1/$g_m$)', 'shorted (1/$g_m$)'))
    for R, c in ((20e3, ACC), (100e3, COB)): a.loglog(f, abs(zin(f, R))/1e3, color=c, lw=2.2, label='$R_f$ = ' + dec(R/1e3) + ' kΩ'); print(R, [round(abs(zin(q, R))/1e3, 1) for q in (1e6, 1e8, 1e9, 2.1e9, 1e10)])
    a.axvline(2.1e9, color=GR, ls='--', lw=1); a.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); a.set_ylabel(T('giriş empedansı (kΩ)', 'input impedance (kΩ)')); a.legend(frameon=False); fmt(a); out(fig, 'p6-42-empedans'); print('kisa', 1/(GM + GD), 'akim uA', idm(.9, .9)*1e6)
    for ad, R, w, Cp in (('w=1 Cp5', np.array([0, 20e3, 100e3]), 1., 5e-15), ('yigin w=.5 Cp10', np.array([0.]), .5, 10e-15), ('3 yigin', np.array([0.]), 1/3, 15e-15)):
        t, X = koş(R, w, Cp); h = len(t)//2; print(ad, [(float(r), round(frek(t, X[0][:, i], .6)/1e9, 3), 'Vx', round(np.ptp(X[1][h:, i]), 3), 'Vy', round(np.ptp(X[2][h:, i]), 3), 'Isup uA', round(float((w*idm(VDD - X[1][h:, i], VDD - X[2][h:, i])).mean()*1e6), 1)) for i, r in enumerate(R)])
    fig, a = canvas(8.8, 3.7, 100, 42); L = lambda *p: arr(a, *p, ok=False)
    def uc(x, t): L((x - 4, 38), (x + 4, 38)); txt(a, x + 9, 38, '$V_{DD}$', fs=9.5); txt(a, x, 0.5, t, fs=9.5)
    def cb(x0, x1, y): [a.plot([q, q], [y - 2.6, y + 2.6], color=BK, lw=1.8) for q in (x0, x0 + 1.3)]; L((x0 - 4, y), (x0, y)); L((x0 + 1.3, y), (x1, y))
    # kısa devre
    x = 20; uc(x, T('kısa devre', 'shorted')); L((x, 38), (x, 31)); pmos(a, x, 27); L((x, 23), (x, 19)); nmos(a, x, 15); L((x, 11), (x, 6)); gnd(a, x, 6); L((15, 27), (15, 15)); cb(8, 15, 21); L((15, 21), (20, 21)); dot(a, 15, 21, ACC); dot(a, 20, 21)
    x = 53; uc(x, T('dirençle', 'with a resistor')); L((x, 38), (x, 31)); pmos(a, x, 27); L((x, 23), (x, 19)); nmos(a, x, 15); L((x, 11), (x, 6)); gnd(a, x, 6); L((48, 27), (48, 15)); cb(38, 48, 21); dot(a, 48, 21, ACC); dot(a, 53, 21); L((53, 21), (62, 21)); L((45, 21), (45, 34), (47.5, 34)); dot(a, 45, 21); a.add_patch(plt.Rectangle((47.5, 32.9), 7, 2.2, fc='white', ec=ACC, lw=1.6, zorder=4)); L((54.5, 34), (59, 34), (59, 21)); dot(a, 59, 21); txt(a, 62, 32, '$R_f$', ACC, zorder=5)
    x = 86; uc(x, T('yığılmış', 'stacked')); L((x, 38), (x, 37))
    for y, g in ((33, pmos), (25, pmos), (17, nmos), (9, nmos)): g(a, x, y)
    L((x, 5), (x, 4)); gnd(a, x, 4); L((81, 33), (81, 9)); cb(72, 81, 21); L((81, 21), (86, 21)); dot(a, 81, 21, ACC); dot(a, 86, 21); out(fig, 'p6-42-devre', False)
