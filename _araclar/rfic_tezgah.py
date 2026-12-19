"""RFIC Tezgâhı: Chatterjee CMOS RF Entegre Devreler ders notlarına bağlı etkileşimli modüller.

On iki modül, kursun 40 dersini sırayla kapsar: yansıma ve iletim hattı, empedans uydurma,
RLC tankı, spiral endüktör, MOSFET fT ve geniş bant kuvvetlendirici, LNA, mikser ve frekans
planı, LC VCO ve faz gürültüsü, PLL, fractional-N ve delta-sigma, güç kuvvetlendiricisi,
alıcı bütçesi. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı (MNA, ABCD,
zaman adımlı benzetim) yan yana verilir. Değerler öğretim amaçlı örnektir.
Ortak JS yardımcıları (mna, plot, eng, kv, Z şema kütüphanesi) analog.py'den alınır.
"""

from etkilesimli import COMMON_JS, head
import analog as AN

N = "../../ders-notlari/rfic/"

_j = AN.JS
HELPERS = _j[:_j.index("// ================================================================ 1. tek")]
ZLIB = _j[_j.index("const Z={"):_j.index("\n", _j.index("const draw="))]


def _ln(codes):
    return " · ".join(f'<a href="{N}rf-{c:02d}.html">RF-{c:02d}</a>' for c in codes)


