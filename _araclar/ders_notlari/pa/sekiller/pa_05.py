"""PA-05 şekilleri: J sınıfı ve sürekli mod gerilim ailesi, yük eğrileri, gereken empedanslar, ikinci harmonik duyarlılığı."""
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
K2 = 3*np.pi/8                                             # |X2|/R, alfa = 1
cur = lambda r: np.maximum(np.cos(r), 0)                    # Imax = 1
volt = lambda r, al: (1 - np.cos(r))*(1 + al*np.sin(r))     # VDD = 1
TH = np.linspace(0, 2*np.pi, 7200, endpoint=False)

def back(x1, x2):
    """Z1=R(1+jx1), Z2=jx2 R, ötesi kısa: gerilim sıfırın altına inmeyecek sürüş oranı s (P ~ s^2, verim ~ s)."""
    i1, i2 = 0.5, 2/(3*np.pi); R = 2.0
    ac = -np.real(i1*R*(1 + 1j*x1)*np.exp(1j*TH) + i2*R*1j*x2*np.exp(2j*TH))
    return min(1, 1/np.max(-ac))

if __name__ == '__main__':
    t = np.linspace(-180, 540, 2400); r = t*np.pi/180
    ST = [(1, ACC, T('J sınıfı, $\\alpha=1$', 'class J, $\\alpha=1$')), (0, GR, T('B sınıfı, $\\alpha=0$', 'class B, $\\alpha=0$')), (-1, COB, T('J*, $\\alpha=-1$', 'J*, $\\alpha=-1$'))]
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1), gridspec_kw=dict(width_ratios=[1.4, 1]))
    for al, c, lb in ST:
        ax[0].plot(t, volt(r, al), color=c, lw=2.1, label=lb); ax[1].plot(volt(TH, al), cur(TH), color=c, lw=2.1)
    ax[0].fill_between(t, 0, cur(r), color=GR, alpha=.25, lw=0); ax[0].text(0, .3, '$i_D/I_{max}$', ha='center', fontsize=10)
    ax[0].set_ylim(-.1, 4.1); ax[0].set_xticks([-180, 0, 180, 360, 540]); ax[0].set_xlabel(T('faz (derece)', 'phase (degrees)')); ax[0].set_ylabel('$v_{DS}/V_{DD}$'); ax[0].legend(frameon=False, ncol=2, fontsize=9.5, loc='upper center')
    ax[1].set_xlabel('$v_{DS}/V_{DD}$'); ax[1].set_ylabel('$i_D/I_{max}$'); ax[1].set_title(T('yük eğrisi (J ve J* aynı yol)', 'load line (J and J* same path)'), fontsize=12)
    for x in ax: x.xaxis.set_major_formatter(FMT); x.yaxis.set_major_formatter(FMT)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-05-dalga{SUF}.svg'))

    A = np.linspace(-1, 1, 201); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9))
    ax[0].plot(A, np.ones_like(A), color=GR, lw=2, label='$R_1/R_{opt}$'); ax[0].plot(A, A, color=COB, lw=2.2, label='$X_1/R_{opt}$'); ax[0].plot(A, -K2*A, color=ACC, lw=2.2, label='$X_2/R_{opt}$')
    ax[0].axhline(0, color=GR, lw=.6); ax[0].set_ylim(-1.4, 1.9); ax[0].legend(frameon=False, ncol=3, fontsize=10, loc='upper center', columnspacing=1); ax[0].set_xlabel('$\\alpha$'); ax[0].set_title(T('gereken empedanslar', 'required impedances'), fontsize=12)
    ax[1].plot(A, [volt(TH, a).max() for a in A], color=COB, lw=2.3); ax[1].axhline(3.56, color=GR, ls='--', lw=1); ax[1].text(0, 3.6, T('E sınıfı, 180°', 'class E, 180°'), ha='center', color=GR, fontsize=10); ax[1].set_ylim(1.8, 3.85)
    ax[1].set_xlabel('$\\alpha$'); ax[1].set_title(T('tepe gerilim, $V_{tepe}/V_{DD}$', 'peak voltage, $V_{peak}/V_{DD}$'), fontsize=12)
    for x in ax: x.xaxis.set_major_formatter(FMT); x.yaxis.set_major_formatter(FMT); x.grid(alpha=.3)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-05-aile{SUF}.svg'))

    X = np.linspace(-3, 1, 401); E = [78.54*back(1, x) for x in X]
    fig, x = plt.subplots(figsize=(7.2, 3.8)); x.plot(X, E, color=COB, lw=2.3); x.plot([-K2], [78.54], 'o', color=ACC, ms=7); x.text(-K2, 80.5, T('J sınıfı', 'class J'), ha='center', color=ACC)
    x.plot([0], [78.54*back(1, 0)], 's', color=GR, ms=6); x.text(.07, 78.54*back(1, 0) + 1, T('2. harmonik\nkısa: %55,5', '2nd harmonic\nshort: 55.5%'), fontsize=10)
    x.axhline(78.54, color=GR, ls='--', lw=1); x.set_ylim(35, 86); x.set_xlabel(T('ikinci harmonik reaktansı $X_2/R_{opt}$', 'second-harmonic reactance $X_2/R_{opt}$')); x.set_ylabel(T('verim (%)', 'efficiency (%)')); x.xaxis.set_major_formatter(FMT); x.grid(alpha=.3)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-05-duyarlilik{SUF}.svg'))
    if LANG == 'tr':
        for al in (0, .25, .5, .75, 1, -1):
            v, i = volt(TH, al), cur(TH); print(al, 'harcanan', np.mean(v*i).round(5), 'Pdc', np.mean(i).round(5), 'eta', (1 - np.mean(v*i)/np.mean(i)).round(4), 'vpk', v.max().round(3), 'aci', np.degrees(TH[v.argmax()]).round(1), 'Vmin', v.min())
        for x2 in (0, -.3, -.6, -.9, -K2, -1.5, -2, -3, .5): s = back(1, x2); print('X2', round(x2, 3), 's', round(s, 4), 'eta', round(78.54*s, 1), 'P dB', round(20*np.log10(s), 2))
        g = 4/(3*np.pi); Zx = 1/(1/(1 + 1j) - 1j*g); print('wCR', g, 'Zext/R', Zx, 'C 20ohm 2GHz pF', g/20/(2*np.pi*2e9)*1e12)
