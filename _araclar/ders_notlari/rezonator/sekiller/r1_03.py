"""R1-03 şekilleri: uçta yansıma, duran dalga, izin verilen kipler, tur sayısı ve rezonans."""
from r1_02 import *
c0, EEF = 2.99792458e8, (11.7 + 1)/2          # silisyum üstünde ince iletkenli eşdüzlemsel hat
VP = c0/np.sqrt(EEF)


def tur(f, f1, gl, gs, a):
    """Sonsuz tur toplamı: her turda gl*gs*a ve faz -2*beta*l (f1: bir tam turun 2pi olduğu frekans)."""
    return 1/(1 - gl*gs*a*np.exp(-2j*np.pi*f/f1))


if __name__ == '__main__':
    # 1) açık ve kısa devre uçta darbe yansıması
    fig, ax = plt.subplots(3, 2, figsize=(9.2, 5), sharex=True, sharey=True); z = np.linspace(0, 1, 800)
    def dar(u): return np.where(abs(u) < .11, np.sin(np.pi*u/.11)*-1, 0)
    for k, (g, n) in enumerate(((1, T('açık uç', 'open end')), (-1, T('kısa devre uç', 'shorted end')))):
        for i, p in enumerate((.55, .945, 1.45)):
            a = ax[i, k]; f, r = dar(z - p), g*dar(2 - z - p)
            if i == 1: a.plot(z, f, color=COB, lw=1.3, ls=':'); a.plot(z, r, color=ACC, lw=1.3, ls=':'); a.plot(z, f + r, color=BK, lw=2)
            else: a.plot(z, f if i == 0 else r, color=COB if i == 0 else ACC, lw=2.2)
            a.axhline(0, color=GR, lw=.7); a.set_ylim(-2.3, 2.3); a.set_xticks([]); a.set_yticks([]); a.set_xlim(0, 1)
            for s in ('top', 'bottom', 'left'): a.spines[s].set_visible(False)
            a.spines['right'].set_linewidth(3 if k else 1.2); a.spines['right'].set_linestyle('-' if k else ':')
            if k == 0: a.set_ylabel((T('gelen', 'incident'), T('uçta', 'at the end'), T('yansıyan', 'reflected'))[i], fontsize=11)
            if i != 1: a.annotate('', (.8 if i == 0 else .3, 1.6), (.62 if i == 0 else .48, 1.6), arrowprops=dict(arrowstyle='-|>', color=GR, lw=1.4))
        ax[0, k].set_title(n, fontsize=12)
    out(fig, 'r1-03-yansima')

    # 2) ileri + geri dalga = duran dalga (kısa devre uç, z=0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.7)); z = np.linspace(-1.25, 0, 700); w = 2*np.pi*.12
    f, r = np.cos(w - 2*np.pi*z), -np.cos(w + 2*np.pi*z)
    a.plot(z, f, color=COB, lw=1.8, label=T('ileri', 'forward')); a.plot(z, r, color=ACC, lw=1.8, label=T('geri', 'backward')); a.plot(z, f + r, color=BK, lw=2.2, ls='--', label=T('toplam', 'sum')); a.legend(frameon=False, ncol=3, fontsize=9.5, loc='upper center', columnspacing=1, handlelength=1.5)
    for t in np.linspace(0, 1, 13)[:-1]: b.plot(z, np.cos(2*np.pi*t - 2*np.pi*z) - np.cos(2*np.pi*t + 2*np.pi*z), color=COB, lw=1, alpha=.45)
    for s in (1, -1): b.plot(z, s*2*abs(np.sin(2*np.pi*z)), color=ACC, lw=2)
    b.plot([0, -.5, -1], [0, 0, 0], 'o', color=BK, ms=6); b.text(-.5, 2.35, T('düğümler λ/2 aralıklı', 'nodes are λ/2 apart'), ha='center', fontsize=10)
    a.set_title(T('tek bir an', 'one instant'), fontsize=11.5); b.set_title(T('bir periyot boyunca', 'over one period'), fontsize=11.5)
    for u in (a, b): u.set_ylim(-2.3, 2.9); u.set_yticks([-2, 0, 2]); u.set_xlabel(T('kısa devreye uzaklık (dalga boyu)', 'distance from the short (wavelengths)')); u.margins(x=0)
    a.set_ylabel(T('gerilim (göreli)', 'voltage (relative)')); fmt(a, b); out(fig, 'r1-03-duran')

    # 3) kipler
    fig, ax = plt.subplots(2, 2, figsize=(9.2, 4.8)); z = np.linspace(0, 1, 400)
    for i, n in enumerate((1, 2)):
        for k, (v, t) in enumerate(((np.cos(n*np.pi*z), (r'$l = \lambda/2$', r'$l = \lambda$')[i]), (np.cos((2*n - 1)*np.pi/2*z), (r'$l = \lambda/4$', r'$l = 3\lambda/4$')[i]))):
            a = ax[i, k]; a.fill_between(z, v, -v, color=COB, alpha=.1, lw=0); a.plot(z, v, color=COB, lw=2.2); a.plot(z, -v, color=COB, lw=1.2, ls='--'); a.axhline(0, color=GR, lw=.7)
            f = (n, 2*n - 1)[k]; a.text(.5, 1.2, t + '   ' + (r'$f_1$' if f == 1 else rf'${f}f_1$'), ha='center', fontsize=12)
            a.set_ylim(-1.15, 1.6); a.set_yticks([]); a.set_xticks([0, 1]); a.set_xlim(-.02, 1.02)
            for s in ('top', 'bottom', 'left', 'right'): a.spines[s].set_visible(False)
            a.set_xticklabels([T('açık', 'open'), (T('açık', 'open'), T('kısa devre', 'short'))[k]]); a.tick_params(length=0)
            if k: a.plot([1, 1], [-1, 1], color=ACC, lw=3)
    ax[0, 0].set_title(T('yarım dalga ailesi', 'half-wave family'), fontsize=12, pad=10); ax[0, 1].set_title(T('çeyrek dalga ailesi', 'quarter-wave family'), fontsize=12, pad=10)
    out(fig, 'r1-03-kipler')

    # 4) turların toplamı: aynı 6 GHz temel kip
    f = np.linspace(.5, 32, 6000); fig, a = plt.subplots(figsize=(8.8, 3.9))
    a.plot(f, abs(tur(f, 6, 1, 1, .8))*.2, color=COB, lw=2, label=T('yarım dalga (açık-açık)', 'half-wave (open-open)')); a.plot(f, abs(tur(f, 12, 1, -1, .8))*.2, color=ACC, lw=2, label=T('çeyrek dalga (açık-kısa)', 'quarter-wave (open-short)'))
    a.set_xticks([6, 12, 18, 24, 30]); a.set_ylim(0, 1.3); a.set_yticks([0, .5, 1]); a.set_xlim(.5, 32); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('hattaki dalga (göreli)', 'wave on the line (relative)')); a.legend(frameon=False, ncol=2, loc='upper center', fontsize=10); fmt(a); out(fig, 'r1-03-tur')
    print('v', VP, VP/c0)
    for g in (4e9, 6e9, 8e9): print(g/1e9, 'lam', VP/g*1e3, 'l/2', VP/g*500, 'l/4', VP/g*250)
    b = W0/VP; print('beta', b, 'alfa Q=1e6 dB/m', b/2e6*8.686, 'yol km', VP*1e6/W0/1e3, 'periyot', 1e6/2/np.pi)
