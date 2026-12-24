"""T5-33 şekilleri: diz geriliminin verime etkisi; silisyum üstünde GaN pulunun eğilmesi."""
from t5_32 import *


def egil(tf, D, ts, gerilme):
    """Stoney: film tf (µm), pul çapı D (mm), kalınlık ts (µm), gerilme (Pa) -> eğilme (µm)."""
    k = 6*gerilme*tf*1e-6/(229e9*(ts*1e-6)**2); return k*(D*.5e-3)**2/2*1e6


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(7.6, 3.8)); V = np.logspace(np.log10(3), 2, 200)
    for k, c in ((.5, COB), (1., MOR), (4., ACC)): a.semilogx(V, 100*np.clip((V - k)/V, 0, None), color=c, lw=2.4, label=dec(k) + ' V'); print(k, [(v, round(100*(v - k)/v)) for v in (3.5, 28, 50)])
    a.axvline(3.5, color=GR, lw=1.2, ls=':'); a.axvline(28, color=GR, lw=1.2, ls=':'); a.legend(frameon=False, title=T('diz gerilimi', 'knee voltage'), loc='lower right'); a.set_xlabel(T('besleme (V)', 'supply (V)')); a.set_ylabel(T('verim çarpanı (%)', 'efficiency factor (%)')); a.set_ylim(0, 105); fmt(a); a.set_xticks([3.5, 10, 28, 50, 100]); a.set_xticklabels([dec(3.5), '10', '28', '50', '100']); a.minorticks_off(); out(fig, 't5-33-diz')
    s = 450e9*3e-6*1000; print('gerilme GPa', s/1e9); fig, a = plt.subplots(figsize=(7.6, 3.6)); t = np.linspace(0, 3, 50)
    for D, ts, c in ((100, 525, COB), (150, 675, MOR), (200, 725, ACC)): a.plot(t, egil(t, D, ts, s), color=c, lw=2.3, label=f'{D} mm'); print(D, egil(2., D, ts, s))
    a.axhspan(0, 50, color=GR, alpha=.2, lw=0); a.text(2.98, 62, T('işlenebilir', 'processable'), color=GR, ha='right'); a.legend(frameon=False, title=T('pul çapı', 'wafer size')); a.set_xlabel(T('GaN kalınlığı (µm)', 'GaN thickness (µm)')); a.set_ylabel(T('eğilme (µm)', 'bow (µm)')); a.set_ylim(0, None); fmt(a); out(fig, 't5-33-egilme')
    Cq = .2*9.109e-31*(1.602e-19)**2/(np.pi*(1.0546e-34)**2); print('Cq uF/cm2', Cq*100, 'esdeger nm', 8.9*8.854e-12/Cq*1e9); print('30 GHz 1 mm derece', 360/(3e8/30e9/np.sqrt(2.6)*1e3), '3GHz', 36/(3e8/30e9/np.sqrt(2.6)*1e3))
