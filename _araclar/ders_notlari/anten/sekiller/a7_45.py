"""A7-45 şekilleri: E düzlemi sektörel hornda faz hatasının geometrisi; ağza göre yönlülük ve faz hatasına göre örüntü."""
from ortak import *
from horn import *

if __name__ == '__main__':
    fig, a = canvas(9, 4, 9, 4); y0 = 2.; ap = (1.1, y0); xo = 6.4; hb = 1.45; R1 = xo - ap[0]; xb = ap[0] + R1*.35/hb
    a.plot([0.2, xb, xo], [y0 + .35, y0 + .35, y0 + hb], color=BK, lw=3); a.plot([0.2, xb, xo], [y0 - .35, y0 - .35, y0 - hb], color=BK, lw=3); a.plot([ap[0], xb], [y0, y0 + .35], color=GR, lw=1, ls='--'); a.plot([ap[0], xb], [y0, y0 - .35], color=GR, lw=1, ls='--'); a.plot([ap[0], xo], [y0]*2, color=GR, lw=1, ls='--')
    f = np.linspace(-np.arctan(hb/R1), np.arctan(hb/R1), 90); a.plot(ap[0] + R1*np.cos(f), y0 + R1*np.sin(f), color=COB, lw=2.4); a.plot([xo]*2, [y0 - hb, y0 + hb], color=ACC, lw=1.6, ls='--'); dot(a, *ap)
    txt(a, 3.9, y0 + .2, 'ρ₁', fs=13); txt(a, .95, y0 - .75, T('faz merkezi', 'phase centre'), GR, fs=10.5); a.annotate('', (6.95, y0 - hb), (6.95, y0 + hb), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.3)); txt(a, 7.2, y0, 'b₁', fs=13); txt(a, 4.6, 3.72, T('eş fazlı yüzey (yay)', 'equal-phase surface (arc)'), COB, fs=10.5); arr(a, (5.55, 3.55), (6.12, 3.15), c=COB, lw=1.2); txt(a, 7.75, 3.72, T('ağız düzlemi', 'aperture plane'), ACC, fs=10.5); arr(a, (7.1, 3.62), (6.45, 3.3), c=ACC, lw=1.2); txt(a, 8.1, .5, 'δ ≈ b₁² / 8ρ₁', fs=12); arr(a, (7.35, .5), (6.36, .62), lw=1.2); out(fig, 'a7-45-geometri', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9)); a, b = ax; w = np.linspace(.3, 20, 500)
    for rho, y in ((6, 9.5), (20, 34), (100, 104)):
        g = np.array([4*np.pi*ET*x*verim(x*x/8/rho) for x in w]); a.plot(w, g, color=COB, lw=2.2); a.text(20.2, g[-1], f'{rho} λ', va='center', fontsize=10, color=COB)
        for s, c in ((.25, ACC), (.125, BK)): x = np.sqrt(8*s*rho); a.plot(x, 4*np.pi*ET*x*verim(s), 'o', color=c, ms=7)
    a.plot(w, 4*np.pi*ET*w, color=GR, lw=1.3, ls='--'); a.set_ylim(0, 130); a.set_xlim(0, 20); a.text(9.2, 119, T('faz hatası yok', 'no phase error'), color=GR, fontsize=10, ha='right'); a.plot([], [], 'o', color=ACC, label=T('90° (kitap)', '90° (textbook)')); a.plot([], [], 'o', color=BK, label='45°'); a.legend(frameon=False, fontsize=10, loc='lower right', bbox_to_anchor=(1, .36)); a.set_xlabel('b₁ / λ'); a.set_ylabel('λ D / a')
    th = np.radians(np.linspace(0, 90, 1801))
    for s, c, k in ((1/64, GR, '6°'), (1/8, BK, '45°'), (1/4, ACC, '90°')): d = desen(4, s, th); b.plot(4*np.sin(th), 20*np.log10(d/d[0] + 1e-4), color=c, lw=2.2, label=k)
    b.set_xlim(0, 3); b.set_ylim(-30, 0); b.set_xlabel('(b₁ / λ) sin θ'); b.set_ylabel(T('E düzlemi (dB)', 'E plane (dB)')); b.legend(frameon=False, fontsize=10, title=T('kenarda faz hatası', 'phase error at the edge'), title_fontsize=10); fmt(*ax); fig.subplots_adjust(wspace=.3); out(fig, 'a7-45-yonluluk')
