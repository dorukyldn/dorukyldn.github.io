"""Q1-13 şekilleri: tensör çarpımının blok yapısı, eğik eksende iki kübit bağıntısı."""
from q1_12 import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.2)); lab = ('00', '01', '10', '11')
    for a, M, s in zip(ax, (np.kron(SX, SZ), np.kron(SZ, SX)), (r'$\sigma_x\otimes\sigma_z$', r'$\sigma_z\otimes\sigma_x$')):
        for i in range(4):
            for j in range(4): k = M[i, j].real; a.add_patch(plt.Rectangle((j, 3 - i), .94, .94, fc=COB if k > 0 else ACC if k < 0 else GR, alpha=.8 if k else .1, ec='none')); a.text(j + .47, 3.47 - i, f'{int(k)}', ha='center', va='center', fontsize=14)
            a.text(-.3, 3.47 - i, lab[i], ha='center', va='center', fontsize=11); a.text(i + .47, 4.2, lab[i], ha='center', va='center', fontsize=11)
        a.plot([-.03, 3.97], [1.97]*2, color=BK, lw=1.8); a.plot([1.97]*2, [-.03, 3.97], color=BK, lw=1.8); a.set_xlim(-.6, 4.1); a.set_ylim(-.1, 4.5); a.set_aspect('equal'); a.axis('off'); a.set_title(s, fontsize=15)
    out(fig, 'q1-13-tensor')
    q = [np.array(v)/np.sqrt(2) for v in ((0, 1, -1, 0), (0, 1, 1, 0))]; R = [np.outer(v, v) for v in q] + [np.diag([0, .5, .5, 0])]; th = np.linspace(0, np.pi, 181); fig, a = plt.subplots(figsize=(8.8, 3.9))
    for r, c, n in zip(R, (COB, ACC, GR), (T('|01⟩ − |10⟩', '|01⟩ − |10⟩'), '|01⟩ + |10⟩', T('yazı-tura karışımı', 'coin-toss mixture'))):
        y = [np.trace(r @ np.kron(O, O)).real for O in (np.cos(t)*SZ + np.sin(t)*SX for t in th)]; a.plot(np.degrees(th), y, color=c, lw=2.5, label=n); print(n, 'parça', np.round(iz_kalan(r), 6).real.tolist(), 'saflık', round(saflik(r), 6), y[0], y[90])
    a.set_ylim(-1.1, 1.55); a.legend(frameon=False, ncol=3, loc='upper center'); a.margins(x=0); a.set_xlabel(T('iki ölçüm ekseninin ortak eğimi (derece)', 'common tilt of the two measurement axes (degrees)')); a.set_ylabel(T('sonuçların çarpımı', 'product of the results')); fmt(a); a.set_xticks(range(0, 181, 30)); out(fig, 'q1-13-baginti')
    print('30 kübit GB', 2**30*16/2**30, '50 kübit PB', 2**50*16/2**50)
