"""RF-16 şekilleri: kuplaj/baypas kapasitörlü CS örneği, SCTC ve OCTC ile bant geçiren cevap, şönt tepe (shunt peaking) yükü, cevap ve kutup yeri."""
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

# 1) Örnek devre
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.5)
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(2).at((0, 0)).label('$v_{in}$'))
d.add(elm.Resistor().right(1.6).at((0, 2)).label('$R_{sig}$ 1 kΩ'))
d.add(elm.Capacitor().right(1.6).label('$C_{c1}$ 100 pF').color(ACC))
g = (3.2, 2); d.add(elm.Dot().at(g))
d.add(elm.Resistor().at(g).down(2).label('$R_G$ 100 kΩ', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(g).right(1.0))
M = Fet(d, (4.2, 2))
s = M.source; d.add(elm.Line().at(s).down(0.4)); sn = (s[0], s[1] - 0.4); d.add(elm.Dot().at(sn))
d.add(elm.Resistor().at(sn).down(1.6).label('$R_S$ 500 Ω', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(sn).right(2.3)); d.add(elm.Capacitor().down(1.6).label('$C_S$ 1 nF', loc='bottom').color(ACC)); d.add(elm.Ground())
dn = M.drain; d.add(elm.Line().at(dn).up(0.4)); dd = (dn[0], dn[1] + 0.4); d.add(elm.Dot().at(dd))
d.add(elm.Resistor().at(dd).up(1.6).label('$R_D$ 2 kΩ', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Capacitor().at(dd).right(3.9).label('$C_{c2}$ 100 pF', loc='bottom').color(ACC))
d.add(elm.Dot()); o = (dd[0] + 3.9, dd[1])
d.add(elm.Resistor().at(o).down().toy(-1.6).label('$R_L$ 2 kΩ', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(o).right(0.6)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
d.add(elm.Label().at((4.5, -2.6)).label(T('turuncu: sıfır üreten (kısa devre ile öldürülen) kapasitörler; $C_{gs}$ = 200 fF, $C_{gd}$ = 50 fF kutup üretir', 'orange: zero-producing capacitors (killed by shorting); $C_{gs}$ = 200 fF, $C_{gd}$ = 50 fF produce poles'), fontsize=9))
save_sd(d, str(OUT / f"rf-16-ornek{SUF}.svg"))

# 2) Bant geçiren cevap
gm, Rsig, RG, RS, CS, Cc1, Cc2, RD, RL, Cgs, Cgd = 10e-3, 1e3, 100e3, 500, 1e-9, 100e-12, 100e-12, 2e3, 2e3, 200e-15, 50e-15
def H(fr):
    sv = 2j*np.pi*fr; Y = np.zeros((5, 5), complex)
    def add(i, j, y):
        if i >= 0: Y[i, i] += y
        if j >= 0: Y[j, j] += y
        if i >= 0 and j >= 0: Y[i, j] -= y; Y[j, i] -= y
    a, gg, S, D, O = 0, 1, 2, 3, 4
    add(a, -1, 1/Rsig); add(a, gg, sv*Cc1); add(gg, -1, 1/RG); add(gg, S, sv*Cgs); add(gg, D, sv*Cgd)
    add(S, -1, 1/RS); add(S, -1, sv*CS); add(D, -1, 1/RD); add(D, O, sv*Cc2); add(O, -1, 1/RL)
    Y[D, gg] += gm; Y[D, S] -= gm; Y[S, gg] -= gm; Y[S, S] += gm
    I = np.zeros(5, complex); I[a] = 1/Rsig
    return np.linalg.solve(Y, I)[O]
f = np.logspace(4, 10, 1200); h = np.array([abs(H(x)) for x in f]); A = h.max()
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.semilogx(f/1e6, 20*np.log10(h), color=COB, lw=2, label=T('gerçek', 'exact'))
ax.axhline(20*np.log10(A/np.sqrt(2)), color=GR, lw=1, ls=':')
for x, c, t in ((2.32, ACC, T('SCTC: 2,3 MHz', 'SCTC: 2.3 MHz')), (1.91, COB, T('gerçek: 1,9', 'exact: 1.9')), (201, ACC, T('OCTC: 201 MHz', 'OCTC: 201 MHz')), (208, COB, T('gerçek: 208', 'exact: 208'))):
    ax.axvline(x, color=c, lw=1, ls='--' if c == ACC else ':')
ax.text(1.6, 2, T('SCTC 2,3 MHz\n(gerçek 1,9)', 'SCTC 2.3 MHz\n(exact 1.9)'), color=ACC, fontsize=8, ha='right')
ax.text(260, 2, T('OCTC 201 MHz\n(gerçek 208)', 'OCTC 201 MHz\n(exact 208)'), color=ACC, fontsize=8, ha='left')
ax.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); ax.set_ylabel('$|A_v|$ (dB)'); ax.set_ylim(0, 24); ax.set_xlim(0.01, 10000); ax.grid(alpha=0.3, which='both')
save_mpl(fig, str(OUT / f"rf-16-bant{SUF}.svg"))

# 3) Şönt tepe yükü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Line().right(2.5).at((0, 3)))
d.add(elm.SourceControlledI().down(3).at((0, 3)).label('$g_m v_{in}$', loc='top'))
d.add(elm.Line().right(2.5).at((0, 0)))
d.add(elm.Resistor().down(1.5).at((2.5, 3)).label('$R_L$', loc='bottom'))
d.add(elm.Inductor().down(1.5).label('$L$', loc='bottom').color(ACC))
d.add(elm.Line().right(2).at((2.5, 3))); d.add(elm.Dot().at((2.5, 3)))
d.add(elm.Capacitor().down(3).at((4.5, 3)).label('$C_L$', loc='bottom'))
d.add(elm.Line().at((2.5, 0)).to((4.5, 0))); d.add(elm.Dot().at((2.5, 0)))
d.add(elm.Line().at((4.5, 3)).to((5.5, 3))); d.add(elm.Dot(open=True).at((5.5, 3))); d.add(elm.Label().at((5.8, 3)).label('$v_{out}$', halign='left'))
save_sd(d, str(OUT / f"rf-16-shunt{SUF}.svg"))

# 4) Cevaplar ve kutup yeri
w = np.logspace(-1, 1, 800)
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.4), gridspec_kw=dict(width_ratios=[1.35, 1]))
sets = [(None, '#bbbbbb', T('L yok', 'no L')), (4, GR, r'$\eta$ = 4'), (1 + np.sqrt(2), COB, r'$\eta$ = 1+√2'), (np.sqrt(2), ACC, r'$\eta$ = √2'), (1, '#7a3cff', r'$\eta$ = 1')]
for eta, c, t in sets:
    s = 1j*w; Z = 1/(1+s) if eta is None else (1+s/eta)/(1+s+s**2/eta)
    axs[0].semilogx(w, 20*np.log10(abs(Z)), color=c, lw=2, label=t)
axs[0].axhline(-3, color='#555555', lw=0.8, ls=':'); axs[0].set_ylim(-12, 5); axs[0].grid(alpha=0.3, which='both')
axs[0].set_xlabel(r'$\omega \tau_C$'); axs[0].set_ylabel(r'$|Z_L| / R_L$ (dB)'); axs[0].legend(fontsize=8, loc='lower left')
th = np.linspace(0, 2*np.pi, 300); axs[1].plot(-1 + np.cos(th), np.sin(th), color=GR, lw=1, ls='--')
for eta, c, t in sets[1:]:
    r = np.roots([1/eta, 1, 1]); axs[1].plot(r.real, r.imag, 'x', color=c, ms=9, mew=2)
    axs[1].plot(-eta, 0, 'o', mfc='none', mec=c, ms=7)
axs[1].plot(-1, 0, 'x', color='#bbbbbb', ms=9, mew=2)
axs[1].axhline(0, color='#555555', lw=0.8); axs[1].axvline(0, color='#555555', lw=0.8)
axs[1].set_xlim(-4.6, 0.6); axs[1].set_ylim(-1.6, 1.6); axs[1].set_aspect('equal')
axs[1].set_xlabel(r'Re$(s)\,\tau_C$'); axs[1].set_ylabel(r'Im$(s)\,\tau_C$')
axs[1].set_title(T('× kutup, ○ sıfır', '× pole, ○ zero'), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-16-tepe{SUF}.svg"))
