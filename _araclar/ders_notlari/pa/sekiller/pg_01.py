"""PG-01 şekilleri: doğrusal olmayan gömme katmanları, iç uçtan paket ucuna yansıma katsayıları, doğrusal olmayan Cds ile üçüncü harmonik."""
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
f0 = 2e9; w0 = 2*np.pi*f0; N = 8192
TH = np.arange(N)*2*np.pi/N
Vdd, Imax = 5.0, 0.5
Cj0, phi, mj, Cp = 2.6e-12, 1.0, 0.5, 0.8e-12     # VARSAYIM: doğrusal olmayan jonksiyon + sabit kapasite
Rd, Ld = 0.6, 0.25e-9                             # VARSAYIM: seri drain direnci ve endüktansı
def Q(v): return Cj0*phi/(1 - mj)*((1 + v/phi)**(1 - mj) - 1) + Cp*v
def ph(x, n): return 2*np.mean(x*np.exp(-1j*n*TH))
def ddt(x):
    X = np.fft.rfft(x); k = np.arange(X.size); return np.fft.irfft(X*1j*k*w0, N)
idr = Imax*np.maximum(np.cos(TH), 0)

def modes():
    c, s = np.cos(TH), np.sin(TH); g = 2/np.sqrt(3)
    return {'B': Vdd*(1 - c), 'J': Vdd*(1 - c)*(1 + s), 'F': Vdd*(1 - g*(c - np.cos(3*TH)/6))}

def embed(v):
    """İç gerilim ve akımdan paket ucu: yer değiştirme akımını ekle, seri R-L gerilimini ekle."""
    i = idr + ddt(Q(v)); ve = v + Rd*i + Ld*ddt(i); return ve, i

def gam(v, i, n, Z0=20.0):
    V, I = ph(v, n), ph(i, n)
    if abs(I) < 1e-9: return 1 + 0j if abs(V) > 1e-9 else -1 + 0j
    Z = -V/I; return (Z - Z0)/(Z + Z0)

