"""P3-21 şekilleri: iki girişi bölerek aralık genişletme; dalgalar, karakteristik ve büyük frekans basamağında çevrim kayması."""
from ortak import *
from p3_20 import sr


def loop(dw, M, T_=12., h=1e-3):
    """wn=1, zeta=1 Tip II döngü; testere dişi PD, doğrusal aralık ±M pi. phi_e(t)."""
    n = int(T_/h); p = u = 0.; Y = np.zeros(n); R = 2*np.pi*M; w = lambda x: (x + R/2) % R - R/2
    for i in range(n): Y[i] = p; e = w(p); u += h*e; p += h*(dw - 2*e - u)
    return np.arange(n)*h, Y


if __name__ == '__main__':
    t = np.linspace(-.1, 4.1, 8000); d = .3; R = ((t % 1) < .5) & (t >= 0); V = (((t - d) % 1) < .5) & (t >= d); R2 = ((t % 2) < 1) & (t >= 0); V2 = (((t - d) % 2) < 1) & (t >= d); up = sr(np.arange(0., 5, 2), np.arange(0., 5, 2) + d, t); fig, ax = plt.subplots(5, 1, figsize=(8.4, 5.6), sharex=True)
    for a, y, c, l in zip(ax, (R, V, R2, V2, up), (COB, ACC, COB, ACC, BK), ('R', 'V', 'R/2', 'V/2', 'UP')): a.plot(t, y*1., color=c, lw=2); a.set_yticks([0, 1]); a.set_ylabel(l, rotation=0, labelpad=16, va='center'); a.set_ylim(-.2, 1.25); a.spines['top'].set_visible(False); a.spines['right'].set_visible(False)
    ax[4].set_xlabel(T('zaman / giriş periyodu', 'time / input period')); ax[4].xaxis.set_major_formatter(FMT); out(fig, 'p3-21-dalga')
    x = np.linspace(0, 1440, 2881); fig, a = plt.subplots(figsize=(8.2, 3.8))
    for M, c in ((1, GR), (2, COB), (4, ACC)): y = 2*((x/360/M) % 1) - 1; y[:-1][np.diff(y) < -.5] = np.nan; a.plot(x, y, color=c, lw=2.3, label=f'$M={M}$')
    a.axhline(0, color=BK, lw=.8); a.set_xticks(range(0, 1441, 180)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel(T('ortalama çıkış / A', 'average output / A')); a.legend(frameon=False, loc='lower right', ncol=3, bbox_to_anchor=(1, 1)); fmt(a); out(fig, 'p3-21-egri')
    fig, a = plt.subplots(figsize=(8.2, 3.9))
    for M, c in ((1, GR), (2, COB), (4, ACC)): t, y = loop(14., M); a.plot(t, y/2/np.pi, color=c, lw=2.2, label=f'$M={M}$'); print(M, 'tepe', y.max()/2/np.pi, 'son', y[-1]/2/np.pi, 'oturma', t[np.where(abs(y - 2*np.pi*round(y[-1]/2/np.pi)) > .1)[0][-1]])
    a.set_xlabel(r'$\omega_n t$'); a.set_ylabel(r'$\phi_e/2\pi$'); a.legend(frameon=False); fmt(a); out(fig, 'p3-21-kayma')
