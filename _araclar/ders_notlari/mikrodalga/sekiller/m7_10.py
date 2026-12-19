"""M7-10 şekilleri: dar, geniş ve radyal saplamanın üstten görünüşü ve yarı-TEM kademeli hat modeliyle iletim yanıtı."""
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
c=2.998e8; er=3.0; h=0.508e-3
def ms(w):
    u=w/h
    ee=(er+1)/2+(er-1)/2*((1+12/u)**-0.5+(0.04*(1-u)**2 if u<1 else 0))
    Z=60/np.sqrt(ee)*np.log(8/u+u/4) if u<=1 else 120*np.pi/(np.sqrt(ee)*(u+1.393+0.667*np.log(u+1.444)))
    return Z,ee
def wfor(Z0):
    lo,hi=0.01e-3,30e-3
    for _ in range(80):
        m=np.sqrt(lo*hi)
        if ms(m)[0]>Z0: lo=m
        else: hi=m
    return m
w50=wfor(50)
def Yin_stub(f, widths, dx):
    # open end at far end; walk from end to junction
    Y=0j
    for w in widths[::-1]:
        Z,ee=ms(w); b=2*np.pi*f*np.sqrt(ee)/c*dx
        Zl=1/Y if Y!=0 else np.inf
        if np.isinf(Zl): Zin=-1j*Z/np.tan(b)
        else: Zin=Z*(Zl+1j*Z*np.tan(b))/(Z+1j*Zl*np.tan(b))
        Y=1/Zin
    return Y
def S21(f,widths,dx,Z0=50): Y=Yin_stub(f,widths,dx); return 2/(2+Z0*Y)
def design(kind, L, w0=0.3e-3, W=6e-3, ang=70, N=200):
    x=np.linspace(0,L,N+1); xm=(x[:-1]+x[1:])/2; dx=L/N
    if kind=='dar': w=np.full(N,w0)
    elif kind=='genis': w=np.full(N,W)
    else: w=w0+2*xm*np.tan(np.deg2rad(ang/2))
    return w,dx
def tune(kind,f0=2.5e9,**kw):
    lo,hi=5e-3,40e-3
    # find L with |S21| minimum at f0: Im(Yin)=inf -> Zin=0 ; use bisection on Im(Zin) sign
    def g(L):
        w,dx=design(kind,L,**kw); return np.imag(1/Yin_stub(f0,w,dx))
    Ls=np.linspace(lo,hi,400); v=[g(L) for L in Ls]
    for i in range(len(Ls)-1):
        if v[i]>0 and v[i+1]<0 or v[i]<0 and v[i+1]>0:
            a,b=Ls[i],Ls[i+1]
            if abs(v[i])>1e3 or abs(v[i+1])>1e3: continue
            for _ in range(60):
                m=(a+b)/2
                if np.sign(g(m))==np.sign(g(a)): a=m
                else: b=m
            return m
from matplotlib.patches import Polygon, Rectangle, Wedge

# ---- 1) Üstten görünüş
fig, axs = plt.subplots(1, 3, figsize=(9.0, 3.0))
lines = [(T('dar λ/4 saplama', 'narrow λ/4 stub'), 'dar', {}), (T('geniş λ/4 saplama', 'wide λ/4 stub'), 'genis', {}), (T('radyal saplama (70°)', 'radial stub (70°)'), 'radyal', {})]
for ax, (ttl, kind, kw) in zip(axs, lines):
    L = tune(kind, **kw); w, dx = design(kind, L, **kw)
    ax.add_patch(Rectangle((-20, -w50 * 1e3 / 2), 40, w50 * 1e3, color=COB))
    if kind == 'radyal':
        r0 = 0.3 / 2 / np.tan(np.deg2rad(35))
        ax.add_patch(Wedge((0, w50 * 1e3 / 2 - r0), L * 1e3 + r0, 55, 125, color=COB))
    else:
        ax.add_patch(Rectangle((-w[0] * 1e3 / 2, 0), w[0] * 1e3, L * 1e3 + w50 * 1e3 / 2, color=COB))
    ax.text(0, -4.5, ttl, ha='center', fontsize=10)
    ax.text(12, w50 * 1e3 / 2 + 2.0, f'L = {dec(round(L * 1e3, 1))} mm', fontsize=8, color=GR)
    ax.set_xlim(-20, 20); ax.set_ylim(-6, 22); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-10-saplama{SUF}.svg"))

# ---- 2) İletim yanıtı
f = np.linspace(0.3e9, 9e9, 1741)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for (ttl, kind, kw), col, ls in zip(lines, ('#111111', ACC, COB), (':', '--', '-')):
    L = tune(kind, **kw); w, dx = design(kind, L, **kw)
    s = np.array([S21(x, w, dx) for x in f])
    ax.plot(f / 1e9, 20 * np.log10(np.abs(s)), color=col, ls=ls, lw=1.7, label=ttl)
ax.axhline(-20, color=GR, lw=0.7); ax.axhline(-10, color=GR, lw=0.7, ls=':')
ax.set_ylim(-45, 1); ax.set_xlim(0.3, 9)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel(r'$S_{21}$ (dB)')
ax.xaxis.set_major_formatter(FMT); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='lower right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-10-yanit{SUF}.svg"))
