"""A3-16 şekilleri: N elemanlı dizi çarpanı; olağan ve artırılmış yönlülüklü uçtan ışıma (N = 10, d = λ/4)."""
from ortak import *
from dizi import dog, olc

if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(9, 3.7)); p = np.linspace(1e-6, np.pi, 2000)
    for n, c, s in ((2, GR, '-'), (3, GR, '--'), (5, COB, '-'), (10, ACC, '-')): a.plot(np.degrees(p), abs(np.sin(n*p/2)/n/np.sin(p/2)), color=c, ls=s, lw=2, label=f'N = {n}')
    a.axhline(2**-.5, color=GR, lw=1, ls=':'); a.set_xticks(range(0, 181, 30)); a.set_xlabel('ψ (°)'); a.set_ylabel(T('dizi çarpanı', 'array factor')); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 'a3-16-carpan')
    fig = plt.figure(figsize=(10, 3.9)); a = fig.add_subplot(121, projection='polar'); b = fig.add_subplot(122); N, d = 10, .25; w = np.ones(N)
    for e, c, n in ((0, COB, T('olağan', 'ordinary')), (np.pi/N, ACC, T('artırılmış', 'increased'))): P, D = dog(w, d, -2*np.pi*d - e); print(n, 'maks açı, D, HPBW, SLL', olc(P, D)); y = np.maximum(10*np.log10(D + 1e-9), -10) + 10; a.plot(np.radians(np.r_[P, 360 - P[::-1]]), np.r_[y, y[::-1]], color=c, lw=2, label=n)
    a.set_rticks([0, 10, 20]); a.set_yticklabels(['', '0', '10 dB'], fontsize=8.5); a.set_rlim(0, 24); a.set_xticks(np.radians(range(0, 360, 45))); a.tick_params(labelsize=9); a.legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, -.3), ncol=2)
    x = np.linspace(0, 50, 51); Q = [olc(*dog(w, d, -2*np.pi*d - np.radians(e), np.linspace(0, 180, 3601))) for e in x]; b.plot(x, [q[1] for q in Q], color=COB, lw=2.3); b.axvline(18, color=GR, ls='--', lw=1.2); b.text(19, 2, 'π/N', fontsize=11); b.set_ylim(0, 22); b.set_xlabel(T('eleman başına ek gecikme (°)', 'extra delay per element (°)')); b.set_ylabel('D'); k = int(np.argmax([q[1] for q in Q])); print('en iyi', x[k], Q[k]); fmt(b); fig.subplots_adjust(wspace=.3); out(fig, 'a3-16-uctan')
    for n in (4, 5, 8, 10, 20, 50): P, D = dog(np.ones(n), .5); o = olc(P, D); m = 90 - np.degrees(np.arcsin(2/n)); u = np.radians(P); g = D*np.sin(u); f = 1 - g[abs(P - 90) < 90 - m].sum()/g.sum(); print(n, 'D', o[1], 'HPBW', o[2], '50.8/L', 50.8/(n*.5), 'SLL', o[3], 'yan hüzme güç payı', f)
    print('60°', olc(*dog(np.ones(4), .5, -np.pi/2)))
