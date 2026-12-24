"""T9-60 şekilleri: 2 Ω'dan 50 Ω'a çeyrek dalga dönüşümü; geri çekilmede verim."""
from t9_59 import *

if __name__ == '__main__':
    f = np.linspace(.4, 1.6, 600); th = np.pi/2*f; fig, a = plt.subplots(figsize=(7.8, 3.8))
    def kat(R, zs):
        z = np.full_like(f, R, complex)
        for q in zs: z = q*(z + 1j*q*np.tan(th))/(q + 1j*z*np.tan(th))
        return np.abs((z - 50)/(z + 50))
    for R, zs, c, l in ((2, [10], ACC, T('2 Ω, tek basamak (10 Ω hat)', '2 Ω, one step (10 Ω line)')), (2, [2*25**.25, 2*25**.75], COB, T('2 Ω, iki basamak', '2 Ω, two steps')), (10, [np.sqrt(500)], MOR, T('pakette 10 Ω yapılmışsa', 'if raised to 10 Ω in the package'))): g = kat(R, zs); a.plot(f, 20*np.log10(g + 1e-4), color=c, lw=2.3, label=l); k = f[g < 10**-.5]; print(l, [float(round(q, 2)) for q in zs], '-10 dB bant %', 100*(k[-1] - k[0]))
    a.axhline(-10, color=GR, ls=':'); a.set_ylim(-40, 8); a.set_yticks([-40, -30, -20, -10, 0]); a.legend(frameon=False, fontsize=9, loc='upper center', ncol=1); a.set_xlabel(T('frekans / orta frekans', 'frequency / centre frequency')); a.set_ylabel(T('yansıma (dB)', 'reflection (dB)')); a.xaxis.set_major_formatter(lambda q, p: dec(round(q, 2))); a.yaxis.set_major_formatter(lambda q, p: dec(round(q))); a.spines[['top', 'right']].set_visible(False); out(fig, 't9-60-donusum')
    pin = np.linspace(5, 32, 400); G, Ps, p = 15, 40, 2; x = 10**((pin + G - Ps)/20); po = Ps + 20*np.log10(x/(1 + x**(2*p))**(1/2/p)); g = po - pin; W = lambda q: 10**(q/10)*1e-3; Pdc = 20.; pae = 100*(W(po) - W(pin))/Pdc; pdb = 100*np.pi/4*np.sqrt(W(po)/10)*(1 - 10**(-g/10)); i1 = np.argmin(abs(g - 14)); print('P1dB', po[i1], pin[i1], 'pae1', pae[i1], 'tepe', pae.max(), pin[np.argmax(pae)], 'g', g[np.argmax(pae)])
    fig, a = plt.subplots(figsize=(7.8, 3.9)); a.plot(pin, g, color=COB, lw=2.3, label=T('kazanç (dB)', 'gain (dB)')); a.plot(pin, po, color=BK, lw=2.3, label=T('çıkış gücü (dBm)', 'output power (dBm)')); a.plot(pin, pae, color=ACC, lw=2.3, label=T('PAE, A sınıfı (%)', 'PAE, class A (%)')); a.plot(pin, pdb, color=ACC, lw=2, ls='--', label=T('PAE, B sınıfı (%)', 'PAE, class B (%)')); a.axvline(pin[i1], color=GR, ls=':'); a.set_ylim(0, 85); a.legend(frameon=False, loc='upper left'); a.set_xlabel(T('giriş gücü (dBm)', 'input power (dBm)')); fmt(a); out(fig, 't9-60-guc')
    for b in (0, 3, 6, 8, 10): print(b, 'A', 50/10**(b/10), 'B', 78.54/10**(b/20))
    print('28 V, 40 W icin Ropt', 28**2/2/40, '100 W', 28**2/200, 'knee3', 25**2/2/40)
