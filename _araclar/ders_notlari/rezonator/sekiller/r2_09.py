"""R2-09 şekilleri: tasarım akışı, kıvrımlı rezonatörlü çip, dönüş yarıçapı."""
from r1_08 import *


def yuvarla(p, r, n=14):
    """Köşeleri r yarıçaplı yaylarla yuvarlatır; (noktalar, uzunluk)."""
    p = [np.array(q, float) for q in p]; o = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        u, v = (a - b)/np.hypot(*(a - b)), (c - b)/np.hypot(*(c - b)); m = b + r*(u + v); t = np.linspace(0, np.pi/2, n)
        o += [m - r*v*np.cos(x) - r*u*np.sin(x) for x in t]
    o = np.array(o + [p[-1]]); return o, np.hypot(*np.diff(o, axis=0).T).sum()


def kivrim(x0, y0, w, s, L, r, kup=.35):
    """Bağlaşım kolu + kıvrımlı hat (mm); toplam yuvarlatılmış boy L olacak biçimde."""
    def yol(son, n):
        p = [(x0 + w/2 + kup, y0), (x0 + w/2, y0), (x0 + w/2, y0 - .25)]; y = y0 - .25; k = 1
        p[-1] = (x0 + w/2, y); x = x0 + w/2
        p += [(x0 + w, y)]; x = x0 + w
        for i in range(n):
            y -= s; p.append((x, y)); x = x0 if x > x0 + w/2 else x0 + w; p.append((x, y))
        y -= s; p.append((x, y)); p.append((x + (son if x < x0 + w/2 else -son), y)); return p
    for n in range(1, 60):
        lo, hi = 2*r + .01, w
        if yuvarla(yol(hi, n), r)[1] >= L:
            for _ in range(50): m = (lo + hi)/2; lo, hi = (m, hi) if yuvarla(yol(m, n), r)[1] < L else (lo, m)
            p = yol(m, n); return yuvarla(p, r) + (len(p) - 2,)


def cpw_t(W, S, er, h, t):
    """Sonlu alttaş ve film kalınlığı düzeltmeli etkin dielektrik sabiti ve Z0 (yaygın kapalı formül)."""
    kk = lambda k: K(k)/K(np.sqrt(1 - k*k)); k = W/(W + 2*S); k1 = np.sinh(np.pi*W/4/h)/np.sinh(np.pi*(W + 2*S)/4/h)
    e = 1 + (er - 1)/2*kk(k1)/kk(k); e -= .7*(e - 1)*t/S/(kk(k) + .7*t/S); return e, 30*np.pi/np.sqrt(e)/kk(k)


if __name__ == '__main__':
    # 1) akış
    fig, a = canvas(9.4, 2.9, 100, 31)
    A = (T('hedefler\n$f_0$, $Q_c$, $Z_0$', 'targets\n$f_0$, $Q_c$, $Z_0$'), T('W, S\n(empedans)', 'W, S\n(impedance)'), T('boy\n(frekans)', 'length\n(frequency)'), T('kod ile\nyerleşim', 'layout\nin code'), T('EM\nbenzetim', 'EM\nsimulation'))
    for i, t in enumerate(A): box(a, 10 + 20*i, 21, 15.5, 10, t, COB if i == 3 else BK, 10.5)
    for i in range(4): arr(a, (17.75 + 20*i, 21), (22.25 + 20*i, 21))
    arr(a, (90, 16), (90, 6), (50, 6), (50, 16), c=ACC); txt(a, 70, 3, T('boyu ve bağlaşımı düzelt', 'correct length and coupling'), ACC, 10); out(fig, 'r2-09-akis')

    # 2) çip
    fig, a = canvas(8.6, 5.4, 6.25, 4.1); a.add_patch(plt.Rectangle((.03, .03), 6.19, 4.04, fc=GR, alpha=.12, ec=GR)); yf = 3.55
    for s, x in ((1, .15), (-1, 6.1)): a.add_patch(plt.Polygon([(x, yf - .2), (x + s*.3, yf - .2), (x + s*.55, yf - .025), (x + s*.55, yf + .025), (x + s*.3, yf + .2), (x, yf + .2)], fc=ACC, ec='none'))
    a.plot([.65, 5.6], [yf, yf], color=ACC, lw=3); ls = []
    for i, f in enumerate((4.8, 4.9, 5.0, 5.1)):
        L_ = c0/np.sqrt(cpw_t(10, 6, 11.45, 350, .2)[0])/(2*f*1e9)*1e3; p, l, n = kivrim(.55 + 1.35*i, yf - .1, .95, .1, L_, .04); ls.append((f, L_, l, n)); a.plot(p[:, 0], p[:, 1], color=COB, lw=1.5); txt(a, 1.02 + 1.35*i, .75, dec(f) + ' GHz', fs=10.5); txt(a, 1.02 + 1.35*i, .45, dec(round(L_, 2)) + ' mm', GR, 10)
    txt(a, 3.1, 3.85, T('besleme hattı', 'feed line'), ACC, 10.5); out(fig, 'r2-09-cip'); print(ls)

    # 3) dönüş yarıçapı
    fig, ax = plt.subplots(1, 3, figsize=(9.4, 3.2))
    for a, r, t in zip(ax, (100, 50, 40), (T('r = 100 µm: sığmaz', 'r = 100 µm: does not fit'), T('r = 50 µm: sınır', 'r = 50 µm: the limit'), T('r = 40 µm: rahat', 'r = 40 µm: comfortable'))):
        p = [(-260, 100), (0, 100), (0, 0), (-260, 0)]; q, l = yuvarla(p, r); a.plot(*np.array(p).T, color=GR, lw=1, ls='--'); a.plot(q[:, 0], q[:, 1], color=ACC if r == 100 else COB, lw=3); a.set_aspect('equal'); a.axis('off'); a.set_xlim(-280, 40); a.set_ylim(-60, 160); a.set_title(t, fontsize=11.5)
        a.annotate('', (-225, 0), (-225, 100), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.2, shrinkA=2, shrinkB=2)); a.text(-215, 50, '100 µm', va='center', fontsize=10)
    out(fig, 'r2-09-yaricap')
    for W, S in ((6, 10), (10, 6)):
        for er in (11.45, 11.9): e, z = cpw_t(W, S, er, 350, .2); print(W, S, er, 'eeff', e, 'Z0', z, 'l 5GHz', c0/np.sqrt(e)/1e10*1e3)
    print('yansıma dB', 20*np.log10(abs((cpw_t(6, 10, 11.45, 350, .2)[1] - 50)/(cpw_t(6, 10, 11.45, 350, .2)[1] + 50))), 'köşe kısalması 40um', (2 - np.pi/2)*40)
