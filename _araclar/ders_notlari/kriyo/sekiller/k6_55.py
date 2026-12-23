from k6_54 import *


def tek(U, q, n=4): m = [I2]*n; m[q] = U; r = m[0]; [r := KR(r, x) for x in m[1:]]; return r


def den(U, c, t, n=4): p0, p1 = np.diag([1, 0]), np.diag([0, 1]); return tek(p0, c, n) + tek(p1, c, n) @ tek(U, t, n)


if __name__ == '__main__':
    s = np.zeros(16, complex); s[0] = 1
    for l, U in (('H0', tek(H, 0)), ('CX03', den(X, 0, 3)), ('CZ01', den(Zp, 0, 1)), ('X3', tek(X, 3)), ('S0Y2', tek(S, 0) @ tek(Y, 2))): s = U @ s; print(l, {format(i, '04b'): np.round(v, 3) for i, v in enumerate(s) if abs(v) > 1e-9})
    fig, a = canvas(9.6, 4.3, 112, 50); ys = (41, 30, 19, 8); hat(a, 12, 106, ys)
    for i, y in enumerate(ys): txt(a, 6, y, f'$q_{i}$ |0⟩', BK, 11.5)
    kapi(a, 22, 41, 'H'); cnot(a, 38, 41, 8); a.plot([54, 54], [41, 30], color=MOR, lw=1.6); a.plot(54, 41, 'o', color=MOR, ms=8); kapi(a, 54, 30, 'Z', MOR); kapi(a, 70, 8, 'X'); kapi(a, 84, 41, 'S'); kapi(a, 84, 19, 'Y')
    for i, x in enumerate((30, 46, 62, 77, 96)): a.plot([x, x], [3, 46], color=GR, lw=.9, ls=':'); txt(a, x, 48.3, f'$\\psi_{i+1}$', GR, 11)
    out(fig, 'k6-55-devre')
    d = np.arange(3, 32, 2); fig, a = plt.subplots(figsize=(8, 4.1)); pl = lambda p, d: .1*(p/1e-2)**((d + 1)/2)
    for p, c, l in ((5e-3, ACC, '0,5' if T(1, 0) == 1 else '0.5'), (2e-3, MOR, '0,2' if T(1, 0) == 1 else '0.2'), (1e-3, COB, '0,1' if T(1, 0) == 1 else '0.1')):
        a.semilogy(2*d**2 - 1, pl(p, d), 'o-', ms=4, color=c, lw=2, label=T(f'fiziksel hata %{l}', f'physical error {l}%')); k0 = next(x for x in range(3, 400, 2) if pl(p, x) <= 1.0001e-12); print(p, 'd', k0, 2*k0**2 - 1, '100 mantıksal', 100*(2*k0**2 - 1), 'µW', 1.5e6/(100*(2*k0**2 - 1)))
    a.axhline(1e-12, color=GR, lw=1.2, ls='--'); a.text(1250, 3e-12, T('hedef 10⁻¹²', 'target 10⁻¹²'), fontsize=10); fmt(a); a.set_ylim(1e-15, 1); a.set_yticks([1e-12, 1e-8, 1e-4, 1]); a.set_yticklabels(['10⁻¹²', '10⁻⁸', '10⁻⁴', '1']); a.set_xlabel(T('mantıksal kübit başına fiziksel kübit', 'physical qubits per logical qubit')); a.set_ylabel(T('mantıksal hata', 'logical error')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-55-hata')
