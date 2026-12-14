"""E1-45 şekilleri: integral alıcıda ofset ve R2 çözümü, giriş öngerilim akımları ve dengeleme direnci, kazanç-bant genişliği takası, yükselme hızı (slew rate)."""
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

def integ(d, ox, r2=False, plus='vos', cap=None, ib=False):
    """Integral alıcı; plus: 'vos' (seri VOS), 'gnd', 'r' (R_p direnci)."""
    o = OA(d, (ox + 2.8, .625)); X = (o.in1[0] - (1.2 if ib else .6), o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
    d.add(elm.Resistor().at(X).left(2.0).label('$R_1$', loc='top' if ib else 'bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.2, X[1]), '$V_{in}$', halign='right')
    d.add(elm.Line().at(o.in2).left(.4)); P = d.here
    if plus == 'vos': d.add(elm.Battery().down(1.2).label('$V_{OS}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    elif plus == 'r': d.add(elm.Resistor().down(1.4).label(cap or '$R_1$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
    else: d.add(elm.Ground())
    d.add(elm.Line().at(X).up(1.3)); d.add(elm.Capacitor().right().tox(o.out[0] + .5).label('$C_1$', loc='top')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
    if r2:
        d.add(elm.Line().at((X[0], X[1] + 1.3)).up(1.2)); d.add(elm.Resistor().right().tox(o.out[0] + .5).label('$R_2$', loc='top', color=GRN).color(GRN)); d.add(elm.Line().down(1.2))
        d.add(elm.Dot().at((X[0], X[1] + 1.3))); d.add(elm.Dot().at((o.out[0] + .5, X[1] + 1.3)))
    if ib:
        d.add(elm.Line().at(X).down(.0)); d.add(elm.SourceI().at((X[0], X[1])).down(1.4).label('$I_{B1}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
    return o, X

# 1) Ofsetli integral alıcı ve R2 çözümü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
integ(d, 0); L(d, (3.6, -2.8), T('(a) ofset integre edilir', '(a) the offset is integrated'), fontsize=11, color=GRY)
integ(d, 10.4, r2=True); L(d, (14.0, -2.8), T('(b) $R_2$ ile çözüm', '(b) fix with $R_2$'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-45-integ-ofset{SUF}.svg"))

# 2) Zaman ve frekans yanıtı
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); VOS = 1e-3; R1 = 10e3; C1 = 10e-9; R2 = 100e3; Vsat = 12
t = np.linspace(0, 2, 400)
ax[0].plot(t, np.minimum(VOS + VOS * t / (R1 * C1), Vsat), color=ACC, lw=2, label=T('$R_2$ yok: doyuma gider', 'no $R_2$: saturates'))
tau = R2 * C1; ax[0].plot(t, VOS * (1 + R2 / R1) - VOS * (R2 / R1) * np.exp(-t / tau), color=GRN, lw=2, label=T('$R_2$ = 100 kΩ: 11 mV', '$R_2$ = 100 kΩ: 11 mV'))
ax[0].axhline(Vsat, color=GRY, lw=.8, ls=':'); ax[0].text(.05, Vsat - 1.3, T('besleme sınırı', 'supply limit'), fontsize=9, color=GRY)
ax[0].set_xlabel(T('zaman (s)', 'time (s)')); ax[0].set_ylabel('$V_{out}$ (V)'); ax[0].legend(frameon=False, fontsize=9, loc='center right'); clean(ax[0])
ax[0].set_title(T('$V_{in}$ = 0, $V_{OS}$ = 1 mV, $R_1C_1$ = 100 µs', '$V_{in}$ = 0, $V_{OS}$ = 1 mV, $R_1C_1$ = 100 µs'), fontsize=10)
f = np.logspace(0, 5, 400); w = 2 * np.pi * f
ax[1].loglog(f, 1 / (w * R1 * C1), color=GRY, lw=1.6, ls='--', label=T('ideal integral alıcı', 'ideal integrator'))
ax[1].loglog(f, (R2 / R1) / np.abs(1 + 1j * w * R2 * C1), color=GRN, lw=2, label=T('$R_2$ ile', 'with $R_2$'))
fc = 1 / (2 * np.pi * R2 * C1); ax[1].axvline(fc, color=COB, lw=.8, ls=':'); ax[1].text(fc * 1.3, 30, T('$1/(2\\pi R_2C_1)$\n≈ 159 Hz', '$1/(2\\pi R_2C_1)$\n≈ 159 Hz'), fontsize=9, color=COB)
ax[1].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax[1].set_ylabel(T('|kazanç|', '|gain|')); ax[1].legend(frameon=False, fontsize=9, loc='lower left'); clean(ax[1])
ax[1].set_title(T('köşenin üstünde integral alır', 'integrates above the corner'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-45-integ-yanit{SUF}.svg"))

# 3) Giriş öngerilim akımları: model ve eviren olmayan kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
def noninv(d, ox, comp):
    o = OA(d, (ox, 0), a='in2', flip=True)
    d.add(elm.Line().at(o.in2).left(1.6)); Pn = d.here; d.add(elm.Dot())
    d.add(elm.SourceI().at(Pn).down(1.4).label('$I_{B1}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    if comp:
        d.add(elm.Resistor().at(Pn).left(2.2).label('$R_1 \\parallel R_2$', loc='top', color=GRN).color(GRN))
    else:
        d.add(elm.Line().at(Pn).left(1.0))
    d.add(elm.Dot(open=True)); L(d, (d.here[0] - .2, d.here[1]), '$V_{in}$', halign='right')
    d.add(elm.Line().at(o.out).right(.5)); d.add(elm.Dot()); Po = d.here
    d.add(elm.Line().right(.6)); d.add(elm.Dot(open=True)); L(d, (Po[0] + .8, Po[1]), '$V_{out}$', halign='left')
    d.add(elm.Resistor().at(Po).down(2.4).label('$R_2$', loc='bottom')); d.add(elm.Dot()); F = d.here
    d.add(elm.Resistor().down(1.6).label('$R_1$', loc='bottom')); d.add(elm.Ground())
    Q = (o.in1[0] - .4, F[1]); d.add(elm.Line().at(F).tox(Q[0])); d.add(elm.Line().toy(o.in1[1])); d.add(elm.Line().tox(o.in1[0]))
    d.add(elm.Dot().at((Q[0], F[1]))); d.add(elm.SourceI().at((Q[0], F[1])).down(1.4).label('$I_{B2}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    return o
o = noninv(d, 2.6, False); L(d, (o.out[0] - 1.0, -5.6), '$V_{out} \\approx I_{B2} R_2$', fontsize=12); L(d, (o.out[0] - 1.0, -6.3), T('(a) hata', '(a) error'), fontsize=11, color=GRY)
o = noninv(d, 13.6, True); L(d, (o.out[0] - 1.0, -5.6), T('$V_{out} \\approx 0$  ($I_{B1} = I_{B2}$ ise)', '$V_{out} \\approx 0$  (if $I_{B1} = I_{B2}$)'), fontsize=12); L(d, (o.out[0] - 1.0, -6.3), T('(b) dengeleme direnci', '(b) compensation resistor'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-45-bias{SUF}.svg"))

# 4) Öngerilim akımı ve integral alıcı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
integ(d, 0, plus='gnd', ib=True); L(d, (3.6, -3.0), T('(a) $I_{B1}$, $C_1$ üzerinde integre edilir', '(a) $I_{B1}$ is integrated on $C_1$'), fontsize=11, color=GRY)
integ(d, 10.8, r2=True, plus='r', ib=True); L(d, (14.4, -3.0), T('(b) $R_2$ (kesin) + $R_1$ (kısmi)', '(b) $R_2$ (reliable) + $R_1$ (partial)'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-45-bias-integ{SUF}.svg"))

# 5) Kazanç-bant genişliği takası
fig, ax = plt.subplots(figsize=(6.6, 3.6)); A0 = 2e5; f0 = 5.0
f = np.logspace(0, 7, 500); H = A0 / (1 + 1j * f / f0)
ax.loglog(f, np.abs(H), color=GRY, lw=2, label=T('op-amp (açık çevrim)', 'op-amp (open loop)'))
for G, c in ((100, COB), (10, ACC)):
    b = 1 / G; Hc = H / (1 + b * H); ax.loglog(f, np.abs(Hc), color=c, lw=2, label=T(f'kapalı çevrim, kazanç {G}', f'closed loop, gain {G}'))
    fb = (1 + b * A0) * f0; ax.plot(fb, np.abs(A0 / (1 + b * A0)) / np.sqrt(2), 'o', color=c, ms=5); ax.text(fb * 1.3, G * .9, f'≈ {fb/1e3:.0f} kHz', color=c, fontsize=9)
ax.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax.set_ylabel(T('|kazanç|', '|gain|')); ax.set_ylim(.3, 5e5); ax.legend(frameon=False, fontsize=9, loc='lower left'); clean(ax)
ax.set_title(T('$A_0$ = 2×10$^5$, $f_0$ = 5 Hz (741 sınıfı)', '$A_0$ = 2×10$^5$, $f_0$ = 5 Hz (741 class)'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-45-gbw{SUF}.svg"))

# 6) Yükselme hızı (slew rate)
def sim(x, t, tau, SR):
    y = np.zeros_like(t); dt = t[1] - t[0]
    for i in range(1, len(t)): y[i] = y[i-1] + dt * np.clip((x[i-1] - y[i-1]) / tau, -SR, SR)
    return y
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); t = np.linspace(0, 12e-6, 3000); tau = 1e-6; SR = .5e6
for h in (.5, 1, 2, 4):
    x = np.where(t > 1e-6, h, 0)
    ax[0].plot(t * 1e6, sim(x, t, tau, 1e12), color=GRY, lw=1, ls='--')
    ax[0].plot(t * 1e6, sim(x, t, tau, SR), color=ACC, lw=2)
ax[0].plot([], [], color=GRY, ls='--', label=T('yalnız tek kutup', 'single pole only')); ax[0].plot([], [], color=ACC, lw=2, label=T('+ yükselme hızı sınırı', '+ slew-rate limit'))
ax[0].set_xlabel(T('zaman (µs)', 'time (µs)')); ax[0].set_ylabel('$V_{out}$ (V)'); ax[0].legend(frameon=False, fontsize=9, loc='upper left'); clean(ax[0])
ax[0].set_title(T('basamak yanıtı: τ = 1 µs, SR = 0,5 V/µs', 'step response: τ = 1 µs, SR = 0.5 V/µs'), fontsize=10)
t = np.linspace(0, 40e-6, 4000); x = 5 * np.sin(2 * np.pi * 50e3 * t)
ax[1].plot(t * 1e6, x, color=GRY, lw=1.4, ls='--', label=T('istenen 50 kHz, 5 V', 'desired 50 kHz, 5 V'))
ax[1].plot(t * 1e6, sim(x, t, .02e-6, SR), color=ACC, lw=2, label=T('çıkış (bozulmuş)', 'output (distorted)'))
ax[1].set_xlabel(T('zaman (µs)', 'time (µs)')); ax[1].set_ylabel('$V_{out}$ (V)'); ax[1].set_ylim(-6.5, 8); ax[1].legend(frameon=False, fontsize=9, loc='upper left', ncol=2); clean(ax[1])
ax[1].set_title(T('büyük sinüs: eğim sınırı üçgenleştirir', 'large sine: slope limit makes it a triangle'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-45-slew{SUF}.svg"))