def _f(i, lab, v, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<label{c}><span>{lab}</span><input id="{i}" value="{v}" inputmode="decimal"></label>'


def _seg(i, opts):
    return f'<div class="seg" id="{i}">' + "".join(
        f'<button data-v="{v}" aria-pressed="{"true" if k == 0 else "false"}">{l}</button>' for k, (v, l) in enumerate(opts)) + "</div>"


def tezgah(t, b):
    def sec(sid, n, tr, en, ntr, nen, row, sch_h, fields, figs, lect, extra_tr="", extra_en=""):
        f = "".join(f'<figure class="an-fig"><svg id="{fid}" viewBox="0 0 720 {h}" role="img" aria-label="{fid}"></svg></figure>' for fid, h in figs)
        if len(figs) == 2:
            f = f'<div class="an-two">{f}</div>'
        r = f'<div class="row">{row}</div>' if row else ""
        ex = (" " + t(extra_tr, extra_en)) if extra_tr else ""
        return f"""
<section class="tool" id="{sid}">
<h2>{n} · {t(tr, en)}</h2>
<p class="note">{t(ntr, nen)}</p>
{r}<div class="an-grid"><figure class="an-sch"><svg id="{sid}Sch" viewBox="0 0 300 {sch_h}" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">{fields}</div></div></div>
{f}
<div class="out" id="{sid}Out"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {_ln(lect)}.{ex}</p>
</section>"""

    mods = [("hat", "1", "Yansıma ve iletim hattı", "Reflection and lines"), ("uyd", "2", "Empedans uydurma", "Matching"),
            ("tank", "3", "RLC tankı", "RLC tank"), ("spir", "4", "Spiral endüktör", "Spiral inductor"),
            ("genis", "5", "f<sub>T</sub> ve geniş bant", "f<sub>T</sub> and wideband"), ("lna", "6", "LNA", "LNA"),
            ("mix", "7", "Mikser ve frekans planı", "Mixer and frequency plan"), ("vco", "8", "LC VCO", "LC VCO"),
            ("pll", "9", "PLL", "PLL"), ("frac", "10", "Fractional-N ve ΔΣ", "Fractional-N and ΔΣ"),
            ("pa", "11", "Güç kuvvetlendiricisi", "Power amplifier"), ("btc", "12", "Alıcı bütçesi", "Receiver budget")]
    nav = "".join(f'<a href="#{i}">{n} · {t(a, e)}</a>' for i, n, a, e in mods)
    body = head(t, b, t("Araçlar · RFIC", "Tools · RFIC"), "RFIC <em>Tezgâhı</em>", "RFIC <em>Bench</em>",
                "CMOS RF Entegre Devreler dersinin 40 bölümüne bağlı etkileşimli eşlikçi. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana durur: düğüm analizi, ABCD zinciri ya da zaman adımlı benzetim. Aradaki fark, formülün hangi yaklaşımı yaptığını gösterir.",
                "An interactive companion to all 40 lectures of the CMOS RF Integrated Circuits course. Each module shows the hand formula from the lecture notes next to the page's own calculation: nodal analysis, an ABCD chain or a time-stepped simulation. The difference shows which approximation the formula makes.")
    body += f"""
<nav class="jump" style="margin-top:26px">{nav}</nav>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>"""

    body += sec("hat", "1", "Yansıma ve iletim hattı", "Reflection and transmission lines",
                "Kaynak, hat ve yükten oluşan devre. Yansıma katsayısı, VSWR ve hattın girişinde görülen empedans frekansla birlikte hesaplanır. İkinci grafik basamak girişte yükteki gerilimi gösterir: yansımalar hat boyunca gidip gelir ve gerilim kademeli olarak son değerine oturur.",
                "Source, line and load. The reflection coefficient, VSWR and the impedance seen at the line input are computed across frequency. The second plot shows the load voltage for a step input: reflections bounce along the line and the voltage settles in steps.",
                "", 200,
                _f("hR0", "Z<sub>0</sub> (Ω)", 50) + _f("hRS", "R<sub>S</sub> (Ω)", 20) + _f("hRL", "R<sub>L</sub> (Ω)", 150) + _f("hXL", "X<sub>L</sub> (Ω)", 0)
                + _f("hF", "f (GHz)", 2.4) + _f("hLen", t("Uzunluk (mm)", "Length (mm)"), 20) + _f("hEr", "ε<sub>eff</sub>", 4),
                [("hatP1", 300), ("hatP2", 300)], [2, 3, 10, 11],
                "Basamak cevabında yükün yalnız direnç kısmı (R<sub>L</sub>) kullanılır.", "The step response uses only the resistive part of the load (R<sub>L</sub>).")

    body += sec("uyd", "2", "Empedans uydurma", "Impedance matching",
                "Alçak geçiren L, π ve T ağları. L ağında Q, direnç oranıyla belirlenir; π ve T ağında Q serbest seçilir ve bant genişliği buna göre daralır. Elemanlar ders formülleriyle bulunur, sonra ağ ABCD zinciriyle frekans boyunca çözülür.",
                "Low-pass L, π and T networks. In the L network Q is fixed by the resistance ratio; in π and T networks Q is a free choice and the bandwidth narrows with it. Elements come from the lecture formulas, then the network is solved across frequency with an ABCD chain.",
                _seg("uTop", [("l", "L"), ("pi", "π"), ("t", "T")]), 170,
                _f("uRS", "R<sub>S</sub> (Ω)", 50) + _f("uRL", "R<sub>L</sub> (Ω)", 5) + _f("uF", "f<sub>0</sub> (GHz)", 2.4) + _f("uQ", "Q (π, T)", 5, "uq"),
                [("uydP", 300)], [3, 4, 5, 6])

    body += sec("tank", "3", "RLC tankı ve Q", "RLC tank and Q",
                "Endüktörün seri kaybı r, seri-paralel dönüşümle tank uçlarında R<sub>p</sub> = r(1+Q<sup>2</sup>) olarak görünür. Empedans eğrisi tam devreden, rezonans ve bant genişliği el formülünden. Akım darbesiyle uyarılan tank Q/π kadar salınım boyunca söner.",
                "The inductor's series loss r appears across the tank as R<sub>p</sub> = r(1+Q<sup>2</sup>) through the series-parallel transformation. The impedance curve comes from the full circuit, resonance and bandwidth from the hand formula. A tank kicked by a current impulse rings for about Q/π cycles.",
                "", 200,
                _f("kL", "L (nH)", 2) + _f("kC", "C (pF)", 2) + _f("kr", "r (Ω)", 1.5) + _f("kR", t("R<sub>yük</sub> (Ω, 0 = yok)", "R<sub>load</sub> (Ω, 0 = none)"), 0),
                [("tankP1", 300), ("tankP2", 300)], [3, 4])

    body += sec("spir", "4", "Spiral endüktör", "Spiral inductor",
                "Kare, altıgen ya da sekizgen spiral. Endüktans değiştirilmiş Wheeler formülüyle, direnç deri etkisiyle, alt tabana kapasitans oksit kalınlığıyla hesaplanır. Q eğrisi bu π modelin tek port çözümüdür: Q önce frekansla artar, deri etkisi ve kapasitansla düşer, öz rezonansta sıfırlanır.",
                "Square, hexagonal or octagonal spiral. Inductance from the modified Wheeler formula, resistance with skin effect, capacitance to the substrate from the oxide thickness. The Q curve is the one-port solution of this π model: Q rises with frequency, then falls with skin effect and capacitance and reaches zero at self-resonance.",
                _seg("sGeo", [("k", t("Kare", "Square")), ("h", t("Altıgen", "Hexagonal")), ("o", t("Sekizgen", "Octagonal"))]), 220,
                _f("sN", t("Sarım n", "Turns n"), 3) + _f("sD", "d<sub>dış</sub> (µm)", 200) + _f("sW", "w (µm)", 10) + _f("sS", "s (µm)", 2)
                + _f("sR", "R<sub>□</sub> (mΩ/□)", 10) + _f("sT", t("Metal kalınlığı (µm)", "Metal thickness (µm)"), 3) + _f("sOx", "t<sub>ox</sub> (µm)", 5),
                [("spirP", 300)], [7, 8, 9])

    body += sec("genis", "5", "MOSFET f<sub>T</sub> ve geniş bant kuvvetlendirici", "MOSFET f<sub>T</sub> and wideband amplifier",
                "Boyut ve akımdan g<sub>m</sub>, kapasitanslar, f<sub>T</sub> ve f<sub>max</sub>. Altta bu transistörle ortak kaynaklı kat: bant genişliği açık devre zaman sabitleriyle tahmin edilir ve tam çözümle karşılaştırılır. Yük direncine seri endüktör (shunt peaking) eklemek bant genişliğini artırır.",
                "g<sub>m</sub>, capacitances, f<sub>T</sub> and f<sub>max</sub> from size and current. Below, a common-source stage with this device: bandwidth estimated with open-circuit time constants and compared with the full solution. An inductor in series with the load resistor (shunt peaking) extends the bandwidth.",
                _seg("gPk", [("0", t("Peaking yok", "No peaking")), ("0.41", "m = 0.41"), ("0.71", "m = 0.71")]), 220,
                _f("gW", "W (µm)", 40) + _f("gL", "L (nm)", 65) + _f("gI", "I<sub>D</sub> (mA)", 4) + _f("gNf", t("Parmak sayısı", "Fingers"), 8)
                + _f("gRs", "R<sub>sig</sub> (Ω)", 50) + _f("gRD", "R<sub>D</sub> (Ω)", 200) + _f("gCL", "C<sub>L</sub> (fF)", 100),
                [("genisP", 300)], [12, 13, 14, 15, 16, 17, 18, 19],
                "Model (VARSAYIM, 65 nm sınıfı öğretim değerleri): µ<sub>n</sub>C<sub>ox</sub> = 300 µA/V², C<sub>ox</sub> = 15 fF/µm², C<sub>ov</sub> = 0.3 fF/µm, C<sub>db</sub> = 0.5 fF/µm, kapı R<sub>□</sub> = 8 Ω/□, kare yasası; kısa kanalda g<sub>m</sub> abartılı çıkar. m = L/(R<sub>D</sub><sup>2</sup>C).",
                "Model (ASSUMPTION, teaching values of a 65 nm class): µ<sub>n</sub>C<sub>ox</sub> = 300 µA/V², C<sub>ox</sub> = 15 fF/µm², C<sub>ov</sub> = 0.3 fF/µm, C<sub>db</sub> = 0.5 fF/µm, gate R<sub>□</sub> = 8 Ω/□, square law; in short channels g<sub>m</sub> comes out too high. m = L/(R<sub>D</sub><sup>2</sup>C).")

    body += sec("lna", "6", "Endüktif dejenerasyonlu LNA", "Inductively degenerated LNA",
                "Kaynak endüktörü L<sub>s</sub> girişte gürültüsüz bir gerçek kısım üretir: R<sub>in</sub> = ω<sub>T</sub>L<sub>s</sub>. L<sub>g</sub> rezonansı f<sub>0</sub>'a getirir, çıkış tankı yükü taşır. Elemanlar ders formülleriyle bulunur; giriş yansıması ve kazanç tam küçük sinyal devresinin çözümüdür.",
                "The source inductor L<sub>s</sub> creates a noiseless real part at the input: R<sub>in</sub> = ω<sub>T</sub>L<sub>s</sub>. L<sub>g</sub> brings the resonance to f<sub>0</sub> and an output tank carries the load. Elements come from the lecture formulas; input reflection and gain are solved from the full small-signal circuit.",
                "", 230,
                _f("lF", "f<sub>0</sub> (GHz)", 2.4) + _f("lGm", "g<sub>m</sub> (mS)", 40) + _f("lC", "C<sub>gs</sub> (fF)", 300) + _f("lRS", "R<sub>S</sub> (Ω)", 50)
                + _f("lLD", "L<sub>D</sub> (nH)", 3) + _f("lQD", t("Tank Q", "Tank Q"), 8) + _f("lQg", t("L<sub>g</sub> Q", "L<sub>g</sub> Q"), 15) + _f("lGa", "γ", 1),
                [("lnaP", 300)], [20, 21, 22, 23, 24],
                "Gürültü formülü ders notundaki biçimdir: F = 1 + 4γ g<sub>m</sub>R<sub>S</sub>(ω<sub>0</sub>/ω<sub>T</sub>)<sup>2</sup>, kapı gürültüsü ihmal edilir; L<sub>g</sub> kaybı ayrıca eklenir.",
                "The noise formula is the form in the lecture notes: F = 1 + 4γ g<sub>m</sub>R<sub>S</sub>(ω<sub>0</sub>/ω<sub>T</sub>)<sup>2</sup>, gate noise neglected; the loss of L<sub>g</sub> is added separately.")

    body += sec("mix", "7", "Mikser ve frekans planı", "Mixer and frequency plan",
                "RF ve LO'dan ara frekans ve imaj frekansı bulunur; spektrumda m·LO ± n·RF ürünleri gösterilir ve IF bandına düşen sahte ürünler işaretlenir. I/Q (Hartley) yapıda imaj bastırma oranı kazanç ve faz uyumsuzluğundan hesaplanır. Gilbert hücresinin dönüşüm kazancı (2/π)g<sub>m</sub>R<sub>L</sub>'dir.",
                "IF and image frequency follow from RF and LO; the spectrum shows m·LO ± n·RF products and marks spurs that land in the IF band. For an I/Q (Hartley) structure the image rejection ratio follows from gain and phase mismatch. The Gilbert cell's conversion gain is (2/π)g<sub>m</sub>R<sub>L</sub>.",
                _seg("xSide", [("lo", t("LO altta", "Low-side LO")), ("hi", t("LO üstte", "High-side LO"))]), 200,
                _f("xRF", "f<sub>RF</sub> (MHz)", 2440) + _f("xIF", "f<sub>IF</sub> (MHz)", 200) + _f("xBW", t("IF bant genişliği (MHz)", "IF bandwidth (MHz)"), 20)
                + _f("xE", t("Kazanç hatası ε (%)", "Gain error ε (%)"), 1) + _f("xTh", t("Faz hatası (°)", "Phase error (°)"), 2)
                + _f("xGm", "g<sub>m</sub> (mS)", 10) + _f("xRLd", "R<sub>L</sub> (Ω)", 500),
                [("mixP", 300)], [25, 26, 27])

    body += sec("vco", "8", "Çapraz bağlı LC VCO", "Cross-coupled LC VCO",
                "Tank kaybı R<sub>p</sub> = Q·ωL, çapraz bağlı çiftin −2/g<sub>m</sub> direnci bu kaybı karşılarsa salınım başlar. Varaktör ayar aralığını, kuyruk akımı genliği (akım sınırlı bölge) belirler. Faz gürültüsü Leeson modeliyle çizilir.",
                "Tank loss is R<sub>p</sub> = Q·ωL; the cross-coupled pair's −2/g<sub>m</sub> resistance starts the oscillation if it cancels this loss. The varactor sets the tuning range, the tail current sets the amplitude (current-limited region). Phase noise is drawn with Leeson's model.",
                "", 230,
                _f("vL", "L (nH)", 1.5) + _f("vC", t("Sabit C (pF)", "Fixed C (pF)"), 1.2) + _f("vCmin", "C<sub>var,min</sub> (pF)", 0.4) + _f("vCmax", "C<sub>var,max</sub> (pF)", 1.2)
                + _f("vQ", t("Tank Q", "Tank Q"), 10) + _f("vI", "I<sub>0</sub> (mA)", 4) + _f("vGm", "g<sub>m</sub> (mS)", 20) + _f("vF", "F (dB)", 6) + _f("vFc", "f<sub>c</sub> 1/f³ (kHz)", 300),
                [("vcoP1", 300), ("vcoP2", 300)], [27, 28, 29, 30],
                "Genlik kuyruk akımıyla sınırlı NMOS çift için V = (2/π)I<sub>0</sub>R<sub>p</sub> (RF-28); besleme sınırı dikkate alınmaz. P<sub>s</sub> = V<sup>2</sup>/(2R<sub>p</sub>).",
                "Amplitude for a current-limited NMOS pair: V = (2/π)I<sub>0</sub>R<sub>p</sub> (RF-28); the supply limit is ignored. P<sub>s</sub> = V<sup>2</sup>/(2R<sub>p</sub>).")

    body += sec("pll", "9", "Charge-pump PLL", "Charge-pump PLL",
                "Faz-frekans dedektörü, charge pump, R-C-C<sub>x</sub> döngü filtresi, VCO ve ÷N. Açık çevrim kazancı, kesim frekansı ve faz payı hesaplanır; kapalı çevrimin frekans adımına cevabı zaman adımlı çözülür. b = 1 + C/C<sub>x</sub> büyüdükçe ulaşılabilir faz payı artar.",
                "Phase-frequency detector, charge pump, R-C-C<sub>x</sub> loop filter, VCO and ÷N. Open-loop gain, crossover and phase margin are computed; the closed loop's response to a frequency step is solved in time. The larger b = 1 + C/C<sub>x</sub>, the higher the achievable phase margin.",
                "", 170,
                _f("pRef", "f<sub>ref</sub> (MHz)", 10) + _f("pN", "N", 240) + _f("pI", "I<sub>CP</sub> (µA)", 100) + _f("pK", "K<sub>VCO</sub> (MHz/V)", 100)
                + _f("pR", "R (kΩ)", 10) + _f("pC", "C (pF)", 200) + _f("pCx", "C<sub>x</sub> (pF)", 15),
                [("pllP1", 300), ("pllP2", 300)], [31, 32, 33],
                "Sürekli zaman yaklaşımıdır: kesim frekansı f<sub>ref</sub>/10'un altında kalmalıdır.", "This is the continuous-time approximation: the crossover should stay below f<sub>ref</sub>/10.")

    body += sec("frac", "10", "Fractional-N bölme ve ΔΣ", "Fractional-N division and ΔΣ",
                "Kesirli bölme oranı N + k/M, bölücünün N ile N+1 arasında geçiş yapmasıyla elde edilir. Birinci dereceden akümülatör periyodik bir desen üretir ve kesirli spur'a yol açar; MASH ΔΣ modülatörü aynı ortalamayı daha karışık bir dizi ile verir ve niceleme gürültüsünü yüksek frekansa iter.",
                "A fractional ratio N + k/M comes from the divider switching between N and N+1. A first-order accumulator produces a periodic pattern and fractional spurs; a MASH ΔΣ modulator gives the same average with a busier sequence and pushes quantisation noise to high frequency.",
                _seg("qOrd", [("1", t("1. derece", "1st order")), ("2", "MASH 1-1"), ("3", "MASH 1-1-1")]), 170,
                _f("qN", "N", 40) + _f("qK", "k", 1) + _f("qM", "M", 4) + _f("qRef", "f<sub>ref</sub> (MHz)", 40),
                [("fracP1", 300), ("fracP2", 300)], [34, 35, 36])

    body += sec("pa", "11", "A, B, C sınıfı güç kuvvetlendiricisi", "Class A, B and C power amplifiers",
                "İletim açısı 2φ küçüldükçe verim artar, temel harmonik akımı ve çıkış gücü düşer. Akım dalga biçimi, ortalama ve temel bileşen ders formülleriyle; grafik sayısal Fourier integraliyle doğrulanır. Gerilim salınımı V<sub>DD</sub>'ye kadar, diz gerilimi sıfır kabul edilir.",
                "As the conduction angle 2φ shrinks, efficiency rises while the fundamental current and output power fall. The current waveform, its average and fundamental come from the lecture formulas and the plot is checked with a numerical Fourier integral. The voltage swing reaches V<sub>DD</sub> and the knee voltage is taken as zero.",
                _seg("aCls", [("360", "A"), ("180", "B"), ("120", t("C (120°)", "C (120°)")), ("x", t("Serbest", "Free"))]), 200,
                _f("aPhi", t("İletim açısı 2φ (°)", "Conduction angle 2φ (°)"), 360) + _f("aV", "V<sub>DD</sub> (V)", 1.2) + _f("aI", "I<sub>max</sub> (mA)", 200),
                [("paP1", 300), ("paP2", 300)], [37, 38, 39],
                "D sınıfı anahtarlamalı kuvvetlendiricide ideal verim %100'dür; kayıp anahtar direnci ve kapasitans şarjından gelir (RF-39).", "An ideal class D switching amplifier reaches 100% efficiency; losses come from switch resistance and capacitor charging (RF-39).")

    body += sec("btc", "12", "Alıcı bütçesi", "Receiver budget",
                "Anten → LNA → filtre → mikser → IF kuvvetlendirici. Toplam gürültü faktörü Friis formülüyle, toplam IIP3 katların girişe yansıtılmış IIP3'leriyle hesaplanır. Duyarlılık −174 dBm/Hz + 10log(B) + NF + SNR<sub>min</sub>'dir. Hangi katın baskın olduğu çubuklarda görülür.",
                "Antenna → LNA → filter → mixer → IF amplifier. Total noise figure from Friis' formula, total IIP3 from the stages' input-referred IIP3s. Sensitivity is −174 dBm/Hz + 10log(B) + NF + SNR<sub>min</sub>. The bars show which stage dominates.",
                "", 130,
                _f("bG1", "LNA G (dB)", 15) + _f("bN1", "LNA NF (dB)", 2) + _f("bI1", "LNA IIP3 (dBm)", -5)
                + _f("bG2", t("Filtre G (dB)", "Filter G (dB)"), -2) + _f("bI2", t("Filtre IIP3 (dBm)", "Filter IIP3 (dBm)"), 30)
                + _f("bG3", t("Mikser G (dB)", "Mixer G (dB)"), 10) + _f("bN3", t("Mikser NF (dB)", "Mixer NF (dB)"), 12) + _f("bI3", t("Mikser IIP3 (dBm)", "Mixer IIP3 (dBm)"), 5)
                + _f("bG4", "IF G (dB)", 20) + _f("bN4", "IF NF (dB)", 15) + _f("bI4", "IF IIP3 (dBm)", 10)
                + _f("bB", t("Bant genişliği (MHz)", "Bandwidth (MHz)"), 20) + _f("bS", "SNR<sub>min</sub> (dB)", 10),
                [("btcP", 300)], [1, 19, 22, 26, 40],
                "Pasif filtrenin NF'si kaybına eşittir (−G).", "A passive filter's NF equals its loss (−G).")

    return body + "<script>{" + COMMON_JS + HELPERS + ZLIB + JS + "}</script>"


JS = r"""
const PI=Math.PI,TAU=2*Math.PI,KB=1.380649e-23,T0=290,C0=299792458,MU0=4e-7*Math.PI,EPS0=8.854e-12;
const db=x=>20*Math.log10(x),lin10=d=>10**(d/10);
const cj=(a,b)=>[a,b],cinv=a=>cdiv([1,0],a),cpar=(a,b)=>cdiv(cmul(a,b),cadd(a,b));
const rng=(a,b,n)=>[...Array(n)].map((_,i)=>a+(b-a)*i/(n-1));
function solve(n,els,inj,w){/* genel admitans: R,C,L,G */const Y=[...Array(n)].map(()=>[...Array(n)].map(()=>[0,0])),I=[...Array(n)].map(()=>[0,0]);
 const st=(i,j,y)=>{if(i>0&&j>0)Y[i-1][j-1]=cadd(Y[i-1][j-1],y)};
 for(const e of els){if(e.t==='G'){st(e.a,e.c,[e.v,0]);st(e.a,e.d,[-e.v,0]);st(e.b,e.c,[-e.v,0]);st(e.b,e.d,[e.v,0]);continue}
  const y=e.t==='R'?[1/e.v,0]:e.t==='C'?[0,w*e.v]:e.t==='L'?[0,-1/(w*e.v)]:e.y;
  st(e.a,e.a,y);st(e.b,e.b,y);st(e.a,e.b,[-y[0],-y[1]]);st(e.b,e.a,[-y[0],-y[1]])}
 for(const [k,v] of inj)if(k>0)I[k-1]=cadd(I[k-1],v);
 for(let c=0;c<n;c++){let p=c;for(let r=c+1;r<n;r++)if(cabs(Y[r][c])>cabs(Y[p][c]))p=r;[Y[c],Y[p]]=[Y[p],Y[c]];[I[c],I[p]]=[I[p],I[c]];
  if(cabs(Y[c][c])<1e-40)return null;
  for(let r=c+1;r<n;r++){const f=cdiv(Y[r][c],Y[c][c]);for(let k=c;k<n;k++)Y[r][k]=csub(Y[r][k],cmul(f,Y[c][k]));I[r]=csub(I[r],cmul(f,I[c]))}}
 const V=Array(n);for(let r=n-1;r>=0;r--){let s=I[r];for(let k=r+1;k<n;k++)s=csub(s,cmul(Y[r][k],V[k]));V[r]=cdiv(s,Y[r][r])}
 return [[0,0],...V]}
const lnk=n=>`<a href="../../ders-notlari/rfic/rf-${String(n).padStart(2,'0')}.html">RF-${String(n).padStart(2,'0')}</a>`;
// ek şema parçaları
const ZR={
 lv:(x,y,L,l,c='')=>{const m=y+L/2;let d=`M${x} ${y}V${m-16}`;for(let i=0;i<4;i++)d+=`a5 4 0 1 1 0 8`;return `<path class="${c}" d="${d}V${y+L}"/>`+(l?`<text class="${c}" x="${x+12}" y="${m+4}">${l}</text>`:'')},
 lh:(x,y,L,l,c='')=>{const m=x+L/2;let d=`M${x} ${y}H${m-16}`;for(let i=0;i<4;i++)d+=`a4 5 0 1 1 8 0`;return `<path class="${c}" d="${d}H${x+L}"/>`+(l?`<text class="${c}" x="${m-8}" y="${y-12}">${l}</text>`:'')},
 tl:(x,y,L,l)=>`<path d="M${x} ${y-7}H${x+L}M${x} ${y+7}H${x+L}"/><rect class="tlr" x="${x}" y="${y-7}" width="${L}" height="14"/><text x="${x+L/2-12}" y="${y-13}">${l}</text>`,
 mix:(x,y)=>`<circle cx="${x}" cy="${y}" r="14"/><path d="M${x-10} ${y-10}L${x+10} ${y+10}M${x-10} ${y+10}L${x+10} ${y-10}"/>`,
 var:(x,y,L,l)=>{const m=y+L/2;return `<path d="M${x} ${y}V${m-3}M${x-10} ${m-3}h20M${x-10} ${m+3}h20M${x} ${m+3}V${y+L}M${x-13} ${m+12}L${x+13} ${m-12}"/><path class="fil" d="M${x+13} ${m-12}l-8 2 5 5z"/>`+(l?`<text x="${x+16}" y="${m+4}">${l}</text>`:'')},
 ant:(x,y)=>`<path d="M${x} ${y}V${y-26}M${x-10} ${y-36}L${x} ${y-26}L${x+10} ${y-36}M${x-10} ${y-36}H${x+10}"/>`};
const sb=s=>`<tspan dy="3" font-size="9">${s}</tspan><tspan dy="-3"></tspan>`;

// ================================================================ 1. hat
function hat(){const Z0=P('#hR0',50),RS=P('#hRS',50),RL=P('#hRL',150),XL=P('#hXL',0),f=P('#hF',2.4)*1e9,len=P('#hLen',20)*1e-3,er=P('#hEr',4);
 const vp=C0/Math.sqrt(er),td=len/vp,ZL=[RL,XL];
 const gL=cdiv(csub(ZL,[Z0,0]),cadd(ZL,[Z0,0])),G=cabs(gL),vswr=(1+G)/(1-G);
 const zin=fr=>{const t=Math.tan(TAU*fr*td);return cmul([Z0,0],cdiv(cadd(ZL,[0,Z0*t]),cadd([Z0,0],cmul([0,t],ZL))))};
 const Zi=zin(f),gi=cdiv(csub(Zi,[RS,0]),cadd(Zi,[RS,0]));
 let s='';s+=Z.vsrc(30,120,'v'+sb('S'))+Z.w([30,110],[30,70],[45,70])+Z.rh(45,70,60,'R'+sb('S'))+Z.w([105,70],[120,70])+ZR.tl(120,70,90,'Z'+sb('0')+', ℓ')+Z.w([210,70],[250,70],[250,90])
  +Z.rv(250,90,60,'Z'+sb('L'))+Z.w([250,150],[250,170],[30,170],[30,130])+Z.gnd(140,170)+Z.dot(120,70)+Z.t(96,100,'Z'+sb('in'),'par')+Z.t(212,100,'Γ'+sb('L'),'par');
 draw('#hatSch',200,s);
 const fs=rng(f/200,2*f,300),zz=fs.map(zin);
 const lim=Math.max(...zz.map(z=>Math.min(Math.abs(z[0]),2000)),...zz.map(z=>Math.min(Math.abs(z[1]),2000)),Z0)*1.05;
 plot($('#hatP1'),{x0:fs[0]/1e9,x1:fs[299]/1e9,y0:-lim,y1:lim,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'Z_in (Ω)',v:[{v:f/1e9,c:'vm',l:'f'}],h:[{v:0,c:'ref'}],
  s:[{x:fs.map(x=>x/1e9),y:zz.map(z=>Math.abs(z[0])>lim?NaN:z[0]),c:'s1',l:'Re Z_in'},{x:fs.map(x=>x/1e9),y:zz.map(z=>Math.abs(z[1])>lim?NaN:z[1]),c:'s2',l:'Im Z_in'}]});
 // basamak: kafes diyagramı
 const gs=(RS-Z0)/(RS+Z0),gl=(RL-Z0)/(RL+Z0),Vp=Z0/(RS+Z0),tmax=14*td,ts=rng(0,tmax,700);
 const vL=ts.map(tt=>{if(tt<td)return 0;const k=Math.floor((tt-td)/(2*td));let a=0;for(let i=0;i<=k;i++)a+=(gl*gs)**i;return Vp*(1+gl)*a});
 const vinf=RL/(RS+RL);
 plot($('#hatP2'),{x0:0,x1:tmax*1e12,y0:Math.min(0,...vL)-0.05,y1:Math.max(...vL,vinf)*1.15+0.02,xl:T('Zaman (ps)','Time (ps)'),yl:'v_L / v_S',h:[{v:vinf,c:'ref'}],v:[{v:td*1e12,c:'vm',l:'t_d'}],s:[{x:ts.map(x=>x*1e12),y:vL,c:'s1',l:T('yük gerilimi','load voltage')}]});
 const lam=vp/f;
 $('#hatOut').innerHTML=kv('Γ'+'<sub>L</sub>',fx(gL[0],3)+(Math.abs(gL[1])>1e-6?(gL[1]>0?' + j':' − j')+fx(Math.abs(gL[1]),3):'')+' (|Γ| = '+fx(G,3)+')')
  +kv('VSWR',fx(vswr,2))+kv(T('Geri dönüş kaybı','Return loss'),fx(-db(G),1)+' dB')+kv(T('Uyumsuzluk kaybı','Mismatch loss'),fx(-10*Math.log10(1-G*G),2)+' dB')
  +kv('ℓ/λ @ f',fx(len/lam,3)+' ('+fx(360*len/lam,1)+'°)')+kv('Z<sub>in</sub> @ f',fx(Zi[0],1)+(Zi[1]>=0?' + j':' − j')+fx(Math.abs(Zi[1]),1)+' Ω')
  +kv('t<sub>d</sub> = ℓ√ε<sub>eff</sub>/c',eng(td,'s'))+kv(T('Son değer','Final value')+' R<sub>L</sub>/(R<sub>S</sub>+R<sub>L</sub>)',fx(vinf,3))+kv('Γ<sub>S</sub>·Γ<sub>L</sub> ('+T('basamak','step')+')',fx(gs*gl,3))}
['#hR0','#hRS','#hRL','#hXL','#hF','#hLen','#hEr'].forEach(i=>$(i).addEventListener('input',hat));

// ================================================================ 2. uydurma
function uyd(){const tp=segv('#uTop'),RS=P('#uRS',50),RL=P('#uRL',5),f0=P('#uF',2.4)*1e9,w0=TAU*f0;let Qs=P('#uQ',5);$('#uyd').dataset.top=tp;
 const hi=Math.max(RS,RL),lo=Math.min(RS,RL),srcHi=RS>=RL;let els=[],qn,warn='';
 // elemanlar sıra: kaynak → yük; {k:'s'|'p', t:'L'|'C', v}
 if(tp==='l'){qn=Math.sqrt(hi/lo-1);const Xs=qn*lo,Xp=hi/qn;const sh={k:'p',t:'C',v:1/(w0*Xp)},se={k:'s',t:'L',v:Xs/w0};els=srcHi?[sh,se]:[se,sh]}
 else if(tp==='pi'){const qmin=Math.sqrt(hi/lo-1);if(Qs<qmin*1.001){warn=T('Q en az ','Q must be at least ')+fx(qmin,2)+T(' olmalı',' ');Qs=qmin*1.001}
  const Rv=hi/(Qs*Qs+1),q2=Math.sqrt(lo/Rv-1);qn=Qs;
  const Ch=1/(w0*hi/Qs),Lh=Qs*Rv/w0,Cl=1/(w0*lo/q2),Ll=q2*Rv/w0;
  const a={k:'p',t:'C',v:srcHi?Ch:Cl},s={k:'s',t:'L',v:Lh+Ll},c={k:'p',t:'C',v:srcHi?Cl:Ch};els=[a,s,c]}
 else{const qmin=Math.sqrt(hi/lo-1);if(Qs<qmin*1.001){warn=T('Q en az ','Q must be at least ')+fx(qmin,2)+T(' olmalı',' ');Qs=qmin*1.001}
  const Rv=lo*(Qs*Qs+1),q2=Math.sqrt(Rv/hi-1);qn=Qs;
  const Ll=Qs*lo/w0,Lh=q2*hi/w0,C=1/(w0*Rv/Qs)+1/(w0*Rv/q2);
  els=[{k:'s',t:'L',v:srcHi?Lh:Ll},{k:'p',t:'C',v:C},{k:'s',t:'L',v:srcHi?Ll:Lh}]}
 const zin=w=>{let Z=[RL,0];for(let i=els.length-1;i>=0;i--){const e=els[i];const z=e.t==='L'?[0,w*e.v]:[0,-1/(w*e.v)];Z=e.k==='s'?cadd(Z,z):cpar(Z,z)}return Z};
 const fs=logsp(f0/10,f0*10,400),g=fs.map(fr=>{const zi=zin(TAU*fr),G=cabs(cdiv(csub(zi,[RS,0]),cadd(zi,[RS,0])));return G});
 const s11=g.map(G=>Math.max(-50,db(G))),tg=g.map(G=>10*Math.log10(Math.max(1e-6,1-G*G)));
 let fl=NaN,fh=NaN;for(let i=1;i<fs.length;i++){if(tg[i-1]<-3&&tg[i]>=-3&&isNaN(fl))fl=fs[i];if(tg[i-1]>=-3&&tg[i]<-3&&fs[i]>f0)fh=fs[i]}
 plot($('#uydP'),{xlog:1,x0:fs[0]/1e9,x1:fs[399]/1e9,y0:-50,y1:2,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'dB',xf:v=>eng(v*1e9,'',2).replace(' ',''),h:[{v:-3,c:'vm'}],v:[{v:f0/1e9,c:'vm',l:'f0'}],lgl:1,
  s:[{x:fs.map(x=>x/1e9),y:s11,c:'s1',l:'S11'},{x:fs.map(x=>x/1e9),y:tg,c:'s2',l:T('iletilen güç','power delivered')}]});
 // şema
 let s=Z.vsrc(24,110,'')+Z.w([24,100],[24,60],[30,60])+Z.rh(30,60,40,'R'+sb('S'))+Z.w([70,60],[90,60]);let x=90;const pos=[];
 for(const e of els){if(e.k==='s'){s+=e.t==='L'?ZR.lh(x,60,50,eng(e.v,'H')):Z.ch(x,60,50,eng(e.v,'F'));x+=50}
  else{s+=Z.dot(x,60)+(e.t==='C'?Z.cv(x,60,60,eng(e.v,'F')):ZR.lv(x,60,60,eng(e.v,'H')))+Z.gnd(x,120);s+=Z.w([x,60],[x+30,60]);x+=30}}
 s+=Z.w([x,60],[260,60],[260,70])+Z.rv(260,70,50,'R'+sb('L'))+Z.gnd(260,120)+Z.w([24,120],[24,130])+Z.gnd(24,130);
 draw('#uydSch',170,s);
 const bwH=tp==='l'?2*f0/qn:2*f0/qn;
 $('#uydOut').innerHTML=(warn?kv(T('Uyarı','Warning'),warn,'bad'):'')+kv('Q',fx(qn,2)+(tp==='l'?' = √(R<sub>hi</sub>/R<sub>lo</sub> − 1)':''))
  +els.map((e,i)=>kv((e.k==='s'?T('Seri','Series'):T('Paralel','Shunt'))+' '+e.t+(i+1),eng(e.v,e.t==='L'?'H':'F'))).join('')
  +kv2(T('3 dB bant genişliği (iletilen güç)','3 dB bandwidth (power delivered)'),'≈ 2f<sub>0</sub>/Q = '+eng(bwH,'Hz'),isFinite(fl)&&isFinite(fh)?eng(fh-fl,'Hz'):'—')
  +kv('S11 @ f<sub>0</sub>',(v=>v<-60?'< −60 dB':fx(v,1)+' dB')(db(cabs(cdiv(csub(zin(w0),[RS,0]),cadd(zin(w0),[RS,0]))))))}
seg('#uTop',uyd);['#uRS','#uRL','#uF','#uQ'].forEach(i=>$(i).addEventListener('input',uyd));

// ================================================================ 3. tank
function tank(){const L=P('#kL',2)*1e-9,C=P('#kC',2)*1e-12,r=P('#kr',1.5),Rl=P('#kR',0);
 const w0=1/Math.sqrt(L*C),f0=w0/TAU,QL=w0*L/r,Rp0=r*(1+QL*QL),Rp=Rl>0?par(Rp0,Rl):Rp0,Q=Rp/(w0*L),BW=f0/Q;
 const Zf=w=>{let z=cpar([r,w*L],[0,-1/(w*C)]);if(Rl>0)z=cpar(z,[Rl,0]);return z};
 const fs=rng(f0*0.5,f0*1.5,500),zm=fs.map(fr=>cabs(Zf(TAU*fr)));const zmax=Math.max(...zm);
 let fl=NaN,fh=NaN;for(let i=1;i<fs.length;i++){if(zm[i-1]<zmax/Math.SQRT2&&zm[i]>=zmax/Math.SQRT2&&isNaN(fl))fl=fs[i];if(zm[i-1]>=zmax/Math.SQRT2&&zm[i]<zmax/Math.SQRT2)fh=fs[i]}
 plot($('#tankP1'),{x0:fs[0]/1e9,x1:fs[499]/1e9,y0:0,y1:zmax*1.1,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'|Z| (Ω)',v:[{v:f0/1e9,c:'vm',l:'f0'}],h:[{v:zmax/Math.SQRT2,c:'ref'}],s:[{x:fs.map(x=>x/1e9),y:zm,c:'s1',l:'|Z|'}]});
 // darbe sonrası serbest salınım: v(t)=V0 e^{-t/(2RpC)} cos(wd t), tam çözüm (seri r dahil) RK4
 const tmax=Math.min(2*Q,40)/f0,n=1200,dt=tmax/n;let v=1,i=0;const tv=[],vv=[],env=[];
 for(let k=0;k<=n;k++){tv.push(k*dt*1e9);vv.push(v);env.push(Math.exp(-k*dt*w0/(2*Q)));
  const fd=(v_,i_)=>[(-i_-(Rl>0?v_/Rl:0))/C,(v_-r*i_)/L];// i: endüktör akımı
  const k1=fd(v,i),k2=fd(v+dt/2*k1[0],i+dt/2*k1[1]),k3=fd(v+dt/2*k2[0],i+dt/2*k2[1]),k4=fd(v+dt*k3[0],i+dt*k3[1]);
  v+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);i+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])}
 plot($('#tankP2'),{x0:0,x1:tmax*1e9,y0:-1.05,y1:1.05,xl:T('Zaman (ns)','Time (ns)'),yl:'v / v0',s:[{x:tv,y:vv,c:'s1',l:'v(t)'},{x:tv,y:env,c:'s1d',l:'e^(−ω0t/2Q)'}]});
 draw('#tankSch',200,Z.w([60,40],[60,40])+Z.rail(40,250,30,'')+ZR.lv(70,30,70,'L')+Z.rv(70,100,60,'r','par')+Z.cv(150,30,130,'C')+(Rl>0?Z.rv(220,30,130,'R'+sb('yük')):'')+Z.w([40,160],[250,160])+Z.gnd(150,160)+Z.w([70,160],[70,160])
  +`<text x="250" y="20" text-anchor="end">v</text>`+Z.t(14,200-14,'R'+sb('p')+' = r(1+Q²)','par'));
 $('#tankOut').innerHTML=kv('f<sub>0</sub> = 1/2π√LC',eng(f0,'Hz'))+kv('Q<sub>L</sub> = ω<sub>0</sub>L/r',fx(QL,1))+kv('R<sub>p</sub> = r(1+Q<sub>L</sub>²)',eng(Rp0,'Ω'))
  +kv('Q '+T('(yükle)','(loaded)'),fx(Q,1))+kv2('BW = f<sub>0</sub>/Q',eng(BW,'Hz'),isFinite(fl)&&isFinite(fh)?eng(fh-fl,'Hz'):'—')+kv2(T('Tepe |Z|','Peak |Z|'),eng(Rp,'Ω'),eng(zmax,'Ω'))
  +kv(T('Sönüm süresi 2R<sub>p</sub>C','Decay time 2R<sub>p</sub>C'),eng(2*Rp*C,'s'))+kv(T('Salınım sayısı (1/e)','Cycles to 1/e')+' ≈ Q/π',fx(Q/PI,1))}
['#kL','#kC','#kr','#kR'].forEach(i=>$(i).addEventListener('input',tank));

// ================================================================ 4. spiral
const SK={k:[2.34,2.75,4],h:[2.33,3.82,6],o:[2.25,3.55,8]};
function spir(){const geo=segv('#sGeo'),n=P('#sN',3),dout=P('#sD',200)*1e-6,w=P('#sW',10)*1e-6,sp=P('#sS',2)*1e-6,Rsh=P('#sR',10)*1e-3,tm=P('#sT',3)*1e-6,tox=P('#sOx',5)*1e-6;
 const din=dout-2*n*w-2*(n-1)*sp,[K1,K2,ns]=SK[geo],dav=(dout+din)/2,rho=(dout-din)/(dout+din);
 const bad=din<=0;
 const L=bad?NaN:K1*MU0*n*n*dav/(1+K2*rho),length=ns===4?4*n*dav:n*ns*dav*Math.tan(PI/ns),
  rhoM=Rsh*tm,Rdc=Rsh*length/w,Cox=3.9*EPS0*length*w/tox;
 const Rac=f=>{const d=Math.sqrt(rhoM/(PI*f*MU0));return Rdc*Math.max(1,(tm/d)/(1-Math.exp(-tm/d)))};
 const Zp=f=>{const w_=TAU*f;const zs=[Rac(f),w_*L];return cpar(zs,[0,-1/(w_*Cox/2)])};// diğer uç toprak: port tarafındaki C/2 paralel
 const srf=1/(TAU*Math.sqrt(L*Cox/2));const fs=logsp(1e8,Math.min(srf*1.3,2e11),400),Qs=fs.map(f=>{const z=Zp(f);return z[1]/z[0]}),Le=fs.map(f=>Zp(f)[1]/(TAU*f)*1e9);
 let qi=0;Qs.forEach((q,i)=>{if(q>Qs[qi])qi=i});
 // şema: spiral çizimi
 let s='';const cx=150,cy=112,sc=170/dout;const ang=k=>PI/ns+TAU*k/ns+(ns===4?0:0);
 let d='';const pitch=(w+sp),cs=Math.cos(PI/ns),nv=Math.round(n*ns);for(let i=0;i<=nv;i++){const R=(dout/2-w/2-pitch*i/ns)*sc/cs,a=-PI/2-PI/ns+TAU*i/ns;d+=(i?'L':'M')+(cx+R*Math.cos(a)).toFixed(1)+' '+(cy+R*Math.sin(a)).toFixed(1)}
 { const R0=(dout/2-w/2)*sc/cs,a0=-PI/2-PI/ns;d='M'+(cx+R0*Math.cos(a0)-30).toFixed(1)+' '+(cy+R0*Math.sin(a0)).toFixed(1)+'L'+d.slice(1)}
 s=bad?Z.t(40,110,T('d_iç ≤ 0: sarımlar sığmıyor','d_in ≤ 0: turns do not fit'),'par'):`<path d="${d}" style="stroke:var(--cob);stroke-width:${Math.max(1.5,w*sc*0.9)};stroke-linejoin:miter;fill:none"/>`+Z.t(10,214,'d'+sb('dış')+' = '+(dout*1e6).toFixed(0)+' µm, d'+sb('iç')+' = '+(din*1e6).toFixed(0)+' µm');
 draw('#spirSch',220,s);
 if(bad){$('#spirOut').innerHTML=kv(T('Hata','Error'),T('İç çap sıfırın altında','Inner diameter below zero'),'bad');$('#spirP').innerHTML='';return}
 plot($('#spirP'),{xlog:1,x0:fs[0]/1e9,x1:fs[399]/1e9,y0:0,y1:Math.max(...Qs)*1.2,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'Q',xf:v=>eng(v*1e9,'',2).replace(' ',''),y2:{y0:0,y1:Math.min(Math.max(...Le.filter(isFinite)),4*L*1e9),l:'L_eff (nH)'},v:[{v:fs[qi]/1e9,c:'vm',l:'Q_max'}],
  s:[{x:fs.map(x=>x/1e9),y:Qs.map(q=>q<0?NaN:q),c:'s1',l:'Q'},{x:fs.map(x=>x/1e9),y:Le.map(l=>l<0?NaN:l),c:'s2',l:'L_eff',ax:2}]});
 const dsk=f=>Math.sqrt(rhoM/(PI*f*MU0));
 $('#spirOut').innerHTML=kv('L '+T('(Wheeler)','(Wheeler)'),eng(L,'H'))+kv('d<sub>ort</sub>, ρ',(dav*1e6).toFixed(0)+' µm, '+fx(rho,2))+kv(T('Toplam uzunluk','Total length'),(length*1e3).toFixed(2)+' mm')
  +kv('R<sub>DC</sub>',eng(Rdc,'Ω'))+kv(T('Deri kalınlığı @ Q<sub>max</sub>','Skin depth @ Q<sub>max</sub>'),eng(dsk(fs[qi]),'m'))+kv('C<sub>ox</sub>',eng(Cox,'F'))
  +kv('Q<sub>max</sub>',fx(Qs[qi],1)+' @ '+eng(fs[qi],'Hz'))+kv(T('Öz rezonans','Self-resonance')+' 1/2π√(L·C<sub>ox</sub>/2)',eng(srf,'Hz'))}
seg('#sGeo',spir);['#sN','#sD','#sW','#sS','#sR','#sT','#sOx'].forEach(i=>$(i).addEventListener('input',spir));

// ================================================================ 5. fT ve geniş bant
function genis(){const W=P('#gW',40)*1e-6,Lc=P('#gL',65)*1e-9,I=P('#gI',4)*1e-3,nf=Math.max(1,Math.round(P('#gNf',8))),Rsig=P('#gRs',50),RD=P('#gRD',200),CL=P('#gCL',100)*1e-15,m=+segv('#gPk');
 const k=300e-6,cox=15e-3,cov=0.3e-9,cdb=0.5e-9;// F/m² ve F/m
 const gm=Math.sqrt(2*k*W/Lc*I),Vov=2*I/gm,Cgs=2/3*W*Lc*cox+W*cov,Cgd=W*cov,Cd=W*cdb,fT=gm/(TAU*(Cgs+Cgd));
 const Rg=8*(W/nf)/(12*nf*Lc)*1/1,fmax=Math.sqrt(fT/(8*PI*Rg*Cgd));
 const Cout=CL+Cd+Cgd,Lpk=m*RD*RD*Cout;
 // açık devre zaman sabitleri (Lpk=0)
 const Av=gm*RD,tau=Rsig*Cgs+Cgd*(Rsig*(1+Av)+RD)+RD*(CL+Cd),fOCT=1/(TAU*tau);
 // vsig: düğüm 1'e 1 mΩ'luk Norton kaynağı ile yaklaşık ideal gerilim
 const Hf=f=>{const w=TAU*f;const els=[{t:'R',a:1,b:0,v:1e-3},{t:'R',a:1,b:2,v:Rsig},{t:'C',a:2,b:0,v:Cgs},{t:'C',a:2,b:3,v:Cgd},{t:'G',a:3,b:0,c:2,d:0,v:gm},{t:'C',a:3,b:0,v:CL+Cd}];
  if(Lpk>0)els.push({t:'R',a:3,b:4,v:RD},{t:'L',a:4,b:0,v:Lpk});else els.push({t:'R',a:3,b:0,v:RD});const V=solve(Lpk>0?4:3,els,[[1,[1e3,0]]],w);return V?cdiv(V[3],V[1]):[NaN,0]};
 const fs=logsp(1e7,1e12,400),hm=fs.map(f=>db(cabs(Hf(f)))),h0=hm[0];let f3=NaN;for(let i=1;i<fs.length;i++)if(hm[i]<h0-3&&hm[i-1]>=h0-3){f3=fs[i];break}
 const H0=fs.map(f=>{const w=TAU*f;const els=[{t:'R',a:1,b:0,v:1e-3},{t:'R',a:1,b:2,v:Rsig},{t:'C',a:2,b:0,v:Cgs},{t:'C',a:2,b:3,v:Cgd},{t:'G',a:3,b:0,c:2,d:0,v:gm},{t:'C',a:3,b:0,v:CL+Cd},{t:'R',a:3,b:0,v:RD}];const V=solve(3,els,[[1,[1e3,0]]],w);return db(cabs(cdiv(V[3],V[1])))});
 let f30=NaN;for(let i=1;i<fs.length;i++)if(H0[i]<h0-3&&H0[i-1]>=h0-3){f30=fs[i];break}
 const ser=[{x:fs,y:hm,c:'s1',l:m>0?'m = '+m:T('peaking yok','no peaking')}];if(m>0)ser.push({x:fs,y:H0,c:'s1d',l:T('peaking yok','no peaking')});
 plot($('#genisP'),{xlog:1,x0:1e7,x1:1e12,y0:h0-40,y1:h0+6,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|A_v| (dB)',h:[{v:h0-3,c:'vm'}],v:[{v:fOCT,c:'vm',l:'OCT'},{v:fT,c:'vz',l:'f_T'}],s:ser});
 draw('#genisSch',220,Z.rail(110,250,22)+Z.rv(180,22,50,'R'+sb('D'))+(m>0?ZR.lv(180,72,36,'L'+sb('pk'),'par'):Z.w([180,72],[180,108]))+Z.dot(180,112)+Z.w([180,108],[180,126])
  +(()=>{const M=Z.mos(162,152,false,false,'M'+sb('1'));return M.s+Z.w(M.g,[110,152])+Z.gnd(180,178)})()+Z.rh(60,152,50,'R'+sb('sig'))+Z.vsrc(40,175,'')+Z.w([40,165],[40,152],[60,152])+Z.w([40,185],[40,195])+Z.gnd(40,195)
  +Z.w([180,112],[262,112])+Z.cv(240,112,60,'C'+sb('L'))+Z.gnd(240,172)+Z.out(262,112));
 $('#genisOut').innerHTML=kv('g<sub>m</sub> = √(2µC<sub>ox</sub>(W/L)I<sub>D</sub>)',eng(gm,'S'))+kv('V<sub>ov</sub>',eng(Vov,'V'),Vov>0.4?'bad':'')+kv('C<sub>gs</sub>, C<sub>gd</sub>',eng(Cgs,'F')+', '+eng(Cgd,'F'))
  +kv('f<sub>T</sub> = g<sub>m</sub>/2π(C<sub>gs</sub>+C<sub>gd</sub>)',eng(fT,'Hz'))+kv('R<sub>g</sub> = R<sub>□</sub>W/(12n<sub>f</sub>²L)',eng(Rg,'Ω'))+kv('f<sub>max</sub> ≈ √(f<sub>T</sub>/8πR<sub>g</sub>C<sub>gd</sub>)',eng(fmax,'Hz'))
  +kv(T('DC kazanç','DC gain')+' g<sub>m</sub>R<sub>D</sub>',fx(Av,2)+' ('+fx(db(Av),1)+' dB)')+kv2(T('Bant genişliği (peaking yok)','Bandwidth (no peaking)'),'1/2πΣτ = '+eng(fOCT,'Hz'),eng(f30,'Hz'))
  +(m>0?kv('L<sub>pk</sub> = mR<sub>D</sub>²C',eng(Lpk,'H'))+kv(T('Bant genişliği artışı','Bandwidth extension'),fx(f3/f30,2)+'×'+T(' (ders: m=0.41 → ≈1.72×, m=0.71 → ≈1.85×)',' (lecture: m=0.41 → ≈1.72×, m=0.71 → ≈1.85×)')):'')
  +kv('GBW / f<sub>T</sub>',fx(Av*(m>0?f3:f30)/fT,2))}
seg('#gPk',genis);['#gW','#gL','#gI','#gNf','#gRs','#gRD','#gCL'].forEach(i=>$(i).addEventListener('input',genis));

// ================================================================ 6. LNA
function lna(){const f0=P('#lF',2.4)*1e9,w0=TAU*f0,gm=P('#lGm',40)*1e-3,Cgs=P('#lC',300)*1e-15,RS=P('#lRS',50),LD=P('#lLD',3)*1e-9,QD=P('#lQD',8),Qg=P('#lQg',15),ga=P('#lGa',1);
 const wT=gm/Cgs,fT=wT/TAU,Ls=RS/wT,Lg=1/(w0*w0*Cgs)-Ls,CD=1/(w0*w0*LD),RD=QD*w0*LD,Rlg=Lg>0?w0*Lg/Qg:0,Qin=1/(w0*Cgs*2*RS);
 const bad=Lg<=0;
 const F=1+4*ga*gm*RS*(w0/wT)**2,Ftot=F+Rlg/RS;
 const AvH=wT*RD/(w0*RS)/1;// v_out / v_in (v_in = v_s/2, eşleşmede)
 const resp=f=>{const w=TAU*f;const Zin=cadd([Rlg+wT*Ls,w*(Lg+Ls)-1/(w*Cgs)],[0,0]);const Gm=cdiv([1,0],cadd([RS,0],Zin));
  const Iin=Gm;/* vs=1 */const vgs=cdiv(Iin,[0,w*Cgs]);const Zt=cpar(cpar([RD,0],[0,w*LD]),[0,-1/(w*CD)]);const vo=cmul([gm,0],cmul(vgs,Zt));
  const g=cdiv(csub(Zin,[RS,0]),cadd(Zin,[RS,0]));return {s11:db(cabs(g)),av:db(2*cabs(vo))}};
 const fs=rng(f0*0.4,f0*1.6,400),rr=fs.map(f=>bad?{s11:NaN,av:NaN}:resp(f));
 plot($('#lnaP'),{x0:fs[0]/1e9,x1:fs[399]/1e9,y0:-30,y1:Math.max(10,Math.ceil(Math.max(...rr.map(r=>r.av).filter(isFinite))/5)*5+5),xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'dB',lgl:1,h:[{v:-10,c:'vm'}],v:[{v:f0/1e9,c:'vm',l:'f0'}],
  s:[{x:fs.map(x=>x/1e9),y:rr.map(r=>r.s11),c:'s1',l:'S11'},{x:fs.map(x=>x/1e9),y:rr.map(r=>r.av),c:'s2',l:'|v_out/v_in|'}]});
 const M1=Z.mos(150,170,false,false,'M'+sb('1')),M2=Z.mos(150,118,false,false,'M'+sb('2'));
 draw('#lnaSch',245,Z.rail(110,250,18)+ZR.lv(168,18,48,'L'+sb('D'))+Z.cv(210,18,48,'C'+sb('D'))+Z.w([168,66],[210,66])+Z.w([168,66],[168,92])+Z.dot(168,66)+Z.out(262,82)+Z.w([210,66],[240,66],[240,82],[262,82])
  +M2.s+Z.w(M2.g,[110,118])+Z.t(86,122,'V'+sb('b'))+M1.s+Z.w(M1.top,M2.bot)+ZR.lv(168,196,26,'L'+sb('s'),'par')+Z.gnd(168,222)
  +ZR.lh(74,170,50,'L'+sb('g'))+Z.w([124,170],M1.g)+Z.rh(24,170,40,'R'+sb('S'))+Z.w([64,170],[74,170])+Z.vsrc(18,198,'')+Z.w([18,188],[18,180],[24,180],[24,170])+Z.gnd(18,208));
 $('#lnaOut').innerHTML=(bad?kv(T('Uyarı','Warning'),T('L<sub>g</sub> < 0: C<sub>gs</sub> f<sub>0</sub>\'da rezonans için çok büyük','L<sub>g</sub> < 0: C<sub>gs</sub> too large to resonate at f<sub>0</sub>'),'bad'):'')
  +kv('f<sub>T</sub> = g<sub>m</sub>/2πC<sub>gs</sub>',eng(fT,'Hz'))+kv('L<sub>s</sub> = R<sub>S</sub>/ω<sub>T</sub>',eng(Ls,'H'))+kv('L<sub>g</sub> = 1/ω<sub>0</sub>²C<sub>gs</sub> − L<sub>s</sub>',eng(Lg,'H'))
  +kv('Q<sub>in</sub> = 1/(2ω<sub>0</sub>C<sub>gs</sub>R<sub>S</sub>)',fx(Qin,2))+kv('C<sub>D</sub>, R<sub>p</sub> = Qω<sub>0</sub>L<sub>D</sub>',eng(CD,'F')+', '+eng(RD,'Ω'))
  +kv2(T('Gerilim kazancı @ f<sub>0</sub>','Voltage gain @ f<sub>0</sub>'),'ω<sub>T</sub>R<sub>p</sub>/(ω<sub>0</sub>R<sub>S</sub>) = '+fx(db(AvH),1)+' dB',bad?'—':fx(resp(f0).av,1)+' dB')
  +kv('NF '+T('(ders formülü)','(lecture formula)'),fx(10*Math.log10(F),2)+' dB')+kv('NF + L<sub>g</sub> '+T('kaybı','loss'),fx(10*Math.log10(Ftot),2)+' dB')}
['#lF','#lGm','#lC','#lRS','#lLD','#lQD','#lQg','#lGa'].forEach(i=>$(i).addEventListener('input',lna));

// ================================================================ 7. mikser
function mix(){const hi=segv('#xSide')==='hi',fRF=P('#xRF',2440),fIF=P('#xIF',200),bw=P('#xBW',20),e=P('#xE',1)/100,th=P('#xTh',2)*PI/180,gm=P('#xGm',10)*1e-3,RL=P('#xRLd',500);
 const fLO=hi?fRF+fIF:fRF-fIF,fIM=hi?fRF+2*fIF:fRF-2*fIF;const a=1+e;
 const irr=(1+2*a*Math.cos(th)+a*a)/(1-2*a*Math.cos(th)+a*a),Gc=2/PI*gm*RL;
 // spur: |m·LO ± n·RF| IF bandında mı (m,n ≤ 3), (1,1) asıl ürün
 const spurs=[];for(let m_=0;m_<=4;m_++)for(let n=0;n<=4;n++){if(m_+n===0||(m_===1&&n===1)||m_+n>5)continue;for(const sg of [1,-1]){const fo=Math.abs(m_*fLO+sg*n*fRF);if(Math.abs(fo-fIF)<=bw/2)spurs.push(`${m_}·LO${sg>0?'+':'−'}${n}·RF`)}}
 // RF girişinde hangi frekanslar IF'e düşer: |m·LO − n·f| = IF → f = (m·LO ± IF)/n
 const inb=[];for(let m_=1;m_<=3;m_++)for(let n=1;n<=3;n++){if(m_===1&&n===1)continue;for(const sg of [1,-1]){const f=(m_*fLO+sg*fIF)/n;if(f>0)inb.push([f,`${m_}LO${sg>0?'+':'−'}IF${n>1?'/'+n:''}`])}}
 const fmax=Math.max(fLO,fRF,fIM)*2.2;const svg=$('#mixP');const W=720,H=300,L0=40,R0=700,B=250,X=f=>L0+(R0-L0)*f/fmax;let s=`<line class="gl" x1="${L0}" x2="${R0}" y1="${B}" y2="${B}"/>`;
 for(const v of ticks(0,fmax,8))s+=`<line class="gl" x1="${X(v)}" x2="${X(v)}" y1="30" y2="${B}"/><text x="${X(v)}" y="${B+16}" text-anchor="middle">${(v/1e3).toFixed(1)}</text>`;
 s+=`<text x="${(L0+R0)/2}" y="${H-6}" text-anchor="middle">${T('Frekans (GHz)','Frequency (GHz)')}</text>`;
 const arr=(f,h,c,l,dy=0)=>`<line class="${c}" x1="${X(f)}" x2="${X(f)}" y1="${B}" y2="${B-h}" style="stroke-width:3"/><text x="${X(f)+4}" y="${B-h-6+dy}" class="${c==='s2'?'t2':''}">${l}</text>`;
 inb.filter(x=>x[0]<fmax).forEach(([f,l],i)=>{s+=`<line class="ref2" x1="${X(f)}" x2="${X(f)}" y1="${B}" y2="${B-40-(i%3)*12}" style="stroke-dasharray:3 3"/><text class="vl" x="${X(f)+3}" y="${B-44-(i%3)*12}" style="font-size:10px">${l}</text>`});
 s+=`<rect x="${X(fIF-bw/2)}" y="40" width="${Math.max(2,X(fIF+bw/2)-X(fIF-bw/2))}" height="${B-40}" style="fill:var(--cob);fill-opacity:.08"/>`;
 s+=arr(fIF,150,'s1','IF')+arr(fRF,190,'s1','RF')+arr(fLO,210,'s2','LO')+arr(fIM,120,'s2',T('imaj','image'))+arr(2*fLO,90,'ref','2LO')+arr(3*fLO,70,'ref','3LO')+arr(fRF+fLO,110,'ref','RF+LO');
 svg.innerHTML=s;
 draw('#mixSch',200,ZR.ant(30,90)+Z.w([30,90],[30,100],[60,100])+Z.box(60,84,50,32,'LNA')+Z.ar(110,100,128,100)+Z.box(128,84,40,32,'BPF')+Z.w([168,100],[186,100])+ZR.mix(200,100)+Z.ar(214,100,240,100)+Z.t(244,104,'IF')
  +Z.w([200,150],[200,114])+`<circle cx="200" cy="164" r="13"/><path d="M193 164q3.5 -7 7 0t7 0"/>`+Z.t(218,168,'LO'));
 $('#mixOut').innerHTML=kv('f<sub>LO</sub>',eng(fLO*1e6,'Hz'))+kv(T('İmaj frekansı','Image frequency'),eng(fIM*1e6,'Hz'))+kv(T('RF–imaj aralığı','RF–image spacing')+' 2f<sub>IF</sub>',eng(2*fIF*1e6,'Hz'))
  +kv('IRR '+T('(I/Q, Hartley)','(I/Q, Hartley)'),fx(10*Math.log10(irr),1)+' dB')+kv(T('Dönüşüm kazancı','Conversion gain')+' (2/π)g<sub>m</sub>R<sub>L</sub>',fx(Gc,2)+' ('+fx(db(Gc),1)+' dB)')
  +kv(T('IF bandındaki çıkış spur\'ları (m,n ≤ 4)','Output spurs in IF band (m,n ≤ 4)'),spurs.length?spurs.join(', '):T('yok','none'),spurs.length?'bad':'good')}
seg('#xSide',mix);['#xRF','#xIF','#xBW','#xE','#xTh','#xGm','#xRLd'].forEach(i=>$(i).addEventListener('input',mix));

// ================================================================ 8. VCO
function vco(){const L=P('#vL',1.5)*1e-9,C=P('#vC',1.2)*1e-12,Cmin=P('#vCmin',0.4)*1e-12,Cmax=P('#vCmax',1.2)*1e-12,Q=P('#vQ',10),I0=P('#vI',4)*1e-3,gm=P('#vGm',20)*1e-3,Fdb=P('#vF',6),fc=P('#vFc',300)*1e3;
 // diferansiyel tank: L diferansiyel, C diferansiyel (değerler tank uçları arası)
 const fmax=1/(TAU*Math.sqrt(L*(C+Cmin))),fmin=1/(TAU*Math.sqrt(L*(C+Cmax))),f0=1/(TAU*Math.sqrt(L*(C+(Cmin+Cmax)/2))),Rp=Q*TAU*f0*L,start=gm*Rp/2,V=2/PI*I0*Rp,Ps=V*V/(2*Rp);
 const vt=rng(0,1.2,60),fv=vt.map(v=>1/(TAU*Math.sqrt(L*(C+Cmax-(Cmax-Cmin)*v/1.2)))/1e9);
 plot($('#vcoP1'),{x0:0,x1:1.2,y0:fmin/1e9*0.97,y1:fmax/1e9*1.03,xl:'V_tune (V)',yl:'f (GHz)',s:[{x:vt,y:fv,c:'s1',l:T('ayar eğrisi (doğrusal C(V) varsayımı)','tuning (linear C(V) assumed)')}],lgl:1});
 const df=logsp(1e3,1e8,300),Lp=df.map(d=>10*Math.log10(2*lin10(Fdb)*KB*T0/Ps*(1+(f0/(2*Q*d))**2)*(1+fc/d)));
 const at1M=10*Math.log10(2*lin10(Fdb)*KB*T0/Ps*(1+(f0/(2*Q*1e6))**2)*(1+fc/1e6));
 plot($('#vcoP2'),{xlog:1,x0:1e3,x1:1e8,y0:Math.floor(Math.min(...Lp)/10)*10-10,y1:Math.ceil(Math.max(...Lp)/10)*10,xl:T('Ofset Δf (Hz)','Offset Δf (Hz)'),yl:'L(Δf) (dBc/Hz)',v:[{v:fc,c:'vm',l:'f_c'},{v:f0/(2*Q),c:'vm',l:'f0/2Q'}],s:[{x:df,y:Lp,c:'s1',l:'Leeson'}]});
 const M1=Z.mos(90,150,false,false,'M'+sb('1')),M2=Z.mos(210,150,false,true,'M'+sb('2'));
 draw('#vcoSch',235,Z.rail(70,230,20)+Z.w([108,20],[108,30])+Z.w([192,20],[192,30])+ZR.lv(108,30,60,'L/2')+ZR.lv(192,30,60,'L/2')+Z.w([108,90],[108,124])+Z.w([192,90],[192,124])
  +Z.w([108,100],[138,100])+`<path d="M138 90v20M144 90v20M134 112L150 88"/><path class="fil" d="M150 88l-7 2 4 5z"/>`+Z.w([144,100],[192,100])+Z.t(124,84,'C'+sb('var'))+Z.dot(108,100)+Z.dot(192,100)
  +M1.s+M2.s+Z.w(M1.g,[64,136],[192,112])+Z.w(M2.g,[236,136],[108,112])+Z.dot(108,112)+Z.dot(192,112)
  +Z.w(M1.bot,[108,190],[192,190],M2.bot)+Z.dot(150,190)+Z.isrc(150,190,30,'I'+sb('0'))+Z.gnd(150,220));
 $('#vcoOut').innerHTML=kv(T('Ayar aralığı','Tuning range'),eng(fmin,'Hz')+' … '+eng(fmax,'Hz')+' ('+fx((fmax-fmin)/f0*100,1)+' %)')+kv('R<sub>p</sub> = Qω<sub>0</sub>L',eng(Rp,'Ω'))
  +kv(T('Başlama koşulu','Start-up')+' g<sub>m</sub>R<sub>p</sub>/2',fx(start,2)+(start>=1?' ≥ 1':' < 1'),start>=1.5?'good':'bad')+kv(T('Genlik','Amplitude')+' (2/π)I<sub>0</sub>R<sub>p</sub>',eng(V,'V'))
  +kv('P<sub>s</sub>',eng(Ps,'W'))+kv('L(1 MHz)',fx(at1M,1)+' dBc/Hz')+kv('FoM = −L + 20log(f<sub>0</sub>/Δf) − 10log(P<sub>DC</sub>/1mW)',fx(-at1M+20*Math.log10(f0/1e6)-10*Math.log10(I0*1.2/1e-3),1)+' dB'+T(' (V<sub>DD</sub> = 1.2 V varsayımı)',' (V<sub>DD</sub> = 1.2 V assumed)'))}
['#vL','#vC','#vCmin','#vCmax','#vQ','#vI','#vGm','#vF','#vFc'].forEach(i=>$(i).addEventListener('input',vco));

// ================================================================ 9. PLL
function pll(){const fref=P('#pRef',10)*1e6,N=P('#pN',240),I0=P('#pI',100)*1e-6,K=P('#pK',100)*1e6*TAU,R=P('#pR',10)*1e3,C=P('#pC',200)*1e-12,Cx=P('#pCx',15)*1e-12;
 const C1=C*Cx/(C+Cx),wz=1/(R*C),wp=1/(R*C1),b=1+C/Cx,Kl=I0*K/(TAU*N*(C+Cx));
 const G=w=>{const s=[0,w];const num=cmul([Kl,0],cadd([1,0],cmul(s,[R*C,0])));const den=cmul(cmul(s,s),cadd([1,0],cmul(s,[R*C1,0])));return cdiv(num,den)};
 const fs=logsp(1e2,fref*2,400),gm=fs.map(f=>db(cabs(G(TAU*f)))),ph=fs.map(f=>deg(carg(G(TAU*f)))).map(p=>p>0?p-360:p);
 let fc=NaN,pm=NaN;for(let i=1;i<fs.length;i++)if(gm[i-1]>=0&&gm[i]<0){const t=gm[i-1]/(gm[i-1]-gm[i]);fc=fs[i-1]*Math.pow(fs[i]/fs[i-1],t);pm=180+deg(carg(G(TAU*fc)));if(pm>180)pm-=360;break}
 const pmMax=deg(Math.atan(Math.sqrt(b))-Math.atan(1/Math.sqrt(b))),wgeo=Math.sqrt(wz*wp);
 // hand: ωc ≈ I0·R·K/(2πN)·C/(C+Cx)
 const wcH=I0*R*K/(TAU*N)*C/(C+Cx),pmH=deg(Math.atan(wcH/wz)-Math.atan(wcH/wp));
 plot($('#pllP1'),{xlog:1,x0:fs[0],x1:fs[399],y0:-60,y1:100,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|G| (dB)',y2:{y0:-270,y1:-90,l:T('faz (°)','phase (°)')},h:[{v:0,c:'ref'},{v:-180,c:'ref2',ax:2}],v:[{v:fc,c:'vm',l:'f_c'},{v:fref/10,c:'vz',l:'f_ref/10'}],
  s:[{x:fs,y:gm,c:'s1',l:'|G|'},{x:fs,y:ph,c:'s2',l:'∠G',ax:2}]});
 // kapalı çevrim adım: τp s³ + s² + Kl·RC s + Kl = 0, pay Kl(1+sRC) ; durum uzayı + RK4
 const tp=R*C1,a2=1/tp,a1=Kl*R*C/tp,a0=Kl/tp,b1=Kl*R*C/tp,b0=Kl/tp;
 const fsim=isFinite(fc)?fc:1e4,tmax=8/fsim,n=2000,dt=tmax/n;let x=[0,0,0];const ty=[],yy=[];
 const fd=x_=>[x_[1],x_[2],-a0*x_[0]-a1*x_[1]-a2*x_[2]+1];
 for(let k=0;k<=n;k++){ty.push(k*dt*1e6);yy.push(b0*x[0]+b1*x[1]);const k1=fd(x),k2=fd(x.map((v,i)=>v+dt/2*k1[i])),k3=fd(x.map((v,i)=>v+dt/2*k2[i])),k4=fd(x.map((v,i)=>v+dt*k3[i]));x=x.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]))}
 // b0/a0=1 → son değer 1
 const ymax=Math.max(...yy);let ts=NaN;for(let k=yy.length-1;k>=0;k--)if(Math.abs(yy[k]-1)>0.01){ts=ty[k];break}
 plot($('#pllP2'),{x0:0,x1:tmax*1e6,y0:0,y1:Math.max(1.2,ymax*1.1),xl:T('Zaman (µs)','Time (µs)'),yl:'Δf_out / Δf_son',h:[{v:1,c:'ref'}],s:[{x:ty,y:yy,c:'s1',l:T('frekans adımı','frequency step')}]});
 draw('#pllSch',170,Z.t(6,64,'f'+sb('ref'))+Z.ar(30,60,46,60)+Z.box(46,44,46,32,'PFD')+Z.ar(92,60,104,60)+Z.box(104,44,36,32,'CP')+Z.w([140,60],[160,60])+Z.dot(160,60)+Z.rv(160,60,40,'R')+Z.cv(160,100,30,'C')+Z.gnd(160,130)+Z.w([160,60],[196,60])+Z.cv(196,60,40,'C'+sb('x'))+Z.gnd(196,100)
  +Z.ar(196,60,212,60)+Z.box(212,44,46,32,'VCO')+Z.ar(258,60,292,60)+Z.t(262,52,'f'+sb('out'))+Z.w([275,60],[275,150],[110,150])+Z.box(70,136,40,28,'÷N')+Z.w([70,150],[69,150],[69,90])+Z.ar(69,92,69,76));
 $('#pllOut').innerHTML=kv('f<sub>out</sub> = N·f<sub>ref</sub>',eng(N*fref,'Hz'))+kv('ω<sub>z</sub> = 1/RC, ω<sub>p</sub> = 1/RC<sub>1</sub>',eng(wz/TAU,'Hz')+', '+eng(wp/TAU,'Hz'))
  +kv2(T('Kesim frekansı','Crossover'),'I<sub>0</sub>RK·C/(2πN(C+C<sub>x</sub>)) = '+eng(wcH/TAU,'Hz'),eng(fc,'Hz'))+kv2(T('Faz payı','Phase margin'),fx(pmH,1)+'°',fx(pm,1)+'°')
  +kv('PM<sub>max</sub> (b = '+fx(b,1)+T(', ω<sub>c</sub> = √ω<sub>z</sub>ω<sub>p</sub> = ',', ω<sub>c</sub> = √ω<sub>z</sub>ω<sub>p</sub> = ')+eng(wgeo/TAU,'Hz')+')',fx(pmMax,1)+'°')
  +kv(T('Aşma','Overshoot'),fx((ymax-1)*100,1)+' %',ymax>1.3?'bad':'')+kv(T('%1 oturma','1% settling'),eng(ts*1e-6,'s'))+kv('f<sub>c</sub> / f<sub>ref</sub>',fx(fc/fref,3),fc>fref/10?'bad':'good')}
['#pRef','#pN','#pI','#pK','#pR','#pC','#pCx'].forEach(i=>$(i).addEventListener('input',pll));

// ================================================================ 10. fractional-N
const gcd=(a,b_)=>b_?gcd(b_,a%b_):a;
function frac(){const ord=+segv('#qOrd'),Nn=Math.round(P('#qN',40)),M=Math.max(2,Math.round(P('#qM',4))),k=Math.max(0,Math.min(M-1,Math.round(P('#qK',1)))),fref=P('#qRef',40)*1e6;
 const len=4096;let a1=0,a2=0,a3=0,c2p=0,c3p=0,c3pp=0;const seq=[];
 for(let i=0;i<len;i++){a1+=k;const c1=a1>=M?1:0;a1-=c1*M;let y=c1;
  if(ord>=2){a2+=a1;const c2=a2>=M?1:0;a2-=c2*M;let y2=c2-c2p;c2p=c2;
   if(ord>=3){a3+=a2;const c3=a3>=M?1:0;a3-=c3*M;const y3=c3-2*c3p+c3pp;c3pp=c3p;c3p=c3;y2+=y3}
   y+=y2}
  seq.push(Nn+y)}
 const avg=seq.reduce((s,x)=>s+x,0)/len,show=48;
 plot($('#fracP1'),{x0:0,x1:show,y0:Math.min(...seq.slice(0,show))-0.6,y1:Math.max(...seq.slice(0,show))+0.6,xl:T('Referans çevrimi','Reference cycle'),yl:T('bölme oranı','division ratio'),h:[{v:Nn+k/M,c:'vz'}],
  s:[{x:[...Array(show).keys()].flatMap(i=>[i,i+1]),y:seq.slice(0,show).flatMap(v=>[v,v]),c:'s1',l:T('anlık N','instant N')}]});
 // niceleme hatası spektrumu (FFT yok: Goertzel benzeri DFT, 256 nokta)
 const e=seq.map(v=>v-(Nn+k/M));const NF=128,fr=[...Array(NF)].map((_,i)=>(i+1)/(2*NF));
 const spec=fr.map(f=>{let re=0,im=0;for(let n=0;n<len;n++){const hw=0.5-0.5*Math.cos(TAU*n/(len-1));re+=e[n]*hw*Math.cos(TAU*f*n);im-=e[n]*hw*Math.sin(TAU*f*n)}return 10*Math.log10((re*re+im*im)/len+1e-12)});
 const ntf=fr.map(f=>20*ord*Math.log10(2*Math.sin(PI*f))+10*Math.log10(1/12)+10*Math.log10(0.375*1)+0);
 plot($('#fracP2'),{xlog:1,x0:fr[0],x1:0.5,y0:-90,y1:20,xl:'f / f_ref',yl:'dB',xf:v=>+v.toPrecision(2)+'',lgl:1,s:[{x:fr,y:spec,c:'s1',l:T('hata spektrumu','error spectrum')},{x:fr,y:ntf,c:'s1d',l:'|1−z⁻¹|^'+ord+' '+T('eğimi','slope')}]});
 draw('#fracSch',170,Z.t(6,64,'k')+Z.ar(16,60,40,60)+Z.box(40,40,90,40,ord===1?'Σ ('+T('akü','acc')+')':'MASH '+(ord===2?'1-1':'1-1-1'))+Z.ar(130,60,160,60)+Z.t(136,52,'y')+Z.box(160,40,70,40,'÷N+y')+Z.ar(230,60,270,60)+Z.t(236,52,'f'+sb('div'))
  +Z.t(40,120,T('ortalama','average')+' N + k/M = '+(Nn+k/M).toFixed(4)));
 const pat=[];for(let i=0;i<Math.min(16,len);i++)pat.push(seq[i]-Nn);
 $('#fracOut').innerHTML=kv('N + k/M',fx(Nn+k/M,5))+kv(T('Ölçülen ortalama','Measured average')+' ('+len+')',fx(avg,5))+kv('f<sub>out</sub>',eng((Nn+k/M)*fref,'Hz'))
  +kv(T('Kanal adımı','Channel step')+' f<sub>ref</sub>/M',eng(fref/M,'Hz'))+kv(T('İlk 16 y','First 16 y'),pat.join(' '))+(ord>1?'':kv(T('Desen periyodu','Pattern period'),k>0?(M/gcd(k,M))+T(' çevrim → kesirli spur ',' cycles → fractional spur ')+eng(fref*gcd(k,M)/M,'Hz'):'—'))}
seg('#qOrd',frac);['#qN','#qK','#qM','#qRef'].forEach(i=>$(i).addEventListener('input',frac));

// ================================================================ 11. PA
function pa(){const cls=segv('#aCls');if(cls!=='x')$('#aPhi').value=cls;const ang=Math.max(1,Math.min(360,P('#aPhi',360))),phi=ang/2*PI/180,VDD=P('#aV',1.2),Im=P('#aI',200)*1e-3;
 // i_D(θ)= irf(cosθ − cosφ), |θ|<φ; A sınıfında φ=π: i = Idc + irf cosθ, I_max = irf(1−cosφ)
 const irf=Im/(1-Math.cos(phi)),Idc=irf/PI*(Math.sin(phi)-phi*Math.cos(phi)),I1=irf/(2*PI)*(2*phi-Math.sin(2*phi)),eta=I1/(2*Idc),Pout=VDD*I1/2,Ropt=VDD/I1;
 // sayısal Fourier kontrolü
 const th=rng(-PI,PI,2001),id=th.map(t=>Math.abs(t)<phi?irf*(Math.cos(t)-Math.cos(phi)):0);let s0=0,s1=0;for(let i=1;i<th.length;i++){const d=th[i]-th[i-1];s0+=(id[i]+id[i-1])/2*d;s1+=(id[i]*Math.cos(th[i])+id[i-1]*Math.cos(th[i-1]))/2*d}
 const IdcN=s0/TAU,I1N=s1/PI;
 const tt=rng(0,720,600);plot($('#paP1'),{x0:0,x1:720,y0:0,y1:Im*1e3*1.1,xl:'ωt (°)',yl:'i_D (mA)',h:[{v:Idc*1e3,c:'vm'}],xf:v=>v+'',
  s:[{x:tt,y:tt.map(t=>{let a=((t%360)+360)%360;if(a>180)a-=360;a*=PI/180;return Math.abs(a)<phi?irf*(Math.cos(a)-Math.cos(phi))*1e3:0}),c:'s1',l:'i_D'},{x:tt,y:tt.map(t=>(Idc+I1*Math.cos(t*PI/180))*1e3),c:'s1d',l:'I_DC + I_1 cos'}]});
 const aa=rng(5,360,200),et=aa.map(a=>{const p=a/2*PI/180;return 100*(2*p-Math.sin(2*p))/(4*(Math.sin(p)-p*Math.cos(p)))}),po=aa.map(a=>{const p=a/2*PI/180;const ir=1/(1-Math.cos(p));return 100*(ir/(2*PI)*(2*p-Math.sin(2*p)))/0.5});
 plot($('#paP2'),{x0:0,x1:360,y0:0,y1:120,xl:T('İletim açısı 2φ (°)','Conduction angle 2φ (°)'),yl:'%',lgl:1,v:[{v:ang,c:'vz'},{v:180,c:'vm',l:'B'}],xf:v=>v+'',s:[{x:aa,y:et,c:'s1',l:T('verim η','efficiency η')},{x:aa,y:po,c:'s2',l:T('P_out (A sınıfına göre)','P_out (rel. to class A)')}]});
 const M=Z.mos(150,160,false,false,'M'+sb('1'));
 draw('#paSch',200,Z.rail(110,260,20)+ZR.lv(168,20,50,'RFC')+Z.w([168,70],[168,134])+Z.dot(168,100)+Z.w([168,100],[200,100])+Z.ch(200,100,30,'')+Z.w([230,100],[250,100])+Z.dot(250,100)+Z.w([250,100],[250,110])+Z.rv(250,110,50,'R'+sb('opt'))+Z.gnd(250,160)
  +M.s+Z.gnd(168,186)+Z.vsrc(80,175,'')+Z.w([80,165],[80,160],M.g)+Z.w([80,185],[80,190])+Z.gnd(80,190)+Z.t(60,140,'V'+sb('bias')+' + v'+sb('in')));
 $('#paOut').innerHTML=kv(T('Sınıf','Class'),ang>=359?'A':ang>180?'AB':Math.abs(ang-180)<1?'B':'C')+kv2('I<sub>DC</sub> = (i<sub>rf</sub>/π)(sinφ − φcosφ)',eng(Idc,'A'),eng(IdcN,'A'))
  +kv2('I<sub>1</sub> = (i<sub>rf</sub>/2π)(2φ − sin2φ)',eng(I1,'A'),eng(I1N,'A'))+kv('η = (2φ − sin2φ)/(4(sinφ − φcosφ))',fx(eta*100,1)+' %')
  +kv('P<sub>out</sub> = V<sub>DD</sub>I<sub>1</sub>/2',eng(Pout,'W')+' ('+fx(10*Math.log10(Pout/1e-3),1)+' dBm)')+kv('R<sub>opt</sub> = V<sub>DD</sub>/I<sub>1</sub>',eng(Ropt,'Ω'))+kv('P<sub>DC</sub>',eng(VDD*Idc,'W'))}
seg('#aCls',pa);['#aPhi','#aV','#aI'].forEach(i=>$(i).addEventListener('input',()=>{$$('#aCls button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.v==='x'));pa()}));

// ================================================================ 12. bütçe
function btc(){const st=[{n:'LNA',g:P('#bG1',15),nf:P('#bN1',2),ip:P('#bI1',-5)},{n:T('Filtre','Filter'),g:P('#bG2',-2),nf:-P('#bG2',-2),ip:P('#bI2',30)},{n:T('Mikser','Mixer'),g:P('#bG3',10),nf:P('#bN3',12),ip:P('#bI3',5)},{n:'IF',g:P('#bG4',20),nf:P('#bN4',15),ip:P('#bI4',10)}];
 const B=P('#bB',20)*1e6,snr=P('#bS',10);let G=1,F=1,invIP=0;const contF=[],contI=[];
 st.forEach((s,i)=>{const f=lin10(s.nf),cf=i===0?f-1+1:(f-1)/G;contF.push(i===0?f:cf);F+=i===0?f-1:(f-1)/G;const ci=G/lin10(s.ip-30);contI.push(ci);invIP+=ci;G*=lin10(s.g)});
 const NFt=10*Math.log10(F),IIP3=10*Math.log10(1/invIP)+30,Gt=10*Math.log10(G),sens=-174+10*Math.log10(B)+NFt+snr;
 // çubuk grafiği
 const svg=$('#btcP'),W=720,H=300,x0=60,bw=60;let s='';const mxF=Math.max(...contF.map(c=>c-(contF.indexOf(c)===0?1:0)));
 const fN=contF.map((c,i)=>i===0?c-1:c),tf=fN.reduce((a,b)=>a+b,0),ti=contI.reduce((a,b)=>a+b,0);
 s+=`<text x="${x0}" y="22">${T('F−1 katkısı (%)','share of F−1 (%)')}</text><text x="${x0+360}" y="22">${T('1/IIP3 katkısı (%)','share of 1/IIP3 (%)')}</text>`;
 st.forEach((q,i)=>{const h1=200*fN[i]/tf,h2=200*contI[i]/ti;s+=`<rect x="${x0+i*75}" y="${250-h1}" width="${bw}" height="${h1}" style="fill:var(--cob)"/><text x="${x0+i*75+bw/2}" y="${268}" text-anchor="middle">${q.n}</text><text x="${x0+i*75+bw/2}" y="${244-h1}" text-anchor="middle">${(100*fN[i]/tf).toFixed(0)}</text>`;
  s+=`<rect x="${x0+360+i*75}" y="${250-h2}" width="${bw}" height="${h2}" style="fill:var(--hot)"/><text x="${x0+360+i*75+bw/2}" y="${268}" text-anchor="middle">${q.n}</text><text x="${x0+360+i*75+bw/2}" y="${244-h2}" text-anchor="middle">${(100*contI[i]/ti).toFixed(0)}</text>`});
 s+=`<line class="gl" x1="40" x2="700" y1="250" y2="250"/>`;svg.innerHTML=s;
 draw('#btcSch',130,ZR.ant(20,70)+Z.w([20,70],[20,80],[30,80])+Z.box(30,64,48,32,'LNA')+Z.ar(78,80,92,80)+Z.box(92,64,44,32,'BPF')+Z.ar(136,80,152,80)+ZR.mix(166,80)+Z.ar(180,80,196,80)+Z.box(196,64,40,32,'IF')+Z.ar(236,80,256,80)+Z.t(258,84,'ADC')+Z.w([166,94],[166,112])+Z.t(158,124,'LO'));
 $('#btcOut').innerHTML=kv(T('Toplam kazanç','Total gain'),fx(Gt,1)+' dB')+kv('NF '+T('(Friis)','(Friis)'),fx(NFt,2)+' dB')+kv('IIP3',fx(IIP3,1)+' dBm')+kv('OIP3',fx(IIP3+Gt,1)+' dBm')
  +kv(T('Gürültü tabanı','Noise floor')+' −174 + 10log B + NF',fx(-174+10*Math.log10(B)+NFt,1)+' dBm')+kv(T('Duyarlılık','Sensitivity'),fx(sens,1)+' dBm')
  +kv(T('Serbest dinamik aralık','Spurious-free dynamic range')+' ⅔(IIP3 − N<sub>taban</sub>) − SNR',fx(2/3*(IIP3-(-174+10*Math.log10(B)+NFt))-snr,1)+' dB')}
['#bG1','#bN1','#bI1','#bG2','#bI2','#bG3','#bN3','#bI3','#bG4','#bN4','#bI4','#bB','#bS'].forEach(i=>$(i).addEventListener('input',btc));

const all=()=>{hat();uyd();tank();spir();genis();lna();mix();vco();pll();frac();pa();btc()};document.addEventListener('langchange',all);all();
"""

CSS = """
/* rfic tezgahı */
.an-sch .tlr{fill:var(--zone);stroke:currentColor;stroke-width:1.2}
#uyd[data-top=l] .uq{opacity:.45}
"""
