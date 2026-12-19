"""RF-36 şekilleri: sayısal akümülatör (birinci derece delta-sigma), x = 0,1 zaman dizisi, delta-sigma kaynaklı faz gürültüsü ve döngü süzmesi."""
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

# 1) Birinci derece sayısal delta-sigma: akümülatör + MSB seçici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.15, 0)).label(T('$x$ (k bit)', '$x$ (k bits)'), loc='left'))
d.add(dsp.Arrow().at((0, 0)).right(0.9))
s1 = d.add(dsp.SumSigma().anchor('W'))
d.add(elm.Label().at((s1.S[0] + 0.3, s1.S[1] - 0.35)).label('−', fontsize=12))
d.add(dsp.Arrow().at(s1.E).right(0.7)); d.add(elm.Label().at((s1.E[0] + 0.35, 0.2)).label('$e$', fontsize=10))
s2 = d.add(dsp.SumSigma().anchor('W'))
d.add(dsp.Arrow().at(s2.E).right(0.7))
rg = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('$z^{-1}$', fontsize=11))
d.add(dsp.Line().at(rg.E).right(0.4)); d.add(dsp.Dot())
xr = rg.E[0] + 0.4
d.add(elm.Label().at((xr + 0.05, 0.25)).label(r'$\hat y$', fontsize=10))
d.add(dsp.Line().at((xr, 0)).up(1.4)); d.add(dsp.Line().tox(s2.N[0])); d.add(dsp.Arrow().to(s2.N))
d.add(dsp.Arrow().at((xr, 0)).right(0.8))
q = d.add(dsp.Box(w=1.5, h=1.0).anchor('W').label('MSB', fontsize=10))
d.add(dsp.Line().at(q.E).right(0.4)); d.add(dsp.Dot())
d.add(dsp.Arrow().right(0.8)); d.add(elm.Label().label(T('$y$ (1 bit) → ÷N / N+1', '$y$ (1 bit) → ÷N / N+1'), loc='right'))
xq = q.E[0] + 0.4
d.add(dsp.Line().at((xq, 0)).down(1.6)); d.add(dsp.Line().tox(s1.S[0])); d.add(dsp.Arrow().to(s1.S))
d.add(elm.Label().at(((s2.N[0] + xr)/2, 1.75)).label(T('akümülatör', 'accumulator'), fontsize=9))
save_sd(d, str(OUT / f"rf-36-akum{SUF}.svg"))

# 2) x = 0,1, ±0,5 nicemleyici: zaman dizisi
x = 0.1; yh = 0.5; y = 0.5; YH = []; Y = []
for k in range(21):
    if k > 0: yh = yh + x - y
    y = 0.5 if yh >= 0 else -0.5
    YH.append(yh); Y.append(y)
k = np.arange(21)
fig, ax = plt.subplots(figsize=(6.6, 2.8))
ax.step(k, Y, where='post', color=ACC, lw=1.6, label=T('$y$ (çıkış)', '$y$ (output)'))
ax.plot(k, YH, 'o', color=COB, ms=5, label=T(r'$\hat y$ (nicemleyici girişi)', r'$\hat y$ (quantiser input)'))
ax.axhline(0.1, color=GR, ls='--', lw=1, label=T('ortalama 0,1', 'mean 0.1'))
for xv in (0, 5, 10, 15, 20): ax.axvline(xv, color=GR, lw=0.5, ls=':')
ax.set_xlabel(T('saat çevrimi', 'clock cycle')); ax.set_ylim(-0.75, 0.85); ax.grid(alpha=0.3)
ax.legend(fontsize=8, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.45))
save_mpl(fig, str(OUT / f"rf-36-zaman{SUF}.svg"))

# 3) Delta-sigma faz gürültüsü (süzülmemiş) ve döngü süzmesi
fr = 10e6
f = np.logspace(4, np.log10(5e6), 300)
fig, ax = plt.subplots(figsize=(6.4, 3.1))
for L, ls in ((2, ':'), (3, '-')):
    S = (2*np.pi)**2/(12*fr)*(2*np.sin(np.pi*f/fr))**(2*(L-1))/2
    ax.semilogx(f, 10*np.log10(S), color=GR, ls=ls, lw=1.2, label=T(f'{L}. derece, süzülmemiş', f'order {L}, unfiltered'))
S3 = (2*np.pi)**2/(12*fr)*(2*np.sin(np.pi*f/fr))**4/2
for bw, c in ((1e6, ACC), (2e5, COB)):
    bs = '1 MHz' if bw >= 1e6 else f'{bw/1e3:.0f} kHz'
    H2 = 1/(1 + (f/bw)**4)
    ax.semilogx(f, 10*np.log10(S3*H2), color=c, lw=1.7, label=T(f'3. derece, döngü BW {bs}', f'order 3, loop BW {bs}'))
ax.plot([1e6], [-100], 'kx', ms=8); ax.text(1.1e6, -98, T('hedef −100 dBc/Hz', 'target −100 dBc/Hz'), fontsize=8)
ax.set_xlabel(T('taşıyıcıdan uzaklık (Hz)', 'offset from carrier (Hz)')); ax.set_ylabel('dBc/Hz')
ax.set_ylim(-170, -50); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=7.5, loc='lower right')
save_mpl(fig, str(OUT / f"rf-36-fg{SUF}.svg"))
