"""T9-59 şekilleri: tek kapı hata düzeltmesi; TRL hattının kullanılabilir bandı."""
from t9_58 import *


def olc(G, e00, e11, er): return e00 + er*G/(1 - e11*G)


def soc(ma, mk, my, y=0.):
    """açık, kısa, yük ölçümünden (e00, e11, er); y = yükün gerçek yansıması"""
    A = np.array([[1, 1*ma, -1], [1, -1*mk, 1], [1, y*my, -y]], complex); e = np.linalg.solve(A, np.array([ma, mk, my])); return e[0], e[1], e[0]*e[1] - e[2]


def duzelt(m, e00, e11, er): return (m - e00)/(er + e11*(m - e00))


if __name__ == '__main__':
    f = np.linspace(1, 40, 800); w = 2*np.pi*f*1e9; e00 = .05*np.exp(-1j*w*1.3e-10); e11 = .08*np.exp(-1j*w*2e-10); er = 10**(-(.5 + 1.5*np.sqrt(f/40))/20)*np.exp(-1j*w*4e-10); g = .1/np.sqrt(1 + (f/60)**2)*np.exp(-1j*w*2e-12); m = olc(g, e00, e11, er); s = [soc(olc(1, a, b, c), olc(-1, a, b, c), olc(0, a, b, c)) for a, b, c in zip(e00, e11, er)]; d = np.array([duzelt(q, *k) for q, k in zip(m, s)]); db = lambda q: 20*np.log10(np.abs(q))
    s2 = [soc(olc(1, a, b, c), olc(-1, a, b, c), olc(1/51., a, b, c)) for a, b, c in zip(e00, e11, er)]; d2 = np.array([duzelt(q, *k) for q, k in zip(m, s2)])
    fig, a = plt.subplots(figsize=(7.8, 3.8)); a.plot(f, db(m), color=ACC, lw=1.6, label=T('ham ölçüm', 'raw measurement')); a.plot(f, db(d), color=COB, lw=2.6, label=T('düzeltilmiş', 'corrected')); a.plot(f, db(d2), color=MOR, lw=2, ls='--', label=T('yük 52 Ω iken 50 sayılırsa', 'if a 52 Ω load is taken as 50')); a.set_ylim(-40, 0); a.legend(frameon=False); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('|S₁₁| (dB)'); a.yaxis.set_major_formatter(lambda q, p: dec(round(q))); a.spines[['top', 'right']].set_visible(False); out(fig, 't9-59-soc'); print('hata', abs(d - g).max(), 'ham aralik', db(m).min(), db(m).max(), 'd2', db(d2).min(), db(d2).max(), 'g', db(g[0]))
    for R in (49.5, 51, 52): r = abs((R - 50)/(R + 50)); print(R, 'artik yonluluk dB', -20*np.log10(r), [(RL, 20*np.log10(10**(-RL/20) + r), 20*np.log10(max(1e-9, 10**(-RL/20) - r))) for RL in (10, 20, 30)])
    f = np.linspace(0, 120, 500); fig, a = plt.subplots(figsize=(7.8, 3.7)); a.axhspan(20, 160, color=COB, alpha=.12)
    for l, c in ((2.4, MOR), (.8, COB), (.3, ACC)): p = 360*f*1e9*l*1e-3*np.sqrt(6.95)/3e8; q = np.abs((p + 180) % 360 - 180); a.plot(f, q, color=c, lw=2.3, label=f'{dec(l)} mm'); print(l, 'mm', [x*3e8/360/(l*1e-3*np.sqrt(6.95))/1e9 for x in (20, 90, 160)])
    a.set_ylim(0, 230); a.legend(frameon=False, ncol=3, loc='upper center'); a.set_yticks([0, 20, 90, 160, 180]); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('faz farkı (°)', 'phase difference (°)')); a.spines[['top', 'right']].set_visible(False); out(fig, 't9-59-trl')
    for D in (7, 3.5, 2.92, 1.85, 1.0): print('koaks', D, 3e8/np.pi/(D/2*(1 + 1/2.303))/1e-3/1e9)
