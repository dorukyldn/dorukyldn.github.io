"""Mikrodalga Tezgâhı: Rumpf Mikrodalga Mühendisliği ders notlarına bağlı etkileşimli modüller.

On dört modül, kursun 54 dersini sırayla kapsar: düzlem dalga ve kayıplı ortam, polarizasyon,
arayüzden saçılma ve çok katman, koaksiyel hat parametreleri, hat üzerinde saçılma, çok parçalı
uydurma, mikroşerit (Hammerstad ve kendi sonlu fark çözücümüz), Smith abağı ve saplama uydurma,
dalga kılavuzları, ağ parametreleri, rezonatörler, güç bölücü ve kuplörler, Luneburg merceği,
anten ve kablosuz bağlantı. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı
(tam karmaşık çözüm, ABCD zinciri, düğüm analizi, sayısal çözücü) yan yana verilir.
Değerler öğretim amaçlı örnektir. Ortak JS yardımcıları analog.py ve rfic_tezgah.py'den alınır.
"""

from etkilesimli import COMMON_JS, head
import rfic_tezgah as RT

N = "../../ders-notlari/mikrodalga/"
_r = RT.JS
BASE = _r[:_r.index("const lnk=")] + _r[_r.index("// ek şema parçaları"):_r.index("// ================================================================ 1. hat")]


def _ln(codes):
    return " · ".join(f'<a href="{N}{c.lower()}.html">{c}</a>' for c in codes)


