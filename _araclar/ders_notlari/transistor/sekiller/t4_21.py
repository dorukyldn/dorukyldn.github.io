"""T4-21 şekilleri: gürültü sayısının akım ve parmak enine bağlılığı; modülasyon katkısı ve hareketlilik."""
from t3_20 import *


def nfmin(Wf, f=1e10, g=.25, cgs=1e-12, rs=.5, L=.25, t=.5, bas=0., k=2.5):
    """Yaklaşık en küçük gürültü sayısı (dB); Wf µm, rs Ω·mm."""
    rg = 3e-2*Wf/(3*(L*t + bas*t))*Wf*1e-3; return 10*np.log10(1 + k*2*np.pi*f*cgs*np.sqrt((rs + rg)/g))


def mob(T, ni=0.):
    """GaAs hareketliliği (cm²/V·s): optik fonon + akustik fonon + iyonlaşmış katkı (ni, 10¹⁷ cm⁻³)."""
    op = 9400*(np.exp(420/T) - 1)/(np.exp(1.4) - 1); ak = 2.5e6*(T/77.)**-1; r = 1/op + 1/ak + 1/2.5e6; r = r + (ni/(5.5e3*(T/77.)**1.2) if ni else 0); return 1/r


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); x = np.linspace(.015, 1, 300); y = .233*np.sqrt(x)/(1 - np.exp(-x/.12)); y = y/y.min()*.18; a = ax[0]; nf = 10*np.log10(1 + y); a.plot(100*x, nf, color=COB, lw=2.4); i = np.argmin(nf); a.plot([100*x[i]], [nf[i]], 'o', color=ACC); a.text(100*x[i] + 4, nf[i] - .07, T('en iyi nokta ≈ %', 'best point ≈ ') + f'{100*x[i]:.0f}' + T('', ' %'), color=ACC); a.set_ylim(.4, 2); a.set_xlabel(T('$I_D$ / en büyük akım (%)', '$I_D$ / maximum current (%)')); a.set_ylabel('$NF_{min}$ (dB)')
    w = np.linspace(5, 200, 200); a = ax[1]
    for b, c, l in ((0., GR, T('düz kapı', 'plain gate')), (1., COB, T('mantar kapı', 'mushroom gate'))): a.plot(w, nfmin(w, bas=b), color=c, lw=2.4, label=l); print(l, [(z, round(float(nfmin(z, bas=b)), 2)) for z in (25, 75, 150)])
    a.set_xlabel(T('parmak eni (µm)', 'finger width (µm)')); a.set_ylabel('$NF_{min}$ (dB)'); a.set_ylim(.4, 2); a.legend(frameon=False); fmt(*ax); out(fig, 't4-21-gurultu')
    fig, a = canvas(9.4, 3.7, 124, 48); rng = np.random.default_rng(3)
    for x0, l in ((2, T('katkılı kanal (MESFET)', 'doped channel (MESFET)')), (66, T('ayrılmış katkı (HEMT)', 'separated doping (HEMT)'))):
        kat(a, x0, x0 + 56, 4, 40, COB, .14); txt(a, x0 + 28, 44, l, BK, 11.5)
        if x0 > 10: kat(a, x0, x0 + 56, 22, 40, ACC, .16); txt(a, x0 + 28, 8, 'GaAs', COB, 11); txt(a, x0 + 9, 36.5, 'AlGaAs', ACC, 11); P = [(x0 + 5 + 7.6*i, 29 + 1.4*(i % 2)) for i in range(7)]; Y = np.full(40, 18.); X = np.linspace(x0 + 3, x0 + 52, 40)
        else: P = [(x0 + 8 + 9.5*i, 12 + 20*((i*7) % 5)/4) for i in range(5)]; X = np.array([4, 12, 17, 27, 33, 44, 52, 56]); Y = np.array([20, 26, 17, 25, 14, 27, 19, 22])
        a.plot(X, Y, color=COB, lw=2.2); arr(a, (X[-2], Y[-2]), (X[-1] + 1.4, Y[-1]), c=COB)
        for px, py in P: a.add_patch(plt.Circle((px, py), 2, fc=ACC, lw=0, zorder=5)); a.text(px, py - .1, '+', color='#ffffff', ha='center', va='center', fontsize=11, zorder=6)
    txt(a, 92, 13.4, T('elektron gazı', 'electron gas'), COB, 10.5); out(fig, 't4-21-ayri')
    t = np.linspace(20, 400, 200); fig, a = plt.subplots(figsize=(7.4, 3.9)); a.plot(t, mob(t), color=COB, lw=2.4, label=T('ayrılmış katkı', 'separated doping')); a.plot(t, mob(t, 1.), color=GR, lw=2.4, label=T('kanalda 10¹⁷ cm⁻³ katkı', '10¹⁷ cm⁻³ in the channel')); a.set_yscale('log'); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('hareketlilik (cm²/V·s)', 'mobility (cm²/V·s)')); a.legend(frameon=False); fmt(a); out(fig, 't4-21-hareket'); print('mob', [(z, int(mob(z)), int(mob(z, 1.))) for z in (300, 77, 20)])
