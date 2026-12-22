"""P7-56 şekilleri: op-amp ile izleyen kutuplama, akım yönlendirmeli yük pompası, akım eşliği ve kutuplama gürültüsü. VDD 1,8 V, 100 uA, Vt 0,45 V, aşım 0,2 V, lambda 0,15."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
VDD, VT, I0, OV, LAM = 1.8, .45, 100e-6, .2, .15
BS = 2*I0/OV**2


def ik(vg, vds, b=BS):
    ov = np.maximum(vg - VT, 0); d = np.minimum(vds, ov); return b*(ov*d - d*d/2)*(1 + LAM*vds)*(vds > 0)


def ikiye(f, a, b):
    """f artan; dizi destekli ikiye bölme."""
    for _ in range(60): m = (a + b)/2; y = f(m) > 0; a, b = np.where(y, a, m), np.where(y, m, b)
    return (a + b)/2


def kask(v, vg1, vg2):
    """Alt kapı vg1, kaskod kapısı vg2, toplam gerilim v: akım."""
    x = ikiye(lambda x: ik(vg1, x) - ik(vg2 - x, v - x), np.zeros_like(v), np.array(v, float)); return ik(vg1, x)


def akimlar(V, tur, A=100.):
    """(IUP, IDN), PMOS ayna simetrik. basit: diyot kutup; kaskod; opamp: NMOS diyot kutup, PMOS kapısı kopya düğümü Vctrl'ye eşitler (kazanç A, denge 0,9 V)."""
    V = np.asarray(V, float); vg = ikiye(lambda g: ik(g, g) - I0, .45, 1.2)
    if tur == 'basit': return ik(vg, VDD - V), ik(vg, V)
    if tur == 'kaskod':
        x0 = OV + .05; g1 = ikiye(lambda g: ik(g, x0) - I0, .45, 1.2); g2 = x0 + ikiye(lambda g: ik(g, .4) - I0, .45, 1.2); return kask(VDD - V, g1, g2), kask(V, g1, g2)
    dn = ik(vg, V)
    def kopya(gp): return ikiye(lambda x: ik(vg, x) - ik(gp, VDD - x), np.zeros_like(V), np.full_like(V, VDD))
    gp = ikiye(lambda g: (g - vg) - A*(V - kopya(g)), np.full_like(V, .3), np.full_like(V, 1.7)); return ik(gp, VDD - V), dn


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.9, 110, 58); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); L((6, 54), (100, 54)); txt(a, 105, 54, '$V_{DD}$')
    def kol(x, g0, g1, c=ACC): L((x, 54), (x, 52)); pmos(a, x, 48, c=c); L((x, 44), (x, 42)); pmos(a, x, 38); L((x, 34), (x, 26)); nmos(a, x, 22); L((x, 18), (x, 16)); nmos(a, x, 12, c=c); L((x, 8), (x, 6)); gnd(a, x, 6); txt(a, x - 5.8, 48, g0, c, ha='right'); txt(a, x - 5.8, 12, g1, c, ha='right')
    a.add_patch(plt.Circle((14, 40), 3, fc='none', ec=BK, lw=1.5)); arr(a, (14, 42), (14, 38)); L((14, 54), (14, 43)); L((14, 37), (14, 26)); nmos(a, 14, 22); L((14, 18), (14, 16)); nmos(a, 14, 12, c=ACC); L((14, 8), (14, 6)); gnd(a, 14, 6); txt(a, 8.2, 12, '$V_{DD}$', ACC, ha='right'); txt(a, 19, 40, '$I_0$', ha='left'); dot(a, 14, 29); L((14, 29), (24, 29), (24, 22)); L((9, 22), (6, 22), (6, 29), (14, 29)); L((24, 22), (35, 22)); txt(a, 29, 24.5, '$V_{bn}$')
    kol(40, '0', ''); txt(a, 34.2, 12, '$V_{DD}$', ACC, ha='right'); kol(88, r'$\overline{UP}$', 'DN'); dot(a, 24, 22); L((24, 22), (24, 2), (76, 2), (76, 22), (83, 22))
    a.add_patch(plt.Polygon([(62, 35), (62, 25), (54, 30)], fill=False, ec=COB, lw=1.7)); txt(a, 60.3, 32.4, '−', COB, fs=11); txt(a, 60.3, 27.4, '+', COB, fs=11)
    # kopya düğümü + girişe, Vctrl − girişe; çıkış Vbp
    dot(a, 40, 30); L((40, 30), (46, 30), (46, 19), (65, 19), (65, 27.4), (62, 27.4), c=COB); L((54, 30), (50, 30), (50, 38.0), c=COB); L((35, 38), (31, 38), (31, 33), (50, 33), c=COB); dot(a, 50, 33, COB); L((50, 38), (83, 38), c=COB); txt(a, 66, 40.4, '$V_{bp}$', COB); dot(a, 88, 32.4); L((88, 32.4), (62, 32.4), c=COB); arr(a, (88, 28), (98, 28)); dot(a, 88, 28); txt(a, 103.5, 28, '$V_{ctrl}$'); txt(a, 39, 1.0, '', GR); out(fig, 'p7-56-izleyen', False)
    fig, a = canvas(7.6, 4.8, 90, 57); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); L((30, 53), (62, 53)); txt(a, 68, 53, '$V_{DD}$'); x = 46; L((x, 53), (x, 51)); pmos(a, x, 47); txt(a, x - 5.8, 47, '$V_{bp}$', ha='right'); L((x, 43), (x, 41)); L((30, 41), (62, 41)); dot(a, x, 41); nmos(a, x, 9); L((x, 5), (x, 4)); gnd(a, x, 4); txt(a, x - 5.8, 9, '$V_{bn}$', ha='right'); L((x, 13), (x, 15)); L((30, 15), (62, 15)); dot(a, x, 15)
    for y, f, l, r in ((37, pmos, 'UP', r'$\overline{UP}$'), (19, nmos, r'$\overline{DN}$', 'DN')): f(a, 30, y, c=ACC); f(a, 62, y, c=ACC); txt(a, 24.2, y, l, ACC, ha='right'); txt(a, 56.2, y, r, ACC, ha='right')
    L((30, 33), (30, 23)); L((62, 33), (62, 23)); dot(a, 30, 28); dot(a, 62, 28); arr(a, (62, 28), (76, 28)); txt(a, 82, 28, '$V_{ctrl}$'); a.add_patch(plt.Polygon([(50, 32), (50, 24), (42, 28)], fill=False, ec=COB, lw=1.7)); L((42, 28), (30, 28), c=COB); L((62, 28), (50, 28), c=COB); txt(a, 47.4, 28, '1', COB); out(fig, 'p7-56-yonlendirme', False)
    V = np.linspace(.1, 1.7, 161); fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8))
    for k, c, n in (('basit', GR, T('basit', 'simple')), ('kaskod', ACC, T('kaskod', 'cascode')), ('opamp', COB, T('izleyen kutup', 'tracking bias'))):
        u, d = akimlar(V, k); ax[0].plot(V, (u - d)/I0*100, color=c, lw=2, label=n); print(k, [(v, round(float((akimlar([v], k)[0] - akimlar([v], k)[1])[0]/I0*100), 2), round(float(akimlar([v], k)[1][0]*1e6), 1)) for v in (.2, .3, .4, .5, .9, 1.3, 1.4, 1.5, 1.6)])
    ax[0].axhline(0, color=BK, lw=.7); ax[0].set_ylim(-25, 25); ax[0].set_xlabel('$V_{ctrl}$ (V)'); ax[0].set_ylabel(T('$(I_{UP}-I_{DN})/I_{CP}$ (%)', '$(I_{UP}-I_{DN})/I_{CP}$ (%)')); ax[0].legend(frameon=False, fontsize=9.5)
    M = np.arange(1, 33); ax[1].plot(M, 10*np.log10(1 + M), color=COB, lw=2.2); ax[1].set_xlabel(T('akım çarpanı M (pompa / kutuplama)', 'current ratio M (pump / bias)')); ax[1].set_ylabel(T('gürültü artışı (dB)', 'noise increase (dB)')); ax[1].set_ylim(0, None); fmt(*ax); out(fig, 'p7-56-eslik'); print([(m, round(10*np.log10(1 + m), 1)) for m in (1, 4, 8, 10, 1000)]); gm = 2*10e-6/OV; print('kutup gm', gm, 'C icin 1 MHz', gm/2/np.pi/1e6*1e12, 'pF')
