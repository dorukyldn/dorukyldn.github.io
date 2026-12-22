"""P4-28 şekilleri: en düz faz payı tasarımı. tasar(): fu ve PM'den R verilince C1, C2, ICP."""
from ortak import *


def tasar(fu, PM, R, KV, N): t = np.tan(np.radians(PM)); kc = 2*(t*t + t*np.sqrt(1 + t*t)); wu = 2*np.pi*fu; wz = wu/np.sqrt(1 + kc); wp = wu*np.sqrt(1 + kc); C1 = 1/(wz*R); C2 = C1/kc; I = 2*np.pi*C2*N/(2*np.pi*KV)*wu**2*np.sqrt((wp**2 + wu**2)/(wz**2 + wu**2)); return kc, C1, C2, I


def Lg(f, R, C1, C2, I, KV, N): s = 2j*np.pi*f; z = R + 1/(s*C1); z = z/(1 + z*s*C2); return I*z*KV/s/N


def pmf(p, kI=1.):
    f = np.logspace(3, 8, 40001); h = Lg(f, *p)*kI; i = np.argmin(abs(np.log(abs(h)))); return f[i], (180 + np.degrees(np.angle(h[i]))) % 360


if __name__ == '__main__':
    R, KV, N, fu = 2e3, 1e9, 64, 500e3
    for P in (45, 50, 55, 60, 65, 70): kc, C1, C2, I = tasar(fu, P, R, KV, N); print(P, 'Kc', kc, 'fz kHz', fu/np.sqrt(1 + kc)/1e3, 'fp3 MHz', fu*np.sqrt(1 + kc)/1e6, 'C1 pF', C1*1e12, 'C2', C2*1e12, 'ICP uA', I*1e6, 'kontrol', pmf((R, C1, C2, I, KV, N)))
    P = np.linspace(20, 80, 200); t = np.tan(np.radians(P)); kc = 2*(t*t + t*np.sqrt(1 + t*t)); fig, a = plt.subplots(figsize=(7.8, 3.7)); a.semilogy(P, kc, color=COB, lw=2.3); a.set_xlabel(T('faz payı (°)', 'phase margin (°)')); a.set_ylabel('$K_c = C_1/C_2$'); a.plot([60], [2*(3 + 2*np.sqrt(3))], 'o', color=ACC, ms=7); a.text(58.5, 15, dec(round(2*(3 + 2*np.sqrt(3)), 1)), color=ACC, ha='right', fontsize=11); fmt(a); out(fig, 'p4-28-kc')
    kc, C1, C2, I = tasar(fu, 60, R, KV, N); p = (R, C1, C2, I, KV, N); C2b = C1/6; f0 = np.logspace(4, 7.5, 500)
    # aynı faz payı, tepe dışında: aynı fz/fu oranı büyütülür, fp3 geniş
    fzb = fu/np.tan(np.radians(65)); C1b = 1/(2*np.pi*fzb*R); wpb = 2*np.pi*fu/np.tan(np.radians(5)); C2b = C1b/(wpb*R*C1b - 1); Ib = 1/abs(Lg(fu, R, C1b, C2b, 1., KV, N)); q = (R, C1b, C2b, Ib, KV, N); print('tepe disi', C1b*1e12, C2b*1e12, Ib*1e6, pmf(q))
    fig, a = plt.subplots(figsize=(8.2, 3.9)); k = np.linspace(.3, 3, 120)
    for v, c, l in ((p, COB, T('$f_u$ tepede', '$f_u$ at the peak')), (q, ACC, T('$f_u$ yamaçta', '$f_u$ on the slope'))): a.plot(k, [pmf(v, x)[1] for x in k], color=c, lw=2.2, label=l); print([round(pmf(v, x)[1], 1) for x in (.5, .7, 1, 1.4, 2)])
    a.axvline(1, color=GR, ls='--', lw=1); a.set_xlabel(T('döngü kazancı / tasarım değeri', 'loop gain / design value')); a.set_ylabel(T('faz payı (°)', 'phase margin (°)')); a.legend(frameon=False); fmt(a); out(fig, 'p4-28-duyarlilik')
    fig, a = plt.subplots(figsize=(8.2, 3.9)); a.semilogx(f0, 180 + np.degrees(np.unwrap(np.angle(Lg(f0, *p)))) - 360*(np.angle(Lg(f0[0], *p)) > 0), color=COB, lw=2.3); a.axvline(fu, color=GR, ls='--', lw=1); a.axvline(fu/np.sqrt(1 + kc), color=GR, ls=':'); a.axvline(fu*np.sqrt(1 + kc), color=GR, ls=':'); a.set_ylim(0, 72)
    for x, s in ((fu, '$f_u$'), (fu/np.sqrt(1 + kc), '$f_z$'), (fu*np.sqrt(1 + kc), '$f_{p3}$')): a.text(x*1.05, 66, s)
    a.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); a.set_ylabel(T('−180°\'den uzaklık (°)', 'distance from −180° (°)')); fmt(a); out(fig, 'p4-28-tepe')
