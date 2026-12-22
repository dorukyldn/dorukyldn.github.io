"""A7-47 şekilleri: dersteki 900 MHz piramit horn: boya göre verim; sabit boyda ağza göre yönlülük (dalga kılavuzu yüksekliği 120 mm varsayıldı)."""
from ortak import *
from horn import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; L = np.linspace(50, 450, 120)
    for f, c in ((.82, COB), (.96, ACC)): a.plot(L, [100*piramit(450, 320, 240, 120, x, 299.79/f)[2] for x in L], color=c, lw=2.3, label=f'{f*1000:.0f} MHz')
    a.set_ylim(0, 90); a.set_xlabel(T('horn boyu (mm)', 'horn length (mm)')); a.set_ylabel(T('ağız verimi (%)', 'aperture efficiency (%)')); a.legend(frameon=False, fontsize=10, loc='lower right'); f = np.linspace(.7, 1.6, 100)
    for A, c in ((360, GR), (450, COB), (540, ACC)): b.plot(f, [10*np.log10(piramit(A, A*32/45, 240, 120, 250, 299.79/q)[3]) for q in f], color=c, lw=2.3, label=f'{A} × {A*32/45:.0f} mm')
    b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); b.legend(frameon=False, fontsize=10, loc='lower right'); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a7-47-horn')
