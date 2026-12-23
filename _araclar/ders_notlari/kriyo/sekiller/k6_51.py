from k6_50 import *
KR = np.kron; CN = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)


def hat(a, x0, x1, ys):
    for y in ys: a.plot([x0, x1], [y, y], color=BK, lw=1.4, zorder=0)


def kapi(a, x, y, s, c=COB, w=7, h=7): a.add_patch(plt.Rectangle((x - w/2, y - h/2), w, h, fc='#fefefe', ec=c, lw=1.7, zorder=2)); a.text(x, y, s, ha='center', va='center', fontsize=12, color=c, zorder=3)


def cnot(a, x, yc, yt, c=MOR): a.plot([x, x], [yc, yt], color=c, lw=1.6); a.plot(x, yc, 'o', color=c, ms=8); a.add_patch(plt.Circle((x, yt), 2.6, fc='none', ec=c, lw=1.7)); a.plot([x, x], [yt - 2.6, yt + 2.6], color=c, lw=1.6)


if __name__ == '__main__':
    bell = CN @ KR(H, I2) @ np.array([1, 0, 0, 0]); print('bell', bell)
    for b, U in (('00', I2), ('01', Zp), ('10', X), ('11', X @ Zp)): r = KR(H, I2) @ CN @ KR(U, I2) @ bell; print(b, '->', format(int(np.argmax(abs(r))), '02b'), np.round(r, 3))
    fig, a = canvas(10.4, 3.3, 122, 38); hat(a, 12, 74, (28, 12)); txt(a, 8, 28, '|0⟩', BK, 12.5); txt(a, 8, 12, '|0⟩', BK, 12.5); kapi(a, 26, 28, 'H'); cnot(a, 46, 28, 12); kapi(a, 66, 28, 'M', ACC); kapi(a, 66, 12, 'M', ACC)
    for x, s in ((18, '|00⟩'), (36, '|00⟩+|10⟩'), (56, '|00⟩+|11⟩')): txt(a, x, 35.5, s, GR, 10.5)
    for i, (l, p) in enumerate((('00', .5), ('01', 0), ('10', 0), ('11', .5))): x = 88 + 9*i; a.add_patch(plt.Rectangle((x - 3, 8), 6, 44*p, fc=COB, ec='none')); txt(a, x, 4.5, l, BK, 11)
    a.plot([83, 120], [8, 8], color=BK, lw=1.2); txt(a, 101, 35, T('ölçüm sonuçları: %50, %50', 'measured results: 50%, 50%'), BK, 10.5); out(fig, 'k6-51-bell')
    L = np.linspace(0, 1000, 300); R = 1e9*10**(-.2*L/10); fig, a = plt.subplots(figsize=(8, 4.1)); a.semilogy(L, R, color=COB, lw=2.4); fmt(a)
    for y, l in ((1, T('saniyede bir foton', 'one photon per second')), (1/3.156e7, T('yılda bir foton', 'one photon per year'))): a.axhline(y, color=GR, lw=1.1, ls='--'); a.text(5, y*2, l, fontsize=10)
    for x in (100, 500, 1000): print(x, 1e9*10**(-.02*x), 'yıl/foton', 1/(1e9*10**(-.02*x))/3.156e7)
    print('1/s km', 90/.2, 'mikrodalga 300K foton 5GHz', kb*300/(h6*5e9)); a.set_yticks([1e9, 1e3, 1e-3, 1e-9]); a.set_yticklabels(['10⁹', '10³', '10⁻³', '10⁻⁹']); a.set_xlabel(T('lif uzunluğu (km), 0,2 dB/km', 'fibre length (km), 0.2 dB/km')); a.set_ylabel(T('ulaşan foton (1/s)', 'arriving photons (1/s)')); out(fig, 'k6-51-lif')
