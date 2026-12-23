"""K1-02 şekilleri: olasılık yoğunluğu, sonlu ve sonsuz kuyu, serbest elektronun dalgası, düzey aralığı ile ısıl enerji."""
from k1_01 import *


def kuyu(U, a, m=m0, L=None, n=2001):
    """Genişliği a (m), derinliği U (eV) kuyunun bağlı düzeyleri (sonlu fark). x kuyunun soluna göre."""
    L = L or 4*a; x = np.linspace(-L/2, L/2, n) + a/2; d = x[1] - x[0]
    t = hb**2/(2*m*d**2)/q; V = np.where((x > 0) & (x < a), 0., U)
    E, W = np.linalg.eigh(np.diag(2*t + V) - np.diag(np.full(n - 1, t), 1) - np.diag(np.full(n - 1, t), -1))
    i = E < U; return x, E[i], W[:, i].T/np.sqrt(d)


def duzey(n, a, m=m0): return (n*np.pi*hb/a)**2/(2*m)/q


if __name__ == '__main__':
    a0 = 1e-9; x, E, W = kuyu(2., a0); dx = x[1] - x[0]; ic = (x > 0) & (x < a0)
    print('sonlu E', E, 'sonsuz', [duzey(i, a0) for i in (1, 2, 3)], 'dışarıda', [1 - (w[ic]**2).sum()*dx for w in W])
    # 1) olasılık yoğunluğu
    fig, a = plt.subplots(figsize=(8.2, 3.7)); P = W[0]**2*1e-9; X = x*1e9; a.plot(X, P, color=COB, lw=2.2); s = (X > .5) & (X < .7); a.fill_between(X[s], 0, P[s], color=ACC, alpha=.5, lw=0)
    pr = P[s].sum()*dx*1e9; print('0,5-0,7 nm olasılık', pr); a.axvspan(0, 1, color=GR, alpha=.12, lw=0)
    a.annotate(T(f'bu aralıkta bulunma olasılığı: %{pr*100:.0f}', f'probability of being in this interval: {pr*100:.0f}%'), (.62, .9), (.98, 1.62), fontsize=10.5, arrowprops=dict(arrowstyle='-', color=GR))
    a.text(-.52, 1.25, T('eğrinin altındaki\ntoplam alan = 1', 'total area under\nthe curve = 1'), fontsize=10.5, color=COB); a.set_xlim(-.55, 1.9); a.set_ylim(0, 1.9); a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_ylabel(r'$|\psi|^2$ (nm$^{-1}$)'); fmt(a); out(fig, 'k1-02-yogunluk')
    # 2) sonlu ve sonsuz kuyu
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.4), sharey=True); C = (ACC, COB)
    for a in ax: a.set_xlim(-.55, 1.55); a.set_ylim(0, 2.6); a.set_xlabel(T('konum (nm)', 'position (nm)'))
    a = ax[0]; a.plot([-.55, 0, 0, 1, 1, 1.55], [2, 2, 0, 0, 2, 2], color=GR, lw=1.8); a.set_title(T('sonlu kuyu, 2 eV', 'finite well, 2 eV'), fontsize=11.5); a.set_ylabel(T('enerji (eV)', 'energy (eV)'))
    for e, w, c in zip(E, W, C):
        w = w*np.sign(w[np.argmax(abs(x - .25e-9) < dx)]); a.axhline(e, color=c, lw=.8, ls=':'); a.plot(X, e + .2*w/np.sqrt(1e9), color=c, lw=2); a.text(1.52, e + .06, f'{dec(round(e, 2))} eV', ha='right', fontsize=10, color=c)
    a = ax[1]; a.plot([0, 0, 1, 1], [2.6, 0, 0, 2.6], color=GR, lw=1.8); a.set_title(T('sonsuz kuyu', 'infinite well'), fontsize=11.5); z = np.linspace(0, 1, 300)
    for i, c in zip((1, 2), C):
        e = duzey(i, a0); a.axhline(e, color=c, lw=.8, ls=':'); a.plot(z, e + .2*np.sqrt(2)*np.sin(i*np.pi*z), color=c, lw=2); a.text(1.52, e + .06, f'{dec(round(e, 2))} eV', ha='right', fontsize=10, color=c)
    fmt(*ax); out(fig, 'k1-02-kuyu')
    # 3) serbest elektron: ilerleyen ve duran dalga
    fig, ax = plt.subplots(2, 2, figsize=(9.4, 4.7), sharex=True); z = np.linspace(0, 20, 900); kk = 2*np.pi/7.27
    for i, (f, l) in enumerate(((lambda w: np.exp(1j*(kk*z - w)), T('ilerleyen dalga', 'travelling wave')), (lambda w: (np.exp(1j*(kk*z - w)) - np.exp(1j*(-kk*z - w)))/2, T('duran dalga', 'standing wave')))):
        for w, c in ((0, ACC), (np.pi/4, COB), (np.pi/2, GR)): ax[0][i].plot(z, f(w).real if i == 0 else (f(w)*1).real, color=c, lw=1.7, label=f'$\\omega t$ = {["0", "45°", "90°"][round(w/np.pi*4)]}')
        ax[1][i].plot(z, abs(f(0))**2, color=BK, lw=2); ax[1][i].set_ylim(0, 1.35); ax[0][i].set_ylim(-1.15, 1.15); ax[0][i].set_title(l, fontsize=11.5); ax[1][i].set_xlabel(T('konum (nm)', 'position (nm)')); ax[0][i].set_yticks([])
    ax[0][0].set_ylabel(r'Re $\Psi$'); ax[1][0].set_ylabel(r'$|\Psi|^2$'); ax[0][1].legend(frameon=False, fontsize=9.5, loc='upper right', bbox_to_anchor=(1.32, 1)); fmt(*ax.flat); out(fig, 'k1-02-serbest')
    # 4) düzey aralığı ile kT
    fig, a = plt.subplots(figsize=(8.4, 4.1)); w = np.logspace(0, 2.3, 200)
    for m, c, l in ((.19, ACC, '0.19'), (.916, COB, '0.916')):
        a.loglog(w, [(duzey(2, b*1e-9, m*m0) - duzey(1, b*1e-9, m*m0))*1e3 for b in w], color=c, lw=2, label=f'$m$ = {l if LANG == "en" else l.replace(".", ",")} $m_0$')
        for Tk in (300, 4.2): print('m', m, 'T', Tk, 'eşit genişlik nm', np.sqrt(3*(np.pi*hb)**2/(2*m*m0)/(k*Tk))*1e9)
        print('5 nm aralık meV', (duzey(2, 5e-9, m*m0) - duzey(1, 5e-9, m*m0))*1e3)
    for Tk, l in ((300, '300 K'), (77, '77 K'), (4.2, T('4,2 K', '4.2 K'))): e = k*Tk/q*1e3; a.axhline(e, color=GR, lw=1, ls='--'); a.text(1.05, e*1.12, f'$kT$, {l}', fontsize=9.5, color=GR)
    a.set_xlim(1, 200); a.set_xlabel(T('kuyu genişliği (nm)', 'well width (nm)')); a.set_ylabel(T('ilk iki düzeyin aralığı (meV)', 'spacing of the first two levels (meV)')); a.legend(frameon=False); fmt(a); out(fig, 'k1-02-aralik')
    print('k', kk, '1/nm; faz hızı', hb*kk*1e9/2/m0, 'grup', hb*kk*1e9/m0, 'E meV', (hb*kk*1e9)**2/2/m0/q*1e3)
