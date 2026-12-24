"""Q2-19 şekilleri: merdivenin dağılım bağıntısı, çizgi rezonatörün kipleri. Sayısal sağlama: merdiven özdeğerleri."""
from q2_18 import *


def rez(N, d=.01):
    """N bölmeli açık uçlu merdivenin kip frekansları (GHz)."""
    a = d/N; K = 2*np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1); K[0, 0] = K[-1, -1] = 1; return np.sqrt(np.abs(np.linalg.eigvalsh(K/(lh*a)/(ch*a))))/2/np.pi/1e9


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.2, 4), gridspec_kw=dict(width_ratios=(1.15, 1))); k = np.linspace(-np.pi, np.pi, 400); a = ax[0]; a.plot(k/np.pi, np.abs(k)/2, color=GR, lw=1.5, ls='--', label=T('sürekli hat', 'continuous line')); a.plot(k/np.pi, abs(np.sin(k/2)), color=COB, lw=2.7, label=T('merdiven', 'ladder')); a.set_xlabel(r'$ka/\pi$'); a.set_ylabel(r'$\omega\sqrt{LC}/2$'); a.legend(frameon=False, loc='upper center'); a.set_ylim(0, 1.7); a.margins(x=0)
    b = ax[1]; x = np.linspace(-5, 5, 300)
    for n, c in ((1, COB), (2, ACC), (3, GR)): y = np.sin(n*np.pi*x/10) if n % 2 else np.cos(n*np.pi*x/10); b.plot(x, y - 2.6*(n - 1), color=c, lw=2.5); b.plot([-5, 5], [-2.6*(n - 1)]*2, color=GR, lw=.6); b.text(5.3, -2.6*(n - 1) - .1, f'{6*n} GHz', fontsize=12, color=c)
    b.axvline(0, color=GR, lw=1, ls=':'); b.set_yticks([]); b.set_xlim(-5, 7.6); b.set_xlabel(T('konum (mm)', 'position (mm)')); b.set_ylabel(T('gerilim', 'voltage')); fmt(a); b.spines[['top', 'right', 'left']].set_visible(False); b.set_xticks([-5, 0, 5]); out(fig, 'q2-19-kipler')
    for N in (10, 50, 400): print(N, rez(N)[:4])
    C_ = ch*.01; w = 2*np.pi*6e9; print('C pF', C_*1e12, 'Vrms uV', np.sqrt(hbar*w/C_)*1e6, 'Phi', np.sqrt(hbar/C_/w), 'Phi/Phi0', np.sqrt(hbar/C_/w)/F0_, 'Z', 2*ZH/np.pi)
    for a_ in (.05e-3, .3e-3, .6e-3): print('kesim GHz', VH/a_/np.pi/1e9)
    print('mod sayısı 88 GHz altı', 88/6)
