"""A4-22 şekilleri: taban kalınlığına göre band ve verim; askıda ve ters yama yapıları."""
from ortak import *
from yama import *


def tas(er, H, td=0., f=3e9, W=None):
    h = H*C0/f; W = W or C0/2/f/np.sqrt((er + 1)/2); L = .47*C0/f/np.sqrt(er)
    for _ in range(40): L *= f0(er, W, L, h)/f
    return L, W, Q(er, W, L, h, f, td)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); H = np.linspace(.004, .06, 57)
    for er, c in ((1, GR), (2.2, COB), (4.4, BK), (10, ACC)): r = [tas(er, x)[2] for x in H]; n = 'εᵣ = ' + (f'{er:g}'.replace('.', ',') if LANG == 'tr' else f'{er:g}'); ax[0].plot(H, [100*q[3] for q in r], color=c, lw=2.2, label=n); ax[1].plot(H, [100*q[1] for q in r], color=c, lw=2.2, label=n); i = np.argmax([q[3] > .05 for q in r]); print(er, '%5 icin h/lam', H[i] if r[i][3] > .05 else None, 'verim', r[i][1], '0.02:', tas(er, .02)[2][1::2], 'sınır', .3/2/np.pi/er**.5)
    ax[0].axhline(5, color=GR, lw=1, ls='--'); ax[0].set_ylabel(T('band, VSWR < 2 (%)', 'bandwidth, VSWR < 2 (%)')); ax[1].set_ylabel(T('ışıma verimi (%)', 'radiation efficiency (%)')); ax[1].set_ylim(0, 102); ax[0].legend(frameon=False, fontsize=10)
    for a in ax: a.set_xlabel('h / λ₀')
    fmt(*ax); fig.subplots_adjust(wspace=.26); out(fig, 'a4-22-kalinlik')
    fig, a = canvas(10.4, 3.1, 130, 38)
    for x, n in ((3, T('askıda', 'suspended')), (47, T('ters', 'inverted')), (91, T('yalnız metal', 'metal only'))):
        a.plot([x, x + 36], [6, 6], color=BK, lw=3.2); txt(a, x + 18, 35, n, fs=12); y = 21
        if x < 90: a.fill([x + 2, x + 34, x + 34, x + 2], [y, y, y + 4, y + 4], color='#c9cfda')
        yy = y + 4.4 if x == 3 else y - .4; a.plot([x + 8, x + 28], [yy, yy], color=COB, lw=4.5); a.plot([x + 14, x + 14], [1, yy], color=ACC, lw=2.6); txt(a, x + 24, 13, T('hava', 'air'), GR, 10.5)
        if x == 91: a.plot([x + 18, x + 18], [6, yy], color=BK, lw=3)
    out(fig, 'a4-22-askida', False)
    f = 1.8e9; h = .06
    for h in (5e-3, 6e-3, 7e-3, 8e-3, 9e-3, 1e-2):
        L = .07
        for _ in range(60): L = (C0/2/f - 2*.9*h)
        q = Q(1., L, L, h, f); print('hava 1.8 GHz h', h, 'L', L*1e3, 'BW%', q[3]*100, 'R', q[2], 'toprak', (L + 12*h)*1e3, 'D', 10*np.log10(D(L, L, f)))
    for er in (2.3, 4.3): d, h = 2., .159; e_ = er*(h + d)/(h + er*d); print(er, 'es', e_, 'f kayma', 1/np.sqrt(e_))
    for er in (1, 2.32, 4.4): h = .159; f = 2.4415; a_ = 8.791/f/np.sqrt(er*.96 if er > 1 else 1); print('dairesel ae', er, a_, a_ - h/np.sqrt(er))
