"""PD-01 şekilleri: GaN HEMT kesiti ve yükler, tuzak boşalma süresi, diz yürümesi ile güç."""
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
KB = 8.617e-5
def tau(E, T=298.): return 11e-9*np.exp(E/(KB*T) - .2/(KB*298))*(298/T)**2     # 0,2 eV ve 25 C'de 11 ns
def pw(V, Vk=4., a=0., b=0., I=1.): vk = Vk + a*V; i = I*(1 - b*V); return (V - vk)*i/4, 78.5*(1 - vk/V)
if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(9.4, 4.4)); a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 50); R = lambda x, y, w, h, c, al=1, ec='none': a.add_patch(plt.Rectangle((x, y), w, h, fc=c, alpha=al, ec=ec, lw=1.2))
    R(5, 0, 90, 6, GR, .35); R(5, 6, 90, 14, GR, .15); R(5, 20, 90, 6, COB, .22); R(5, 26, 13, 7, GR, .8); R(82, 26, 13, 7, GR, .8); R(5, 20, 9, 6, GR, .5); R(86, 20, 9, 6, GR, .5)
    R(38, 26, 6, 9, ACC, .9); R(33, 35, 20, 3, ACC, .9); R(18, 43, 42, 2.6, ACC, .35); a.plot([18, 82], [19.2, 19.2], color=COB, lw=2.4, ls=(0, (2, 1.4)))
    for x in range(20, 82, 5):
        a.text(x, 20.4, '+', color=ACC, fontsize=10, ha='center')
        if not 37 < x < 45: a.text(x, 23.6, '−', color=COB, fontsize=10, ha='center'); a.text(x, 26.3, '+', color='#111111', fontsize=10, ha='center')
    for x, y, t in ((11.5, 28.4, T('kaynak', 'source')), (88.5, 28.4, 'drain'), (41, 28.8, T('kapı', 'gate')), (70, 11.5, T('GaN kanal ve tampon', 'GaN channel and buffer')), (50, 1.8, T('SiC taban', 'SiC substrate')), (39, 46.6, T('kaynağa bağlı alan plakası', 'field plate connected to source')), (70, 30.5, T('yüzey durumları', 'surface states'))): a.text(x, y, t, ha='center', fontsize=10)
    a.text(27, 14.6, T('iki boyutlu elektron gazı', 'two-dimensional electron gas'), ha='center', fontsize=10, color=COB); a.text(96, 22, 'AlGaN', fontsize=10); a.text(54, 36, T('kapı plakası', 'gate plate'), fontsize=10); save_mpl(fig, str(OUT / f'pd-01-kesit{SUF}.svg'))
    E = np.linspace(.1, 1.1, 200); fig, a = plt.subplots(figsize=(8, 4.1))
    for t, c in ((25, COB), (85, GR), (150, ACC)): a.semilogy(E, tau(E, t + 273), color=c, lw=2.4, label=f'{t} °C')
    for y, l in ((1e-8, T('100 MHz zarf', '100 MHz envelope')), (1e-6, T('darbeli ölçüm', 'pulsed measurement')), (1e-2, T('10 ms çerçeve', '10 ms frame')), (3600, T('bir saat', 'one hour'))): a.axhline(y, color=GR, lw=.8, ls='--'); a.text(1.09, y*1.5, l, ha='right', fontsize=9.5)
    a.set_ylim(1e-10, 1e7); a.set_xlim(.1, 1.1); a.xaxis.set_major_formatter(FMT); a.set_xlabel(T('tuzak derinliği (eV)', 'trap depth (eV)')); a.set_ylabel(T('boşalma süresi (s)', 'emission time (s)')); a.legend(frameon=False, fontsize=10, loc='upper left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-01-tuzak{SUF}.svg'))
    V = np.linspace(10, 60, 200); fig, a = plt.subplots(1, 2, figsize=(9.4, 3.7))
    for q, c, l in (((0, 0), COB, T('DC eğrilerinden', 'from DC curves')), ((.1, .004), ACC, T('tuzaklarla', 'with traps'))): p, e = pw(V, 4., *q); a[0].plot(V, p, color=c, lw=2.4, label=l); a[1].plot(V, e, color=c, lw=2.4)
    a[0].set_ylabel(T('çıkış gücü (W/mm)', 'output power (W/mm)')); a[1].set_ylabel(T('ideal B sınıfı verim (%)', 'ideal class B efficiency (%)')); a[1].set_ylim(0, 80); a[0].legend(frameon=False, fontsize=10)
    for q in a: q.set_xlabel(T('drain beslemesi (V)', 'drain supply (V)'))
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-01-diz{SUF}.svg'))
    if LANG == 'tr':
        for q in (.2, .5, 1.): print(q, [tau(q, t + 273) for t in (25, 85, 150)], tau(q)/3600)
        for v in (20., 28., 50.): print(v, pw(v), pw(v, 4., .1, .004))
        C = 5/(2*np.pi*75e9*30); print('C', C, 'Q cmos', 2*np.pi*75e9*C*3, 'Q 10GHz', 5*10/75); 
        for Q in (5, .5, .67): print(Q, 'bant 10dB', np.pi/(Q*np.log(10**.5)), '15 dB', np.pi/(Q*np.log(10**.75)))
        q = 1.6e-19; print('alan 1e13', q*1e13/(9*8.85e-14)/1e6, 'MV/cm; 3e13', 3*q*1e13/(9*8.85e-14)/1e6, 'SiO2 3.9 1e13', q*1e13/(3.9*8.85e-14)/1e6); print('ft 450', 1e12/(2*np.pi*450e9)); print('Miller', 90/6, 3/2)
