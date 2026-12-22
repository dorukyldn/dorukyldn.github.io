"""A7-48 şekilleri: konik hornda çapa göre yönlülük; iki kipli hornda ağız alanı ve örüntü."""
from ortak import *
from horn import *

if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(7, 3.8)); d = np.linspace(.8, 14, 160)
    for L in (2, 5, 10, 20, 50):
        D = 10*np.log10([konik(q, L)[0] for q in d]); m = d < min(14, 1.75*np.sqrt(3*L)); a.plot(d[m], D[m], color=COB, lw=2.1); a.text(d[m][-1] + .12, D[m][-1], f'{L} λ', color=COB, fontsize=10, va='center')
        for s, c in ((3/8, ACC), (1/8, BK)): q = np.sqrt(8*s*L); a.plot(q, 10*np.log10(konik(q, L)[0]), 'o', color=c, ms=6.5)
    a.plot(d, 10*np.log10(.837*(np.pi*d)**2), color=GR, lw=1.3, ls='--', label=T('faz hatası yok', 'no phase error')); a.plot([], [], 'o', color=ACC, label=T('135° (kitap)', '135° (textbook)')); a.plot([], [], 'o', color=BK, label='45°'); a.set_xlim(0, 15); a.set_ylim(5, 33); a.set_xlabel(T('ağız çapı / λ', 'aperture diameter / λ')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fmt(a); out(fig, 'a7-48-konik')
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; th = np.radians(np.linspace(0, 50, 126)); j = X.shape[0]//2; E0, E1 = agiz('TE11'), agiz('TE11', .5)
    a.plot(Y[:, j], E0[1][:, j]/E0[1][j, j], color=GR, lw=2.2, label=T('tek kip, E', 'single mode, E')); a.plot(Y[:, j], E1[1][:, j]/E1[1][j, j], color=COB, lw=2.4, label=T('iki kip, E', 'dual mode, E')); a.plot(X[j], E1[1][j]/E1[1][j, j], color=ACC, lw=1.8, ls='--', label=T('iki kip, H', 'dual mode, H')); a.set_ylim(0, 1.45); a.set_xlabel(T('ağızda konum / yarıçap', 'position in aperture / radius')); a.set_ylabel(T('alan (merkeze göre)', 'field (relative to centre)')); a.legend(frameon=False, fontsize=9.5, ncol=3, loc='upper center', columnspacing=1, handlelength=1.4)
    (e0, h0), D0 = daire(E0, 4, 0, th); (e1, h1), D1 = daire(E1, 4, 0, th); print(D0/(4*np.pi)**2, D1/(4*np.pi)**2); g = np.degrees(th); b.plot(g, e0, color=GR, lw=2.2); b.plot(g, e1, color=COB, lw=2.4); b.plot(g, h1, color=ACC, lw=1.8, ls='--'); b.set_ylim(-40, 0); b.set_xlim(0, 50); b.set_xlabel(T('eksenden açı (°)', 'angle from the axis (°)')); b.set_ylabel(T('örüntü (dB)', 'pattern (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a7-48-ikikip')
