"""PG-02 şekilleri: GaN ve GaAs yük doğrusu, seri dirençle kararlılık, bir ve iki basamaklı giriş uyumu, ömür."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pa/img"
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
def sh(Y): return np.array([[1, 0], [Y, 1]], complex)
def se(Z): return np.array([[1, Z], [0, 1]], complex)
def fet(f, gm=1.6, Cgs=9e-12, Cgd=.45e-12, Cds=3e-12, Ri=.25, gd=.02, Lg=.12e-9, Ls=.008e-9, Rg=.3, tau=3e-12, Ld=.1e-9):
    """Yaklaşık 30 W'lık transistörün küçük sinyal modeli (bütün değerler VARSAYIM); Z matrisi."""
    s = 2j*np.pi*f; d = 1 + s*Cgs*Ri; G = gm*np.exp(-s*tau)/d
    Z = np.linalg.inv(np.array([[s*Cgs/d + s*Cgd, -s*Cgd], [G - s*Cgd, gd + s*(Cds + Cgd)]])) + s*Ls
    Z[0, 0] += Rg + s*Lg; Z[1, 1] += .1 + s*Ld; return Z
def kfac(f, Rs=0, Rp=None, f0=12.5e9):
    Z = fet(f); A = np.array([[Z[0, 0], np.linalg.det(Z)], [1, Z[1, 1]]])/Z[1, 0]; A = se(Rs) @ A
    if Rp: A = sh(1/(Rp - 50j/np.tan(np.pi/2*f/f0))) @ A
    a, b, c, d = A[0, 0], A[0, 1]/50, A[1, 0]*50, A[1, 1]; D = a + b + c + d
    S = np.array([[a + b - c - d, 2*np.linalg.det(A)], [2, -a + b - c + d]])/D; dt = np.linalg.det(S)
    return (1 - abs(S[0, 0])**2 - abs(S[1, 1])**2 + abs(dt)**2)/(2*abs(S[0, 1]*S[1, 0]))
def lc(f, R1, R2, f0, zl):
    """R1'i R2'ye taşıyan seri hat (Z0=R2) + paralel kapasite."""
    q = np.sqrt(R1/R2); t = np.tan(np.arctan(q)*f/f0); z = R2*(zl + 1j*R2*t)/(R2 + 1j*zl*t); return 1/(1/z + 1j*(1 - R1/R2)/q/R2*f/f0)
if __name__ == '__main__':
    # 1) 30 W için yük doğruları
    fig, a = plt.subplots(figsize=(7.4, 4)); P = 30
    for n, V, Vk, c in (('GaN', 28, 5, ACC), ('GaAs', 9, 1, COB)):
        sw = 2*(V - Vk); I = 8*P/sw; R = sw/I; a.plot([Vk, Vk + sw], [I, 0], color=c, lw=2.6); a.plot(V, I/2, 'o', color=c)
        a.text(V + 1.2, I/2 + .5, f'{n}: {V} V, {dec(round(I, 1))} A, {dec(round(R, 1))} Ω', color=c, fontsize=12)
        if LANG == 'tr': print(n, I, R, 'Q50', np.sqrt(50/R - 1))
    a.set_xlim(0, 60); a.set_ylim(0, 17); a.set_xlabel(T('drain gerilimi (V)', 'drain voltage (V)')); a.set_ylabel(T('drain akımı (A)', 'drain current (A)')); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-02-yuk{SUF}.svg'))
    # 2) K çarpanı
    f = np.linspace(.3, 15, 500); fig, a = plt.subplots(figsize=(7.4, 4))
    for r, c, l in ((0, GR, '-'), (2, COB, '--'), (5, ACC, '-')): a.plot(f, [kfac(x*1e9, r) for x in f], color=c, lw=2.2, ls=l, label=T('dirençsiz', 'no resistor') if not r else T(f'seri {r} Ω', f'{r} Ω in series'))
    a.axhline(1, color='#111111', lw=1); a.text(11.3, 1.12, T('sınır: K = 1', 'limit: K = 1'), fontsize=10); a.set_ylim(0, 5); a.set_xlim(0, 15); a.xaxis.set_major_formatter(FMT); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('K'); a.legend(frameon=False, loc='upper left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-02-kararlilik{SUF}.svg'))
    # 3) Uyum devresi bandı
    f = np.linspace(.8, 3.4, 600); R = 6.3; m = np.sqrt(R*50); fig, a = plt.subplots(figsize=(7.4, 3.9)); db = lambda z: 20*np.log10(np.maximum(abs((z - 50)/(z + 50)), 1e-3))
    a.plot(f, db(lc(f, R, 50, 2, R)), color=COB, lw=2.2, ls='--', label=T('tek basamak: 6,3 → 50 Ω', 'one step: 6.3 → 50 Ω')); a.plot(f, db(lc(f, m, 50, 2, lc(f, R, m, 2, R))), color=ACC, lw=2.4, label=T('iki basamak: 6,3 → 17,8 → 50 Ω', 'two steps: 6.3 → 17.8 → 50 Ω'))
    a.axhline(-10, color='#111111', lw=1); a.set_ylim(-40, 0); a.xaxis.set_major_formatter(FMT); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('$|S_{11}|$ (dB)'); a.legend(frameon=False, loc='lower left', fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-02-uyum{SUF}.svg'))
