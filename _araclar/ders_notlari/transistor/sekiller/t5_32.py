"""T5-32 şekilleri: veri sayfasından yük doğrusu ve uyumsuz yükte tepe gerilim; arka delik ve hat eni."""
from t5_31 import *


def tepe(s, V=28., Vk=4.):
    """VSWR s'de, faz boyunca savak geriliminin tepe değeri (doğrusal kaynak)."""
    g = (s - 1)/(s + 1); return V + (V - Vk)*(1 + g)


def delik(h, r):
    """Topraklama deliğinin endüktansı (pH); h, r µm."""
    q = np.hypot(r, h); return .2*(h*np.log((h + q)/r) + 1.5*(r - q))


def serit(er, Z=50.):
    """Mikroşerit w/h."""
    A = Z/60*np.sqrt((er + 1)/2) + (er - 1)/(er + 1)*(.23 + .11/er); return 8*np.exp(A)/(np.exp(2*A) - 2)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); a = ax[0]; v = np.linspace(0, 100, 300)
    for g in (1, .7, .4, .15): a.plot(v, 10.5*g*np.tanh(v/(3.2*g + .8)), color=GR, lw=1.3)
    a.plot([4, 52], [7.5, 0], color=COB, lw=2.5); a.plot(28, .4, 'o', color=COB); a.axvline(84, color=ACC, lw=1.8); a.text(82, 9.4, T('ölçülen\ndelinme', 'measured\nbreakdown'), color=ACC, ha='right', va='center', fontsize=10); a.set_xlim(0, 100); a.set_ylim(0, 11.5); a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel('$I_D$ (A)'); a = ax[1]; s = np.linspace(1, 20, 100); a.plot(s, tepe(s), color=COB, lw=2.4); a.axhline(84, color=ACC, lw=1.8); a.plot(10, tepe(10.), 'o', color=BK); a.set_ylim(40, 90); a.set_xlabel('VSWR'); a.set_ylabel(T('en kötü tepe gerilim (V)', 'worst peak voltage (V)')); fmt(*ax); out(fig, 't5-32-veri'); print('tepe', [(q, tepe(q)) for q in (1., 3., 10.)], 'RL', 24**2/2/45, 'Itepe', 2*24/(24**2/2/45), 'isi', 45/.6*.4, 'Rth', (225 - 85)/30)
    fig, a = plt.subplots(figsize=(7.4, 3.6)); h = np.linspace(20, 400, 100)
    for r, c in ((15, ACC), (30, COB), (50, MOR)): a.plot(h, delik(h, r), color=c, lw=2.3, label=f'{r} µm'); print(r, [(q, round(float(delik(q, r)), 1), round(2*np.pi*10e9*delik(q, r)*1e-3*1e-9, 2)) for q in (50, 100, 350)])
    a.legend(frameon=False, title=T('yarıçap', 'radius')); a.set_xlabel(T('taban kalınlığı (µm)', 'substrate thickness (µm)')); a.set_ylabel(T('delik endüktansı (pH)', 'via inductance (pH)')); a.set_ylim(0, None); fmt(a); out(fig, 't5-32-delik'); print('w/h SiC', serit(9.7), 'GaAs', serit(12.9)); print('ust sinir 11.2 mm', 11.2*5)
