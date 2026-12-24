"""T5-34 şekilleri: gm ve ikinci türevi, eşikleri kaydırılmış dört aygıt; üçüncü derece kesişme."""
from t5_33 import *


def akim(V, Vt=-3., s=.18, g=.45, k=.085):
    """Yumuşak açılan, gm'si yukarıda düşen HEMT (A/mm)."""
    x = s*np.log1p(np.exp((V - Vt)/s)); return g*x/(1 + k*x**1.6)


def turev(V, I):
    g = np.gradient(I, V); return g, np.gradient(np.gradient(g, V), V)


if __name__ == '__main__':
    V = np.linspace(-6, 3, 9001); I1 = akim(V); d = np.array([0, .75, 1.5, 2.25]); mm = (V > -2.6) & (V < -.2); w = np.linalg.lstsq(np.array([turev(V, akim(V, -3 + b))[0][mm] for b in d]).T, np.ones(mm.sum()), rcond=None)[0]; print('en paylari', w/w.sum()); I4 = sum(a*akim(V, -3 + b) for a, b in zip(w/w.sum(), d)); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); R = {}
    for I, c, l in ((I1, ACC, T('tek eşik', 'one threshold')), (I4, COB, T('dört eşik', 'four thresholds'))):
        g, g2 = turev(V, I); ax[0].plot(V, g, color=c, lw=2.4, label=l); ax[1].plot(V, g2, color=c, lw=2.2); R[l] = (g, g2); m = (V > -2.4) & (V < -.4); print(l, 'gm tepe', g.max(), '%10 icinde genislik', (g > .9*g.max()).sum()*(V[1] - V[0]), '|gm2| ort', abs(g2[m]).mean(), 'tepe', abs(g2[V < 1]).max())
        for q in (-2.25, -1.75, -1.25, -.75): i = np.argmin(abs(V - q)); print('  Vg', q, 'gm', round(g[i], 3), 'gm2', round(g2[i], 4), 'A_IP3 V', round(float(np.sqrt(8*g[i]/abs(g2[i]))), 2))
    ax[0].legend(frameon=False, loc='lower center'); ax[1].axhline(0, color=GR, lw=.8); ax[1].set_ylim(-1.9, 1.7); [a.set_xlabel('$V_{GS}$ (V)') for a in ax]; [a.set_xlim(-5, 1.5) for a in ax]; ax[0].set_ylabel('$g_m$ (S/mm)'); ax[1].set_ylabel("$g_m''$ (S/V²mm)"); fmt(*ax); out(fig, 't5-34-gm')
    fig, a = plt.subplots(figsize=(7.4, 4.2)); p = np.linspace(-10, 34, 200); G = 12.; IP = 28.; a1 = 1.; a3 = -1/10**(IP/10)*1.; A2 = 10**(p/10); f = p + G + 20*np.log10(np.clip(1 - .145/10**((IP - 9.6)/10)*0 - A2/10**(IP/10), 1e-3, None)); a.plot(p, p + G, color=GR, lw=1.3, ls='--'); a.plot(p, 3*p - 2*IP + G, color=GR, lw=1.3, ls='--'); m = p < 21; a.plot(p[m], f[m], color=COB, lw=2.6); a.plot(p[p < 19], (3*p - 2*IP + G)[p < 19], color=ACC, lw=2.6); a.plot(IP, IP + G, 'o', color=BK); a.text(IP - 1, IP + G + 1, 'IP3', ha='right'); a.text(-9.5, 17, T('ana işaret, eğim 1', 'main signal, slope 1'), color=COB); a.text(11, -22, T('IM3, eğim 3', 'IM3, slope 3'), color=ACC); i = np.argmin(abs(p - (IP - 9.6))); a.plot(p[i], p[i] + G - 1, 's', color=BK, ms=6); a.text(p[i] - 1, p[i] + G + 1.4, 'P1dB', ha='right'); a.set_ylim(-45, 48); a.set_xlabel(T('giriş (dBm)', 'input (dBm)')); a.set_ylabel(T('çıkış (dBm)', 'output (dBm)')); fmt(a); out(fig, 't5-34-ip3')
    th = np.linspace(0, 2*np.pi, 400, endpoint=False)
    for n, I in (('tek', I1), ('dort', I4)): print(n, [(A, round(20*np.log10(2*np.mean(np.interp(-1.25 + A*np.cos(th), V, I)*np.cos(th))/A/np.interp(-1.25, V, turev(V, I)[0])), 2)) for A in (.3, .6, 1.2, 1.8, 2.2)], [(A, round(20*np.log10(abs(2*np.mean(np.interp(-1.25 + A*np.cos(th), V, I)*np.cos(3*th)))/abs(2*np.mean(np.interp(-1.25 + A*np.cos(th), V, I)*np.cos(th)))), 1)) for A in (.3, .6, 1.2, 1.8, 2.2)])
