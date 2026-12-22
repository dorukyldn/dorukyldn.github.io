"""P1-03 şekilleri: PLL blokları ve faz bölgesi karşılığı, PD ve VCO eğrileri, faz izleme."""
from ortak import *
KPD, KV = 1., 2*np.pi*1e6                  # V/rad, rad/s/V ; LF = 1 -> K = 2 pi 1 MHz


def track(phi_in, t, K=KPD*KV):
    """dphi_out/dt = K (phi_in - phi_out), adım adım kesin çözüm (parça parça sabit giriş)."""
    y = np.zeros_like(t); g = np.exp(-K*(t[1] - t[0]))
    for i in range(1, len(t)):
        y[i] = phi_in[i] + (y[i - 1] - phi_in[i])*g
    return y


if __name__ == '__main__':
    fig, a = canvas(9.4, 4.6, 100, 49)
    for x, t, w in ((22, T('faz hatası\nalgılayıcı (PD)', 'phase error\ndetector (PD)'), 20), (51, T('döngü\nsüzgeci (LF)', 'loop\nfilter (LF)'), 18), (79, 'VCO', 16)): box(a, x, 40, w, 10, t, fs=10)
    arr(a, (3, 42), (12, 42)); arr(a, (32, 40), (42, 40)); arr(a, (60, 40), (71, 40)); arr(a, (87, 40), (98, 40)); dot(a, 92, 40); arr(a, (92, 40), (92, 30), (8, 30), (8, 38), (12, 38))
    for x, y, t in ((4.5, 45, r'$V_{in}$'), (37, 43, r'$V_e$'), (65.5, 43, r'$V_c$'), (95, 43, r'$V_{out}$')): txt(a, x, y, t, fs=12)
    summ(a, 17, 14); arr(a, (3, 14), (14.6, 14), c=COB); box(a, 32, 14, 13, 8, r'$K_{PD}$', COB); box(a, 52, 14, 13, 8, r'$LF(s)$', COB); box(a, 74, 14, 15, 8, r'$K_{VCO}/s$', COB)
    for p in (((19.4, 14), (25.5, 14)), ((38.5, 14), (45.5, 14)), ((58.5, 14), (66.5, 14)), ((81.5, 14), (98, 14)), ((90, 14), (90, 3), (17, 3), (17, 11.6))): arr(a, *p, c=COB)
    dot(a, 90, 14, COB)
    for x, y, t in ((6, 17, r'$\phi_{in}$'), (22.5, 17, r'$\phi_e$'), (95, 17, r'$\phi_{out}$'), (19.5, 9, '−')): txt(a, x, y, t, COB, 12)
    txt(a, 50, 24.5, T('aynı döngü, faz değişkenleriyle', 'the same loop in phase variables'), GR); out(fig, 'p1-03-blok')
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6)); x = np.linspace(-1, 1, 50)
    a.plot(x, KPD*x, color=COB, lw=2.4); a.axhline(0, color=GR, lw=.8); a.axvline(0, color=GR, lw=.8); a.set_xlabel(T('faz hatası $\\phi_e$ (rad)', 'phase error $\\phi_e$ (rad)')); a.set_ylabel(r'$V_e$ (V)'); a.text(-.85, .6, T('eğim = $K_{PD}$', 'slope = $K_{PD}$'), fontsize=11)
    b.plot(x, 100 + x, color=ACC, lw=2.4); b.axvline(0, color=GR, lw=.8); b.plot([0], [100], 'o', color=BK); b.text(.08, 99.8, T('serbest frekans', 'free-running frequency'), fontsize=10.5); b.text(-.9, 100.55, T('eğim = $K_{VCO}$', 'slope = $K_{VCO}$'), fontsize=11); b.set_xlabel(r'$V_c$ (V)'); b.set_ylabel(r'$f_{out}$ (MHz)'); fmt(a, b); out(fig, 'p1-03-egri')
    t = np.arange(0, 12e-6, 1e-9); fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.5))
    st = (t > 1e-6)*1.; ax[0].set_title(T('faz basamağı', 'phase step'), fontsize=11)
    for q, (u, l, m) in enumerate(((st, '', 5), (np.sin(2*np.pi*1e5*t), T('100 kHz faz salınımı', '100 kHz phase modulation'), 12), (np.sin(2*np.pi*1e7*t), T('10 MHz faz salınımı', '10 MHz phase modulation'), .6))):
        y = track(u, t); s = t*1e6 < m if q else (t*1e6 < 4); tt = t*1e6; ax[q].plot(tt[s], u[s], color=GR, lw=1.6, label=T('giriş', 'input')); ax[q].plot(tt[s], y[s], color=ACC, lw=2.1, label=T('çıkış', 'output')); ax[q].set_xlabel(T('zaman (µs)', 'time (µs)'))
        if q: ax[q].set_title(l, fontsize=11); ax[q].set_ylim(-1.25, 1.25); print(q, 'genlik', abs(y[len(y)//2:]).max())
    ax[0].set_ylabel(T('faz (rad)', 'phase (rad)')); ax[0].legend(frameon=False, fontsize=10, loc='lower right'); fmt(*ax); out(fig, 'p1-03-izleme')
    if LANG == 'tr': print('bant Hz', KPD*KV/2/np.pi, 'teori', [1/np.hypot(1, f/1e6) for f in (1e5, 1e7)], '0,5 MHz fark -> hata rad', 2*np.pi*.5e6/(KPD*KV), 'tau', 1/(KPD*KV), 'yakinsama %1', 4.6/(KPD*KV))
