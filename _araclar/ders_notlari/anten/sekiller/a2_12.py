"""A2-12 şekilleri: geniş bantlı monopol biçimleri; sonsuz toprak üstündeki disk monopolün (tel kafes) VSWR'si ve örüntüsü."""
import os
from ortak import *
from mom import Tel, C0


def disk(a=.025, p=1e-3, nx=7, r=6e-4, ds=3e-3):
    y = [([(0, 0, -p), (0, 0, p)], 2, r)]; X = np.linspace(-1, 1, nx + 2)[1:-1]; T_ = sorted({round(v, 6) for x in X for v in (np.arcsin(x), np.pi - np.arcsin(x))} | {round(np.pi/2, 6), round(-np.pi/2, 6)}); xs = [-1, *X, 1]
    for s in (1, -1):
        pt = [(a*np.sin(t), 0, s*(p + a - a*np.cos(t))) for t in T_]; pt.append(pt[0]); L = [np.linalg.norm(np.subtract(pt[i + 1], pt[i])) for i in range(len(pt) - 1)]; y.append((pt, [max(1, round(q/ds)) for q in L], r))
        for x in X: z = a*np.sqrt(1 - x*x); n = max(2, int(2*z/ds)//2*2); y.append(([(a*x, 0, s*(p + a - z)), (a*x, 0, s*(p + a)), (a*x, 0, s*(p + a + z))], [n//2, n//2], r))
        y.append(([(a*x, 0, s*(p + a)) for x in xs], [max(1, round(a*(xs[i + 1] - xs[i])/ds)) for i in range(len(xs) - 1)], r))
    return Tel(y)


if __name__ == '__main__':
    fig, a = canvas(10.4, 4, 130, 50)
    for x, n in ((14, T('konik', 'conical')), (40, T('disk', 'disc')), (66, T('çift halka', 'double ring')), (92, T('üç dişli', 'trident')), (117, T('bükülmüş', 'bent'))): txt(a, x, 47, n, fs=11.5); a.plot([x - 10, x + 10], [9, 9], color=BK, lw=2.5); a.plot([x, x], [2, 9], color=GR, lw=4); a.plot([x, x], [9, 11.5], color=ACC, lw=2.4)
    a.fill([14, 3, 25], [11.5, 34, 34], color=COB); q = np.linspace(0, 2*np.pi, 100); a.fill(40 + 10*np.cos(q), 21.5 + 10*np.sin(q), color=COB)
    for r, w in ((11, 4), (5.5, 6)): a.plot(66 + (r - .7)*np.cos(q), 11.5 + r + (r - .7)*np.sin(q), color=COB, lw=w)
    a.plot([92, 92], [11.5, 39], color=COB, lw=5); a.plot([85.5, 85.5, 98.5, 98.5], [25, 13, 13, 25], color=COB, lw=5); s = np.linspace(0, 1, 60); m = np.c_[117 + 9*np.sin(2.6*s*1.25), 11.5 + 9.5*(1 - np.cos(2.6*s*1.25))]; w = .4 + 4.2*s; d = np.gradient(m, axis=0); nn = np.c_[-d[:, 1], d[:, 0]]/np.linalg.norm(d, axis=1)[:, None]; P = np.r_[m + nn*w[:, None]/2, (m - nn*w[:, None]/2)[::-1]]; a.fill(P[:, 0], P[:, 1], color=COB); out(fig, 'a2-12-bicimler', False)
    t = disk(); i = t.dugum((0, 0, 0)); f = np.r_[np.arange(.8, 2, .1), np.arange(2, 8.01, .2)]; K = '/tmp/a212.npy'
    if os.path.exists(K): Z = np.load(K)
    else: Z = np.array([t.Zg(q*1e9, i)/2 for q in f]); np.save(K, Z)
    g = abs((Z - 50)/(Z + 50)); v = (1 + g)/(1 - g); print('VSWR', dict(zip(np.round(f, 1), np.round(v, 2)))); j = np.argmax(v < 2); print('alt sınır', np.interp(-2, -v[j - 1:j + 1], f[j - 1:j + 1]), 'formül', .24*C0/(.05 + .025/4 + .001)/1e9, 'r yok', .25*C0/.051/1e9)
    fig = plt.figure(figsize=(10, 3.9)); b = fig.add_subplot(121); c = fig.add_subplot(122, projection='polar'); b.plot(f, v, color=COB, lw=2.3); b.axhline(2, color=GR, ls='--', lw=1.2); b.set_ylim(1, 6); b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel('VSWR'); th = np.radians(np.arange(-90, 91, 2.)); fmt(b)
    for q, k in ((1.5, COB), (4, BK), (7, ACC)): I = t.coz(q*1e9, i); D, _ = t.yon(q*1e9, I, abs(th), np.where(th < 0, np.pi, 0.), 61, 72); D = 10*np.log10(2*D/2*2 + 1e-9); print(q, 'maks dB', D.max(), 'yükseklik', 90 - abs(np.degrees(th[D.argmax()])), 'ufuk', D[0]); Dy, _ = t.yon(q*1e9, I, np.radians([90, 60, 45]), np.radians([90, 90, 90]), 61, 72); print('   diske dik ufuk', 10*np.log10(2*Dy)); c.plot(th, np.maximum(D, -15) + 15, color=k, lw=2, label=f'{q:g} GHz'.replace('.', ',') if LANG == 'tr' else f'{q:g} GHz')
    c.set_theta_zero_location('N'); c.set_theta_direction(-1); c.set_thetamin(-90); c.set_thetamax(90); c.set_rlim(0, 24); c.set_rticks([5, 15, 20]); c.set_yticklabels(['−10', '0', '5 dB'], fontsize=8.5); c.tick_params(labelsize=9); c.legend(frameon=False, fontsize=9.5, loc='upper center', bbox_to_anchor=(.5, .16), ncol=3); out(fig, 'a2-12-disk')
