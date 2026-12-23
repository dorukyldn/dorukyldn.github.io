from k7_61 import *

if __name__ == '__main__':
    ce = .233 + .164 + .0032; x = np.linspace(0, 1, 100); fig, a = plt.subplots(figsize=(8, 4))
    for ft, ci, c, l in ((367, .352, ACC, '300 K'), (494, .356, COB, T('5,5 K', '5.5 K'))): gm = 2*np.pi*ft*1e9*(ci + ce)*1e-15; y = gm/(2*np.pi*(ci + ce*(1 - x))*1e-15)/1e9; a.plot(100*x, y, color=c, lw=2.4, label=l); print(l, 'gm mS/um', gm*1e3, 'dis pay', ce/(ci + ce), 'ic fT', y[-1], '%50', y[50])
    fmt(a); a.set_ylim(0, 1150); a.set_xlabel(T('azaltılan dış sığa (%)', 'extrinsic capacitance removed (%)')); a.set_ylabel('$f_T$ (GHz)'); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-62-sig'); print('fmax bek', np.sqrt(494/367*338/231))
    fig, a = plt.subplots(figsize=(8, 3.9)); xt = [300, 70, 5.5]
    for v, c, l in (((338, 285, 231), ACC, T('kapı direnci', 'gate resistance')), ((.12, .09, .075), MOR, T('kapı–kaynak iç direnci', 'intrinsic gate–source resistance')), ((.352, .355, .356), COB, T('kapı–kaynak iç sığası', 'intrinsic gate–source capacitance')), ((.233,)*3, GR, T('kapı–kaynak dış sığası', 'extrinsic gate–source capacitance'))): v = np.array(v); a.plot(xt, 100*v/v[0], 'o-', color=c, lw=2.2, label=l)
    fmt(a); a.set_ylim(40, 118); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T("300 K'e oran (%)", 'relative to 300 K (%)')); a.legend(frameon=False, fontsize=9.5, loc='lower right'); out(fig, 'k7-62-oge')
