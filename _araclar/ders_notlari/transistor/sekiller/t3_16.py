"""T3-16 şekilleri: katkı profili ve doğrusallık, yüzey yükü ve delinme."""
from t3_15 import *

y = np.linspace(0, H, 4001); dy = y[1] - y[0]


def profil(N):
    """N(y) (cm⁻³) için: VG dizisi, akım (A/mm), gm (S/mm), w. Akım = q vs ∫_w^H N dy."""
    Q = q0*np.r_[0, np.cumsum((N[1:] + N[:-1])/2)*dy]; V = q0/EPS*np.r_[0, np.cumsum((N[1:]*y[1:] + N[:-1]*y[:-1])/2)*dy]; g = np.linspace(VBI - V[-1], 0, 400); w = np.interp(VBI - g, V, y); I = .1*VS*(Q[-1] - np.interp(w, y, Q)); return g, I, .1*EPS*VS/np.maximum(w, 1e-7), w


def ayar(b):
    """Biçimi aynı kısılma gerilimine ölçekler."""
    return b*VPO/(q0/EPS*np.sum(b*y)*dy)


if __name__ == '__main__':
    B = {T('düzgün', 'uniform'): (ayar(np.ones_like(y)), GR), T('kuvvet yasası ($y^3$)', 'power law ($y^3$)'): (ayar((y/H)**3 + .02), MOR), T('ince tabaka', 'thin sheet'): (ayar(np.exp(-((y - .93*H)/(.03*H))**2) + .01), COB)}
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4))
    for k, (N, c) in B.items():
        g, I, gm, w = profil(N); ax[0].plot(y*1e7, N, color=c, lw=2.2, label=k); ax[1].plot(g, gm*1e3, color=c, lw=2.2); ip = np.argmin(abs(g + 1.2)); u = -1.2 + .8*np.cos(np.linspace(0, 2*np.pi, 512, endpoint=False)); F = abs(np.fft.rfft(np.interp(u, g, I)))*2/512; print(k, 'Imax', I[-1], 'gm 0/-1.2/-2', [float(np.interp(z, g, gm)*1e3) for z in (0, -1.2, -2)], 'HD2 HD3 dBc', 20*np.log10(F[2]/F[1]), 20*np.log10(F[3]/F[1]), 'w', np.interp([-2, 0], g, w)*1e7)
    ax[0].set_yscale('log'); ax[0].set_ylim(1e15, 3e18); ax[0].legend(frameon=False, fontsize=10); ax[0].set_xlabel(T('yüzeyden derinlik (nm)', 'depth from surface (nm)')); ax[0].set_ylabel(T('katkı (cm⁻³)', 'doping (cm⁻³)')); ax[1].set_xlabel('$V_{GS}$ (V)'); ax[1].set_ylabel('$g_m$ (mS/mm)'); ax[1].set_ylim(0, 160); fmt(*ax); out(fig, 't3-16-profil')
    fig, a = plt.subplots(figsize=(7.4, 3.9)); Ec = 400.
    for N, c, l in ((1.4e17, GR, T('yüzey yükü yok', 'no surface charge')), (.6e17, COB, T('yüzeyde eksi yük var', 'negative surface charge'))): s = q0*N/EPS*1e-4/1e3; x1 = Ec/s; a.fill([0, x1, 0], [Ec, 0, 0], color=c, alpha=.18, lw=0); a.plot([0, x1], [Ec, 0], color=c, lw=2.4, label=f'{l}: {round(Ec*x1/20)} V'); print(N, 'x um', x1, 'V', Ec*1e3*x1*1e-4/2)
    a.axhline(Ec, color=ACC, lw=1.2, ls=':'); a.text(.29, Ec - 24, T('delinme alanı', 'breakdown field'), color=ACC); a.set_xlabel(T('kapı kenarından savağa uzaklık (µm)', 'distance from gate edge to drain (µm)')); a.set_ylabel(T('alan (kV/cm)', 'field (kV/cm)')); a.legend(frameon=False, loc='center right'); a.set_ylim(0, 440); a.set_xlim(0, .48); fmt(a); out(fig, 't3-16-delinme')
    print('fT', [(L, VS/(2*np.pi*L*1e-4)/1e9, L*100) for L in (1, .5, .25, .1)])
