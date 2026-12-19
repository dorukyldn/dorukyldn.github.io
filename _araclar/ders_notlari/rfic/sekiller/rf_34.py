"""RF-34 şekilleri: 2/3 bölme ile ortalama 2,5 (zamanlama), bant genişliği ödünleşimi, ÷N/N+1 blok, N = 90,1 faz hatası testere dişi."""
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
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Zamanlama: 1 Hz giriş, ÷2 sonra ÷3, ortalama 2,5; 0,4 Hz referans; UP/DN
tt = np.linspace(0, 10, 4001)
def sq(edges, width, t):
    y = np.zeros_like(t)
    for e in edges:
        y[(t >= e) & (t < e + width)] = 1
    return y
clk = sq(np.arange(0, 10, 1.0), 0.5, tt)
div_e = [0, 2, 5, 7, 10]
div = np.zeros_like(tt)
for a, b in zip(div_e[:-1], div_e[1:]):
    div[(tt >= a) & (tt < a + 1)] = 1
ref_e = np.array([-0.25, 2.25, 4.75, 7.25, 9.75])
ref = sq(ref_e, 1.25, tt)
dn = sq([2], 0.25, tt) + sq([7], 0.25, tt)
up = sq([4.75], 0.25, tt) + sq([9.75], 0.25, tt)
fig, ax = plt.subplots(figsize=(6.8, 3.6))
rows = [(clk, T('giriş (1 Hz)', 'input (1 Hz)'), COB), (div, T('bölünmüş: ÷2, ÷3', 'divided: ÷2, ÷3'), ACC),
        (ref, T('referans (0,4 Hz)', 'reference (0.4 Hz)'), COB), (up, 'UP', ACC), (dn, 'DN', GR)]
for i, (y, lab, c) in enumerate(rows):
    off = (len(rows) - 1 - i) * 1.5
    ax.plot(tt, y + off, color=c, lw=1.4)
    ax.text(-0.3, off + 0.4, lab, ha='right', va='center', fontsize=8)
for e in (2, 5, 7):
    ax.axvline(e, color=GR, lw=0.6, ls=':')
ax.annotate('', xy=(0, -0.55), xytext=(5, -0.55), arrowprops=dict(arrowstyle='<->', color=GR))
ax.text(2.5, -0.95, T('tekrar periyodu 5 s → çıkıntı 0,2 Hz', 'repeat period 5 s → spur at 0.2 Hz'), ha='center', fontsize=8)
ax.set_xlim(-0.2, 10); ax.set_ylim(-1.3, 7.3); ax.set_yticks([])
ax.set_xlabel(T('zaman (s)', 'time (s)'))
for s in ('left', 'right', 'top'): ax.spines[s].set_visible(False)
save_mpl(fig, str(OUT / f"rf-34-bolme{SUF}.svg"))

# 2) Ödünleşim: çıkış faz gürültüsü iki bant genişliğiyle + referans çıkıntısı
f = np.logspace(3, 7.3, 400)
ref_in = -100.0  # N ile yükselmiş referans (dBc/Hz), gösterim
vco = -70 - 20*np.log10(f/1e4)  # serbest VCO, gösterim
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.semilogx(f, vco, color=GR, ls=':', lw=1.2, label=T('serbest VCO', 'free-running VCO'))
for bw, ls, c in ((5e4, '--', ACC), (2e5, '-', COB)):
    x4 = (f/bw)**4
    out = 10*np.log10(10**(ref_in/10)/(1 + x4) + 10**(vco/10)*x4/(1 + x4))
    ax.semilogx(f, out, color=c, ls=ls, lw=1.6, label=T(f'döngü BW {bw/1e3:.0f} kHz', f'loop BW {bw/1e3:.0f} kHz'))
ax.axvline(1e6, color=GR, lw=0.6)
ax.text(1.08e6, -66, T('$f_{ref}$: çıkıntı', '$f_{ref}$: spur'), fontsize=8)
ax.set_xlabel(T('taşıyıcıdan uzaklık (Hz)', 'offset from carrier (Hz)')); ax.set_ylabel('dBc/Hz')
ax.set_ylim(-150, -60); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8, loc='lower left')
save_mpl(fig, str(OUT / f"rf-34-odunlesim{SUF}.svg"))

# 3) Kesirli bölücü blok
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.15, 0)).label(r'$f_{ref}$', loc='left'))
d.add(dsp.Arrow().at((0, 0)).right(0.9))
pd = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('PFD', fontsize=10))
d.add(dsp.Arrow().at(pd.E).right(0.8))
cp = d.add(dsp.Box(w=1.8, h=1.0).anchor('W').label(T('yük pompası\n+ süzgeç', 'charge pump\n+ filter'), fontsize=9))
d.add(dsp.Arrow().at(cp.E).right(0.8))
vco = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('VCO', fontsize=10))
d.add(dsp.Line().at(vco.E).right(0.5)); d.add(dsp.Dot())
d.add(dsp.Arrow().right(0.8)); d.add(elm.Label().label(r'$f_{out} = (N + F)\, f_{ref}$', loc='right'))
xd = vco.E[0] + 0.5
d.add(dsp.Line().at((xd, 0)).down(1.6))
dv = d.add(dsp.Box(w=1.6, h=0.8).at((cp.S[0] + 0.8, -1.6)).anchor('center').label('÷N / N+1', fontsize=10))
d.add(dsp.Arrow().at((xd, -1.6)).to(dv.E)); d.add(dsp.Line().at(dv.W).tox(pd.S[0])); d.add(dsp.Arrow().to(pd.S))
d.add(dsp.Arrow().at((dv.S[0], -3.0)).to(dv.S))
d.add(elm.Label().at((dv.S[0], -3.45)).label(T('a çevrim ÷N, b çevrim ÷(N+1)', 'a cycles ÷N, b cycles ÷(N+1)'), loc='bottom', fontsize=9))
save_sd(d, str(OUT / f"rf-34-blok{SUF}.svg"))

# 4) N = 90,1: faz hatası testere dişi
fout = 901e6; Tv = 1/fout; Tr = 1/10e6
pat = [90]*9 + [91]
e = np.cumsum(pat*3)*Tv; r = Tr*np.arange(1, 31)
err = (e - r); err -= err.mean()
fig, ax = plt.subplots(figsize=(6.4, 2.8))
k = np.arange(1, 31)
ax.stem(k, err*1e12, linefmt=COB, markerfmt='o', basefmt=GR)
for x in (10, 20, 30): ax.axvline(x + 0.0, color=ACC, lw=0.6, ls=':')
ax.set_xlabel(T('referans çevrimi', 'reference cycle')); ax.set_ylabel(T('zaman hatası (ps)', 'timing error (ps)'))
ax.text(15.5, 600, T('her 10 çevrimde bir ÷91 → 1 MHz çıkıntı', 'one ÷91 every 10 cycles → 1 MHz spur'), ha='center', fontsize=8)
ax.set_ylim(-600, 720); ax.grid(alpha=0.3)
save_mpl(fig, str(OUT / f"rf-34-testere{SUF}.svg"))
