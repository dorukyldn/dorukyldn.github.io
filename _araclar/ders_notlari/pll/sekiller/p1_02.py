"""P1-02 şekilleri: kristal eşdeğer devresi ve empedansı, ideal ve gerçek faz, titremenin birikmesi."""
from ortak import *
L_, C1, R1, C0 = None, 5e-15, 20., 1.5e-12          # VARSAYIM: 26 MHz AT kesim kristal için tipik mertebeler
F0 = 26e6
L_ = 1/((2*np.pi*F0)**2*C1)


def zx(f, CL=0.):
    s = 2j*np.pi*f
    y = 1/(s*L_ + 1/(s*C1) + R1) + s*(C0 + CL)
    return 1/y


def edges(n, m, per, rng, bw=None):
    """m deneme, n kenar: osilatörün periyot hatası per (s); bw verilirse döngü hatayı her adımda bw oranında düzeltir."""
    x = np.zeros(m); s = [0.]
    for _ in range(n):
        x = (x if bw is None else x*(1 - bw)) + rng.normal(size=m)*per
        s.append(x.std())
    return np.array(s)


if __name__ == '__main__':
    f = np.linspace(F0*(1 - 1.2e-3), F0*(1 + 3e-3), 60001); Z = zx(f); fp = F0*np.sqrt(1 + C1/C0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4), width_ratios=[1, 1.9])
    a.axis('off'); a.set_xlim(0, 40); a.set_ylim(0, 60); a.set_aspect('equal')
    a.plot([12, 12], [6, 13], color=BK, lw=1.5); a.plot([12, 12], [47, 54], color=BK, lw=1.5)
    for y, t in ((41, 'L'), (30, r'C$_1$'), (19, 'R')): box(a, 12, y, 9, 7, t)
    for y in (35, 24): a.plot([12, 12], [y - 1.5, y + 2.5], color=BK, lw=1.5)
    a.plot([12, 12], [44.5, 47], color=BK, lw=1.5); a.plot([12, 12], [13, 15.5], color=BK, lw=1.5)
    box(a, 30, 30, 9, 7, r'C$_0$', GR); a.plot([12, 30, 30], [50, 50, 33.5], color=BK, lw=1.5); a.plot([12, 30, 30], [10, 10, 26.5], color=BK, lw=1.5)
    for y, t in ((54, 'A'), (6, 'B')): dot(a, 12, y); txt(a, 8.5, y, t)
    x = (f/F0 - 1)*1e6; b.semilogy(x, abs(Z), color=GR, lw=1.2); ind = Z.imag > 0
    b.semilogy(np.where(ind, x, np.nan), abs(Z), color=ACC, lw=2.4, label=T('endüktif bölge', 'inductive region')); b.semilogy(np.where(~ind, x, np.nan), abs(Z), color=COB, lw=2, label=T('kapasitif', 'capacitive'))
    b.set_xlabel(T('seri rezonanstan sapma (ppm)', 'offset from series resonance (ppm)')); b.set_ylabel('|Z| (Ω)'); b.legend(frameon=False, fontsize=10); fmt(b); out(fig, 'p1-02-kristal')

    t = np.linspace(0, 4, 3000); bz = np.array([0, .88, 2.1, 2.93, 4.02])       # gerçek geçiş anları (periyot)
    ph = np.interp(t, bz, np.arange(5)*2*np.pi)
    fig, (a, b) = plt.subplots(2, 1, figsize=(8.8, 5), sharex=True, height_ratios=[1, 1.2]); a.plot(t, np.sin(2*np.pi*t), color=COB, lw=2, label=T('ideal', 'ideal')); a.plot(t, np.sin(ph), color=ACC, lw=1.8, label=T('gerçek', 'real'))
    a.axhline(0, color=GR, lw=.8); a.set_yticks([]); a.set_ylim(-1.2, 1.75); a.legend(frameon=False, ncol=2, fontsize=10, loc='upper right')
    for k in (1, 2, 3): a.plot([k, bz[k]], [0, 0], color=BK, lw=4, solid_capstyle='butt'); a.text((k + bz[k])/2, 1.08, r'$T_{j%d}$' % k, ha='center', fontsize=11)
    b.plot(t, 2*np.pi*t, color=COB, lw=2); b.plot(t, ph, color=ACC, lw=1.8); b.set_yticks(np.arange(5)*2*np.pi); b.set_yticklabels(['0', '2π', '4π', '6π', '8π']); b.set_ylabel(T('faz φ(t)', 'phase φ(t)')); b.set_xlabel(T('zaman (ideal periyot)', 'time (ideal periods)')); b.set_xticks(range(5)); b.grid(alpha=.25)
    for q in (a, b): q.spines['top'].set_visible(False); q.spines['right'].set_visible(False)
    out(fig, 'p1-02-faz')

    n = 2000; fr = edges(n, 4000, 1., np.random.default_rng(2)); lk = edges(n, 4000, 1., np.random.default_rng(3), .02); k = np.arange(n + 1)
    fig, a = plt.subplots(figsize=(8, 4)); a.loglog(k[1:], fr[1:], color=ACC, lw=2.2, label=T('serbest osilatör', 'free-running oscillator')); a.loglog(k[1:], lk[1:], color=COB, lw=2.2, label=T('döngü içinde', 'inside a loop')); a.loglog(k[1:], np.sqrt(k[1:]), color=GR, lw=1, ls='--', label='√N')
    a.set_xlabel(T('geçen periyot sayısı N', 'number of periods N')); a.set_ylabel(T('biriken titreme (rms, tek periyot = 1)', 'accumulated jitter (rms, one period = 1)')); a.legend(frameon=False); fmt(a); out(fig, 'p1-02-birikim')
    if LANG == 'tr':
        print('L', L_, 'Q', 1/(2*np.pi*F0*C1*R1), 'fp-fs ppm', (fp/F0 - 1)*1e6, (fp - F0)); print('CL cekme', [(c, 1e6*C1/2/(C0 + c)) for c in (6e-12, 8e-12, 10e-12, 12e-12)])
        print('birikim son', fr[-1], lk[-1], 'teori', (1/(1 - .98**2))**.5); print('20logN 200', 20*np.log10(200), 'faz 1ps 26M', 2*np.pi*26e6*1e-12, '5.2G', 2*np.pi*5.2e9*1e-12); w = np.random.default_rng(0).normal(size=200000); print('periyot/mutlak beyaz', np.diff(w).std())
