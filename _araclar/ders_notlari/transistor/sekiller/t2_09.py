"""T2-09 şekilleri: varaktör C-V, harmonik üretimi (tek ve simetrik), gerilimle frekans ayarı."""
from t1_08 import *


def cj(V, Nd=1e17, phi=.8, A=10e-8, ep=12.9, W0=None):
    """Schottky eklem sığası (F), V < phi; A cm2."""
    return A*np.sqrt(1.602e-19*ep*8.854e-14*Nd/2/(phi - np.minimum(V, phi - .05)))


def harm(f, n=8, N=4096):
    """Bir dönemdeki f(t) dizisinin 1..n harmonik genlikleri (temel = 0 dB)."""
    a = abs(np.fft.rfft(f)[1:n + 1]); return 20*np.log10(np.maximum(a/a[0], 1e-6))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9)); V = np.linspace(-8, .6, 400); C = cj(V)*1e15; a = ax[0]; a.plot(V, C, color=COB, lw=2.3); a.set_ylabel(T('sığa (fF)', 'capacitance (fF)')); a = ax[1]; a.plot(V, 1e3/C, color=ACC, lw=2.3); a.set_ylabel(T('elastans 1/C (1/pF)', 'elastance 1/C (1/pF)')); [z.set_xlabel(T('gerilim (V)', 'voltage (V)')) for z in ax]; ax[1].annotate('', (-7.8, 20), (.5, 20), arrowprops=dict(arrowstyle='<|-|>', color=GR)); ax[1].text(-3.7, 25, T('kullanılabilir salınım', 'usable swing'), ha='center', color=GR); ax[1].set_ylim(0); ax[0].set_ylim(0); fmt(*ax); out(fig, 't2-09-cv'); print('C0', cj(0)*1e15, 'C-8', cj(-8)*1e15, 'oran', cj(0)/cj(-8))
    th = np.linspace(0, 2*np.pi, 4096, endpoint=False); q = np.cos(th); phi = .8
    # yük sürülür: V(q); tek diyot V ~ (q+..)^2, simetrik V ~ q|q|
    v1 = harm((1.05 + q)**2); v2 = harm(q*abs(q)); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.6), sharey=True); k = np.arange(1, 9)
    for a, v, l, c in ((ax[0], harm(cj(-4 + 4.2*np.cos(th))*np.sin(th)*4.2), T('Tek diyot', 'Single diode'), COB), (ax[1], harm(cj(-abs(4.2*np.cos(th)))*np.sin(th)*4.2), T('Simetrik yapı', 'Symmetric device'), ACC)): a.bar(k, np.maximum(v, -60) + 60, bottom=-60, color=c, width=.5); a.set_title(l, fontsize=11.5); a.set_xlabel(T('harmonik', 'harmonic')); a.set_xticks(k); print(l, v.round(1))
    ax[0].set_ylabel(T('akım (temele göre dB)', 'current (dB re fundamental)')); fmt(*ax); [a.set_xticks(k) for a in ax]; out(fig, 't2-09-harmonik')
    fig, a = plt.subplots(figsize=(7.6, 3.8)); Vr = np.linspace(0, 8, 200); L = 200e-12
    for r, c in ((0, COB), (1, ACC), (3, GR)): C0 = 100e-15; Ct = cj(-Vr)/cj(0)*C0 + r*C0; f = 1/(2*np.pi*np.sqrt(L*Ct))/1e9; f0 = f/f[0]; a.plot(Vr, f0, color=c, lw=2.3, label=T('sabit sığa = ', 'fixed capacitance = ') + (f'{r} × C₀' if r else '0')); print(r, 'ayar orani', f0[-1], 'ortaya gore %', 200*(f0[-1] - 1)/(f0[-1] + 1))
    a.set_xlabel(T('ters gerilim (V)', 'reverse voltage (V)')); a.set_ylabel(T('frekans / başlangıç frekansı', 'frequency / starting frequency')); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 't2-09-ayar')
    for R, C in ((5, 10e-15), (10, 20e-15)): print('fc THz', 1/(2*np.pi*R*C)/1e12, 'Q 100 GHz', 1/(2*np.pi*R*C)/1e11)
