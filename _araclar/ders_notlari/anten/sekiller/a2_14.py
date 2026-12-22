"""A2-14 şekilleri: yarık antenin beslenmesi ve boşluğu; Babinet ilkesiyle yarığın empedansı ve bandı."""
from ortak import *
from mom import dipol, C0
F0 = 5.8e9; l = C0/F0; K = 376.73**2/4


def yarik(L, w, f=F0): t = dipol(L, w/4, min(40, int(L/(2.4*w/4))//2*2)); return K/t.Zg(f, t.dugum((0, 0, 0)))


def rez(w): 
    a, b = .4*l, .5*l
    for _ in range(25): m = (a + b)/2; a, b = (m, b) if yarik(m, w).imag > 0 else (a, m)
    return (a + b)/2


if __name__ == '__main__':
    fig, a = canvas(10.4, 4, 130, 50); a.fill([5, 55, 55, 5], [9, 9, 41, 41], color='#d9dde5'); a.fill([12, 48, 48, 12], [23, 23, 27, 27], color='#fefefe'); a.plot([12, 48, 48, 12, 12], [23, 23, 27, 27, 23], color=BK, lw=1.6); a.fill([18, 21.5, 21.5, 18], [9, 9, 36, 36], color=ACC, alpha=.85); arr(a, (30, 20), (12, 20), c=GR); arr(a, (30, 20), (48, 20), c=GR); txt(a, 32, 16.6, T('boy ~ λ/2', 'length ~ λ/2'), fs=10); txt(a, 38, 32, T('kaydırılmış mikroşerit', 'offset microstrip'), ACC, 10); txt(a, 30, 46, T('üstten görünüş', 'top view'), fs=11.5)
    txt(a, 95, 46, T('kesit', 'cross-section'), fs=11.5); a.plot([70, 90], [30, 30], color=BK, lw=3); a.plot([100, 120], [30, 30], color=BK, lw=3); a.plot([74, 74, 116, 116], [30, 14, 14, 30], color=COB, lw=3); arr(a, (122, 22), (122, 30), c=GR); arr(a, (122, 22), (122, 14), c=GR); txt(a, 126, 22, 'λ/4', fs=10.5); txt(a, 95, 18, T('boşluk', 'cavity'), COB, 10.5); q = np.linspace(0, np.pi, 50)
    for r in (7, 11): a.plot(95 + r*np.cos(q), 30 + .9*r*np.sin(q), color=ACC, lw=1.6)
    txt(a, 112, 38, 'E', ACC, 11); out(fig, 'a2-14-yarik', False)
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); f = np.linspace(4.6, 7.4, 113)*1e9
    for w, c in ((.5, BK), (2, COB), (3, ACC)):
        L = rez(w*1e-3); Z = np.array([yarik(L, w*1e-3, q) for q in f]); R = yarik(L, w*1e-3).real; g = abs((Z - R)/(Z + R)); b = f[g < 1/3]; print(w, 'L mm', L*1e3, 'L/lam', L/l, 'R', R, 'BW%', (b.max() - b.min())/F0*100); n = (f'{w:g} mm'.replace('.', ',') if LANG == 'tr' else f'{w:g} mm'); ax[0].plot(f/1e9, Z.real, color=c, lw=2.1, label=n); ax[0].plot(f/1e9, Z.imag, color=c, lw=1.4, ls='--'); ax[1].plot(f/1e9, (1 + g)/(1 - g), color=c, lw=2.1, label=n)
    ax[0].set_ylabel(T('Z (Ω): R düz, X kesikli', 'Z (Ω): R solid, X dashed')); ax[1].set_ylabel(T('VSWR (kendi R değerine göre)', 'VSWR (referred to its own R)')); ax[1].set_ylim(1, 5); ax[1].axhline(2, color=GR, ls='--', lw=1.1); ax[0].legend(frameon=False, fontsize=9.5, title=T('yarık genişliği', 'slot width'), loc='lower left')
    for q in ax: q.set_xlabel(T('frekans (GHz)', 'frequency (GHz)'))
    fmt(*ax); out(fig, 'a2-14-hesap'); print('L=31,4', yarik(31.4e-3, 4e-3), 'λ', l*1e3)
