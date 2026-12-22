"""P3-19 şekilleri: XOR algılayıcı dalgaları, ortalama karakteristiği ve görev oranı bozukluğu."""
from ortak import *
M = 20000; tt = (np.arange(M) + .5)/M        # bir giriş periyodu
sq = lambda x, D=.5, n=1: ((x*n) % 1) < D


def xor(dt, D=.5, DR=.5, n=1): return np.where(sq(tt, DR) ^ sq(tt - dt, D, n), 1., -1.)


if __name__ == '__main__':
    t = np.linspace(0, 2.6, 4000); fig, ax = plt.subplots(3, 1, figsize=(8.4, 4.8), sharex=True); r = sq(t); v = sq(t - .16)
    for a, y, c, l in zip(ax, (r, v, r ^ v), (COB, ACC, BK), ('R', 'V', T('XOR', 'XOR'))): a.plot(t, y*1., color=c, lw=2); a.set_yticks([0, 1]); a.set_yticklabels(['−A' if a is ax[2] else '0', 'A' if a is ax[2] else '1']); a.set_ylabel(l, rotation=0, labelpad=14); a.set_ylim(-.15, 1.2); a.spines['top'].set_visible(False); a.spines['right'].set_visible(False)
    ax[2].axhline(2*.16*1., color=COB, ls='--', lw=1.4); ax[2].text(2.68, .32, T('ortalama', 'average'), color=COB, va='bottom', fontsize=10); ax[2].set_xlim(-.1, 3); ax[2].set_xlabel(T('zaman / giriş periyodu', 'time / input period')); ax[2].xaxis.set_major_formatter(FMT); out(fig, 'p3-19-dalga')
    x = np.linspace(-.5, 1, 301); fig, a = plt.subplots(figsize=(8.2, 4))
    for D, c in ((.5, GR), (.4, COB), (.25, ACC)): y = np.array([xor(d, D).mean() for d in x]); a.plot(360*x, y, color=c, lw=2.3, label=T('görev oranı %', 'duty cycle ') + f'{100*D:g}' + ('' if LANG == 'tr' else '%')); z = x[(x > 0) & (x < .5)]; yz = y[(x > 0) & (x < .5)]; print(D, 'tepe', y.max(), 'kilit fazı', 360*np.interp(0, yz, z), 'kuram', 180*(1 - D))
    a.axhline(0, color=BK, lw=.8); a.set_xticks(range(-180, 361, 90)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel(T('ortalama çıkış / A', 'average output / A')); a.legend(frameon=False, loc='lower right', fontsize=10, bbox_to_anchor=(1, 1), ncol=3); fmt(a); out(fig, 'p3-19-egri')
    if LANG == 'tr':
        for D in (.5, .48, .45, .4): q = 2*np.abs(np.fft.rfft(xor(.5*(1 - D), D)))/M; print('D', D, 'f', q[1], '2f', q[2], 'oran dB', 20*np.log10(q[1]/q[2] + 1e-9))
        for n in (1, 2, 3, 5): y = [xor(d, .5, .5, n).mean() for d in np.linspace(0, 1, 121)]; print('n', n, 'tepe ort', max(y))
