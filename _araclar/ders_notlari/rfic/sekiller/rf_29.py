"""RF-29 şekilleri: varaktörlü VCO, varaktör C-V ve f-V eğrisi, doğrusal zamanla değişmez (LTI) gürültü analizi ve Leeson eğrisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Varaktörlü VCO
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
m1 = d.add(elm.AnalogNFet().theta(0).at((0, 3)))
m2 = d.add(elm.AnalogNFet().theta(0).at((3, 3)).reverse())
d.add(elm.Line().at(m1.drain).up(0.6)); d.add(elm.Line().at(m2.drain).up(0.6))
d.add(elm.Dot().at((0, 3.6))); d.add(elm.Dot().at((3, 3.6)))
d.add(elm.Varactor().at((1.5, 3.6)).to((0, 3.6))); d.add(elm.Varactor().at((1.5, 3.6)).to((3, 3.6)))
d.add(elm.Dot().at((1.5, 3.6))); d.add(elm.Line().at((1.5, 3.6)).up(0.6)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((1.5, 4.3)).label('$V_{ctrl}$', loc='top'))
d.add(elm.Inductor2(loops=3).at((0, 3.6)).up(1.8).label('$L$', loc='bottom'))
d.add(elm.Inductor2(loops=3).at((3, 3.6)).up(1.8).label('$L$', loc='top'))
d.add(elm.Line().at((0, 5.4)).to((3, 5.4))); d.add(elm.Vdd().at((2.3, 5.4)).label('$V_{DD}$'))
d.add(elm.Dot().at((0, 3.25))); d.add(elm.Dot().at((3, 3.25)))
d.add(elm.Line().at(m1.gate).to((3, 3.25))); d.add(elm.Line().at(m2.gate).to((0, 3.25)))
d.add(elm.Line().at(m1.source).to(m2.source)); d.add(elm.Dot().at((1.5, m1.source[1])))
d.add(elm.SourceI().at((1.5, m1.source[1])).down(1.3).label('$I_0$', loc='bottom')); d.add(elm.Ground())
save_sd(d, str(OUT / f"rf-29-vco{SUF}.svg"))

# 2) Varaktör C-V ve frekans ayarı (VARSAYIM: Cj0 = 0,5 pF, m = 0,5, φ = 0,8 V, VDD = 1,2 V, L = 1 nH)
V = np.linspace(0, 1.2, 200)
Cj = 0.5/np.sqrt(1 + (1.2 - V)/0.8)   # V = Vctrl, ters kutuplama VDD - Vctrl
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0))
axs[0].plot(V, Cj, color=COB, lw=2); axs[0].set_xlabel('$V_{ctrl}$ (V)'); axs[0].set_ylabel('$C_j$ (pF)')
axs[0].set_title(T('varaktör sığası', 'varactor capacitance'), fontsize=10)
L = 1e-9
for Cf, ls, lab in ((0.0, '-', T('yalnız varaktör', 'varactor only')), (0.7, '--', T('+ 0,7 pF sabit', '+ 0.7 pF fixed'))):
    f = 1/(2*np.pi*np.sqrt(L*(Cf + Cj/2)*1e-12))/1e9
    axs[1].plot(V, f/f.max(), color=COB, lw=2, ls=ls, label=lab)
axs[1].set_xlabel('$V_{ctrl}$ (V)'); axs[1].set_ylabel('$f/f_{max}$'); axs[1].legend(fontsize=8)
axs[1].set_title(T('salınım frekansı', 'oscillation frequency'), fontsize=10)
for a in axs: a.grid(alpha=0.3)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-29-varaktor{SUF}.svg"))

# 3) LTI gürültü analizi: |V+|^2 / in^2 = (|Y|^2 + gm^2)/|Y^2 - gm^2|^2
f0 = 5e9; w0 = 2*np.pi*f0; C = 1/(w0**2*L); Rp = 158.5    # yarım devre R' (diferansiyel 317 Ω'un yarısı)
f = np.linspace(3e9, 7e9, 4001); w = 2*np.pi*f
Y = 1/(1j*w*L) + 1j*w*C + 1/Rp
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for r, ls in ((0.9, ':'), (0.99, '--'), (0.999, '-')):
    gm = r/Rp
    H = (np.abs(Y)**2 + gm**2)/np.abs(Y**2 - gm**2)**2
    ax.semilogy(f/1e9, H, color=COB, ls=ls, lw=1.6, label=f'$g_m R\' = {fmt(str(r))}$')
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel(r'$\overline{v^2_+}/\overline{i^2_n}$ ($\Omega^2$)')
ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8)
save_mpl(fig, str(OUT / f"rf-29-lti{SUF}.svg"))

# 4) Leeson: L(Δf) = 10 log[(2FkT/Ps)(f0/(2QΔf))^2 (1 + fc/Δf)] + taban
k = 1.380649e-23*300; F = 2; Q = 10; Ps = 0.4**2/(2*317); fc = 300e3
df = np.logspace(3, 9, 300)
Lf = 10*np.log10(2*F*k/Ps*((f0/(2*Q*df))**2 + 1)*(1 + fc/df))
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.semilogx(df, Lf, color=COB, lw=2)
ax.plot(1e6, -113.9, 'o', color=ACC); ax.annotate(fmt('−113.9 dBc/Hz @ 1 MHz'), (1e6, -113.9), xytext=(10, 6), textcoords='offset points', color=ACC, fontsize=9)
ax.text(2e3, -40, '$1/f^3$', fontsize=10); ax.text(2.5e5, -95, '$1/f^2$', fontsize=10); ax.text(1e8, -170, T('taban', 'floor'), fontsize=10); ax.set_ylim(-178, -25)
ax.set_xlabel(T('ofset frekansı Δf (Hz)', 'offset frequency Δf (Hz)')); ax.set_ylabel(r'$\mathcal{L}(\Delta f)$ (dBc/Hz)')
ax.grid(alpha=0.3, which='both')
save_mpl(fig, str(OUT / f"rf-29-leeson{SUF}.svg"))
