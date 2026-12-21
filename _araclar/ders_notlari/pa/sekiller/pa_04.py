"""PA-04 şekilleri: E sınıfı devre, iletim açısına göre dalga biçimleri ve zorlanma penceresi (ideal şok, sinüs yük akımı)."""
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

def class_e(deg, n=20001):
    """İletim açısı deg için normalize E sınıfı (VDD=1, IDC=1, P=1). Anahtar 0..alfa kapalı."""
    al = np.deg2rad(deg); ph = np.arctan((np.cos(al) - 1)/(2*np.pi - al + np.sin(al))); a = -1/np.sin(ph)
    th = np.linspace(0, 2*np.pi, n); i = 1 + a*np.sin(th + ph)
    q = np.where(th > al, (th - al) + a*(np.cos(al + ph) - np.cos(th + ph)), 0)      # ∫ i dθ, anahtar açıkken
    m = lambda y: np.sum((y[1:] + y[:-1])/2)*(th[1] - th[0])/(2*np.pi)               # ortalama
    wC = m(q); v = q/wC; isw = np.where(th <= al, i, 0); R = 2/a**2
    e = np.exp(-1j*th); V1 = 2*(m(v*e.real) + 1j*m(v*e.imag))
    Io = -a*np.exp(1j*(ph - np.pi/2))                                                # yüke giden akım fazörü (cos referansı)
    Z = V1/Io
    return dict(th=th, v=v, i=isw, ic=np.where(th > al, i, 0), a=a, ph=np.rad2deg(ph), wC=wC, R=R, Z=Z, vpk=v.max(), ipk=isw.max(), irms2=m(isw**2))

if __name__ == '__main__':
    d = schemdraw.Drawing(show=False); d.config(unit=2.2, fontsize=13)
    d += elm.Vdd().label('$V_{DD}$'); d += elm.Inductor2().down().label(T('RF şok', 'RF choke'), loc='bottom'); d += elm.Dot(); a = d.here
    d += elm.Switch().down().label('$i_S$', loc='bottom'); d += elm.Ground(); d.move_from(a, 0, 0)
    d += elm.Line().right(1.9); d += elm.Dot(); b = d.here
    d += elm.Capacitor().down().label('$C$', loc='bottom'); d += elm.Ground(); d.move_from(b, 0, 0)
    d += elm.Inductor2().right().label('$L_0$'); d += elm.Capacitor().right().label('$C_0$'); d += elm.Inductor2().right().label('$jX$')
    d += elm.Resistor().down().label('$R$', loc='bottom'); d += elm.Ground()
    save_sd(d, str(OUT / f'pa-04-devre{SUF}.svg'))

    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1), sharey=True)
    for x, g in zip(ax, (180, 120)):
        r = class_e(g); t = np.rad2deg(r['th'])
        x.plot(t, r['v'], color=COB, lw=2.3, label='$v_S/V_{DD}$'); x.plot(t, r['i'], color=ACC, lw=2.3, label='$i_S/I_{DC}$'); x.plot(t, r['ic'], color=GR, lw=1.5, ls='--', label='$i_C/I_{DC}$')
        x.set_xticks([0, 90, 180, 270, 360]); x.set_xlabel(T('faz (derece)', 'phase (degrees)')); x.set_title(T(f'iletim açısı {g}°', f'conduction angle {g}°'), fontsize=12); x.axhline(0, color=GR, lw=.6)
    ax[0].set_ylabel(T('normalize değer', 'normalised value')); ax[0].set_ylim(-3, 6); ax[0].legend(frameon=False, ncol=3, fontsize=10, loc='upper left', columnspacing=1, handlelength=1.4)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-04-dalga{SUF}.svg'))

    A = np.arange(80, 200.1, .5); S = [class_e(g, 4001) for g in A]; vp = np.array([s['vpk'] for s in S]); ip = np.array([s['ipk'] for s in S])
    fig, x = plt.subplots(figsize=(7.4, 4.1)); x2 = x.twinx()
    x.plot(A, 40*vp, color=COB, lw=2.3); x2.plot(A, 2.4*ip, color=ACC, lw=2.3)
    x.axhline(100, color=COB, ls='--', lw=1); x2.axhline(12.5, color=ACC, ls='--', lw=1)
    lo = np.interp(-12.5, -2.4*ip, A); hi = np.interp(100, 40*vp, A)
    for q, c in ((lo, ACC), (hi, COB)): x.axvline(q, color=c, ls=':', lw=1.4)
    x.text(lo + 1.5, 28, T(f'akım için ≥ {lo:.0f}°', f'current needs ≥ {lo:.0f}°'), color=ACC, fontsize=10); x.text(hi - 1.5, 28, T(f'gerilim için\n≤ {hi:.0f}°', f'voltage needs\n≤ {hi:.0f}°'), ha='right', color=COB, fontsize=10)
    x.text(150, 103, T('sınırlar: 100 V, 12,5 A', 'limits: 100 V, 12.5 A'), fontsize=10, color=GR)
    x.set_ylim(20, 180); x2.set_ylim(2.5, 22.5); x.set_xlim(80, 200)
    x.set_xlabel(T('iletim açısı (derece)', 'conduction angle (degrees)')); x.set_ylabel(T('tepe gerilim (V)', 'peak voltage (V)'), color=COB); x2.set_ylabel(T('tepe akım (A)', 'peak current (A)'), color=ACC); x2.yaxis.set_major_formatter(FMT)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-04-pencere{SUF}.svg'))
    if LANG == 'tr':
        print('pencere', lo, hi)
        for g in (90, 110, 120, 140, 160, 180, 200):
            r = class_e(g); print(g, *[f'{k}={v:.4f}' for k, v in dict(vpk=r['vpk'], ipk=r['ipk'], cp=1/(r['vpk']*r['ipk']), RPV2=r['R'], wCV2P=r['wC'], Q=r['Z'].imag/r['Z'].real, ReZ=r['Z'].real, irms2=r['irms2'], a=r['a'], phi=r['ph']).items()])
        for V, P, g, f in ((40, 96, 115, 1e9), (28, 50, 160, 1e9), (28, 24.8, 160, 1e9)):
            r = class_e(g); w = 2*np.pi*f; k = V*V/P
            print(V, P, g, 'Idc', P/V, 'Vpk', V*r['vpk'], 'Ipk', P/V*r['ipk'], 'R', r['R']*k, 'X', r['Z'].imag*k, 'L nH', r['Z'].imag*k/w*1e9, 'C pF', r['wC']/k/w*1e12, 'Ron0.3 kayip %', 30*r['irms2']*(P/V)**2/P)
        r = class_e(180); y = 1j*r['wC'] + 1/r['Z']; print('Z1 ic', 1/y, np.rad2deg(np.angle(1/y)), abs(1/y))
        lim = [(g, class_e(g, 4001)) for g in A]; ok = [g for g, s in lim if 28*s['vpk'] <= 100 and 50/28*s['ipk'] <= 12.5]; print('28V50W', min(ok), max(ok))