def _f(i, lab, v, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<label{c}><span>{lab}</span><input id="{i}" value="{v}" inputmode="decimal"></label>'


_seg = RT._seg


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

    mods = [("dalga", "1", "Düzlem dalga", "Plane wave"), ("pol", "2", "Polarizasyon", "Polarization"),
            ("ara", "3", "Arayüz ve katman", "Interfaces and layers"), ("koax", "4", "Hat parametreleri", "Line parameters"),
            ("zin", "5", "Hatta saçılma", "Scattering on a line"), ("cok", "6", "Çok parçalı uydurma", "Multisection matching"),
            ("mik", "7", "Mikroşerit", "Microstrip"), ("smith", "8", "Smith abağı", "Smith chart"),
            ("dk", "9", "Dalga kılavuzu", "Waveguide"), ("ag", "10", "Ağ parametreleri", "Network parameters"),
            ("rez", "11", "Rezonatörler", "Resonators"), ("bol", "12", "Bölücü ve kuplörler", "Dividers and couplers"),
            ("lun", "13", "Luneburg merceği", "Luneburg lens"), ("bag", "14", "Kablosuz bağlantı", "Wireless link")]
    nav = "".join(f'<a href="#{i}">{n} · {t(a, e)}</a>' for i, n, a, e in mods)
    body = head(t, b, t("Araçlar · Mikrodalga", "Tools · Microwave"), "Mikrodalga <em>Tezgâhı</em>", "Microwave <em>Bench</em>",
                "Mikrodalga Mühendisliği dersinin 54 bölümüne bağlı etkileşimli eşlikçi. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana durur: tam karmaşık çözüm, ABCD zinciri, düğüm analizi ya da sayısal çözücü. Aradaki fark, formülün hangi yaklaşımı yaptığını gösterir.",
                "An interactive companion to all 54 lectures of the Microwave Engineering course. Each module shows the hand formula from the lecture notes next to the page's own calculation: an exact complex solution, an ABCD chain, nodal analysis or a numerical solver. The difference shows which approximation the formula makes.")
    body += f"""
<nav class="jump" style="margin-top:26px">{nav}</nav>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>"""

    body += sec("dalga", "1", "Düzlem dalga ve kayıplı ortam", "Plane waves and lossy media",
                "Frekans, bağıl geçirgenlik, kayıp tanjantı ve iletkenlikten karmaşık dalga sayısı ve dalga empedansı tam olarak hesaplanır. Düşük kayıp yaklaşımı α ≈ β tanδ<sub>eff</sub>/2 ile karşılaştırılır. İkinci grafik bu yaklaşımın kayıp tanjantı büyüdükçe nasıl bozulduğunu gösterir; iyi iletkende deri kalınlığı ayrıca verilir.",
                "The complex wavenumber and wave impedance are computed exactly from frequency, relative permittivity, loss tangent and conductivity, and compared with the low-loss approximation α ≈ β tanδ<sub>eff</sub>/2. The second plot shows how that approximation breaks down as the loss tangent grows; the skin depth of a good conductor is given too.",
                "", 180,
                _f("dF", "f (GHz)", 10) + _f("dEr", "ε<sub>r</sub>", 4) + _f("dMr", "µ<sub>r</sub>", 1) + _f("dTd", "tanδ", 0.02)
                + _f("dSg", t("σ ortam (S/m)", "σ medium (S/m)"), 0) + _f("dSm", t("σ metal (S/m)", "σ metal (S/m)"), "5.8e7"),
                [("dalgaP1", 300), ("dalgaP2", 300)], ["M1-01", "M1-02", "M1-03", "M1-04", "M1-05", "M1-06", "M1-07", "M1-08", "M1-09", "M1-11", "M1-12"])

    body += sec("pol", "2", "Polarizasyon", "Polarization",
                "İki dik bileşenin genliği ve aralarındaki faz farkı polarizasyonu belirler. Elips izi zamanda örneklenir; eksen oranı ve eğim hem izden hem sağ ve sol el dairesel bileşenlere ayrıştırmadan bulunur. Faz farkını kaydırmak doğrusaldan daireseldirden eliptiğe sürekli bir geçiş verir.",
                "The amplitudes of two orthogonal components and their phase difference set the polarization. The ellipse is sampled in time; axial ratio and tilt come both from the trace and from the decomposition into right- and left-hand circular components. Sweeping the phase difference moves continuously from linear to circular to elliptical.",
                "", 180,
                _f("pEx", "E<sub>x</sub>", 1) + _f("pEy", "E<sub>y</sub>", 1) + _f("pD", t("Faz farkı δ (°)", "Phase difference δ (°)"), -90),
                [("polP1", 300), ("polP2", 300)], ["M1-10"],
                "Kural: e<sup>+jωt</sup>, dalga +z yönünde, E = x̂E<sub>x</sub> + ŷE<sub>y</sub>e<sup>jδ</sup>; IEEE tanımında δ = −90° sağ el (RHCP). Ders videosundaki el işareti bunun tersidir (M1-10, Kendi notumuz).",
                "Convention: e<sup>+jωt</sup>, wave travelling in +z, E = x̂E<sub>x</sub> + ŷE<sub>y</sub>e<sup>jδ</sup>; with the IEEE definition δ = −90° is right-hand (RHCP). The lecture video uses the opposite sign (M1-10, our note).")

    body += sec("ara", "3", "Arayüzden saçılma ve çok katman", "Scattering at interfaces and layers",
                "Dik gelen dalga üç ortamdan geçer: ε<sub>r1</sub> | kalınlığı d olan katman ε<sub>r2</sub> | ε<sub>r3</sub>. Katmanın içindeki sonsuz yansıma dizisi giriş empedansı yöntemiyle kapalı biçimde toplanır. Katman çeyrek dalga kalınlığında ve ε<sub>r2</sub> = √(ε<sub>r1</sub>ε<sub>r3</sub>) olduğunda yansıma o frekansta sıfırlanır. İkinci grafik birinci ortamdaki duran dalgayı gösterir.",
                "A normally incident wave crosses three media: ε<sub>r1</sub> | a layer ε<sub>r2</sub> of thickness d | ε<sub>r3</sub>. The infinite series of bounces inside the layer is summed in closed form with the input-impedance method. With a quarter-wave layer and ε<sub>r2</sub> = √(ε<sub>r1</sub>ε<sub>r3</sub>) the reflection vanishes at that frequency. The second plot shows the standing wave in the first medium.",
                "", 170,
                _f("aE1", "ε<sub>r1</sub>", 1) + _f("aE2", "ε<sub>r2</sub>", 4) + _f("aE3", "ε<sub>r3</sub>", 16) + _f("aD", "d (mm)", 3.75) + _f("aF", "f (GHz)", 15),
                [("araP1", 300), ("araP2", 300)], ["M1-13", "M1-14", "M1-15"])

    body += sec("koax", "4", "İletim hattı parametreleri: koaksiyel hat", "Line parameters: coaxial line",
                "Geometri ve malzemeden birim uzunluk başına R, L, G, C bulunur; karmaşık Z<sub>0</sub> ve γ telgrafçı denklemlerinin tam çözümüdür. Yüksek frekansta iletken kaybı √f ile, dielektrik kaybı f ile büyür. Alçak frekansta R baskın olduğu için Z<sub>0</sub> kayıpsız değerinden uzaklaşır.",
                "R, L, G, C per unit length follow from geometry and materials; the complex Z<sub>0</sub> and γ are the exact solution of the telegrapher's equations. At high frequency conductor loss grows as √f and dielectric loss as f. At low frequency R dominates and Z<sub>0</sub> drifts away from its lossless value.",
                "", 150,
                _f("cA", t("İç yarıçap a (mm)", "Inner radius a (mm)"), 0.45) + _f("cB", t("Dış yarıçap b (mm)", "Outer radius b (mm)"), 1.5) + _f("cEr", "ε<sub>r</sub>", 2.1)
                + _f("cTd", "tanδ", 0.0004) + _f("cSg", "σ (S/m)", "5.8e7") + _f("cF", "f (GHz)", 1),
                [("koaxP1", 300), ("koaxP2", 300)], ["M2-01", "M2-02", "M2-03"],
                "TE<sub>11</sub> kesimi yaklaşık k<sub>c</sub> ≈ 2/(a+b) ile verilir.", "The TE<sub>11</sub> cutoff uses the approximation k<sub>c</sub> ≈ 2/(a+b).")

    body += sec("zin", "5", "Hat üzerinde saçılma ve empedans dönüşümü", "Scattering on a line and impedance transformation",
                "Yükten yansıyan dalga gelen dalgayla toplanır ve duran dalga oluşur. Gerilim tepe ve çukurlarının yeri yansıma katsayısının fazından, oranları VSWR'den gelir. Hattın girişinde görülen empedans ℓ/λ ile periyodiktir: λ/4'te Z<sub>0</sub><sup>2</sup>/Z<sub>L</sub>, λ/2'de yeniden Z<sub>L</sub>.",
                "The wave reflected from the load adds to the incident wave and forms a standing wave. The positions of voltage maxima and minima follow from the phase of the reflection coefficient, their ratio from the VSWR. The impedance seen at the line input is periodic in ℓ/λ: Z<sub>0</sub><sup>2</sup>/Z<sub>L</sub> at λ/4, Z<sub>L</sub> again at λ/2.",
                "", 150,
                _f("zZ0", "Z<sub>0</sub> (Ω)", 50) + _f("zR", "R<sub>L</sub> (Ω)", 100) + _f("zX", "X<sub>L</sub> (Ω)", 50) + _f("zL", "ℓ/λ", 0.15),
                [("zinP1", 300), ("zinP2", 300)], ["M2-04", "M2-05"])

    body += sec("cok", "6", "Çok parçalı uydurma", "Multisection matching",
                "Çeyrek dalga, binom (en düz) ve Chebyshev (eşit dalgalı) dönüştürücüler. Bölüm empedansları küçük yansıma teorisiyle bulunur; sonra tüm yapı ABCD zinciriyle tam çözülür. Bölüm sayısı arttıkça bant genişişler; Chebyshev aynı N için en geniş bandı verir.",
                "Quarter-wave, binomial (maximally flat) and Chebyshev (equal ripple) transformers. Section impedances come from small-reflection theory; then the whole structure is solved exactly with an ABCD chain. More sections widen the band; for the same N, Chebyshev gives the widest band.",
                _seg("kTyp", [("cheb", "Chebyshev"), ("bin", t("Binom", "Binomial")), ("qw", "λ/4")]), 150,
                _f("kZ0", "Z<sub>0</sub> (Ω)", 50) + _f("kRL", "R<sub>L</sub> (Ω)", 100) + _f("kN", t("Bölüm sayısı N", "Sections N"), 3, "kn") + _f("kGm", "Γ<sub>m</sub>", 0.05),
                [("cokP", 300)], ["M2-06", "M2-07"],
                "Bant genişliği |Γ| ≤ Γ<sub>m</sub> koşuluyla ölçülür.", "Bandwidth is measured with |Γ| ≤ Γ<sub>m</sub>.")

    body += sec("mik", "7", "Mikroşerit: Hammerstad ve sonlu fark", "Microstrip: Hammerstad and finite differences",
                "Mikroşeridin Z<sub>0</sub> ve ε<sub>eff</sub> değerleri iki yoldan bulunur: Hammerstad-Jensen kapalı formülü ve sayfanın kendi sonlu fark çözücüsü. Çözücü hat kesitinde Laplace denklemini SOR ile çözer ve kapasitansı alan enerjisinden hesaplar; dielektrikli ve dielektriksiz iki çözüm Z<sub>0</sub> ile ε<sub>eff</sub>'i verir. Hedef Z<sub>0</sub> için gereken genişlik de bulunur.",
                "The Z<sub>0</sub> and ε<sub>eff</sub> of a microstrip are found two ways: the closed-form Hammerstad-Jensen formula and the page's own finite-difference solver. The solver solves Laplace's equation over the cross-section with SOR and gets the capacitance from the field energy; the solutions with and without the dielectric give Z<sub>0</sub> and ε<sub>eff</sub>. The width needed for a target Z<sub>0</sub> is found too.",
                "", 150,
                _f("mEr", "ε<sub>r</sub>", 3.66) + _f("mH", "h (mm)", 0.508) + _f("mW", "w (mm)", 1.1) + _f("mF", "f (GHz)", 10) + _f("mZt", t("Hedef Z<sub>0</sub> (Ω)", "Target Z<sub>0</sub> (Ω)"), 50),
                [("mikP1", 300), ("mikP2", 300)], ["M3-01", "M3-02", "M7-10"],
                "Çözücü kaba bir ızgara kullanır (h/7 adım, 8h yüksekliğinde topraklı kutu, metal kalınlığı sıfır, şerit kenarındaki tekilliği dengelemek için şerit düğümleri bir hücre dar); birkaç yüzdelik fark beklenir, çok dar şeritte (w/h < 0.3) fark büyür. Hammerstad formülü radyal saplama dersinde (M7-10) de kullanılır.",
                "The solver uses a coarse grid (step h/7, a grounded box 8h tall, zero metal thickness, strip nodes one cell narrower to offset the edge singularity); a difference of a few percent is expected, more for very narrow strips (w/h < 0.3). The Hammerstad formula is also used in the radial stub lecture (M7-10).")

    body += sec("smith", "8", "Smith abağı ve tek saplama uydurma", "Smith chart and single-stub matching",
                "Yük abak üzerinde işaretlenir; hat boyunca kaynağa doğru ilerlemek sabit |Γ| çemberinde saat yönünde dönmektir (λ/2 = bir tur). Paralel saplama uydurmasında önce Re{y} = 1 çemberine dönülür, sonra saplama sanal kısmı sıfırlar. İki çözümün d ve ℓ değerleri açık ve kısa devre saplama için verilir.",
                "The load is marked on the chart; moving along the line toward the generator is a clockwise rotation on the constant-|Γ| circle (λ/2 = one turn). For shunt-stub matching we first rotate to the Re{y} = 1 circle, then the stub cancels the imaginary part. The d and ℓ of both solutions are given for open and short stubs.",
                "", 150,
                _f("sZ0", "Z<sub>0</sub> (Ω)", 50) + _f("sR", "R<sub>L</sub> (Ω)", 25) + _f("sX", "X<sub>L</sub> (Ω)", -30) + _f("sL", "ℓ/λ", 0.1),
                [("smithP", 420)], ["M4-01", "M4-02", "M4-03", "M4-04", "M4-05", "M4-06"],
                "Abakta çizilen nokta gerçek yansıma katsayısıdır; kesikli çember admitans abağının g = 1 çemberidir.",
                "Points on the chart are the actual reflection coefficient; the dashed circle is the g = 1 circle of the admittance chart.")

    body += sec("dk", "9", "Dalga kılavuzları", "Waveguides",
                "Paralel plaka ve dikdörtgen metal dalga kılavuzunda kipler, kesim frekansları ve dağınım. Her kip kesimin üstünde yayılır, altında söner. Seçilen kipin enine elektrik alanı kesitte çizilir; tek kipli çalışma bandı ve TE<sub>10</sub> iletken kaybı hesaplanır.",
                "Modes, cutoff frequencies and dispersion in parallel-plate and rectangular metal waveguides. Each mode propagates above cutoff and decays below it. The transverse electric field of the selected mode is drawn over the cross-section; the single-mode band and the TE<sub>10</sub> conductor loss are computed.",
                _seg("gTyp", [("rect", t("Dikdörtgen", "Rectangular")), ("pp", t("Paralel plaka", "Parallel plate"))]) + " " + _seg("gMod", [("te", "TE"), ("tm", "TM")]), 150,
                _f("gA", "a (mm)", 22.86) + _f("gB", "b (mm)", 10.16) + _f("gEr", "ε<sub>r</sub>", 1) + _f("gF", "f (GHz)", 10)
                + _f("gM", "m", 1) + _f("gN", "n", 0) + _f("gSg", "σ (S/m)", "5.8e7"),
                [("dkP1", 300), ("dkP2", 300)], ["M5-01", "M5-02", "M5-03", "M5-04"],
                "Paralel plakada aralık d = a'dır, b kullanılmaz; kip indisi n'dir.", "For the parallel plate the spacing is d = a and b is unused; the mode index is n.")

    body += sec("ag", "10", "Ağ parametreleri ve iki kapılılar", "Network parameters and two-ports",
                "Seçilen iki kapılı için ABCD matrisi kurulur; S, Z ve Y matrisleri ondan türetilir. Karşılıklılık (S<sub>12</sub> = S<sub>21</sub>, AD − BC = 1) ve kayıpsızlık (|S<sub>11</sub>|<sup>2</sup> + |S<sub>21</sub>|<sup>2</sup> = 1) denetlenir. Grafikler frekansla araya girme ve geri dönüş kaybını ve grup gecikmesini gösterir.",
                "The ABCD matrix of the selected two-port is built and S, Z and Y matrices are derived from it. Reciprocity (S<sub>12</sub> = S<sub>21</sub>, AD − BC = 1) and losslessness (|S<sub>11</sub>|<sup>2</sup> + |S<sub>21</sub>|<sup>2</sup> = 1) are checked. The plots show insertion and return loss and group delay across frequency.",
                _seg("nTop", [("lp", t("3. derece AGF", "3rd-order LPF")), ("ser", t("Seri RLC", "Series RLC")), ("sh", t("Paralel kol RLC", "Shunt RLC")), ("tl", t("Hat", "Line")), ("pad", t("π zayıflatıcı", "π pad"))]), 150,
                _f("nZ0", "Z<sub>0</sub> (Ω)", 50) + _f("nF0", "f<sub>0</sub> (GHz)", 2) + _f("nR", "R (Ω)", 10, "n-rlc") + _f("nL", "L (nH)", 4, "n-rlc") + _f("nC", t("C (pF, 0 = yok)", "C (pF, 0 = none)"), 1.6, "n-rlc")
                + _f("nZ", t("Hat Z (Ω)", "Line Z (Ω)"), 75, "n-tl") + _f("nT", t("θ @ f<sub>0</sub> (°)", "θ @ f<sub>0</sub> (°)"), 90, "n-tl") + _f("nA", t("Zayıflama (dB)", "Attenuation (dB)"), 6, "n-pad"),
                [("agP1", 300), ("agP2", 300)], ["M6-01", "M6-02", "M6-03", "M6-04", "M6-05", "M6-06", "M6-07", "M6-08"],
                "Matrisler f<sub>0</sub>'da verilir; AGF için f<sub>0</sub> kesim frekansıdır (Butterworth, g = 1, 2, 1).",
                "Matrices are given at f<sub>0</sub>; for the LPF f<sub>0</sub> is the cutoff frequency (Butterworth, g = 1, 2, 1).")

    body += sec("rez", "11", "Rezonatörler", "Resonators",
                "Seri ve paralel RLC devreleri, kısa devre sonlu λ/2 hat ve dikdörtgen kovuk. Rezonans frekansı, yüksüz Q ve bant genişliği ders formülleriyle; empedans eğrisi tam çözümden. Kovukta ilk kiplerin frekansları ve TE<sub>101</sub> kipinin iletken ve dielektrik Q'su hesaplanır.",
                "Series and parallel RLC circuits, a short-circuited λ/2 line and a rectangular cavity. Resonant frequency, unloaded Q and bandwidth from the lecture formulas; the impedance curve from the exact solution. For the cavity the first mode frequencies and the conductor and dielectric Q of TE<sub>101</sub> are computed.",
                _seg("rTyp", [("ser", t("Seri RLC", "Series RLC")), ("par", t("Paralel RLC", "Parallel RLC")), ("tl", t("λ/2 hat", "λ/2 line")), ("cav", t("Kovuk", "Cavity"))]), 150,
                _f("rR", t("R (Ω, seri)", "R (Ω, series)"), 2, "rz r-ser") + _f("rRp", t("R (Ω, paralel)", "R (Ω, parallel)"), 2000, "rz r-par") + _f("rL", "L (nH)", 5, "rz r-lc") + _f("rC", "C (pF)", 1, "rz r-lc")
                + _f("rZ", "Z<sub>0</sub> (Ω)", 50, "rz r-tl") + _f("rF", "f<sub>0</sub> (GHz)", 5, "rz r-tl") + _f("rEe", "ε<sub>eff</sub>", 2.7, "rz r-tl") + _f("rAl", "α (dB/m)", 3, "rz r-tl")
                + _f("rA", "a (mm)", 22.86, "rz r-cav") + _f("rB", "b (mm)", 10.16, "rz r-cav") + _f("rD", "d (mm)", 25, "rz r-cav") + _f("rEr", "ε<sub>r</sub>", 1, "rz r-cav")
                + _f("rTd", "tanδ", 0, "rz r-cav") + _f("rSg", "σ (S/m)", "5.8e7", "rz r-cav"),
                [("rezP", 300)], ["M7-01", "M7-02", "M7-03"])

    body += sec("bol", "12", "Güç bölücüler ve kuplörler", "Power dividers and couplers",
                "Dört yapı, iletim hattı admitans damgalarıyla kurulan düğüm analiziyle çözülür ve S matrisi S = (I − Z<sub>0</sub>Y)(I + Z<sub>0</sub>Y)<sup>−1</sup> ile bulunur. Kayıpsız T bölücü tüm kapılarda uyumlu olamaz; dirençli bölücü uyumludur ama 6 dB kaybeder; Wilkinson çıkışları yalıtır; dördün hibrit 90°, halka hibrit 180° faz farkı verir.",
                "Four structures are solved with nodal analysis built from transmission-line admittance stamps, and the S matrix follows from S = (I − Z<sub>0</sub>Y)(I + Z<sub>0</sub>Y)<sup>−1</sup>. The lossless T divider cannot be matched at all ports; the resistive divider is matched but loses 6 dB; the Wilkinson isolates its outputs; the quadrature hybrid gives 90° and the ring hybrid 180° between outputs.",
                _seg("bTyp", [("wil", "Wilkinson"), ("tj", t("Kayıpsız T", "Lossless T")), ("rd", t("Dirençli", "Resistive")), ("br", t("Dördün hibrit", "Quadrature hybrid")), ("rr", t("Halka hibrit", "Ring hybrid"))]), 170,
                _f("bZ0", "Z<sub>0</sub> (Ω)", 50) + _f("bF0", "f<sub>0</sub> (GHz)", 2) + _f("bK", t("P<sub>3</sub>/P<sub>2</sub> (dB, T)", "P<sub>3</sub>/P<sub>2</sub> (dB, T)"), 0, "bk"),
                [("bolP1", 300), ("bolP2", 300)], ["M7-04", "M7-05", "M7-06", "M7-07", "M7-08"])

    body += sec("lun", "13", "Luneburg merceği", "Luneburg lens",
                "Kırılma indisi n(r) = √(2 − r<sup>2</sup>) olan küre, paralel gelen ışınları karşı yüzeydeki tek bir noktaya toplar. Işınlar n<sup>2</sup>'yi potansiyel alan Hamilton denklemleriyle izlenir; Luneburg profilinde bu harmonik salınıcıdır ve kapalı çözümü vardır. Aynı boyutta türdeş bir küre küresel sapınç gösterir: kenar ışınları daha yakına odaklanır.",
                "A sphere with refractive index n(r) = √(2 − r<sup>2</sup>) focuses parallel rays to a single point on the opposite surface. Rays are traced with Hamilton's equations using n<sup>2</sup> as the potential; for the Luneburg profile this is a harmonic oscillator with a closed-form solution. A homogeneous sphere of the same size shows spherical aberration: edge rays focus closer.",
                _seg("lTyp", [("lun", "Luneburg"), ("hom", t("Türdeş küre", "Homogeneous sphere"))]), 150,
                _f("lRy", t("Işın sayısı", "Rays"), 13) + _f("lAn", t("Geliş açısı (°)", "Incidence angle (°)"), 0) + _f("lNh", t("Türdeş n", "Homogeneous n"), 1.5),
                [("lunP", 360)], ["M7-09"])

    body += sec("bag", "14", "Anten ve kablosuz bağlantı", "Antennas and the wireless link",
                "Friis iletim denklemiyle alınan güç, gürültü tabanı ve SNR payı hesaplanır. Anten kazancı ile etkin açıklık A<sub>e</sub> = Gλ<sup>2</sup>/4π birbirine bağlıdır. İkinci grafik sık yapılan yanılgıyı gösterir: kazançlar sabitse yüksek frekans daha çok kaybeder, açıklıklar sabitse daha az kaybeder.",
                "Received power, noise floor and SNR margin follow from the Friis transmission equation. Antenna gain and effective aperture are tied by A<sub>e</sub> = Gλ<sup>2</sup>/4π. The second plot shows a common misconception: with fixed gains higher frequency loses more, with fixed apertures it loses less.",
                "", 130,
                _f("kF", "f (GHz)", 2.4) + _f("kPt", "P<sub>t</sub> (dBm)", 20) + _f("kGt", "G<sub>t</sub> (dBi)", 6) + _f("kGr", "G<sub>r</sub> (dBi)", 6) + _f("kD", "d (km)", 1)
                + _f("kLx", t("Ek kayıplar (dB)", "Other losses (dB)"), 3) + _f("kNF", "NF (dB)", 6) + _f("kB", "B (MHz)", 20) + _f("kS", "SNR<sub>min</sub> (dB)", 10),
                [("bagP1", 300), ("bagP2", 300)], ["M8-01", "M8-02"],
                "Serbest uzay yayılımı; yer yansıması, sönümlenme ve atmosfer kaybı ek kayıplar kalemine konur.", "Free-space propagation; ground reflection, fading and atmospheric loss go into the other-losses entry.")

    return body + "<script>{" + COMMON_JS + RT.HELPERS + RT.ZLIB + BASE + JS + "}</script>"


JS = r"""
const ETA0=MU0*C0,NP2DB=20/Math.LN10;
const cexp=a=>{const e=Math.exp(a[0]);return[e*Math.cos(a[1]),e*Math.sin(a[1])]};
const csqrt=a=>{const r=cabs(a);let re=Math.sqrt(Math.max(0,(r+a[0])/2)),im=Math.sqrt(Math.max(0,(r-a[0])/2));if(a[1]<0)im=-im;return[re,im]};
const cs=(a,k)=>[a[0]*k,a[1]*k];
const zr=(v,m)=>Math.abs(v)<1e-9*Math.max(1,m)?0:v;
const cf=(z,d=2)=>{if(!isFinite(z[0])||!isFinite(z[1]))return '∞';const m=cabs(z),a=zr(z[0],m),b=zr(z[1],m);return fx(a,d)+(b>=0?' + j':' − j')+fx(Math.abs(b),d)};
const cpol=(z,d=3)=>cabs(z)<1e-9?'0':fx(cabs(z),d)+' ∠ '+fx(zr(deg(carg(z)),180),1)+'°';
const mmul=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>r.reduce((s,a,k)=>cadd(s,cmul(a,B[k][j])),[0,0])));
const meye=n=>[...Array(n)].map((_,i)=>[...Array(n)].map((_,j)=>[i===j?1:0,0]));
function minv(M){const n=M.length,A=M.map((r,i)=>[...r.map(x=>[...x]),...meye(n)[i]]);
 for(let c=0;c<n;c++){let p=c;for(let r=c+1;r<n;r++)if(cabs(A[r][c])>cabs(A[p][c]))p=r;[A[c],A[p]]=[A[p],A[c]];const d=A[c][c];if(cabs(d)<1e-300)return null;
  for(let k=0;k<2*n;k++)A[c][k]=cdiv(A[c][k],d);for(let r=0;r<n;r++)if(r!==c){const f=A[r][c];for(let k=0;k<2*n;k++)A[r][k]=csub(A[r][k],cmul(f,A[c][k]))}}
 return A.map(r=>r.slice(n))}
const mlnk=c=>`<a href="../../ders-notlari/mikrodalga/${c.toLowerCase()}.html">${c}</a>`;
const tlz=(Z0,ZL,t)=>{if(!isFinite(t))return ZL;return cmul([Z0,0],cdiv(cadd(ZL,[0,Z0*t]),cadd([Z0,0],cmul([0,t],ZL))))};
const abcdL=(Z,th)=>[[[Math.cos(th),0],[0,Z*Math.sin(th)]],[[0,Math.sin(th)/Z],[Math.cos(th),0]]];
const segs=(id,c)=>seg(id,c);
// 3 dB kenarları: vals eşiği geçtiği yerde doğrusal ara değerleme; ok(v) içeride mi
const band=(fs,vals,ok,i0)=>{if(!ok(vals[i0]))return NaN;let a=i0,b=i0;while(a>0&&ok(vals[a-1]))a--;while(b<fs.length-1&&ok(vals[b+1]))b++;if(a===0||b===fs.length-1)return NaN;
 const x=(i,j)=>{const thr=[vals[i],vals[j]];let lo=0,hi=1;for(let k=0;k<40;k++){const m=(lo+hi)/2,v=thr[0]+(thr[1]-thr[0])*m;(ok(v)===ok(thr[0]))?lo=m:hi=m}return fs[i]+(fs[j]-fs[i])*(lo+hi)/2};
 return x(b,b+1)-x(a,a-1)};

// ================================================================ 1. düzlem dalga
function kc(f,er,mr,td,sg){const w=TAU*f,ep=EPS0*er,mu=MU0*mr,ec=[ep,-ep*td-sg/w];const k=cmul([w,0],csqrt(cs(ec,mu)));return{k,eta:csqrt(cdiv([mu,0],ec)),w,ep,mu}}
function dalga(){const f=P('#dF',10)*1e9,er=P('#dEr',4),mr=P('#dMr',1),td=P('#dTd',0.02),sg=P('#dSg',0),sm=P('#dSm',5.8e7);
 const {k,eta,w,ep,mu}=kc(f,er,mr,td,sg),beta=k[0],alpha=-k[1],lt=td+sg/(w*ep),b0=w*Math.sqrt(mu*ep),aH=b0*lt/2;
 const lam=TAU/beta,lam0=C0/f,vp=w/beta,dsk=1/Math.sqrt(PI*f*MU0*sm),Rs=1/(sm*dsk);
 const zmax=Math.min(4*lam,Math.max(lam/2,alpha>0?5/alpha:Infinity)),zs=rng(0,zmax,500);
 plot($('#dalgaP1'),{x0:0,x1:zmax*1e3,y0:-1.1,y1:1.1,xl:'z (mm)',yl:'E / E₀',h:[{v:0,c:'ref'}],
  s:[{x:zs.map(z=>z*1e3),y:zs.map(z=>Math.exp(-alpha*z)*Math.cos(beta*z)),c:'s1',l:T('alan (t = 0)','field (t = 0)')},{x:zs.map(z=>z*1e3),y:zs.map(z=>Math.exp(-alpha*z)),c:'s2d',l:'e^(−αz)'},{x:zs.map(z=>z*1e3),y:zs.map(z=>-Math.exp(-alpha*z)),c:'s2d'}]});
 const lts=logsp(1e-3,100,200),rat=lts.map(l=>{const q=kc(f,er,mr,l,0);return -q.k[1]/(b0*l/2)}),rb=lts.map(l=>kc(f,er,mr,l,0).k[0]/b0);
 plot($('#dalgaP2'),{xlog:1,x0:1e-3,x1:100,y0:0,y1:Math.max(2.2,...rb)*1.05,xl:T('Etkin kayıp tanjantı','Effective loss tangent'),yl:T('tam / yaklaşık','exact / approx.'),xf:v=>v>=1?String(v):v.toExponential(0),v:[{v:lt,c:'vm'}],h:[{v:1,c:'ref'}],lgl:1,
  s:[{x:lts,y:rat,c:'s1',l:'α / (β₀ tanδ/2)'},{x:lts,y:rb,c:'s2',l:'β / β₀'}]});
 // şema: sönümlü dalga
 let d='',d2='';const sc=zmax/240;for(let i=0;i<=240;i++){const z=i*sc,a=Math.exp(-alpha*z);d+=(i?'L':'M')+(30+i)+' '+(80-46*a*Math.cos(beta*z)).toFixed(1);d2+=(i?'L':'M')+(30+i*0.92+i*0.0)+' '+(80+20*a*Math.cos(beta*z)+i*0).toFixed(1)}
 draw('#dalgaSch',180,`<path class="axis" d="M30 80H285"/><path d="${d}" style="stroke:var(--cob);stroke-width:2"/><path d="${d2}" style="stroke:var(--hot);stroke-width:1.5;opacity:.8"/>`+Z.ar(240,140,285,140)+Z.t(250,160,'k, z')+Z.t(8,40,'E','par')+Z.t(10,120,'H')+Z.t(40,172,'ε'+sb('r')+' = '+fx(er,2)+'  tanδ = '+fx(td,3)));
 const reg=lt<0.1?T('düşük kayıplı dielektrik','low-loss dielectric'):lt>10?T('iyi iletken','good conductor'):T('ara bölge','intermediate');
 $('#dalgaOut').innerHTML=kv('λ₀ = c/f',eng(lam0,'m'))+kv(T('Ortamda λ','λ in medium'),eng(lam,'m'))+kv('v<sub>p</sub> / c',fx(vp/C0,4))+kv('n = √(ε<sub>r</sub>µ<sub>r</sub>)',fx(Math.sqrt(er*mr),3))
  +kv('η',cf(eta,1)+' Ω')+kv('β',fx(beta,1)+' rad/m')+kv2('α',eng(aH,'Np/m')+' = '+fx(aH*NP2DB,3)+' dB/m',eng(alpha,'Np/m')+' = '+fx(alpha*NP2DB,3)+' dB/m')
  +kv(T('Nüfuz derinliği 1/α','Penetration depth 1/α'),alpha>0?eng(1/alpha,'m'):'∞')+kv(T('Etkin kayıp tanjantı','Effective loss tangent'),fx(lt,4)+' · '+reg)
  +kv(T('Metal deri kalınlığı δ','Metal skin depth δ'),eng(dsk,'m'))+kv('R<sub>s</sub> = 1/(σδ)',eng(Rs,'Ω/□'))}
['#dF','#dEr','#dMr','#dTd','#dSg','#dSm'].forEach(i=>$(i).addEventListener('input',dalga));

// ================================================================ 2. polarizasyon
function pol(){const Ex=P('#pEx',1),Ey=P('#pEy',1),dl=P('#pD',-90)*PI/180;
 const ts=rng(0,TAU,721),xs=ts.map(t=>Ex*Math.cos(t)),ys=ts.map(t=>Ey*Math.cos(t+dl)),rs=xs.map((x,i)=>Math.hypot(x,ys[i]));
 const imx=rs.indexOf(Math.max(...rs)),rmax=rs[imx],rmin=Math.min(...rs),arS=rmin<1e-9*rmax?Infinity:rmax/rmin;let tilt=deg(Math.atan2(ys[imx],xs[imx]));tilt=((tilt%180)+180)%180;if(tilt>90)tilt-=180;
 const eyj=cs(cexp([0,dl]),Ey),aR=cs(cadd([Ex,0],cmul([0,1],eyj)),Math.SQRT1_2),aL=cs(csub([Ex,0],cmul([0,1],eyj)),Math.SQRT1_2);
 const R=cabs(aR),L=cabs(aL),arH=Math.abs(R-L)<1e-12*(R+L)?Infinity:(R+L)/Math.abs(R-L),cross=-Ex*Ey*Math.sin(dl);
 const sense=Math.abs(cross)<1e-9?T('yok (doğrusal)','none (linear)'):cross>0?T('sağ el (RHCP)','right-hand (RHCP)'):T('sol el (LHCP)','left-hand (LHCP)');
 const typ=!isFinite(arS)?T('doğrusal','linear'):arS<1.001?T('dairesel','circular'):T('eliptik','elliptical');
 const m=Math.max(Ex,Ey,1e-9)*1.2,asp=642/246;
 plot($('#polP1'),{x0:-m*asp,x1:m*asp,y0:-m,y1:m,xl:'E_x',yl:'E_y',h:[{v:0,c:'ref'}],v:[{v:0,c:'ref'}],
  s:[{x:xs,y:ys,c:'s1',l:T('E izi','E trace')},{x:xs.slice(0,60),y:ys.slice(0,60),c:'s2',l:T('ilk 30° (yön)','first 30° (sense)')}]});
 const ws=rng(0,720,361);
 plot($('#polP2'),{x0:0,x1:720,y0:-m,y1:m,xl:'ωt (°)',yl:'E',h:[{v:0,c:'ref'}],s:[{x:ws,y:ws.map(w=>Ex*Math.cos(w*PI/180)),c:'s1',l:'E_x(t)'},{x:ws,y:ws.map(w=>Ey*Math.cos(w*PI/180+dl)),c:'s2',l:'E_y(t)'}]});
 draw('#polSch',180,`<path class="axis" d="M150 20V160M70 90H230"/>`+Z.t(234,94,'x')+Z.t(144,16,'y')+`<ellipse cx="150" cy="90" rx="${60*Ex/m*1.2}" ry="${60*Ey/m*1.2}" style="fill:none;stroke:var(--zone)"/>`
  +`<path d="M${150+60*xs[0]/m*1.1} ${90-60*ys[0]/m*1.1}`+xs.slice(1).map((x,i)=>`L${(150+60*x/m*1.1).toFixed(1)} ${(90-60*ys[i+1]/m*1.1).toFixed(1)}`).join('')+`" style="stroke:var(--cob);stroke-width:2"/>`
  +Z.ar(150+60*xs[20]/m*1.1,90-60*ys[20]/m*1.1,150+60*xs[34]/m*1.1,90-60*ys[34]/m*1.1)+Z.t(10,172,T('z ekrandan dışarı (dalga size gelir)','z out of the page (wave toward you)'),'muted'));
 $('#polOut').innerHTML=kv(T('Polarizasyon','Polarization'),typ)+kv(T('Dönüş','Sense'),sense)
  +kv2(T('Eksen oranı','Axial ratio'),isFinite(arH)?fx(arH,3)+' ('+Math.max(0,db(arH)).toFixed(2)+' dB)':'∞',isFinite(arS)?fx(arS,3)+' ('+Math.max(0,db(arS)).toFixed(2)+' dB)':'∞')
  +kv(T('Eğim açısı','Tilt angle'),isFinite(arS)&&arS<1.001?T('tanımsız (dairesel)','undefined (circular)'):fx(tilt,1)+'°')+kv('|a<sub>R</sub>|, |a<sub>L</sub>|',(R<1e-9?'0':fx(R,3))+', '+(L<1e-9?'0':fx(L,3)))
  +kv(T('Çapraz polarizasyon oranı','Cross-polar ratio'),L<1e-12||R<1e-12?(L<R?'−∞ dB':'+∞ dB'):fx(db(Math.min(R,L)/Math.max(R,L)),1)+' dB')
  +kv(T('RHCP antenle uyumsuzluk kaybı','Mismatch loss to an RHCP antenna'),R<1e-12?'∞':fx(-10*Math.log10(R*R/(R*R+L*L)),2)+' dB')}
['#pEx','#pEy','#pD'].forEach(i=>$(i).addEventListener('input',pol));

// ================================================================ 3. arayüz
function ara(){const e1=P('#aE1',1),e2=P('#aE2',4),e3=P('#aE3',16),d=P('#aD',3.75)*1e-3,f=P('#aF',10)*1e9;
 const n1=ETA0/Math.sqrt(e1),n2=ETA0/Math.sqrt(e2),n3=ETA0/Math.sqrt(e3);
 const G=fr=>{const t=Math.tan(TAU*fr*Math.sqrt(e2)/C0*d),zi=cmul([n2,0],cdiv([n3,n2*t],[n2,n3*t]));return cdiv(csub(zi,[n1,0]),cadd(zi,[n1,0]))};
 const fq=C0/(4*d*Math.sqrt(e2)),fmax=Math.max(3.2*fq,1.5*f),fs=rng(fmax/1000,fmax,500),gs=fs.map(G);
 const g=G(f),Rr=cabs(g)**2,g13=(n3-n1)/(n3+n1),eid=Math.sqrt(e1*e3),swr=(1+cabs(g))/(1-cabs(g));
 plot($('#araP1'),{x0:0,x1:fmax/1e9,y0:0,y1:1.05,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:T('Güç oranı','Power ratio'),v:[{v:f/1e9,c:'vm',l:'f'},{v:fq/1e9,c:'vz',l:'λ₂/4'}],h:[{v:g13*g13,c:'ref2'}],lgl:1,
  s:[{x:fs.map(x=>x/1e9),y:gs.map(q=>cabs(q)**2),c:'s1',l:'R = |Γ|²'},{x:fs.map(x=>x/1e9),y:gs.map(q=>1-cabs(q)**2),c:'s2',l:'T = 1 − R'}]});
 const l1=C0/(f*Math.sqrt(e1)),zs=rng(-1.5*l1,0,400),b1=TAU/l1;
 plot($('#araP2'),{x0:-1.5,x1:0,y0:0,y1:2.05,xl:T('z / λ₁ (katman z = 0\'da)','z / λ₁ (layer at z = 0)'),yl:'|E| / |E⁺|',h:[{v:1+cabs(g),c:'ref'},{v:1-cabs(g),c:'ref'}],
  s:[{x:zs.map(z=>z/l1),y:zs.map(z=>cabs(cadd([1,0],cmul(g,cexp([0,2*b1*z]))))),c:'s1',l:T('duran dalga','standing wave')}]});
 draw('#araSch',170,`<rect x="20" y="20" width="110" height="120" style="fill:none;stroke:none"/><rect x="130" y="20" width="50" height="120" style="fill:var(--cob);fill-opacity:.18;stroke:currentColor"/><rect x="180" y="20" width="100" height="120" style="fill:var(--cob);fill-opacity:.38;stroke:none"/>`
  +Z.t(40,36,'ε'+sb('r1'))+Z.t(140,36,'ε'+sb('r2'))+Z.t(210,36,'ε'+sb('r3'))+Z.ar(30,70,120,70)+Z.t(60,62,T('gelen','inc.'))+Z.ar(120,100,30,100)+Z.t(60,120,'Γ','par')+Z.ar(190,85,275,85)+Z.t(220,77,'T')
  +`<path d="M130 150H180"/>`+Z.t(148,165,'d'));
 $('#araOut').innerHTML=kv('Γ @ f',cpol(g))+kv('R @ f',fx(100*Rr,2)+' %')+kv('T @ f',fx(100*(1-Rr),2)+' %')+kv(T('VSWR (ortam 1)','VSWR (medium 1)'),isFinite(swr)?fx(swr,3):'∞')
  +kv2(T('Katmansız (1 → 3) R','Without layer (1 → 3) R'),'((η₃ − η₁)/(η₃ + η₁))² = '+fx(100*g13*g13,2)+' %',fx(100*cabs(G(1e-6))**2,2)+' % (f → 0)')
  +kv(T('Çeyrek dalga frekansı c/(4d√ε<sub>r2</sub>)','Quarter-wave frequency c/(4d√ε<sub>r2</sub>)'),eng(fq,'Hz'))+kv(T('İdeal ε<sub>r2</sub> = √(ε<sub>r1</sub>ε<sub>r3</sub>)','Ideal ε<sub>r2</sub> = √(ε<sub>r1</sub>ε<sub>r3</sub>)'),fx(eid,3))
  +kv('η₁, η₂, η₃',fx(n1,1)+', '+fx(n2,1)+', '+fx(n3,1)+' Ω')}
['#aE1','#aE2','#aE3','#aD','#aF'].forEach(i=>$(i).addEventListener('input',ara));

// ================================================================ 4. koaksiyel
function koax(){const a=P('#cA',0.45)*1e-3,b=P('#cB',1.5)*1e-3,er=P('#cEr',2.1),td=P('#cTd',4e-4),sg=P('#cSg',5.8e7),f=P('#cF',1)*1e9;
 const lb=Math.log(b/a),L=MU0/(TAU)*lb,C=TAU*EPS0*er/lb;
 const prm=fr=>{const w=TAU*fr,Rs=Math.sqrt(PI*fr*MU0/sg),R=Rs/TAU*(1/a+1/b),G=w*C*td,zs=[R,w*L],yp=[G,w*C];return{R,G,Z0:csqrt(cdiv(zs,yp)),g:csqrt(cmul(zs,yp))}};
 const q=prm(f),Z0h=60/Math.sqrt(er)*lb,aC=q.R/(2*Z0h),aD=q.G*Z0h/2,fte=C0/(PI*(a+b)/1*Math.sqrt(er))*1;
 const ft11=C0*2/(a+b)/(TAU*Math.sqrt(er));
 const fs=logsp(f/100,Math.min(f*100,ft11),300),aa=fs.map(fr=>{const p=prm(fr);return[p.R/(2*Z0h)*NP2DB,p.G*Z0h/2*NP2DB,p.g[0]*NP2DB]});
 plot($('#koaxP1'),{xlog:1,x0:fs[0]/1e9,x1:fs[299]/1e9,y0:0,y1:Math.max(...aa.map(x=>x[2]))*1.08,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'α (dB/m)',xf:v=>eng(v*1e9,'',2).replace(' ',''),v:[{v:f/1e9,c:'vm',l:'f'}],lgl:1,
  s:[{x:fs.map(x=>x/1e9),y:aa.map(x=>x[2]),c:'s1',l:T('toplam (tam)','total (exact)')},{x:fs.map(x=>x/1e9),y:aa.map(x=>x[0]),c:'s2',l:'α_c ≈ R/2Z₀'},{x:fs.map(x=>x/1e9),y:aa.map(x=>x[1]),c:'s2d',l:'α_d ≈ GZ₀/2'}]});
 const f2=logsp(1e3,f*10,300),zz=f2.map(fr=>prm(fr).Z0);
 plot($('#koaxP2'),{xlog:1,x0:1e-6,x1:f*10/1e9,y0:Math.min(0,...zz.map(z=>z[1]))*1.1,y1:Math.max(...zz.map(z=>z[0]),Z0h)*1.1,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'Z₀ (Ω)',xf:v=>eng(v*1e9,'',2).replace(' ',''),h:[{v:Z0h,c:'ref'}],
  s:[{x:f2.map(x=>x/1e9),y:zz.map(z=>z[0]),c:'s1',l:'Re Z₀'},{x:f2.map(x=>x/1e9),y:zz.map(z=>z[1]),c:'s2',l:'Im Z₀'}]});
 draw('#koaxSch',150,`<circle cx="80" cy="75" r="56" style="fill:var(--cob);fill-opacity:.15"/><circle cx="80" cy="75" r="${Math.max(4,56*a/b)}" style="fill:currentColor"/>`+Z.t(146,40,'a = '+eng(a,'m'))+Z.t(146,60,'b = '+eng(b,'m'))+Z.t(146,80,'ε'+sb('r')+' = '+fx(er,2))+Z.t(146,100,'b/a = '+fx(b/a,3)));
 $('#koaxOut').innerHTML=kv("L′ = (µ/2π) ln(b/a)",eng(L,'H/m'))+kv("C′ = 2πε/ln(b/a)",eng(C,'F/m'))+kv("R′ = (R<sub>s</sub>/2π)(1/a + 1/b)",eng(q.R,'Ω/m'))+kv("G′ = ωC′tanδ",eng(q.G,'S/m'))
  +kv2('Z₀',fx(Z0h,2)+' Ω = (60/√ε<sub>r</sub>) ln(b/a)',cf(q.Z0,2)+' Ω')+kv2('α',fx((aC+aD)*NP2DB,4)+' dB/m = α<sub>c</sub> + α<sub>d</sub>',fx(q.g[0]*NP2DB,4)+' dB/m')
  +kv(T('İletken / dielektrik payı','Conductor / dielectric share'),fx(100*aC/(aC+aD),0)+' / '+fx(100*aD/(aC+aD),0)+' %')+kv('β, v<sub>p</sub>/c',fx(q.g[1],2)+' rad/m, '+fx(TAU*f/q.g[1]/C0,4))
  +kv(T('TE<sub>11</sub> kesimi (yaklaşık)','TE<sub>11</sub> cutoff (approx.)'),eng(ft11,'Hz'))}
['#cA','#cB','#cEr','#cTd','#cSg','#cF'].forEach(i=>$(i).addEventListener('input',koax));

// ================================================================ 5. hatta saçılma
function zin(){const Z0=P('#zZ0',50),R=P('#zR',100),X=P('#zX',50),l=P('#zL',0.15),ZL=[R,X];
 const g=cdiv(csub(ZL,[Z0,0]),cadd(ZL,[Z0,0])),G=cabs(g),swr=(1+G)/(1-G),th=carg(g);
 let dmax=th/(4*PI);dmax=((dmax%0.5)+0.5)%0.5;const dmin=(dmax+0.25)%0.5;
 const Zi=tlz(Z0,ZL,Math.tan(TAU*l)),gi=cmul(g,cexp([0,-4*PI*l]));
 const ds=rng(0,1,500);
 plot($('#zinP1'),{x0:-1,x1:0,y0:0,y1:2.05,xl:T('−d / λ (yük d = 0\'da)','−d / λ (load at d = 0)'),yl:'|V| / |V⁺|',h:[{v:1+G,c:'ref'},{v:1-G,c:'ref'}],v:[{v:-l,c:'vm',l:'ℓ'},{v:-dmin,c:'vz',l:'V_min'}],
  s:[{x:ds.map(d=>-d),y:ds.map(d=>cabs(cadd([1,0],cmul(g,cexp([0,-4*PI*d]))))),c:'s1',l:T('gerilim','voltage')},{x:ds.map(d=>-d),y:ds.map(d=>cabs(csub([1,0],cmul(g,cexp([0,-4*PI*d]))))),c:'s2d',l:T('akım × Z₀','current × Z₀')}]});
 const ls=rng(0,0.5,600),zz=ls.map(x=>tlz(Z0,ZL,Math.tan(TAU*x))),lim=Math.min(6*Z0,Math.max(...zz.map(z=>Math.max(Math.abs(z[0]),Math.abs(z[1]))))*1.05);
 plot($('#zinP2'),{x0:0,x1:0.5,y0:-lim,y1:lim,xl:'ℓ / λ',yl:'Z_in (Ω)',h:[{v:0,c:'ref'},{v:Z0,c:'ref2'}],v:[{v:l%0.5,c:'vm',l:'ℓ'}],
  s:[{x:ls,y:zz.map(z=>Math.abs(z[0])>lim?NaN:z[0]),c:'s1',l:'Re Z_in'},{x:ls,y:zz.map(z=>Math.abs(z[1])>lim?NaN:z[1]),c:'s2',l:'Im Z_in'}]});
 draw('#zinSch',150,Z.vsrc(30,90,'')+Z.w([30,80],[30,50],[60,50])+ZR.tl(60,50,150,'Z'+sb('0')+', ℓ = '+fx(l,3)+'λ')+Z.w([210,50],[250,50],[250,60])+Z.rv(250,60,60,'Z'+sb('L'))+Z.w([250,120],[250,130],[30,130],[30,100])+Z.gnd(140,130)+Z.t(56,80,'Z'+sb('in'),'par'));
 $('#zinOut').innerHTML=kv('Γ<sub>L</sub>',cpol(g))+kv('VSWR',isFinite(swr)?fx(swr,3):'∞')+kv(T('Geri dönüş kaybı','Return loss'),fx(-db(G),2)+' dB')+kv(T('Uyumsuzluk kaybı','Mismatch loss'),fx(-10*Math.log10(1-G*G),3)+' dB')
  +kv(T('İlk V<sub>max</sub> / V<sub>min</sub> (yükten)','First V<sub>max</sub> / V<sub>min</sub> (from load)'),fx(dmax,4)+'λ / '+fx(dmin,4)+'λ')+kv('Z<sub>max</sub> = Z₀·VSWR, Z<sub>min</sub> = Z₀/VSWR',fx(Z0*swr,1)+' / '+fx(Z0/swr,1)+' Ω')
  +kv('Z<sub>in</sub>(ℓ)',cf(Zi,2)+' Ω')+kv('Γ(ℓ) = Γ<sub>L</sub>e<sup>−j2βℓ</sup>',cpol(gi))+kv(T('λ/4 dönüşümü Z₀²/Z<sub>L</sub>','λ/4 inversion Z₀²/Z<sub>L</sub>'),cf(cdiv([Z0*Z0,0],ZL),2)+' Ω')}
['#zZ0','#zR','#zX','#zL'].forEach(i=>$(i).addEventListener('input',zin));

// ================================================================ 6. çok parçalı uydurma
function cok(){const ty=segv('#kTyp'),Z0=P('#kZ0',50),RL=P('#kRL',100),Gm=Math.max(1e-4,P('#kGm',0.05));let Nn=Math.max(1,Math.min(10,Math.round(P('#kN',3))));if(ty==='qw')Nn=1;$('#cok').dataset.top=ty;
 const lr=Math.log(RL/Z0);let gam=[],bwH,secm=NaN;
 if(ty==='qw'||Nn===1&&ty!=='cheb'){gam=[lr/2];}
 if(ty==='bin'&&Nn>1){const c=n=>{let r=1;for(let i=0;i<n;i++)r=r*(Nn-i)/(i+1);return r};gam=[...Array(Nn)].map((_,n)=>Math.pow(2,-Nn)*c(n)*lr*1)}
 if(ty==='bin'&&Nn===1)gam=[lr];
 if(ty==='cheb'){const A=Gm*Math.sign(lr),x=Math.abs(lr)/(2*Gm);secm=x<=1?1:Math.cosh(Math.acosh(x)/Nn);
  const TN=v=>Math.abs(v)<=1?Math.cos(Nn*Math.acos(v)):Math.sign(v)**Nn*Math.cosh(Nn*Math.acosh(Math.abs(v)));
  const M=2000,g=[...Array(M)].map((_,i)=>A*TN(secm*Math.cos(PI*(i+0.5)/M)));
  const co=k=>g.reduce((s,v,i)=>s+v*Math.cos(k*PI*(i+0.5)/M),0)/M*(k?2:1);
  // Γ(θ)e^{jNθ} = Σ Γn cos((N−2n)θ); ln(Z_{n+1}/Z_n) ≈ 2Γn
  gam=[...Array(Nn+1)].map((_,n)=>{const k=Math.abs(Nn-2*n);return k===0?co(0):co(k)/2}).map(v=>2*v);
  const s=gam.reduce((a,b)=>a+b,0);gam=gam.map(v=>v*lr/s);gam=gam.slice(0,Nn+1)}
 // bölüm empedansları
 let Zs=[],z=Z0;if(ty==='cheb'){for(let i=0;i<Nn;i++){z*=Math.exp(gam[i]);Zs.push(z)}}else if(ty==='bin'&&Nn>1){for(let i=0;i<Nn;i++){z*=Math.exp(gam[i]);Zs.push(z)}}else{Zs=[Math.sqrt(Z0*RL)]}
 if(ty==='cheb'){/* ara empedanslar Z_{n+1} = Z_n e^{2Γn}; son adım yüke gider */}
 const Gin=fr=>{let M=meye(2);for(const zz of Zs)M=mmul(M,abcdL(zz,PI/2*fr));const zi=cdiv(cadd(cs(M[0][0],RL),M[0][1]),cadd(cs(M[1][0],RL),M[1][1]));return cabs(cdiv(csub(zi,[Z0,0]),cadd(zi,[Z0,0])))};
 const fs=rng(0.001,2,700),gs=fs.map(Gin);
 let i0=fs.findIndex(x=>x>=1),lo=i0,hi=i0;while(lo>0&&gs[lo-1]<=Gm*1.02)lo--;while(hi<fs.length-1&&gs[hi+1]<=Gm*1.02)hi++;const bwP=gs[i0]<=Gm*1.02?fs[hi]-fs[lo]:0;
 const nS=Zs.length;
 if(ty==='cheb')bwH=2-4/PI*Math.acos(1/secm);
 else if(ty==='bin'&&nS>1){const A=Math.pow(2,-nS)*(RL-Z0)/(RL+Z0);bwH=2-4/PI*Math.acos(0.5*Math.pow(Gm/Math.abs(A),1/nS))}
 else bwH=2-4/PI*Math.acos(Gm/Math.sqrt(1-Gm*Gm)*2*Math.sqrt(Z0*RL)/Math.abs(RL-Z0));
 plot($('#cokP'),{x0:0,x1:2,y0:0,y1:Math.max(...gs)*1.08,xl:'f / f₀',yl:'|Γ_in|',h:[{v:Gm,c:'vz'}],v:[{v:1,c:'vm'}],s:[{x:fs,y:gs,c:'s1',l:T('tam ABCD çözümü','exact ABCD solution')}]});
 let s=Z.w([10,70],[30,70])+Z.t(6,60,'Z'+sb('0'));const w=Math.min(60,220/nS);Zs.forEach((zz,i)=>{s+=`<rect class="tlr" x="${30+i*w}" y="${70-(6+zz/Math.max(...Zs,RL)*14)}" width="${w}" height="${2*(6+zz/Math.max(...Zs,RL)*14)}"/>`+Z.t(30+i*w+4,120+(i%2)*14,fx(zz,1))});
 s+=Z.w([30+nS*w,70],[270,70],[270,80])+Z.rv(270,80,40,'R'+sb('L'))+Z.gnd(270,120)+Z.t(34,30,nS+' × λ/4');draw('#cokSch',150,s);
 $('#cokOut').innerHTML=kv(T('Bölüm empedansları','Section impedances'),Zs.map(x=>fx(x,2)).join(' · ')+' Ω')+kv2(T('Bağıl bant genişliği Δf/f₀','Fractional bandwidth Δf/f₀'),isFinite(bwH)?fx(100*bwH,1)+' %':'—',fx(100*bwP,1)+' %')
  +kv('|Γ| @ f₀',(v=>v<1e-4?'< 1e-4':fx(v,4))(Gin(1)))+kv(T('Γ<sub>m</sub> için geri dönüş kaybı','Return loss at Γ<sub>m</sub>'),fx(-db(Gm),1)+' dB')+(ty==='cheb'?kv('sec θ<sub>m</sub>',fx(secm,4)):'')}
seg('#kTyp',cok);['#kZ0','#kRL','#kN','#kGm'].forEach(i=>$(i).addEventListener('input',cok));

// ================================================================ 7. mikroşerit
function hj(u,er){const a=1+Math.log((u**4+(u/52)**2)/(u**4+0.432))/49+Math.log(1+(u/18.1)**3)/18.7,b=0.564*((er-0.9)/(er+3))**0.053;
 const ee=(er+1)/2+(er-1)/2*(1+10/u)**(-a*b),F=6+(TAU-6)*Math.exp(-((30.666/u)**0.7528)),z1=ETA0/TAU*Math.log(F/u+Math.sqrt(1+(2/u)**2));return{ee,z:z1/Math.sqrt(ee)}}
function fdm(er,u){const nh=7,Ny=8*nh,Nx=Math.min(300,Math.max(Math.round((u+14)*nh),16*nh)),nw=Math.max(2,Math.round(u*nh)),i0=Math.round((Nx-nw)/2),i1=i0+nw-1,jh=nh;
 const run=e=>{const W=Nx+1,phi=new Float64Array(W*(Ny+1)),fix=new Uint8Array(W*(Ny+1));
  for(let i=0;i<=Nx;i++){fix[i]=1;fix[Ny*W+i]=1}for(let j=0;j<=Ny;j++){fix[j*W]=1;fix[j*W+Nx]=1}for(let i=i0;i<=i1;i++){phi[jh*W+i]=1;fix[jh*W+i]=1}
  const eu=j=>j+1<=jh?e:1,ed=j=>j<=jh?e:1,eh=j=>j<jh?e:j===jh?(e+1)/2:1,om=1.9;
  for(let it=0;it<900;it++){for(let j=1;j<Ny;j++){const a=eu(j),c=ed(j),h=eh(j),s=a+c+2*h;for(let i=1;i<Nx;i++){const k=j*W+i;if(fix[k])continue;
   const v=(a*phi[k+W]+c*phi[k-W]+h*(phi[k+1]+phi[k-1]))/s;phi[k]+=om*(v-phi[k])}}}
  let E=0;for(let j=0;j<=Ny;j++)for(let i=0;i<Nx;i++){const d=phi[j*W+i+1]-phi[j*W+i];E+=eh(j)*d*d}
  for(let j=0;j<Ny;j++)for(let i=0;i<=Nx;i++){const d=phi[(j+1)*W+i]-phi[j*W+i];E+=(j+1<=jh?e:1)*d*d}return{E,phi,W}};
 const r=run(er),r0=run(1);return{z:ETA0/Math.sqrt(r.E*r0.E),ee:r.E/r0.E,phi:r.phi,W:r.W,Nx,Ny,i0,i1,jh,u:nw/nh}}
function mik(){const er=P('#mEr',3.66),h=P('#mH',0.508)*1e-3,w=P('#mW',1.1)*1e-3,f=P('#mF',10)*1e9,zt=P('#mZt',50),u=w/h;
 const H=hj(u,er),F=fdm(er,u);let a=0.01,b=100;for(let k=0;k<80;k++){const m=Math.sqrt(a*b);if(hj(m,er).z>zt)a=m;else b=m}const ut=Math.sqrt(a*b);
 // potansiyel haritası
 const svg=$('#mikP1'),st=Math.max(1,Math.ceil(F.Nx/110)),cw=Math.min(680/F.Nx,270/F.Ny),ox=(720-cw*F.Nx)/2,oy=290;let s='';
 for(let j=0;j<F.Ny;j+=st)for(let i=0;i<F.Nx;i+=st){const v=F.phi[j*F.W+i];if(v<0.02)continue;s+=`<rect x="${(ox+i*cw).toFixed(1)}" y="${(oy-(j+st)*cw).toFixed(1)}" width="${(st*cw+0.4).toFixed(1)}" height="${(st*cw+0.4).toFixed(1)}" style="fill:var(--cob);fill-opacity:${v.toFixed(2)};stroke:none"/>`}
 s+=`<rect x="${ox}" y="${oy-F.jh*cw}" width="${F.Nx*cw}" height="${F.jh*cw}" style="fill:none;stroke:var(--hot);stroke-dasharray:4 4"/><rect x="${ox}" y="${oy-F.Ny*cw}" width="${F.Nx*cw}" height="${F.Ny*cw}" style="fill:none;stroke:currentColor;stroke-width:1.5"/>`
  +`<line x1="${ox+F.i0*cw}" x2="${ox+F.i1*cw}" y1="${oy-F.jh*cw}" y2="${oy-F.jh*cw}" style="stroke:currentColor;stroke-width:5"/><text x="${ox+6}" y="${oy-F.Ny*cw+16}">${T('potansiyel φ (sonlu fark, SOR)','potential φ (finite difference, SOR)')}</text>`;
 svg.innerHTML=s;
 const us=logsp(0.1,10,120),zz=us.map(x=>hj(x,er));
 plot($('#mikP2'),{xlog:1,x0:0.1,x1:10,y0:0,y1:Math.max(...zz.map(q=>q.z))*1.05,xl:'w / h',yl:'Z₀ (Ω)',y2:{y0:1,y1:er,l:'ε_eff'},v:[{v:u,c:'vm',l:T('şu an','now')}],h:[{v:zt,c:'ref2'}],
  s:[{x:us,y:zz.map(q=>q.z),c:'s1',l:'Z₀ (Hammerstad)'},{x:us,y:zz.map(q=>q.ee),c:'s2',ax:2,l:'ε_eff (Hammerstad)'}]});
 draw('#mikSch',150,`<rect x="20" y="80" width="260" height="40" style="fill:var(--cob);fill-opacity:.18;stroke:none"/><path d="M20 120H280" style="stroke-width:4"/><path d="M${150-Math.min(110,40*u)} 80H${150+Math.min(110,40*u)}" style="stroke-width:5"/>`
  +Z.t(132,72,'w')+Z.t(286,104,'h')+Z.t(30,104,'ε'+sb('r'))+Z.t(30,140,T('toprak','ground')));
 const lg=C0/(f*Math.sqrt(H.ee));
 $('#mikOut').innerHTML=kv2('Z₀',fx(H.z,2)+' Ω (Hammerstad)',fx(F.z,2)+' Ω ('+T('sonlu fark','finite diff.')+')')+kv2('ε<sub>eff</sub>',fx(H.ee,3),fx(F.ee,3))
  +kv('w/h',fx(u,3)+(Math.abs(F.u-u)/u>0.05?' ('+T('ızgarada ','on grid ')+fx(F.u,3)+')':''))+kv(T('Hedef Z₀ için w','w for target Z₀'),eng(ut*h,'m')+' (w/h = '+fx(ut,3)+')')
  +kv('λ<sub>g</sub> @ f',eng(lg,'m'))+kv('λ<sub>g</sub>/4',eng(lg/4,'m'))}
['#mEr','#mH','#mW','#mF','#mZt'].forEach(i=>$(i).addEventListener('input',mik));

// ================================================================ 8. Smith
function smith(){const Z0=P('#sZ0',50),R=P('#sR',25),X=P('#sX',-30),l=P('#sL',0.1),zl=[R/Z0,X/Z0];
 const g=cdiv(csub(zl,[1,0]),cadd(zl,[1,0])),G=cabs(g),swr=(1+G)/(1-G),cx=360,cy=210,RR=190,PX=q=>(cx+RR*q[0]).toFixed(1),PY=q=>(cy-RR*q[1]).toFixed(1);
 let s=`<defs><clipPath id="smC"><circle cx="${cx}" cy="${cy}" r="${RR}"/></clipPath></defs><g clip-path="url(#smC)">`;
 for(const r of [0.2,0.5,1,2,5])s+=`<circle class="${r===1?'smg1':'smg'}" cx="${cx+RR*r/(1+r)}" cy="${cy}" r="${RR/(1+r)}"/>`;
 for(const x of [0.2,0.5,1,2,5])for(const sg of [1,-1])s+=`<circle class="${x===1?'smg1':'smg'}" cx="${cx+RR}" cy="${cy-sg*RR/x}" r="${RR/x}"/>`;
 s+=`<line class="smg1" x1="${cx-RR}" x2="${cx+RR}" y1="${cy}" y2="${cy}"/><circle class="smd" cx="${cx-RR/2}" cy="${cy}" r="${RR/2}"/></g><circle class="smg1" cx="${cx}" cy="${cy}" r="${RR}"/>`;
 for(const r of [0.2,0.5,1,2,5])s+=`<text x="${cx+RR*(r-1)/(r+1)+3}" y="${cy-4}" class="vl">${r}</text>`;
 for(const x of [0.2,0.5,1,2,5])for(const sg of [1,-1]){const q=cdiv([-1+0,sg*x],[1,sg*x]);const p=cdiv(csub([0,sg*x],[1,0]),cadd([0,sg*x],[1,0]));s+=`<text x="${(cx+RR*1.07*p[0]-8).toFixed(0)}" y="${(cy-RR*1.07*p[1]+4).toFixed(0)}" class="vl">${sg>0?'+':'−'}j${x}</text>`}
 s+=`<circle class="smv" cx="${cx}" cy="${cy}" r="${RR*G}"/>`;
 // ℓ dönüşü
 const arc=(g0,a0,a1,c)=>{let d='';for(let i=0;i<=80;i++){const a=a0+(a1-a0)*i/80,q=cmul(g0,cexp([0,a]));d+=(i?'L':'M')+PX(q)+' '+PY(q)}return `<path class="${c}" d="${d}"/>`};
 const gi=cmul(g,cexp([0,-4*PI*l]));s+=arc(g,0,-4*PI*l,'s1');
 // saplama çözümleri: Re{y(d)} = 1
 const yd=d=>{const q=cmul(g,cexp([0,-4*PI*d]));return cdiv(csub([1,0],q),cadd([1,0],q))};const sols=[];
 if(G>1e-6){const N=2000;let pv=yd(0)[0]-1;for(let i=1;i<=N;i++){const d=0.5*i/N,v=yd(d)[0]-1;if(pv*v<=0&&isFinite(v)){let a=0.5*(i-1)/N,b=d;for(let k=0;k<60;k++){const m=(a+b)/2;((yd(a)[0]-1)*(yd(m)[0]-1)<=0)?b=m:a=m}const dd=(a+b)/2,bb=yd(dd)[1];
  let lo=Math.atan(-bb)/TAU;lo=(lo+0.5)%0.5;let ls=Math.atan(1/bb)/TAU;ls=(ls+0.5)%0.5;sols.push({d:dd,b:bb,lo,ls})}pv=v}}
 if(sols[0]){const q=sols[0],g1=cmul(g,cexp([0,-4*PI*q.d]));s+=arc(g,0,-4*PI*q.d,'s2d');let d='';for(let i=0;i<=60;i++){const y=[1,q.b*(1-i/60)],gg=cdiv(csub([1,0],y),cadd([1,0],y));d+=(i?'L':'M')+PX(gg)+' '+PY(gg)}s+=`<path class="s2" d="${d}"/>`}
 s+=`<circle class="pz" cx="${PX(g)}" cy="${PY(g)}" r="5"/><text x="${+PX(g)+8}" y="${+PY(g)-8}">z_L</text><circle class="ph" cx="${PX(gi)}" cy="${PY(gi)}" r="4.5"/><text x="${+PX(gi)+8}" y="${+PY(gi)+14}">z_in(ℓ)</text>`;
 s+=`<text x="20" y="30">${T('mavi: ℓ boyunca kaynağa doğru','blue: along ℓ toward generator')}</text><text x="20" y="48" style="fill:var(--hot)">${T('turuncu: saplama çözümü 1','orange: stub solution 1')}</text>`;
 $('#smithP').innerHTML=s;
 draw('#smithSch',150,Z.vsrc(20,80,'')+Z.w([20,70],[20,40],[40,40])+ZR.tl(40,40,90,'')+Z.dot(130,40)+ZR.tl(130,40,90,'d')+Z.w([220,40],[260,40],[260,55])+Z.rv(260,55,50,'Z'+sb('L'))+Z.w([260,105],[260,115])+Z.gnd(260,115)
  +`<path d="M130 40V60"/><rect class="tlr" x="123" y="60" width="14" height="60"/>`+Z.t(144,96,'ℓ'+sb('s'))+Z.w([20,90],[20,115])+Z.gnd(20,115));
 const zi=tlz(1,zl,Math.tan(TAU*l));
 $('#smithOut').innerHTML=kv('z<sub>L</sub> = Z<sub>L</sub>/Z₀',cf(zl,3))+kv('y<sub>L</sub> = 1/z<sub>L</sub>',cf(cinv(zl),3))+kv('Γ<sub>L</sub>',cpol(g))+kv('VSWR',isFinite(swr)?fx(swr,3):'∞')
  +kv('z<sub>in</sub>(ℓ)',cf(zi,3)+' → '+cf(cs(zi,Z0),1)+' Ω')
  +sols.map((q,i)=>`<div class="kv wide"><span>${T('Saplama çözümü ','Stub solution ')+(i+1)}</span><b>d = ${fx(q.d,4)}λ, b = ${fx(q.b,3)} · ${T('açık devre saplama','open stub')} ℓ = ${fx(q.lo,4)}λ · ${T('kısa devre saplama','short stub')} ℓ = ${fx(q.ls,4)}λ</b></div>`).join('')
  +(sols.length?'':kv(T('Saplama','Stub'),G<=1e-6?T('yük zaten uyumlu','load already matched'):T('çözüm yok','no solution')))}
['#sZ0','#sR','#sX','#sL'].forEach(i=>$(i).addEventListener('input',smith));

// ================================================================ 9. dalga kılavuzu
function dk(){const ty=segv('#gTyp'),md=segv('#gMod'),a=P('#gA',22.86)*1e-3,b=P('#gB',10.16)*1e-3,er=P('#gEr',1),f=P('#gF',10)*1e9,sg=P('#gSg',5.8e7);
 const m=Math.max(0,Math.round(P('#gM',1))),n=Math.max(0,Math.round(P('#gN',0))),v=C0/Math.sqrt(er),eta=ETA0/Math.sqrt(er),k=TAU*f/v;
 const modes=[];if(ty==='rect'){for(let i=0;i<=6;i++)for(let j=0;j<=6;j++){if(i===0&&j===0)continue;const fc=v/2*Math.hypot(i/a,j/b);modes.push({nm:'TE'+i+j,fc,te:1,m:i,n:j});if(i>0&&j>0)modes.push({nm:'TM'+i+j,fc,te:0,m:i,n:j})}}
 else{modes.push({nm:'TEM',fc:0,te:0,m:0,n:0});for(let i=1;i<=8;i++){const fc=i*v/(2*a);modes.push({nm:'TE'+i,fc,te:1,n:i},{nm:'TM'+i,fc,te:0,n:i})}}
 modes.sort((p,q)=>p.fc-q.fc||(q.te-p.te));
 const first=modes.filter(q=>q.fc>0),f1=first[0].fc,f2=first.find(q=>q.fc>f1*1.0001)?.fc??Infinity,sb1=ty==='pp'?[0,f1]:[f1,f2];
 const fmax=Math.max(1.6*f,2.6*f1),fs=rng(0,fmax,400),cls=['s1','s2','s3','s1d','s2d','s4'];
 const show=modes.slice(0,6);
 plot($('#dkP1'),{x0:0,x1:fmax/1e9,y0:0,y1:TAU*fmax/v*1.02,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'β (rad/m)',v:[{v:f/1e9,c:'vm',l:'f'}],lgl:1,
  s:[{x:fs.map(x=>x/1e9),y:fs.map(x=>TAU*x/v),c:'ref',l:T('ışık çizgisi k','light line k')},...show.map((q,i)=>({x:fs.map(x=>x/1e9),y:fs.map(x=>x>q.fc?Math.sqrt((TAU*x/v)**2-(TAU*q.fc/v)**2):NaN),c:cls[i],l:q.nm}))]});
 // seçilen kip
 const te=md==='te';let ok=true,msg='';
 if(ty==='rect'){if(te&&m===0&&n===0){ok=false;msg=T('TE₀₀ yoktur','TE₀₀ does not exist')}if(!te&&(m===0||n===0)){ok=false;msg=T('TM için m, n ≥ 1','TM needs m, n ≥ 1')}}
 else if(te&&n===0){ok=false;msg=T('TE₀ yoktur (paralel plakada TE için n ≥ 1)','TE₀ does not exist (n ≥ 1 for TE)')}
 const fc=ty==='rect'?v/2*Math.hypot(m/a,n/b):n*v/(2*a),kc=TAU*fc/v,beta=k>kc?Math.sqrt(k*k-kc*kc):0,alp=k<kc?Math.sqrt(kc*kc-k*k):0;
 const svg=$('#dkP2');
 if(ty==='rect'){const sc=Math.min(640/a,250/b),W=a*sc,H=b*sc,x0=(720-W)/2,y0=(300-H)/2;let s=`<rect class="box" x="${x0}" y="${y0}" width="${W}" height="${H}"/>`;
  if(ok){const nx=Math.max(8,Math.round(18*W/640)),ny=Math.max(4,Math.round(nx*H/W)),E=[];let mx=0;
   for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const x=(i+0.5)/nx*a,y=(j+0.5)/ny*b,cx=Math.cos(m*PI*x/a),sx=Math.sin(m*PI*x/a),cy=Math.cos(n*PI*y/b),sy=Math.sin(n*PI*y/b);
    const ex=te?(n/b)*cx*sy:(m/a)*cx*sy,ey=te?-(m/a)*sx*cy:(n/b)*sx*cy;E.push([x,y,ex,ey]);mx=Math.max(mx,Math.hypot(ex,ey))}
   const L=0.8*Math.min(W/nx,H/ny);for(const [x,y,ex,ey] of E){const r=Math.hypot(ex,ey)/mx;if(r<0.04)continue;const px=x0+x*sc,py=y0+H-y*sc,dx=ex/mx*L/2,dy=-ey/mx*L/2;
    s+=`<path class="qv" style="opacity:${(0.25+0.75*r).toFixed(2)}" d="M${(px-dx).toFixed(1)} ${(py-dy).toFixed(1)}L${(px+dx).toFixed(1)} ${(py+dy).toFixed(1)}" marker-end="url(#anAh)"/>`}}
  s+=`<text x="${x0}" y="${y0-6}">${ok?(te?'TE':'TM')+'<tspan dy="3" font-size="9">'+m+n+'</tspan><tspan dy="-3"> '+T('enine E alanı','transverse E field')+'</tspan>':msg}</text>`;svg.innerHTML=s}
 else{const ys=rng(0,1,200),pr=y=>te?Math.sin(n*PI*y):Math.cos(n*PI*y);plot(svg,{x0:0,x1:1,y0:-1.1,y1:1.1,xl:'y / d',yl:te?'E_x':'E_y',h:[{v:0,c:'ref'}],s:ok?[{x:ys,y:ys.map(pr),c:'s1',l:(te?'TE':n?'TM':'TEM')+(n||'')}]:[]})}
 // TE10 kaybı
 const Rs=Math.sqrt(PI*f*MU0/sg);let ac=NaN;
 if(ty==='rect'&&te&&m===1&&n===0&&k>kc)ac=Rs/(a**3*b*beta*k*eta)*(2*b*PI*PI+a**3*k*k);
 if(ty==='pp'&&!te&&n===0)ac=Rs/(eta*a);
 const gs=$$('#dkP2').length;
 draw('#dkSch',150,ty==='rect'?`<rect x="70" y="40" width="${160}" height="${Math.min(100,160*b/a)}" style="fill:var(--cob);fill-opacity:.12;stroke:currentColor;stroke-width:3"/>`+Z.t(140,34,'a')+Z.t(236,44+Math.min(100,160*b/a)/2,'b')+Z.t(80,140,'ε'+sb('r')+' = '+fx(er,2))
  :`<path d="M40 40H260M40 110H260" style="stroke-width:4"/><rect x="40" y="40" width="220" height="70" style="fill:var(--cob);fill-opacity:.12;stroke:none"/>`+Z.t(266,80,'d = a')+Z.t(50,136,'ε'+sb('r')+' = '+fx(er,2)));
 const zt=te?k*eta/beta:beta*eta/k;
 $('#dkOut').innerHTML=(ok?kv(T('Seçilen kipin kesimi','Cutoff of the selected mode'),eng(fc,'Hz'))+kv(T('Durum @ f','State @ f'),k>kc?T('yayılır','propagates'):T('söner','evanescent')+' (α = '+fx(alp*NP2DB,1)+' dB/m)'):kv(T('Uyarı','Warning'),msg,'bad'))
  +(ok&&k>kc?kv('β, λ<sub>g</sub>',fx(beta,2)+' rad/m, '+eng(TAU/beta,'m'))+kv('v<sub>p</sub>/c, v<sub>g</sub>/c',fx(k/beta/Math.sqrt(er),4)+', '+fx(beta/k/Math.sqrt(er),4))+kv(te?'Z<sub>TE</sub> = kη/β':'Z<sub>TM</sub> = βη/k',fc>0?fx(zt,1)+' Ω':fx(eta,1)+' Ω'):'')
  +kv(T('Tek kipli bant','Single-mode band'),(sb1[0]?eng(sb1[0],'Hz'):'0')+' – '+eng(sb1[1],'Hz')+(ty==='pp'?' (TEM)':''))+kv2(T('İlk kesim','First cutoff'),ty==='rect'?'c/(2a√ε<sub>r</sub>) = '+eng(v/(2*a),'Hz'):'c/(2d√ε<sub>r</sub>) = '+eng(v/(2*a),'Hz'),eng(f1,'Hz'))
  +kv(T('İletken kaybı α<sub>c</sub>','Conductor loss α<sub>c</sub>'),isFinite(ac)?fx(ac*NP2DB,4)+' dB/m':T('yalnız TE₁₀ / TEM','TE₁₀ / TEM only'))
  +`<div class="kv wide"><span>${T('İlk kipler','First modes')}</span><b>${modes.slice(0,8).map(q=>q.nm+' '+eng(q.fc,'Hz')+(f>q.fc?' ✓':'')).join(' · ')}</b></div>`}
seg('#gTyp',dk);seg('#gMod',dk);['#gA','#gB','#gEr','#gF','#gM','#gN','#gSg'].forEach(i=>$(i).addEventListener('input',dk));

// ================================================================ 10. ağ parametreleri
function ag(){const tp=segv('#nTop'),Z0=P('#nZ0',50),f0=P('#nF0',2)*1e9,R=P('#nR',10),L=P('#nL',4)*1e-9,C=P('#nC',1.6)*1e-12,Zl=P('#nZ',75),th=P('#nT',90)*PI/180,A=P('#nA',6);$('#ag').dataset.top=tp;
 const ser=z=>[[[1,0],[0,0]],[[0,0],[1,0]]].map((r,i)=>r.map((c,j)=>i===0&&j===1?z:c));
 const sh=y=>[[[1,0],[0,0]],[y,[1,0]]];
 const ABCD=fr=>{const w=TAU*fr;const zr=[R,(L>0?w*L:0)-(C>0?1/(w*C):0)];
  if(tp==='ser')return ser(zr);if(tp==='sh')return sh(cinv(zr));if(tp==='tl')return abcdL(Zl,th*fr/f0);
  if(tp==='pad'){const K=10**(A/20),R1=Z0*(K+1)/(K-1),R2=Z0*(K*K-1)/(2*K);return mmul(mmul(sh([1/R1,0]),ser([R2,0])),sh([1/R1,0]))}
  const wc=TAU*f0,C1=1/(Z0*wc),L2=2*Z0/wc;return mmul(mmul(sh([0,w*C1]),ser([0,w*L2])),sh([0,w*C1]))};
 const S=M=>{const [a,b,c,d]=[M[0][0],M[0][1],M[1][0],M[1][1]],den=cadd(cadd(a,cs(b,1/Z0)),cadd(cs(c,Z0),d));
  return[[cdiv(csub(cadd(a,cs(b,1/Z0)),cadd(cs(c,Z0),d)),den),cdiv(cs(csub(cmul(a,d),cmul(b,c)),2),den)],[cdiv([2,0],den),cdiv(cadd(csub(cs(b,1/Z0),a),csub(d,cs(c,Z0))),den)]]};
 const fs=rng(f0*0.02,f0*3,500),ss=fs.map(fr=>S(ABCD(fr)));
 const s21=ss.map(q=>Math.max(-60,db(cabs(q[1][0])))),s11=ss.map(q=>Math.max(-60,db(cabs(q[0][0]))));
 plot($('#agP1'),{x0:fs[0]/1e9,x1:fs[499]/1e9,y0:-60,y1:3,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'dB',v:[{v:f0/1e9,c:'vm',l:'f₀'}],lgl:1,s:[{x:fs.map(x=>x/1e9),y:s21,c:'s1',l:'|S21|'},{x:fs.map(x=>x/1e9),y:s11,c:'s2',l:'|S11|'}]});
 const ph=unwrap(ss.map(q=>carg(q[1][0]))),gd=ph.map((p,i)=>i===0||i===ph.length-1?NaN:-(ph[i+1]-ph[i-1])/(TAU*(fs[i+1]-fs[i-1])));
 const gmax=Math.max(...gd.filter(isFinite).map(Math.abs),1e-12);
 plot($('#agP2'),{x0:fs[0]/1e9,x1:fs[499]/1e9,y0:Math.min(0,...gd.filter(isFinite))*1e9*1.1,y1:gmax*1e9*1.15,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:T('Grup gecikmesi (ns)','Group delay (ns)'),v:[{v:f0/1e9,c:'vm',l:'f₀'}],s:[{x:fs.map(x=>x/1e9),y:gd.map(x=>x*1e9),c:'s1',l:'τ_g = −dφ₂₁/dω'}]});
 let sc='';const p1=Z.w([20,50],[60,50])+Z.t(14,42,'1')+Z.w([20,110],[280,110]),p2=Z.w([240,50],[280,50])+Z.t(282,42,'2');
 if(tp==='ser')sc=Z.w([60,50],[80,50])+Z.rh(80,50,50,'R')+ZR.lh(130,50,50,'L')+Z.ch(180,50,40,'C')+Z.w([220,50],[240,50]);
 else if(tp==='sh')sc=Z.w([60,50],[240,50])+Z.dot(150,50)+Z.rv(150,50,30,'')+ZR.lv(150,80,0,'')+Z.w([150,80],[150,82])+Z.cv(150,82,28,'')+Z.t(166,70,'R-L-C');
 else if(tp==='tl')sc=ZR.tl(60,50,180,'Z = '+fx(Zl,0)+' Ω, θ = '+fx(th*180/PI,0)+'°');
 else if(tp==='pad'){const K=10**(A/20);sc=Z.w([60,50],[90,50])+Z.dot(90,50)+Z.rv(90,50,60,'R'+sb('1'))+Z.rh(90,50,120,'R'+sb('2')+' = '+fx(Z0*(K*K-1)/(2*K),1))+Z.dot(210,50)+Z.rv(210,50,60,'')+Z.w([210,50],[240,50])+Z.t(98,140,'R'+sb('1')+' = '+fx(Z0*(K+1)/(K-1),1)+' Ω')}
 else sc=Z.w([60,50],[90,50])+Z.dot(90,50)+Z.cv(90,50,60,'C'+sb('1'))+ZR.lh(90,50,120,'L'+sb('2'))+Z.dot(210,50)+Z.cv(210,50,60,'C'+sb('3'))+Z.w([210,50],[240,50]);
 draw('#agSch',150,p1+p2+sc);
 const M=ABCD(f0),Sm=S(M),[a,b,c,d]=[M[0][0],M[0][1],M[1][0],M[1][1]],det=csub(cmul(a,d),cmul(b,c));
 const Zm=cabs(c)<1e-15?null:[[cdiv(a,c),cdiv(det,c)],[cinv(c),cdiv(d,c)]],Ym=cabs(b)<1e-15?null:[[cdiv(d,b),cdiv(cs(det,-1),b)],[cs(cinv(b),-1),cdiv(a,b)]];
 const mt=(Mx,f)=>Mx?`[${f(Mx[0][0])} , ${f(Mx[0][1])} ; ${f(Mx[1][0])} , ${f(Mx[1][1])}]`:T('tanımsız (tekil)','undefined (singular)');
 const pb=cabs(Sm[0][0])**2+cabs(Sm[1][0])**2,i0=fs.findIndex(x=>x>=f0);
 $('#agOut').innerHTML=`<div class="kv wide"><span>S @ f₀</span><b>${mt(Sm,z=>cpol(z,3))}</b></div><div class="kv wide"><span>ABCD @ f₀</span><b>${mt(M,z=>cf(z,3))}</b></div>`
  +`<div class="kv wide"><span>Z (Ω) @ f₀</span><b>${mt(Zm,z=>cf(z,2))}</b></div><div class="kv wide"><span>Y (S) @ f₀</span><b>${mt(Ym,z=>cf(z,4))}</b></div>`
  +kv('AD − BC',cf(det,4))+kv('|S₁₁|² + |S₂₁|²',fx(pb,4)+(pb<0.9999?' ('+T('kayıplı','lossy')+')':' ('+T('kayıpsız','lossless')+')'))
  +kv(T('Araya girme kaybı','Insertion loss'),fx(-db(cabs(Sm[1][0])),2)+' dB')+kv(T('Geri dönüş kaybı','Return loss'),cabs(Sm[0][0])<1e-9?'∞':fx(-db(cabs(Sm[0][0])),2)+' dB')+kv('τ<sub>g</sub> @ f₀',eng(gd[i0],'s'))}
seg('#nTop',ag);['#nZ0','#nF0','#nR','#nL','#nC','#nZ','#nT','#nA'].forEach(i=>$(i).addEventListener('input',ag));

// ================================================================ 11. rezonatörler
function rez(){const tp=segv('#rTyp');$('#rez').dataset.top=tp;let o='',sch='';
 if(tp==='ser'||tp==='par'){const R=tp==='ser'?P('#rR',2):P('#rRp',2000),L=P('#rL',5)*1e-9,C=P('#rC',1)*1e-12,w0=1/Math.sqrt(L*C),f0=w0/TAU,Q=tp==='ser'?w0*L/R:R/(w0*L);
  const fs=logsp(f0/3,f0*3,2000),zz=fs.map(fr=>{const w=TAU*fr;return tp==='ser'?[R,w*L-1/(w*C)]:cinv([1/R,w*C-1/(w*L)])});
  const mg=zz.map(cabs),bw=band(fs,mg,tp==='ser'?v=>v<=R*Math.SQRT2:v=>v>=R/Math.SQRT2,fs.findIndex(x=>x>=f0));
  plot($('#rezP'),{xlog:1,x0:fs[0]/1e9,x1:fs[599]/1e9,y0:0,y1:Math.min(Math.max(...mg),tp==='ser'?20*R+Math.sqrt(L/C):1.1*R)*1.05,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|Z| (Ω)',xf:v=>eng(v*1e9,'',2).replace(' ',''),v:[{v:f0/1e9,c:'vm',l:'f₀'}],
   s:[{x:fs.map(x=>x/1e9),y:mg,c:'s1',l:'|Z_in|'}]});
  o=kv('f₀ = 1/(2π√LC)',eng(f0,'Hz'))+kv(tp==='ser'?'Q₀ = ω₀L/R':'Q₀ = R/(ω₀L)',fx(Q,2))+kv2(T('3 dB bant genişliği','3 dB bandwidth'),'f₀/Q₀ = '+eng(f0/Q,'Hz'),eng(bw,'Hz'))+kv('√(L/C)',fx(Math.sqrt(L/C),2)+' Ω');
  sch=tp==='ser'?Z.vsrc(30,80,'')+Z.w([30,70],[30,40],[50,40])+Z.rh(50,40,50,'R')+ZR.lh(100,40,60,'L')+Z.ch(160,40,50,'C')+Z.w([210,40],[250,40],[250,120],[30,120],[30,90])
   :Z.isrc(40,40,80,'')+Z.w([40,40],[260,40])+Z.w([40,120],[260,120])+Z.dot(110,40)+Z.rv(110,40,80,'R')+Z.dot(180,40)+ZR.lv(180,40,80,'L')+Z.cv(250,40,80,'C')}
 else if(tp==='tl'){const Z0=P('#rZ',50),f0=P('#rF',5)*1e9,ee=P('#rEe',2.7),al=P('#rAl',3)/NP2DB,vp=C0/Math.sqrt(ee),l=vp/(2*f0),b0=TAU*f0/vp,Q=b0/(2*al);
  const fs=rng(f0*0.5,f0*1.5,2000),zz=fs.map(fr=>{const g=[al,TAU*fr/vp],e=cexp(cs(g,-2*l));return cmul([Z0,0],cdiv(csub([1,0],e),cadd([1,0],e)))}),mg=zz.map(cabs);
  const Rs=Z0*al*l,bw=band(fs,mg,v=>v<=Rs*Math.SQRT2,fs.findIndex(x=>x>=f0));
  plot($('#rezP'),{x0:f0*0.5/1e9,x1:f0*1.5/1e9,y0:0,y1:Math.min(Math.max(...mg),6*Z0),xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'|Z_in| (Ω)',v:[{v:f0/1e9,c:'vm',l:'f₀'}],s:[{x:fs.map(x=>x/1e9),y:mg,c:'s1',l:'|Z_in| = |Z₀ tanh γℓ|'}]});
  o=kv('ℓ = λ/2',eng(l,'m'))+kv('Q₀ = β/2α',fx(Q,1))+kv2(T('Eşdeğer seri R = Z₀αℓ','Equivalent series R = Z₀αℓ'),fx(Rs,3)+' Ω',fx(Math.min(...mg),3)+' Ω')+kv2(T('3 dB bant genişliği','3 dB bandwidth'),'f₀/Q₀ = '+eng(f0/Q,'Hz'),eng(bw,'Hz'));
  sch=Z.t(20,34,'Z'+sb('in'))+Z.w([20,50],[50,50])+ZR.tl(50,50,180,'Z'+sb('0')+', ℓ = λ/2')+Z.w([230,50],[260,50],[260,110],[20,110])+Z.t(234,88,T('kısa','short'))}
 else{const a=P('#rA',22.86)*1e-3,b=P('#rB',10.16)*1e-3,d=P('#rD',25)*1e-3,er=P('#rEr',1),td=P('#rTd',0),sg=P('#rSg',5.8e7),v=C0/Math.sqrt(er),eta=ETA0/Math.sqrt(er);
  const ms=[];for(let m=0;m<=3;m++)for(let n=0;n<=3;n++)for(let l=0;l<=3;l++){const ff=v/2*Math.sqrt((m/a)**2+(n/b)**2+(l/d)**2);if(l>0&&(m>0||n>0))ms.push({nm:'TE'+m+n+l,f:ff});if(m>0&&n>0)ms.push({nm:'TM'+m+n+l,f:ff})}
  ms.sort((p,q)=>p.f-q.f);const f101=v/2*Math.sqrt((1/a)**2+(1/d)**2),k=TAU*f101/v,Rs=Math.sqrt(PI*f101*MU0/sg),l=1;
  const Qc=(k*a*d)**3*b*eta/(2*PI*PI*Rs)/(2*l*l*a**3*b+2*b*d**3+l*l*a**3*d+a*d**3),Qd=td>0?1/td:Infinity,Q=1/(1/Qc+1/Qd);
  const sh=ms.slice(0,8),fx1=sh[sh.length-1].f*1.1;
  plot($('#rezP'),{x0:0,x1:fx1/1e9,y0:0,y1:1,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'',v:sh.map(q=>({v:q.f/1e9,c:'vz',l:q.nm})),s:[]});
  o=kv2('f<sub>101</sub>','(c/2√ε<sub>r</sub>)√(1/a² + 1/d²) = '+eng(f101,'Hz'),eng(ms[0].f,'Hz')+' ('+ms[0].nm+')')+kv('Q<sub>c</sub> (TE<sub>101</sub>)',fx(Qc,0))+kv('Q<sub>d</sub> = 1/tanδ',isFinite(Qd)?fx(Qd,0):'∞')+kv('Q₀',fx(Q,0))+kv(T('3 dB bant genişliği','3 dB bandwidth'),eng(f101/Q,'Hz'))
   +`<div class="kv wide"><span>${T('İlk kipler','First modes')}</span><b>${sh.map(q=>q.nm+' '+eng(q.f,'Hz')).join(' · ')}</b></div>`;
  sch=`<path d="M60 50L110 25H260L210 50ZM60 50V120H210V50M210 120L260 95V25" style="fill:var(--cob);fill-opacity:.12"/>`+Z.t(126,138,'a')+Z.t(240,124,'d')+Z.t(36,90,'b')}
 draw('#rezSch',150,sch);$('#rezOut').innerHTML=o}
seg('#rTyp',rez);['#rR','#rRp','#rL','#rC','#rZ','#rF','#rEe','#rAl','#rA','#rB','#rD','#rEr','#rTd','#rSg'].forEach(i=>$(i).addEventListener('input',rez));

// ================================================================ 12. bölücü ve kuplörler
function bol(){const tp=segv('#bTyp'),Z0=P('#bZ0',50),f0=P('#bF0',2)*1e9,K2=10**(P('#bK',0)/10);$('#bol').dataset.top=tp;
 // düğümler: kapılar 1..np, iç düğümler sonra; her eleman {t:'line',a,b,Z,q (λ/4 katı)} ya da {t:'R',a,b,v}
 let np=3,ni=0,els=[],lab=[];
 if(tp==='wil'){els=[{t:'line',a:0,b:1,Z:Z0*Math.SQRT2,q:1},{t:'line',a:0,b:2,Z:Z0*Math.SQRT2,q:1},{t:'R',a:1,b:2,v:2*Z0}]}
 else if(tp==='tj'){const Z2=Z0*(1+K2),Z3=Z0*(1+K2)/K2;els=[{t:'line',a:0,b:1,Z:Math.sqrt(Z2*Z0),q:1},{t:'line',a:0,b:2,Z:Math.sqrt(Z3*Z0),q:1}]}
 else if(tp==='rd'){ni=1;els=[0,1,2].map(p=>({t:'R',a:3,b:p,v:Z0/3}))}
 else if(tp==='br'){np=4;const z=Z0/Math.SQRT2;els=[{t:'line',a:0,b:1,Z:z,q:1},{t:'line',a:3,b:2,Z:z,q:1},{t:'line',a:0,b:3,Z:Z0,q:1},{t:'line',a:1,b:2,Z:Z0,q:1}]}
 else{np=4;const z=Z0*Math.SQRT2;els=[{t:'line',a:1,b:0,Z:z,q:1},{t:'line',a:0,b:2,Z:z,q:1},{t:'line',a:2,b:3,Z:z,q:1},{t:'line',a:3,b:1,Z:z,q:3}]}
 const nn=np+ni;
 const Sf=fr=>{const th=PI/2*fr,Y=[...Array(nn)].map(()=>[...Array(nn)].map(()=>[0,0])),ad=(i,j,y)=>{Y[i][j]=cadd(Y[i][j],y)};
  for(const e of els){if(e.t==='R'){const y=[1/e.v,0];ad(e.a,e.a,y);ad(e.b,e.b,y);ad(e.a,e.b,cs(y,-1));ad(e.b,e.a,cs(y,-1))}
   else{const t=th*e.q,y0=1/e.Z,s=Math.sin(t),c=Math.cos(t),y11=[0,-y0*c/s],y12=[0,y0/s];ad(e.a,e.a,y11);ad(e.b,e.b,y11);ad(e.a,e.b,y12);ad(e.b,e.a,y12)}}
  let Yp=Y.slice(0,np).map(r=>r.slice(0,np));
  if(ni){const Yi=minv(Y.slice(np).map(r=>r.slice(np)));const Ypi=Y.slice(0,np).map(r=>r.slice(np)),Yip=Y.slice(np).map(r=>r.slice(0,np));const Kr=mmul(mmul(Ypi,Yi),Yip);Yp=Yp.map((r,i)=>r.map((v,j)=>csub(v,Kr[i][j])))}
  const zy=Yp.map(r=>r.map(v=>cs(v,Z0))),I=meye(np),Am=I.map((r,i)=>r.map((v,j)=>csub(v,zy[i][j]))),Bm=I.map((r,i)=>r.map((v,j)=>cadd(v,zy[i][j])));return mmul(Am,minv(Bm))};
 const fs=rng(0.02,1.98,500).map(x=>x+1e-7),SS=fs.map(Sf),pr=np===4?[[0,0,'S11'],[1,0,'S21'],[2,0,'S31'],[3,0,'S41']]:[[0,0,'S11'],[1,0,'S21'],[2,0,'S31'],[2,1,'S32'],[1,1,'S22']];
 const cl=['s2','s1','s1d','s3','s2d'];
 plot($('#bolP1'),{x0:fs[0]*f0/1e9,x1:fs[499]*f0/1e9,y0:-40,y1:2,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:'dB',v:[{v:f0/1e9,c:'vm',l:'f₀'}],lgl:1,s:pr.map(([i,j,l],k)=>({x:fs.map(x=>x*f0/1e9),y:SS.map(S=>Math.max(-40,db(cabs(S[i][j])))),c:cl[k],l}))});
 const oa=np===4?(tp==='br'?[1,2]:[1,2]):[1,2];
 const pd=SS.map(S=>{let d=deg(carg(S[oa[1]][0])-carg(S[oa[0]][0]));d=((d+180)%360+360)%360-180;return d}),im=SS.map(S=>db(cabs(S[oa[1]][0])/cabs(S[oa[0]][0])));
 plot($('#bolP2'),{x0:fs[0]*f0/1e9,x1:fs[499]*f0/1e9,y0:-180,y1:180,xl:T('Frekans (GHz)','Frequency (GHz)'),yl:T('Faz farkı (°)','Phase difference (°)'),y2:{y0:-3,y1:3,l:T('Genlik farkı (dB)','Amplitude imbalance (dB)')},v:[{v:f0/1e9,c:'vm',l:'f₀'}],h:[{v:0,c:'ref'}],
  s:[{x:fs.map(x=>x*f0/1e9),y:pd,c:'s1',l:'∠S'+(oa[1]+1)+'1 − ∠S'+(oa[0]+1)+'1'},{x:fs.map(x=>x*f0/1e9),y:im.map(v=>Math.max(-3.2,Math.min(3.2,v))),c:'s2',ax:2,l:'|S'+(oa[1]+1)+'1| / |S'+(oa[0]+1)+'1|'}]});
 let s='';const P1=(x,y,n)=>`<circle class="dot" cx="${x}" cy="${y}" r="3.5"/>`+Z.t(x-14,y+4,n);
 if(tp==='wil')s=P1(30,85,'1')+Z.w([30,85],[70,85],[70,45],[90,45])+Z.w([70,85],[70,125],[90,125])+ZR.tl(90,45,110,'√2Z'+sb('0')+', λ/4')+ZR.tl(90,125,110,'')+Z.w([200,45],[260,45])+Z.w([200,125],[260,125])+P1(268,45,'')+Z.t(274,49,'2')+P1(268,125,'')+Z.t(274,129,'3')+Z.dot(230,45)+Z.dot(230,125)+Z.rv(230,45,80,'2Z'+sb('0'));
 else if(tp==='tj')s=P1(30,85,'1')+Z.w([30,85],[70,85],[70,45],[90,45])+Z.w([70,85],[70,125],[90,125])+ZR.tl(90,45,110,'√(Z'+sb('2')+'Z'+sb('0')+')')+ZR.tl(90,125,110,'')+Z.t(110,150,'√(Z'+sb('3')+'Z'+sb('0')+'), λ/4')+Z.w([200,45],[260,45])+Z.w([200,125],[260,125])+P1(268,45,'')+Z.t(274,49,'2')+P1(268,125,'')+Z.t(274,129,'3');
 else if(tp==='rd')s=P1(30,85,'1')+Z.rh(30,85,70,'Z'+sb('0')+'/3')+Z.dot(100,85)+Z.w([100,85],[150,85],[150,45],[160,45])+Z.w([150,85],[150,125],[160,125])+Z.rh(160,45,70,'Z'+sb('0')+'/3')+Z.rh(160,125,70,'')+P1(250,45,'')+Z.t(256,49,'2')+P1(250,125,'')+Z.t(256,129,'3')+Z.w([230,45],[250,45])+Z.w([230,125],[250,125]);
 else if(tp==='br')s=P1(40,40,'1')+P1(260,40,'')+Z.t(266,44,'2')+P1(260,130,'')+Z.t(266,134,'3')+P1(40,130,'4')+ZR.tl(80,40,140,'Z'+sb('0')+'/√2')+Z.w([40,40],[80,40])+Z.w([220,40],[260,40])+ZR.tl(80,130,140,'')+Z.w([40,130],[80,130])+Z.w([220,130],[260,130])+Z.w([60,40],[60,130])+Z.w([240,40],[240,130])+Z.t(66,90,'Z'+sb('0'))+Z.t(206,90,'Z'+sb('0'));
 else s=`<circle cx="150" cy="85" r="55" style="stroke-width:3;opacity:.7"/>`+[[1,-90,'1'],[0,0,'2'],[2,180,'3'],[3,90,'4']].map(([_,a,l])=>{const x=150+55*Math.cos((a-90)*PI/180+PI/2*0),y=85+55*Math.sin((a-90)*PI/180)}).join('')
  +(()=>{const pts={1:270,2:180,3:0,4:90},o=[];for(const k of [1,2,3,4]){const a=pts[k]*PI/180,x=150+55*Math.cos(a),y=85-55*Math.sin(a),x2=150+80*Math.cos(a),y2=85-80*Math.sin(a);o.push(Z.w([x,y],[x2,y2])+P1(x2,y2,'')+Z.t(x2+(Math.cos(a)>=0?8:-14),y2+(Math.sin(a)>0.5?-6:Math.sin(a)<-0.5?16:4),String(k)))}return o.join('')})()
  +Z.t(84,30,'λ/4')+Z.t(196,30,'3λ/4')+Z.t(84,150,'λ/4')+Z.t(196,150,'λ/4')+Z.t(122,90,'√2Z'+sb('0'));
 draw('#bolSch',170,s);
 const S0=Sf(1+1e-7),r=(i,j)=>fx(db(cabs(S0[i][j])),2)+' dB';
 $('#bolOut').innerHTML=pr.map(([i,j,l])=>kv('|'+l+'| @ f₀',(v=>v<-60?'< −60 dB':fx(v,2)+' dB')(db(cabs(S0[i][j]))))).join('')
  +kv(T('Çıkış faz farkı @ f₀','Output phase difference @ f₀'),fx(pd[fs.findIndex(x=>x>=1)],1)+'°')
  +kv(T('Güç dengesi Σ|S<sub>i1</sub>|²','Power balance Σ|S<sub>i1</sub>|²'),fx(S0.reduce((a,r)=>a+cabs(r[0])**2,0),4))
  +(np===3?kv(T('Çıkışlar arası yalıtım |S₃₂|','Output isolation |S₃₂|'),(v=>v<-60?'< −60 dB':fx(v,1)+' dB')(db(cabs(S0[2][1])))):kv(T('Yalıtılmış kapı','Isolated port'),tp==='br'?'4':'4 ('+T('1 giriş','input 1')+')'))
  +(tp==='tj'?kv(T('Kol empedansları Z<sub>2</sub>, Z<sub>3</sub>','Branch impedances Z<sub>2</sub>, Z<sub>3</sub>'),fx(Z0*(1+K2),1)+', '+fx(Z0*(1+K2)/K2,1)+' Ω'):'')}
seg('#bTyp',bol);['#bZ0','#bF0','#bK'].forEach(i=>$(i).addEventListener('input',bol));

// ================================================================ 13. Luneburg
function lun(){const tp=segv('#lTyp'),nr=Math.max(3,Math.min(41,Math.round(P('#lRy',13)))),an=P('#lAn',0)*PI/180,nh=Math.max(1.01,P('#lNh',1.5));
 const cx=300,cy=180,RR=130,X=p=>(cx+RR*p[0]).toFixed(1),Y=p=>(cy-RR*p[1]).toFixed(1),d=[Math.cos(an),Math.sin(an)],pp=[-d[1],d[0]];
 let s=tp==='lun'?[1,0.8,0.6,0.4,0.2].map(r=>`<circle cx="${cx}" cy="${cy}" r="${RR*r}" style="fill:var(--cob);fill-opacity:${(0.06+0.1*(1-r)).toFixed(2)};stroke:none"/>`).join(''):`<circle cx="${cx}" cy="${cy}" r="${RR}" style="fill:var(--cob);fill-opacity:.18;stroke:none"/>`;
 s+=`<circle cx="${cx}" cy="${cy}" r="${RR}" style="fill:none;stroke:currentColor;stroke-opacity:.5"/>`;
 const cross=[],exits=[];
 for(let k=0;k<nr;k++){const p=-0.95+1.9*k/(nr-1),st=[-2.4*d[0]+p*pp[0],-2.4*d[1]+p*pp[1]];
  // giriş noktası: |st + s d| = 1
  const bq=st[0]*d[0]+st[1]*d[1],cq=st[0]**2+st[1]**2-1,disc=bq*bq-cq;if(disc<0)continue;const s0=-bq-Math.sqrt(disc),x0=[st[0]+s0*d[0],st[1]+s0*d[1]];
  let pth=`M${X(st)} ${Y(st)}L${X(x0)} ${Y(x0)}`,x1,o;
  if(tp==='lun'){for(let i=1;i<=40;i++){const t=PI/2*i/40,q=[x0[0]*Math.cos(t)+d[0]*Math.sin(t),x0[1]*Math.cos(t)+d[1]*Math.sin(t)];pth+=`L${X(q)} ${Y(q)}`}x1=[...d];o=[-x0[0],-x0[1]]}
  else{const ci=-(x0[0]*d[0]+x0[1]*d[1]),s2=(1-ci*ci)/(nh*nh),ct=Math.sqrt(1-s2),t=[d[0]/nh+(ci/nh-ct)*x0[0],d[1]/nh+(ci/nh-ct)*x0[1]];
   const sl=-2*(x0[0]*t[0]+x0[1]*t[1]);x1=[x0[0]+sl*t[0],x0[1]+sl*t[1]];pth+=`L${X(x1)} ${Y(x1)}`;const c2=x1[0]*t[0]+x1[1]*t[1],so=nh*nh*(1-c2*c2);
   if(so>1){continue}o=[nh*t[0]+(Math.sqrt(1-so)-nh*c2)*x1[0],nh*t[1]+(Math.sqrt(1-so)-nh*c2)*x1[1]]}
  const on=Math.hypot(o[0],o[1]);o=[o[0]/on,o[1]/on];const e2=[x1[0]+2.2*o[0],x1[1]+2.2*o[1]];pth+=`L${X(e2)} ${Y(e2)}`;s+=`<path class="ray" d="${pth}"/>`;exits.push(x1);
  // eksenle kesişim (eksen: merkezden d yönü)
  const den=o[0]*pp[0]+o[1]*pp[1],hh=x1[0]*pp[0]+x1[1]*pp[1];if(Math.abs(den)>1e-9&&Math.abs(p)>1e-6){const tt=-hh/den;cross.push({p:Math.abs(p),z:(x1[0]+tt*o[0])*d[0]+(x1[1]+tt*o[1])*d[1]})}}
 const fpt=tp==='lun'?d:[d[0]*nh/(2*(nh-1)),d[1]*nh/(2*(nh-1))];s+=`<circle class="ph" cx="${X(fpt)}" cy="${Y(fpt)}" r="5"/><text x="${+X(fpt)+10}" y="${+Y(fpt)+26}">${tp==='lun'?T('odak','focus'):T('paraksiyel odak','paraxial focus')}</text>`;
 $('#lunP').innerHTML=s;
 const zs=cross.map(c=>c.z),near=cross.filter(c=>c.p<0.25).map(c=>c.z),far=cross.filter(c=>c.p>0.8).map(c=>c.z),mean=a=>a.reduce((x,y)=>x+y,0)/Math.max(1,a.length);
 const fpar=tp==='lun'?1:nh/(2*(nh-1));
 draw('#lunSch',150,Z.t(20,30,'n(r)')+`<path class="axis" d="M40 130H280M40 130V30"/>`+(()=>{let q='';for(let i=0;i<=60;i++){const r=i/60*1.3,n=tp==='lun'?(r<=1?Math.sqrt(2-r*r):1):(r<=1?nh:1);q+=(i?'L':'M')+(40+i*3.6).toFixed(1)+' '+(130-(n-1)*90/Math.max(0.5,(tp==='lun'?0.42:nh-1))*0.9).toFixed(1)}return `<path d="${q}" style="stroke:var(--cob);stroke-width:2"/>`})()+Z.t(148,146,'r = R')+`<path class="dash" d="M148 30V130"/>`);
 $('#lunOut').innerHTML=kv(T('Profil','Profile'),tp==='lun'?'n(r) = √(2 − r²/R²)':'n = '+fx(nh,2))
  +kv2(T('Odak uzaklığı (merkezden, R birimi)','Focal distance (from centre, units of R)'),fx(fpar,3)+(tp==='lun'?' ('+T('karşı yüzey','opposite surface')+')':' = nR/(2(n−1))'),fx(mean(near),3)+' ('+T('eksene yakın ışınlar','near-axis rays')+')')
  +kv(T('Kenar ışınlarının odağı','Edge-ray focus'),far.length?fx(mean(far),3)+' R':'—')+kv(T('Odak saçılımı (en büyük − en küçük)','Focal spread (max − min)'),zs.length?fx(Math.max(...zs)-Math.min(...zs),4)+' R':'—')
  +kv(T('Çıkış noktası saçılımı','Exit-point spread'),exits.length?fx(Math.max(...exits.map(e=>Math.hypot(e[0]-exits[0][0],e[1]-exits[0][1]))),4)+' R':'—')}
seg('#lTyp',lun);['#lRy','#lAn','#lNh'].forEach(i=>$(i).addEventListener('input',lun));

// ================================================================ 14. kablosuz bağlantı
function bag(){const f=P('#kF',2.4)*1e9,Pt=P('#kPt',20),Gt=P('#kGt',6),Gr=P('#kGr',6),d=P('#kD',1)*1e3,Lx=P('#kLx',3),NF=P('#kNF',6),B=P('#kB',20)*1e6,snr=P('#kS',10);
 const lam=C0/f,fspl=d=>20*Math.log10(4*PI*d/lam),Pr=d=>Pt+Gt+Gr-fspl(d)-Lx,Nf=-174+10*Math.log10(B)+NF,sens=Nf+snr,dmax=lam/(4*PI)*10**((Pt+Gt+Gr-Lx-sens)/20);
 const ds=logsp(1,1e5,300);
 plot($('#bagP1'),{xlog:1,x0:1e-3,x1:100,y0:Math.min(Pr(1e5),sens)-10,y1:Pr(1)+5,xl:'d',yl:'P_r (dBm)',xf:v=>eng(v*1e3,'m',2).replace(' ',''),v:[{v:d/1e3,c:'vm',l:'d'},{v:dmax/1e3,c:'vz',l:'d_max'}],h:[{v:sens,c:'ref2'},{v:Nf,c:'ref'}],lgl:0,
  s:[{x:ds.map(x=>x/1e3),y:ds.map(Pr),c:'s1',l:T('alınan güç','received power')}]});
 const Ae0=t=>10**(t/10)*lam*lam/(4*PI),At=Ae0(Gt),Ar=Ae0(Gr),fs=logsp(f/10,f*10,200);
 plot($('#bagP2'),{xlog:1,x0:f/10/1e9,x1:f*10/1e9,y0:Pr(d)-30,y1:Pr(d)+30,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'P_r (dBm)',xf:v=>eng(v*1e9,'',2).replace(' ',''),v:[{v:f/1e9,c:'vm',l:'f'}],lgl:1,
  s:[{x:fs.map(x=>x/1e9),y:fs.map(fr=>Pt+Gt+Gr-20*Math.log10(4*PI*d*fr/C0)-Lx),c:'s1',l:T('sabit kazanç','fixed gain')},
   {x:fs.map(x=>x/1e9),y:fs.map(fr=>{const l=C0/fr,g=a=>10*Math.log10(4*PI*a/(l*l));return Pt+g(At)+g(Ar)-20*Math.log10(4*PI*d/l)-Lx}),c:'s2',l:T('sabit açıklık','fixed aperture')}]});
 draw('#bagSch',130,ZR.ant(50,90)+Z.box(20,90,60,28,'TX')+ZR.ant(250,90)+Z.box(220,90,60,28,'RX')+`<path class="dash" d="M70 60Q150 20 230 60"/>`+Z.t(126,40,'d')+Z.t(36,30,'G'+sb('t'))+Z.t(236,30,'G'+sb('r')));
 $('#bagOut').innerHTML=kv('λ',eng(lam,'m'))+kv('EIRP',fx(Pt+Gt,1)+' dBm')+kv(T('Serbest uzay kaybı 20log(4πd/λ)','Free-space path loss 20log(4πd/λ)'),fx(fspl(d),1)+' dB')+kv('P<sub>r</sub>',fx(Pr(d),1)+' dBm')
  +kv(T('Gürültü tabanı −174 + 10log B + NF','Noise floor −174 + 10log B + NF'),fx(Nf,1)+' dBm')+kv('SNR',fx(Pr(d)-Nf,1)+' dB')+kv(T('Bağlantı payı','Link margin'),fx(Pr(d)-sens,1)+' dB',Pr(d)<sens?'bad':'good')
  +kv(T('En büyük menzil','Maximum range'),eng(dmax,'m'))+kv(T('Etkin açıklık A<sub>e</sub> = Gλ²/4π (RX)','Effective aperture A<sub>e</sub> = Gλ²/4π (RX)'),eng(Ar*1e4,'cm²').replace('cm²',' cm²').replace('  ',' '))}
['#kF','#kPt','#kGt','#kGr','#kD','#kLx','#kNF','#kB','#kS'].forEach(i=>$(i).addEventListener('input',bag));

const all=()=>{for(const fn of [dalga,pol,ara,koax,zin,cok,mik,smith,dk,ag,rez,bol,lun,bag]){try{fn()}catch(e){console.error(fn.name,e)}}};document.addEventListener('langchange',all);all();
"""

CSS = """
/* mikrodalga tezgahı */
.an-fig .s3{stroke:var(--ink2)}.an-fig .s2d{stroke:var(--hot);stroke-dasharray:6 5;stroke-width:1.8;opacity:.8}.an-fig .s4{stroke:var(--cob);stroke-opacity:.4}
.an-fig line.s2d,.an-fig line.s3,.an-fig line.s4{stroke-width:2.4}.an-fig line.ref{stroke-width:2}
.an-fig circle{fill:none}.an-fig .smg{stroke:currentColor;stroke-opacity:.16;stroke-width:1}.an-fig .smg1{stroke:currentColor;stroke-opacity:.45;stroke-width:1.3}
.an-fig .smd{stroke:var(--hot);stroke-dasharray:5 5;stroke-width:1.3;opacity:.6}.an-fig .smv{stroke:var(--cob);stroke-dasharray:3 4;stroke-opacity:.6}
.an-fig circle.pz{fill:var(--cob);stroke:none}.an-fig circle.ph{fill:var(--hot);stroke:none}
.an-fig .ray{stroke:var(--cob);stroke-width:1.3;opacity:.85}.an-fig .qv{stroke:var(--cob);stroke-width:1.6}.an-fig .box{fill:none;stroke:currentColor;stroke-width:2}
#rez .rz{display:none}#rez[data-top=ser] .r-lc,#rez[data-top=par] .r-lc,#rez[data-top=ser] .r-ser,#rez[data-top=par] .r-par,#rez[data-top=tl] .r-tl,#rez[data-top=cav] .r-cav{display:flex}
#ag .n-rlc,#ag .n-tl,#ag .n-pad{display:none}#ag[data-top=ser] .n-rlc,#ag[data-top=sh] .n-rlc,#ag[data-top=tl] .n-tl,#ag[data-top=pad] .n-pad{display:flex}
#cok[data-top=qw] .kn,#bol:not([data-top=tj]) .bk{opacity:.45}
"""
