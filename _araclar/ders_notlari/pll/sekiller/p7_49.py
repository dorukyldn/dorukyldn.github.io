"""P7-49 şekilleri: 9 NAND'lı PFD'nin bağlantıları ve kapı gecikmeli benzetimi. Kapı gecikmeleri: 2 girişli 20 ps, 3 girişli 25 ps, 4 girişli 30 ps; 1 ps adımlı saf gecikme."""
from ortak import *
N2, N3, N4 = 20, 25, 30


def nandpfd(tR, tV, son, tip=1, td=0, dol=.5, TR=2000):
    """tip 1: sıfırlama çıkış kapısına da girer; tip 2: yalnız mandal üzerinden. Düşen kenarlar tR, tV. İzler sözlüğü (1 ps)."""
    g = {}; onc = 200; n = son + onc; kenar = lambda es: np.array([0 if any(e <= t - onc < e + dol*TR for e in es) else 1 for t in range(n)])
    R, V = kenar(tR), kenar(tV); d = {k: np.full(n, b) for k, b in dict(Rx=0, Ry=1, Rq=0, U=1, Vx=0, Vy=1, Vq=0, D=1, S=1).items()}; nd = lambda *a: 1 - int(all(a))
    for t in range(onc, n):
        a, b = t - N2, t - N3
        for p, I, o in (('R', R, 'U'), ('V', V, 'D')):
            x, y, q = p + 'x', p + 'y', p + 'q'; d[x][t] = nd(I[a], d[o][a]); d[q][t] = nd(d[y][a], d['S'][a]); d[y][t] = nd(d[x][a], d[q][a]); d[o][t] = nd(d[x][b], d[y][b], d['S'][b]) if tip == 1 else nd(d[x][a], d[y][a])
        c = t - N4 - td; d['S'][t] = nd(*(d[k][c] for k in ('Rx', 'Ry', 'Vx', 'Vy')))
    return dict(R=R[onc:], V=V[onc:], **{k: v[onc:] for k, v in d.items()})


def olc(tip, td):
    s = nandpfd([100], [500], 1000, tip, td); return ((s['U'] == 0) & (s['D'] == 0)).sum(), (s['S'] == 0).sum()


def ort(fark, tip, td, TR=1000):
    """Sürekli rejimde UP-DN ortalaması (UP = U'nun tersi); ilk periyotlar atılır."""
    k = np.arange(8)*TR + 100; s = nandpfd(k, k + fark, 8*TR, tip, td, TR=TR); w = slice(5*TR, 8*TR); return (s['D'][w].astype(float) - s['U'][w]).mean()


def nand(a, x, y, gir, cik, c=BK, h=9.):
    """Sol kenarı x, merkezi y. gir: (ad, renk) listesi, yukarıdan aşağı; cik: (ad, renk)."""
    t = np.linspace(-np.pi/2, np.pi/2, 40); a.plot([x + 5, x, x, x + 5], [y + h/2, y + h/2, y - h/2, y - h/2], color=c, lw=1.6); a.plot(x + 5 + 4.2*np.cos(t), y + h/2*np.sin(t), color=c, lw=1.6); a.add_patch(plt.Circle((x + 10.1, y), .9, fc='none', ec=c, lw=1.5))
    for i, (n, q) in enumerate(gir): z = y + h*(.5 - (i + .5)/len(gir)); a.plot([x - 3, x], [z, z], color=q, lw=1.5); txt(a, x - 3.8, z, n, q, fs=10, ha='right')
    if cik: a.plot([x + 11, x + 14], [y, y], color=cik[1], lw=1.5); txt(a, x + 14.8, y, cik[0], cik[1], fs=10.5, ha='left')


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.9, 118, 62); S = ('RST', BK)
    for y, s, c, g, o in ((46, 1, COB, 'R', r'$\overline{UP}$'), (16, -1, ACC, 'V', r'$\overline{DN}$')):
        x_, y_, q_ = ((f'${g}_{k}$', c) for k in 'xyq'); nand(a, 9, y, [(f'${g}$', c), (o, c)], x_); nand(a, 39, y + 7*s, [x_, q_], y_); nand(a, 39, y - 6*s, [y_, S], q_); nand(a, 69, y + 7*s, [x_, y_, S], (o, c), h=11)
    nand(a, 69, 31, [('$R_x$', COB), ('$R_y$', COB), ('$V_x$', ACC), ('$V_y$', ACC)], None, h=13); a.plot([80, 85], [31, 31], color=BK, lw=1.5); box(a, 89, 31, 8, 7, '$t_d$'); arr(a, (93, 31), (100, 31)); txt(a, 104.5, 31, 'RST'); txt(a, 44, 31, T('mandallar', 'latches'), GR); txt(a, 14, 31, T('giriş', 'input'), GR); out(fig, 'p7-49-devre', False)
    fig, ax = plt.subplots(6, 2, figsize=(9.4, 5.4), sharex=True)
    for j, tip in enumerate((1, 2)):
        s = nandpfd([60], [160], 560, tip, 0)
        for x, k, c, n in zip(ax[:, j], ('R', 'V', 'Vx', 'S', 'U', 'D'), (COB, ACC, ACC, BK, COB, ACC), ('$R$', '$V$', '$V_x$', 'RST', r'$\overline{UP}$', r'$\overline{DN}$')): x.plot(np.arange(560), s[k], color=c, lw=2); x.set_ylim(-.25, 1.25); x.set_yticks([]); x.spines[['top', 'right']].set_visible(False); (x.set_ylabel(n, rotation=0, labelpad=20, va='center') if j == 0 else None)
        o = np.nonzero((s['U'] == 0) & (s['D'] == 0))[0]; [x.axvspan(o[0], o[-1] + 1, color=GR, alpha=.25, lw=0) for x in ax[:, j]]; ax[0, j].set_title(T(('sıfırlama çıkışa da girer', 'sıfırlama yalnız mandaldan')[j], ('reset also at the output gate', 'reset only through the latch')[j]) + f': {len(o)} ps', fontsize=10.5); ax[5, j].set_xlabel(T('zaman (ps)', 'time (ps)')); ax[5, j].set_xlim(0, 420)
    out(fig, 'p7-49-dalga')
    for tip, td in ((1, 0), (1, 40), (1, 100), (2, 0), (2, 40)): print('tip', tip, 'td', td, 'ortusme, reset', olc(tip, td))
    for tip, td in ((1, 0), (1, 40), (2, 0)): print(tip, td, [(f, round(ort(f, tip, td), 3)) for f in (0, 5, -5, 100, 700, 860, 890, 900, 910, 920, 930, 940, 950, 960, 980)])
