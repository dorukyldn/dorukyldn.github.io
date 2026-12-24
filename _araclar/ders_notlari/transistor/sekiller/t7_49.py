"""T7-49 şekilleri: SiGe eğiminin kazanç, Early gerilimi ve geçiş süresine etkisi; emetör direnci."""
from t7_48 import *

if __name__ == '__main__':
    g = np.linspace(.05, 8, 100); E = np.exp(-g); fig, a = plt.subplots(figsize=(7.8, 3.9)); b = g/(1 - E); va = np.exp(g)*(1 - E)/g; t = 2/g*(1 - (1 - E)/g)
    for y, c, l in ((va, MOR, T('Early gerilimi', 'Early voltage')), (b, COB, T('kazanç', 'gain')), (t, ACC, T('baz geçiş süresi', 'base transit time'))): a.semilogy(g*VT*1e3, y, color=c, lw=2.4, label=l)
    a.axhline(1, color=GR, ls='--'); a.set_ylim(.1, 1000); a.set_yticks([.1, 1, 10, 100, 1000]); a.set_yticklabels([dec(.1), '1', '10', '100', '1000']); a.legend(frameon=False); a.set_xlabel(T('bazdaki band eğimi (meV)', 'band-gap grading in the base (meV)')); a.set_ylabel(T('eğimsiz baza oranı', 'ratio to an ungraded base')); a.xaxis.set_major_formatter(lambda q, p: dec(round(q))); out(fig, 't7-49-egim')
    for m in (50, 100, 150, 200): x = m/1e3/VT; e = np.exp(-x); print(m, 'meV', round(x, 1), 'beta', round(x/(1 - e), 1), 'VA', round(np.exp(x)*(1 - e)/x, 1), 'tau', round(2/x*(1 - (1 - e)/x), 2), 'alan 40nm kV/cm', m/40*10)
    fig, a = plt.subplots(figsize=(7.8, 3.7)); J = np.linspace(.1, 25, 100)
    for r, c in ((1, COB), (3, MOR), (10, ACC)): a.plot(J, 100/(1 + J*1e-3*r/VT), color=c, lw=2.4, label=f'{r} Ω·µm²'); print(r, [(j, 'mV', j*r, '%', round(100/(1 + j*1e-3*r/VT))) for j in (1, 5, 20)])
    a.legend(frameon=False, title=T('emetör direnci', 'emitter resistance')); a.set_ylim(0, 102); a.set_xlabel(T('akım yoğunluğu (mA/µm²)', 'current density (mA/µm²)')); a.set_ylabel(T('kalan geçiş iletkenliği (%)', 'remaining transconductance (%)')); fmt(a); out(fig, 't7-49-emetor')
