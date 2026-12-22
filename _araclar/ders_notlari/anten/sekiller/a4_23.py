"""A4-23 şekilleri: dairesel yamanın kipleri (gerilim dağılımı) ve TM11, TM21 örüntüleri."""
from matplotlib.colors import LinearSegmentedColormap
from ortak import *
A_ = (np.arange(400) + .5)*np.pi/400
KOK = {(1, 1): 1.84118, (2, 1): 3.05424, (0, 2): 3.83171, (3, 1): 4.20119, (1, 2): 5.33144}


def J(n, x): x = np.asarray(x, float); return np.cos(n*A_ - x[..., None]*np.sin(A_)).mean(-1)


def alan(n, k0a, th): u = k0a*np.sin(th); return abs(J(n - 1, u) - J(n + 1, u)), abs(np.cos(th)*(J(n - 1, u) + J(n + 1, u)))


def f(a, h, er, e, k, d=None): return k*29.9792/2/np.pi/np.sqrt(e)/(a + (h/np.sqrt(er) if d is None else d))


def yonl(n, k0a): t = (np.arange(300) + .5)*np.pi/600; a, b = alan(n, k0a, t); return 4*np.pi*max((a*a).max(), (b*b).max())/(np.pi*((a*a + b*b)*np.sin(t)).sum()*np.pi/600)


if __name__ == '__main__':
    M = LinearSegmentedColormap.from_list('m', ['#ff4a1c', '#fefefe', '#2f62ff']); fig, ax = plt.subplots(1, 3, figsize=(10, 3.5)); r, p = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 2*np.pi, 121))
    for a, (n, m) in zip(ax, ((1, 1), (2, 1), (0, 2))): k = KOK[n, m]; v = J(n, k*r)*np.cos(n*p); v /= abs(v).max(); a.contourf(r*np.cos(p), r*np.sin(p), v, 14, cmap=M, vmin=-1, vmax=1); a.plot(np.cos(p[:, 0]), np.sin(p[:, 0]), color=BK, lw=1.6); a.set_aspect('equal'); a.axis('off'); a.set_title(f'TM$_{{{n}{m}}}$   k = {k:.3f}'.replace('.', ',') if LANG == 'tr' else f'TM$_{{{n}{m}}}$   k = {k:.3f}', fontsize=12)
    out(fig, 'a4-23-kip'); fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.3), subplot_kw={'projection': 'polar'}); t = np.radians(np.linspace(-89.9, 89.9, 721))
    for a, q in zip(ax, ((1, 1), (2, 1))):
        F = f(3, .318, 2.55, 2.45, KOK[q]); x = 2*np.pi*F/29.9792*(3 + .318/1.597); e, g = alan(q[0], x, abs(t)); m = max(e.max(), g.max()); print(q, F, 'k0a', x, 'D', 10*np.log10(yonl(q[0], x)), 'E maks açı', np.degrees(abs(t[e.argmax()])))
        for y, c, n in ((e, COB, T('E düzlemi', 'E-plane')), (g, ACC, T('H düzlemi', 'H-plane'))): v = 20*np.log10(y/m + 1e-9); a.plot(t, np.maximum(v, -30) + 30, color=c, lw=2.2, label=n); s = t[v > -3]; print('  3dB', np.degrees(s.min()) if len(s) else None, 'en büyük', v.max(), np.degrees(abs(t[v.argmax()])))
        a.set_theta_zero_location('N'); a.set_theta_direction(-1); a.set_thetamin(-90); a.set_thetamax(90); a.set_rlim(0, 31); a.set_rticks([10, 20, 30]); a.set_yticklabels(['−20', '−10', '0 dB'], fontsize=8.5); a.set_title(f'TM$_{{{q[0]}{q[1]}}}$', fontsize=12, pad=0); a.tick_params(labelsize=9)
    ax[0].legend(frameon=False, fontsize=10, loc='upper center', bbox_to_anchor=(1.1, .1), ncol=2); out(fig, 'a4-23-oruntu')
    for q in KOK: print(q, 'oran', KOK[q]/1.84118, 'f', f(3, .318, 2.55, 2.45, KOK[q]))
    print('hava', f(3.2, .5, 1, 1, 1.84118, .45), f(3.2, .5, 1, 1, 1.84118, .5)); x = np.linspace(0, 1, 11); print('R(x)/R(a)', dict(zip(np.round(x, 1), np.round((J(1, 1.84118*x)/J(1, 1.84118))**2, 3)))); print('alan oranı daire/kare', np.pi*(1.84118/np.pi)**2, 'çap/kenar', 2*1.84118/np.pi)
    print('Wi-Fi a', 8.791/2.4415/np.sqrt(2.23) - .16/np.sqrt(2.32))
