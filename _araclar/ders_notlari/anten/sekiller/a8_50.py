"""A8-50 şekilleri: Yagi-Uda elemanları; eleman sayısına ve frekansa göre yönlülük (moment yöntemi, tel yarıçapı 0,0025λ; ölçüler rastgele aramayla bulundu)."""
from ortak import *
from yagi import *
EN = {2: 7.18, 3: 9.91, 4: 11.61, 5: 12.85, 6: 13.82, 8: 14.59, 10: 15.18}; PR = {3: 9.3, 4: 9.9, 6: 12.2, 9: 13.8}  # yagi() ile doğrulanan sonuçlar
T6 = ([.497, .5, .452, .438, .433, .439], [.112, .269, .395, .412, .391]); P6 = ([.501, .479, .447, .44, .434, .42], [.168, .263, .263, .302, .332])

if __name__ == '__main__':
    fig, a = canvas(10, 3.7, 10, 3.7); X = [1.2, 3.1, 5., 6.7, 8.4]; H = [1.32, 1.18, 1.05, 1.05, 1.05]; y = 1.85; a.plot([.8, 8.8], [y, y], color=GR, lw=1.5)
    for i, (x, h) in enumerate(zip(X, H)): a.plot([x, x], [y - h, y + h], color=ACC if i == 1 else COB, lw=4)
    dot(a, 3.1, y); txt(a, 1.2, .25, T('yansıtıcı', 'reflector'), COB, fs=11); txt(a, 3.1, .25, T('beslenen dipol', 'driven dipole'), ACC, fs=11); txt(a, 6.7, .25, T('yönlendiriciler', 'directors'), COB, fs=11); arr(a, (8.95, y), (9.75, y), lw=2.4); txt(a, 9.4, 2.15, T('ışıma', 'radiation'), fs=11)
    for p, q, s in ((1.2, 3.1, '0,2–0,25 λ'), (3.1, 5., '0,25–0,3 λ')): a.annotate('', (p + .06, 2.45), (q - .06, 2.45), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.2)); txt(a, (p + q)/2, 2.68, s if LANG == 'tr' else s.replace(',', '.'), fs=10.5)
    for x, s in ((1.2, '≥ 0,5 λ'), (3.1, '0,47 λ'), (6.7, '0,40–0,44 λ')): txt(a, x, 3.45, s if LANG == 'tr' else s.replace(',', '.'), GR, fs=10.5)
    out(fig, 'a8-50-yagi', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; a.plot(list(EN), list(EN.values()), 'o-', color=ACC, lw=2.2, label=T('tek frekansta en yüksek', 'maximum at one frequency')); a.plot(list(PR), list(PR.values()), 'o-', color=COB, lw=2.4, label=T('±%3 band ve en az 15 Ω', '±3% band and at least 15 Ω')); a.set_ylim(6, 16); a.set_xticks(range(2, 11)); a.set_xlabel(T('eleman sayısı', 'number of elements')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.legend(frameon=False, fontsize=10, loc='lower right')
    f = np.linspace(.9, 1.08, 46)
    for (L, d), c in ((T6, ACC), (P6, COB)): x = np.r_[0, np.cumsum(d)]; b.plot(f, [10*np.log10(yagi(L, x, .0025, f=C0*q)[1]) for q in f], color=c, lw=2.3)
    b.set_ylim(0, 15); b.set_xlabel(T('frekans / tasarım frekansı', 'frequency / design frequency')); b.set_ylabel(T('6 elemanın yönlülüğü (dB)', 'directivity of 6 elements (dB)')); fmt(b); a.spines[['top', 'right']].set_visible(False); fig.subplots_adjust(wspace=.25); out(fig, 'a8-50-kazanc')
