"""A1-01 şekilleri: verici-alıcı zinciri, ışıma örüntüsü, çeyrek dalga boyu, huzme genişliğinden yönlülük."""
from ortak import *


def anten(a, x, y, c=COB): a.plot([x, x], [y, y + 7], color=c, lw=1.7); a.plot([x - 3.5, x, x + 3.5], [y + 11, y + 7, y + 11], color=c, lw=1.7); a.plot([x - 3.5, x + 3.5], [y + 11, y + 11], color=c, lw=1.7)


def oruntu(t, n=4, d=.5): u = np.pi*d*n*np.sin(t); return abs(np.sinc(u/np.pi))*np.where(np.cos(t) > 0, 1, .22)*(np.cos(t/2)**2*.5 + .5)


def yonlu(n):
    """cos^n güç örüntüsü (yarım küre): tam yönlülük ve yarım güç genişliği (derece)."""
    return 2*(n + 1), 2*np.degrees(np.arccos(.5**(1/n)))


if __name__ == '__main__':
    fig, a = canvas(9.6, 4.6, 124, 60)
    def sira(y, bl, ters=False):
        xs = np.linspace(20, 92, len(bl)) if not ters else np.linspace(26, 114, len(bl))
        for i, (x, (s, c)) in enumerate(zip(xs, bl)):
            box(a, x, y, 15, 9, s, c, 9.5)
            if i: arr(a, (xs[i - 1] + 7.5, y), (x - 7.5, y))
        return xs
    x = sira(46, [(T('kipleme', 'modulation'), BK), (T('kuvvet-\nlendirici', 'amplifier'), BK), (T('uyumlama\nağı', 'matching\nnetwork'), ACC)]); arr(a, (3, 46), (12.5, 46)); txt(a, 6, 49.5, T('bilgi', 'data'), fs=9.5); arr(a, (20, 35), (20, 41.5)); txt(a, 20, 32.6, T('taşıyıcı', 'carrier'), fs=9.5); arr(a, (99.5, 46), (108, 46), ok=False); anten(a, 108, 46); txt(a, 116, 48, T('anten', 'antenna'), COB)
    x = sira(16, [(T('bant geçiren\nsüzgeç', 'band-pass\nfilter'), BK), (T('RF kuvvet-\nlendirici', 'RF\namplifier'), BK), (T('karıştırıcı', 'mixer'), BK), (T('ara frekans\nkatı', 'IF stage'), BK), (T('kip çözücü', 'demodu-\nlator'), BK)], True); arr(a, (8, 16), (18.5, 16)); a.plot([8, 8], [16, 16], color=BK); anten(a, 8, 16); arr(a, (70, 5), (70, 11.5)); txt(a, 70, 2.6, T('yerel osilatör', 'local oscillator'), fs=9.5); out(fig, 'a1-01-zincir', False)
    fig, ax = plt.subplots(1, 3, figsize=(10.2, 4), subplot_kw=dict(projection='polar'), gridspec_kw=dict(width_ratios=[1, 1, 1.35])); t = np.linspace(-np.pi, np.pi, 4001)
    for q, y, n in zip(ax, (np.ones_like(t), abs(np.cos(np.pi/2*np.cos(t)))/np.maximum(abs(np.sin(t)), 1e-9), oruntu(t)), (T('eşyönlü', 'isotropic'), T('tüm yönlü (dipol, dikey kesit)', 'omnidirectional (dipole, vertical cut)'), T('yönlü', 'directional'))): q.plot(t, y, color=COB, lw=2); q.set_title(n, fontsize=10.5, pad=12); q.set_theta_zero_location('N'); q.set_rticks([.5, 1]); q.set_yticklabels([]); q.set_xticklabels([]); q.grid(color=GR, lw=.5, alpha=.5); q.spines['polar'].set_color(GR); q.set_ylim(0, 1.08)
    y = oruntu(t); m = t[(t > 0) & (y < 2**-.5)][0]; n0 = np.arcsin(.5); q = ax[2]
    for s in (-1, 1): q.plot([0, s*m], [0, 1.05], color=ACC, lw=1.4); q.plot([0, s*n0], [0, .95], color=GR, lw=1.2, ls='--')
    q.annotate('HPBW', (m, 1.05), (.42, 1.25), fontsize=10, color=ACC, ha='center', annotation_clip=False); q.annotate('FNBW', (-n0, .95), (-.75, 1.25), fontsize=10, color=GR, ha='center', annotation_clip=False); q.text(1.1, .62, T('yan\nloblar', 'side\nlobes'), fontsize=9.5, ha='center'); q.text(np.pi*.84, .5, T('arka lob', 'back lobe'), fontsize=9.5, ha='center'); print('HPBW', np.degrees(2*m), 'FNBW', np.degrees(2*n0)); out(fig, 'a1-01-oruntu')
    f = np.logspace(5.5, 10, 200); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); h = lambda f: 299792458/f/4; ax[0].loglog(f, h(f), color=COB, lw=2.2)
    for g, n, dx, dy, ha in ((1e6, T('orta dalga AM', 'medium-wave AM'), 1.35, 1.1, 'left'), (98e6, 'FM', 1.35, 1.1, 'left'), (925e6, '900 MHz', 1.35, 1.1, 'left'), (2.45e9, 'Wi-Fi', .7, .28, 'right')): ax[0].plot(g, h(g), 'o', color=ACC, ms=6); ax[0].text(g*dx, h(g)*dy, f'{n}\n{dec(float(f"{h(g):.3g}"))} m' if h(g) > .5 else f'{n}\n{dec(float(f"{h(g)*100:.2g}"))} cm', fontsize=9, ha=ha)
    ax[0].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax[0].set_ylabel(T(r'$\lambda/4$ (m)', r'$\lambda/4$ (m)')); ax[0].set_xlim(3e5, 2e10)
    n = np.arange(1, 61); D, b = yonlu(n); ax[1].plot(b, 10*np.log10(D), color=BK, lw=2.2, label=T('tam integral', 'exact integral')); ax[1].plot(b, 10*np.log10(41253/b**2), color=ACC, lw=1.8, ls='--', label=r'$41253/\theta_E\theta_H$'); ax[1].plot(b, 10*np.log10(32400/b**2), color=COB, lw=1.8, ls='--', label=r'$32400/\theta_E\theta_H$'); ax[1].set_xlabel(T('yarım güç huzme genişliği (°)', 'half-power beamwidth (°)')); ax[1].set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); ax[1].legend(frameon=False, fontsize=9.5); fmt(*ax); ax[0].yaxis.set_minor_formatter(plt.NullFormatter()); out(fig, 'a1-01-hesap')
    for k in (1, 2, 5, 20, 60): print(k, [round(float(v), 2) for v in (yonlu(k)[1], 10*np.log10(yonlu(k)[0]), 10*np.log10(41253/yonlu(k)[1]**2), 10*np.log10(32400/yonlu(k)[1]**2))])
    th = np.linspace(1e-6, np.pi - 1e-6, 20001); F = (np.cos(np.pi/2*np.cos(th))/np.sin(th))**2; print('yarım dalga dipol D', 2/np.trapezoid(F*np.sin(th), th), 'HPBW', np.degrees(np.ptp(th[F > .5])))
    Z = 73 + 42.5j
    for nm, z in (('dipol', Z), ('reaktans alınmış', 73), ('kısa monopol 2 cm', 40*np.pi**2*(.02/.3331)**2)): g = abs((z - 50)/(z + 50)); print(nm, z, 'G', g, 'VSWR', (1 + g)/(1 - g), 'yansıyan %', g*g*100, 'RL', 20*np.log10(g), 'kayıp dB', -10*np.log10(1 - g*g))
    for v in (1.2, 1.5, 2, 3): g = (v - 1)/(v + 1); print(v, g, g*g*100, 20*np.log10(g), -10*np.log10(1 - g*g))
    print('-10 dB VSWR', (1 + 10**-.5)/(1 - 10**-.5), 'A 1 m2 @ 10 GHz D', 10*np.log10(4*np.pi/.03**2))
