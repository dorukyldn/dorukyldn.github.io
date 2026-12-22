"""P4-29 şekilleri: saat çarpıcı blok şeması, frekans atlama yanıtı (PM 45/60/70), N değişince faz payı."""
from ortak import *
from p4_28 import tasar, pmf


def atla(PM, fu, t):
    r"""H = L/(1+L) basamak yanıtı; en düz tasarım, L = wu wp3 (s+wz)/(s^2 (s+wp3))·(1) — wu'da |L|=1."""
    x = np.tan(np.radians(PM)); x = x + np.sqrt(1 + x*x); wu = 2*np.pi*fu; wz, wp = wu/x, wu*x; k = wu*wp; p = np.roots([1, wp, k, k*wz]).astype(complex); y = np.ones(len(t), complex)
    for i in range(3): d = np.prod([p[i] - p[j] for j in range(3) if j != i]); y += k*(p[i] + wz)/(p[i]*d)*np.exp(p[i]*t)
    return y.real


if __name__ == '__main__':
    fig, a = canvas(9, 2.9, 90, 29); txt(a, 3, 20, 'R'); arr(a, (5, 20), (10, 20)); box(a, 16, 20, 12, 8, 'PFD'); arr(a, (22, 22), (28, 22)); arr(a, (22, 18), (28, 18)); txt(a, 25, 24, 'UP', fs=9); txt(a, 25, 16, 'DN', fs=9); box(a, 35, 20, 14, 8, T('Yük\npompası', 'Charge\npump')); arr(a, (42, 20), (48, 20)); box(a, 55, 20, 14, 8, '$R, C_1, C_2$'); arr(a, (62, 20), (67, 20)); box(a, 73, 20, 12, 8, 'VCO'); arr(a, (79, 20), (88, 20)); txt(a, 85, 23, '$Nf_R$')
    dot(a, 82, 20); arr(a, (82, 20), (82, 6), (51, 6)); box(a, 45, 6, 12, 7, r'$\div N$', ACC); arr(a, (39, 6), (16, 6), (16, 16)); out(fig, 'p4-29-blok', False)
    t = np.linspace(0, 6, 3001); fu = 1.; fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8))
    for P, c in ((45, ACC), (60, COB), (70, GR)):
        y = atla(P, fu, t); ax[0].plot(t, y, color=c, lw=2, label=dec(P) + '°'); ax[1].semilogy(t, abs(1 - y) + 1e-9, color=c, lw=1.7); print(P, 'asim', y.max() - 1, [float(t[np.where(abs(y - 1) > e)[0][-1]]) for e in (1e-2, 1e-3, 1e-4)])
    ax[0].axhline(1, color=BK, lw=.7); ax[0].legend(frameon=False, title=T('faz payı', 'phase margin')); ax[0].set_ylabel(T('frekans atlaması', 'frequency hop')); ax[1].set_ylabel(T('kalan hata', 'remaining error')); ax[1].set_ylim(1e-6, 1.5)
    for q in ax: q.set_xlabel(r'$f_u\,t$')
    fmt(*ax); out(fig, 'p4-29-atlama')
    R, KV = 2e3, 1e9; kc, C1, C2, I = tasar(500e3, 60, R, KV, 64); n = np.linspace(16, 256, 100); r = [pmf((R, C1, C2, I, KV, v)) for v in n]; fig, ax = plt.subplots(1, 2, figsize=(9, 3.6)); ax[0].plot(n, [v[0]/1e3 for v in r], color=ACC, lw=2.2); ax[1].plot(n, [v[1] for v in r], color=COB, lw=2.2); ax[0].set_ylabel(T('$f_u$ (kHz)', '$f_u$ (kHz)')); ax[1].set_ylabel(T('faz payı (°)', 'phase margin (°)'))
    for q in ax: q.set_xlabel('$N$'); q.axvline(64, color=GR, ls='--', lw=1)
    fmt(*ax); out(fig, 'p4-29-n')
    for v in (16, 32, 64, 128, 256): print(v, pmf((R, C1, C2, I, KV, v)))
    print('yaklasik fu', I*R*KV/64*C1/(C1 + C2)/2/np.pi); print('R +-20', pmf((1.2*R, C1, C2, I, KV, 64)), pmf((.8*R, C1, C2, I, KV, 64)), 'C +-20', pmf((R, 1.2*C1, 1.2*C2, I, KV, 64)), pmf((R, .8*C1, .8*C2, I, KV, 64)))
