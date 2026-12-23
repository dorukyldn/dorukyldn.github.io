from k6_49 import *
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Zp = np.diag([1, -1]).astype(complex); H = (X + Zp)/np.sqrt(2); S = np.diag([1, 1j]); Tg = np.diag([1, np.exp(1j*np.pi/4)])
bloch = lambda v: np.real([v.conj() @ m @ v for m in (X, Y, Zp)])


def kure(a, x0, y0, r=10):
    a.add_patch(plt.Circle((x0, y0), r, fc='none', ec=GR, lw=1.4)); th = np.linspace(0, 2*np.pi, 100); a.plot(x0 + r*np.cos(th), y0 + .3*r*np.sin(th), color=GR, lw=.9, ls='--')
    a.plot([x0]*2, [y0 - r, y0 + r], color=GR, lw=.9); txt(a, x0, y0 + r + 2.4, '|0⟩', BK, 11); txt(a, x0, y0 - r - 2.4, '|1⟩', BK, 11)


def iz(x0, y0, p, r=10): p = np.atleast_2d(p); return x0 + r*(p[:, 1]*.95 - p[:, 0]*.42), y0 + r*(p[:, 2]*.96 - p[:, 0]*.24 - p[:, 1]*.0)


if __name__ == '__main__':
    fig, a = canvas(10.4, 4, 122, 42); v0 = np.array([1, 0], complex); vp = H @ v0
    for i, (U, n, v, l) in enumerate(((X, (1, 0, 0), v0, T('X: 0 ↔ 1', 'X: 0 ↔ 1')), (H, (1/np.sqrt(2), 0, 1/np.sqrt(2)), v0, T('H: üst üste binme', 'H: superposition')), (S, (0, 0, 1), vp, T('S: faz π/2', 'S: phase π/2')), (Tg, (0, 0, 1), vp, T('T: faz π/4', 'T: phase π/4')))):
        x0 = 15 + 30.5*i; kure(a, x0, 23); ang = {0: np.pi, 1: np.pi, 2: np.pi/2, 3: np.pi/4}[i]; G = n[0]*X + n[1]*Y + n[2]*Zp
        P = np.array([bloch((np.cos(q/2)*I2 - 1j*np.sin(q/2)*G) @ v) for q in np.linspace(0, ang, 60)]); x, y = iz(x0, 23, P); assert np.allclose(P[-1], bloch(U @ v))
        a.plot(x, y, color=MOR, lw=1.8, ls=':'); a.annotate('', (x[0], y[0]), (x0, 23), arrowprops=dict(arrowstyle='-|>', color=GR, lw=1.8)); a.annotate('', (x[-1], y[-1]), (x0, 23), arrowprops=dict(arrowstyle='-|>', color=COB, lw=2.4)); txt(a, x0, 3.5, l, BK, 11.5)
    out(fig, 'k6-50-bloch')
    e = np.geomspace(1e-4, .1, 200); inf = lambda e: 2/3*np.sin(np.pi*e/2)**2; fig, a = plt.subplots(figsize=(8, 4.1)); a.loglog(e*100, inf(e), color=COB, lw=2.4)
    for n in (6, 8, 10): d = .5/2**n; a.plot(d*100, inf(d), 'o', color=ACC, ms=7); a.annotate(T(f'{n} bit DAC', f'{n}-bit DAC'), (d*100, inf(d)), xytext=(9, -5), textcoords='offset points', fontsize=10.5); print(n, d, inf(d))
    print('%1', inf(.01), '1e-4 icin', 2/np.pi*np.arcsin(np.sqrt(1.5e-4))); a.axhline(1e-4, color=GR, ls='--', lw=1.2); a.text(.011, 1.4e-4, T('hedef hata 10⁻⁴', 'target error 10⁻⁴'), fontsize=10)
    fmt(a); a.set_ylim(1e-8, 1e-1); a.set_xticks([.01, .1, 1, 10]); a.set_xticklabels([dec(.01), dec(.1), '1', '10']); a.set_yticks([1e-8, 1e-6, 1e-4, 1e-2]); a.set_yticklabels(['10⁻⁸', '10⁻⁶', '10⁻⁴', '10⁻²']); a.set_xlabel(T('darbe genliği hatası (%)', 'pulse amplitude error (%)')); a.set_ylabel(T('kapı hatası', 'gate error')); out(fig, 'k6-50-genlik')
