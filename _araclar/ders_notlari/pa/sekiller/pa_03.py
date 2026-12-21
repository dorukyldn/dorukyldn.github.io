"""PA-03 şekilleri: F sınıfı gerilim karelenmesi, diz bölgesinde kırpılan akımın harmonikleri, paraziti soğuran harmonik tuzağı."""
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
D2R = np.pi/180
f0, Cds, Ls = 10e9, 0.4e-12, 0.1e-9
w0 = 2*np.pi*f0
# Tuzak: Ls + L2 - C2 kolu 2f0'da kısa devre, 3f0'da Cds ile paralel rezonans
Lt = (1/(3*w0*Cds))/(3 - 4/3)/w0; L2 = Lt - Ls; C2 = 1/((2*w0)**2*Lt)

def gamma(m):
    """m tek harmonikle (1,3,..,2m-1) en büyük V1/VDD ve en iyi katsayılar (V1'e göre)."""
    th = np.linspace(0, np.pi, 1441); b = np.zeros(m - 1); step = 0.2
    C = np.array([np.cos((2*k + 1)*th) for k in range(1, m)]) if m > 1 else np.zeros((0, th.size))
    f = lambda x: np.max(np.cos(th) + x @ C)
    if m > 1:
        import itertools
        D = np.array(list(itertools.product([-1, -.5, 0, .5, 1], repeat=m - 1)))
        while step > 1e-6:
            c = [f(b + step*dv) for dv in D]; j = int(np.argmin(c))
            if c[j] < f(b) - 1e-12: b = b + step*D[j]
            else: step /= 2
    return 1/f(b), b

def coef(keep, n):
    """Yarım dalga kosinüsün (tepe 1) maskelenmiş halinin n. kosinüs katsayısı."""
    th = np.linspace(-np.pi, np.pi, 720001); i = np.maximum(np.cos(th), 0)*keep(np.abs(th)/D2R)
    return 2*np.mean(i*np.cos(n*th))

mid = lambda x: (x > 20)                       # ortadan tek kırpma: ±20°
two = lambda x: ~((x > 15) & (x < 30))          # iki çentik: 15°-30°

