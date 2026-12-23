from k6_51 import *


def surus(tg, bicim, al=-2*np.pi*.3, det=0., n=600):
    """Üç düzeyli transmon, dönen çerçeve; pi darbesi. tg ns, al rad/ns."""
    t = (np.arange(n) + .5)*tg/n; dt = tg/n; e = np.ones(n) if bicim == 'kare' else 1 - np.cos(2*np.pi*t/tg); e = e*np.pi/(e.sum()*dt); A = np.diag([1, np.sqrt(2)], 1).astype(complex); u = np.eye(3, dtype=complex)
    d = np.gradient(e, dt) if bicim == 'drag' else 0*e
    for x, y in zip(e, d):
        c = (x + 1j*(-y/al))/2; hh = np.diag([0, det, 2*det + al]).astype(complex) + c*A + np.conj(c)*A.conj().T
        w, v = np.linalg.eigh(hh); u = (v*np.exp(-1j*w*dt)) @ v.conj().T @ u
    return np.abs(u[:, 0])**2


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8, 4.1)); tg = np.linspace(4, 40, 73)
    for b, c, l in (('kare', ACC, T('dikdörtgen darbe', 'square pulse')), ('cos', MOR, T('yumuşak darbe', 'smooth pulse')), ('drag', COB, T('yumuşak + türev düzeltmesi', 'smooth + derivative correction'))):
        y = np.array([surus(x, b, n=240)[2] for x in tg]); a.semilogy(tg, np.maximum(y, 1e-9), color=c, lw=2.2, label=l); print(l, [(x, float(surus(x, b, n=240)[2])) for x in (10, 20, 30)])
    fmt(a); a.set_ylim(1e-7, 1); a.set_yticks([1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁶', '10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('darbe süresi (ns)', 'pulse duration (ns)')); a.set_ylabel(T('2 düzeyine sızma', 'leakage to level 2')); a.legend(frameon=False, fontsize=10, loc='upper right'); out(fig, 'k6-52-sizma')
    f = np.linspace(-250, 250, 1001); fig, a = plt.subplots(figsize=(8, 3.8))
    for t, c in ((10, ACC), (50, COB)): W = 1e3/(2*t); G = np.sqrt(W**2 + f**2); a.plot(f, (W/G)**2*np.sin(np.pi*G*t*1e-3)**2, color=c, lw=2.2, label=T(f'{t} ns darbe', f'{t} ns pulse')); print(t, 'W MHz', W, '100 MHz üst sınır', W**2/(W**2 + 1e4))
    fmt(a); a.set_xlabel(T('komşu kübitin frekans farkı (MHz)', 'frequency difference of the neighbour (MHz)')); a.set_ylabel(T('dönme olasılığı', 'flip probability')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-52-komsu')