if __name__ == '__main__':
    # 1) Katman diyagramı
    fig, a = plt.subplots(figsize=(9.6, 3.0)); a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 32)
    bx = [(1, T('iç akım kaynağı\n(I-V eğrisi)', 'internal current\nsource (I-V)'), ACC), (27, T('+ doğrusal olmayan\nyükler $dQ/dt$', '+ nonlinear\ncharges $dQ/dt$'), COB), (53, T('+ seri R, L\n(dış transistör ucu)', '+ series R, L\n(extrinsic node)'), COB), (79, T('+ paket\n(paket ucu)', '+ package\n(package plane)'), COB)]
    for x, t, c in bx:
        a.add_patch(plt.Rectangle((x, 10), 20, 12, fill=False, ec=c, lw=2)); a.text(x + 10, 16, t, ha='center', va='center', fontsize=10)
    for x in (21, 47, 73): a.annotate('', (x + 6, 16), (x, 16), arrowprops=dict(arrowstyle='->', color='#111111', lw=1.6))
    a.annotate('', (99, 27), (1, 27), arrowprops=dict(arrowstyle='->', color=ACC, lw=2)); a.text(50, 28.6, T('gömme: istenen çalışma biçiminden dış yüke', 'embedding: from the wanted mode to the external load'), ha='center', color=ACC, fontsize=11)
    a.annotate('', (1, 5), (99, 5), arrowprops=dict(arrowstyle='->', color=COB, lw=2)); a.text(50, .8, T('geri çıkarma: ölçümden iç dalga biçimlerine', 'de-embedding: from measurement to internal waveforms'), ha='center', color=COB, fontsize=11)
    save_mpl(fig, str(OUT / f'pg-01-katman{SUF}.svg'))

    # 2) Yansıma katsayıları: iç uç ve paket ucu
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.9)); t = np.linspace(0, 2*np.pi, 400); mk = {1: 'o', 2: 's', 3: '^'}; col = {'B': GR, 'J': ACC, 'F': COB}; M = modes()
    for x, tt in zip(ax, (T('iç akım kaynağında', 'at the internal current source'), T('dış uçta (gömme sonrası)', 'at the external node (after embedding)'))):
        x.plot(np.cos(t), np.sin(t), color=GR, lw=1.2); x.plot([-1, 1], [0, 0], color=GR, lw=.6)
        for r in (.5, 1, 2):
            x.plot(r/(1 + r) + np.cos(t)/(1 + r), np.sin(t)/(1 + r), color=GR, lw=.4)
        x.set_aspect('equal'); x.axis('off'); x.set_title(tt, fontsize=12); x.set_xlim(-1.25, 1.25); x.set_ylim(-1.25, 1.25)
    for k, v in M.items():
        ve, ie = embed(v)
        for n in (1, 2, 3):
            if n == 3 and k != 'F': gi = -1
            elif k == 'F' and n == 3: gi = 1
            else: gi = gam(v, idr, n)
            kw = dict(color=col[k], ms=10 - 2*'BJF'.index(k), mfc='none', mew=2)
            ax[0].plot(np.real(gi), np.imag(gi), mk[n], **kw); ge = gam(ve, ie, n); ax[1].plot(ge.real, ge.imag, mk[n], **kw)
            if LANG == 'tr': print(k, n, 'ic', np.round(gi, 3), 'dis', np.round(ge, 3), '|G|', abs(ge).round(3), 'Z', np.round(20*(1 + ge)/(1 - ge), 2))
    h = [plt.Line2D([], [], color=col[k], lw=3, label=T(f'{k} sınıfı', f'class {k}')) for k in 'BJF'] + [plt.Line2D([], [], color='#111111', marker=mk[n], ls='', mfc='none', mew=1.6, label=f'${n if n > 1 else ""}f_0$') for n in (1, 2, 3)]
    fig.legend(handles=h, ncol=6, frameon=False, loc='lower center', fontsize=10); fig.tight_layout(rect=(0, .06, 1, 1)); save_mpl(fig, str(OUT / f'pg-01-yansima{SUF}.svg'))

    # 3) Sinüs gerilim altında doğrusal olmayan kapasite akımı
    v = Vdd*(1 - np.cos(TH)); ic = ddt(Q(v)); g = np.rad2deg(TH)
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw=dict(width_ratios=[1.35, 1])); ax[0].plot(g, ic*1e3, color=ACC, lw=2.2, label=T('$i_C$ (mA)', '$i_C$ (mA)')); ax[0].plot(g, v*10, color=COB, lw=1.6, ls='--', label=T('$v_{DS}$ (V × 10)', '$v_{DS}$ (V × 10)'))
    ax[0].axhline(0, color=GR, lw=.6); ax[0].set_ylim(-150, 175); ax[0].set_xticks([0, 90, 180, 270, 360]); ax[0].set_xlabel(T('faz (derece)', 'phase (degrees)')); ax[0].legend(frameon=False, ncol=2, fontsize=10, loc='upper right')
    A = [abs(ph(ic, n))*1e3 for n in (1, 2, 3, 4)]; ax[1].bar([1, 2, 3, 4], A, color=[COB, COB, ACC, COB], width=.6); ax[1].set_xticks([1, 2, 3, 4]); ax[1].set_xlabel(T('harmonik', 'harmonic')); ax[1].set_ylabel(T('$|I_C|$ (mA)', '$|I_C|$ (mA)'))
    ax[1].set_ylim(0, 138)
    for i, q in enumerate(A): ax[1].text(i + 1, q + 1, dec(round(q, 1)), ha='center', fontsize=10)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-01-kapasite{SUF}.svg'))
    if LANG == 'tr':
        print('Ic harm', [(np.round(abs(ph(ic, n))*1e3, 2), np.round(np.degrees(np.angle(ph(ic, n))), 1)) for n in (1, 2, 3, 4)], 'ort guc', np.mean(v*ic))
        print('C', (Q(np.array([.01])) - Q(np.array([-.01])))/.02, (Q(np.array([5.01])) - Q(np.array([4.99])))/.02, (Q(np.array([10.01])) - Q(np.array([9.99])))/.02)
        for k, v in M.items():
            ve, ie = embed(v); pi = -np.mean((v - Vdd)*idr); P1 = -.5*np.real(ph(ve, 1)*np.conj(ph(ie, 1))); P1i = -.5*np.real(ph(v, 1)*np.conj(ph(idr, 1)))
            Pdc = Vdd*idr.mean(); print(k, 'ic P1', P1i.round(4), 'dis P1', P1.round(4), 'eta ic', (P1i/Pdc).round(4), 'dis', (P1/Pdc).round(4), 'P2,P3 dis mW', [np.round(-.5e3*np.real(ph(ve, n)*np.conj(ph(ie, n))), 2) for n in (2, 3)], 'Irms^2Rd', (np.mean(ie**2) - np.mean(ie)**2)*Rd)
        v = M['F']; q3 = ph(ddt(Q(v)), 3); Z = -ph(v, 3)/q3; print('F: Cds ustunden gereken L3 nH', Z, Z.imag/(3*w0)*1e9)
        print(100*36*36*10, 100*36**4*10, 100*36**4, 20*np.log10(3))
