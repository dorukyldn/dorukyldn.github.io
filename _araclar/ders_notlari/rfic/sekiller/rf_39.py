"""RF-39 şekilleri: D sınıfı akım dalga biçimleri, iki ton ve üçüncü derece ara modülasyon, Kartezyen geri besleme blok, 16-QAM ve I/Q kazanç uyumsuzluğu."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
import schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) D sınıfı: anahtar akımı kare dalga, bobin DC, yük tarafı ve temel bileşen
t = np.linspace(0, 2, 1600)
sq = (np.mod(t, 1) < 0.5).astype(float)
fig, ax = plt.subplots(figsize=(6.6, 2.9))
ax.plot(t, sq, color=COB, lw=1.6, label=T('anahtar akımı $i_D/I_{max}$', 'switch current $i_D/I_{max}$'))
ax.axhline(0.5, color=GR, ls=':', lw=1.2, label=T('RF bobini: $I_{max}/2$', 'RF choke: $I_{max}/2$'))
ax.plot(t, (2/np.pi)*np.cos(2*np.pi*(t - 0.25)), color=ACC, lw=1.6, ls='--', label=T('yüke giden temel: $(2/\\pi)I_{max}$', 'fundamental to load: $(2/\\pi)I_{max}$'))
ax.set_xlabel(T('zaman (periyot)', 'time (periods)')); ax.grid(alpha=0.3); ax.set_ylim(-0.9, 1.5)
ax.legend(fontsize=8, loc='upper right', ncol=2)
save_mpl(fig, str(OUT / f"rf-39-d{SUF}.svg"))

# 2) İki ton + kübik doğrusal olmama
fs = 1000.0; n = 2**14; tt = np.arange(n)/fs
f1, f2 = 100.0, 110.0
x = np.cos(2*np.pi*f1*tt) + np.cos(2*np.pi*f2*tt)
y = x - 0.05*x**3
Y = np.abs(np.fft.rfft(y*np.hanning(n)))/(n/4)
ff = np.fft.rfftfreq(n, 1/fs)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
ax.plot(ff, 20*np.log10(Y + 1e-9), color=COB, lw=1.0)
for fx, lab in ((2*f1 - f2, '$2f_1-f_2$'), (2*f2 - f1, '$2f_2-f_1$')):
    ax.annotate(lab, xy=(fx, -24), xytext=(fx, -8), ha='center', fontsize=9, color=ACC, arrowprops=dict(arrowstyle='->', color=ACC))
ax.text(f1 - 1, 4, '$f_1$', ha='right', fontsize=9); ax.text(f2 + 1, 4, '$f_2$', ha='left', fontsize=9)
ax.set_xlim(70, 140); ax.set_ylim(-80, 15)
ax.set_xlabel(T('frekans (göreli)', 'frequency (relative)')); ax.set_ylabel('dB'); ax.grid(alpha=0.3)
save_mpl(fig, str(OUT / f"rf-39-im3{SUF}.svg"))

# 3) Kartezyen geri besleme
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=1.0)
def path(y, nm, lo):
    d.add(elm.Label().at((-0.15, y)).label(f'${nm}_{{in}}$', loc='left'))
    d.add(dsp.Arrow().at((0, y)).right(0.7))
    s = d.add(dsp.SumSigma().anchor('W'))
    d.add(dsp.Arrow().at(s.E).right(0.6))
    h = d.add(dsp.Box(w=1.1, h=0.8).anchor('W').label('$H(s)$', fontsize=10))
    d.add(dsp.Arrow().at(h.E).right(0.6))
    m = d.add(dsp.Mixer().anchor('W'))
    d.add(elm.Label().at((m.N[0], m.N[1] + 0.35)).label(lo, fontsize=9))
    return s, m
sI, mI = path(1.5, 'I', r'$\cos\omega_0 t$')
sQ, mQ = path(-1.5, 'Q', r'$\sin\omega_0 t$')
xs = mI.E[0] + 0.8
sm = d.add(dsp.SumSigma().right().at((xs - 0.5, 0)).anchor('W'))
d.add(dsp.Line().at(mI.E).tox(sm.N[0])); d.add(dsp.Arrow().to(sm.N))
d.add(dsp.Line().at(mQ.E).tox(sm.S[0])); d.add(dsp.Arrow().to(sm.S))
d.add(dsp.Arrow().at(sm.E).right(0.6))
pa = d.add(dsp.Amp().anchor('input').label('PA', loc='top', fontsize=10))
d.add(dsp.Line().at(pa.out).right(0.4)); dt = d.add(dsp.Dot())
xo, yo = pa.out[0] + 0.4, pa.out[1]
d.add(dsp.Arrow().at((xo, yo)).right(0.7)); d.add(elm.Antenna())
yb = sQ.S[1] - 1.6
d.add(dsp.Line().at((xo, yo)).toy(-1.2))
at = d.add(dsp.Box(w=0.9, h=0.7).at((xo, -1.2)).anchor('N').label('1/A', fontsize=9))
d.add(dsp.Line().at(at.S).toy(yb))
xm = (sQ.S[0] + xo)/2
fb = d.add(dsp.Mixer().right().at((xm - 0.4, yb)).anchor('W'))
d.add(dsp.Arrow().at((xo, yb)).to(fb.E))
d.add(elm.Label().at((fb.S[0], fb.S[1] - 0.35)).label(T('aşağı çevirme (I, Q)', 'down-conversion (I, Q)'), fontsize=9))
xl = sI.S[0] - 1.3
d.add(dsp.Line().at(fb.W).tox(xl)); d.add(dsp.Line().toy(sI.S[1] - 0.6))
d.add(dsp.Line().tox(sI.S[0])); d.add(dsp.Arrow().to(sI.S))
d.add(dsp.Line().at((xl, sQ.S[1] - 0.6)).tox(sQ.S[0])); d.add(dsp.Arrow().to(sQ.S))
d.add(dsp.Dot().at((xl, sQ.S[1] - 0.6)))
d.add(elm.Label().at((sI.S[0] - 0.25, sI.S[1] - 0.3)).label('−', fontsize=11)); d.add(elm.Label().at((sQ.S[0] - 0.25, sQ.S[1] - 0.3)).label('−', fontsize=11))
save_sd(d, str(OUT / f"rf-39-kartezyen{SUF}.svg"))

# 4) 16-QAM, I/Q kazanç uyumsuzluğu
lv = np.array([-3, -1, 1, 3]); I, Q = np.meshgrid(lv, lv)
e = 10**(1/20)
fig, ax = plt.subplots(figsize=(3.6, 3.4))
ax.plot(I.ravel(), Q.ravel(), 'o', color=COB, ms=7, label=T('ideal', 'ideal'))
ax.plot(np.sqrt(e)*I.ravel(), Q.ravel()/np.sqrt(e), 'x', color=ACC, ms=7, label=T('I/Q 1 dB uyumsuz', 'I/Q 1 dB mismatch'))
for v in (-2, 0, 2): ax.axvline(v, color=GR, lw=0.5, ls=':'); ax.axhline(v, color=GR, lw=0.5, ls=':')
ax.set_xlabel('I'); ax.set_ylabel('Q'); ax.set_aspect('equal'); ax.set_xlim(-4.2, 4.2); ax.set_ylim(-4.2, 4.6)
ax.legend(fontsize=7.5, loc='upper center', ncol=2)
save_mpl(fig, str(OUT / f"rf-39-evm{SUF}.svg"))
