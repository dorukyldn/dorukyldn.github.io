"""R1-04 şekilleri: hat rezonatörlerinin RLC karşılığı, tam empedansla karşılaştırma, enerji dağılımı."""
from r1_03 import *


def zhat(d, tur, Q):
    """Kayıplı hattın tam giriş empedansı; tur: 'k2' kısa λ/2, 'a2' açık λ/2, 'k4' kısa λ/4."""
    bl = d*(np.pi/2 if tur == 'k4' else np.pi); al = (np.pi/2 if tur == 'k4' else np.pi)/(2*Q)
    t = np.tanh(al + 1j*bl)
    return Z0/t if tur == 'a2' else Z0*t


def esd(tur, Q):
    """Rezonans yakınındaki R, L, C karşılıkları."""
    if tur == 'k2': l = np.pi*Z0/(2*W0); return Z0*np.pi/(2*Q), l, 1/(W0**2*l)
    c = np.pi/((4 if tur == 'k4' else 2)*W0*Z0); return Q/(W0*c), 1/(W0**2*c), c


def zrlc(d, tur, Q):
    R, l, c = esd(tur, Q); w = d*W0
    return R + 1j*w*l + 1/(1j*w*c) if tur == 'k2' else 1/(1/R + 1j*w*c + 1/(1j*w*l))


AD = {'k2': (T('kısa devreli λ/2', 'shorted λ/2'), T('seri', 'series')), 'a2': (T('açık uçlu λ/2', 'open λ/2'), T('paralel', 'parallel')), 'k4': (T('kısa devreli λ/4', 'shorted λ/4'), T('paralel', 'parallel'))}

if __name__ == '__main__':
    # 1) karşılıklar
    fig, a = canvas(9.4, 4.7, 100, 50)
    for i, (k, y) in enumerate((('k2', 42), ('a2', 25.5), ('k4', 9))):
        w = 17 if k == 'k4' else 34; x0 = 7
        for h in (3.2, -3.2): a.plot([x0, x0 + w], [y + h]*2, color=COB, lw=3)
        for h in (3.2, -3.2): a.add_patch(plt.Circle((x0 - .9, y + h), .8, fc='none', ec=BK, lw=1.3))
        if k != 'a2': a.plot([x0 + w]*2, [y - 3.2, y + 3.2], color=ACC, lw=3)
        txt(a, x0 + w/2, y, 'λ/4' if k == 'k4' else 'λ/2', COB, 12); arr(a, (50, y), (58, y), c=GR)
        if k == 'k2':
            for x, f, n in ((66, direnc, 'R'), (77, bobin, 'L'), (88, kap, 'C')): f(a, x, y + 3.2, 7); txt(a, x, y - .6, n, fs=11.5)
            for u, v in ((61, 62.5), (69.5, 73.5), (80.5, 84.5), (91.5, 95)): a.plot([u, v], [y + 3.2]*2, color=BK, lw=1.6)
            a.plot([95, 95, 61], [y + 3.2, y - 4, y - 4], color=BK, lw=1.6); u = (y + 3.2, y - 4)
        else:
            for h in (5, -5): a.plot([61, 93], [y + h]*2, color=BK, lw=1.6)
            for x, f, n in ((69, direnc, 'R'), (81, bobin, 'L'), (93, kap, 'C')):
                f(a, x, y, 7, BK, True); txt(a, x - 3.5, y, n, fs=11.5)
                for s in (1, -1): a.plot([x, x], [y + s*3.5, y + s*5], color=BK, lw=1.6)
            u = (y + 5, y - 5)
        for h in u: a.add_patch(plt.Circle((60.2, h), .8, fc='none', ec=BK, lw=1.3))
        txt(a, x0 + w + 4.5, y, T('açık', 'open') if k == 'a2' else T('kısa\ndevre', 'short'), GR, 9.5)
    out(fig, 'r1-04-karsilik')

    # 2) tam empedans ile RLC
    Q = 30; fig, ax = plt.subplots(1, 3, figsize=(10, 3.7)); d = np.linspace(.85, 1.15, 901)
    for a, k in zip(ax, ('k2', 'a2', 'k4')):
        a.plot(d, abs(zhat(d, k, Q)), color=COB, lw=2.2, label=T('hat (tam)', 'line (exact)')); a.plot(d, abs(zrlc(d, k, Q)), color=ACC, lw=1.7, ls='--', label='RLC'); a.set_title(AD[k][0], fontsize=11.5); a.set_ylim(0); a.margins(x=0); a.set_xlabel(T('frekans / $f_0$', 'frequency / $f_0$')); a.set_xticks([.9, 1, 1.1])
    ax[0].set_ylabel(r'$|Z_{in}|$ (Ω)'); ax[0].legend(frameon=False, fontsize=9.5, loc='upper center'); ax[0].set_ylim(0, 36); fmt(*ax); out(fig, 'r1-04-empedans')

    # 3) geniş bantta: her kipin ayrı RLC'si
    fig, a = plt.subplots(figsize=(8.8, 3.9)); f = np.linspace(.3, 33, 5000); d = f/6
    a.semilogy(f, abs(zhat(d, 'k4', 200)), color=COB, lw=2, label=T('λ/4 hat (tam)', 'λ/4 line (exact)')); a.semilogy(f, abs(zrlc(d, 'k4', 200)), color=ACC, lw=1.8, ls='--', label=T('temel kipin RLC’si', 'RLC of the fundamental'))
    a.set_ylim(.3, 1e5); a.set_xticks([6, 12, 18, 24, 30]); a.set_xlim(0, 33); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(r'$|Z_{in}|$ (Ω)'); a.legend(frameon=False, ncol=2, loc='upper center', fontsize=10); fmt(a); out(fig, 'r1-04-genis')
    for k in AD:
        R, l, c = esd(k, 1e6); print(k, f'R {R:.4g} L {l*1e9:.4g} nH C {c*1e12:.4g} pF Z {np.sqrt(l/c):.4g}')
        for x in (.99, .95, .9): print('   ', x, abs(zrlc(x, k, 1e4)/zhat(x, k, 1e4)) - 1)
