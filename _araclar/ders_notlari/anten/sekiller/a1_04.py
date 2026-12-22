"""A1-04 şekilleri: Smith abağında örnek empedanslar, eksenel oran haritası, ağız dağılımına göre huzme."""
import importlib.util, pathlib
from ortak import *


def smith(ax, cr=(0, .2, .5, 1, 2, 5), cx=(.2, .5, 1, 2, 5)):
    t = np.linspace(0, 2*np.pi, 721); ax.set_aspect('equal'); ax.axis('off'); ax.plot([-1, 1], [0, 0], color=GR, lw=.8)
    for r in cr: ax.plot(r/(1 + r) + np.cos(t)/(1 + r), np.sin(t)/(1 + r), color=BK if r == 0 else GR, lw=1.3 if r == 0 else .7)
    for x in cx:
        z = np.r_[0, np.logspace(-3, 3, 600)]
        for s in (1, -1): g = (z + 1j*s*x - 1)/(z + 1j*s*x + 1); ax.plot(g.real, g.imag, color=GR, lw=.7)


def AR(k, d):
    """Dik iki bileşenin genlik oranı k ve faz farkı d (derece) için eksenel oran."""
    d = np.radians(d); s = np.sqrt(1 + k**4 + 2*k*k*np.cos(2*d)); return np.sqrt((1 + k*k + s)/np.maximum(1 + k*k - s, 1e-12))


def huzme(E, x, dik=False):
    """Dairesel (dik=True) ya da çizgi ağız dağılımının HPBW ve FNBW'si, u = (D/lambda) sin biriminde."""
    u = np.linspace(0, 6, 6001)
    if dik:
        ph = np.linspace(0, np.pi, 400); F = np.array([np.trapezoid(E*x*np.trapezoid(np.cos(np.pi*v*x[:, None]*np.cos(ph)), ph, axis=1), x) for v in u])
    else: F = np.array([np.trapezoid(E*np.cos(2*np.pi*v*x), x) for v in u])
    F /= F[0]; i = np.argmax(np.diff(np.sign(F)) != 0); return 2*np.interp(-2**-.5, -F[:i], u[:i]), 2*u[i], u, F


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.4)); smith(ax[0]); t = np.linspace(0, 2*np.pi, 300)
    for z, c, n, dx, dy in ((.4 + .6j, COB, '20 + j30 Ω', -.06, .1), (.2 - 2j, ACC, '10 − j100 Ω', .08, -.12)): g = (z - 1)/(z + 1); m = abs(g); ax[0].plot(g.real, g.imag, 'o', color=c, ms=7); ax[0].plot(m*np.cos(t), m*np.sin(t), color=c, lw=1.3, ls='--'); ax[0].text(g.real + dx, g.imag + dy, n, color=c, fontsize=10, ha='right' if dx < 0 else 'left'); print(n, m, np.degrees(np.angle(g)), (1 + m)/(1 - m)); ax[0].plot([m], [0], 's', color=c, ms=5)
    ax[0].text(.6, .07, '3,5' if LANG == 'tr' else '3.5', color=COB, fontsize=9.5); ax[0].plot(0, 0, 'o', color=BK, ms=4); ax[0].text(.03, -.1, '50 Ω', fontsize=9)
    k = np.linspace(-6, 6, 241); d = np.linspace(30, 150, 241); K, Dd = np.meshgrid(k, d); C = ax[1].contour(K, Dd, 20*np.log10(AR(10**(K/20), Dd)), [1, 2, 3, 6], colors=[COB, COB, ACC, BK], linewidths=[1.2, 1.2, 2.2, 1.4]); ax[1].clabel(C, fmt=lambda v: f'{v:g} dB', fontsize=9); ax[1].axhline(90, color=GR, lw=.7); ax[1].axvline(0, color=GR, lw=.7); ax[1].set_xlabel(T('genlik farkı (dB)', 'amplitude difference (dB)')); ax[1].set_ylabel(T('faz farkı (°)', 'phase difference (°)')); ax[1].set_title(T('eksenel oran', 'axial ratio'), fontsize=10.5); fmt(ax[1]); out(fig, 'a1-04-abak')
    print('AR: eşit genlik 3 dB faz', [(e, round(float(20*np.log10(AR(1, 90 - e))), 2)) for e in (10, 19.47, 20)], 'faz 90 genlik 3 dB', 20*np.log10(AR(2**.5, 90)), '1 dB+10°', 20*np.log10(AR(10**.05, 80)), 'ters el dB', 20*np.log10((2**.5 - 1)/(2**.5 + 1)))
    x = np.linspace(-.5, .5, 1001); r = np.linspace(0, 1, 500); S = {}
    for n, E, q, dk in (('u', np.ones_like(x), x, False), ('c', np.cos(np.pi*x), x, False), ('cu', np.ones_like(r), r, True), ('ct', 1 - r*r, r, True)): h, f, u, F = huzme(E, q, dk); S[n] = (u, F); s0 = np.argmax(np.diff(np.sign(F)) != 0); print(n, 'HPBW', h*57.3, 'FNBW', f*57.3, 'oran', f/h, 'yan lob', 20*np.log10(abs(F[s0 + 2:]).max()))
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    for n, c, l in (('u', COB, T('düzgün', 'uniform')), ('c', ACC, T('kosinüs', 'cosine'))): u, F = S[n]; y = np.maximum(20*np.log10(abs(F) + 1e-9), -45); ax.plot(np.r_[-u[::-1], u], np.r_[y[::-1], y], color=c, lw=2, label=l)
    ax.axhline(-3, xmax=.8, color=GR, ls='--', lw=1.1); ax.text(-5.9, -2.6, 'HPBW: −3 dB', fontsize=9, color=GR, va='bottom'); ax.set_ylim(-45, 3); ax.set_xlim(-6, 6); ax.set_xlabel(T(r'$(D/\lambda)\,\sin\theta$', r'$(D/\lambda)\,\sin\theta$')); ax.set_ylabel(T('göreli güç (dB)', 'relative power (dB)')); ax.legend(frameon=False, fontsize=9.5, title=T('ağız dağılımı', 'aperture field'), loc='upper right'); fmt(ax); out(fig, 'a1-04-huzme')
    for f in (15e9, 36e9): D = (np.pi*f/3e8)**2; print(f, D, 10*np.log10(D), 10*np.log10(.6*D), 10*np.log10(.8*D))
    print('kısa dipol', 4*np.pi/(np.pi/2*2*np.pi), 10*np.log10(1.5/1.273)); print('27 dB', 10*np.log10(500))
