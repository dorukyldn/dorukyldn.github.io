"""Q1-02 şekilleri: enerji ölçümünün olasılıkları ve ölçüm sonrası durum, taban değişince matris, özdeğerler."""
from q1_01 import *

if __name__ == '__main__':
    KET = lambda i: rf'$\varphi_{i}$'; P = np.array([2, 3, 1, 1])/7
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.7), sharey=True)
    for a, p, t in zip(ax, (P, [0, 1, 0, 0]), (T('ölçümden önce', 'before the measurement'), T('$4E_0$ okunduktan sonra', 'after reading $4E_0$'))):
        a.bar(range(4), p, width=.6, color=[GR, ACC, GR, GR] if p is not P else COB); a.set_title(t, fontsize=11.5); a.set_ylim(0, 1.08); a.set_xlabel(T('okunan enerji', 'energy read'))
    ax[0].set_ylabel(T('olasılık', 'probability')); fmt(*ax)
    for a in ax: a.set_xticks(range(4)); a.set_xticklabels(['$E_0$', '$4E_0$', '$9E_0$', '$16E_0$'], fontsize=11)
    out(fig, 'q1-02-enerji'); print('ort E', P @ [1, 4, 9, 16], 'sapma', np.sqrt(P @ np.array([1, 16, 81, 256]) - (P @ [1, 4, 9, 16])**2))
    A = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float); s = np.sqrt(2); V = np.array([[1/s, 0, -1/s], [.5, s/2, .5], [.5, -s/2, .5]]).T; U = V.copy()
    print('AV', np.round(V.T @ A @ V, 3)); print('U', U.round(3)); print('U A Ut *2', (2*U @ A @ U.T).round(3)); print('Ut A U', (U.T @ A @ U).round(3)); print('özd', np.linalg.eigvalsh(U @ A @ U.T))
    fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.9)); D = U.T @ A @ U
    for a, M, t in zip(ax, (A, D), (T('$b$ tabanında $A$', '$A$ in the $b$ basis'), T('$a$ tabanında $A$', '$A$ in the $a$ basis'))):
        a.set_xlim(-.5, 2.5); a.set_ylim(2.5, -.5); a.set_aspect('equal'); a.axis('off'); a.set_title(t, fontsize=12)
        for i in range(3):
            for j in range(3): v = M[i, j]; z = abs(v) < 1e-9; a.add_patch(plt.Rectangle((j - .46, i - .46), .92, .92, fc=(COB if v > 0 else ACC) if not z else GR, alpha=.12 if z else .3, ec='none')); txt(a, j, i, '0' if z else ('1' if abs(v - 1) < 1e-9 else (r'$\sqrt{2}$' if v > 0 else r'$-\sqrt{2}$')), fs=15)
    out(fig, 'q1-02-matris')
    t = np.deg2rad(30); fig, a = plt.subplots(figsize=(4.8, 4.4)); w = np.linspace(0, 2*np.pi, 300); a.plot(np.cos(w), np.sin(w), color=GR, lw=1.4); a.axhline(0, color=GR, lw=.6); a.axvline(0, color=GR, lw=.6)
    for g, l, c in ((t, r'$e^{+i\theta}$', COB), (-t, r'$e^{-i\theta}$', ACC)): a.plot([0, np.cos(g)], [0, np.sin(g)], color=c, lw=2); a.plot([np.cos(g)], [np.sin(g)], 'o', color=c, ms=8); txt(a, 1.22*np.cos(g), 1.22*np.sin(g), l, c, 14)
    a.set_aspect('equal'); a.set_xlim(-1.2, 1.5); a.set_ylim(-1.2, 1.2); a.set_xticks([-1, 0, 1]); a.set_yticks([-1, 0, 1]); a.set_xlabel(T('gerçel', 'real')); a.set_ylabel(T('sanal', 'imaginary')); fmt(a); out(fig, 'q1-02-cember')
    H = np.array([[1, 1], [1, -1]]); print(np.linalg.eigh(H), .5/np.sqrt(1 - 1/s)*np.array([1, s - 1]), 'açı', 45); R = np.array([[.8, .6], [-.6, .8]]); print(np.linalg.eig(R)); print(np.linalg.eig(np.array([[1, 1], [-1j, 1j]])/s))
