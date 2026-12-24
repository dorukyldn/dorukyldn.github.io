"""T2-13 şekilleri: tünel diyodu eğrisi ve yük doğruları, GaAs'ta iki vadi ve hız-alan eğrisi."""
from t2_12 import *


def tunel(V, Ip=10., Vp=.12, I0=2e-9, n=1.3):
    """Tünel + olağan diyot akımı (mA)."""
    return Ip*V/Vp*np.exp(1 - V/Vp) + 1e3*I0*(np.exp(V/n/.02585) - 1) + .05*Ip*np.minimum(V/.3, 1)


def hiz(E, T=300., mu=8500., D=.31, R=94., te=1e-12, m2=180.):
    """İki vadili elektron sıcaklığı modeli: sürüklenme hızı (cm/s) ve üst vadideki pay; E V/cm."""
    E = np.atleast_1d(np.asarray(E, float)); lo, hi = np.full(E.shape, .01), np.full(E.shape, 5.)
    for _ in range(60):
        k = (lo + hi)/2; r = R*np.exp(-D/k); v = mu*E/(1 + r) + m2*E*r/(1 + r); g = 8.617e-5*T + 2/3*E*v*te - k; lo, hi = np.where(g > 0, k, lo), np.where(g > 0, hi, k)
    return v, r/(1 + r)


if __name__ == '__main__':
    V = np.linspace(0, .75, 2000); I = tunel(V); i1 = np.argmax(I[:900]); i2 = i1 + np.argmin(I[i1:1700]); print('tepe', V[i1], I[i1], 'vadi', V[i2], I[i2], 'P mW', 3/16*(V[i2] - V[i1])*(I[i1] - I[i2]), 'Rn', 1e3*np.max(np.diff(V[i1:i2])/-np.diff(I[i1:i2]).clip(-9, -1e-9))*0 + -1/np.min(np.gradient(I, V))*1e3)
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; a.plot(V, I, color=COB, lw=2.3); a.axvspan(V[i1], V[i2], color=ACC, alpha=.1, lw=0); a.text((V[i1] + V[i2])/2, 10.6, T('eksi eğim', 'negative slope'), color=ACC, ha='center'); a.set_ylim(0, 12); a.annotate(T('tepe', 'peak'), (V[i1], I[i1]), (.005, 11), color=GR); a.text(V[i2], I[i2] - 1, T('vadi', 'valley'), color=GR, ha='center')
    a = ax[1]; a.plot(V, I, color=COB, lw=2.3); Vb = .24; Ib = tunel(np.array([Vb]))[0]
    for R, c, l in ((.012, MOR, T('dik: tek kesişme', 'steep: one crossing')), (.06, ACC, T('yatık: üç kesişme', 'flat: three crossings'))): a.plot(V, Ib - (V - Vb)/R, color=c, lw=1.8, ls='--', label=l)
    a.plot([Vb], [Ib], 'o', color=BK); a.set_ylim(0, 15); a.set_xlim(0, .75); a.legend(frameon=False, fontsize=10, loc='upper right'); [z.set_xlabel(T('gerilim (V)', 'voltage (V)')) for z in ax]; ax[0].set_ylabel(T('akım (mA)', 'current (mA)')); fmt(*ax); out(fig, 't2-13-tunel')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; k = np.linspace(-.6, .6, 200); a.plot(k, 9*k**2, color=COB, lw=2.3); k2 = np.linspace(-.8, .8, 200); a.plot(2.2 + k2, .36 + .9*k2**2, color=ACC, lw=2.3); a.plot(np.linspace(-1, 3, 100), -1.424 - .5*np.linspace(-1, 3, 100)**2*.35, color=GR, lw=2); a.annotate('', (2.05, .42), (.15, .42), arrowprops=dict(arrowstyle='-|>', color=BK)); a.text(1.15, .62, T('yüksek alanda geçiş', 'transfer at high field'), ha='center', fontsize=10); a.text(0, -.32, T('hafif, hızlı\n8000 cm²/V·s', 'light, fast\n8000 cm²/V·s'), ha='center', color=COB, fontsize=10); a.text(2.2, -.12, T('ağır, yavaş\n200 cm²/V·s', 'heavy, slow\n200 cm²/V·s'), ha='center', color=ACC, fontsize=10); a.set_ylim(-1.9, 1.3); a.set_xlim(-1, 3.1); a.set_xticks([0, 2.2]); a.set_xticklabels(['Γ', 'L']); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); a.set_xlabel(T('dalga sayısı', 'wave number'))
    a = ax[1]; E = np.linspace(0, 20000, 400); v, p = hiz(E); a.plot(E/1e3, v/1e7, color=COB, lw=2.3, label='GaAs'); a.plot(E/1e3, 1450*E/(1 + (1450*E/1e7)**1.3)**(1/1.3)/1e7, color=GR, lw=2, label='Si'); a.set_xlabel(T('alan (kV/cm)', 'field (kV/cm)')); a.set_ylabel(T('hız (10⁷ cm/s)', 'velocity (10⁷ cm/s)')); a.legend(frameon=False); fmt(*ax); ax[0].set_xticks([0, 2.2]); ax[0].set_xticklabels(['Γ', 'L']); out(fig, 't2-13-vadi'); j = np.argmax(v); print('Et', E[j], 'vp', v[j], [(e, float(hiz(e)[0][0]), float(hiz(e)[1][0])) for e in (1e3, 3e3, 5e3, 1e4, 2e4)])
    print('sicaklik', [(t, float(max(hiz(E, t, 8500*(300/t))[0])), float(E[np.argmax(hiz(E, t, 8500*(300/t))[0])])) for t in (300, 400, 500)])
    print('fr', 1/(2*np.pi*30*.5e-12)*np.sqrt(30/1 - 1)/1e9, 'kazanc', [1/(1 - r) for r in (.5, .8, .9)], 'oda', 94*np.exp(-.31/.02585))
