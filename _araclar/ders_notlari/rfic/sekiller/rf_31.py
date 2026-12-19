"""RF-31 şekilleri: PLL blok diyagramı, birinci tip döngünün basamak ve rampa yanıtı, XOR ve PFD karakteristiği, PFD durum diyagramı ve devresi."""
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

# 1) PLL blok diyagramı
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.15, 0)).label(r'$\phi_{ref}$', loc='left'))
d.add(dsp.Arrow().at((0, 0)).right(1.0))
pd = d.add(dsp.Box(w=1.6, h=1.0).anchor('W').label(T('faz\ndedektörü', 'phase\ndetector'), fontsize=9))
d.add(dsp.Arrow().at(pd.E).right(1.0))
lf = d.add(dsp.Box(w=1.6, h=1.0).anchor('W').label(T('döngü\nsüzgeci', 'loop\nfilter'), fontsize=9))
d.add(dsp.Arrow().at(lf.E).right(1.0).label('$V_{ctrl}$', loc='top', fontsize=9))
vco = d.add(dsp.Box(w=1.6, h=1.0).anchor('W').label('VCO\n$K_{vco}/s$', fontsize=9))
d.add(dsp.Line().at(vco.E).right(0.6)); d.add(dsp.Dot())
d.add(dsp.Arrow().right(0.8)); d.add(elm.Label().label(r'$\phi_{out}$', loc='right'))
d.add(dsp.Line().at((vco.E[0] + 0.6, 0)).down(1.3)); d.add(dsp.Line().tox(pd.S[0])); d.add(dsp.Arrow().to(pd.S))
save_sd(d, str(OUT / f"rf-31-blok{SUF}.svg"))

# 2) Tek integratörlü döngü: basamak ve rampa yanıtı (A = 5 1/s)
A = 2.0; t = np.linspace(0, 2, 400)
step = 1 - np.exp(-A*t)
ramp_out = t - (1 - np.exp(-A*t))/A
fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.9))
axs[0].plot(t, np.ones_like(t), color=GR, ls='--', label=T('giriş', 'input')); axs[0].plot(t, step, color=COB, lw=2, label=T('çıkış', 'output'))
axs[0].set_title(T('basamak: hata → 0', 'step: error → 0'), fontsize=10)
axs[1].plot(t, t, color=GR, ls='--', label=T('giriş', 'input')); axs[1].plot(t, ramp_out, color=COB, lw=2, label=T('çıkış', 'output'))
axs[1].annotate('', (1.8, 1.8 - 1/A), (1.8, 1.8), arrowprops=dict(arrowstyle='<->', color=ACC))
axs[1].text(1.6, 1.62, '$1/A$', color=ACC, fontsize=10)
axs[1].set_title(T('rampa: sabit hata 1/A', 'ramp: constant error 1/A'), fontsize=10)
for a in axs: a.set_xlabel(T('zaman (s)', 'time (s)')); a.grid(alpha=0.3); a.legend(fontsize=8, loc='lower right')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-31-yanit{SUF}.svg"))

# 3) XOR ve PFD karakteristiği
ph = np.linspace(-2*np.pi, 2*np.pi, 801)
xor = np.abs(((ph + np.pi) % (2*np.pi)) - np.pi)/np.pi
fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.9))
axs[0].plot(ph/np.pi, xor, color=COB, lw=2); axs[0].set_title('XOR', fontsize=10)
axs[0].set_ylabel(r'$\overline{V}_{out}/V_{DD}$'); axs[0].plot([0.5, -0.5], [0.5, 0.5], 'o', color=ACC)
axs[0].text(0.62, 0.42, T('kilit', 'lock'), color=ACC, ha='left', fontsize=8); axs[0].text(-0.62, 0.42, T('kilit', 'lock'), color=ACC, ha='right', fontsize=8)
pfd = np.clip(ph/(2*np.pi), -1, 1)
axs[1].plot(ph/np.pi, pfd, color=COB, lw=2); axs[1].set_title('PFD', fontsize=10); axs[1].set_ylabel(r'$\overline{V}_{out}/V_{DD}$')
axs[1].plot(0, 0, 'o', color=ACC); axs[1].text(0.15, -0.2, T('kilit', 'lock'), color=ACC, fontsize=8)
for a in axs: a.set_xlabel(r'$(\phi_{ref} - \phi_{out})/\pi$'); a.grid(alpha=0.3)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-31-karakteristik{SUF}.svg"))

