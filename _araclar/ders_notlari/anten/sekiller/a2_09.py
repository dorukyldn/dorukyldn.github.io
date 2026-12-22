"""A2-09 şekilleri: dipolün boyuna göre akım, örüntü, yönlülük ve empedans (sinüs akım kuramı ve moment yöntemi)."""
from ortak import *
from mom import dipol, C0
F0 = 3e8; l = C0/F0; TH = np.linspace(1e-6, np.pi - 1e-6, 4001)


def F(L, th=TH): return (np.cos(np.pi*L*np.cos(th)) - np.cos(np.pi*L))/np.sin(th)


def kuram(L):
    """Yönlülük (herhangi yöndeki en büyük), Rr (akım tepesine göre), Rgiriş."""
    U = F(L)**2; S = np.trapezoid(U*np.sin(TH), TH); R = 60*S; return 2*U.max()/S, R, R/max(np.sin(np.pi*L)**2, 1e-9)


def hpbw(L): U = F(L)**2; U /= U[len(U)//2]; i = len(U)//2 + np.argmax(U[len(U)//2:] < .5); return 2*np.degrees(TH[i] - np.pi/2)


def Zm(L, a=1e-3, n=40): t = dipol(L*l, a*l, n); return t.Zg(F0, t.dugum((0, 0, 0)))


if __name__ == '__main__':
    fig = plt.figure(figsize=(10, 3.9)); a = fig.add_subplot(121); b = fig.add_subplot(122, projection='polar')
    for k, (L, c) in enumerate(((.25, GR), (.5, COB), (1, BK), (1.5, ACC))): z = np.linspace(-L/2, L/2, 300); I = np.sin(2*np.pi*(L/2 - abs(z))); a.plot([1.9*k, 1.9*k], [-L/2, L/2], color=GR, lw=1); a.plot(1.9*k + .8*I, z, color=c, lw=2.2); a.text(1.9*k, .84, f'{L:g}λ'.replace('.', ',') if LANG == 'tr' else f'{L:g}λ', ha='center', fontsize=10.5, color=c); a.plot(1.9*k, 0, 'o', color=BK, ms=4)
    a.set_ylim(-.8, .95); a.set_xlim(-.5, 6.8); a.set_xticks([]); a.set_ylabel(T('dipol boyunca konum / λ', 'position along the dipole / λ')); a.set_xlabel(T('akım (göreli)', 'current (relative)')); fmt(a)
    for L, c in ((.5, COB), (1, BK), (1.25, GR), (1.5, ACC)): y = abs(F(L)); y /= y.max(); b.plot(np.r_[TH, 2*np.pi - TH[::-1]], np.r_[y, y[::-1]], color=c, lw=1.9, label=(f'{L:g}λ'.replace('.', ',') if LANG == 'tr' else f'{L:g}λ')); print(L, 'HPBW', hpbw(L), 'D', 10*np.log10(kuram(L)[0]))
    b.set_theta_zero_location('N'); b.set_theta_direction(-1); b.set_yticklabels([]); b.set_xticks(np.radians(range(0, 360, 45))); b.tick_params(labelsize=9); b.legend(frameon=False, fontsize=9.5, loc='center left', bbox_to_anchor=(1.12, .5)); b.set_facecolor('none'); out(fig, 'a2-09-akim')
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); x = np.linspace(.05, 2, 160); K = np.array([kuram(q) for q in x]); ax[0].plot(x, 10*np.log10(K[:, 0]), color=COB, lw=2.3); ax[0].set_xlabel(T('boy L / λ', 'length L / λ')); ax[0].set_ylabel(T('en büyük yönlülük (dB)', 'maximum directivity (dB)')); i = K[x < 1.4][:, 0].argmax(); ax[0].plot(x[i], 10*np.log10(K[i, 0]), 'o', color=ACC); ax[0].text(x[i], 10*np.log10(K[i, 0]) + .12, T('1,27λ', '1.27λ'), ha='center', color=ACC, fontsize=10); print('en büyük D', x[i], K[i, 0], 10*np.log10(K[i, 0])); ax[0].set_ylim(1.5, 5.8)
    ax[1].semilogy(x, np.minimum(K[:, 2], 1e5), color=GR, lw=1.5, ls='--', label=T('sinüs akım kuramı', 'sinusoidal current theory')); y = np.linspace(.05, 2, 60)
    for d, c, n in ((1e-4, COB, 'a = 0,0001λ'), (2e-3, ACC, 'a = 0,002λ')): Z = np.array([Zm(q, d, 40) for q in y]); ax[1].semilogy(y, Z.real, color=c, lw=2.1, label=n if LANG == 'tr' else n.replace(',', '.')); m = Z.real[y < 1.3].argmax(); print(d, 'tepe', y[m], Z[m], 'λ/2', Zm(.5, d), '1,5λ', Zm(1.5, d))
    ax[1].set_ylim(1, 2e4); ax[1].set_xlabel(T('boy L / λ', 'length L / λ')); ax[1].set_ylabel(T('giriş direnci (Ω)', 'input resistance (Ω)')); ax[1].legend(frameon=False, fontsize=9, loc='lower right'); fmt(*ax); out(fig, 'a2-09-egri')
