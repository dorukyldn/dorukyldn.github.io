"""Q2-23 şekilleri: Josephson akımı ve endüktansı, dirençli eklemin akım-gerilim eğrisi ve dalga biçimi."""
from q2_22 import *


def eklem(i, n=60000, dt=.01):
    """Aşırı sönümlü eklem: dφ/dτ = i − sin φ (Runge–Kutta 2)."""
    p = 0.; o = np.empty(n)
    for q in range(n): k = i - np.sin(p); k2 = i - np.sin(p + dt*k/2); p += dt*k2; o[q] = k2
    return o


if __name__ == '__main__':
    p = np.linspace(-np.pi, np.pi, 601); fig, ax = plt.subplots(1, 2, figsize=(10, 3.8)); ax[0].plot(p/np.pi, np.sin(p), color=COB, lw=2.6); ax[0].set_ylabel(r'$I/I_c$'); q = p[abs(p) < 1.45]; ax[1].plot(q/np.pi, 1/np.cos(q), color=ACC, lw=2.6); ax[1].set_ylim(0, 6); ax[1].set_ylabel(r'$L_J(\varphi)/L_J(0)$')
    for a in ax: a.set_xlabel(r'$\varphi/\pi$')
    fmt(*ax); out(fig, 'q2-23-eklem')
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw=dict(width_ratios=(1, 1.25))); I = np.linspace(-2, 2, 801); V = np.sign(I)*np.sqrt(np.maximum(I*I - 1, 0)); a = ax[0]; a.plot(I, I, color=GR, lw=1.3, ls='--'); a.plot(I, V, color=COB, lw=2.6); a.set_xlabel(r'$I/I_c$'); a.set_ylabel(r'$V/I_cR$')
    for i, c in ((1.05, ACC), (2., COB)): v = eklem(i, 20000); print(i, 'ort', eklem(i)[10000:].mean(), np.sqrt(i*i - 1)); ax[1].plot(np.arange(4000)*.01, v[8000:12000], color=c, lw=2.2, label=f'I = {dec(i) if callable(dec) else i} $I_c$')
    ax[1].set_ylim(0, 3.9); ax[1].legend(frameon=False, ncol=2, loc='upper center'); ax[1].set_xlabel(T('süre (birimsiz)', 'time (dimensionless)')); ax[1].set_ylabel(r'$V/I_cR$'); ax[1].margins(x=0); fmt(*ax); out(fig, 'q2-23-gerilim')
    print('F0', F0_, 'K_J MHz/uV', 1/F0_/1e12, '10x10um uT', F0_/1e-10*1e6, 'Dünya 50uT', 50e-6*1e-10/F0_)
    for i in (30e-9, 1e-6): print(i, 'L_J nH', F0_/2/np.pi/i*1e9, 'E_J GHz', F0_*i/2/np.pi/h/1e9)
    print('6 GHz V uV', 6e9*F0_*1e6, '88 GHz', 88e9*F0_*1e6)
