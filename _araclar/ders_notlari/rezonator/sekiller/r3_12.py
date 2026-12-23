"""R3-12 şekilleri: bozulmuş ölçümden ideal daireye, çap düzeltmesi, kablo gecikmesi, yumuşatma ve tarama aralığı."""
from r3_11 import *


def daire(s):
    """Cebirsel en küçük kareler ile daire: merkez, yarıçap."""
    x, y = s.real, s.imag; c = np.linalg.lstsq(np.c_[x, y, np.ones(len(x))], x*x + y*y, rcond=None)[0]; m = (c[0] + 1j*c[1])/2; return m, np.sqrt(c[2] + abs(m)**2)


def uydur(f, s, p, it=25):
    """olcum() modeline Levenberg-Marquardt; değişkenler ölçeklenir."""
    sc = np.array([p[0]/p[1], p[1], p[2], 1, 1, 1]); q = np.zeros(6); p = np.array(p, float); lam = 1e-3
    F = lambda q: (lambda r: np.r_[r.real, r.imag])(olcum(f, p + q*sc) - s); r = F(q); e = r @ r
    for _ in range(it):
        J = np.stack([(F(q + h) - r)/1e-6 for h in np.eye(6)*1e-6], 1); A = J.T @ J; d = np.linalg.solve(A + lam*np.diag(np.diag(A)), -J.T @ r); n = F(q + d); en = n @ n
        if en < e:
            ok = e - en < 1e-9*e; q, r, e, lam = q + d, n, en, lam/5
            if ok: break
        else: lam *= 6
    return p + q*sc


def Qic(p): return 1/(1/p[1] - np.cos(p[3])/p[2])


