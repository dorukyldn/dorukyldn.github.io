"""PG-06 şekilleri: LMBA blok şeması, Smith abağında kontrol gücü çemberleri, geri çekilmede verim."""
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
def box(a, x, y, w, h, t, c='#111111'):
    a.add_patch(plt.Rectangle((x, y), w, h, fill=False, ec=c, lw=2)); a.text(x + w/2, y + h/2, t, ha='center', va='center', fontsize=10, color=c)
def ln(a, *p, c='#111111'): a.plot([q[0] for q in p], [q[1] for q in p], color=c, lw=1.6)
def coupler(Ic, phi, Ib=1.0, Z0=50.0):
    """İdeal 3 dB kuplör (1: çıkış, 2: transistör A, 3: transistör B, 4: kontrol) + akım kaynakları; transistörlerin gördüğü Z ve güçler."""
    S = -np.array([[0, 1j, 1, 0], [1j, 0, 0, 1], [1, 0, 0, 1j], [0, 1, 1j, 0]])/np.sqrt(2)
    # port akımı (kuplöre giren) I = (a-b)/sqrt(Z0); çıkış uyumlu: a1 = 0. Bilinmeyen a2,a3,a4
    M = (np.eye(4) - S)/np.sqrt(Z0); I = np.array([0, Ib, 1j*Ib, Ic*np.exp(1j*phi)], complex); a = np.zeros(4, complex); a[1:] = np.linalg.solve(M[1:, 1:], I[1:]); b = S @ a
    V = (a + b)*np.sqrt(Z0); return V[1]/I[1], V[2]/I[2], .5*np.real(V[1]*np.conj(I[1]) + V[2]*np.conj(I[2])), .5*np.real(V[3]*np.conj(I[3])), .5*abs(b[0])**2
if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(9.8, 4.3)); a.axis('off'); a.set_xlim(0, 118); a.set_ylim(0, 48)
    box(a, 14, 12, 13, 24, T('90°\nkuplör', '90°\ncoupler')); box(a, 80, 12, 13, 24, T('90°\nkuplör', '90°\ncoupler')); a.text(0, 33, T('giriş', 'input'), fontsize=10); ln(a, (3, 31), (14, 31)); ln(a, (14, 17), (8, 17), (8, 13)); box(a, 5, 6, 6, 7, '50 Ω', GR)
    for y, t in ((31, 'A'), (17, 'B')): box(a, 47, y - 5, 13, 10, T(f'transistör\n{t}', f'transistor\n{t}'), ACC); ln(a, (27, y), (47, y)); ln(a, (60, y), (80, y))
    ln(a, (93, 17), (106, 17)); a.text(107, 17, T('çıkış', 'output'), va='center', fontsize=10); ln(a, (93, 31), (99, 31), (99, 43), (80, 43), c=COB); box(a, 60, 39, 20, 8, T('kontrol PA (CSP)', 'control PA (CSP)'), COB); a.annotate('', (99, 35), (99, 39), arrowprops=dict(arrowstyle='->', color=COB, lw=1.8)); ln(a, (42, 43), (60, 43), c=COB); a.text(41, 43, T('genlik ve faz ayarı', 'amplitude and phase control'), ha='right', va='center', fontsize=10, color=COB)
    a.annotate('', (64, 24), (76, 24), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.8)); a.text(70, 25.2, r'$Z_A = Z_B$', ha='center', fontsize=10, color=ACC); a.text(59, 4, T('ayarlanan şey: iki transistörün gördüğü yük', 'what is tuned: the load seen by both transistors'), ha='center', fontsize=10); save_mpl(fig, str(OUT / f'pg-06-blok{SUF}.svg'))
    # Smith
    t = np.linspace(0, 2*np.pi, 400); fig, a = plt.subplots(figsize=(5.6, 5.6)); a.set_aspect('equal'); a.axis('off'); a.plot(np.cos(t), np.sin(t), color=GR, lw=1.3); a.plot([-1, 1], [0, 0], color=GR, lw=.6)
    for r in (.5, 1, 2): a.plot(r/(1 + r) + np.cos(t)/(1 + r), np.sin(t)/(1 + r), color=GR, lw=.5)
    for db, c in ((-15, COB), (-10, ACC), (-6, COB), (-3, COB)):
        k = 10**(db/10); g = np.sqrt(k/(1 + k)); a.plot(g*np.cos(t), g*np.sin(t), color=c, lw=2.2); a.text(g*np.cos(2.0), g*np.sin(2.0) + .015, f'{db} dB'.replace('-', '−'), color=c, fontsize=10, ha='right', va='bottom')
    save_mpl(fig, str(OUT / f'pg-06-smith{SUF}.svg'))
    # geri çekilme
    i = np.linspace(.04, 1, 400); z = np.minimum(.5/i, 2); v = i*z/.5; Pb = i**2*z; Pc = (z - 1)**2/(4*z)*Pb; eb = np.pi/4*v; P = Pb + Pc; bo = 10*np.log10(P/P[-1]); fig, a = plt.subplots(figsize=(7.6, 4)); b = np.linspace(0, 14, 100)
    a.plot(bo, 100*eb, color=ACC, lw=1.6, ls=':', label=T('LMBA, yalnız ana transistörler', 'LMBA, main transistors only'))
    a.plot(bo, 100*P/(Pb/eb + Pc/.5), color=ACC, lw=2.6, label=T('LMBA, kontrol PA dahil', 'LMBA, control PA included')); a.plot(-b, 78.54*10**(-b/20), color=COB, lw=2.3, label=T('B sınıfı dengeli PA', 'class B balanced PA')); a.set_xlim(-14, 0); a.set_ylim(0, 90); a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak (dB)')); a.set_ylabel(T('verim (%)', 'efficiency (%)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-06-verim{SUF}.svg'))
    if LANG == 'tr':
        for r, f in ((0, 0), (.3, 0), (.3, 90), (.5, 200)):
            za, zb, pb, pc, po = coupler(r, np.radians(f)); g = abs((za - 50)/(za + 50))**2; print(r, f, 'Z', za.round(2), zb.round(2), 'Pb', pb.round(3), 'Pc', pc.round(3), 'cikis', po.round(3), 'toplam', (pb + pc).round(3), 'oran', (pc/pb).round(4), (g/(1 - g)).round(4))
        for d in (-15, -10, -6, -3): k = 10**(d/10); g = np.sqrt(k/(1 + k)); print(d, g.round(3), 50*(1 - g)/(1 + g), 50*(1 + g)/(1 - g))
        e = P/(Pb/eb + Pc/.5); print('CSP oran tepe', Pc[-1]/Pb[-1], [(q, np.interp(q, bo, 100*e).round(1), (78.54*10**(q/20)).round(1)) for q in (0, -3, -6, -8, -10)], 'sabit gerilim siniri', bo[np.argmin(abs(i - .25))])