# 4) PFD durum diyagramı
fig, ax = plt.subplots(figsize=(6.4, 2.4)); ax.set_xlim(-0.5, 6.5); ax.set_ylim(-1.3, 1.3); ax.axis('off')
for x, lab in ((0, '−1'), (3, '0'), (6, '+1')):
    ax.add_patch(plt.Circle((x, 0), 0.45, fill=False, ec=COB, lw=2)); ax.text(x, 0, lab, ha='center', va='center', fontsize=12)
kw = dict(arrowstyle='->', color='#111111', lw=1.3, connectionstyle='arc3,rad=-0.35')
ax.annotate('', (5.55, 0.15), (3.45, 0.15), arrowprops=kw); ax.text(4.5, 0.85, r'$\uparrow V_{ref}$', ha='center', fontsize=10)
ax.annotate('', (3.45, -0.15), (5.55, -0.15), arrowprops=kw); ax.text(4.5, -0.95, r'$\uparrow V_{out}$', ha='center', fontsize=10)
ax.annotate('', (0.45, -0.15), (2.55, -0.15), arrowprops=kw); ax.text(1.5, -0.95, r'$\uparrow V_{out}$', ha='center', fontsize=10)
ax.annotate('', (2.55, 0.15), (0.45, 0.15), arrowprops=kw); ax.text(1.5, 0.85, r'$\uparrow V_{ref}$', ha='center', fontsize=10)
save_mpl(fig, str(OUT / f"rf-31-durum{SUF}.svg"))

# 5) PFD devresi: iki D flip-flop + VE kapısı
import schemdraw.logic as logic
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=1.0)
def dff(y, clk, q, clrside):
    b = d.add(elm.Ic(pins=[elm.IcPin(name='D', side='left', slot='2/2'), elm.IcPin(name='>', side='left', slot='1/2'),
                           elm.IcPin(name='Q', side='right'), elm.IcPin(name='CLR', side=clrside)], size=(1.8, 1.6)).at((0, y)))
    d.add(elm.Line().at(b.D).left(0.6)); d.add(elm.Label().label("'1'", loc='left'))
    d.add(elm.Line().at(b['>']).left(0.6)); d.add(elm.Label().label(clk, loc='left'))
    d.add(elm.Line().at(b.Q).right(3.8)); d.add(elm.Label().label(q, loc='right'))
    return b
up = dff(2.6, '$V_{ref}$', 'UP', 'bot'); dn = dff(-1.6, '$V_{out}$', 'DN', 'top')
ym = (up.CLR[1] + dn.CLR[1])/2
g = d.add(logic.And(inputs=2).left().at((up.Q[0] + 1.0, ym)).anchor('out'))
top, bot = (g.in1, g.in2) if g.in1[1] > g.in2[1] else (g.in2, g.in1)
xt = up.Q[0] + 2.9
d.add(elm.Wire('-|').at(top).to((xt, up.Q[1]))); d.add(elm.Dot().at((xt, up.Q[1])))
d.add(elm.Wire('-|').at(bot).to((xt, dn.Q[1]))); d.add(elm.Dot().at((xt, dn.Q[1])))
d.add(elm.Line().at(g.out).tox(up.CLR[0])); d.add(elm.Dot())
d.add(elm.Line().at((up.CLR[0], ym)).to(up.CLR)); d.add(elm.Line().at((dn.CLR[0], ym)).to(dn.CLR))
save_sd(d, str(OUT / f"rf-31-pfd{SUF}.svg"))
