"""T4-24 şekilleri: fT ölçümünden gecikmelerin ve taşıyıcı hızının çıkarılması (üretilmiş veri)."""
from t4_23 import *


def gecik(L, I, v=1.4e7, te=.10, K=.06):
    """Toplam gecikme (ps); L nm, I A/mm."""
    return L*1e-7/v*1e12 + te + K/I + .9*np.clip(I - .82, 0, None)**2


if __name__ == '__main__':
    rng = np.random.default_rng(7); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); a = ax[0]; Ls = np.array([40, 70, 100, 150, 200]); B = []
    for L, c in zip(Ls, (COB, GR, MOR, BK, ACC)):
        I = np.linspace(.15, 1.1, 14); t = gecik(L, I)*(1 + .008*rng.standard_normal(14)); m = I < .8; p = np.polyfit(1/I[m], t[m], 1); B.append(p[1])
        if L in (40, 200): a.plot(1/I, t, 'o', color=c, ms=5, label=f'{L} nm'); z = np.linspace(0, 7, 20); a.plot(z, np.polyval(p, z), color=c, lw=1.4, ls='--')
        print(L, 'en az', t.min(), 'fT', 1e3/(2*np.pi*t.min()), 'sahte hiz', L*1e-7/(t.min()*1e-12)/1e7, 'kesim', p[1])
    a.set_xlim(0, 7); a.set_ylim(0, None); a.set_xlabel(T('1/$I_D$ (mm/A)', '1/$I_D$ (mm/A)')); a.set_ylabel(T('toplam gecikme (ps)', 'total delay (ps)')); a.legend(frameon=False, loc='lower right'); a = ax[1]; B = np.array(B); p = np.polyfit(Ls, B, 1); a.plot(Ls, B, 'o', color=COB, ms=7); z = np.linspace(0, 215, 10); a.plot(z, np.polyval(p, z), color=ACC, lw=1.8, ls='--'); v = 1/(p[0]*1e-12)*1e-7/1e7; print('hiz', v, 'te', p[1]); a.text(20, 1.45, T('eğim → hız = ', 'slope → velocity = ') + dec(round(v, 2)) + ' · 10⁷ cm/s', color=ACC); a.text(12, .06, T('kesişme → dış gecikme', 'intercept → extrinsic delay'), color=GR); a.set_xlim(0, 215); a.set_ylim(0, 1.7); a.set_xlabel(T('kapı boyu (nm)', 'gate length (nm)')); a.set_ylabel(T('iç + dış gecikme (ps)', 'intrinsic + extrinsic (ps)')); fmt(*ax); out(fig, 't4-24-gecikme')
    fig, a = plt.subplots(figsize=(7.4, 3.8)); G = np.linspace(4, 16, 100)
    for k, c in ((1, COB), (2, MOR), (4, ACC)): a.plot(G, 10*np.log10(1 + k/10**(G/10)*2), color=c, lw=2.3, label='$P_N$ = ' + f'{k}'.replace('1', '') + (' ' if k > 1 else '') + '$P_0$')
    a.set_xlabel(T('kazanç (dB)', 'gain (dB)')); a.set_ylabel(T('gürültü sayısı (dB)', 'noise figure (dB)')); a.legend(frameon=False); a.set_ylim(0, None); fmt(a); out(fig, 't4-24-kazanc'); print([(g, 10*np.log10(1 + 2/10**(g/10))) for g in (6, 10, 14)])
