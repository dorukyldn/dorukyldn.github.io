"""T3-18 şekilleri: mantar kapı ve çift çukur, küçük sinyal modeli, kapı biçiminin fmax'a etkisi."""
from t3_17 import *


def fler(Wf, bas=0., eps=1., n=2, L=.25, t=.5, g=.25, cgs=1e-12, cgd=.1e-12, rs=.5):
    """Parmak eni Wf (µm), baş genişliği bas (µm); döner: Rg (Ω), fT, fmax (GHz). g S/mm, C F/mm, rs Ω·mm."""
    w = n*Wf*1e-3; A = L*t + bas*t; Rg = 3e-2*Wf/(3*A)/n; cx = 8.854e-15*eps*max(bas - L, 0)/2/.2 if bas else 0.; Cg, Cd, G = cgs*w + cx*w, (cgd + cx)*w, g*w; ft = G/(2*np.pi*(Cg + Cd)); return Rg, ft/1e9, ft/(2*np.sqrt((Rg + 1.5*rs/w)*G/20 + 2*np.pi*ft*Rg*Cd))/1e9


def dir_(a, x0, y0, x1, y1, l, c=BK, d=(0, 2.4), ha='center'):
    a.plot([x0, x1], [y0, y1], color=c, lw=1.6, zorder=1); u = np.linspace(0, 1, 9); zx, zy = x1 - x0, y1 - y0; n = np.hypot(zx, zy); s = np.array([0, 1, -1, 1, -1, 1, -1, 1, 0])*1.1; m = (n - 9)/2/n; k = m + u*(1 - 2*m); a.plot([x0 + m*zx, x1 - m*zx], [y0 + m*zy, y1 - m*zy], color='#ffffff', lw=5, zorder=2); a.plot(x0 + k*zx - s*zy/n, y0 + k*zy + s*zx/n, color=c, lw=1.8, zorder=3); txt(a, (x0 + x1)/2 + d[0], (y0 + y1)/2 + d[1], l, c, 11.5, ha=ha)


def sig(a, x0, y0, x1, y1, l, c=COB, d=(3, 0), ha='left'):
    mx, my = (x0 + x1)/2, (y0 + y1)/2; n = np.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0)/n, (y1 - y0)/n
    for s in (-1, 1): b = np.array([mx + s*.8*ux, my + s*.8*uy]); e = (x0, y0) if s < 0 else (x1, y1); a.plot([e[0], b[0]], [e[1], b[1]], color=c, lw=1.6); a.plot([b[0] - 2.4*uy, b[0] + 2.4*uy], [b[1] + 2.4*ux, b[1] - 2.4*ux], color=c, lw=2.4)
    txt(a, mx + d[0], my + d[1], l, c, 11.5, ha=ha)


if __name__ == '__main__':
    fig, a = canvas(9.4, 4.2, 124, 55); kat(a, 0, 124, 0, 8, GR, .3); kat(a, 0, 124, 8, 18, COB, .3); kat(a, 0, 38, 18, 24, COB, .5); kat(a, 88, 124, 18, 24, COB, .5); kat(a, 0, 28, 24, 30, COB, .8); kat(a, 100, 124, 24, 30, COB, .8); kat(a, 2, 20, 30, 37, BK); kat(a, 106, 122, 30, 37, BK); a.fill([55, 61, 61, 72, 72, 44, 44, 55], [16, 16, 32, 32, 42, 42, 32, 32], color=ACC, lw=0, zorder=4)
    for x, y, l, c in ((11, 40, 'S', BK), (114, 40, 'D', BK), (58, 46, T('baş: direnci düşürür', 'head: lowers the resistance'), ACC), (12, 13, T('kanal', 'channel'), COB), (62, 4, T('tampon ve taban', 'buffer and substrate'), GR), (12, 27, 'n⁺', '#ffffff'), (81, 25, T('2. çukur', '2nd recess'), GR), (94, 27.5, T('1. çukur', '1st recess'), GR)): txt(a, x, y, l, c, 10.5, ha='center' if x != 81 else 'right')
    a.annotate('', (54, 12.5), (62, 12.5), arrowprops=dict(arrowstyle='<|-|>', color=ACC)); txt(a, 58, 9.8, T('ayak: kapı boyu', 'foot: gate length'), ACC, 10); out(fig, 't3-18-mantar')
    fig, a = canvas(9.4, 4.8, 124, 63); L = lambda x, y: a.plot(x, y, color=BK, lw=1.6, zorder=1); dir_(a, 6, 50, 26, 50, '$R_g$'); L([26, 44], [50, 50]); sig(a, 44, 50, 66, 50, '$C_{gd}$', d=(0, 5), ha='center'); L([66, 104], [50, 50]); dir_(a, 104, 50, 120, 50, '$R_d$'); sig(a, 36, 50, 36, 34, '$C_{gs}$', d=(4, 0)); dir_(a, 36, 34, 36, 18, '$R_i$', d=(4, 0), ha='left'); L([36, 98], [18, 18]); L([68, 68], [50, 39]); L([68, 68], [29, 18]); a.add_patch(plt.Circle((68, 34), 5, fc='none', ec=ACC, lw=2)); arr(a, (68, 37), (68, 31), c=ACC); txt(a, 62, 34, "$g_m V'$", ACC, 12, ha='right'); L([58, 58], [18, 15]); dir_(a, 84, 50, 84, 18, '$R_{ds}$', d=(4, 0), ha='left'); sig(a, 98, 50, 98, 18, '$C_{ds}$', d=(4, 0)); dir_(a, 58, 16, 58, 3, '$R_s$', d=(4, 0), ha='left')
    for x, y, l in ((4, 50, 'G'), (122.5, 50, 'D'), (58, 0, 'S')): txt(a, x, y, l, BK, 13)
    a.add_patch(plt.Rectangle((29, 15.8), 78, 41.2, fc='none', ec=GR, ls='--', lw=1.2)); txt(a, 46, 60, T('iç transistör', 'intrinsic device'), GR, 10.5); a.set_ylim(-3, 63); out(fig, 't3-18-model')
    W = np.linspace(10, 200, 100); fig, a = plt.subplots(figsize=(7.4, 4)); 
    for b, e, c, l in ((0, 1, GR, T('düz kapı', 'plain gate')), (1., 7.5, MOR, T('mantar, nitrür dolgu', 'mushroom, nitride filled')), (1., 1., COB, T('mantar, hava', 'mushroom, air'))): a.plot(W, [fler(w, b, e)[2] for w in W], color=c, lw=2.4, label=l); print(l, [tuple(round(float(z), 2) for z in fler(w, b, e)) for w in (25, 75, 150)])
    a.set_xlabel(T('parmak eni (µm)', 'finger width (µm)')); a.set_ylabel('$f_{max}$ (GHz)'); a.set_ylim(0, None); a.legend(frameon=False); fmt(a); out(fig, 't3-18-fmax')