def coz(f, s):
    """Beş adımlı daire çözümlemesi: gecikme -> daire -> faz -> normalleştirme -> çap düzeltmesi. Ara sonuçları da verir."""
    k = max(8, len(f)//12); ph = np.unwrap(np.angle(s)); u = lambda i: np.polyfit(f[i], ph[i], 1)[0]; t0 = -(u(slice(0, k)) + u(slice(-k, None)))/4/np.pi
    def res(t): z = s*np.exp(2j*np.pi*(f - f.mean())*t); m, r = daire(z); return np.mean((abs(z - m) - r)**2)/r**2
    w = abs(t0) + 2e-8
    for _ in range(9): g = np.linspace(t0 - w, t0 + w, 41); t0 = g[np.argmin([res(t) for t in g])]; w /= 6
    z = s*np.exp(2j*np.pi*(f - f.mean())*t0); m, r = daire(z); th = np.unwrap(np.angle(z - m)); i = np.argmax(abs(np.gradient(np.convolve(th, np.ones(15)/15, 'same')))[20:-20]) + 20
    b = [(th[0] + th[-1])/2, f[i], abs(f[-1] - f[0])]; best = None
    for ql in np.logspace(3.5, 6, 60):       # kaba arama, ardından ince
        for f0 in np.linspace(f[i] - 3e4, f[i] + 3e4, 31):
            y = 2*np.arctan(2*ql*(1 - f/f0)); d = th - y; e = np.var(d)
            if best is None or e < best[0]: best = (e, ql, f0, d.mean())
    _, ql, f0, t = best; P = m + r*np.exp(1j*(t + np.pi)); n = z/P; D = 2*r/abs(P); phi = np.angle(1 - m/P); p = uydur(f, n, (f0, ql, ql/D, phi, 1, 0)); return t0, z, m, r, P, n, p


if __name__ == '__main__':
    # 1) adım adım
    rs = np.random.default_rng(5); QL, Qa, ph = 7e4, 1e5, -.6; Qi = 1/(1/QL - np.cos(ph)/Qa); al = 1.1; f = F0 + np.linspace(-1, 1, 801)*1.2e6
    R = olcum(f, (F0, QL, Qa, ph, .1*np.cos(al), .1*np.sin(al)), 9e-8, .0012, rs); t0, z, m, r, P, n, p = coz(f, R); print('gerçek Qi', Qi, 'bulunan', Qic(p), 'tau', t0, 'QL', p[1], 'Qc', p[2]/np.cos(p[3]), 'phi', p[3], 'f0', p[0] - F0)
    c = 1 + (n/(p[4] + 1j*p[5]) - 1)*np.exp(-1j*p[3])*np.cos(p[3]); fig, ax = plt.subplots(1, 4, figsize=(11, 3.3)); w = np.exp(1j*np.linspace(0, 2*np.pi, 300))
    N = (T('1. ham veri', '1. raw data'), T('2. gecikme çıktı', '2. delay removed'), T('3. döndür, ölçekle', '3. rotate, scale'), T('4. çap düzeltmesi', '4. diameter correction'))
    for a, s, t, L in zip(ax, (R, z, n, c), N, (.13, .13, 1.3, 1.3)): a.plot(s.real, s.imag, '.', color=COB, ms=3); a.set_title(t, fontsize=11); a.set_aspect('equal'); a.set_xlim(*((-.04, .13) if L < 1 else (-.1, 1.2))); a.set_ylim(*((-.04, .13) if L < 1 else (-.65, .65))); a.axhline(0, color=GR, lw=.6); a.axvline(0, color=GR, lw=.6); a.set_xticks([0, L/1.3]); a.set_yticks([0, .1] if L < 1 else [-.5, 0, .5])
    ax[1].plot((m + r*w).real, (m + r*w).imag, color=ACC, lw=1.3); ax[1].plot([P.real], [P.imag], 'o', color=ACC, ms=7); [a.plot([1], [0], 'o', color=ACC, ms=7) for a in ax[2:]]; d = QL*np.cos(ph)/Qa; ax[3].plot((1 - d/2 + d/2*w).real, (d/2*w).imag, color=ACC, lw=1.3); fmt(*ax); out(fig, 'r3-12-adim')

    # 2) çap düzeltmesi olmadan
    fig, a = plt.subplots(figsize=(8.4, 4)); k = np.logspace(-1.5, 2, 500)
    for ph, c in ((.2, GR), (.4, COB), (.6, ACC)):
        v = 1/(1/k + 1 - 1/np.cos(ph)); lim = 1/(1/np.cos(ph) - 1); v = np.where((v > 0), v, np.nan); a.loglog(k, v/k, color=c, lw=2.2, label=f'φ = {dec(ph)} rad'); print('phi', ph, 'sonsuz Qi/Qc', lim, 'Qi/Qc=1:', 1/(2 - 1/np.cos(ph)), '3:', 1/(1/3 + 1 - 1/np.cos(ph))/3)
    a.axhline(1, color=BK, lw=1, ls='--'); a.set_ylim(.8, 20); a.set_xlabel(T('gerçek $Q_i / Q_c$', 'true $Q_i / Q_c$')); a.set_ylabel(T('bulunan $Q_i$ / gerçek $Q_i$', 'extracted $Q_i$ / true $Q_i$')); a.margins(x=0); a.set_yticks([1, 2, 5, 10, 20]); a.yaxis.set_major_formatter(FMT); a.yaxis.set_minor_formatter(lambda *_: ''); a.legend(frameon=False); fmt(a); out(fig, 'r3-12-cap')

    # 3) kablo gecikmesi
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.6)); g = F0 + np.linspace(-10e6, 10e6, 6001)
    for a, t in zip(ax, (0, 10e-9, 50e-9)): s = olcum(g, (F0, 6e3, 8e3, 0, 1, 0), t); a.plot(s.real, s.imag, color=COB, lw=1.8); a.set_aspect('equal'); a.set_xlim(-1.15, 1.15); a.set_ylim(-1.15, 1.15); a.set_xticks([-1, 0, 1]); a.set_yticks([-1, 0, 1]); a.set_title(T(f'gecikme {t*1e9:.0f} ns', f'delay {t*1e9:.0f} ns'), fontsize=11.5); a.axhline(0, color=GR, lw=.6); a.axvline(0, color=GR, lw=.6); a.set_xlabel(T('gerçel', 'real'))
    ax[0].set_ylabel(T('sanal', 'imaginary')); fmt(*ax); out(fig, 'r3-12-gecikme'); print('hız/c', 1.7/10e-9/3e8, 8.7/50e-9/3e8, 'tur', 20e6*50e-9)

    # 4) yumuşatma ve aralık: rastgele denemeler
    Qi, Qc = 7e5, 1e5; QL = 1/(1/Qi + 1/Qc); bw = F0/QL; tr = (F0, QL, Qc, 0, 1, 0); M = 150
    def dene(x, gur, yum=0):
        o = []
        for _ in range(M):
            s = olcum(F0 + x*bw, tr, 0, gur, rs)
            if yum:
                h = np.exp(-.5*(np.arange(-4*yum, 4*yum + 1)/yum)**2); h /= h.sum(); N = len(h)//2; s = np.convolve(np.r_[np.full(N, s[:5].mean()), s, np.full(N, s[-5:].mean())], h, 'valid')
            o.append(1/Qic(uydur(F0 + x*bw, s, tr)))
        o = np.array(o)*Qi; return np.median(o), np.percentile(o, 16), np.percentile(o, 84)
    x = np.linspace(-5, 5, 201); Y = [0, 1, 2, 4, 6, 8]; A = np.array([dene(x, .04, y) for y in Y]); S = [3, 5, 10, 20, 40, 80]
    U = np.array([dene(np.linspace(-s/2, s/2, 201), .04) for s in S]); H = np.array([dene(np.tan(np.linspace(-1, 1, 201)*np.arctan(s))/2, .04) for s in S])
    fig, ax = plt.subplots(1, 2, figsize=(10, 4)); ax[0].errorbar(np.array(Y)*10/200, A[:, 0], [A[:, 0] - A[:, 1], A[:, 2] - A[:, 0]], fmt='o-', color=COB, lw=2, capsize=4); ax[0].set_xlabel(T('süzgeç genişliği (bant genişliğine oranı)', 'filter width (fraction of the linewidth)'))
    for V, c, n, o in ((U, ACC, T('eşit aralıklı', 'equally spaced'), 1), (H, COB, T('eşit fazlı', 'equal phase'), 1.07)): ax[1].errorbar(np.array(S)*o, V[:, 0], [V[:, 0] - V[:, 1], V[:, 2] - V[:, 0]], fmt='o-', color=c, lw=2, capsize=4, label=n)
    ax[1].set_xscale('log'); ax[1].set_xticks(S); ax[1].xaxis.set_major_formatter(FMT); ax[1].xaxis.set_minor_formatter(lambda *_: ''); ax[1].set_xlabel(T('tarama aralığı (bant genişliğinin katı)', 'sweep span (multiples of the linewidth)')); ax[1].legend(frameon=False, loc='upper left'); ax[0].set_ylabel(T('bulunan / gerçek iç kayıp', 'extracted / true internal loss')); [a.axhline(1, color=BK, lw=1, ls='--') for a in ax]; fmt(*ax); out(fig, 'r3-12-veri'); print(A.round(2), U.round(2), H.round(2), sep='\n')
