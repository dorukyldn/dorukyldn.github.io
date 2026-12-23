"""R2-10 şekilleri: kip sıralaması ile Q sıçraması, tarama adımı, kiplerin gerilim dağılımı."""
from r2_09 import *

if __name__ == '__main__':
    # 1) kipler frekansa göre numaralanınca Q eğrileri yer değiştirir (temsili)
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); p = np.arange(1, 9); fine = np.linspace(1, 8, 300)
    fr = lambda p: 9.27 - 3.4*np.exp(-(p - 1)/1.35); fh = lambda p: 8.4 + 1.5*np.exp(-(p - 1)/4.2)
    ax[0].plot(p, fr(p), 'o-', color=COB, lw=2.2, label=T('rezonatörün 2. kipi', '2nd mode of the resonator')); ax[0].plot(p, fh(p), 's-', color=ACC, lw=2.2, label=T('besleme hattı', 'feed line'))
    g = fr(fine) - fh(fine); k = fine[np.argmin(abs(g))]; print('kesişme', k)
    ax[0].axvline(k, color=GR, lw=1, ls='--'); ax[1].axvline(k, color=GR, lw=1, ls='--'); ax[0].set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); ax[0].legend(frameon=False, fontsize=10)
    Qr = 9e3 + 2e5*np.exp(-(p - 1)*1.1); Qh = .8 + 6*np.exp(-(p - 1)*1.2); lo = np.where(fr(p) < fh(p), Qr, Qh); hi = np.where(fr(p) < fh(p), Qh, Qr)
    ax[1].semilogy(p, lo, '^-', color=BK, lw=2, label=T('program: kip 2', 'program: mode 2')); ax[1].semilogy(p, hi, 'v--', color=GR, lw=2, label=T('program: kip 3', 'program: mode 3')); ax[1].set_ylabel('Q'); ax[1].legend(frameon=False, fontsize=10, loc='center right', bbox_to_anchor=(1, .55))
    for a in ax: a.set_xlabel(T('ağ sıklaştırma adımı', 'mesh refinement pass')); a.set_xticks(p)
    fmt(*ax); out(fig, 'r2-10-kip')

    # 2) tarama adımı
    f0, QL = 4.6389e9, 1.5e4; bw = f0/QL; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9), sharey=True); dB = lambda s: 20*np.log10(abs(s)); Qi = 6e5; Qc = 1/(1/QL - 1/Qi)
    d = np.linspace(-1.6e6, 1.6e6, 4001)
    for a, st, of, n in zip(ax, (2e8/300, 1e7/300), (186e3, 8e3), (T('200 MHz, 301 nokta', '200 MHz, 301 points'), T('10 MHz, 301 nokta', '10 MHz, 301 points'))):
        a.plot(d/1e3, dB(yanit(d/f0, 'aski', Qi, Qc)), color=GR, lw=1.3); g = np.arange(-60, 61)*st + of; g = g[abs(g) < 1.6e6]; s = dB(yanit(g/f0, 'aski', Qi, Qc)); a.plot(g/1e3, s, 'o-', color=ACC, lw=1.5, ms=5 if len(g) < 9 else 3); a.set_title(f'{n}: {T("adım", "step")} {st/1e3:.0f} kHz', fontsize=11.5); a.set_xlabel(T('sapma (kHz)', 'offset (kHz)')); print(st, s.min())
    ax[0].set_ylabel(r'$|S_{21}|$ (dB)'); fmt(*ax); out(fig, 'r2-10-adim'); x = 2*QL*1e8/300/f0; print('bw kHz', bw/1e3, 'en kötü', 20*np.log10(x/np.sqrt(1 + x*x)))

    # 3) yarım dalga rezonatörün ilk üç kipi
    fig, a = plt.subplots(figsize=(8.6, 3.5)); z = np.linspace(0, 1, 400)
    for n, c in ((1, COB), (2, ACC), (3, GR)): a.plot(z, np.cos(n*np.pi*z), color=c, lw=2.2, label=f'n = {n}: {dec(4.64*n, 3)} GHz')
    a.axhline(0, color=BK, lw=.8); a.margins(x=0); a.set_yticks([-1, 0, 1]); a.set_xlabel(T('hat boyunca konum (boya oranı)', 'position along the line (fraction of length)')); a.set_ylabel(T('gerilim', 'voltage')); a.legend(frameon=False, ncol=3, loc='upper center', bbox_to_anchor=(.5, 1.2)); fmt(a); out(fig, 'r2-10-kipler')
    o = np.sqrt(np.pi/Qc); print('Cc fF', o/(2*np.pi*f0*50)*1e15, 'kayma MHz', f0*o/np.pi/1e6, 'eşdeğer boy', 12.143*5/4.6389, 'er gerek', 'eeff', 6.095*(5/4.6389)**2, 'er 11.9 kayma', 5e3*(1 - np.sqrt(12.45/12.9)))
