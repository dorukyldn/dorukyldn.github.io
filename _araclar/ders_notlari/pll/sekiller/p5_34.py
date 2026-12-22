"""P5-34 şekilleri: titreme-bant genişliği eğrisi ve iki iyileştirme (R, VCO)."""
from ortak import *
from p5_33 import PLL, FR, AD, RN
if __name__ == '__main__':
    B = np.logspace(np.log10(FR/400), np.log10(FR/10), 40); S = [PLL(b).sigma() for b in B]; fig, a = plt.subplots(figsize=(8.2, 4.2))
    for k in ('ref', 'cp', 'R', 'vco', 'div'): a.loglog(B, [s[k]*1e12 for s in S], color=RN[k], lw=1.7, label=AD[k])
    t = np.array([s['top'] for s in S]); a.loglog(B, t*1e12, color=BK, lw=2.8, label=T('toplam', 'total')); i = np.argmin(t); a.plot([B[i]], [t[i]*1e12], 'o', color=ACC, ms=9); a.set_ylim(.02, 20); a.set_xlabel(T('bant genişliği $f_u$ (Hz)', 'bandwidth $f_u$ (Hz)')); a.set_ylabel(T('etkin titreme (ps)', 'rms jitter (ps)')); a.legend(frameon=False, ncol=3, fontsize=9.5); out(fig, 'p5-34-bant'); print('en iyi', B[i], t[i]*1e12, {k: round(v*1e15) for k, v in S[i].items()})
    fig, a = plt.subplots(figsize=(8.2, 4)); 
    for kw, c, l in ((dict(), BK, T('başlangıç (2 kΩ)', 'start (2 kΩ)')), (dict(R=500.), '#2a9d5c', '500 Ω'), (dict(Lv=-115), COB, T("VCO −3 dB", "VCO −3 dB")), (dict(R=500., Lv=-115), ACC, T('ikisi', 'both'))):
        t = np.array([PLL(b, **kw).sigma()['top'] for b in B]); i = np.argmin(t); p = PLL(B[i], **kw); a.semilogx(B, t*1e12, color=c, lw=2, label=l); a.plot([B[i]], [t[i]*1e12], 'o', color=c, ms=6); q = p.sigma(); print(kw, 'fu MHz', B[i]/1e6, 'ps', t[i]*1e12, {k: round(v*1e15) for k, v in q.items()}, 'C1 pF', p.C1*1e12, 'ICP uA', p.I*1e6)
    a.set_ylim(0, 3); a.set_xlabel(T('bant genişliği $f_u$ (Hz)', 'bandwidth $f_u$ (Hz)')); a.set_ylabel(T('etkin titreme (ps)', 'rms jitter (ps)')); a.legend(frameon=False); fmt(a); out(fig, 'p5-34-iyi')
    for PM in (50, 60, 70, 75): s = [(PLL(b, PM=PM).sigma()['top'], b) for b in B]; m = min(s); print('PM', PM, m[0]*1e12, m[1]/1e6, 'C1', PLL(m[1], PM=PM).C1*1e12)
