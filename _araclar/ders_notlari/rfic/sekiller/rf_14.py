"""RF-14 şekilleri: açık devre zaman sabitleri yöntemi, CS örneği, CS + kaynak izleyici, zaman sabiti katkıları ve gerçek frekans cevabı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyBboxPatch
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())

# 1) Yöntem
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.add_patch(FancyBboxPatch((0, 0), 5, 3, boxstyle='round,pad=0.1', fc=GR, alpha=0.12, ec=GR))
ax.text(2.5, 2.4, T('R, g$_m$ ve kontrollü kaynaklar', 'R, g$_m$ and controlled sources'), ha='center', fontsize=10)
ax.text(2.5, 1.5, T('diğer bütün C\'ler açık devre\ngiriş kaynağı sıfırlanmış', 'all other C open-circuited\ninput source nulled'), ha='center', fontsize=9, color='#555555')
for y in (1.0, 2.0):
    ax.plot([5.1, 6.5], [y, y], color='k', lw=1.5); ax.plot(5.1, y, 'o', mfc='w', mec='k')
ax.plot([6.5, 6.5], [1.0, 1.25], color='k'); ax.plot([6.5, 6.5], [1.75, 2.0], color='k')
ax.annotate('', xy=(6.5, 1.3), xytext=(6.5, 1.7), arrowprops=dict(arrowstyle='<-', color=ACC, lw=1.5))
ax.text(6.7, 1.5, '$R_{i}^{o}$', color=ACC, fontsize=13, va='center')
ax.plot([8.0, 8.6], [1.6, 1.6], color=COB, lw=3); ax.plot([8.0, 8.6], [1.4, 1.4], color=COB, lw=3)
ax.plot([8.3, 8.3], [1.6, 2.0], color=COB, lw=1.5); ax.plot([8.3, 8.3], [1.4, 1.0], color=COB, lw=1.5)
ax.text(8.8, 1.5, '$C_i$', color=COB, fontsize=13, va='center')
ax.text(8.3, 2.3, T('çıkarılan', 'pulled out'), ha='center', fontsize=9, color=COB)
ax.text(5.0, -0.5, r'$\tau_i = R_i^o C_i, \qquad \omega_{-3\,dB} \approx 1 \,/\, \sum_i \tau_i$', ha='center', fontsize=13)
ax.set_xlim(-0.3, 10); ax.set_ylim(-0.9, 3.3); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-14-yontem{SUF}.svg"))

# 2) Örnek 1: CS
def cs(d, sf=False):
    d.add(elm.SourceSin().up(2).at((0, 0)).label('$v_{in}$'))
    d.add(elm.Ground().at((0, 0)))
    d.add(elm.Resistor().right(2).at((0, 2)).label('$R_S$ = 1 kΩ'))
    M = Fet(d, (2, 2)); d.add(elm.Label().at((M.center[0] + 0.9, M.center[1])).label('$M_1$'))
    d.add(elm.Ground().at(M.source))
    dn = M.drain
    d.add(elm.Line().at(dn).up(0.6)); top = (dn[0], dn[1] + 0.6); d.add(elm.Dot().at(top))
    d.add(elm.SourceI().at(top).up(1.6).reverse().label('$I_1$', loc='bottom'))
    d.add(elm.Vdd().label('$V_{DD}$'))
    if not sf:
        d.add(elm.Line().at(top).right(2)); d.add(elm.Dot().at((top[0] + 2, top[1])))
        d.add(elm.Resistor().down(2).label('2 kΩ', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at((top[0] + 2, top[1])).right(1.8))
        d.add(elm.Capacitor().down(2).label('1 pF', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at((top[0] + 3.8, top[1])).right(0.8)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
    else:
        d.add(elm.Line().at(top).right(2.2)); d.add(elm.Dot().at((top[0] + 2.2, top[1])))
        d.add(elm.Resistor().down(2).label('2 kΩ', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at((top[0] + 2.2, top[1])).right(1.3))
        M2 = Fet(d, (top[0] + 3.5, top[1])); d.add(elm.Label().at((M2.center[0] + 0.9, M2.center[1])).label('$M_2$'))
        d.add(elm.Line().at(M2.drain).toy(top[1] + 2.2)); d.add(elm.Vdd().label('$V_{DD}$'))
        s = M2.source; d.add(elm.Dot().at(s))
        d.add(elm.SourceI().at(s).down(1.6).label('$I_2$', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at(s).right(1.6)); d.add(elm.Dot().at((s[0] + 1.6, s[1])))
        d.add(elm.Capacitor().down(1.6).label('1 pF', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at((s[0] + 1.6, s[1])).right(0.8)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
for sf, nm in ((False, 'cs'), (True, 'sf')):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6); cs(d, sf); save_sd(d, str(OUT / f"rf-14-{nm}{SUF}.svg"))

# 3) Zaman sabitleri ve gerçek cevap
gm, gmb, rds = 10e-3, 1e-3, 2e3; Cgs, Cgd, Cdb, Csb = 200e-15, 50e-15, 100e-15, 150e-15; Rs, RL, CL = 1e3, 2e3, 1e-12
f = np.logspace(6, 10, 3000)
def Y1(s): return np.array([[1/Rs + s*(Cgs+Cgd), -s*Cgd], [gm - s*Cgd, 1/rds + 1/RL + s*(Cgd+Cdb+CL)]])
def Y2(s):
    Y = np.zeros((3, 3), complex)
    Y[0, 0] = 1/Rs + s*(Cgs+Cgd); Y[0, 1] = -s*Cgd
    Y[1, 0] = gm - s*Cgd; Y[1, 1] = 1/rds + 1/RL + s*(2*Cgd+Cdb+Cgs); Y[1, 2] = -s*Cgs
    Y[2, 1] = -s*Cgs - gm; Y[2, 2] = 1/rds + s*(Csb+CL+Cgs) + gm + gmb
    return Y
H1 = np.array([abs(np.linalg.solve(Y1(2j*np.pi*x), [1/Rs, 0])[1]) for x in f])
H2 = np.array([abs(np.linalg.solve(Y2(2j*np.pi*x), [1/Rs, 0, 0])[2]) for x in f])
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.4), gridspec_kw=dict(width_ratios=[1, 1.2]))
lab = ['$C_L$', '$C_{gd1}$', '$C_{gs1}$', '$C_{db1}$', '$C_{gd2}$', '$C_{gs2}$', '$C_{sb2}$']
t1 = [1000, 600, 200, 100, 0, 0, 0]; t2 = [87, 600, 200, 100, 50, 43.5, 13]
y = np.arange(len(lab))
axs[0].barh(y + 0.2, t1, 0.4, color=GR, label=T('CS (Σ = 1900 ps)', 'CS (Σ = 1900 ps)'))
axs[0].barh(y - 0.2, t2, 0.4, color=COB, label=T('CS + SF (Σ ≈ 1094 ps)', 'CS + SF (Σ ≈ 1094 ps)'))
axs[0].set_yticks(y); axs[0].set_yticklabels(lab); axs[0].invert_yaxis(); axs[0].set_xlabel(r'$\tau_i$ (ps)'); axs[0].legend(fontsize=8, loc='lower right'); axs[0].grid(alpha=0.3, axis='x')
for H, c, fo, nm in ((H1, GR, 83.8e6, 'CS'), (H2, COB, 145.5e6, 'CS + SF')):
    axs[1].semilogx(f/1e6, 20*np.log10(H), color=c, lw=2, label=nm)
    axs[1].semilogx(f/1e6, 20*np.log10(H[0]/np.sqrt(1+(f/fo)**2)), color=c, lw=1, ls='--')
axs[1].set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); axs[1].set_ylabel('$|A_v|$ (dB)'); axs[1].set_ylim(-5, 25); axs[1].set_xlim(1, 3000); axs[1].grid(alpha=0.3, which='both')
axs[1].legend(fontsize=8, title=T('düz: gerçek, kesikli: OCTC', 'solid: exact, dashed: OCTC'), title_fontsize=8, loc='lower left')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-14-tau{SUF}.svg"))
