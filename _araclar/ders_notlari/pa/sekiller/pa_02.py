"""PA-02 şekilleri: harmonik kısa devreli çıkış, A/AB/B dalga biçimleri ve yük eğrisi, iletim açısı, kazanç ve geri çekilmede verim."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pa/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)
Vdd, Imax = 5.0, 0.5

def fourier(a):
    """İletim açısı a (rad), tepe Imax: (I_DC, I1) / Imax."""
    k = 1 - np.cos(a/2)
    return (2*np.sin(a/2) - a*np.cos(a/2))/(2*np.pi*k), (a - np.sin(a))/(2*np.pi*k)

def angle(iq):
    """Sakin akım iq (A), tepe Imax iken iletim açısı (rad)."""
    return 2*np.pi if iq >= Imax/2 else 2*np.arccos(-iq/(Imax - iq))

def sweep(iq, R=20.0, n=400):
    """Sürüşü (doğrusal akım genliği, A) tara: temel bileşen ve DC; gerilim ya da akım sınırında durur."""
    th = np.linspace(0, 2*np.pi, 4096, endpoint=False); out = []
    for s in np.linspace(1e-3, Imax, n):
        i = np.maximum(iq + s*np.cos(th), 0)
        i1, i0 = 2*np.mean(i*np.cos(th)), np.mean(i)
        if i1*R > Vdd*1.0005 or i.max() > Imax*1.0005: break
        out.append((s, i1, i0))
    return np.array(out).T

CL = [('A', 0.25, COB), ('AB', 0.125, GR), ('B', 0.0, ACC)]
NM = {k: T(f'{k} sınıfı', f'Class {k}') for k in ('A', 'AB', 'B')}

if __name__ == '__main__':
    # 1) Çıkış devresi: harmonikleri kısa devre eden paralel rezonatör
    d = schemdraw.Drawing(show=False); d.config(unit=2.2, fontsize=13)
    d += elm.Vdd().label('$V_{DD}$')
    d += elm.Inductor2().down().label(T('RF şok', 'RF choke'), loc='bottom')
    d += elm.Dot(); top = d.here
    d += elm.SourceI().down().label('$i_D(t)$', loc='bottom'); d += elm.Ground()
    d.move_from(top, 0, 0); d += elm.Line().right(0.9)
    d += elm.Capacitor().right().label(T('DC blok', 'DC block'))
    d += elm.Line().right(0.8); d += elm.Dot(); a = d.here
    d += elm.Inductor2().down().label('$L_0$', loc='bottom'); d += elm.Ground()
    d.move_from(a, 0, 0)
    d += elm.Line().right(1.9); d += elm.Dot(); b = d.here
    d += elm.Capacitor().down().label('$C_0$', loc='bottom'); d += elm.Ground()
    d.move_from(b, 0, 0)
    d += elm.Line().right(1.9); d += elm.Resistor().down().label('$R_L$', loc='bottom'); d += elm.Ground()
    d += elm.Label().at((a[0] + 0.95, a[1] + 0.6)).label(T('$f_0$ rezonatörü', '$f_0$ resonator'))
    save_sd(d, str(OUT / f'pa-02-devre{SUF}.svg'))

    # 2) Dalga biçimleri ve yük eğrisi
    th = np.linspace(-np.pi, 3*np.pi, 1600)
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1))
    for k, iq, c in CL:
        i = np.maximum(iq + (Imax - iq)*np.cos(th), 0)*1e3; v = Vdd*(1 - np.cos(th))
        ax[0].plot(th/np.pi*180, i, color=c, lw=2.2, label=f'{NM[k]}, {angle(iq)*180/np.pi:.0f}°')
        ax[1].plot(v, i, color=c, lw=2.2, label=NM[k]); ax[1].plot([Vdd], [iq*1e3], 'o', color=c, ms=7)
    ax[0].set_xticks([-180, 0, 180, 360, 540]); ax[0].set_xlabel(T('faz $\\theta$ (derece)', 'phase $\\theta$ (degrees)'))
    ax[0].set_ylabel('$i_D$ (mA)'); ax[0].set_ylim(-20, 640); ax[0].legend(frameon=False, fontsize=9.5, ncol=3, loc='upper center', columnspacing=1, handlelength=1.3)
    ax[0].set_title(T('Transistör akımı', 'Transistor current'), fontsize=12)
    ax[1].set_xlabel('$v_{DS}$ (V)'); ax[1].set_ylabel('$i_D$ (mA)'); ax[1].set_ylim(-20, 640); ax[1].legend(frameon=False, fontsize=10)
    ax[1].set_title(T('Dinamik yük eğrisi (noktalar: kutuplama)', 'Dynamic load line (dots: bias)'), fontsize=12)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-02-dalga{SUF}.svg'))

    # 3) İletim açısına göre verim ve çıkış gücü
    a = np.linspace(100, 360, 400)*np.pi/180; i0, i1 = fourier(a)
    fig, ax = plt.subplots(figsize=(7.2, 4.0)); a2 = ax.twinx()
    ax.plot(a*180/np.pi, 50*i1/i0, color=ACC, lw=2.3); a2.plot(a*180/np.pi, 10*np.log10(i1/0.5), color=COB, lw=2.3)
    for x, n in [(180, 'B'), (219, 'AB'), (360, 'A')]: ax.axvline(x, color=GR, lw=.8, ls=':'); ax.text(x - 3, 41.5, n, ha='right', color=GR)
    ax.set_xlabel(T('iletim açısı $\\alpha$ (derece)', 'conduction angle $\\alpha$ (degrees)'))
    ax.set_ylabel(T('en yüksek verim (%)', 'peak efficiency (%)'), color=ACC); a2.set_ylabel(T('$P_{out}$, A sınıfına göre (dB)', '$P_{out}$ relative to class A (dB)'), color=COB)
    ax.set_ylim(40, 100); a2.set_ylim(-3, 1); ax.set_xlim(100, 365); a2.yaxis.set_major_formatter(FMT)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-02-aci{SUF}.svg'))

    # 4) Kazanç ve verim, çıkış gücüne göre (R_L = 20 ohm)
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.0))
    for k, iq, c in CL:
        s, i1, i0 = sweep(iq); p = i1**2*20/2; pd = 10*np.log10(p*1e3)
        ax[0].plot(pd, 20*np.log10(i1/s), color=c, lw=2.2, label=NM[k]); ax[1].plot(pd, 100*p/(Vdd*np.maximum(i0, 1e-9)), color=c, lw=2.2, label=NM[k])
        if LANG == 'tr':
            j = np.argmin(abs(pd - (pd[-1] - 6)))
            print(k, 'son P', pd[-1].round(2), 'G', (20*np.log10(i1/s))[[0, -1]].round(2), 'eta', (100*p/(Vdd*i0))[[j, -1]].round(1), 'ipk', iq + s[-1])
    ax[0].set_ylabel(T('kazanç, A sınıfına göre (dB)', 'gain relative to class A (dB)')); ax[0].set_ylim(-7, 1); ax[1].set_ylabel(T('verim (%)', 'efficiency (%)')); ax[1].set_ylim(0, 85)
    for x in ax: x.set_xlabel('$P_{out}$ (dBm)'); x.set_xlim(10, 28.5); x.set_xticks([10, 15, 20, 25]); x.grid(alpha=.3); x.yaxis.set_major_formatter(FMT)
    ax[1].legend(frameon=False, fontsize=10, loc='upper left')
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-02-kazanc{SUF}.svg'))

    if LANG == 'tr':
        for iq in (0.25, 0.2, 0.125, 0.05, 0.0):
            al = angle(iq); i0, i1 = fourier(al); I1 = i1*Imax; P = Vdd*I1/2
            g = 20*np.log10(I1/(Imax - iq)) + 10*np.log10((Vdd/I1)/20)
            print(f'{iq*1e3:.0f} mA {al*180/np.pi:.1f} derece I0 {i0*500:.1f} I1 {I1*1e3:.1f} mA R {Vdd/I1:.2f} P {P*1e3:.0f} mW {10*np.log10(P*1e3):.2f} dBm eta {100*P/(Vdd*i0*Imax):.1f} G {g:.2f} eta(Vk=.5) {90*P/(Vdd*i0*Imax):.1f} isi {(Vdd*i0*Imax-P)*1e3:.0f} mW')
