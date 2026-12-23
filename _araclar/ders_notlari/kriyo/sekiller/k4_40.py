"""K4-40 şekilleri: azınlık taşıyıcı yanıt sıklığı ve soğukta C-V histerezisi."""
from k4_39 import *


def f_az(T, ni_log, tau, W=1e-5, C=7e-7, psi=.4): return ni_log/np.log(10) + np.log10(q*W/(2*tau)/(2*np.pi*psi*C))      # log10 Hz
def ln_ni_dar(T): return np.log(6e11) + 1.5*np.log(T/300) - .75/(2*k*T/q) + .75/(2*k*300/q)


if __name__ == '__main__':
    t = np.linspace(60, 320, 400); fig, a = plt.subplots(figsize=(8, 4.2))
    for g, l, c, tau in ((lambda x: ln_ni(x), T('silisyum', 'silicon'), COB, 1e-6), (ln_ni_dar, T('dar bant aralıklı kanal (0,75 eV)', 'narrow-gap channel (0.75 eV)'), ACC, 1e-9)): y = np.array([f_az(x, g(x), tau) for x in t]); a.plot(t, y, color=c, lw=2.4, label=l); print(l, [(x, round(float(np.interp(x, t, y)), 2)) for x in (77, 100, 150, 200, 300)])
    a.axhspan(3, 6, color=GR, alpha=.18, lw=0); a.text(66, 4.2, T('ölçüm aralığı\n1 kHz – 1 MHz', 'measurement range\n1 kHz – 1 MHz'), fontsize=10); a.axhline(-7.5, color=GR, lw=1, ls=':'); a.text(64, -6.6, T('yılda bir kez', 'once a year'), fontsize=10); a.set_ylim(-40, 8); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('$\\log_{10}$ yanıt sıklığı (Hz)', '$\\log_{10}$ response frequency (Hz)')); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'k4-40-yanit')
    for x in (300, 77, 10):
        nu = 1e-15*2.3e7*np.sqrt(x/300)*2.8e19*(x/300)**1.5; print(x, 'tuzak derinliği eV, 1 kHz, 1 MHz', [round(float(k*x/q*np.log(nu/(2*np.pi*f))), 4) for f in (1e3, 1e6)])
    fig, a = plt.subplots(figsize=(7.4, 4)); NA, tox = 1e17, 5e-9; cox = eoxs/tox; ps = tara(NA, 300); v, c, _ = cv(NA, tox, 300, ps, True)
    for d, st, cl in ((.0, '-', ACC), (.05, '--', ACC)): a.plot(v - d, c/cox, color=cl, lw=2, ls=st)
    pp = tara(NA, 77); v, c, _ = cv(NA, tox, 77, pp, True)
    for d, st in ((.0, '-'), (.22, '--')): a.plot(v - d, c/cox, color=COB, lw=2, ls=st)
    a.plot([], [], color=ACC, lw=2, label='300 K'); a.plot([], [], color=COB, lw=2, label=T('soğuk', 'cold')); a.plot([], [], color=BK, lw=1.6, label=T('gidiş', 'forward')); a.plot([], [], color=BK, lw=1.6, ls='--', label=T('dönüş', 'backward')); a.set_xlim(-1.2, 1); a.set_ylim(0, 1.1); a.legend(frameon=False); a.set_xlabel('$V_G-V_{FB}$ (V)'); a.set_ylabel('$C/C_{ox}$'); fmt(a); out(fig, 'k4-40-histerezis'); print('dN', .05*cox/q/1e4, .22*cox/q/1e4)
