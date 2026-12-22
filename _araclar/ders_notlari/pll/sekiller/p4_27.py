"""P4-27 şekilleri: C2'nin dalgalanmaya, çıkıntıya ve faz payına etkisi. Örnek: fR 10 MHz, N 64, KVCO 1 GHz/V, ICP 100 uA, R 2k, C1 640 pF, sızıntı 10 nA."""
from ortak import *
FR, N, KV, I, R, C1, IL = 10e6, 64, 1e9, 100e-6, 2e3, 640e-12, 10e-9


def Z(f, C2): s = 2j*np.pi*f; z = R + 1/(s*C1); return z/(1 + z*s*C2)


def L(f, C2): return I/(2*np.pi)*Z(f, C2)*2*np.pi*KV/(2j*np.pi*f)/N


def pm(C2): f = np.logspace(3, 7.5, 20001); h = abs(L(f, C2)); i = np.argmin(abs(np.log(h))); return f[i], 180 + np.degrees(np.angle(L(f[i], C2)))


def spur(C2, k=1): return 20*np.log10(KV*2*IL*abs(Z(k*FR, C2))/(2*k*FR))


def dalga(C2, tau=5e-9, T_=60e-9, h=1e-11):
    n = int(T_/h); v1 = v = 0.; Y = np.zeros(n)
    for i in range(n):
        ic = I*(5e-9 <= i*h < 5e-9 + tau)
        if C2: ir = (v - v1)/R; v += (ic - ir)/C2*h; v1 += ir/C1*h
        else: v1 += ic/C1*h; v = v1 + ic*R
        Y[i] = v
    return np.arange(n)*h, Y


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8, 3.8))
    for C, c in ((0, GR), (20e-12, ACC), (42.7e-12, COB)): t, y = dalga(C); a.plot(t*1e9, y*1e3, color=c, lw=2.1, label='$C_2$ = ' + dec(round(C*1e12)) + ' pF'); print('tepe mV', C, y.max()*1e3, y[-1]*1e3)
    a.set_xlabel(T('zaman (ns)', 'time (ns)')); a.set_ylabel(r'$\Delta V_c$ (mV)'); a.legend(frameon=False); fmt(a); out(fig, 'p4-27-dalga')
    C = np.logspace(-13, np.log10(C1), 60); fig, ax = plt.subplots(1, 2, figsize=(9, 3.7)); ax[0].semilogx(C/C1, [spur(c) for c in C], color=ACC, lw=2.2); ax[1].semilogx(C/C1, [pm(c)[1] for c in C], color=COB, lw=2.2); ax[0].set_ylabel(T('referans çıkıntısı (dBc)', 'reference spur (dBc)')); ax[1].set_ylabel(T('faz payı (°)', 'phase margin (°)'))
    for a in ax: a.set_xlabel('$C_2/C_1$'); a.axvline(1/15, color=GR, ls='--', lw=1)
    fmt(*ax); out(fig, 'p4-27-takas')
    f = np.logspace(3.5, 8, 600); fig, ax = plt.subplots(2, 1, figsize=(8.2, 5.2), sharex=True)
    for C, c in ((0, GR), (42.7e-12, COB), (320e-12, ACC)): fu, p = pm(C); ax[0].semilogx(f, 20*np.log10(abs(L(f, C))), color=c, lw=2, label='$C_2$ = ' + dec(round(C*1e12)) + ' pF'); ax[1].semilogx(f, np.degrees(np.angle(L(f, C))) - 360*(np.angle(L(f, C)) > 0), color=c, lw=2); ax[1].plot([fu], [p - 180], 'o', color=c, ms=7)
    ax[0].axhline(0, color=BK, lw=.8); ax[0].legend(frameon=False); ax[0].set_ylabel('$|L|$ (dB)'); ax[1].set_ylabel(T('faz (°)', 'phase (°)')); ax[1].set_yticks([-180, -150, -120, -90]); ax[1].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); fmt(*ax); out(fig, 'p4-27-bode')
    print('fz', 1/(2*np.pi*R*C1), 'dt sizinti ps', IL/I/FR*1e12, 'faz derece', 360*IL/I)
    for c in (0, 10e-12, 20e-12, 42.7e-12, 100e-12, 320e-12): print(c*1e12, 'fu kHz, PM', pm(c)[0]/1e3, pm(c)[1], 'spur', spur(c), spur(c, 2), 'fp3 MHz', (C1 + c)/(2*np.pi*R*C1*c)/1e6 if c else 0)
