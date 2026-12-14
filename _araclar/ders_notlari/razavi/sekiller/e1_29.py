"""E1-29 şekilleri: gerilim kontrollü akım kaynağıyla kuvvetlendirici, Moore yasası, metal–yalıtkan–p tipi kapasitör, MOS yapısı, sembol, eşik altı ve üstü kesit, test devreleri ve nitel karakteristikler."""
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
from matplotlib.patches import Rectangle, FancyArrowPatch

# 1) Gerilim kontrollü akım kaynağıyla kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(2.4).label('$v_{in}$', loc='top', color=COB).color(COB))
d.add(elm.Line().right(1.6)); d.add(elm.Dot(open=True)); L(d, (1.6, 2.8), '+', fontsize=11)
L(d, (1.95, 1.2), '$v_1$', halign='left'); L(d, (1.6, -.4), '−', fontsize=11)
d.add(elm.Line().at((0, 0)).right(1.6)); d.add(elm.Dot(open=True))
d.add(elm.Line().at((1.6, 0)).right(2.8))
d.add(elm.SourceControlledI().at((4.4, 0)).up(2.4).label('$k\\,v_1$', loc='top').reverse())
d.add(elm.Line().right(2.0)); d.add(elm.Dot()); d.add(elm.Resistor().down(2.4).label('$R_L$', loc='bottom')); d.add(elm.Line().left(2.0))
d.add(elm.Line().at((6.4, 2.4)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (7.7, 2.4), '$v_{out} = -k R_L\\,v_{in}$', halign='left', color=ACC)
save_sd(d, str(OUT / f"e1-29-kuvvetlendirici{SUF}.svg"))

# 2) Moore yasası (kendi karşılaştırmamız)
yr = np.linspace(1971, 2011, 200)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.semilogy(yr, 2300 * 2 ** ((yr - 1971) / 1.5), color=GRY, ls='--', lw=1.5, label=T('18 ayda bir ikiye katlanma', 'doubling every 18 months'))
ax.semilogy(yr, 2300 * 2 ** ((yr - 1971) / 2.0), color=COB, lw=2, label=T('24 ayda bir ikiye katlanma', 'doubling every 24 months'))
ax.semilogy([1971, 2011], [2300, 2e9], 'o', color=ACC, ms=7)
ax.text(1972.5, 2300, T('1971: 2300', '1971: 2,300'), fontsize=9, color=ACC, va='center')
ax.text(2009.5, 2e9 * .25, T('2011: ~2 milyar', '2011: ~2 billion'), fontsize=9, color=ACC, ha='right')
ax.set_xlabel(T('yıl', 'year')); ax.set_ylabel(T('çip başına transistör', 'transistors per chip'))
ax.grid(alpha=.25, which='major'); ax.legend(fontsize=9, frameon=False, loc='upper left'); clean(ax)
save_mpl(fig, str(OUT / f"e1-29-moore{SUF}.svg"))

# 3) Metal–yalıtkan–p tipi kapasitör
def box(ax, x0, y0, x1, y1, fc, a=1, ec='black', lw=1.2, hatch=None):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, alpha=a, ec='none', hatch=hatch))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec=ec, lw=lw))
def wire(ax, pts, c='black', lw=1.4):
    xs, ys = zip(*pts); ax.plot(xs, ys, color=c, lw=lw, solid_capstyle='round')
def bat(ax, x, y, lbl, vert=True, c='black'):
    if vert:
        ax.plot([x - .25, x + .25], [y + .08, y + .08], color=c, lw=1.6); ax.plot([x - .14, x + .14], [y - .08, y - .08], color=c, lw=1.6)
        ax.text(x + .35, y, lbl, va='center', fontsize=10, color=c); ax.text(x - .4, y + .15, '+', fontsize=9, ha='center', color=c)
    else:
        ax.plot([x - .08, x - .08], [y - .25, y + .25], color=c, lw=1.6); ax.plot([x + .08, x + .08], [y - .14, y + .14], color=c, lw=1.6)
        ax.text(x, y + .4, lbl, ha='center', fontsize=10, color=c); ax.text(x - .3, y - .35, '+', fontsize=9, ha='center', color=c)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0))
