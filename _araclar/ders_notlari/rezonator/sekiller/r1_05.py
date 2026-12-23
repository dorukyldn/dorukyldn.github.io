"""R1-05 şekilleri: eşdüzlemsel hat kesiti, rezonatör yerleşimleri, karakteristik empedans, bağlaşım."""
from r1_04 import *


def K(k):
    """Birinci tür tam eliptik integral (aritmetik-geometrik ortalama)."""
    a, b = 1.0, np.sqrt(1 - k*k)
    for _ in range(40): a, b = (a + b)/2, np.sqrt(a*b)
    return np.pi/(2*a)


def cpw(W, S, er=11.8):
    """Kalın alttaş, çok ince iletken: (Z0, etkin dielektrik sabiti)."""
    k = W/(W + 2*S); e = (1 + er)/2
    return 30*np.pi/np.sqrt(e)*K(np.sqrt(1 - k*k))/K(k), e


def ck(Qc, Z=Z0, w=W0): return np.sqrt(np.pi/(2*Qc))/(w*Z)


if __name__ == '__main__':
    # 1) kesit
    fig, a = canvas(9, 3.6, 100, 40); a.add_patch(plt.Rectangle((2, 3), 96, 17, fc=COB, alpha=.1, ec='none'))
    for x, w in ((2, 26), (40, 20), (72, 26)): a.add_patch(plt.Rectangle((x, 20), w, 2.4, fc=ACC if x == 40 else GR, ec='none'))
    for s in (1, -1):
        for r in (1, 1.75, 2.6):
            t = np.linspace(.0, np.pi, 60); m = 50 + s*16
            u, v = m + 6*r*np.cos(t)*(1 if r == 1 else 1), 5.2*r*np.sin(t)*.95
            a.plot(u, 22.4 + v, color=COB, lw=1.1, alpha=.8); a.plot(u, 20 - v, color=COB, lw=1.1, alpha=.8)
    a.annotate('', (40, 25.2), (60, 25.2), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.3)); txt(a, 50, 28, 'W', fs=12)
    for x in (28, 60): a.annotate('', (x, 21.2), (x + 12, 21.2), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.3)); txt(a, x + 6, 24, 'S', fs=12)
    txt(a, 10, 26, T('toprak', 'ground'), GR); txt(a, 90, 26, T('toprak', 'ground'), GR); txt(a, 11, 7, T('alttaş, $ε_r$', 'substrate, $ε_r$')); txt(a, 10, 37, T('boşluk', 'vacuum')); out(fig, 'r1-05-kesit')

    # 2) üç rezonatör ve askı düzeni
    fig, a = canvas(9.4, 4.3, 100, 45)
    def hat(p, gap=1.1, w=1.1, c=COB, uc=(1, 1)):
        p = np.array(p, float); a.plot(p[:, 0], p[:, 1], color=c, lw=3, solid_capstyle='butt', solid_joinstyle='round')
        for q, u in ((p[0], uc[0]), (p[-1], uc[1])):
            if u == 0: a.plot([q[0], q[0]], [q[1] - 2, q[1] + 2], color=ACC, lw=3)
    for y, uc, n, x1 in ((38, (1, 1), T('açık-açık, λ/2', 'open-open, λ/2'), 36), (26, (0, 0), T('kısa-kısa, λ/2', 'short-short, λ/2'), 36), (14, (1, 0), T('açık-kısa, λ/4', 'open-short, λ/4'), 20)):
        hat([(4, y), (x1, y)], uc=uc)
        for s in (2, -2): a.plot([4 if uc[0] == 0 else 2.6, x1 if uc[1] == 0 else x1 + 1.4], [y + s]*2, color=GR, lw=1.2)
        if uc[0]: a.plot([2.6]*2, [y - 2, y + 2], color=GR, lw=1.2)
        if uc[1]: a.plot([x1 + 1.4]*2, [y - 2, y + 2], color=GR, lw=1.2)
        txt(a, 20, y - 5, n, fs=10.5)
    a.plot([50, 98], [38, 38], color=BK, lw=4); txt(a, 74, 42, T('ortak besleme hattı', 'shared feed line'))
    for i, x in enumerate((53, 65, 77, 89)):
        n = 3 + i % 2; pts = [(x, 35.6), (x + 7, 35.6)]; y = 35.6
        g = 7
        for j in range(4): y -= 4 + .45*i; pts += [(pts[-1][0], y), (x if pts[-1][0] > x else x + g, y)]
        p = np.array(pts); a.plot(p[:, 0], p[:, 1], color=COB, lw=2.4); a.plot([p[-1, 0]]*2, [y - 1.6, y + 1.6], color=ACC, lw=3); txt(a, x + 3.5, 8, rf'$f_{4 - i}$', fs=12)
    txt(a, 74, 3, T('boy uzadıkça frekans düşer', 'longer line, lower frequency'), GR, 10); out(fig, 'r1-05-yerlesim')

    # 3) Z0 geometriye göre
    fig, a = plt.subplots(figsize=(8.4, 3.9)); r = np.linspace(.08, .9, 300)
    for er, c, n in ((11.8, COB, T('silisyum', 'silicon')), (9.9, ACC, T('safir (≈ 9,9)', 'sapphire (≈ 9.9)'))): a.plot(r, [cpw(x, (1 - x)/2, er)[0] for x in r], color=c, lw=2.2, label=n)
    z, e = cpw(10, 6); a.plot([10/22], [z], 'o', color=BK, ms=7); a.annotate(T('W = 10, S = 6 µm: ', 'W = 10, S = 6 µm: ') + dec(round(z, 1)) + ' Ω', (10/22, z), (.52, 72), fontsize=10.5, color=BK, arrowprops=dict(arrowstyle='-', color=GR))
    a.axhline(50, color=GR, lw=1, ls='--'); a.set_xlabel('W / (W + 2S)'); a.set_ylabel(r'$Z_0$ (Ω)'); a.set_ylim(15, 110); a.legend(frameon=False); fmt(a); out(fig, 'r1-05-empedans')
    print('Z0, eeff', z, e, 'f 11mm', c0/np.sqrt(e)/(2*11e-3)/1e9)
    for W, S in ((2, 1.2), (10, 6), (50, 30), (200, 120)): print(W, S, cpw(W, S))
    f1, f2 = [c0/np.sqrt((1 + x)/2)/22e-3/1e9 for x in (11.8, 11.45)]; print('soguk', f1, f2, f2/f1 - 1, cpw(10, 6, 11.45))

    # 4) bağlaşım kondansatörü ve Qc
    fig, a = plt.subplots(figsize=(8.4, 3.9)); C1 = np.logspace(-.7, 1.3, 200)
    for f, c in ((4e9, GR), (6e9, COB), (8e9, ACC)): a.loglog(C1, np.pi/(2*(2*np.pi*f*Z0*C1*1e-15)**2), color=c, lw=2.2, label=f'{f/1e9:g} GHz')
    a.axhspan(3e5, 3e6, color=GR, alpha=.12, lw=0); a.text(.21, 3.6e5, T('örnek $Q_i$ aralığı', 'example range of $Q_i$'), color=GR, fontsize=10); a.text(.21, 1.6e3, T('aşağısı: aşırı bağlaşım', 'below: overcoupled'), fontsize=10); a.text(19, 7e6, T('yukarısı: zayıf bağlaşım', 'above: undercoupled'), fontsize=10, ha='right')
    a.set_ylim(1e3, 2e7); a.set_xlim(.2, 20); a.set_xticks([.2, .5, 1, 2, 5, 10, 20]); a.xaxis.set_major_formatter(FMT); a.xaxis.set_minor_formatter(lambda *_: ''); a.set_xlabel(T('bağlaşım kapasitansı (fF)', 'coupling capacitance (fF)')); a.set_ylabel(r'$Q_c$'); a.legend(frameon=False, loc='center left', bbox_to_anchor=(0, .28)); fmt(a); out(fig, 'r1-05-baglasim')
    C4 = np.pi/(4*W0*Z0)
    for q in (1e4, 1e5, 1e6): print(q, 'Cc fF', ck(q)*1e15, 'kayma MHz', -ck(q)/(2*C4)*6000)
