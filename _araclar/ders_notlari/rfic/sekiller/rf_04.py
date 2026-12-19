"""RF-04 şekilleri: -3 dB bant genişliği, basamak cevabında çınlama, seri-paralel dönüşüm."""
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

# 1) Bant genişliği: Q = 5
Q = 5
w = np.linspace(0.5, 1.6, 1000)
Z = 1 / np.abs(1 + 1j * Q * (w - 1 / w))
w1 = -1 / (2 * Q) + np.sqrt(1 / (4 * Q * Q) + 1); w2 = w1 + 1 / Q
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(w, Z, color=COB, lw=2)
ax.axhline(1 / np.sqrt(2), color='#888', lw=0.8, ls=':')
for x in (w1, w2): ax.plot([x, x], [0, 1 / np.sqrt(2)], color=ACC, lw=1, ls='--')
ax.annotate('', (w2, 0.35), (w1, 0.35), arrowprops=dict(arrowstyle='<->', color=ACC))
ax.text(1.27, 0.6, r'$\omega_2-\omega_1=\omega_0/Q$', color=ACC, ha='left', fontsize=11)
ax.text(w1 - 0.01, 0.06, r'$\omega_1$', ha='right', fontsize=11); ax.text(w2 + 0.01, 0.06, r'$\omega_2$', fontsize=11)
ax.text(1.35, 1 / np.sqrt(2) + 0.03, r'$R/\sqrt{2}$ (−3 dB)', fontsize=10)
ax.set_xlabel(r'$\omega/\omega_0$'); ax.set_ylabel(r'$|Z|/R$'); ax.set_ylim(0, 1.08); ax.grid(alpha=0.3)
ax.set_title(f'Q = {Q}', fontsize=11)
save_mpl(fig, str(OUT / f"rf-04-bant{SUF}.svg"))

# 2) Basamak akım cevabı: v(t) = (I/(C wd)) e^{-a t} sin(wd t),  a = w0/(2Q)
t = np.linspace(0, 12, 3000)   # birim: periyot (1/f0)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for Q, c in [(2, '#888888'), (6, ACC), (20, COB)]:
    a = 2 * np.pi / (2 * Q); wd = 2 * np.pi * np.sqrt(1 - 1 / (4 * Q * Q))
    v = np.exp(-a * t) * np.sin(wd * t)
    ax.plot(t, v, color=c, lw=1.6, label=f'Q = {Q}')
ax.axhline(0, color='#888', lw=0.6)
ax.set_xlabel(T('zaman (periyot, $1/f_0$)', 'time (periods, $1/f_0$)')); ax.set_ylabel(T('$v(t)$ (normalize)', '$v(t)$ (normalised)'))
ax.legend(fontsize=9, loc='upper right'); ax.grid(alpha=0.3)
save_mpl(fig, str(OUT / f"rf-04-cinlama{SUF}.svg"))

# 3) Seri-paralel dönüşüm (RL ve RC)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
def seri(x, y, X, xs):
    d.add(elm.Dot(open=True).at((x, y)))
    d.add(elm.Resistor().right().label(f'$R_s$'))
    d.add(X().right().label(xs))
    d.add(elm.Dot(open=True))
def paralel(x, y, X, xp):
    d.add(elm.Dot(open=True).at((x, y)))
    d.add(elm.Line().right(0.8)); d.add(elm.Dot())
    d.add(elm.Resistor().down(2).label('$R_p$', loc='bottom'))
    d.add(elm.Line().right(1.4).at((x + 0.8, y)))
    d.add(X().down(2).label(xp, loc='bottom'))
    d.add(elm.Line().left(1.4)); d.add(elm.Line().left(0.8)); d.add(elm.Dot(open=True))
seri(0, 0, elm.Inductor2, '$L_s$'); paralel(6.2, 0, elm.Inductor2, '$L_p$')
d.add(elm.Label().at((4.9, -0.2)).label('⇔', fontsize=20))
d.add(elm.Label().at((10.3, -0.3 - 0.0)).label(r'$R_p=R_s\,(1+Q^2)$', halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((10.3, -0.3 - 0.75)).label(r'$L_p=L_s\,(1+Q^2)/Q^2$', halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((10.3, -0.3 - 1.5)).label(r'$Q=\omega_0 L_s/R_s=R_p/(\omega_0 L_p)$', halign='left', fontsize=11, color=COB))
y = -4.2
seri(0, y, elm.Capacitor, '$C_s$'); paralel(6.2, y, elm.Capacitor, '$C_p$')
d.add(elm.Label().at((4.9, y - 0.2)).label('⇔', fontsize=20))
d.add(elm.Label().at((10.3, y - 0.3 - 0.0)).label(r'$R_p=R_s\,(1+Q^2)$', halign='left', fontsize=11, color=ACC))
d.add(elm.Label().at((10.3, y - 0.3 - 0.75)).label(r'$C_p=C_s\,Q^2/(1+Q^2)$', halign='left', fontsize=11, color=ACC))
d.add(elm.Label().at((10.3, y - 0.3 - 1.5)).label(r'$Q=1/(\omega_0 C_s R_s)=\omega_0 C_p R_p$', halign='left', fontsize=11, color=ACC))
save_sd(d, str(OUT / f"rf-04-donusum{SUF}.svg"))