if __name__ == '__main__':
    th = np.linspace(-180, 540, 2400); r = th*D2R
    # 1) Gerilim karelenmesi ve akım
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1), gridspec_kw=dict(width_ratios=[1.45, 1]))
    res = []
    for m, c, lb in [(1, GR, T('yalnız temel (B)', 'fundamental only (B)')), (2, COB, T('+ 3. harmonik', '+ 3rd harmonic')), (3, ACC, T('+ 3. ve 5.', '+ 3rd and 5th'))]:
        g, b = gamma(m); res.append((m, g, b))
        s = np.cos(r) + sum(x*np.cos((2*k + 3)*r) for k, x in enumerate(b)); ax[0].plot(th, 1 - g*s, color=c, lw=2, label=lb)
    ax[0].plot(th, 1 - np.sign(np.cos(r)), color='#111111', lw=1, ls='--', label=T('sonsuz harmonik', 'infinitely many'))
    ax[0].plot(th, np.maximum(np.cos(r), 0)*1.0 - 1.35, color=COB, lw=1.6); ax[0].text(90, -1.2, '$i_D/I_{max}$', color=COB, fontsize=10)
    ax[0].axhline(-1.35, color=GR, lw=.6); ax[0].set_ylim(-1.5, 3.1); ax[0].set_yticks([0, 1, 2]); ax[0].set_xticks([-180, 0, 180, 360, 540])
    ax[0].set_ylabel('$v_{DS}/V_{DD}$'); ax[0].set_xlabel(T('faz (derece)', 'phase (degrees)')); ax[0].legend(frameon=False, ncol=2, fontsize=9.5, loc='upper center')
    G = [2/((m + 1)*np.tan(np.pi/(2*(m + 1)))) for m in range(1, 9)]
    ax[1].bar(range(1, 9), [78.54*g for g in G], color=COB, width=.62); ax[1].axhline(100, color=ACC, ls='--', lw=1.2); ax[1].set_ylim(70, 103)
    ax[1].set_xticks(range(1, 9)); ax[1].set_xticklabels([str(2*m - 1) for m in range(1, 9)]); ax[1].set_xlabel(T('denetlenen en yüksek tek harmonik', 'highest controlled odd harmonic')); ax[1].set_ylabel(T('en yüksek verim (%)', 'peak efficiency (%)'))
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-03-kare{SUF}.svg'))

    # 2) Kırpılmış akım ve tek harmonikler
    fig, ax = plt.subplots(1, 3, figsize=(10.2, 3.5), gridspec_kw=dict(width_ratios=[1, 1, 1.15])); x = np.linspace(-110, 110, 4000); base = np.maximum(np.cos(x*D2R), 0)
    for a, k, c, tt in [(ax[0], mid, ACC, T('ortadan kırpma', 'chopped in the middle')), (ax[1], two, COB, T('iki çentik', 'two notches'))]:
        a.plot(x, base, color=GR, lw=1, ls='--'); a.plot(x, base*k(abs(x)), color=c, lw=2); a.set_title(tt, fontsize=11.5); a.set_xticks([-90, 0, 90]); a.set_xlabel(T('faz (derece)', 'phase (degrees)')); a.set_ylim(-.05, 1.12); a.yaxis.set_major_formatter(FMT)
    ax[0].set_ylabel('$i_D/I_{max}$'); n = np.array([3, 5])
    ax[2].bar(n - .32, [100*coef(mid, k)/coef(mid, 1) for k in n], .6, color=ACC); ax[2].bar(n + .32, [100*coef(two, k)/coef(two, 1) for k in n], .6, color=COB)
    ax[2].axhline(0, color=GR, lw=.8); ax[2].set_xticks([3, 5]); ax[2].set_xticklabels([T('3. harmonik\n(eksi olmalı)', '3rd harmonic\n(must be −)'), T('5. harmonik\n(artı olmalı)', '5th harmonic\n(must be +)')]); ax[2].set_title(T('temele oran (%)', 'relative to fundamental (%)'), fontsize=11.5)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-03-akim{SUF}.svg'))

    # 3) Paraziti soğuran ağ
    d = schemdraw.Drawing(show=False); d.config(unit=2.2, fontsize=13)
    d += elm.Ground(); d += elm.SourceI().up().reverse().label('$i_D$'); d += elm.Line().right(1.5); d += elm.Dot(); a = d.here
    d += elm.Capacitor().down().label('$C_{ds}$', loc='bottom'); d += elm.Ground(); d.move_from(a, 0, 0)
    d += elm.Inductor2().right().label('$L_s$'); d += elm.Dot(open=True); b = d.here
    d += elm.Line().right(1.1); d += elm.Dot(); c = d.here
    d += elm.Inductor2().down(1.6).label('$L_2$', loc='bottom'); d += elm.Capacitor().down(1.5).label('$C_2$', loc='bottom'); d += elm.Ground(); d.move_from(c, 0, 0)
    d += elm.Line().right(.7); d += elm.ResistorIEC().right().label(T('$f_0$ uydurma', '$f_0$ match'))
    d += elm.Line().right(.6); d += elm.Resistor().down().label('50 Ω', loc='bottom'); d += elm.Ground()
    d += elm.Label().at((b[0], b[1] + .75)).label(T('dış uç', 'package node')); d += elm.Label().at((a[0], a[1] + .75)).label(T('iç uç', 'internal node'))
    save_sd(d, str(OUT / f'pa-03-tuzak{SUF}.svg'))

    # 4) İç uçta görülen harmonik empedans (tuzak)
    f = np.linspace(12, 38, 3000)*1e9; w = 2*np.pi*f; X = w*Lt - 1/(w*C2); Z = np.abs(1/(1j*w*Cds + 1/(1j*X)))
    fig, a = plt.subplots(figsize=(7, 3.7)); a.semilogy(f/1e9, np.clip(Z, .1, 5000), color=COB, lw=2.2)
    for q, t in [(20, T('$2f_0$: kısa devre', '$2f_0$: short')), (30, T('$3f_0$: açık devre', '$3f_0$: open'))]: a.axvline(q, color=ACC, ls=':', lw=1); a.text(q + .4, .16 if q == 20 else 2200, t, color=ACC)
    a.set_ylim(.1, 5000); a.set_yticks([.1, 1, 10, 100, 1000]); a.yaxis.set_major_formatter(FMT); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('$|Z|$, iç uç (Ω)', '$|Z|$, internal node (Ω)')); a.grid(alpha=.3)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-03-empedans{SUF}.svg'))

    if LANG == 'tr':
        g4, b4 = gamma(4); res.append((4, g4, b4))
        for m, g, b in res: print(m, round(g, 4), np.round(b, 4), 'formul', round(G[m - 1], 4), 'eta', round(78.54*g, 1), 'P', round(5*g*.25/2, 3), round(10*np.log10(5*g*125), 2), 'R', round(5*g/.25, 1))
        print('kare', 4/np.pi, 5*4/np.pi/.25, 10*np.log10(5*4/np.pi*125))
        for nme, k in (('mid', mid), ('two', two)): print(nme, [round(coef(k, n), 4) for n in (0, 1, 2, 3, 5)])
        for n, Ze in [(1, 20), (2, 0), (3, 1e9), (4, 0), (5, 1e9)]:
            Zi = 1/(1j*n*w0*Cds + 1/(Ze + 1j*n*w0*Ls)); print(n, np.round(Zi, 2))
        print('Lt', Lt, 'L2', L2, 'C2', C2, 'fres', 1/(2*np.pi*np.sqrt(Ls*Cds))/1e9)
