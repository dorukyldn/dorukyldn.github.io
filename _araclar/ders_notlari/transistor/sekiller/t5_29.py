"""T5-29 şekilleri: Johnson sınırı ve besleme gerilimiyle güç/yük direnci."""
from t4_28 import *

MZ = {'Si': (.3, 1.0), 'GaAs': (.4, 1.2), 'InP': (.5, 1.4), 'SiC': (3., 2.0), 'GaN': (3.3, 2.5)}   # MV/cm, 1e7 cm/s


def jfm(m):
    """Ec·v/2π, THz·V."""
    E, v = MZ[m]; return E*1e6*v*1e7/(2*np.pi)/1e12


def guc(Vd, I, Vk):
    """A sınıfı: güç yoğunluğu (W/mm) ve birim enin yük direnci (ohm·mm)."""
    return I*(Vd - Vk)/4, 2*(Vd - Vk)/I


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(7.8, 4.3)); f = np.logspace(9, 12, 50)
    for m, c in (('Si', GR), ('GaAs', MOR), ('InP', BK), ('GaN', ACC)): j = jfm(m)*1e12; a.loglog(f/1e9, j/f, color=c, lw=2.4); print(m, j/1e12, 'f@100V GHz', j/100/1e9); u = {'Si': 1.6, 'GaAs': 5.5, 'InP': 24, 'GaN': 30}[m]; a.text(u, j/(u*1e9)*(1.35 if m not in ('Si',) else .5), m, color=c, fontsize=12)
    a.set_ylim(1, 5000); a.set_xlabel(T('kesim frekansı (GHz)', 'cut-off frequency (GHz)')); a.set_ylabel(T('delinme gerilimi (V)', 'breakdown voltage (V)')); a.axhline(100, color=GR, lw=1, ls=':'); fmt(a); a.set_xticks([1, 10, 100, 1000]); a.set_xticklabels(['1', '10', '100', '1000']); a.set_yticks([1, 10, 100, 1000]); a.set_yticklabels(['1', '10', '100', '1000']); out(fig, 't5-29-johnson'); print('SiC', jfm('SiC'))
    for n, V, I, k in (('pHEMT', 8, .6, 1), ('GaN28', 28, 1, 4), ('GaN50', 50, 1, 4)): p, r = guc(V, I, k); print(n, p, 'W/mm', r, 'ohm mm; 50 W icin en', 50/p, 'RL', r/(50/p), 'isi W/mm %60', p/.6*.4)
    print('Rth 1 mm (10x100um) taban 100um', [(n, round(rth(100, k, 100, 40)/1, 1)) for n, k in (('SiC', 370), ('Si', 140), ('safir', 35))])
    fig, a = plt.subplots(figsize=(7.4, 3.6)); V = np.linspace(8, 100, 100); a.plot(V, [guc(v, 1, 4)[1]*guc(v, 1, 4)[0]/50 for v in V], color=ACC, lw=2.4); a.axhline(50, color=GR, lw=1.2, ls=':'); a.set_ylim(0, 100); a.text(10, 53, '50 Ω', color=GR)
    for v in (28, 50): y = guc(v, 1, 4)[1]*guc(v, 1, 4)[0]/50; a.plot(v, y, 'o', color=BK, ms=6); a.text(v - 1.5, y + 4, f'{v} V', color=BK, ha='right')
    a.set_xlabel(T('besleme gerilimi (V)', 'supply voltage (V)')); a.set_ylabel(T('50 W için yük (Ω)', 'load for 50 W (Ω)')); fmt(a); out(fig, 't5-29-yuk')
