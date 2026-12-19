"""M7-08 şekilleri: halka (rat-race) hibrit, 1-3 çift/tek kip yarım devreleri ve frekans yanıtı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# ---- 1) Halka hibrit
fig, ax = plt.subplots(figsize=(5.2, 4.6))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=COB, lw=5, solid_capstyle='butt')
ports = {'1': 90, '2': 150, '3': 30, '4': -30}
for k, a in ports.items():
    r = np.deg2rad(a); c, s = np.cos(r), np.sin(r)
    ax.plot([c, 1.45 * c], [s, 1.45 * s], color='#111111', lw=2.2)
    ax.plot(1.45 * c, 1.45 * s, 'o', ms=7, mfc='white', mec='#111111', mew=2)
    ax.text(1.65 * c, 1.65 * s, k, ha='center', va='center', fontsize=13)
for a, lbl in ((120, r'$\lambda/4$'), (60, r'$\lambda/4$'), (0, r'$\lambda/4$'), (272, r'$3\lambda/4$')):
    r = np.deg2rad(a); ax.text(0.78 * np.cos(r), 0.78 * np.sin(r), lbl, ha='center', va='center', fontsize=11)
ax.text(-0.38, 0.1, r'$\sqrt{2}\,Z_0$', ha='center', va='center', fontsize=12, color=COB)
ax.text(-0.38, -0.2, T('halka', 'ring'), ha='center', va='center', fontsize=10, color=COB)
r1, r2 = np.deg2rad(60), np.deg2rad(240)
ax.plot([1.3 * np.cos(r1), 1.3 * np.cos(r2)], [1.3 * np.sin(r1), 1.3 * np.sin(r2)], ls=':', color=GR, lw=1.5)
ax.text(1.42 * np.cos(r2), 1.42 * np.sin(r2), T('simetri', 'symmetry'), color=GR, ha='center', fontsize=9)
ax.text(0.42, 1.62, T('Σ (toplam)', 'Σ (sum)'), fontsize=9, ha='left', color=GR)
ax.text(1.62, -1.0, T('Δ (fark)', 'Δ (difference)'), fontsize=9, ha='left', color=GR)
ax.set_xlim(-2.0, 2.4); ax.set_ylim(-1.9, 1.95); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-08-halka{SUF}.svg"))

# ---- 2) 1-3 çift ve tek kip yarım devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
def yarim(x0, tek):
    global d
    d += elm.Dot(open=True).at((x0, 0)).label('1', 'left')
    d += elm.Line().right(1.0)
    d += (a := elm.Dot())
    d += elm.Coax(length=3).right().label(r'$\sqrt{2},\ \lambda/4$')
    d += (b := elm.Dot())
    d += elm.Line().right(1.0); d += elm.Dot(open=True).label('2', 'right')
    for n, L in ((a, r'$\sqrt{2},\ \lambda/8$'), (b, r'$\sqrt{2},\ 3\lambda/8$')):
        d += elm.Coax(length=2).at(n.center).down()
        d += elm.Label().at((n.center[0] + (-1.1 if n is a else 1.35), -1.0)).label(L)
        if tek:
            d += elm.Ground()
        else:
            d += elm.Dot(open=True)
    d += elm.Label().at((x0 + 2.5, -3.2)).label(T('tek kip (kısa devre)', 'odd mode (short)') if tek else T('çift kip (açık devre)', 'even mode (open)'))
yarim(0, False)
yarim(9.5, True)
save_sd(d, str(OUT / f"m7-08-kip{SUF}.svg"))

# ---- 3) Frekans yanıtı
def line(Y, i, j, Z, th):
    a = -1j / Z / np.tan(th); b = 1j / Z / np.sin(th)
    Y[i, i] += a; Y[j, j] += a; Y[i, j] += b; Y[j, i] += b
def S_rr(fr):
    q = np.pi / 2 * fr; Z = np.sqrt(2); Y = np.zeros((4, 4), complex)
    line(Y, 0, 1, Z, q); line(Y, 0, 2, Z, q); line(Y, 2, 3, Z, q); line(Y, 1, 3, Z, 3 * q)
    I = np.eye(4); return (I - Y) @ np.linalg.inv(I + Y)
f = np.linspace(0.6, 1.4, 1601)
ss = np.array([S_rr(x) for x in f])
db = lambda x: 20 * np.log10(np.abs(x) + 1e-12)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.4, 5.2), sharex=True, gridspec_kw=dict(height_ratios=[2.2, 1]))
ax.plot(f, db(ss[:, 0, 0]), color=COB, lw=1.8, label='$S_{11}$')
ax.plot(f, db(ss[:, 3, 3]), color=COB, lw=1.4, ls='-.', label='$S_{44}$')
ax.plot(f, db(ss[:, 3, 0]), color=GR, lw=1.6, ls='--', label='$S_{41}$')
ax.plot(f, db(ss[:, 1, 0]), color=ACC, lw=1.8, label='$S_{21}$')
ax.plot(f, db(ss[:, 2, 0]), color='#111111', lw=1.4, ls=':', label='$S_{31}$')
ax.axhline(-20, color=GR, lw=0.7)
ax.axvspan(0.8608, 1.1391, color=COB, alpha=0.08)
ax.set_ylim(-45, 1); ax.set_ylabel('dB'); ax.grid(alpha=0.3)
ax.legend(fontsize=8, loc='lower left', ncol=3)
ax.text(1.27, -33, T('$|S_{11}|<-20$ dB\n%27,8 bant', '$|S_{11}|<-20$ dB\n27.8 % band'), ha='center', fontsize=9, color=COB)
phS = np.angle(ss[:, 1, 0] / ss[:, 2, 0], deg=True)
phD = np.angle(ss[:, 1, 3] / ss[:, 2, 3], deg=True)
phD = np.where(phD < 0, phD + 360, phD) - 180
bx.plot(f, phS, color=COB, lw=1.6, label=T('Σ girişi: $\\angle S_{21}-\\angle S_{31}$', 'Σ input: $\\angle S_{21}-\\angle S_{31}$'))
bx.plot(f, phD, color=ACC, lw=1.6, ls='--', label=T('Δ girişi: $\\angle S_{24}-\\angle S_{34}-180°$', 'Δ input: $\\angle S_{24}-\\angle S_{34}-180°$'))
bx.axhline(0, color=GR, lw=0.7)
bx.set_ylabel(T('faz hatası (°)', 'phase error (°)')); bx.set_xlabel('$f/f_0$'); bx.grid(alpha=0.3)
bx.legend(fontsize=7, loc='upper right')
bx.xaxis.set_major_formatter(FMT)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-08-yanit{SUF}.svg"))
