"""PG-03 şekilleri: sınıfların geri çekilme verimi, Doherty blok şeması, faz (offset) hattı."""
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
N = 20000; C = np.cos(np.arange(N)*2*np.pi/N)
def F(q, p): i = np.maximum(q + p*C, 0); return i.mean(), 2*np.mean(i*C)
def eff(deg, bo):
    """Sabit kutuplama, tam sürüşte seçilmiş yük; bo dB geride drain verimi (%)."""
    k = -np.cos(np.radians(deg/2)); p0 = 1/(1 + k); q = k*p0; f0 = F(q, p0)[1]; lo, hi = 0, p0
    for _ in range(45):
        m = (lo + hi)/2; lo, hi = (m, hi) if F(q, m)[1] < f0*10**(-bo/20) else (lo, m)
    a, b = F(q, m); return 50*b*b/f0/a
def doh(v): return 100*np.where(v <= .5, np.pi/2*v, np.pi/2*v**2/np.maximum(3*v - 1, .1))
def box(a, x, y, w, h, t, c='#111111'):
    a.add_patch(plt.Rectangle((x, y), w, h, fill=False, ec=c, lw=2)); a.text(x + w/2, y + h/2, t, ha='center', va='center', fontsize=10, color=c)
def ln(a, *p, c='#111111'): a.plot([q[0] for q in p], [q[1] for q in p], color=c, lw=1.6)
if __name__ == '__main__':
    b = np.linspace(0, 14, 57); fig, a = plt.subplots(figsize=(7.6, 4.2))
    for d, c, l, n in ((360, GR, '-', T('A', 'A')), (225, COB, ':', T('AB (225°)', 'AB (225°)')), (180, COB, '-', 'B')): a.plot(-b, [eff(d, x) for x in b], color=c, ls=l, lw=2.3, label=n)
    a.plot(-b, doh(10**(-b/20)), color=ACC, lw=2.6, label=T('ideal Doherty', 'ideal Doherty')); a.axvline(-6, color=GR, lw=.8, ls='--')
    a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak (dB)')); a.set_ylabel(T('drain verimi (%)', 'drain efficiency (%)')); a.set_ylim(0, 85); a.set_xlim(-14, 0); a.legend(frameon=False, loc='upper left', fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-03-verim{SUF}.svg'))
    # blok şema
    fig, a = plt.subplots(figsize=(9.8, 3.9)); a.axis('off'); a.set_xlim(0, 118); a.set_ylim(0, 44)
    box(a, 10, 12, 13, 22, T('90°\nkuplör', '90°\ncoupler')); ln(a, (3, 30), (10, 30)); a.text(0, 32, T('giriş', 'input'), fontsize=10)
    box(a, 30, 27, 15, 7, T('uyum', 'match')); box(a, 51, 26, 13, 9, T('ana\n(AB)', 'main\n(AB)'), ACC); box(a, 70, 27, 15, 7, T('uyum', 'match')); box(a, 90, 27, 11, 7, 'λ/4', COB)
    box(a, 30, 12, 15, 7, T('uyum', 'match')); box(a, 51, 11, 13, 9, T('yardımcı\n(C)', 'auxiliary\n(C)'), ACC); box(a, 70, 12, 15, 7, T('uyum', 'match')); box(a, 90, 12, 11, 7, T('faz hattı', 'offset'), COB)
    for y in (30.5, 15.5):
        for x, z in ((23, 30), (45, 51), (64, 70), (85, 90), (101, 107)): ln(a, (x, y), (z, y))
    ln(a, (107, 30.5), (107, 15.5)); ln(a, (107, 23), (112, 23)); a.plot(107, 23, 'o', color='#111111', ms=5); a.text(110, 25, T('yük', 'load'), fontsize=10)
    a.annotate('', (101.5, 7), (106.5, 7), arrowprops=dict(arrowstyle='->', color=COB, lw=1.8)); a.text(100.5, 7, T('kapalıyken buradan açık devre görünmeli', 'must look open from here when it is off'), ha='right', va='center', fontsize=10, color=COB)
    a.text(57.5, 38, T('6 dB geride tek başına çalışır', 'works alone below 6 dB back-off'), ha='center', fontsize=10, color=ACC); save_mpl(fig, str(OUT / f'pg-03-blok{SUF}.svg'))
    # faz hattı
    t = np.linspace(0, 180, 721); G = .93*np.exp(1j*np.radians(86 - 2*t)); Z = 50*(1 + G)/(1 - G); GL = 1/25; Y = 1/Z; gam = abs((25 - 1/(GL + Y))/(25 + 1/(GL + Y)))**2; pl = 10*np.log10((1 - gam)*GL/(GL + Y.real))
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); ax[0].plot(t, abs(Z), color=COB, lw=2.3); ax[0].set_ylabel(T('birleşme noktasından görülen $|Z|$ (Ω)', '$|Z|$ seen from the junction (Ω)')); ax[1].plot(t, -pl, color=ACC, lw=2.3); ax[1].set_ylabel(T('ana PA gücündeki kayıp (dB)', 'loss of main PA power (dB)'))
    for x in ax: x.axvline(43, color=GR, ls='--', lw=1); x.set_xlabel(T('faz hattı uzunluğu (derece)', 'offset line length (degrees)')); x.set_xticks([0, 43, 90, 135, 180])
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-03-fazhatti{SUF}.svg'))
    if LANG == 'tr':
        for q in (0, 43, 90): i = np.argmin(abs(t - q)); print(q, abs(Z[i]), -pl[i])
        print('en kotu', t[np.argmin(pl)], -pl.min()); print('eff6', [round(eff(d, 6), 1) for d in (360, 225, 180)], 'yardimci akim', F(-.5, 1.0)[1], F(0, 1)[1])
        from pg_02 import fet, se; 
        def K(f, Zs):
            Z = fet(f); A = se(Zs) @ (np.array([[Z[0, 0], np.linalg.det(Z)], [1, Z[1, 1]]])/Z[1, 0]); z11, z12, z21, z22 = A[0, 0]/A[1, 0], np.linalg.det(A)/A[1, 0], 1/A[1, 0], A[1, 1]/A[1, 0]; return (2*z11.real*z22.real - (z12*z21).real)/abs(z12*z21)
        w0 = 2*np.pi*2e9; Cc = 10e-12; Lc = 1/w0**2/Cc
        for f in (.3, .5, 1, 2, 4, 12): w = 2*np.pi*f*1e9; X = 1j*(w*Lc - 1/(w*Cc)); print(f, 'K yalin', K(f*1e9, 0).round(2), 'R=20', K(f*1e9, 20).round(2), 'R||LC', K(f*1e9, 20*X/(20 + X)).round(2))
