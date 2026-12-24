"""T1-01 şekilleri: frekans bantları, telefonun ön ucu, hız–gerilim sınırı ve gereken kanal boyu."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "pll/sekiller"))
import ortak
from ortak import *
ortak.IMG = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/transistor/img"
c0 = 2.99792458e8
BANT = (('L', 1, 2), ('S', 2, 4), ('C', 4, 8), ('X', 8, 12), ('Ku', 12, 18), ('K', 18, 27), ('Ka', 27, 40), ('V', 40, 75), ('W', 75, 110))
# kırılma alanı (V/m) ve doyma hızı (m/s); ders kitabı değerleri, oda sıcaklığı
MALZEME = {'Si': (0.3e8, 1.0e5), 'GaAs': (0.4e8, 1.0e5), 'InP': (0.5e8, 1.0e5), 'SiC': (3.0e8, 2.0e5), 'GaN': (3.3e8, 2.5e5)}


def johnson(m): E, v = MALZEME[m]; return E*v/(2*np.pi)          # V·Hz


def boy(f, v, kat=5): return v/(2*np.pi*kat*f)                   # fT = kat·f için kanal boyu


if __name__ == '__main__':
    # 1) frekans şeridi
    fig, a = plt.subplots(figsize=(9.6, 3.7)); a.set_xscale('log'); a.set_xlim(.03, 1200); a.set_ylim(0, 10)
    for x0, x1, l, c, y in ((.03, 1, 'RF', GR, 1), (1, 30, T('mikrodalga', 'microwave'), COB, 1), (30, 300, T('milimetre dalga', 'millimetre wave'), ACC, 1), (300, 1200, T('THz altı', 'sub-THz'), GR, 1)):
        a.add_patch(plt.Rectangle((x0, y), x1 - x0, 1.8, fc=c, alpha=.22, ec=c, lw=1.2)); a.text(np.sqrt(x0*x1), y + .9, l, ha='center', va='center', fontsize=10.5)
    for i, (n, x0, x1) in enumerate(BANT): a.add_patch(plt.Rectangle((x0, 4), x1 - x0, 1.8, fc=COB if i % 2 else 'none', alpha=.25 if i % 2 else 1, ec='none')); a.add_patch(plt.Rectangle((x0, 4), x1 - x0, 1.8, fc='none', ec=BK, lw=1)); a.text(np.sqrt(x0*x1), 4.9, n, ha='center', va='center', fontsize=10.5)
    for f, l, y in ((3.5, T('5G, orta bant', '5G mid band'), 8.6), (2.45, 'Wi-Fi', 7.2), (28, T('5G, yüksek bant', '5G high band'), 8.6), (77, T('araç radarı', 'car radar'), 7.2)): a.plot([f, f], [5.8, y - .55], color=ACC, lw=1.2); a.text(f, y, l, ha='center', va='center', fontsize=10.5, color=ACC)
    a.set_yticks([]); [a.spines[z].set_visible(False) for z in ('left', 'right', 'top')]; X = [.1, 1, 10, 100, 1000]; a.set_xticks(X); a.set_xticklabels([dec(x) for x in X]); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)'))
    b = a.secondary_xaxis('top', functions=(lambda f: f, lambda f: f)); b.set_xticks(X); b.set_xticklabels(['3 m', '30 cm', '3 cm', '3 mm', dec(.3) + ' mm']); b.set_xlabel(T('boşlukta dalga boyu', 'wavelength in free space')); out(fig, 't1-01-bantlar')
    # 2) ön uç
    fig, a = canvas(9.6, 4.1, 120, 50); Y1, Y2 = 38, 12
    for x, l, c in ((14, T('osilatör\nkarıştırıcı', 'oscillator\nmixer'), BK), (40, T('sürücü', 'driver'), BK), (64, T('güç\nkuvvetlendirici', 'power\namplifier'), ACC)): box(a, x, Y1, 20, 11, l, c, 10.5)
    for x, l, c in ((14, T('karıştırıcı', 'mixer'), BK), (40, T('kuvvetlendirici', 'amplifier'), BK), (64, T('düşük gürültülü\nkuvvetlendirici', 'low-noise\namplifier'), COB)): box(a, x, Y2, 20, 11, l, c, 10.5)
    box(a, 92, 25, 16, 14, T('anahtar\nve süzgeç', 'switch\nand filter'), BK, 10.5)
    [arr(a, (x0, Y1), (x1, Y1)) for x0, x1 in ((24, 30), (50, 54))]; arr(a, (74, Y1), (88, Y1), (88, 32)); arr(a, (88, 18), (88, Y2), (74, Y2)); [arr(a, (x0, Y2), (x1, Y2)) for x0, x1 in ((54, 50), (30, 24))]
    a.plot([100, 109, 109], [25, 25, 38], color=BK, lw=1.5); a.plot([104, 109, 114], [43, 38, 43], color=BK, lw=1.5); a.plot([104, 114], [43, 43], color=BK, lw=1.5)
    txt(a, 40, 47.5, T('gönderme: enerjinin çoğu son katta gider', 'transmit: most of the energy goes in the last stage'), GR); txt(a, 40, 2.5, T('alma: gürültüyü ilk kat belirler', 'receive: the first stage sets the noise'), GR); out(fig, 't1-01-onuc')
    # 3) Johnson sınırı ve kanal boyu
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.2)); a = ax[0]; f = np.logspace(0, 3, 50)
    for m, c in (('Si', GR), ('GaAs', COB), ('GaN', ACC)): a.loglog(f, johnson(m)/(f*1e9), color=c, lw=2.2); a.text(1.25, johnson(m)/1.25e9*{'Si': .45, 'GaAs': 1.5, 'GaN': 1.5}[m]*1., m, color=c, fontsize=11, va='center', ha='left')
    a.set_ylim(.3, 5e4); a.set_xlabel(T('kesim frekansı $f_T$ (GHz)', 'cut-off frequency $f_T$ (GHz)')); a.set_ylabel(T('en yüksek kırılma gerilimi (V)', 'highest breakdown voltage (V)'))
    for v in (5, 50): a.axhline(v, color=BK, lw=.9, ls=':'); a.text(950, v*1.25, f'{v} V', ha='right', fontsize=10)
    a = ax[1]; f = np.logspace(0, 2.3, 50)
    for v, c, l in ((1e5, COB, '$10^7$ cm/s'), (2e5, ACC, r'$2\cdot10^7$ cm/s')): a.loglog(f, boy(f*1e9, v)*1e9, color=c, lw=2.2, label=l)
    for F in (3.5, 28, 77): a.plot([F], [boy(F*1e9, 1e5)*1e9], 'o', color=COB, ms=5); a.text(F*.93, boy(F*1e9, 1e5)*1e9*.62, f'{dec(F)} GHz', ha='right', fontsize=10)
    a.set_xlabel(T('çalışma frekansı (GHz)', 'operating frequency (GHz)')); a.set_ylabel(T('gereken kanal boyu (nm)', 'required channel length (nm)')); a.legend(frameon=False, fontsize=10, title=T('ortalama hız', 'average velocity'), title_fontsize=10)
    for a in ax:
        a.xaxis.set_major_formatter(FMT); a.yaxis.set_major_formatter(FuncFormatter(lambda v, p: dec(v) if v < 1e4 else '$10^4$')); [a.spines[z].set_visible(False) for z in ('top', 'right')]
    out(fig, 't1-01-sinir')
    for m in MALZEME: print(m, 'JFOM %.2f THz·V' % (johnson(m)/1e12), 'fT=100 GHz:', round(johnson(m)/1e11, 1), 'V')
    for F in (3.5, 28, 77): print(F, [round(boy(F*1e9, v)*1e9) for v in (1e5, 2e5)], 'nm', 'lambda mm', round(c0/F/1e6, 2))
    for P, V in ((1, 3.4), (100, 28), (100, 50), (1, 28)): print(P, 'W', V, 'V', 'R =', round(V**2/2/P, 2))
    for e in (.2, .4, .5): print('verim', e, 'çekilen', 1/e, 'W, ısı', round(1/e - 1, 2), 'W, 15 Wh', 15*e, 'sa')
