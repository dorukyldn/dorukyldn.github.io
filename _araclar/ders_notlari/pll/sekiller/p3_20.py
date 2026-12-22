"""P3-20 şekilleri: S-R flip-flop algılayıcı dalgaları, XOR ile karakteristik ve frekans bilgisi karşılaştırması, referans çıkıntısı hesabı."""
from ortak import *


def sr(tR, tV, t):
    """R kenarında 1, V kenarında 0 olan durum; t anlarında değeri."""
    e = np.r_[tR, tV]; s = np.r_[np.ones(len(tR)), np.zeros(len(tV))]; o = np.argsort(e, kind='stable'); i = np.searchsorted(e[o], t, side='right') - 1; return np.where(i >= 0, s[o][np.maximum(i, 0)], 0)


if __name__ == '__main__':
    t = np.linspace(0, 3, 6000); d = .3; R = (t % 1) < .5; V = ((t - d) % 1) < .3; up = sr(np.arange(4.), np.arange(4.) + d, t); fig, ax = plt.subplots(5, 1, figsize=(8.4, 5.8), sharex=True)
    for a, y, c, l in zip(ax, (R, V, up, 1 - up, R ^ V), (COB, ACC, BK, BK, GR), ('R', 'V', 'UP', 'DN', 'XOR')): a.plot(t, y*1., color=c, lw=2); a.set_yticks([0, 1]); a.set_ylabel(l, rotation=0, labelpad=16, va='center'); a.set_ylim(-.2, 1.25); a.spines['top'].set_visible(False); a.spines['right'].set_visible(False)
    ax[4].set_xlabel(T('zaman / giriş periyodu', 'time / input period')); ax[4].xaxis.set_major_formatter(FMT); out(fig, 'p3-20-dalga')
    x = np.linspace(-360, 720, 1081); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9)); a = ax[0]; y = 2*((x % 360)/360) - 1; y[:-1][np.diff(y) < -.5] = np.nan; a.plot(x, 1 - 2*np.abs(((x/360 + .5) % 1) - .5)*-2 - 2, color=GR, lw=2, label='XOR'); a.plot(x, y, color=ACC, lw=2.3, label='S-R'); a.axhline(0, color=BK, lw=.8); a.set_xticks(range(-360, 721, 180)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel(T('ortalama çıkış / A', 'average output / A')); a.legend(frameon=False, loc='lower right', bbox_to_anchor=(1, 1), ncol=2)
    r = np.r_[np.linspace(.3, .97, 24), np.linspace(1.03, 2.9, 38)] + 1e-3*np.sqrt(2); tt = np.linspace(1, 401, 400001); S = []; X = []
    for q in r: S.append(2*sr(np.arange(0., 402), np.arange(0, 402*q)/q, tt).mean() - 1); X.append(2*(((tt % 1) < .5) ^ ((tt*q % 1) < .5)).mean() - 1)
    b = ax[1]; b.plot(r, X, 'o', color=GR, ms=4); b.plot(r, S, 'o', color=ACC, ms=5); z = np.linspace(.3, 3, 200); b.plot(z, np.where(z < 1, 1 - z, 1/z - 1), color=ACC, lw=1.4); b.axhline(0, color=BK, lw=.8); b.set_xlabel(r'$f_V/f_R$'); fmt(a, b); out(fig, 'p3-20-egri')
    if LANG == 'tr':
        print(np.c_[r, S, np.where(r < 1, 1 - r, 1/r - 1), X][::9]); A, fr, fp, K = .5, 100e6, 1e6, 20e6
        for n, m, v in (('SR', 1, 4*A/np.pi), ('XOR', 2, 4*A/np.pi), ('XOR %45, f', 1, .19918*A)): vc = v/np.hypot(1, m*fr/fp); b = K*vc/(m*fr); print(n, 'Vc mV', vc*1e3, 'spur dBc', 20*np.log10(b/2))
