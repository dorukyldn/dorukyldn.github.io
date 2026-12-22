"""P3-18 şekilleri: örnekle-tut algılayıcı dalgaları, alt örnekleme, karakteristik ve hangi harmoniğe kilitlendiği."""
from ortak import *
if __name__ == '__main__':
    t = np.linspace(-.1, 4.2, 2600); d = .11; fig, ax = plt.subplots(2, 1, figsize=(8.8, 5.2), sharex=True)
    for a, N in zip(ax, (1, 2)):
        a.plot(t, np.sin(2*np.pi*t), color=GR, lw=1.7, label=T('sinüs (VCO)', 'sine (VCO)')); ck = np.where(((t - d) % N) < N/2, 1., 0.); a.plot(t, .35*ck - 1.75, color=COB, lw=1.8, label=T('kare (giriş)', 'square (input)')); a.plot([d, 4.2], [np.sin(2*np.pi*d)]*2, color=ACC, lw=2.4, label=r'$V_{PD}$'); k = np.arange(0, 4.01, N) + d; a.plot(k, np.sin(2*np.pi*k), 'o', color=ACC, ms=7); [a.plot([z, z], [-1.4, np.sin(2*np.pi*d)], color=GR, lw=.8, ls=':') for z in k]; a.set_yticks([-1, 0, 1]); a.set_title(r'$f_{out}=' + ('' if N == 1 else str(N)) + r'f_{in}$', loc='left', fontsize=12); fmt(a)
    ax[0].legend(frameon=False, ncol=3, fontsize=10, loc='lower right', bbox_to_anchor=(1, 1)); ax[1].set_xlabel(T('zaman / sinüs periyodu', 'time / sine period')); out(fig, 'p3-18-dalga')
    x = np.linspace(-.5, .5, 600); fig, a = plt.subplots(figsize=(7.8, 3.8))
    for N, c in ((1, GR), (2, COB), (4, ACC)): a.plot(x, np.sin(2*np.pi*N*x), color=c, lw=2.2, label=f'$N={N}$')
    a.set_xlabel(T('zamanlama hatası / giriş periyodu', 'timing error / input period')); a.set_ylabel(r'$V_{PD}/A$'); a.legend(frameon=False, loc='upper left'); a.set_ylim(-1.1, 1.5); fmt(a); out(fig, 'p3-18-egri')
    k = .1; F = np.linspace(2.5, 5.5, 601); th = np.zeros(len(F)); S = 0*F; n = 4000
    for i in range(n):
        v = np.sin(th); f = F + k*v; th = th + 2*np.pi*f
        if i >= n//2: S += f
    S /= n - n//2; L = abs(S - np.round(S)) < 1e-6; fig, a = plt.subplots(figsize=(7.8, 4)); a.plot(F, F, color=GR, lw=1.1, ls='--'); a.plot(F, S, color=COB, lw=1.8)
    for m in (3, 4, 5): z = F[L & (np.round(S) == m)]; a.plot([z[0], z[-1]], [m, m], color=ACC, lw=4.5, solid_capstyle='butt'); print(m, z[0], z[-1])
    a.set_xlabel(T('VCO serbest frekansı / giriş frekansı', 'free-running VCO / input frequency')); a.set_ylabel(T('çıkış / giriş frekansı', 'output / input frequency')); a.set_xticks([2.5, 3, 3.5, 4, 4.5, 5, 5.5]); fmt(a); out(fig, 'p3-18-basamak')
    for C in (10e-15, 100e-15, 1e-12): v = np.sqrt(1.38e-23*300/C); print(C, 'uV', v*1e6, 'fs', v/(.4*2*np.pi*10e9)*1e15)
