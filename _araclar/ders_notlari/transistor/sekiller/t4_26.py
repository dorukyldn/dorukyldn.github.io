"""T4-26 şekilleri: çok parmaklı yerleşim; kapı parmağında faz gecikmesi."""
from t4_25 import *


def parmak(W, f, R=48., L=.7e-9, C=1.2e-12):
    """Ucu açık kapı parmağında ortalama gerilim / giriş gerilimi (W mm, birimler mm başına)."""
    w = 2*np.pi*f; g = np.sqrt((R + 1j*w*L)*1j*w*C); return np.tanh(g*W)/(g*W)


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.4, 122, 57); kat(a, 8, 104, 6, 11, ACC, .85); txt(a, 113, 8.5, T('kapı yolu', 'gate bus'), ACC, 10.5); kat(a, 8, 104, 47, 53, BK, .85); txt(a, 113.5, 50, T('savak yolu', 'drain bus'), BK, 10.5)
    for i in range(5): x = 10 + 21*i; kat(a, x, x + 8, 15, 43, COB, .6); a.add_patch(plt.Circle((x + 4, 29), 2.2, fc='#ffffff', ec=BK, lw=1.4, zorder=5)); txt(a, x + 4, 38, 'S', BK, 11)
    for i in range(4):
        x = 10 + 21*i; kat(a, x + 12.5, x + 16.5, 17, 47, BK, .6); txt(a, x + 14.5, 38, 'D', '#ffffff', 11)
        for u in (10.2, 18.8): a.plot([x + u]*2, [11, 43], color=ACC, lw=2.6)
        a.plot([x + 8, x + 21], [22.5, 22.5], color=COB, lw=4, alpha=.9, zorder=6)
    txt(a, 113, 22.5, T('hava köprüsü', 'air bridge'), COB, 10.5); txt(a, 113, 29, T('arka delik', 'back via'), BK, 10.5); a.annotate('', (5, 11), (5, 43), arrowprops=dict(arrowstyle='<|-|>', color=GR)); txt(a, 1.8, 27, '$W$', GR, 12); a.set_ylim(3, 56); out(fig, 't4-26-yerlesim')
    W = np.linspace(.005, .6, 300); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9))
    for f, c in ((10e9, COB), (30e9, MOR), (94e9, ACC)):
        b = lambda f: np.sqrt((48 + 2j*np.pi*f*.7e-9)*2j*np.pi*f*1.2e-12).imag; ax[0].plot(W*1e3, np.degrees(b(f)*W), color=c, lw=2.3, label=f'{f/1e9:.0f} GHz'); print('20 derece um', np.radians(20)/b(f)*1e3)
        w = 2*np.pi*f; g = np.sqrt((48 + 1j*w*.7e-9)*1j*w*1.2e-12); lg = 2*np.pi/g.imag; z = [float(20*np.log10(abs(parmak(q, f)))) for q in (.075, .15, .3)]; print(f/1e9, 'lam_g mm', lg, 'lam0', 300/(f/1e9), 'W10', .1*lg*1e3, 'lam0/200 um', 1.5e3/(f/1e9)*1.0, 'dB', z, 'duz', [float(20*np.log10(abs(parmak(q, f, R=240)))) for q in (.075, .15)])
    ax[0].set_ylim(0, 90); ax[0].axhline(20, color=GR, lw=1.2, ls=':'); ax[0].text(607, 20, '20°', color=GR, va='center'); ax[0].set_xlim(0, 600); ax[0].legend(frameon=True, framealpha=.0, loc='lower right', bbox_to_anchor=(1.0, .24), fontsize=10); ax[0].set_xlabel(T('parmak eni (µm)', 'finger width (µm)')); ax[0].set_ylabel(T('uçtan uca faz farkı (°)', 'end-to-end phase (°)')); a = ax[1]; n = np.arange(1, 9)
    for l, c in ((.2, COB), (.4, MOR), (.7, ACC)): a.plot(2**n, 10*np.log10(2**n) - l*n, 'o-', color=c, lw=2, label=dec(l) + T(' dB / kademe', ' dB / stage'))
    a.plot(2**n, 10*np.log10(2**n), color=GR, lw=1.3, ls='--', label=T('kayıpsız', 'lossless')); a.set_xscale('log', base=2); a.legend(frameon=False, fontsize=10); a.set_xlabel(T('hücre sayısı', 'number of cells')); a.set_ylabel(T('toplam güç artışı (dB)', 'total power gain (dB)')); fmt(*ax); a.set_xticks([2, 8, 32, 128]); a.set_xticklabels(['2', '8', '32', '128']); out(fig, 't4-26-kayip')
    print('32mm', 32/.15, 'RL', 14/.6/32)
