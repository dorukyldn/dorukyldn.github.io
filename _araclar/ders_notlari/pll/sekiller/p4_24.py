"""P4-24 şekilleri: gerilim ve akım anahtarlı arayüz, Vc dalgaları, ayrık-sürekli yaklaşımın hatası. Örnek: ICP 100 uA, R 2 kohm, C1 100 pF; VP 1 V, R1 8k, R2 2k."""
from ortak import *


def sw(a, x, y, t, c):
    """Düşey anahtar: (x, y) üst ucu, 5 birim boy."""
    a.plot([x, x - 2.4], [y - 4.6, y - .8], color=c, lw=1.8); dot(a, x, y, c); dot(a, x, y - 4.8, c); txt(a, x - 5.2, y - 2.6, t, c, ha='right')


def gnd(a, x, y):
    for i, w in enumerate((2.2, 1.4, .6)): a.plot([x - w, x + w], [y - i*.8]*2, color=BK, lw=1.5)


def res(a, x, y, h, t, yatay=False):
    if yatay: a.add_patch(plt.Rectangle((x, y - 1.3), h, 2.6, fc='none', ec=BK, lw=1.5)); txt(a, x + h/2, y + 3, t)
    else: a.add_patch(plt.Rectangle((x - 1.3, y - h), 2.6, h, fc='none', ec=BK, lw=1.5)); txt(a, x + 3.6, y - h/2, t, ha='left')


def cap(a, x, y, t):
    for d in (0, 1.3): a.plot([x - 2.6, x + 2.6], [y - d]*2, color=BK, lw=1.8)
    txt(a, x + 3.6, y - .7, t, ha='left')


def src(a, x, y, t):
    a.add_patch(plt.Circle((x, y), 2.8, fc='none', ec=BK, lw=1.5)); arr(a, (x, y + 1.8), (x, y - 1.8)); txt(a, x + 4, y, t, ha='left')


if __name__ == '__main__':
    fig, a = canvas(9, 4.4, 100, 49); L = lambda *p: arr(a, *p, ok=False)
    L((14, 44), (14, 34)); txt(a, 14, 46, '$V_P$'); sw(a, 14, 34, 'UP', COB); L((14, 29.2), (14, 22)); sw(a, 14, 17, 'DN', ACC); L((14, 22), (14, 17)); L((14, 12.2), (14, 5)); gnd(a, 14, 5); L((14, 25), (20, 25)); res(a, 20, 25, 8, '$R_1$', True); L((28, 25), (42, 25)); dot(a, 34, 25); txt(a, 43, 25, '$V_c$', ha='left'); L((34, 25), (34, 22)); res(a, 34, 22, 6, '$R_2$'); L((34, 16), (34, 12)); cap(a, 34, 12, '$C$'); L((34, 10.7), (34, 5)); gnd(a, 34, 5); txt(a, 24, 0, T('gerilimle', 'with voltages'))
    x = 66; L((x, 44), (x, 41.8)); txt(a, x, 46, '$V_{DD}$'); src(a, x, 39, '$I_{CP}$'); L((x, 36.2), (x, 34)); sw(a, x, 34, 'UP', COB); L((x, 29.2), (x, 20)); sw(a, x, 20, 'DN', ACC); L((x, 15.2), (x, 12.8)); src(a, x, 10, '$I_{CP}$'); L((x, 7.2), (x, 5)); gnd(a, x, 5); L((x, 25), (92, 25)); dot(a, x, 25); dot(a, 85, 25); txt(a, 93, 25, '$V_c$', ha='left'); L((85, 25), (85, 22)); res(a, 85, 22, 6, '$R$'); L((85, 16), (85, 12)); cap(a, 85, 12, '$C_1$'); L((85, 10.7), (85, 5)); gnd(a, 85, 5); txt(a, 76, 0, T('akımla: yük pompası', 'with currents: charge pump')); out(fig, 'p4-24-iki', False)
    I, Rz, C, dt = 100e-6, 2e3, 100e-12, 20e-9; t = np.linspace(-15, 60, 4000)*1e-9; on = (t >= 0) & (t < dt); q = np.clip(t, 0, dt)*I/C; fig, ax = plt.subplots(2, 1, figsize=(8.2, 4.9), sharex=True)
    ax[0].plot(t*1e9, (on*I*Rz + q)*1e3, color=COB, lw=2.2); ax[0].plot(t*1e9, q*1e3, '--', color=GR, lw=1.6); ax[0].set_ylabel(T('$\\Delta V_c$ (mV), akım', '$\\Delta V_c$ (mV), current')); ax[0].text(63, 20, T('kalıcı 20 mV', '20 mV remains'), color=GR, ha='right', va='bottom', fontsize=10); ax[0].text(21.5, 205, '$I_{CP}R$ = 200 mV', color=COB, fontsize=10)
    for v0, c in ((.2, COB), (.8, ACC)):
        i = (1 - v0)/10e3; dv = i*np.exp(-np.clip(t, 0, dt)/(10e3*C)); vC = (1 - v0)*(1 - np.exp(-np.clip(t, 0, dt)/(10e3*C))); ax[1].plot(t*1e9, (vC + on*dv*2e3)*1e3, color=c, lw=2.2, label='$V_c$ = ' + dec(v0) + ' V'); print('gerilim', v0, vC[-1]*1e3)
    ax[1].legend(frameon=False); ax[1].set_ylabel(T('$\\Delta V_c$ (mV), gerilim', '$\\Delta V_c$ (mV), voltage')); ax[1].set_xlabel(T('zaman (ns)', 'time (ns)')); fmt(*ax); out(fig, 'p4-24-dalga')
    f = np.linspace(.002, .5, 400); x = 2*np.pi*f; H = 1j*x/(np.exp(1j*x) - 1); fig, a = plt.subplots(1, 2, figsize=(8.8, 3.5)); a[0].plot(f, 20*np.log10(abs(H)), color=COB, lw=2.2); a[1].plot(f, np.degrees(np.angle(H)), color=ACC, lw=2.2); a[0].set_ylabel(T('genlik farkı (dB)', 'magnitude difference (dB)')); a[1].set_ylabel(T('faz farkı (°)', 'phase difference (°)'))
    for q in a: q.set_xlabel('$f/f_R$'); q.axvline(.1, color=GR, ls='--', lw=1)
    fmt(*a); out(fig, 'p4-24-ayrik')
    for v in (.02, .05, .1, .2, .5): x = 2*np.pi*v; h = 1j*x/(np.exp(1j*x) - 1); print(v, 20*np.log10(abs(h)), np.degrees(np.angle(h)))
