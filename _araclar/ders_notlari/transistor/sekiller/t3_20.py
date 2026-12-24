"""T3-20 şekilleri: en büyük RF gücü için yük doğrusu, taban kalınlığı ve ısıl direnç."""
from t3_19 import *


def rth(t, k, a=250., b=100.):
    """a×b µm kaynak, 45° yayılma, t µm taban, k W/m·K: K/W."""
    z = np.linspace(0, t, 2000); y = 1/(k*(a + 2*z)*(b + 2*z)*1e-6); return float(np.sum((y[1:] + y[:-1])/2)*(z[1] - z[0]))


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(7.6, 4)); V = np.linspace(0, 19.5, 400)
    for i in (.05, .13, .21, .29, .35): a.plot(V, i*1e3*np.tanh(1.9*V/1.5)*(1 + .002*V) + 25*np.clip(V - 17.5, 0, None)**2, color=GR, lw=1.5)
    a.plot([1.5, 18], [350, 0], color=ACC, lw=2.4); a.plot([9.75], [175], 'o', color=ACC, ms=8); a.axvline(1.5, color=COB, lw=1, ls=':'); a.axvline(18, color=COB, lw=1, ls=':'); a.text(1.7, 415, T('$V_k$: diz', '$V_k$: knee'), color=COB); a.text(17.8, 415, T('$V_{br}$: delinme', '$V_{br}$: breakdown'), color=COB, ha='right'); a.text(10.1, 186, T('çalışma noktası', 'operating point'), color=ACC); a.set_ylim(0, 450); a.set_xlim(0, 20); a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel('$I_D$ (mA/mm)'); fmt(a); out(fig, 't3-20-yuk')
    t = np.linspace(20, 600, 100); fig, a = plt.subplots(figsize=(7.4, 3.9))
    for k, c, l in ((46, COB, 'GaAs'), (150, MOR, 'Si'), (370, ACC, 'SiC')): a.plot(t, [2*rth(x, k) for x in t], color=c, lw=2.4, label=l); print(l, [(x, round(rth(x, k), 1), round(2*rth(x, k))) for x in (600, 100, 50)])
    a.set_xlabel(T('taban kalınlığı (µm)', 'substrate thickness (µm)')); a.set_ylabel(T('ısınma (°C)', 'temperature rise (°C)')); a.legend(frameon=False); a.set_ylim(0, None); fmt(a); out(fig, 't3-20-isi'); print('ters', 20e-6/(50*250e-6*100e-6))
    for n, I, Vb, Vk in (('GaAs', .35, 18, 1.5), ('GaN', 1., 100, 5)): p = I*(Vb - Vk)/8; r = (Vb - Vk)/I; print(n, 'W/mm', p, 'RL ohm mm', r, '10W en mm', 10/p, 'RL', r/(10/p))
