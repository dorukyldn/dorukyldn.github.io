"""A4-21 şekilleri: dielektrik sabitinin boy, band ve kazanca etkisi; TM10 ve TM30 kiplerinin E düzlemi örüntüsü."""
from ortak import *
from yama import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 3, figsize=(10.6, 3.4)); e = np.r_[1, 1.1, np.linspace(1.3, 10, 40)]; r = []
    for er in e:
        h = 1.59e-3; W = 53.3e-3/np.sqrt((er + 1)/2)*1.0; L = .47*C0/3e9/np.sqrt(er)
        for _ in range(30): L *= f0(er, W, L, h)/3e9
        q = Q(er, W, L, h, 3e9, .001); r.append((L*1e3, q[3]*3e3, 10*np.log10(D(L, W, 3e9)*q[1]), q[1]))
    r = np.array(r)
    for a, i, n in zip(ax, (0, 1, 2), (T('L (mm)', 'L (mm)'), T('band (MHz)', 'bandwidth (MHz)'), T('kazanç (dB)', 'gain (dB)'))): a.plot(e, r[:, i], color=(COB, ACC, BK)[i], lw=2.3); a.set_xlabel('εᵣ'); a.set_title(n, fontsize=11.5)
    for v in (1, 2.55, 4.3, 9.8): i = abs(e - v).argmin(); print(e[i], r[i])
    fmt(*ax); fig.subplots_adjust(wspace=.3); out(fig, 'a4-21-dielektrik')
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.3), subplot_kw={'projection': 'polar'}); t = np.radians(np.linspace(-89.9, 89.9, 721))
    for a, m in zip(ax, (1, 3)):
        for er, c in ((2.32, COB), (9.8, ACC)): L = m*C0/2/3e9/np.sqrt(ee(er, .03, 1.59e-3)); v = 20*np.log10(alan(L, L/1.5, 3e9, t, 0)[0] + 1e-9); print(m, er, 'L/lam0', L*3e9/C0, 'ufuk', v[0], 'HPBW', np.degrees(np.ptp(t[(v > -3) & (abs(t) < .9)])), 'sıfır', np.degrees(abs(t[v.argmin()])), 'D', 10*np.log10(D(L, L/1.5, 3e9))); a.plot(t, np.maximum(v, -30) + 30, color=c, lw=2.2, label='εᵣ = ' + (f'{er:g}'.replace('.', ',') if LANG == 'tr' else f'{er:g}'))
        a.set_theta_zero_location('N'); a.set_theta_direction(-1); a.set_thetamin(-90); a.set_thetamax(90); a.set_rlim(0, 31); a.set_rticks([10, 20, 30]); a.set_yticklabels(['−20', '−10', '0 dB'], fontsize=8.5); a.set_title(('TM₁₀', 'TM₃₀')[m > 1], fontsize=12, pad=0); a.tick_params(labelsize=9)
    ax[0].legend(frameon=False, fontsize=10, loc='upper center', bbox_to_anchor=(1.1, .1), ncol=2); out(fig, 'a4-21-kip')
    for h in (1.59e-3, 3.18e-3): W, L = .04, .03; f = f0(2.55, W, L, h); q = Q(2.55, W, L, h, f, .001); print('h', h, f/1e9, 'BW%', q[3]*100, 'verim', q[1], 'h/lam', h*f/C0, 'sınır', .3/2/np.pi/np.sqrt(2.55), 'Lprob nH', [2e-7*h*(np.log(4*h/d) - 1 + 0)*1e9 for d in (1.2e-3, 3e-3)], 'kX', [60*2*np.pi*f/C0*h*np.log(2*C0/np.pi/f/d/np.sqrt(2.55)/1.781*1) for d in (1.2e-3, 3e-3)])
    for td in (.001, .01, .02): q = Q(2.55, .04, .03, 1.59e-3, f0(2.55, .04, .03, 1.59e-3), td); print('tan', td, 'BW%', q[3]*100, 'verim', q[1], 10*np.log10(q[1]), 'R', q[2])
    for l, w in ((101, 79), (79, 101)): print('712/913?', [f0(4.3, w*1e-3, l*1e-3, 1.59e-3)/1e6])
