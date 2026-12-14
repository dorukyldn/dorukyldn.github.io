"""E1-44 şekilleri: basit ve hassas doğrultucu, sinyal gücü algılama, logaritmik kuvvetlendirici (NPN, PNP), op-amp ofset gerilimi ve kuvvetlendiricilere etkisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
DEC = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)
GRN = '#1f9e5a'; GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
L = lambda d, xy, t, **k: d.add(elm.Label().at(xy).label(t, **k))
from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) Dejenere CS ve küçük sinyal modeli
def rail(d, x1, x2, y, t='$V_{DD}$'):
    d.add(elm.Line().at((x1, y)).tox(x2).linewidth(3)); L(d, (x2 + .15, y + .05), t, halign='left')
import matplotlib.pyplot as plt
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))

# 1) Basit ve hassas doğrultucu
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, -1.5)).up(1.5).color(ACC)); L(d, (-.7, -.75), '$V_{in}$', halign='right', color=ACC); d.add(elm.Line().up(.5))
d.add(elm.Diode().right(2.0).label('$D_1$', loc='top')); d.add(elm.Dot()); N = d.here
d.add(elm.Resistor().down(2.0).label('$R_1$', loc='bottom')); d.add(elm.Line().tox(0)); d.add(elm.Ground())
d.add(elm.Line().at(N).right(1.0)); d.add(elm.Dot(open=True)); L(d, (N[0] + 1.2, N[1]), '$V_{out}$', halign='left')
L(d, (1.6, -3.4), T('(a) basit', '(a) simple'), fontsize=11, color=GRY)
o = OA(d, (7.2, 0), a='in2', flip=True)
d.add(elm.Line().at(o.in2).left(.6)); d.add(elm.Dot(open=True)); L(d, (o.in2[0] - .8, o.in2[1]), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Line().at(o.out).right(.4)); L(d, (o.out[0] + .2, o.out[1] + .45), '$V_X$', fontsize=11, color=COB)
d.add(elm.Diode().right(1.6).label('$D_1$', loc='top')); d.add(elm.Dot()); N = d.here
d.add(elm.Line().right(1.0)); d.add(elm.Dot()); N2 = d.here
d.add(elm.Resistor().down(2.2).label('$R_1$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(N2).right(.8)); d.add(elm.Dot(open=True)); L(d, (N2[0] + 1.0, N2[1]), '$V_{out}$', halign='left')
Y = o.in1[1] - 1.0
d.add(elm.Line().at(N).toy(Y))
d.add(elm.Line().tox(o.in1[0] - .4)); d.add(elm.Line().toy(o.in1[1])); d.add(elm.Line().tox(o.in1[0]))
L(d, (o.out[0] - .2, -3.4), T('(b) hassas', '(b) precision'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-44-dogrultucu{SUF}.svg"))

# 2) Geçiş eğrileri ve sinüs yanıtı
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); VD = .7
v = np.linspace(-2, 2, 400)
ax[0].plot(v, np.maximum(v - VD, 0), color=ACC, lw=2, label=T('basit', 'simple'))
ax[0].plot(v, np.maximum(v, 0), color=COB, lw=2, ls='--', label=T('hassas', 'precision'))
ax[0].axvspan(0, VD, color=GRY, alpha=.15); ax[0].text(VD / 2, 1.5, T('ölü\nbölge', 'dead\nzone'), ha='center', fontsize=10, color=GRY)
ax[0].set_xlabel('$V_{in}$ (V)'); ax[0].set_ylabel('$V_{out}$ (V)'); ax[0].legend(frameon=False, fontsize=10, loc='upper left'); clean(ax[0])
t = np.linspace(0, 2, 600); vin = 1.2 * np.sin(2 * np.pi * t)
ax[1].plot(t, vin, color=GRY, lw=1, label='$V_{in}$')
ax[1].plot(t, np.maximum(vin - VD, 0), color=ACC, lw=2, label=T('basit', 'simple'))
ax[1].plot(t, np.maximum(vin, 0), color=COB, lw=2, ls='--', label=T('hassas', 'precision'))
ax[1].set_xlabel(T('zaman (periyot)', 'time (periods)')); ax[1].set_ylabel(T('gerilim (V)', 'voltage (V)'))
ax[1].legend(frameon=False, fontsize=9, loc='lower left', ncol=3); ax[1].set_ylim(-1.6, 1.5); clean(ax[1])
ax[0].set_title(T('geçiş eğrisi ($V_{D,on}$ = 0,7 V)', 'transfer curve ($V_{D,on}$ = 0.7 V)'), fontsize=11)
ax[1].set_title(T('1,2 V tepe sinüs', '1.2 V peak sine'), fontsize=11)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-44-egri{SUF}.svg"))

# 3) Sinyal gücü algılama
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d.add(elm.Antenna().at((0, 0))); d.add(dsp.Line().at((0, 0)).right(1.0))
A = d.add(dsp.Amp()); ax_ = (A.input[0] + A.out[0]) / 2; L(d, (ax_ + .2, A.input[1] + .8), T('kazancı ayarlı', 'variable gain'))
d.add(dsp.Line().at(A.out).right(6.4)); d.add(dsp.Dot()); P = d.here
d.add(dsp.Arrow().right(2.4)); L(d, (P[0] + 2.6, P[1]), T('alıcının geri kalanı', 'rest of receiver'), halign='left')
B1 = d.add(dsp.Box(w=2.8, h=1.2).at((P[0], P[1] - 1.6)).anchor('N').label(T('hassas\ndoğrultucu', 'precision\nrectifier'), fontsize=10))
d.add(dsp.Arrow().at(P).toy(B1.N[1]))
B2 = d.add(dsp.Box(w=2.8, h=1.2).at((ax_ + 1.2, B1.W[1])).anchor('W').label(T('alçak geçiren\n(ortalama)', 'low-pass\n(average)'), fontsize=10))
d.add(dsp.Arrow().at(B1.W).tox(B2.E[0]))
d.add(dsp.Line().at(B2.W).tox(ax_)); d.add(dsp.Arrow().toy(A.input[1] - .3))
L(d, (ax_ - .2, (B2.W[1] + A.input[1]) / 2), T('sinyal gücü', 'signal strength'), fontsize=10, color=COB, halign='right')
save_sd(d, str(OUT / f"e1-44-sinyal-gucu{SUF}.svg"))

# 4) Logaritmik kuvvetlendirici (NPN ve PNP)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for ox, Q, lab, inl in ((0, elm.BjtNpn(circle=True), '$Q_1$ (npn)', '$V_{in} > 0$'), (9.6, elm.BjtPnp(circle=True).flip(), '$Q_1$ (pnp)', '$V_{in} < 0$')):
    o = OA(d, (ox + 2.6, .625)); X = (o.in1[0] - .5, o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
    d.add(elm.Resistor().at(X).left(2.0).label('$R_1$', loc='bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.2, X[1]), inl, halign='right', color=ACC)
    d.add(elm.Line().at(o.in2).left(.4)); d.add(elm.Ground())
    d.add(elm.Line().at(X).up(2.3)); q = d.add(Q.theta(90).anchor('collector').at((X[0], X[1] + 2.3)))
    d.add(elm.Line().at(q.emitter).tox(o.out[0] + .5)); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
    d.add(elm.Line().at(q.base).down(.3)); d.add(elm.Ground())
    L(d, (q.center[0], q.center[1] + 1.0), lab, fontsize=11)
    d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
L(d, (2.4, -2.3), '$V_{out} = -V_T \\ln[V_{in} / (R_1 I_S)]$', fontsize=12)
L(d, (12.0, -2.3), '$V_{out} = V_T \\ln[-V_{in} / (R_1 I_S)]$', fontsize=12)
save_sd(d, str(OUT / f"e1-44-log{SUF}.svg"))

# 5) Logaritmik geçiş eğrisi
fig, ax = plt.subplots(figsize=(6.4, 3.4)); VT = .026; R1 = 10e3; IS = 1e-15
vin = np.logspace(-3, 1, 200); vo = -VT * np.log(vin / (R1 * IS))
ax.semilogx(vin, vo, color=COB, lw=2)
for a in (1e-2, 1e-1, 1): ax.plot(a, -VT * np.log(a / (R1 * IS)), 'o', color=ACC, ms=5)
ax.annotate(T('her on kat: −60 mV', 'each decade: −60 mV'), xy=(.1, -VT * np.log(.1 / (R1 * IS))), xytext=(.25, -.60), fontsize=10, color=ACC, arrowprops=dict(arrowstyle='->', color=ACC))
ax.set_xlabel('$V_{in}$ (V)'); ax.set_ylabel('$V_{out}$ (V)'); clean(ax)
ax.set_title(T('$R_1$ = 10 kΩ, $I_S$ = 10$^{-15}$ A, $V_T$ = 26 mV', '$R_1$ = 10 kΩ, $I_S$ = 10$^{-15}$ A, $V_T$ = 26 mV'), fontsize=11)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-44-log-egri{SUF}.svg"))

# 6) Ofset: kaymış karakteristik ve dağılım
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); A0 = 1000; Vs = 2e-3
x = np.linspace(-8e-3, 8e-3, 400)
ax[0].plot(x * 1e3, np.clip(A0 * x, -5, 5), color=GRY, lw=1.6, ls='--', label=T('ideal', 'ideal'))
ax[0].plot(x * 1e3, np.clip(A0 * (x - Vs), -5, 5), color=ACC, lw=2, label=T('gerçek', 'actual'))
ax[0].axhline(0, color=GRY, lw=.6); ax[0].axvline(0, color=GRY, lw=.6)
ax[0].annotate('', xy=(Vs * 1e3, -.15), xytext=(0, -.15), arrowprops=dict(arrowstyle='<->', color=COB))
ax[0].text(Vs * 1e3 + .3, -1.4, '$V_{OS}$', color=COB, ha='center', fontsize=11)
ax[0].set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax[0].set_ylabel('$V_{out}$ (V)'); ax[0].legend(frameon=False, fontsize=10, loc='upper left'); clean(ax[0])
ax[0].set_title(T('$A_0$ = 1000, $V_{OS}$ = 2 mV', '$A_0$ = 1000, $V_{OS}$ = 2 mV'), fontsize=11)
s = 1.0; g = np.linspace(-4, 4, 400); pdf = np.exp(-g**2 / (2 * s**2))
ax[1].fill_between(g, pdf, where=np.abs(g) <= 2, color=COB, alpha=.25); ax[1].plot(g, pdf, color=COB, lw=2)
ax[1].text(0, .45, T('örneklerin\nçoğu', 'most\nsamples'), ha='center', fontsize=10, color=COB)
ax[1].set_xlabel('$V_{OS}$ (mV)'); ax[1].set_yticks([]); ax[1].set_ylabel(T('örnek sayısı', 'number of samples')); clean(ax[1])
ax[1].set_title(T('çok sayıda örnekte dağılım', 'distribution over many samples'), fontsize=11)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-44-ofset{SUF}.svg"))

# 7) Ofset modeli ve kuvvetlendiricilerde ofset
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (2.0, 0), a='in2', flip=True)
d.add(elm.Line().at(o.in2).left(.3)); d.add(elm.Battery().left(1.2).label('$V_{OS}$', loc='top', color=ACC).color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(o.in1).left(1.5)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(o.out).right(.6)); d.add(elm.Dot(open=True))
L(d, (o.out[0] - 1.6, -2.6), T('(a) ofsetli model:\nideal op-amp + $V_{OS}$', '(a) model: ideal\nop-amp + $V_{OS}$'), fontsize=11, color=GRY)
# eviren olmayan
o = OA(d, (11.0, 0), a='in2', flip=True)
d.add(elm.Line().at(o.in2).left(.3)); d.add(elm.Battery().left(1.2).label('$V_{OS}$', loc='top', color=ACC).color(ACC))
d.add(elm.SourceSin().down(1.4).label('$V_{in}$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(o.out).right(.5)); d.add(elm.Dot()); Pn = d.here
d.add(elm.Line().right(.6)); d.add(elm.Dot(open=True)); L(d, (Pn[0] + .8, Pn[1]), '$V_{out}$', halign='left')
d.add(elm.Resistor().at(Pn).down(1.8).label('$R_2$', loc='bottom')); d.add(elm.Dot()); F = d.here
d.add(elm.Resistor().down(1.6).label('$R_1$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(F).tox(o.in1[0] - .3)); d.add(elm.Line().toy(o.in1[1])); d.add(elm.Line().tox(o.in1[0]))
L(d, (o.out[0] - .6, -5.6), '$(V_{in} + V_{OS})(1 + R_2/R_1)$', fontsize=12)
L(d, (o.out[0] - .6, -6.4), T('(b) eviren olmayan', '(b) non-inverting'), fontsize=11, color=GRY)
# eviren
o = OA(d, (21.6, .625)); X = (o.in1[0] - .5, o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
d.add(elm.Resistor().at(X).left(2.0).label('$R_1$', loc='bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.2, X[1]), '$V_{in}$', halign='right')
d.add(elm.Line().at(o.in2).left(.4)); d.add(elm.Battery().down(1.2).label('$V_{OS}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(X).up(1.2)); d.add(elm.Resistor().right().tox(o.out[0] + .5).label('$R_2$', loc='top')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
L(d, (o.out[0] - 1.2, -5.6), '$-(R_2/R_1)V_{in} + (1 + R_2/R_1)V_{OS}$', fontsize=12)
L(d, (o.out[0] - 1.2, -6.4), T('(c) eviren', '(c) inverting'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-44-ofset-model{SUF}.svg"))
