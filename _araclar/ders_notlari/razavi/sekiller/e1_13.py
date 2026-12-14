"""E1-13 şekilleri: gerilim kontrollü akım kaynağıyla kuvvetlendirici, taşıyıcı enjeksiyonu, asimetrik katkılama, npn yapı ve sembol, iki diyot uyarısı, kutuplama düzeni, transistör içindeki akış, bazdaki elektron yoğunluğu, I_C - V_BE."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
from matplotlib.patches import Rectangle, FancyArrowPatch
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GRN = '#1f9e5a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
def region(ax, x0, x1, y0, y1, c, txt, a=.16):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=c, alpha=a, ec='none'))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec='black', lw=1.2))
    if txt: ax.text((x0 + x1) / 2, y1 + .35, txt, ha='center', va='center', fontsize=12, color='black')
def arr(ax, x0, y0, x1, y1, c, lw=1.6):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=12, color=c, lw=lw))

# 1) Bağımlı kaynakla kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += elm.SourceSin().up(3).label('$V_{in}$', loc='bottom')
d += elm.Line().right(2); d += elm.Dot(open=True)
d += elm.Line().at((0, 0)).right(2); d += elm.Dot(open=True)
d += elm.Label().at((2.35, 2.6)).label('+'); d += elm.Label().at((2.35, .4)).label('−'); d += elm.Label().at((2.45, 1.5)).label('$V_1$', halign='left')
d += elm.SourceControlledI().at((4.6, 3)).down(3).label('$KV_1$', loc='bottom')
d += elm.Line().at((4.6, 3)).right(2); d += elm.Resistor().down(3).label('$R_L$', loc='bottom'); d += elm.Line().left(2)
d += elm.Line().at((6.6, 3)).right(1.2); d += elm.Dot(open=True); d += elm.Line().at((6.6, 0)).right(1.2); d += elm.Dot(open=True)
d += elm.Label().at((8.0, 2.6)).label('+'); d += elm.Label().at((8.0, .4)).label('−'); d += elm.Label().at((8.1, 1.5)).label('$V_{out}$', halign='left')
d += elm.Line().at((1.6, 3.8)).right(4.4).linestyle('--').color(COB); d += elm.Line().down(4.6).linestyle('--').color(COB)
d += elm.Line().left(4.4).linestyle('--').color(COB); d += elm.Line().up(4.6).linestyle('--').color(COB)
d += elm.Label().at((3.8, 4.15)).label(T('kuvvetlendirici', 'amplifier'), color=COB, fontsize=11)
save_sd(d, str(OUT / f"e1-13-kuvvetlendirici-devre{SUF}.svg"))
fig, ax = plt.subplots(figsize=(5.2, 2.5))
t = np.linspace(0, 2, 600); vin = .3 * np.sin(2 * np.pi * t)
ax.plot(t, vin, color='black', lw=1.6, ls='--', label='$V_{in}$'); ax.plot(t, -5 * vin, color=ACC, lw=2.4, label='$V_{out} = -5\\,V_{in}$')
ax.axhline(0, color='black', lw=.7); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(T('zaman', 'time')); clean(ax)
ax.legend(frameon=False, fontsize=10, loc='upper right', ncol=2, bbox_to_anchor=(1, 1.15)); ax.set_ylim(-1.7, 1.9)
save_mpl(fig, str(OUT / f"e1-13-kuvvetlendirici-egri{SUF}.svg"))

# 2) Ters kutuplanmış jonksiyona taşıyıcı enjeksiyonu
fig, ax = plt.subplots(figsize=(5.8, 2.4)); ax.set_xlim(-.3, 13.5); ax.set_ylim(-1.3, 3.2); ax.axis('off'); ax.set_aspect('equal')
region(ax, 0, 4, 0, 2.4, COB, 'n'); region(ax, 6, 10, 0, 2.4, ACC, 'p')
ax.add_patch(Rectangle((4, 0), 2, 2.4, fc='none', ec='black', lw=1.2, ls='--'))
for y in (.45, 1.75): ax.text(4.5, y, '+', ha='center', va='center', fontsize=12, color='black'); ax.text(5.5, y, '−', ha='center', va='center', fontsize=12, color='black')
arr(ax, 4.2, 2.1, 5.8, 2.1, 'black', 1.2); ax.text(5, 2.75, '$\\vec{E}$', ha='center', fontsize=12, color='black')
ax.plot(5.6, 1.1, 'o', ms=7, color=COB); arr(ax, 5.45, 1.1, 1.5, 1.1, COB, 2)
arr(ax, 10.3, 1.1, 5.8, 1.1, GRN, 1.4); ax.text(10.4, 1.1, T('dışarıdan enjekte\nedilen elektron', 'electron injected\nfrom outside'), fontsize=9.5, color=GRN, va='center')
ax.plot([0, 0, 3.3], [0, -.9, -.9], color='black', lw=1.2); ax.plot([10, 10, 6.7], [0, -.9, -.9], color='black', lw=1.2)
ax.plot([3.3, 3.3], [-.6, -1.2], color='black', lw=2); ax.plot([3.6, 3.6], [-.75, -1.05], color='black', lw=2); ax.text(3.0, -.55, '+', fontsize=11, color='black')
ax.plot([3.6, 6.7], [-.9, -.9], color='black', lw=1.2)
ax.text(5, -.6, T('ters kutuplama', 'reverse bias'), ha='center', fontsize=10, color='black')
save_mpl(fig, str(OUT / f"e1-13-enjeksiyon{SUF}.svg"))

# 3) Asimetrik katkılama
fig, ax = plt.subplots(figsize=(6.2, 2.4)); ax.set_xlim(-.3, 10.3); ax.set_ylim(-.9, 3.2); ax.axis('off'); ax.set_aspect('equal')
region(ax, 0, 5, 0, 2.4, COB, '$n^+$  ($N_D = 10^{17}$ cm$^{-3}$)', .28); region(ax, 5, 10, 0, 2.4, ACC, '$p$  ($N_A = 10^{15}$ cm$^{-3}$)', .1)
for y in (.35, .65, .95, 1.25, 1.55): arr(ax, 3.2, y, 6.8, y, COB, 1.4)
arr(ax, 6.8, 1.85, 3.2, 1.85, ACC, 1.4)
ax.text(5, -.55, T('çok sayıda elektron →, birkaç deşik ←  (ör. 100 : 1)', 'many electrons →, few holes ←  (e.g. 100 : 1)'), ha='center', fontsize=10, color='black')
save_mpl(fig, str(OUT / f"e1-13-asimetrik{SUF}.svg"))

# 4) Yapı ve sembol
fig, ax = plt.subplots(figsize=(3.0, 3.6)); ax.set_xlim(-1.8, 3.6); ax.set_ylim(-1.0, 6.4); ax.axis('off'); ax.set_aspect('equal')
region(ax, 0, 2, 0, 2, COB, '', .28); region(ax, 0, 2, 2, 2.7, ACC, '', .14); region(ax, 0, 2, 2.7, 5, COB, '', .12)
ax.text(1, 1, '$n^+$', ha='center', va='center', fontsize=13, color='black'); ax.text(1, 2.35, '$p$', ha='center', va='center', fontsize=12, color='black'); ax.text(1, 3.85, '$n$', ha='center', va='center', fontsize=13, color='black')
for y, lbl in ((1, T('Emetör (E)', 'Emitter (E)')), (2.35, T('Baz (B)', 'Base (B)')), (3.85, T('Kolektör (C)', 'Collector (C)'))):
    ax.plot([2, 2.4], [y, y], color='black', lw=1.4); ax.text(2.5, y, lbl, va='center', fontsize=10.5, color='black')
ax.annotate('', (-.3, 2.0), (-.3, 2.7), arrowprops=dict(arrowstyle='<->', color='black', lw=.9)); ax.text(-.4, 2.35, T('ince', 'thin'), ha='right', va='center', fontsize=9.5, color='black')
save_mpl(fig, str(OUT / f"e1-13-yapi{SUF}.svg"))
d = schemdraw.Drawing(show=False); d.config(fontsize=13, unit=2)
d += (Q := elm.BjtNpn(circle=False).label('npn', loc='right', ofst=.3))
d += elm.Label().at(Q.collector).label('C', loc='top'); d += elm.Label().at(Q.emitter).label('E', loc='bottom'); d += elm.Label().at(Q.base).label('B', loc='left')
save_sd(d, str(OUT / f"e1-13-sembol{SUF}.svg"))

# 5) İki diyot uyarısı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += elm.Dot().at((0, 0)).label('B', loc='left')
d += elm.Diode().at((0, 0)).to((1.4, 1.4)).label('$D_{BC}$', loc='top')
d += elm.Diode().at((0, 0)).to((1.4, -1.4)).label('$D_{BE}$', loc='bottom')
d += elm.Label().at((1.4, 1.75)).label('C'); d += elm.Label().at((1.4, -1.75)).label('E')
d += elm.Label().at((3.0, 0)).label('≠', fontsize=26, color=ACC)
d += (Q := elm.BjtNpn(circle=False).theta(0).at((4.4, 0)).anchor('base'))
d += elm.Label().at(Q.collector).label('C', loc='top'); d += elm.Label().at(Q.emitter).label('E', loc='bottom'); d += elm.Label().at(Q.base).label('B', loc='left')
save_sd(d, str(OUT / f"e1-13-iki-diyot{SUF}.svg"))

# 6) Kutuplama düzeni
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (Q := elm.BjtNpn(circle=False).at((3, 2)).anchor('base'))
d += elm.Line().at(Q.base).left(1.2); d += (b := elm.Battery().down().reverse().length(Q.base[1] - 0).label('$V_{BE}$', loc='bottom'))
d += elm.Line().at(Q.emitter).down(Q.emitter[1]); d += elm.Line().left(Q.emitter[0] - b.end[0])
d += elm.Line().at(Q.collector).up(.6); d += elm.Line().right(2.2); d += (c := elm.Battery().down().reverse().toy(0).label('$V_{CE}$'))
d += elm.Line().left(c.end[0] - Q.emitter[0])
d += elm.Label().at((Q.emitter[0], -.6)).label('$V_{CB} = V_{CE} - V_{BE} \\geq 0$', fontsize=11, color=ACC)
save_sd(d, str(OUT / f"e1-13-kutuplama{SUF}.svg"))

# 7) Transistör içindeki akış
fig, ax = plt.subplots(figsize=(5.8, 2.6)); ax.set_xlim(-.6, 12.2); ax.set_ylim(-1.6, 3.7); ax.axis('off'); ax.set_aspect('equal')
region(ax, 0, 4, 0, 2.4, COB, '$n^+$ (E)', .28); region(ax, 4, 5.6, 0, 2.4, ACC, '$p$ (B)', .14); region(ax, 5.6, 11.6, 0, 2.4, COB, '$n$ (C)', .12)
ax.add_patch(Rectangle((5.6, 0), 1.3, 2.4, fc='none', ec='black', lw=1, ls='--')); ax.text(6.25, -.4, T('tüketim', 'depletion'), ha='center', fontsize=9, color='black')
for y in (.4, .75, 1.1, 1.45): arr(ax, 2.2, y, 9.6, y, COB, 1.4)
arr(ax, 5.2, 1.85, 2.2, 1.85, ACC, 1.3); ax.text(2.0, 1.85, T('deşikler', 'holes'), ha='right', va='center', fontsize=9.5, color=ACC)
ax.text(9.8, .9, T('elektronlar', 'electrons'), va='center', fontsize=9.5, color=COB)

arr(ax, 10.6, -1.1, 1.0, -1.1, 'black', 1.4); ax.text(5.8, -1.5, T('geleneksel akım: kolektörden emetöre', 'conventional current: collector to emitter'), ha='center', fontsize=9.5, color='black')
save_mpl(fig, str(OUT / f"e1-13-akis{SUF}.svg"))

# 8) Bazdaki elektron yoğunluğu
fig, ax = plt.subplots(figsize=(4.6, 2.7))
ax.axvspan(0, 1, color=ACC, alpha=.12); ax.plot([0, 1], [1, 0.02], color=COB, lw=2.6)
ax.text(.5, 1.07, T('baz', 'base'), ha='center', fontsize=10.5, color='black'); ax.text(-.04, 1.0, T('emetör\nkenarı', 'emitter\nedge'), ha='right', va='center', fontsize=9.5, color='black'); ax.text(1.04, .06, T('kolektör tüketim\nbölgesi kenarı', 'collector depletion\nedge'), ha='left', va='bottom', fontsize=9.5, color='black')
ax.text(.55, .6, T('eğim → difüzyon akımı', 'slope → diffusion current'), fontsize=10, color=COB, rotation=-27)
ax.set_xlim(-.45, 1.75); ax.set_ylim(0, 1.2); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel('x'); ax.set_ylabel('$n(x)$'); clean(ax)
save_mpl(fig, str(OUT / f"e1-13-yogunluk{SUF}.svg"))

# 9) I_C - V_BE
IS = 1e-16; VT = .026
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.8))
v = np.linspace(.6, .84, 300); ic = IS * np.exp(v / VT) * 1e3
a1.plot(v, ic, color=ACC, lw=2.4); a1.set_xlabel('$V_{BE}$ (V)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_ylim(0, 4); a1.grid(alpha=.25); clean(a1)
a1.plot([.8, .81], [IS * np.exp(.8 / VT) * 1e3, IS * np.exp(.81 / VT) * 1e3], 'o', color=COB, ms=5)
a1.text(.62, 3.4, T('$I_S = 10^{-16}$ A (varsayım)', '$I_S = 10^{-16}$ A (assumed)'), fontsize=9.5, color='black')
a2.semilogy(v, ic, color=ACC, lw=2.4); a2.set_xlabel('$V_{BE}$ (V)'); a2.set_ylabel('$I_C$ (mA)'); a2.grid(alpha=.25, which='both'); clean(a2)
a2.text(.61, 1, T('her 60 mV\'ta ×10', '×10 per 60 mV'), fontsize=10, color=COB)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-13-ic-vbe{SUF}.svg"))
