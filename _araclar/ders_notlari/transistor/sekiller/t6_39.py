"""T6-39 şekilleri: LDMOS ve VDMOS kesiti; epitaksi kalınlığı; yanal yayınma."""
from t6_38 import *


def fakir(V, N):
    """Tek yanlı fakirleşme (µm), N cm-3."""
    return np.sqrt(2*11.7*8.854e-14*V/(1.602e-19*N))*1e4


def yayin(Tc, saat, D0=.76, Ea=3.46):
    """Boron: 2·sqrt(Dt) (µm)."""
    return 2*np.sqrt(D0*np.exp(-Ea/(8.617e-5*(Tc + 273)))*saat*3600)*1e4


if __name__ == '__main__':
    fig, a = canvas(9.6, 4.6, 128, 60); kat(a, 2, 72, 4, 12, MOR, .75); kat(a, 2, 72, 12, 34, MOR, .15); kat(a, 2, 10, 12, 34, MOR, .75); kat(a, 10, 30, 24, 34, MOR, .42); kat(a, 10, 21, 30, 34, COB, .8); kat(a, 30, 60, 30, 34, COB, .25); kat(a, 60, 72, 28, 34, COB, .8)
    kat(a, 20, 33, 35.2, 40, ACC, .85); kat(a, 4, 18, 34, 38, BK, .75); kat(a, 62, 72, 34, 38, BK, .75); kat(a, 4, 8, 38, 45, BK, .5); kat(a, 4, 42, 43, 45.5, BK, .5); kat(a, 2, 72, 1, 4, BK, .75)
    for x, y, t, c in ((26.5, 37.6, 'G', '#ffffff'), (11, 36, 'S', '#ffffff'), (67, 36, 'D', '#ffffff'), (6, 22, 'p⁺', '#ffffff'), (15, 32, 'n⁺', '#ffffff'), (66, 31, 'n⁺', '#ffffff'), (45, 32, 'n⁻', BK), (25, 27, 'p', BK), (45, 18, 'p epi', BK), (37, 8, T('p⁺ taban (kaynak)', 'p⁺ substrate (source)'), '#ffffff')): txt(a, x, y, t, c, 11)
    txt(a, 37, 49, T('kaynak plakası', 'source plate'), BK, 10); txt(a, 37, 56, 'LDMOS', BK, 12); txt(a, 103, 56, 'VDMOS', BK, 12)
    kat(a, 80, 126, 1, 4, BK, .75); kat(a, 80, 126, 4, 12, COB, .8); kat(a, 80, 126, 12, 34, COB, .25)
    for x in (80, 112): kat(a, x, x + 14, 24, 34, MOR, .5)
    kat(a, 86, 92, 30, 34, COB, .8); kat(a, 114, 120, 30, 34, COB, .8); kat(a, 90, 116, 35.2, 40, ACC, .85); kat(a, 80, 89, 34, 38, BK, .75); kat(a, 117, 126, 34, 38, BK, .75)
    for x, y, t, c in ((103, 37.6, 'G', '#ffffff'), (84.5, 36, 'S', '#ffffff'), (121.5, 36, 'S', '#ffffff'), (103, 8, T('n⁺ taban (savak)', 'n⁺ substrate (drain)'), '#ffffff'), (103, 17, 'n⁻', BK)): txt(a, x, y, t, c, 11)
    for x in (100, 106): a.annotate('', (x, 14), (x, 32), arrowprops=dict(arrowstyle='<|-', color=ACC))
    a.set_ylim(0, 59); out(fig, 't6-39-kesit')
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8)); N = np.logspace(14.3, 16.3, 100); a = ax[0]
    for V, c in ((65, COB), (120, ACC)): a.semilogx(N, fakir(V, N), color=c, lw=2.3, label=f'{V} V'); print(V, [(q, round(fakir(V, q), 1)) for q in (5e14, 1e15, 3e15)])
    a.legend(frameon=False); a.set_ylim(0, 25); a.set_xlabel(T('p epi katkısı (cm⁻³)', 'p epi doping (cm⁻³)')); a.set_ylabel(T('gereken kalınlık (µm)', 'required thickness (µm)')); a = ax[1]; h = np.linspace(.1, 10, 100)
    for t, c in ((950, COB), (1000, MOR), (1050, ACC)): a.plot(h, yayin(t, h), color=c, lw=2.3, label=f'{t} °C'); print(t, [(q, round(yayin(t, q), 2)) for q in (1, 5)])
    a.legend(frameon=False); a.set_ylim(0, None); a.set_xlabel(T('süre (saat)', 'time (hours)')); a.set_ylabel(T('yanal yayılma (µm)', 'lateral spread (µm)')); fmt(*ax); out(fig, 't6-39-epi')
    E = .02585*np.log(10)/.4e-4; print('ic alan V/cm', E, 'hiz', E*500, 'Ron.sp mohm cm2', [(V, 5.93e-9*V**2.5*1e3) for V in (65, 120, 200)])