for k, ax in enumerate(axs):
    box(ax, 1, 2.6, 5, 2.9, GRY, .5)            # metal
    box(ax, 1, 2.2, 5, 2.6, GRY, .15)           # yalıtkan
    box(ax, 1, .8, 5, 2.2, COB, .12)            # p tipi
    ax.text(3, 2.75, T('iletken levha', 'conductive plate'), ha='center', va='center', fontsize=8.5)
    ax.text(3, 2.4, T('yalıtkan', 'insulator'), ha='center', va='center', fontsize=8.5, color=GRY)
    ax.text(3, 1.2, T('p tipi yarıiletken', 'p-type semiconductor'), ha='center', va='center', fontsize=8.5, color=COB)
    for x in np.linspace(1.4, 4.6, 8):
        ax.text(x, 3.05, '+', ha='center', va='center', fontsize=9, color=ACC)
        ax.plot(x, 2.08, 'o', ms=5, mfc='none', mec=COB); ax.text(x, 2.075, '−', ha='center', va='center', fontsize=6, color=COB)
    wire(ax, [(3, 2.9), (3, 3.6), (5.7, 3.6), (5.7, 3.05)]); bat(ax, 5.7, 2.75, '$V_1$')
    wire(ax, [(5.7, 2.45), (5.7, .5), (3, .5), (3, .8)])
    if k == 1:
        wire(ax, [(1, 1.9), (.3, 1.9), (.3, .1), (2.75, .1)], c=ACC); wire(ax, [(3.25, .1), (5.4, .1)], c=ACC) if False else None
        bat(ax, 3.0, .1, '$V_2$', vert=False, c=ACC) if False else None
        wire(ax, [(5, 1.75), (6.4, 1.75), (6.4, -.2), (3.25, -.2)], c=ACC); wire(ax, [(2.75, -.2), (.3, -.2), (.3, .1)], c=ACC)
        bat(ax, 3.0, -.2, '$V_2$', vert=False, c=ACC)
        ax.annotate('', xy=(1.4, 1.95), xytext=(4.6, 1.95), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.6))
        ax.text(3, 1.65, T('akım', 'current'), ha='center', fontsize=9, color=ACC)
        ax.text(.85, 1.9, 'A', ha='right', va='bottom', fontsize=9); ax.text(5.15, 1.75, 'B', ha='left', va='bottom', fontsize=9)
    ax.set_xlim(-.1, 6.9); ax.set_ylim(-.6, 3.8); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(T(['(a) yalnızca $V_1$: yüzeyde elektronlar (kanal)', '(b) $V_2$ de uygulanınca kanaldan akım'][k], ['(a) $V_1$ only: electrons at the surface (channel)', '(b) adding $V_2$: current through the channel'][k]), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-29-kapasitor{SUF}.svg"))

# 4) MOS yapısı (iki boyutlu kesit)
def mos(ax, ch=None, title=''):
    box(ax, 0, 0, 10, 3, GRY, .08)
    box(ax, 1.4, 2.3, 3.4, 3, COB, .3); box(ax, 6.6, 2.3, 8.6, 3, COB, .3)
    box(ax, 9.1, 2.5, 9.8, 3, ACC, .25)
    box(ax, 3.2, 3, 6.8, 3.18, GRY, .45)
    box(ax, 3.2, 3.18, 6.8, 3.9, ACC, .3)
    ax.text(2.4, 2.62, 'n$^+$', ha='center', va='center', fontsize=10); ax.text(7.6, 2.62, 'n$^+$', ha='center', va='center', fontsize=10)
    ax.text(9.45, 2.73, 'p$^+$', ha='center', va='center', fontsize=8)
    ax.text(5, .5, T('p alttaş', 'p-substrate'), ha='center', fontsize=10, color=GRY)
    for x, t in ((2.4, 'S'), (5.0, 'G'), (7.6, 'D'), (9.45, 'B')):
        y0 = 3.9 if t == 'G' else 3.0
        wire(ax, [(x, y0), (x, 4.6)]); ax.plot(x, 4.6, 'o', ms=5, mfc='white', mec='black'); ax.text(x, 4.85, t, ha='center', fontsize=11)
    if ch == 'ion':
        for x in np.linspace(3.5, 6.5, 9):
            for y in (2.75, 2.45):
                ax.text(x, y, '⊖', ha='center', va='center', fontsize=8, color=ACC)
        ax.add_patch(Rectangle((3.4, 2.25), 3.2, .7, fc='none', ec=ACC, ls='--', lw=1))
    if ch == 'chan':
        for x in np.linspace(3.5, 6.5, 9):
            ax.text(x, 2.5, '⊖', ha='center', va='center', fontsize=8, color=ACC)
            ax.plot(x, 2.88, 'o', ms=4.5, color=COB)
        ax.add_patch(Rectangle((3.4, 2.25), 3.2, .5, fc='none', ec=ACC, ls='--', lw=1))
    ax.set_xlim(-.2, 10.2); ax.set_ylim(-.1, 5.2); ax.set_aspect('equal'); ax.axis('off')
    if title: ax.set_title(title, fontsize=9.5)
fig, ax = plt.subplots(figsize=(6.0, 3.4)); mos(ax)
ax.annotate(T('kapı (poli-Si)', 'gate (poly-Si)'), xy=(6.6, 3.6), xytext=(7.4, 4.1), fontsize=9, color=ACC, arrowprops=dict(arrowstyle='-', color=ACC, lw=.8))
ax.annotate(T('oksit ($t_{ox}$)', 'oxide ($t_{ox}$)'), xy=(6.6, 3.09), xytext=(7.9, 3.4), fontsize=9, color=GRY, arrowprops=dict(arrowstyle='-', color=GRY, lw=.8))
ax.text(2.4, 2.0, T('kaynak', 'source'), ha='center', fontsize=8.5, color=COB); ax.text(7.6, 2.0, T('savak', 'drain'), ha='center', fontsize=8.5, color=COB)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-29-yapi{SUF}.svg"))

# 5) Sembol
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = d.add(elm.AnalogNFet().theta(0).at((0, 0)).anchor('gate').reverse())
d.add(elm.Line().at(M.gate).left(.7)); d.add(elm.Dot(open=True)); L(d, (M.gate[0] - 1.0, M.gate[1]), 'G', halign='right')
d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + .3, M.drain[1] + .45), 'D', halign='left')
d.add(elm.Line().at(M.source).down(.4)); d.add(elm.Dot(open=True)); L(d, (M.source[0] + .3, M.source[1] - .45), 'S', halign='left')
d.add(elm.Line().at((M.gate[0] + .55, (M.source[1] + M.drain[1]) / 2)).right(.9).linestyle('--').color(GRY)); L(d, (M.gate[0] + 1.6, (M.source[1] + M.drain[1]) / 2), T('B (alttaş, çoğu zaman çizilmez)', 'B (substrate, usually not drawn)'), halign='left', color=GRY, fontsize=10)
save_sd(d, str(OUT / f"e1-29-sembol{SUF}.svg"))

