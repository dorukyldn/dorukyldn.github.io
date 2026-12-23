"""R1-02 şekilleri: rezonans yakınında yaklaşık empedans, kayıp yolları, yarı güç bandı, iç Q belirsizliği."""
from r1_01 import *


def yakin_par(x, Q): return Q*Z0/(1 + 2j*Q*x)
def yakin_ser(x, Q): return Z0/Q*(1 + 2j*Q*x)


if __name__ == '__main__':
    # 1) reaktansın işareti ve yaklaşık ifade
    Q = 10; x = np.linspace(-.25, .25, 1001); d = 1 + x
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 4))
    for a, tam, yak, n, alt, ust in ((ax[0], zser(d, Q), yakin_ser(x, Q), T('seri RLC', 'series RLC'), T('kapasitif', 'capacitive'), T('endüktif', 'inductive')),
                                     (ax[1], zpar(d, Q), yakin_par(x, Q), T('paralel RLC', 'parallel RLC'), T('endüktif', 'inductive'), T('kapasitif', 'capacitive'))):
        a.axvspan(-25, 0, color=COB, alpha=.06, lw=0); a.plot(x*100, abs(tam), color=COB, lw=2.2, label=T('tam', 'exact')); a.plot(x*100, abs(yak), color=ACC, lw=1.8, ls='--', label=T('yaklaşık', 'approximate'))
        m = abs(tam).max()*1.32; a.set_ylim(0, m); a.margins(x=0); a.set_title(n, fontsize=11.5)
        a.text(-24, m*.93, alt, fontsize=10, color=GR); a.text(24, m*.93, ust, fontsize=10, color=GR, ha='right')
        a.set_xlabel(T('rezonanstan sapma (%)', 'offset from resonance (%)')); a.set_ylabel(r'$|Z_{in}|$ (Ω)')
    ax[0].legend(frameon=False, fontsize=10, loc='lower left'); fmt(*ax); out(fig, 'r1-02-yaklasik')

    # 2) kayıp yolları
    fig, a = canvas(9.2, 3.7, 100, 41)
    box(a, 50, 21, 24, 11, T('rezonatörde\ndepolanan enerji', 'energy stored in\nthe resonator'), COB, 11)
    for y, t in ((35, T('iletken kaybı', 'conductor loss')), (21, T('dielektrik kaybı', 'dielectric loss')), (7, T('ışıma', 'radiation'))):
        box(a, 14, y, 24, 7.5, t)
    arr(a, (44, 26.5), (44, 35), (26, 35)); arr(a, (38, 21), (26, 21)); arr(a, (44, 15.5), (44, 7), (26, 7))
    box(a, 87, 21, 22, 11, T('besleme hattı ve\nölçüm aygıtı', 'feed line and\ninstruments'), ACC, 10.5); arr(a, (62, 21), (76, 21), c=ACC)
    txt(a, 69, 25, r'$Q_c$', ACC, 13); txt(a, 34, 38, r'$Q_i$', BK, 13); txt(a, 87, 11, T('dış kayıp', 'external loss'), GR, 10); txt(a, 34, 3.6, T('iç kayıp', 'internal loss'), GR, 10)
    out(fig, 'r1-02-kayip')

    # 3) yarı güç bandı
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9)); x = np.linspace(-.03, .03, 1601); Q = 50
    a.plot(x*100, 1/abs(1 + 2j*Q*x), color=COB, lw=2.2); y = 1/np.sqrt(2)
    a.plot([-1, 1], [y, y], 'o', color=ACC, ms=6.5); a.annotate('', (-1, y), (1, y), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1.6, shrinkA=4, shrinkB=4)); a.text(0, y - .1, T('band = 1/Q = %2', 'BW = 1/Q = 2%'), ha='center', color=ACC, fontsize=10)
    a.set_yticks([0, .25, .5, .707, 1]); a.set_ylim(0, 1.08); a.set_ylabel(r'$|Z_{in}|/R$'); a.set_title(T('paralel RLC, Q = 50', 'parallel RLC, Q = 50'), fontsize=11.5)
    for q, c in ((20, GR), (50, COB), (200, ACC)): b.plot(x*100, 1/abs(1 + 2j*q*x)**2, color=c, lw=2, label=f'Q = {q}')
    b.axhline(.5, color=GR, lw=.9, ls='--'); b.set_ylim(0, 1.08); b.set_ylabel(T('göreli güç', 'relative power')); b.legend(frameon=False, fontsize=10); b.set_title(T('Q büyüdükçe tepe daralır', 'the peak narrows as Q grows'), fontsize=11.5)
    for u in (a, b): u.set_xlabel(T('rezonanstan sapma (%)', 'offset from resonance (%)')); u.margins(x=0)
    fmt(a, b); out(fig, 'r1-02-band')

    # 4) QL'deki %1 hatanın Qi'ye yansıması (gerçek Qi = 1e6)
    fig, a = plt.subplots(figsize=(8.4, 4)); Qi = 1e6; Qc = np.logspace(4.02, 7, 500); QL = 1/(1/Qi + 1/Qc)
    alt = 1/(1/(QL*.99) - 1/Qc); t = 1/(QL*1.01) - 1/Qc; ust = np.where(t > 1/2e7, 1/np.maximum(t, 1/2e7), 2e7)
    a.fill_between(Qc, alt/1e6, ust/1e6, color=COB, alpha=.2, lw=0); a.plot(Qc, alt/1e6, color=COB, lw=1.6); a.plot(Qc, ust/1e6, color=COB, lw=1.6); a.axhline(1, color=ACC, lw=1.8)
    a.set_xscale('log'); a.set_ylim(.4, 2); a.set_xlim(Qc[0], 1e7); a.text(8e6, 1.05, T('gerçek değer', 'true value'), color=ACC, ha='right', fontsize=10.5)
    a.axvline(1e6, color=GR, lw=1, ls='--'); a.text(1.07e6, 1.86, r'$Q_c = Q_i$', color=GR, fontsize=10.5)
    a.set_xlabel(T('bağlaşım kalite faktörü $Q_c$', 'coupling quality factor $Q_c$')); a.set_ylabel(T('hesaplanan $Q_i$ (milyon)', 'extracted $Q_i$ (million)')); fmt(a); out(fig, 'r1-02-belirsizlik')
    for e in (.01, .05, .1): print(e, 'hata %', (2*e/((1 + e) - 1/(1 + e)) - 1)*100)
    for q in (1e4, 1e5, 1e6, 1e7):
        l = 1/(1/Qi + 1/q); g = 1/(1.01*l) - 1/q
        print(f'{q:.0e} QL {l:.0f} BW {F0/l/1e3:.1f} kHz tau {l/W0*1e6:.3f} us  Qi {1/(1/(.99*l) - 1/q):.0f} -', f'{1/g:.0f}' if g > 1e-12 else 'sonsuz')
