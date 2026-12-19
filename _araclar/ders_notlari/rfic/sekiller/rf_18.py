"""RF-18 şekilleri: şönt-seri kuvvetlendirici şeması, alçak frekans kazancı (tam ve yaklaşık), zaman sabitleri ve frekans cevabı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())

# 1) Şema
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(2).at((0, 0)).label('$v_{in}$'))
d.add(elm.Resistor().right(2).at((0, 2)).label('$R_S$'))
g = (2, 2); d.add(elm.Dot().at(g)); d.add(elm.Line().at(g).right(0.8))
M = Fet(d, (2.8, 2))
d.add(elm.Resistor().at(M.source).down(1.5).label('$R_1$', loc='bottom')); d.add(elm.Ground())
dn = M.drain; top = (dn[0], dn[1] + 0.8); d.add(elm.Line().at(dn).to(top)); d.add(elm.Dot().at(top))
d.add(elm.SourceI().at(top).up(1.5).reverse().label('$I_B$', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Line().at(g).up(top[1] - g[1] + 0.0))
d.add(elm.Resistor().at((g[0], top[1])).right(top[0] - g[0]).label('$R_2$').color(ACC))
d.add(elm.Line().at(top).right(1.6)); d.add(elm.Dot().at((top[0] + 1.6, top[1])))
d.add(elm.Resistor().down(2).label('$R_L$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((top[0] + 1.6, top[1])).right(1.4)); d.add(elm.Dot().at((top[0] + 3, top[1])))
d.add(elm.Capacitor().down(2).label('$C_L$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((top[0] + 3, top[1])).right(0.7)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
save_sd(d, str(OUT / f"rf-18-sema{SUF}.svg"))

# 2) Kazanç: tam ve yaklaşık, R2'ye göre
R1, RS, gm = 1e3, 1e3, 10e-3
R2 = np.linspace(1e3, 20e3, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for rds, c, t in ((2e3, ACC, '$r_{ds}$ = 2 kΩ'), (20e3, COB, '$r_{ds}$ = 20 kΩ')):
    A = (1 + R1/rds + gm*R1 - gm*R2)/(1 + R1/rds + gm*R1 + gm*RS + (R2 + RS)/rds)
    ax.plot(R2/1e3, A, color=c, lw=2, label=T('tam, ', 'exact, ') + t)
ax.plot(R2/1e3, (R1 - R2)/(R1 + RS), color=GR, lw=2, ls='--', label=T('yaklaşık $(R_1-R_2)/(R_1+R_S)$', 'approx. $(R_1-R_2)/(R_1+R_S)$'))
ax.axhline(-1, color='#555555', lw=0.8, ls=':'); ax.plot(10, -3.28, 'o', color=ACC)
ax.set_xlabel('$R_2$ (kΩ)'); ax.set_ylabel(T('alçak frekans kazancı', 'low-frequency gain')); ax.grid(alpha=0.3); ax.legend(fontsize=8)
ax.text(10.3, -3.05, '−3,28' if LANG == 'tr' else '−3.28', color=ACC, fontsize=9)
save_mpl(fig, str(OUT / f"rf-18-kazanc{SUF}.svg"))

# 3) Zaman sabitleri ve cevap
def run(gm=10e-3, gmb=1e-3, rds=2e3, R1=1e3, R2=10e3, RS=1e3, RL=10e3, CL=1e-12, Cgs=200e-15, Cgd=50e-15, Cdb=100e-15, Csb=150e-15):
    caps = [('Cgs', 0, 1, Cgs), ('Cgd', 0, 2, Cgd), ('Cdb', 2, -1, Cdb), ('Csb', 1, -1, Csb), ('CL', 2, -1, CL)]
    def Y(s, op=False):
        Y = np.zeros((3, 3), complex)
        def add(i, j, y):
            if i >= 0: Y[i, i] += y
            if j >= 0: Y[j, j] += y
            if i >= 0 and j >= 0: Y[i, j] -= y; Y[j, i] -= y
        add(0, -1, 1/RS); add(0, 2, 1/R2); add(1, -1, 1/R1); add(2, 1, 1/rds); add(2, -1, 1/RL)
        Y[2, 0] += gm; Y[2, 1] -= gm + gmb; Y[1, 0] -= gm; Y[1, 1] += gm + gmb
        if not op:
            for _, i, j, c in caps: add(i, j, s*c)
        return Y
    Y0 = Y(0, True); taus = []
    for _, i, j, c in caps:
        I = np.zeros(3)
        if i >= 0: I[i] += 1
        if j >= 0: I[j] -= 1
        v = np.linalg.solve(Y0, I).real; taus.append(((v[i] if i >= 0 else 0) - (v[j] if j >= 0 else 0))*c*1e12)
    f = np.logspace(6, 10, 1500); H = np.array([abs(np.linalg.solve(Y(2j*np.pi*x), [1/RS, 0, 0])[2]) for x in f])
    return taus, f, H
tA, f, HA = run()
tB, _, HB = run(gm=100e-3, gmb=10e-3, rds=200, R1=100, R2=1e3, RS=100, Cgs=2e-12, Cgd=0.5e-12, Cdb=1e-12, Csb=1.5e-12)
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.3), gridspec_kw=dict(width_ratios=[1, 1.2]))
lab = ['$C_{gs}$', '$C_{gd}$', '$C_{db}$', '$C_{sb}$', '$C_L$']; y = np.arange(5)
axs[0].barh(y + 0.2, tA, 0.4, color=GR, label=T(f'derste (Σ ≈ {sum(tA)/1e3:.2f} ns)', f'lecture (Σ ≈ {sum(tA)/1e3:.2f} ns)').replace('.', ',' if LANG == 'tr' else '.'))
axs[0].barh(y - 0.2, tB, 0.4, color=COB, label=T(f'10× aygıt (Σ ≈ {sum(tB)/1e3:.2f} ns)', f'10× device (Σ ≈ {sum(tB)/1e3:.2f} ns)').replace('.', ',' if LANG == 'tr' else '.'))
axs[0].set_yticks(y); axs[0].set_yticklabels(lab); axs[0].invert_yaxis(); axs[0].set_xlabel(r'$\tau_i$ (ps)'); axs[0].legend(fontsize=8, loc='upper right'); axs[0].grid(alpha=0.3, axis='x')
axs[1].semilogx(f/1e6, 20*np.log10(HA), color=GR, lw=2, label=T('derste', 'lecture'))
axs[1].semilogx(f/1e6, 20*np.log10(HB), color=COB, lw=2, label=T('10× aygıt, R/10', '10× device, R/10'))
axs[1].set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); axs[1].set_ylabel('$|A_v|$ (dB)'); axs[1].set_ylim(-15, 15); axs[1].grid(alpha=0.3, which='both'); axs[1].legend(fontsize=8)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-18-tau{SUF}.svg"))
