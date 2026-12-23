from k7_62 import *
e0 = 8.8541878e-12

if __name__ == '__main__':
    s = np.linspace(3, 12, 100); fig, a = plt.subplots(figsize=(8, 4)); N, W, H, g, tg = 3, 30, 5, 10, 15
    for k, c, l in ((7, ACC, T('nitrür, $\\varepsilon_r=7$', 'nitride, $\\varepsilon_r=7$')), (4.4, COB, T('düşük geçirgenlik, 4,4', 'low permittivity, 4.4')), (1, MOR, T('hava, 1', 'air, 1'))): f = lambda s: 2*k*e0*1e-9*(N*W*g/s + 2*N*(W + H)*2/np.pi*np.log(1 + tg/s)*.5)*1e18; a.plot(s, f(s), color=c, lw=2.4, label=l); print(k, f(5.), f(10.), 'levha pay', 2*k*e0*1e-9*N*W*g/5*1e18/f(5.))
    fmt(a); a.set_ylim(0, None); a.set_xlabel(T('ara parça kalınlığı (nm)', 'spacer thickness (nm)')); a.set_ylabel(T('parazit sığa (aF)', 'parasitic capacitance (aF)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-63-ara')
    w = np.linspace(10, 60, 100); fig, a = plt.subplots(figsize=(8, 4)); b = 25   # hücre aralığı payı
    for n, c in ((1, GR), (2, MOR), (3, COB), (4, ACC)): a.plot(w, n*2*(w + 5)/(w + b), color=c, lw=2.3, label=f'{n} '+T('levha', 'sheet' + ('s' if n > 1 else ''))); print(n, n*2*35/55)
    a.axhline((2*50 + 6)/28, color=BK, lw=1.3, ls='--'); a.text(59, 3.42, T('yüzgeç: 50 nm boy, 28 nm aralık', 'fin: 50 nm tall, 28 nm pitch'), fontsize=10, ha='right'); fmt(a); a.set_ylim(0, 7.2); a.set_xlabel(T('levha genişliği (nm)', 'sheet width (nm)')); a.set_ylabel(T('etkin genişlik / taban', 'effective width / footprint')); a.legend(frameon=False, fontsize=10, ncol=4, loc='upper left'); out(fig, 'k7-63-genislik'); print('fin', 106/28)