# 6) Eşik altı ve üstü
fig, axs = plt.subplots(2, 1, figsize=(5.6, 5.8))
mos(axs[0], 'ion', T('(a) $0 < V_G < V_{TH}$: delikler itilir, iyonlar açığa çıkar (tükenim)', '(a) $0 < V_G < V_{TH}$: holes repelled, ions exposed (depletion)'))
mos(axs[1], 'chan', T('(b) $V_G > V_{TH}$: yüzeyde serbest elektronlar (kanal)', '(b) $V_G > V_{TH}$: free electrons at the surface (channel)'))
for ax in axs:
    ax.text(5.0, 4.85, 'G: $V_G$', ha='center', fontsize=10, color='white', bbox=dict(fc='white', ec='none', alpha=0)) if False else None
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-29-esik{SUF}.svg"))

# 7) Test devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, x0 in enumerate((0, 7.6)):
    M = d.add(elm.AnalogNFet().theta(0).at((x0 + 1.2, 1.6)).anchor('gate').reverse())
    d.add(elm.Line().at(M.source).toy(0)); d.add(elm.Ground())
    d.add(elm.Line().at(M.gate).left(1.2))
    if i == 0: d.add(elm.SourceV().down().reverse().toy(0).label('$V_G$ ↕', loc='top', color=ACC).color(ACC))
    else: d.add(elm.Battery().down().reverse().toy(0).label(DEC('$V_G$ = 1 V'), loc='top'))
    d.add(elm.Ground())
    d.add(elm.Line().at(M.drain).up(.5)); yd = M.drain[1] + .5
    ld = d.add(elm.Line().right(1.6))
    if i == 0: d.add(elm.Battery().down().reverse().toy(0).label(DEC('$V_D$ = 0.3 V'), loc='bottom'))
    else: d.add(elm.SourceV().down().reverse().toy(0).label('$V_D$ ↕', loc='bottom', color=ACC).color(ACC))
    d.add(elm.Ground())
    d.add(elm.CurrentLabel(top=True, reverse=True, ofst=.25, length=.6).at(ld).label('$I_D$'))
    L(d, (x0 + 1.9, -1.3), T(['(a) $V_D$ sabit, $V_G$ değişiyor', '(b) $V_G$ sabit, $V_D$ değişiyor'][i], ['(a) $V_D$ fixed, $V_G$ varied', '(b) $V_G$ fixed, $V_D$ varied'][i]), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-29-test{SUF}.svg"))

# 8) Nitel karakteristikler
fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.7))
v = np.linspace(0, 1, 200); vth = .4
axs[0].plot(v[v <= vth], 0 * v[v <= vth], color=COB, lw=2); vv = v[v > vth]; axs[0].plot(vv, (vv - vth) ** 1.6 * 2.5, color=COB, lw=2, ls=':')
axs[0].axvline(vth, color=GRY, ls='--', lw=1); axs[0].text(vth + .02, .9, '$V_{TH}$', fontsize=10, color=GRY)
axs[0].set_xlabel('$V_{GS}$'); axs[0].set_ylabel('$I_D$'); axs[0].set_title(T('(a) $V_D$ sabit', '(a) $V_D$ fixed'), fontsize=10)
axs[1].plot(v, .9 * (1 - np.exp(-2.2 * v)) * 1.1, color=ACC, lw=2, ls=':'); axs[1].plot(v[:40], .9 * (1 - np.exp(-2.2 * v[:40])) * 1.1, color=ACC, lw=2)
axs[1].set_xlabel('$V_{DS}$'); axs[1].set_ylabel('$I_D$'); axs[1].set_title(T('(b) $V_G > V_{TH}$ sabit', '(b) fixed $V_G > V_{TH}$'), fontsize=10)
for ax in axs: ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-.05, 1.05); clean(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-29-karakteristik{SUF}.svg"))
