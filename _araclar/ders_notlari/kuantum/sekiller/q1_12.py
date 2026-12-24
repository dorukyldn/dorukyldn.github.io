"""Q1-12 şekilleri: duran dalgada E ve B, sayı dağılımları, faz düzleminde eşevreli durum. Yardımcı: kaydir()."""
from q1_11 import *
from math import lgamma


def usm(A):
    """Karesel A için üstel (ölçekle ve karele)."""
    s = max(0, int(np.ceil(np.log2(np.linalg.norm(A, 1) + 1e-300))) + 1); X = A/2**s; R = np.eye(len(A), dtype=complex); K = R.copy()
    for k in range(1, 20): K = K @ X/k; R = R + K
    for _ in range(s): R = R @ R
    return R


def yok(N): return np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex)


def kaydir(al, N): a = yok(N); return usm(al*a.conj().T - np.conj(al)*a)


if __name__ == '__main__':
    z = np.linspace(0, 1, 400); fig, ax = plt.subplots(1, 2, figsize=(10, 3.7), gridspec_kw=dict(width_ratios=(1.35, 1))); a = ax[0]
    a.plot(z, np.sin(2*np.pi*z), color=COB, lw=2.5, label=T('elektrik alan', 'electric field')); a.plot(z, np.cos(2*np.pi*z), color=ACC, lw=2.5, label=T('manyetik alan', 'magnetic field')); [a.axvline(x, color=BK, lw=5) for x in (0, 1)]; a.set_ylim(-1.15, 1.5); a.set_xlabel('z / L'); a.set_yticks([-1, 0, 1]); a.legend(frameon=False, ncol=2, loc='upper center', fontsize=10.5)
    t = np.linspace(0, 1, 300); b = ax[1]; b.plot(t, np.cos(2*np.pi*t)**2, color=COB, lw=2.5); b.plot(t, np.sin(2*np.pi*t)**2, color=ACC, lw=2.5); b.axhline(1, color=GR, lw=1.3, ls='--'); b.set_ylim(0, 1.15); b.margins(x=0); b.set_xlabel(T('zaman / periyot', 'time / period')); b.set_ylabel(T('enerji payı', 'share of energy')); fmt(*ax); out(fig, 'q1-12-duran')
    n = np.arange(0, 16); m = 4.; fig, ax = plt.subplots(1, 3, figsize=(10, 3.4)); po = np.exp(-m + n*np.log(m) - [lgamma(i + 1) for i in n])
    for a, y, s, c in zip(ax, ((n == 4)*1., po, m**n/(1 + m)**(n + 1)), (T('sayı durumu', 'number state'), T('eşevreli durum', 'coherent state'), T('ısıl durum', 'thermal state')), (GR, COB, ACC)): a.bar(n, y, color=c, width=.8); a.set_title(s, fontsize=12); a.set_xlabel('n')
    ax[0].set_ylabel(T('olasılık', 'probability')); fmt(*ax); out(fig, 'q1-12-dagilim')
    N = 60; D = kaydir(2, N); v = D[:, 0]; print('poisson farkı', abs(abs(v[:16])**2 - po).max(), 'P0', abs(v[0])**2); A = yok(N); x = A + A.conj().T; e = lambda O: (v.conj() @ O @ v).real; print('<x>/q0', e(x), 'dx/q0', np.sqrt(e(x @ x) - e(x)**2), 'dn', np.sqrt(e(np.diag(np.arange(N)**2.)) - e(np.diag(np.arange(N)*1.))**2)); print('D†aD-a-al', abs((D.conj().T @ A @ D - A - 2*np.eye(N))[:20, :20]).max())
    print('n=100 V tepe uV', 2*10*W0*np.sqrt(hbar*Z0/2)*1e6, 'faz bel. derece n=4,100', np.degrees(1/4), np.degrees(1/20), 'örtüşme a=±1', np.exp(-4), '±2', np.exp(-16)); print('0 çıkma', np.exp(-4), 'isil std', np.sqrt(20), 'isil P0', .2)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw=dict(width_ratios=(1, 1.4))); a = ax[0]; w = np.linspace(0, 2*np.pi, 200)
    for q, c in ((0, GR), (4*np.exp(1j*.6), COB)): a.fill(np.real(q) + .5*np.cos(w), np.imag(q) + .5*np.sin(w), fc=c, alpha=.35, ec=c); arr(a, (0, 0), (np.real(q), np.imag(q)), c=c, lw=1.8) if q else None
    a.text(1.5, 1.55, r'$\alpha$', fontsize=15, color=COB); a.axhline(0, color=GR, lw=.8); a.axvline(0, color=GR, lw=.8); a.set_aspect('equal'); a.set_xlim(-1.2, 4.6); a.set_ylim(-1.2, 3.6); a.set_xlabel(T('gerçel kısım', 'real part')); a.set_ylabel(T('sanal kısım', 'imaginary part'))
    t = np.linspace(0, 2, 500); y = 8*np.cos(2*np.pi*t); b = ax[1]; b.fill_between(t, y - 1, y + 1, color=COB, alpha=.35, lw=0); b.plot(t, y, color=COB, lw=1.6); b.fill_between(t, -1, 1, color=GR, alpha=.35, lw=0); b.margins(x=0); b.set_xlabel(T('zaman / periyot', 'time / period')); b.set_ylabel(T('alan / sıfır nokta', 'field / zero point')); fmt(*ax); out(fig, 'q1-12-esevreli')
