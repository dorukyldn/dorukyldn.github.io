"""Q2-17 şekilleri: Cooper çifti kutusunun düzeyleri, yük kaymasının frekansa etkisi. Yardımcı: cpb()."""
from q2_16 import *


def cpb(Ec, Ej, ng, N=8):
    n = np.arange(-N, N + 1); H = np.diag(4*Ec*(n - ng)**2) - Ej/2*(np.eye(2*N + 1, k=1) + np.eye(2*N + 1, k=-1)); return np.linalg.eigvalsh(H)


if __name__ == '__main__':
    Ec, Ej = 100e-6*qe/h/1e9, 20e-6*qe/h/1e9; print('Ec, Ej GHz', Ec, Ej, 'C fF', qe**2/2/(100e-6*qe)*1e15, 'Ec K', 100e-6*qe/kB)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4)); g = np.linspace(-.2, 1.2, 561); E = np.array([cpb(Ec, Ej, x)[:3] for x in g])/(4*Ec); a = ax[0]
    for n in (-1, 0, 1, 2): a.plot(g, (n - g)**2, color=GR, lw=1.1, ls='--')
    a.plot(g, E[:, 0], color=COB, lw=2.7); a.plot(g, E[:, 1], color=ACC, lw=2.7); a.set_ylim(-.05, 1.3); a.margins(x=0); a.set_xlabel(T('kapı yükü, $N_g$', 'gate charge, $N_g$')); a.set_ylabel(r'$E/4E_C$')
    d = np.linspace(-.05, .05, 401); f = np.array([np.diff(cpb(Ec, Ej, .5 + x)[:2])[0] for x in d]); y = np.sqrt(Ej**2 + (8*Ec*d)**2); b = ax[1]; b.plot(d, f, color=COB, lw=2.7); b.set_ylim(0, 12); b.margins(x=0); b.set_xlabel(T('yük kayması, $N_g - 0{,}5$', 'charge offset, $N_g - 0.5$')); b.set_ylabel(T('geçiş frekansı (GHz)', 'transition frequency (GHz)')); fmt(*ax); b.set_xticks([-.04, -.02, 0, .02, .04]); out(fig, 'q2-17-kutu')
    print('iki düzey hatası GHz', abs(f - y).max())
    for x in (0, .001, .01, .05): print(x, 'f', np.diff(cpb(Ec, Ej, .5 + x)[:2])[0], '2dz', np.sqrt(Ej**2 + (8*Ec*x)**2))
    e = cpb(Ec, Ej, .5); print('f01,f12', e[1] - e[0], e[2] - e[1])
    for t in (.02, .05, .1): print(t, 'K uyarılmış pay', 1/(1 + np.exp(h*Ej*1e9/kB/t)))
    fig, a = plt.subplots(figsize=(8.8, 3.6)); x = np.linspace(-3, 3, 700); X, Y = np.meshgrid(x, np.linspace(-1.6, 1.6, 380)); w, s, t = .5, .35, .06; a.axis('off'); a.set_aspect('equal'); a.set_xlim(-3.1, 3.1); a.set_ylim(-1.3, 1.5)
    a.add_patch(plt.Rectangle((-3, -1.1), 6, 1.1, fc=GR, alpha=.22, ec='none')); a.text(0, -1.0, T('yalıtkan taban', 'insulating substrate'), ha='center', fontsize=12)
    for l, r, c in ((-3, -w - s, GR), (-w, w, COB), (w + s, 3, GR)): a.add_patch(plt.Rectangle((l, 0), r - l, .13, fc=c, ec='none'))
    for sg in (-1, 1):
        for i1, i2 in ((.42, .95), (.27, 1.16), (.1, 1.4)): p = np.linspace(0, np.pi, 60); cx, R = sg*(i1 + i2)/2, (i2 - i1)/2; a.plot(cx + R*np.cos(p), .13 + R*np.sin(p)*.9, color=ACC, lw=1.4); a.plot(cx + R*np.cos(p), -R*np.sin(p)*.9, color=ACC, lw=1.4, alpha=.8)
    a.text(0, 1.15, T('orta iletken', 'centre conductor'), ha='center', fontsize=12, color=COB); a.plot([0, 0], [.2, 1.05], color=COB, lw=.9); a.text(2.3, .25, T('toprak', 'ground'), ha='center', fontsize=12); a.text(-2.3, .25, T('toprak', 'ground'), ha='center', fontsize=12); a.text(-2.05, .95, T('elektrik alan', 'electric field'), ha='center', fontsize=12, color=ACC); out(fig, 'q2-17-cpw')
