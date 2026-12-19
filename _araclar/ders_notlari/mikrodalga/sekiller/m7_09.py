"""M7-09 şekilleri: Luneburg merceğinde ışın izleme (kendi geometrik optik hesabımız) ve odak konumu çalışması."""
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

def trace(h, ang=0.0, emax=2.0, emin=1.0, ds=0.002):
    """R=1 küre; içeride eps = emax - (emax-emin) r^2 -> harmonik ışın denklemi (Hamilton biçimi)."""
    b = emax - emin; w = np.sqrt(b) if b > 0 else 0.0
    c, s = np.cos(ang), np.sin(ang); d = np.array([c, s]); nvec = np.array([-s, c])
    r = -np.sqrt(1 - h * h) * d + h * nvec
    start = r - 0.8 * d
    nr = r.copy(); pt = d - np.dot(d, nr) * nr
    p = pt - np.sqrt(emax - b - np.dot(pt, pt)) * nr
    P = [start, r.copy()]
    for k in range(20000):
        if w > 0:
            r, p = r * np.cos(w * ds) + p / w * np.sin(w * ds), -r * w * np.sin(w * ds) + p * np.cos(w * ds)
        else:
            r = r + p * ds
        P.append(r.copy())
        if k > 5 and np.dot(r, r) > 1: break
    nr = r / np.linalg.norm(r); pt = p - np.dot(p, nr) * nr
    pn = 1 - np.dot(pt, pt)
    if pn > 0:
        po = pt + np.sqrt(pn) * nr; P.append(r + (0.9 if ds > 0.001 else 2.5) * po)
    return np.array(P)

def disk(ax, emax=2.0, emin=1.0):
    x = np.linspace(-1, 1, 301); X, Y = np.meshgrid(x, x); R2 = X**2 + Y**2
    E = np.where(R2 <= 1, emax - (emax - emin) * R2, np.nan)
    ax.imshow(E, extent=(-1, 1, -1, 1), origin='lower', cmap='Blues', vmin=0.6, vmax=4.2, alpha=0.55)
    t = np.linspace(0, 2 * np.pi, 300); ax.plot(np.cos(t), np.sin(t), color=COB, lw=1.2)
    ax.set_xlim(-1.8, 2.0); ax.set_ylim(-1.35, 1.35); ax.set_aspect('equal'); ax.axis('off')

# ---- 1) İdeal Luneburg merceği: iki yönden gelen paralel ışınlar
fig, ax = plt.subplots(figsize=(5.0, 3.8))
disk(ax)
for h in np.linspace(-0.85, 0.85, 9):
    P = trace(h, 0.0); ax.plot(P[:, 0], P[:, 1], color=ACC, lw=1)
for h in np.linspace(-0.85, 0.85, 9):
    P = trace(h, np.deg2rad(-40)); ax.plot(P[:, 0], P[:, 1], color='#111111', lw=0.9, ls='--')
ax.text(0, -1.25, r'$\varepsilon_r(r) = 2 - (r/R)^2$', ha='center', fontsize=10)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-09-isin{SUF}.svg"))

# ---- 2) Uç değer çalışmaları: ışın çizimleri
cases = [(3.0, 1.0), (1.5, 1.0), (2.0, 1.3)]
fig, axs = plt.subplots(1, 3, figsize=(9.0, 2.9))
for ax, (em, en) in zip(axs, cases):
    disk(ax, em, en)
    for h in np.linspace(-0.9, 0.9, 11):
        P = trace(h, 0.0, em, en); ax.plot(P[:, 0], P[:, 1], color=ACC, lw=0.9)
    ax.set_title(r'$\varepsilon_{max}=%s,\ \varepsilon_{min}=%s$' % (dec(em).replace(',', '{,}'), dec(en).replace(',', '{,}')), fontsize=10)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-09-uc{SUF}.svg"))

# ---- 3) Odak konumu
def cross(h, em, en):
    P = trace(h, 0.0, em, en, ds=0.0005)
    y = P[:, 1]; i = np.where(np.sign(y[1:]) != np.sign(y[:-1]))[0]
    if len(i):
        i = i[0]; x0, y0, x1, y1 = P[i, 0], P[i, 1], P[i + 1, 0], P[i + 1, 1]
        return x0 - y0 * (x1 - x0) / (y1 - y0)
    return np.nan
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.2))
em = np.linspace(1.3, 4.0, 55)
for h, ls, lb in ((0.05, '-', T('eksene yakın ışın (h = 0,05R)', 'paraxial ray (h = 0.05R)')), (0.9, '--', T('kenar ışını (h = 0,9R)', 'edge ray (h = 0.9R)'))):
    a1.plot(em, [cross(h, e, 1.0) for e in em], ls=ls, color=COB if h < 0.5 else ACC, lw=1.6, label=lb)
a1.axhline(1, color=GR, lw=0.7); a1.axvline(2, color=GR, lw=0.7, ls=':')
a1.set_xlabel(r'$\varepsilon_{max}$ ($\varepsilon_{min}=1$)'); a1.set_ylabel(T('odak konumu $x_f/R$', 'focus position $x_f/R$'))
a1.set_ylim(0.4, 2.0); a1.grid(alpha=0.3); a1.legend(fontsize=7)
en = np.linspace(1.0, 1.7, 36)
for h, ls in ((0.05, '-'), (0.9, '--')):
    a2.plot(en, [cross(h, 2.0, e) for e in en], ls=ls, color=COB if h < 0.5 else ACC, lw=1.6)
a2.axhline(1, color=GR, lw=0.7)
a2.set_xlabel(r'$\varepsilon_{min}$ ($\varepsilon_{max}=2$)'); a2.set_ylim(0.9, 1.5); a2.grid(alpha=0.3)
for a in (a1, a2):
    a.xaxis.set_major_formatter(FMT); a.yaxis.set_major_formatter(FMT)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-09-odak{SUF}.svg"))
