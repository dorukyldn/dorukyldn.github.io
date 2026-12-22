"""PLL Tezgâhı: faz kilitlemeli döngü (PLL) ders notlarına bağlı etkileşimli modüller.

Yirmi iki modül, serinin 65 dersini kapsar: titreme, basit döngünün kilitlenmesi, tip ve derece,
frekans yakalama, faz algılayıcılar, bölücü ve sayaç, yük pompalı PLL tasarımı, örnekleme sınırı,
ölü bölge, referans çıkıntısı, gürültü bütçesi, N değişince telafi, halka osilatör, akım yönlendirmeli
hücre, tampon ve sahte diferansiyel halka, besleme düzenleyici, PFD, yük pompası devresi, TDC,
sayısal süzgeç, sayısal ve karma PLL gürültüsü, delta-sigma DAC. Her modülde ders notundaki el
formülü ile sayfanın kendi benzetimi yan yana verilir. Değerler öğretim amaçlı örnektir.
Ortak JS yardımcıları analog.py, rfic_tezgah.py ve mikrodalga_tezgah.py'den alınır.
"""

from etkilesimli import COMMON_JS, head
import mikrodalga_tezgah as MT
import rfic_tezgah as RT

N = "../../ders-notlari/pll/"


def _ln(codes):
    return " · ".join(f'<a href="{N}{c.lower()}.html">{c}</a>' for c in codes)


_f = MT._f


def _seg(i, opts, sel=0):
    return f'<div class="seg" id="{i}">' + "".join(
        f'<button data-v="{v}" aria-pressed="{"true" if k == sel else "false"}">{l}</button>' for k, (v, l) in enumerate(opts)) + "</div>"


MODS = [("tit", "Titreme", "Jitter"), ("kil", "Basit PLL", "Simple PLL"), ("tip", "Tip ve derece", "Type and order"),
        ("yak", "Yakalama", "Acquisition"), ("alg", "Faz algılayıcı", "Phase detector"), ("bol", "Bölücü ve sayaç", "Divider and counter"),
        ("tas", "Döngü tasarımı", "Loop design"), ("orn", "Örnekleme sınırı", "Sampling limit"), ("olu", "Ölü bölge", "Dead zone"),
        ("cik", "Referans çıkıntısı", "Reference spur"), ("gur", "Gürültü bütçesi", "Noise budget"), ("ara", "N aralığı", "N range"),
        ("hal", "Halka osilatör", "Ring oscillator"), ("hcr", "Gecikme hücresi", "Delay cell"), ("tam", "Tampon", "Buffer"),
        ("bes", "Besleme", "Supply"), ("pfd", "PFD", "PFD"), ("pom", "Yük pompası", "Charge pump"),
        ("sdt", "TDC", "TDC"), ("say", "Sayısal süzgeç", "Digital filter"), ("kar", "Sayısal ve karma", "Digital and hybrid"), ("dsm", "Delta-sigma DAC", "Delta-sigma DAC")]


def tezgah(t, b):
    def sec(sid, tr, en, ntr, nen, row, fields, figs, lect, extra_tr="", extra_en=""):
        n = [m[0] for m in MODS].index(sid) + 1
        f = "".join(f'<figure class="an-fig"><svg id="{fid}" viewBox="0 0 720 300" role="img" aria-label="{fid}"></svg></figure>' for fid in figs)
        r = f'<div class="row">{row}</div>' if row else ""
        ex = (" " + t(extra_tr, extra_en)) if extra_tr else ""
        return f"""
<section class="tool" id="{sid}">
<h2>{n} · {t(tr, en)}</h2>
<p class="note">{t(ntr, nen)}</p>
{r}<div class="an-grid"><figure class="an-sch"><svg id="{sid}Sch" viewBox="0 0 300 190" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">{fields}</div></div></div>
<div class="an-two">{f}</div>
<div class="out" id="{sid}Out"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {_ln(lect)}.{ex}</p>
</section>"""

    nav = "".join(f'<a href="#{i}">{n} · {t(a, e)}</a>' for n, (i, a, e) in enumerate(MODS, 1))
    body = head(t, b, t("Araçlar · Faz kilitlemeli döngüler", "Tools · Phase-locked loops"), "PLL <em>Tezgâhı</em>", "PLL <em>Bench</em>",
                "PLL serisinin 65 dersine bağlı etkileşimli eşlikçi. Her modülde ders notundaki el formülü ile sayfanın kendi benzetimi yan yana durur: döngü denklemleri zamanda çözülür, kenarlar tek tek izlenir, halka osilatör transistör eğrileriyle salınır, gürültü çevrim çevrim toplanır. Aradaki fark, formülün neyi dışarıda bıraktığını gösterir.",
                "An interactive companion to all 65 lectures of the PLL series. Each module shows the hand formula from the lecture notes next to the page's own simulation: loop equations are solved in time, edges are followed one by one, the ring oscillator runs on transistor curves and noise is accumulated cycle by cycle. The difference shows what the formula leaves out.")
    body += f"""
<nav class="jump" style="margin-top:26px">{nav}</nav>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>"""

    body += sec("tit", "Faz gürültüsünden titremeye", "From phase noise to jitter",
                "Faz gürültüsü eğrisinin altındaki alan, kenarların ne kadar oynadığını söyler. Sayfa eğriyi sayısal olarak toplar, aynı titremeyle bir sinüsü örnekler ve bir ADC'nin en çok kaç bit verebileceğini ölçer.",
                "The area under the phase noise curve tells how far the edges move. The page integrates the curve numerically, samples a sine with that jitter and measures how many bits an ADC can deliver at best.",
                _seg("tS", [("o", t("Tek kutuplu etek", "One-pole skirt")), ("k", t("Keskin bant", "Sharp band"))]),
                _f("tF", t("Saat f₀ (GHz)", "Clock f₀ (GHz)"), 2.56) + _f("tL", t("Bant içi 𝓛 (dBc/Hz)", "In-band 𝓛 (dBc/Hz)"), -110) + _f("tB", t("Bant (MHz)", "Bandwidth (MHz)"), 1)
                + _f("tA", t("ADC girişi (GHz)", "ADC input (GHz)"), 1),
                ["titP1", "titP2"], ["P1-01", "P1-02", "P5-32"])

    body += sec("kil", "Basit PLL: gerçek döngü ve doğrusal model", "Simple PLL: real loop and linear model",
                "Çarpıcılı algılayıcı K<sub>PD</sub>·sin φ verir; doğrusal model bunu K<sub>PD</sub>·φ sayar. Frekans hatası K'ye yaklaştıkça iki sonuç ayrılır, K aşılınca gerçek döngü çevrim atlar. Kayma frekansı ve ortalama çekme gerilimi kapalı formülle karşılaştırılır.",
                "A multiplying detector delivers K<sub>PD</sub>·sin φ; the linear model takes it as K<sub>PD</sub>·φ. The two results part as the frequency error approaches K, and beyond K the real loop slips cycles. The slip frequency and the average pull-in voltage are compared with the closed form.",
                "",
                _f("kP", "K<sub>PD</sub> (V/rad)", 0.5) + _f("kV", "K<sub>VCO</sub> (MHz/V)", 100) + _f("kD", t("Frekans hatası (MHz)", "Frequency error (MHz)"), 40)
                + _f("kF", t("Başlangıç fazı (°)", "Initial phase (°)"), 0) + _f("kC", t("RC kutbu (MHz), 0: yok", "RC pole (MHz), 0: none"), 150),
                ["kilP1", "kilP2"], ["P1-03", "P1-04", "P1-05", "P1-06", "P1-07", "P2-11", "P2-12"],
                "Kayma formülü süzgeçsiz döngü içindir; RC kutbu eklenince sapar.", "The slip formula is for a loop without a filter; it deviates once an RC pole is added.")

    body += sec("tip", "Tip ve derece: kalan faz hatası", "Type and order: residual phase error",
                "Tip, döngüdeki integral alıcı sayısıdır ve hangi girişin hatasız izleneceğini belirler. Derece, birim kazancın üstündeki süzmedir ve faz payından yer. Bütün döngüler aynı birim kazanç frekansına getirilir.",
                "Type is the number of integrators in the loop and decides which input is followed without error. Order is the filtering above unity gain and it eats phase margin. All loops are set to the same unity-gain frequency.",
                _seg("pT", [("1", "Tip I / Type I"), ("2", "Tip II / Type II"), ("3", "Tip III / Type III")], 1)
                + _seg("pG", [("0", t("Faz basamağı", "Phase step")), ("1", t("Frekans basamağı", "Frequency step")), ("2", t("Rampa", "Ramp"))]),
                _f("pU", "f<sub>u</sub> (MHz)", 1) + _f("pZ", t("Sıfır f<sub>z</sub> (MHz)", "Zero f<sub>z</sub> (MHz)"), 0.25) + _f("pP", t("Ek kutup (MHz), 0: yok", "Extra pole (MHz), 0: none"), 0)
                + _f("pA", t("Büyüklük (° · kHz · MHz/µs)", "Size (° · kHz · MHz/µs)"), 10),
                ["tipP1", "tipP2"], ["P1-08", "P1-09"])

    body += sec("yak", "Frekans yakalama: tutma, çekme, kilitleme", "Frequency acquisition: hold-in, pull-in, lock-in",
                "Tip II döngüde integral yol, kayan çevrimlerin ortalamasını biriktirir ve frekansı adım adım yaklaştırır. Süre hatanın karesiyle uzar. İntegral alıcının DC kazancı sonluysa çekme aralığı da sonludur ve döngü yolda takılabilir.",
                "In a type-II loop the integral path accumulates the average of the slipping cycles and walks the frequency closer. The time grows with the square of the error. If the integrator has finite DC gain the pull-in range is finite too, and the loop can get stuck on the way.",
                "",
                _f("yK", "K/2π (MHz)", 50) + _f("yZ", t("Sıfır f<sub>z</sub> (MHz)", "Zero f<sub>z</sub> (MHz)"), 5) + _f("yD", t("Frekans hatası (MHz)", "Frequency error (MHz)"), 150)
                + _f("yG", "LF(0)/LF(∞)", 1000),
                ["yakP1", "yakP2"], ["P2-10", "P2-13", "P2-14", "P2-15"])

    body += sec("alg", "Faz algılayıcılar: çarpıcı, XOR, S-R, PFD", "Phase detectors: multiplier, XOR, S-R, PFD",
                "Aynı iki saat dört algılayıcıya verilir ve çıkışın ortalaması dalga dalga hesaplanır. Birinci grafik faza, ikincisi frekans oranına göre ortalamadır: yalnız kenar sayan algılayıcılar hangi yöne gidileceğini bilir.",
                "The same two clocks drive four detectors and the average output is computed waveform by waveform. The first plot is the average against phase, the second against frequency ratio: only edge-counting detectors know which way to go.",
                _seg("aT", [("x", t("Çarpıcı", "Multiplier")), ("o", "XOR"), ("s", "S-R"), ("p", "PFD")], 3),
                _f("aA", t("Çıkış genliği A (V)", "Output amplitude A (V)"), 0.5) + _f("aD", t("V görev oranı (%)", "V duty cycle (%)"), 50) + _f("aR", t("Sıfırlama t<sub>d</sub>/T (PFD)", "Reset t<sub>d</sub>/T (PFD)"), 0.1)
                + _f("aM", t("Girişleri bölme M", "Input division M"), 1) + _f("aF", "f<sub>R</sub> (MHz)", 100),
                ["algP1", "algP2"], ["P3-17", "P3-18", "P3-19", "P3-20", "P3-21", "P3-22"])

    body += sec("bol", "Bölücü zinciri ve frekans sayacı", "Divider chain and frequency counter",
                "2/3 hücrelerinden kurulan bölücü, her hücrenin bir bitiyle istenen orana ayarlanır; sayfa hücreleri kenar kenar yürütür. Sayaç, belli sayıda referans çevriminde VCO kenarlarını sayar: süreyi iki katına çıkarmak hatayı yarıya indirir.",
                "A divider made of 2/3 cells is set to the wanted ratio by one bit per cell; the page steps the cells edge by edge. The counter counts VCO edges over a set number of reference cycles: doubling the time halves the error.",
                "",
                _f("bN", t("Bölme oranı N (4–255)", "Division ratio N (4–255)"), 11) + _f("bR", "f<sub>R</sub> (MHz)", 10) + _f("bV", t("VCO frekansı (MHz)", "VCO frequency (MHz)"), 943) + _f("bB", t("Pencere N₁ (bit)", "Window N₁ (bits)"), 4),
                ["bolP1", "bolP2"], ["P3-23", "P7-57"])

    body += sec("tas", "Yük pompalı PLL tasarımı", "Charge-pump PLL design",
                "Bant ve faz payından R, C₁, C₂ ve I<sub>CP</sub> çıkar. Sıfır ile kutup birim kazanç frekansının iki yanına eşit uzaklıkta konur, böylece faz payı tepede durur. Sayfa değerleri tam aktarım işleviyle denetler ve kanal atlamasının ne kadar sürdüğünü çözer. Kazanç çarpanı, üretimdeki sapmayı dener.",
                "R, C₁, C₂ and I<sub>CP</sub> follow from bandwidth and phase margin. The zero and the pole sit at equal distance on both sides of the unity-gain frequency, so the phase margin rests on its peak. The page checks the values with the exact transfer function and solves how long a channel hop takes. The gain factor tests process variation.",
                "",
                _f("sR", "f<sub>R</sub> (MHz)", 10) + _f("sN", "N", 64) + _f("sK", "K<sub>VCO</sub> (GHz/V)", 1) + _f("sO", "R (kΩ)", 2)
                + _f("sU", "f<sub>u</sub> (kHz)", 500) + _f("sP", t("Faz payı (°)", "Phase margin (°)"), 60) + _f("sG", t("Kazanç çarpanı", "Gain factor"), 1) + _f("sH", t("Atlama (MHz)", "Hop (MHz)"), 10),
                ["tasP1", "tasP2"], ["P2-16", "P4-24", "P4-25", "P4-27", "P4-28", "P4-29"])

    body += sec("orn", "Örnekleme sınırı: bant ne kadar açılabilir?", "Sampling limit: how wide can the loop go?",
                "PFD her referans çevriminde yalnız bir kez ölçer. Sürekli model bunu görmez; örneklenmiş model bant genişledikçe aşımın büyüdüğünü ve sonunda döngünün kararsızlaştığını gösterir.",
                "The PFD measures only once per reference cycle. The continuous model does not see this; the sampled model shows the overshoot growing with bandwidth until the loop becomes unstable.",
                "",
                _f("oR", "f<sub>R</sub>/f<sub>u</sub>", 8) + _f("oP", t("Tasarım faz payı (°)", "Design phase margin (°)"), 60),
                ["ornP1", "ornP2"], ["P4-24", "P4-30", "P4-31"])

    body += sec("olu", "Ölü bölge ve örtüşme", "Dead zone and overlap",
                "Yük pompası çok kısa darbelere yanıt veremezse döngü küçük hatayı görmez ve VCO'nun fazı iki duvar arasında serbestçe gezinir. Örtüşme ölü bölgeyi kapatır, ama pompanın gürültüsünü açık kaldığı süreyle orantılı olarak içeri alır.",
                "If the charge pump cannot answer very short pulses, the loop does not see small errors and the VCO phase wanders freely between two walls. Overlap closes the dead zone but lets in pump noise in proportion to the time it stays on.",
                "",
                _f("uZ", t("Ölü bölge ± (ps)", "Dead zone ± (ps)"), 20) + _f("uF", "f<sub>R</sub> (MHz)", 100) + _f("uU", "f<sub>u</sub> (MHz)", 2) + _f("uS", t("VCO yürüyüşü (ps/çevrim)", "VCO walk (ps/cycle)"), 1)
                + _f("uT", t("Örtüşme (ns)", "Overlap (ns)"), 0.5),
                ["oluP1", "oluP2"], ["P4-26", "P5-35"])

    body += sec("cik", "Referans çıkıntısı", "Reference spur",
                "Kilitteki her kusur, referans hızında yinelenen küçük bir akım darbesi bırakır. Sayfa sızıntının, akım farkının ve gecikme farkının darbelerini Fourier ile açar ve VCO'daki çıkıntıya çevirir. Eşit alanlı iki ters darbe birbirini neredeyse götürür; sızıntı götürmez.",
                "Every imperfection in lock leaves a small current pulse that repeats at the reference rate. The page expands the pulses of leakage, current mismatch and delay mismatch with Fourier and turns them into the VCO spur. Two opposite pulses of equal area nearly cancel; leakage does not.",
                "",
                _f("cF", "f<sub>R</sub> (MHz)", 25) + _f("cN", "N", 40) + _f("cK", "K<sub>VCO</sub> (MHz/V)", 300) + _f("cI", "I<sub>CP</sub> (µA)", 100) + _f("cR", "R (kΩ)", 8.4) + _f("c1", "C₁ (pF)", 76) + _f("c2", "C₂ (pF)", 4.7)
                + _f("cL", t("Sızıntı (nA)", "Leakage (nA)"), 10) + _f("cE", t("Akım farkı (%)", "Current mismatch (%)"), 5) + _f("cD", t("Gecikme farkı (ps)", "Delay mismatch (ps)"), 20) + _f("cO", t("Örtüşme (ps)", "Overlap (ps)"), 250),
                ["cikP1", "cikP2"], ["P4-27", "P4-30", "P7-54", "P7-55"])

    body += sec("gur", "Gürültü bütçesi ve en iyi bant", "Noise budget and optimum bandwidth",
                "Her kaynağın gürültüsü kendi yolundan çıkışa geçer: referans ve bölücü bant içinde, VCO bant dışında baskındır, direnç tam ortadadır. El hesabı tek kutuplu döngü varsayar; sayfa üçüncü derece döngüyü sayısal olarak toplar ve en az titreme veren bandı arar.",
                "Each source reaches the output by its own path: the reference and divider dominate in band, the VCO out of band and the resistor right in the middle. The hand estimate assumes a one-pole loop; the page integrates the third-order loop numerically and searches for the bandwidth with the least jitter.",
                "",
                _f("gF", "f<sub>R</sub> (MHz)", 40) + _f("gN", "N", 64) + _f("gK", "K<sub>VCO</sub> (GHz/V)", 1) + _f("gO", "R (kΩ)", 2) + _f("gU", "f<sub>u</sub> (MHz)", 1) + _f("gP", t("Faz payı (°)", "Phase margin (°)"), 60)
                + _f("gR", t("Referans (dBc/Hz)", "Reference (dBc/Hz)"), -148) + _f("gD", t("Bölücü (dBc/Hz)", "Divider (dBc/Hz)"), -155) + _f("gV", t("VCO, 1 MHz (dBc/Hz)", "VCO, 1 MHz (dBc/Hz)"), -112)
                + _f("gC", t("Kırpışma köşesi (kHz)", "Flicker corner (kHz)"), 200) + _f("gT", t("Örtüşme (ns)", "Overlap (ns)"), 0.5),
                ["gurP1", "gurP2"], ["P5-32", "P5-33", "P5-34", "P5-35", "P6-47"])

    body += sec("ara", "Bölme oranı değişince telafi", "Compensation when the ratio changes",
                "Döngü bir N için tasarlanır, sonra N değişir ve kazanç 1/N ile oynar. Üç telafi yolu aynı bandı geri getirir, ama titremeleri aynı değildir: direnç gürültüsü K<sub>VCO</sub> ile çarpıldığı için en temiz yol K<sub>VCO</sub>'yu küçültmektir.",
                "The loop is designed for one N, then N changes and the gain moves with 1/N. Three compensation paths bring back the same bandwidth, but not the same jitter: resistor noise is multiplied by K<sub>VCO</sub>, so reducing K<sub>VCO</sub> is the cleanest path.",
                _seg("rY", [("0", t("Telafi yok", "None")), ("i", "I<sub>CP</sub> ∝ N"), ("r", "R ∝ N, C ∝ 1/N"), ("k", "K<sub>VCO</sub> ∝ N")]),
                _f("rF", "f<sub>R</sub> (MHz)", 40) + _f("rT", t("Tasarım N", "Design N"), 32) + _f("rN", t("Çalışılan N", "Operating N"), 16) + _f("rU", "f<sub>u</sub> (MHz)", 1) + _f("rV", t("VCO, 1 MHz (dBc/Hz)", "VCO, 1 MHz (dBc/Hz)"), -118),
                ["araP1", "araP2"], ["P4-29", "P7-58"], "Tasarım: 60°, K<sub>VCO</sub> 1 GHz/V, R 2 kΩ; VCO gürültüsü f₀² ile ölçeklenir.", "Design: 60°, K<sub>VCO</sub> 1 GHz/V, R 2 kΩ; VCO noise scales with f₀².")

    body += sec("hal", "Evirici halka osilatör", "Inverter ring oscillator",
                "Halka, karesel transistör eğrileriyle zamanda çözülür. Frekansı transistörün akımı ile düğüm sığası belirler; tüketim evirici sayısından bağımsızdır. Beslemeye duyarlılık da ölçülür, çünkü halkanın en zayıf yanı budur. Çift sayıda evirici girerseniz halka kilitlenir.",
                "The ring is solved in time with square-law transistor curves. Transistor current and node capacitance set the frequency; power does not depend on the number of inverters. Supply sensitivity is measured too, because it is the weakest side of a ring. Enter an even number of inverters and the ring latches.",
                "",
                _f("hN", t("Evirici sayısı (3–9)", "Number of inverters (3–9)"), 3) + _f("hV", "V<sub>DD</sub> (V)", 1.8) + _f("hC", t("Düğüm sığası (fF)", "Node capacitance (fF)"), 10) + _f("hB", "β (µA/V²)", 500)
                + _f("hT", "|V<sub>T</sub>| (V)", 0.45) + _f("hI", t("Akım sınırı (µA), 0: yok", "Current limit (µA), 0: none"), 0) + _f("hO", t("Kayma frekansı (MHz)", "Offset frequency (MHz)"), 1),
                ["halP1", "halP2"], ["P6-36", "P6-39", "P6-40", "P6-47"])

    body += sec("hcr", "Diferansiyel gecikme hücresi ve simetrik yük", "Differential delay cell and symmetric load",
                "Yük direnci küçültülerek frekans artırılır. Akım sabit kalırsa salınım söner; eşlenik kutuplama akımı da birlikte artırıp salınımı korur. İkinci grafik, bir doğrusal ve bir diyot bağlı transistörden oluşan simetrik yükün eğrisidir.",
                "Frequency is raised by lowering the load resistance. With a fixed current the swing collapses; replica bias raises the current along with it and keeps the swing. The second plot is the curve of a symmetric load made of one triode and one diode-connected transistor.",
                _seg("dM", [("r", t("Eşlenik (I<sub>b</sub>R sabit)", "Replica (I<sub>b</sub>R fixed)")), ("i", t("Sabit akım", "Fixed current"))]),
                _f("dN", t("Kat sayısı (3–7)", "Number of stages (3–7)"), 3) + _f("dI", "I<sub>b</sub> (µA)", 200) + _f("dR", "R (kΩ)", 2) + _f("dC", "C (fF)", 20) + _f("dO", "V<sub>ov</sub> (V)", 0.15) + _f("dK", t("Hız çarpanı", "Speed factor"), 1)
                + _f("dV", "V<sub>DD</sub> − V<sub>ctrl</sub> (V)", 1.2) + _f("dT", "|V<sub>tp</sub>| (V)", 0.45) + _f("dB", t("Yük β (µA/V²)", "Load β (µA/V²)"), 200),
                ["hcrP1", "hcrP2"], ["P6-36", "P6-37", "P6-38"])

    body += sec("tam", "Osilatör tamponu ve sahte diferansiyel halka", "Oscillator buffer and pseudo-differential ring",
                "Düşük beslemeli halkanın saati, tam beslemeye bir sığaç ve kendini kutuplayan bir eviriciyle taşınır. Tampon halkayı yükler: frekans kaybı ile çıkış genliği birlikte okunur. İkinci grafik, dört katlı iki zinciri ters fazda tutan çapraz eviricinin boyunu tarar.",
                "The clock of a low-supply ring is carried to the full supply through a capacitor and a self-biased inverter. The buffer loads the ring: read the frequency loss and the output swing together. The second plot sweeps the size of the cross-coupled inverters that keep two four-stage chains in antiphase.",
                "",
                _f("mC", "C<sub>ac</sub> (fF)", 20) + _f("mW", t("Tampon boyu (halkaya oran)", "Buffer size (relative to ring)"), 0.1) + _f("mR", t("R<sub>f</sub> (kΩ), 0: kısa devre", "R<sub>f</sub> (kΩ), 0: shorted"), 0) + _f("mP", "C<sub>p</sub> (fF)", 5)
                + _f("mV", t("Halka beslemesi (V)", "Ring supply (V)"), 1.2) + _f("mY", t("Çapraz evirici boyu", "Cross-coupled size"), 0.3),
                ["tamP1", "tamP2"], ["P6-41", "P6-42", "P6-43"], "Halka: β 500 µA/V², 10 fF, |V<sub>T</sub>| 0,45 V; tampon beslemesi 1,8 V.", "Ring: β 500 µA/V², 10 fF, |V<sub>T</sub>| 0.45 V; buffer supply 1.8 V.")

    body += sec("bes", "Besleme gürültüsü ve düzenleyici", "Supply noise and regulator",
                "Halkanın beslemesi bir akım kaynağından ya da düzenleyiciden gelir. Sayfa düğüm denklemini her frekansta çözer; beslemedeki dalgalanmanın saatte ne kadar çıkıntı bıraktığını PLL'in bastırmasıyla birlikte verir. En tehlikeli bölge PLL bandının hemen üstüdür.",
                "The ring supply comes from a current source or a regulator. The page solves the node equation at every frequency and gives the clock spur left by a supply ripple, including the suppression of the PLL. The most dangerous region is just above the PLL bandwidth.",
                _seg("eT", [("a", "LDO"), ("p", "PMOS-GND"), ("v", "PMOS-V<sub>DD</sub>"), ("n", "NMOS")]),
                _f("eG", "g<sub>m</sub> (mS)", 0.8) + _f("eD", "r<sub>ds</sub> (kΩ)", 125) + _f("eV", t("Halka dV/dI (kΩ)", "Ring dV/dI (kΩ)"), 4.6) + _f("eA", t("Op-amp kazancı", "Op-amp gain"), 66) + _f("eF", t("Op-amp kutbu (MHz)", "Op-amp pole (MHz)"), 0.32)
                + _f("eC", t("Çıkış sığacı (pF)", "Output capacitor (pF)"), 0.3) + _f("eR", t("Dalgalanma (mV)", "Ripple (mV)"), 10) + _f("eM", t("Dalgalanma frekansı (MHz)", "Ripple frequency (MHz)"), 10) + _f("eK", t("Halka kazancı (GHz/V)", "Ring gain (GHz/V)"), 4.2) + _f("eU", "PLL f<sub>u</sub> (MHz)", 1),
                ["besP1", "besP2"], ["P6-44", "P6-45", "P6-46"], "LDO: op-amp denetimli PMOS. PMOS-GND ve PMOS-V<sub>DD</sub>: süzgeç sığacının bağlandığı yer.", "LDO: op-amp controlled PMOS. PMOS-GND and PMOS-V<sub>DD</sub>: where the filter capacitor returns.")

    body += sec("pfd", "PFD kapıları ve kenar kenar kilitlenme", "PFD gates and edge-by-edge locking",
                "Dokuz NAND'li PFD'nin kapı gecikmelerinden örtüşme ve sıfırlama süresi çıkar. Sıfırlama sürerken gelen kenar kaybolur; sayfa bütün PLL'i kenar kenar yürütüp yakalamanın ne kadar uzadığını ölçer. Etkiyi görmek için eklenen gecikmeyi nanosaniyelere çıkarın.",
                "Overlap and reset time follow from the gate delays of the nine-NAND PFD. An edge that arrives during reset is lost; the page steps the whole PLL edge by edge and measures how much longer acquisition takes. Raise the added delay to nanoseconds to see the effect.",
                _seg("fY", [("1", t("RST çıkışa da girer", "RST also gates the outputs")), ("2", t("RST yalnız mandaldan", "RST through the latch only"))]),
                _f("f2", t("2 girişli kapı (ps)", "2-input gate (ps)"), 20) + _f("f4", t("4 girişli kapı (ps)", "4-input gate (ps)"), 30) + _f("fT", t("Eklenen gecikme (ps)", "Added delay (ps)"), 40) + _f("fG", t("Giriş farkı (ps)", "Input skew (ps)"), 2.4)
                + _f("fR", "f<sub>R</sub> (MHz)", 25) + _f("fN", "N", 40) + _f("f0", t("Başlangıç VCO (MHz)", "Initial VCO (MHz)"), 700),
                ["pfdP1", "pfdP2"], ["P7-48", "P7-49", "P7-50"], "Döngü: I<sub>CP</sub> 100 µA, R 2 kΩ, C₁ 400 pF, K<sub>VCO</sub> 300 MHz/V.", "Loop: I<sub>CP</sub> 100 µA, R 2 kΩ, C₁ 400 pF, K<sub>VCO</sub> 300 MHz/V.")

    body += sec("pom", "Yük pompasında akım eşliği", "Current matching in the charge pump",
                "UP ve DN akımları denetim gerilimiyle değişir. Kaskod ortada eşliği düzeltir ama uçlarda çöker; op-amp ile izleyen kutuplama iki akımı uçlara dek eşit tutar. Akım farkı ve anahtar yükünün farkı, kilitte sabit bir zaman kaymasına döner.",
                "The UP and DN currents change with the control voltage. A cascode fixes the match in the middle but collapses at the ends; op-amp tracking bias keeps the two equal out to the ends. The current mismatch and the switch charge difference become a fixed time offset in lock.",
                _seg("qT", [("b", t("Basit", "Simple")), ("k", t("Kaskod", "Cascode")), ("i", t("İzleyen kutup", "Tracking bias"))]),
                _f("qD", "V<sub>DD</sub> (V)", 1.8) + _f("qI", "I<sub>CP</sub> (µA)", 100) + _f("qO", "V<sub>ov</sub> (V)", 0.2) + _f("qL", "λ (1/V)", 0.15) + _f("qV", "V<sub>ctrl</sub> (V)", 0.5)
                + _f("qQ", t("Anahtar yükü farkı (fC)", "Switch charge difference (fC)"), 2) + _f("qS", t("Örtüşme (ps)", "Overlap (ps)"), 250) + _f("qM", t("Kutup oranı M", "Bias ratio M"), 8),
                ["pomP1", "pomP2"], ["P7-51", "P7-52", "P7-53", "P7-56"])

    body += sec("sdt", "Zaman-sayı dönüştürücü (TDC)", "Time-to-digital converter (TDC)",
                "Gecikme hattı, iki kenar arasındaki zamanı hücre sayısı olarak okur. Aralık büyüdükçe hücre sayısı, hücre sayısı büyüdükçe biriken uyumsuzluk artar. Sayfa yüzlerce rastgele hat üretip hatayı formülle karşılaştırır.",
                "A delay line reads the time between two edges as a number of cells. A wider range needs more cells, and more cells accumulate more mismatch. The page draws hundreds of random lines and compares the error with the formula.",
                "",
                _f("zT", t("Hücre gecikmesi (ps)", "Cell delay (ps)"), 20) + _f("zF", "f<sub>R</sub> (MHz)", 40) + _f("zA", t("Aralık ± (ns)", "Range ± (ns)"), 5) + _f("zS", t("Hücre uyumsuzluğu σ (%)", "Cell mismatch σ (%)"), 5),
                ["sdtP1", "sdtP2"], ["P8-60"])

    body += sec("say", "Sayısal süzgeç ve gerçek faz payı", "Digital filter and the real phase margin",
                "Yük pompalı döngünün sayısal eşi iki sayıdır: K<sub>P</sub> ve K<sub>I</sub>. Sürekli yaklaşım bant ne olursa olsun yüksek faz payı söyler; örneklenmiş döngüde pay bantla düşer ve araya konan her yazmaç bir çevrim daha götürür.",
                "The digital twin of a charge-pump loop is two numbers: K<sub>P</sub> and K<sub>I</sub>. The continuous approximation promises a high phase margin at any bandwidth; in the sampled loop the margin falls with bandwidth and every inserted register costs one more cycle.",
                "",
                _f("xF", "f<sub>R</sub> (MHz)", 40) + _f("xN", "N", 32) + _f("xT", t("TDC adımı (ps)", "TDC step (ps)"), 20) + _f("xK", t("DCO adımı (kHz/LSB)", "DCO step (kHz/LSB)"), 100) + _f("xU", "f<sub>u</sub> (MHz)", 2) + _f("xZ", "f<sub>u</sub>/f<sub>z</sub>", 10)
                + _f("xG", t("Ek gecikme (çevrim)", "Extra delay (cycles)"), 0),
                ["sayP1", "sayP2"], ["P8-59", "P8-61"])

    body += sec("kar", "Sayısal ve karma PLL'in titremesi", "Jitter of digital and hybrid PLLs",
                "Dört döngü çevrim çevrim benzetilir: nicemlemesiz, sayısal, karma (oransal yol analog) ve 1 bitlik TDC'li karma. Adım gerçek titremeden büyükse doğrusal model yanılır; karma yapıda tek bir flip-flop ideal döngüye yaklaşır.",
                "Four loops are simulated cycle by cycle: without quantization, digital, hybrid (analog proportional path) and hybrid with a 1-bit TDC. When the step is larger than the real jitter the linear model fails; in the hybrid structure a single flip-flop comes close to the ideal loop.",
                "",
                _f("wF", "f<sub>R</sub> (MHz)", 40) + _f("wN", "N", 32) + _f("wT", t("TDC adımı (ps)", "TDC step (ps)"), 20) + _f("wU", "f<sub>u</sub> (MHz)", 1) + _f("wZ", "f<sub>u</sub>/f<sub>z</sub>", 10) + _f("wR", t("Referans titremesi (ps)", "Reference jitter (ps)"), 1)
                + _f("wV", t("VCO, 1 MHz (dBc/Hz)", "VCO, 1 MHz (dBc/Hz)"), -118) + _f("wD", t("DAC basamağı (kHz)", "DAC step (kHz)"), 10),
                ["karP1", "karP2"], ["P8-62", "P8-63", "P8-65"])

    body += sec("dsm", "Delta-sigma ile kaba DAC'ten ince ayar", "Fine tuning from a coarse DAC with delta-sigma",
                "Kaba bir DAC, hızlı saatle çalışan delta-sigma ile ince ayar verebilir: nicemleme gürültüsü yüksek frekansa itilir ve C<sub>P</sub> kutbuyla süzülür. Saat yavaşsa gürültüyü itecek yer kalmaz ve sonuç kötüleşir.",
                "A coarse DAC can tune finely with a delta-sigma running on a fast clock: quantization noise is pushed to high frequency and filtered by the C<sub>P</sub> pole. If the clock is slow there is no room to push the noise and the result gets worse.",
                _seg("vL", [("0", t("Düz atma", "Plain truncation")), ("1", t("1. derece", "1st order")), ("2", t("2. derece", "2nd order"))], 2),
                _f("vA", t("Ayar aralığı (MHz)", "Tuning range (MHz)"), 512) + _f("vB", t("DAC (bit)", "DAC (bits)"), 5) + _f("vS", t("Delta-sigma saati (MHz)", "Delta-sigma clock (MHz)"), 640) + _f("vP", t("C<sub>P</sub> kutbu (MHz), 0: yok", "C<sub>P</sub> pole (MHz), 0: none"), 10)
                + _f("vU", "f<sub>u</sub> (MHz)", 1) + _f("vO", t("Çıkış (GHz)", "Output (GHz)"), 1.28) + _f("vK", "K<sub>CCO</sub> (GHz/mA)", 1) + _f("vR", "r<sub>VCO</sub> (Ω)", 500),
                ["dsmP1", "dsmP2"], ["P8-64"])

    return body + "<script>{" + COMMON_JS + RT.HELPERS + RT.ZLIB + MT.BASE + JS + "}</script>"


JS = r"""
// girişler: artı olması gereken alan sıfıra ya da eksiye düşmez, varsayılanın binde biri ile bin katı arasında kalır
const HAM='kA fG qQ'.split(' '),SIF='kC yS uZ zS cL cE cD c2 cO gT fT dK hI mR mY wT wR vP qM qS uT aR xG'.split(' '),Pz=(q,d)=>{const v=P(q,d),k=q.slice(1);return d<0||HAM.includes(k)?clamp(v,-1e4*Math.max(1,Math.abs(d)),1e4*Math.max(1,Math.abs(d))):d===0||SIF.includes(k)?clamp(v,0,1e3*Math.max(1,d)):clamp(v,d/1e3,d*1e3)};
const KT=1.380649e-23*300,cs=(a,k)=>[a[0]*k,a[1]*k],cexp=a=>{const e=Math.exp(a[0]);return[e*Math.cos(a[1]),e*Math.sin(a[1])]};
const p10=x=>10*Math.log10(x),clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),pct=(v,d=1)=>fx(100*v,d)+' %';
const on=(ids,fn)=>ids.split(' ').forEach(i=>$('#'+i).addEventListener('input',fn));
const cl=(y,lo,hi)=>y.map(v=>v>=lo&&v<=hi?v:NaN),mean=a=>a.reduce((s,v)=>s+v,0)/a.length,rms=a=>Math.sqrt(a.reduce((s,v)=>s+v*v,0)/a.length);
const thin=(a,n=700)=>{const k=Math.max(1,Math.floor(a.length/n));return a.filter((_,i)=>i%k===0)};
const trap=(x,y)=>{let s=0;for(let i=1;i<x.length;i++)s+=(y[i]+y[i-1])*(x[i]-x[i-1])/2;return s};
// tekrarlanabilir Gauss üreteci
const rnd=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const gauss=s=>{const r=rnd(s);let k=null;return()=>{if(k!==null){const t=k;k=null;return t}const u=Math.sqrt(-2*Math.log(1-r())),v=TAU*r();k=u*Math.sin(v);return u*Math.cos(v)}};
// aktarım işlevi b(s)/a(s), a tekil başlı; giriş u(t); RK4
const tfsim=(b,a,T,n,u=()=>1)=>{const m=a.length,dt=T/n,x=new Float64Array(m),t=[],y=[];const f=(q,v)=>{const d=new Float64Array(m);for(let i=0;i<m-1;i++)d[i]=q[i+1];let s=v;for(let i=0;i<m;i++)s-=a[i]*q[i];d[m-1]=s;return d},ad=(q,d,h)=>q.map((v,i)=>v+h*d[i]);
 for(let k=0;k<=n;k++){const z=k*dt;t.push(z);y.push(b.reduce((s,v,i)=>s+v*x[i],0));const u0=u(z),um=u(z+dt/2),u1=u(z+dt),k1=f(x,u0),k2=f(ad(x,k1,dt/2),um),k3=f(ad(x,k2,dt/2),um),k4=f(ad(x,k3,dt),u1);for(let i=0;i<m;i++)x[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])}return{t,y}};
const pmul=(a,b)=>{const r=Array(a.length+b.length-1).fill(0);a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]+=x*y));return r};
const settle=(t,y,son,e)=>{for(let k=y.length-1;k>=0;k--)if(Math.abs(y[k]-son)>e)return k===y.length-1?NaN:t[k+1];return 0};
// yük pompalı döngü: tepe tasarımı, süzgeç, döngü kazancı, birim kazanç
const tasar=(fu,PM,R,KV,N)=>{const t=Math.tan(clamp(PM,5,85)*PI/180),kc=2*(t*t+t*Math.sqrt(1+t*t)),x=Math.sqrt(1+kc),C1=x/(TAU*fu*R),C2=C1/kc;return{R,C1,C2,N,KV,kc,fz:fu/x,fp:fu*x,I:TAU*fu*N/(KV*R)*(1+C2/C1)}};
const Zf=(p,f)=>{const w=TAU*f,z=[p.R,-1/(w*p.C1)];return p.C2>0?cdiv(z,cadd([1,0],cmul(z,[0,w*p.C2]))):z};
const Lp=(p,f)=>cs(cmul(Zf(p,f),[0,-1]),p.I*p.KV/(TAU*f*p.N));
const ucg=p=>{let a=0,b=12;for(let k=0;k<50;k++){const m=(a+b)/2;cabs(Lp(p,10**m))>1?a=m:b=m}const f=10**a;return{f,pm:180+deg(carg(Lp(p,f)))}};
const Zp=p=>{const d=p.C1+p.C2;return 1/(TAU*p.R*p.C1*p.C2/d)};
// gürültü bütçesi (tek yanlı spektrumlar, rad²/Hz)
const GK=['ref','cp','R','vco','div'];
const kay=(q,f)=>({ref:2*10**(q.Lr/10),div:2*10**(q.Ld/10),cp:q.tov*q.fR*2*4*KT*2*q.I/.2,R:4*KT*q.R,vco:2*10**(q.Lv/10)*(1e6/f)**2*(1+q.fc/f)});
const cik1=(q,f)=>{const L=Lp(q,f),d=cabs(cadd([1,0],L)),H=cabs(L)/d,w=TAU*f,v=q.C1/(q.C1+q.C2)/Math.hypot(1,w*q.R*q.C1*q.C2/(q.C1+q.C2))*TAU*q.KV/w/d,S=kay(q,f);return{ref:S.ref*(q.N*H)**2,div:S.div*(q.N*H)**2,cp:S.cp*(TAU*q.N/q.I*H)**2,R:S.R*v*v,vco:S.vco/d/d}};
const sig=(q,n=400)=>{const F=logsp(1e3,q.fR/2,n),D=F.map(f=>cik1(q,f)),r={};let t=0;for(const k of GK){const v=trap(F,D.map(d=>d[k]));r[k]=Math.sqrt(v)/(TAU*q.N*q.fR);t+=r[k]**2}r.top=Math.sqrt(t);return r};
// karesel MOS
const idm=(g,d,b,vt,lm)=>{const o=g-vt;return o<=0||d<=0?0:b*(d<o?o*d-d*d/2:o*o/2)*(1+lm*d)};
const evi=(i,o,V,b=5e-4,vt=.45,lm=.1)=>idm(V-i,V-o,b,vt,lm)-idm(i,o,b,vt,lm);
const gecis=(t,y,v,bas=.4)=>{const z=[];for(let i=Math.floor(y.length*bas)+1;i<y.length;i++)if(y[i-1]<v&&y[i]>=v)z.push(t(i-1)+(v-y[i-1])/(y[i]-y[i-1])*(t(i)-t(i-1)));return z.length>2?(z.length-1)/(z[z.length-1]-z[0]):0};
const ptp=y=>{let a=1e9,b=-1e9;for(const v of y){if(v<a)a=v;if(v>b)b=v}return b-a};
// blok şeması
const dng=(a,b,c,n,alt='',g='f'+sb('R'),o='f'+sb('out'))=>Z.t(2,42,g)+Z.ar(6,62,26,62)+Z.box(26,46,52,32,a)+Z.ar(78,62,98,62)+Z.box(98,46,62,32,b)+Z.ar(160,62,180,62)+Z.box(180,46,50,32,c)+Z.ar(230,62,292,62)+Z.dot(254,62)+Z.t(262,46,o)+Z.w([254,62],[254,124],n?[176,124]:[52,124])+(n?Z.box(124,109,52,30,n)+Z.w([124,124],[52,124]):'')+Z.ar(52,124,52,78)+(alt?Z.t(8,172,alt,'cap'):'');
const inv=(x,y,l='')=>`<path class="blk" d="M${x} ${y-12}V${y+12}L${x+22} ${y}Z"/><circle cx="${x+25}" cy="${y}" r="3"/>`+(l?Z.t(x+2,y-18,l):'');

// ================================================================ 1. titreme
function tit(){const f0=Pz('#tF',2.56)*1e9,L=10**(Pz('#tL',-110)/10),B=Math.max(1e-3,Pz('#tB',1))*1e6,fa=Pz('#tA',1)*1e9,k=segv('#tS')==='k';
 const F=logsp(1e2,B*1e4,1200),S=F.map(f=>k?(f<=B?L:0):L/(1+(f/B)**2)),ph=Math.sqrt(2*trap(F,S)),h=Math.sqrt(2*L*B*(k?1:PI/2)),st=ph/(TAU*f0),sh=h/(TAU*f0);
 let c=0;const cum=F.map((f,i)=>{if(i)c+=(S[i]+S[i-1])*(F[i]-F[i-1]);return Math.sqrt(c)/(TAU*f0)*1e15});
 const y0=Math.floor(p10(L)/10)*10-50;plot($('#titP1'),{x0:1e3,x1:B*100,xlog:1,y0,y1:y0+60,xl:T('kayma frekansı (Hz)','offset frequency (Hz)'),yl:'𝓛 (dBc/Hz)',y2:{y0:0,y1:st*1.3e15,l:T('biriken titreme (fs)','accumulated jitter (fs)')},s:[{x:F.filter(f=>f>=1e3&&f<=B*100),y:S.filter((_,i)=>F[i]>=1e3&&F[i]<=B*100).map(v=>v>0?clamp(p10(v),y0,0):NaN),c:'s1',l:'𝓛(f)'},{x:F.filter(f=>f>=1e3&&f<=B*100),y:cum.filter((_,i)=>F[i]>=1e3&&F[i]<=B*100),c:'s2',l:T('titreme','jitter'),ax:2}],lgl:1});
 const g=gauss(7),r=rnd(5),n=20000;let e2=0,mx=-9,mn=9;const H=Array(41).fill(0);for(let i=0;i<n;i++){const z=g();mx=Math.max(mx,z);mn=Math.min(mn,z);const j=Math.round(z*5)+20;if(j>=0&&j<41)H[j]++;const p=TAU*r();e2+=(Math.sin(p+TAU*fa*z*st)-Math.sin(p))**2}
 const snr=p10(.5/(e2/n)),sh2=-20*Math.log10(TAU*fa*sh),X=H.map((_,j)=>(j-20)/5);
 plot($('#titP2'),{x0:-4*st*1e15,x1:4*st*1e15,y0:0,y1:.45,xl:T('kenar hatası (fs)','edge error (fs)'),yl:T('yoğunluk (1/σ)','density (1/σ)'),s:[{x:X.map(v=>v*st*1e15),y:H.map(v=>v/n*5),c:'s1',l:T('20 000 kenar','20,000 edges')},{x:rng(-4,4,121).map(v=>v*st*1e15),y:rng(-4,4,121).map(v=>Math.exp(-v*v/2)/Math.sqrt(TAU)),c:'s2d',l:'Gauss'}]});
 let s='';const w=(y,d,c)=>{let p='M14 '+(y+24);for(let i=0;i<4;i++)p+=`H${30+i*64+d[i]}V${y}H${62+i*64+d[i]*.6}V${y+24}`;return `<path class="${c}" d="${p}H290"/>`};s+=w(34,[0,0,0,0],'')+w(92,[4,-5,6,-3],'')+[0,1,2,3].map(i=>`<line x1="${30+i*64}" x2="${30+i*64}" y1="28" y2="124" stroke-dasharray="3 4"/>`).join('')+Z.t(14,22,T('ideal saat','ideal clock'),'cap')+Z.t(14,80,T('titreyen saat','jittery clock'),'cap')+Z.t(14,150,'f₀ = '+eng(f0,'Hz')+' · T = '+eng(1/f0,'s'))+Z.t(14,172,'σ = '+eng(st,'s'));draw('#titSch',190,s);
 $('#titOut').innerHTML=kv2(T('Faz hatası (rms)','Phase error (rms)'),(k?'√(2𝓛B)':'√(π𝓛B)')+' = '+fx(h*1e3,2)+' mrad',fx(ph*1e3,2)+' mrad · '+fx(deg(ph),2)+'°')+kv2(T('Titreme σ','Jitter σ'),'φ/2πf₀ = '+eng(sh,'s'),eng(st,'s'))+kv(T('Tepeden tepeye, 20 000 kenar','Peak to peak, 20,000 edges'),eng((mx-mn)*st,'s')+' · '+fx(mx-mn,1)+'σ')+kv(T('10⁻¹² hata oranı için (14σ)','For a 10⁻¹² error rate (14σ)'),eng(14*st,'s')+' · '+pct(14*st*f0,2)+T(' periyot',' of the period'))
  +kv2(T('ADC SNR sınırı','ADC SNR limit'),'−20log(2πf<sub>in</sub>σ) = '+fx(sh2,1)+' dB',fx(snr,1)+' dB')+kv(T('Karşılığı','Equivalent to'),fx((snr-1.76)/6.02,1)+' bit')}
seg('#tS',tit);on('tF tL tB tA',tit);

// ================================================================ 2. basit PLL
function kil(){const kp=Pz('#kP',.5),KV=Pz('#kV',100)*1e6,df=Pz('#kD',40)*1e6,p0=Pz('#kF',0)*PI/180,fc=Pz('#kC',150)*1e6,K=kp*KV,w=TAU*K,x=df/K,ax=Math.abs(x);
 const fk=Math.min(K,fc>0?fc:K),T1=(ax<1?clamp(1/Math.sqrt(1-x*x),1,8):clamp(1/Math.sqrt(x*x-1),.6,8))*6/fk,n=8000,run=(lin,T,n)=>{let p=p0,v=0;const h=T/n,F=Math.min(fc,1/(TAU*h)),o={t:[],p:[],v:[]},g=lin?q=>q:Math.sin,d=(p,v)=>fc>0?[TAU*(df-KV*v),TAU*F*(kp*g(p)-v)]:[TAU*(df-K*g(p)),0];if(fc<=0)v=kp*g(p);
  for(let i=0;i<=n;i++){o.t.push(i*h);o.p.push(p);o.v.push(fc>0?v:kp*g(p));const a=d(p,v),b=d(p+h/2*a[0],v+h/2*a[1]),c=d(p+h/2*b[0],v+h/2*b[1]),e=d(p+h*c[0],v+h*c[1]);p+=h/6*(a[0]+2*b[0]+2*c[0]+e[0]);v+=h/6*(a[1]+2*b[1]+2*c[1]+e[1])}return o};
 const A=run(0,T1,n),B=run(1,T1,n),t=A.t.map(q=>q*1e9),end=A.p[n],kilit=Math.abs(Math.sin(end)-x)<.02&&ax<=1;
 const y1=Math.max(...A.v.map(Math.abs),...B.v.map(q=>Math.min(Math.abs(q),2*kp)))*1.15,ym=Math.min(0,...A.v)*1.15;
 plot($('#kilP1'),{x0:0,x1:T1*1e9,y0:ym,y1,xl:T('zaman (ns)','time (ns)'),yl:'V_c (V)',s:[{x:thin(t),y:thin(A.v),c:'s1',l:T('gerçek (sinüs)','real (sine)')},{x:thin(t),y:cl(thin(B.v),ym,y1),c:'s2d',l:T('doğrusal model','linear model')}],h:[{v:df/KV,c:'vm'}]});
 const D=thin(A.p).map(deg),D2=thin(B.p).map(deg),hi=Math.max(...D,...D2,90),lo=Math.min(...D,...D2,0);
 plot($('#kilP2'),{x0:0,x1:T1*1e9,y0:lo-10,y1:hi*1.08,xl:T('zaman (ns)','time (ns)'),yl:'φ_e (°)',lgl:1,s:[{x:thin(t),y:D,c:'s1',l:T('gerçek (sinüs)','real (sine)')},{x:thin(t),y:D2,c:'s2d',l:T('doğrusal model','linear model')}],h:[{v:90,c:'ref'}]});
 let o=kv('K = K<sub>PD</sub>K<sub>VCO</sub>',eng(K,'Hz'))+kv2(T('Denetim gerilimi','Control voltage'),'Δf/K<sub>VCO</sub> = '+fx(df/KV,3)+' V',kilit?fx(A.v[n],3)+' V':T('durulmuyor','does not settle'),'');
 if(ax<=1){const s=settle(A.t,A.p,end,Math.abs(end-p0)*.01);o+=kv2(T('Kalan faz hatası','Residual phase error'),T('doğrusal ','linear ')+fx(deg(x),1)+'° · arcsin '+fx(deg(Math.asin(x)),1)+'°',kilit?fx(deg(end),1)+'°':'—')+kv(T('Doğrusal modelin hatası','Error of the linear model'),x?pct(1-x/Math.asin(x)):'0 %',Math.abs(1-x/Math.asin(x))>.1?'bad':'good')+kv(T('%99\'a varış','Time to 99%'),kilit?eng(s,'s'):'—')+kv(T('Kilit noktasındaki bant','Bandwidth at the lock point'),'K cos φ = '+eng(K*Math.sqrt(1-x*x),'Hz'))}
 else{const T2=30/(K*Math.sqrt(x*x-1)),R=run(0,T2,30000),s=Math.sign(x),z=[];for(let i=9000,k=Math.floor(R.p[9000]*s/TAU)+1;i<=30000;i++)if(R.p[i]*s>=k*TAU){z.push(i);k++}let vp=NaN,fs=NaN;if(z.length>2){const a=z[0],b=z[z.length-1];fs=(z.length-1)/(R.t[b]-R.t[a]);vp=mean(R.v.slice(a,b))}
  o+=kv(T('Durum','State'),T('kilitlenmiyor, çevrim atlıyor','no lock, slipping cycles'),'bad')+kv2(T('Kayma frekansı','Slip frequency'),'√(Δf² − K²) = '+eng(K*Math.sqrt(x*x-1),'Hz'),eng(fs,'Hz'))+kv2(T('Ortalama çekme gerilimi','Average pull-in voltage'),'K<sub>PD</sub>(x − √(x²−1)) = '+fx(s*kp*(ax-Math.sqrt(x*x-1)),3)+' V',fx(vp,3)+' V')+kv(T('VCO\'nun ortalama ilerlemesi','Average VCO progress'),eng(vp*KV,'Hz'))}
 draw('#kilSch',190,dng('×',fc>0?'RC':T('tel','wire'),'VCO','',T('Tutma sınırı: ±','Hold limit: ±')+eng(K,'Hz'),'f'+sb('in')));$('#kilOut').innerHTML=o}
on('kP kV kD kF kC',kil);

// ================================================================ 3. tip ve derece
function tip(){const n=+segv('#pT'),g=+segv('#pG'),fu=Pz('#pU',1)*1e6,z=Math.max(1e-3,Pz('#pZ',.25)*1e6/fu),fp=Pz('#pP',0)*1e6/fu,A=Pz('#pA',10);
 let N=[1];for(let i=1;i<n;i++)N=pmul(N,[1,1/z]);const Pq=fp>0?[1,1/fp]:[1],ev=(c,w)=>{let s=[0,0],q=[1,0];for(const v of c){s=cadd(s,cs(q,v));q=cmul(q,[0,w])}return s},Dn=pmul([...Array(n).fill(0),1],Pq),k=cabs(ev(Dn,1))/cabs(ev(N,1)),L=w=>cs(cdiv(ev(N,w),ev(Dn,w)),k);
 const a=Dn.map((v,i)=>v+(N[i]||0)*k),ld=a[a.length-1],am=a.slice(0,-1).map(v=>v/ld),bm=N.map(v=>v*k/ld),wu=TAU*fu;
 const amp=g===0?A*PI/180:g===1?A*1e3/fu:TAU*A*1e12/(wu*wu),u=[()=>amp,t=>amp*t,t=>amp*t*t/2][g],Tn=n===1?(g===2?25:Math.max(12,fp>0&&fp<1?12/fp:0)):Math.max(40,9/z),S=tfsim(bm,am,Tn,6000,u),e=S.y.map((y,i)=>deg(u(S.t[i])-y)),t=S.t.map(v=>v/wu*1e6);
 const pm=180+(d=>{while(d>0)d-=360;while(d<-360)d+=360;return d})(deg(carg(L(1)))),m=Math.max(...e.map(Math.abs)),bozuk=pm<=0.01||m>1e4*Math.max(1,deg(amp))&&g<2;
 const yh=Math.max(...e),yl=Math.min(...e,0);plot($('#tipP1'),{x0:0,x1:t[t.length-1],y0:yl*1.15-1e-6,y1:yh*1.12,xl:T('zaman (µs)','time (µs)'),yl:T('faz hatası (°)','phase error (°)'),s:[{x:thin(t),y:thin(e),c:'s1'}],h:[{v:0,c:'ref'},{v:90,c:'vm'}]});
 const F=logsp(.01,100,300),G=F.map(L);let ph=unwrap(G.map(carg)).map(deg);const sh=Math.round((-90*n-ph[0])/360)*360;ph=ph.map(v=>v+sh);
 plot($('#tipP2'),{x0:.01*fu,x1:100*fu,xlog:1,y0:-80,y1:120,xl:T('frekans (Hz)','frequency (Hz)'),yl:'|L| (dB)',y2:{y0:-280,y1:-60,l:T('faz (°)','phase (°)')},s:[{x:F.map(v=>v*fu),y:cl(G.map(v=>db(cabs(v))),-80,120),c:'s1',l:'|L|'},{x:F.map(v=>v*fu),y:ph,c:'s2',l:T('faz','phase'),ax:2}],h:[{v:0,c:'ref'},{v:-180,c:'ref2',ax:2}],v:[{v:fu,c:'vm'}]});
 const fin=[[0,0,0],[amp/k,0,0],[Infinity,amp/k,0]][g][n-1],s=e[e.length-1],ist=(g===1&&n===1)||(g===2&&n===2)?amp/k:0;
 draw('#tipSch',190,dng('PD',n===1?(fp>0?'RC':'1'):n===2?'1 + ω'+sb('z')+'/s':'(1 + ω'+sb('z')+'/s)²','1/s','',T('Tip ','Type ')+['I','II','III'][n-1]+T(', derece ',', order ')+(n+(fp>0?1:0)),'φ'+sb('in'),'φ'+sb('out')));
 $('#tipOut').innerHTML=kv(T('Tip · derece','Type · order'),['I','II','III'][n-1]+' · '+(n+(fp>0?1:0)))+kv(T('Faz payı','Phase margin'),fx(pm,1)+'°',pm<30?'bad':pm>=55?'good':'')+kv2(T('Kalan faz hatası','Residual phase error'),isFinite(fin)?(fin?fx(deg(fin),2)+'°':'0°'):T('sınırsız büyür','grows without limit'),bozuk?T('durulmuyor','does not settle'):isFinite(fin)?fx(Math.abs(s)<5e-3?0:s,2)+'°':fx(s,0)+'° @ '+fx(t[t.length-1],1)+' µs')+kv(T('Hatanın tepesi','Peak error'),fx(m,1)+'°')
  +kv(T('Sinüs algılayıcı izleyebilir mi?','Can a sine detector follow?'),ist?(ist<1?T('evet, ','yes, ')+'arcsin = '+fx(deg(Math.asin(ist)),1)+'°':T('hayır, 1 rad sınırı aşıldı','no, above the 1 rad limit')):isFinite(fin)?T('evet','yes'):T('hayır','no'),ist>=1||!isFinite(fin)?'bad':'good')+(g===2&&n===2?kv(T('En hızlı rampa','Fastest ramp'),fx(k*wu*wu/TAU/1e12,2)+' MHz/µs'):'')}
seg('#pT',tip);seg('#pG',()=>{$('#pA').value={0:10,1:100,2:.33}[segv('#pG')];tip()});on('pU pZ pP pA',tip);

// ================================================================ 4. yakalama
const tpf=x=>x<=1?0:(x*x-1+x*Math.sqrt(x*x-1)-Math.log(x+Math.sqrt(x*x-1)))/2;
const cek=(K,fz,g,df,iz)=>{const x=df/K,w=TAU*K,wl=TAU*fz/g,tl=6*tpf(Math.abs(x))/(TAU*fz)+12/(TAU*fz)+20/w;let p=0,v=0,t=0,son=0,nk=0,k0=0,h=1/(50*Math.max(1,Math.abs(x))*K),kil=false;const o=[],mx=60000,d=(p,v)=>[w*(x-Math.sin(p)-v),wl*((g-1)*Math.sin(p)-v)];if(tl/h>mx)h=Math.min(tl/mx,1/(22*Math.max(1,Math.abs(x))*K));
 for(let i=0;i<mx&&t<tl;i++){if(iz)o.push([t,K*(Math.sin(p)+v),deg(p)]);const a=d(p,v),b=d(p+h/2*a[0],v+h/2*a[1]),c=d(p+h/2*b[0],v+h/2*b[1]),e=d(p+h*c[0],v+h*c[1]);p+=h/6*(a[0]+2*b[0]+2*c[0]+e[0]);v+=h/6*(a[1]+2*b[1]+2*c[1]+e[1]);t+=h;const k=Math.floor((p+PI)/TAU);if(k!==k0){son=t;nk++;k0=k}
  if(Math.abs(x-v)<.9&&Math.abs(x-v-Math.sin(p))<.01&&Math.cos(p)>0&&t-son>2/w){if(!kil)kil=t;if(!iz||t>kil+Math.max(.12*kil,6/w))break}}
 return{son,nk,kil,o,v:K*v,t}};
function yak(){const K=Pz('#yK',50)*1e6,fz=Pz('#yZ',5)*1e6,df=Pz('#yD',150)*1e6,g=Math.max(1.001,Pz('#yG',1000)),x=df/K,r=cek(K,fz,g,df,true),pull=Math.sqrt(2*g)*K,hold=g*K,th=tpf(Math.abs(x))/(TAU*fz),O=thin(r.o,1400);
 const te=r.t;plot($('#yakP1'),{x0:0,x1:te*1e9,y0:Math.min(0,...O.map(q=>q[1]/1e6))*1.05,y1:Math.max(df/1e6*1.15,...O.map(q=>q[1]/1e6)),xl:T('zaman (ns)','time (ns)'),yl:T('VCO kayması (MHz)','VCO shift (MHz)'),s:[{x:O.map(q=>q[0]*1e9),y:O.map(q=>q[1]/1e6),c:'s1'}],h:[{v:df/1e6,c:'vm'}]});
 const X=rng(1.05,6.2,60),Q=[1.5,2,2.5,3,4,5,6],sm=Q.map(q=>cek(K,fz,g,q*K,false)),Tm=X.map(q=>tpf(q)/(TAU*fz)*1e9);
 plot($('#yakP2'),{x0:K/1e6,x1:6.2*K/1e6,y0:0,y1:Tm[59]*1.15,xl:T('frekans hatası (MHz)','frequency error (MHz)'),yl:T('çekme süresi (ns)','pull-in time (ns)'),lgl:1,s:[{x:X.map(q=>q*K/1e6),y:Tm,c:'s1',l:T('kapalı formül','closed form')},{x:Q.map(q=>q*K/1e6),y:sm.map(q=>q.kil?q.son*1e9:NaN),c:'s2d',l:T('benzetim','simulation')}],v:[{v:Math.abs(df)/1e6,c:'vm'},{v:pull/1e6,c:'vz'}]});
 draw('#yakSch',190,dng('PD','K'+sb('p')+' + ∫','VCO','',T('Sıfır: ','Zero: ')+eng(fz,'Hz')+T(' · DC kazanç oranı ',' · DC gain ratio ')+fx(g,0),'f'+sb('in')));
 const ax=Math.abs(x);$('#yakOut').innerHTML=kv(T('Kilitleme aralığı (kaymadan)','Lock-in range (no slip)'),'± '+eng(K,'Hz'))+kv(T('Çekme aralığı','Pull-in range')+' ≈ K√(2g)','± '+eng(Math.min(pull,hold),'Hz'),df>pull?'bad':'good')+kv(T('Tutma aralığı','Hold-in range')+' = gK','± '+eng(hold,'Hz'))
  +kv(T('Sonuç','Result'),r.kil?(r.nk?T('çekilerek kilitlendi','locked by pull-in'):T('kaymadan kilitlendi','locked without slipping')):T('kilitlenemedi, ','not locked, stuck at ')+eng(r.v,'Hz')+T(' ilerleyip takıldı',''),r.kil?'good':'bad')+kv2(T('Çekme süresi','Pull-in time'),ax>1?eng(th,'s'):T('yok','none'),r.kil?(r.nk?eng(r.son,'s'):'0'):'—')+kv(T('Kayan çevrim','Slipped cycles'),r.kil?''+r.nk:'—')
  +(ax>1?kv2(T('İlk çekme gerilimi / K<sub>PD</sub>','Initial pull-in voltage / K<sub>PD</sub>'),T('yan bant: K/2Δω = ','sideband: K/2Δω = ')+fx(1/(2*ax),3),fx(ax-Math.sqrt(x*x-1),3)):'')}
on('yK yZ yD yG',yak);

// ================================================================ 5. faz algılayıcılar
const sgn=(p,D)=>{p=((p/TAU)%1+1)%1;return p<D?1:-1};
// çıkış dalgası: V, R'den fi kadar geri; n örnek
const algo=(tp,fi,D,tr,n=720)=>{const o=new Float64Array(n);if(tp==='p'){let q=fi/TAU;const m=Math.abs(q),s=Math.sign(q);const w=m<1-tr?m:m-1;for(let i=0;i<n;i++)o[i]=(i+.5)/n<Math.abs(w)?Math.sign(w)*s:0;return o}
 for(let i=0;i<n;i++){const a=TAU*(i+.5)/n;o[i]=tp==='x'?2*Math.sin(a)*Math.cos(a-fi):tp==='o'?-sgn(a,.5)*sgn(a-fi,D):(()=>{const f=((fi/TAU)%1+1)%1;return (i+.5)/n<f?1:-1})()}return o};
const pfdf=(r,tr,n=300)=>{let tR=.37,tV=.11,s=0,rst=1e9,t=0,I=0;const tv=1/r,to=tr;while(t<n){const m=Math.min(tR,tV,rst);I+=(s===3?0:s===1?1:s===2?-1:0)*(Math.min(m,n)-t);t=m;if(m===rst){s=0;rst=1e9}else if(m===tR){tR+=1;if(rst>1e8)s|=1}else{tV+=tv;if(rst>1e8)s|=2}if(s===3&&rst>1e8)rst=t+to}return I/n};
const srf=(r,n=300)=>{let tR=.37,tV=.11,s=1,t=0,I=0;while(t<n){const m=Math.min(tR,tV);I+=s*(Math.min(m,n)-t);t=m;if(m===tR){tR+=1;s=1}else{tV+=1/r;s=-1}}return I/n};
function alg(){const tp=segv('#aT'),A=Pz('#aA',.5),D=clamp(Pz('#aD',50)/100,.05,.95),tr=clamp(Pz('#aR',.1),0,.6),M=Math.max(1,Math.round(Pz('#aM',1))),fR=Pz('#aF',100)*1e6;
 const avg=f=>A*mean(Array.from(algo(tp,f,D,tr))),kil0={x:0,o:PI/2,s:PI,p:0}[tp],el={x:p=>A*Math.sin(p),o:p=>{const q=((p%TAU)+TAU)%TAU;return A*(q<PI?2*q/PI-1:3-2*q/PI)},s:p=>{const q=((p%TAU)+TAU)%TAU;return A*(q/PI-1)},p:p=>Math.abs(p)<=TAU?A*p/TAU:NaN}[tp];
 // kilit noktası: ortalama sıfır, eğim artı
 let lk=kil0;if(tp==='o'){let a=0.02,b=PI-.02,y0=avg(a);for(let i=0;i<40;i++){const m=(a+b)/2;avg(m)<0?a=m:b=m}lk=(a+b)/2;if(Math.abs(avg(lk))>.02*A)lk=NaN}
 const d=tp==='x'?.04:.5,K=(avg(lk+d)-avg(lk-d))/(2*d),Kh={x:A,o:2*A/PI,s:A/PI,p:A/TAU}[tp],X=rng(-359,359,360);
 plot($('#algP1'),{x0:-360,x1:360,y0:-A*1.15,y1:A*1.15,xl:'φ_e (°)',yl:T('ortalama çıkış (V)','average output (V)'),lgl:1,s:[{x:X,y:X.map(v=>el(v*PI/180)),c:'s2d',l:T('ideal formül','ideal formula')},{x:X,y:X.map(v=>avg(v*PI/180)).map((v,i,a)=>i&&Math.abs(v-a[i-1])>.6*A?NaN:v),c:'s1',l:T('dalgadan','from waveform')}],h:[{v:0,c:'ref'}],v:[{v:deg(lk),c:'vm'}]});
 const R=logsp(.12,8,90),bl={p:srs=>pfdf(srs,tr),s:srf}[tp],fh=tp==='p'?r=>r<1?1-r/2:-(1-1/(2*r)):tp==='s'?r=>r<1?1-r:1/r-1:()=>0;
 plot($('#algP2'),{x0:.1,x1:10,xlog:1,xf:v=>''+v,y0:-A*1.15,y1:A*1.15,xl:'f_V / f_R',yl:T('ortalama çıkış (V)','average output (V)'),s:[{x:R,y:R.map(r=>A*fh(r)*(Math.abs(r-1)<1e-3?0:1)),c:'s2d',l:T('formül','formula')},{x:R,y:R.map(r=>bl?A*bl(r):0),c:'s1',l:T('kenar kenar','edge by edge')}],h:[{v:0,c:'ref'}]});
 const w=algo(tp,isFinite(lk)?lk:kil0,D,tr),har=k=>{let a=0,b=0;w.forEach((v,i)=>{const q=TAU*k*(i+.5)/w.length;a+=v*Math.cos(q);b+=v*Math.sin(q)});return 2*A*Math.hypot(a,b)/w.length},h1=har(1),h2=har(2),ar={x:90,o:90,s:180,p:360*(1-tr)}[tp];
 // şema: dalgalar
 let s='';const cz=(y,f,l)=>{let p='';for(let i=0;i<=240;i++){const v=f(2*TAU*i/240);p+=(i?'L':'M')+(48+i)+' '+(y-14*v).toFixed(1)}return `<path d="${p}"/>`+Z.t(8,y+4,l)},lf=isFinite(lk)?lk:kil0;s+=cz(34,a=>tp==='x'?Math.sin(a):sgn(a,.5),'R')+cz(84,a=>tp==='x'?Math.cos(a-lf):sgn(a-lf,D),'V')+cz(134,a=>w[Math.floor((((a/TAU)%1)+1)%1*w.length)%w.length],T('çıkış','out'))+Z.t(8,176,T('kilit noktasındaki dalgalar','waveforms at the lock point'),'cap');draw('#algSch',190,s);
 $('#algOut').innerHTML=kv(T('Kilit noktası','Lock point'),isFinite(lk)?fx(deg(lk),1)+'° · '+eng(deg(lk)/360/fR,'s'):'—')+kv2('K<sub>PD</sub>'+(M>1?' (÷'+M+')':''),{x:'A',o:'2A/π',s:'A/π',p:'A/2π'}[tp]+(M>1?'/M':'')+' = '+fx(Kh/M,3)+' V/rad',fx(K/M,3)+' V/rad')+kv(T('Doğrusal aralık','Linear range'),'± '+fx(ar*M,0)+'°')
  +kv(T('Kilitte f<sub>R</sub>\'deki dalgalanma','Ripple at f<sub>R</sub> in lock'),h1<1e-3*A?'0':fx(h1/A,3)+' A',h1>.1*A?'bad':'good')+kv(T('Kilitte 2f<sub>R</sub>\'deki dalgalanma','Ripple at 2f<sub>R</sub> in lock'),h2<1e-3*A?'0':fx(h2/A,3)+' A')+kv(T('Frekansın yönünü bilir mi?','Knows the frequency direction?'),tp==='p'?(tr<.5?T('evet, eşitliğe yakın ','yes, near equality ')+fx(.5-tr,2)+' A':T('hayır, sıfırlama çok uzun','no, reset too long')):tp==='s'?T('yalnız büyük farkta','only for a large difference'):T('hayır','no'),tp==='p'&&tr<.5?'good':tp==='s'?'':'bad')
  +(tp==='p'?kv(T('En yüksek f<sub>R</sub> = 1/2t<sub>d</sub>','Highest f<sub>R</sub> = 1/2t<sub>d</sub>'),tr>0?eng(fR/(2*tr),'Hz'):'∞'):'')}
seg('#aT',alg);on('aA aD aR aM aF',alg);

// ================================================================ 6. bölücü ve sayaç
const zinc=(N,cev)=>{const n=Math.floor(Math.log2(N)),b=[...Array(n)].map((_,i)=>N>>i&1),c=Array(n).fill(0),o=[],e=[];
 // hücre, kendinden sonrakilerin hepsi son sayımdayken ve biti 1 ise 3'e böler
 const izin=()=>{const r=[];let m=true;for(let k=n-1;k>=0;k--){r[k]=m;m=m&&c[k]===1+(b[k]&&m?1:0)}return r};
 for(let i=0;i<N*cev;i++){o.push(c[n-1]===0?1:0);const m=izin();let j=0;for(;j<n;j++){c[j]++;if(c[j]<2+(b[j]&&m[j]?1:0))break;c[j]=0}if(j===n)e.push(i+1)}return{n,b,o,e}};
function bol(){const N=clamp(Math.round(Pz('#bN',11)),4,255),fR=Pz('#bR',10)*1e6,fV=Pz('#bV',943)*1e6,B=clamp(Math.round(Pz('#bB',4)),1,14),z=zinc(N,4),per=z.e.map((v,i)=>v-(i?z.e[i-1]:0)),ok=per.every(v=>v===N),duty=mean(z.o.slice(0,N));
 const g=Math.min(N*2,64),st=(a,k,u)=>{const x=[],y=[];for(let i=0;i<g;i++){if(k){x.push(i,i+.5,i+.5,i+1);y.push(u+1,u+1,u,u)}else{x.push(i,i+1);y.push(u+a[i],u+a[i])}}return{x,y}},ck=st(null,1,1.5),out=st(z.o,0,0);
 plot($('#bolP1'),{x0:0,x1:g,y0:-.3,y1:3.4,xl:T('giriş çevrimi','input cycle'),yl:T('mantık düzeyi','logic level'),s:[{...ck,c:'s1',l:T('VCO','VCO')},{...out,c:'s2',l:'÷'+N}],v:[{v:N,c:'vm'}]});
 const r=rnd(11),olc=b=>{const w=2**b/fR,q=fR/2**b;let s=0,mx=0;for(let i=0;i<3000;i++){const f=fV*(1+.02*r()),p=r(),e=(Math.floor(f*w+p)-f*w)*q;s+=e*e;mx=Math.max(mx,Math.abs(e))}return[Math.sqrt(s/3000),mx]},X=rng(1,14,14),Y=X.map(olc),q=fR/2**B,me=Y[B-1];
 plot($('#bolP2'),{x0:1,x1:14,y0:Math.floor(Math.log10(fR/2**14)-.6),y1:Math.ceil(Math.log10(fR/2)),xl:'N₁ (bit)',yl:T('log₁₀ hata (Hz)','log₁₀ error (Hz)'),s:[{x:X,y:X.map(b=>Math.log10(fR/2**b)),c:'s2d',l:'f_R/2^N₁'},{x:X,y:Y.map(v=>Math.log10(v[1])),c:'s2',l:T('en büyük','largest')},{x:X,y:Y.map(v=>Math.log10(v[0])),c:'s1',l:T('etkin (rms)','rms')}],v:[{v:B+1e-6,c:'vm'}]});
 let s='';const nh=Math.min(z.n,4);for(let i=0;i<nh;i++){const x=22+i*66;s+=Z.box(x,44,46,34,'2/3')+Z.ar(x-16,56,x,56)+(i<nh-1?'':Z.ar(x+46,56,x+64,56))+Z.w([x+23,78],[x+23,98])+Z.t(x+10,114,'b'+sb(i)+' = '+z.b[i])+(i<nh-1?Z.ar(x+66,70,x+46,70):'')}
 s+=Z.t(8,30,'f'+sb('VCO'))+Z.t(8,148,'N = '+(2**z.n)+z.b.map((v,i)=>v?' + '+2**i:'').join('')+' = '+N)+Z.t(8,172,z.n+T(' hücre',' cells')+(z.n>4?T(' (ilk 4 çizildi)',' (first 4 drawn)'):''),'cap');draw('#bolSch',190,s);
 const nn=fV/fR*2**B;$('#bolOut').innerHTML=kv2(T('Bölme oranı','Division ratio'),'2ⁿ + Σbᵢ2ⁱ = '+N,(ok?''+N:per.join(', '))+T(' (4 çevrim)',' (4 cycles)'))+kv2(T('Görev oranı','Duty cycle'),'2ⁿ⁻¹/N = '+pct(2**(z.n-1)/N),pct(duty))+kv(T('Bölünmüş frekans','Divided frequency'),eng(fV/N,'Hz'))+kv(T('Ölçüm süresi 2^N₁/f<sub>R</sub>','Measurement time 2^N₁/f<sub>R</sub>'),eng(2**B/fR,'s'))
  +kv2(T('En büyük sayma hatası','Largest counting error'),'f<sub>R</sub>/2^N₁ = '+eng(q,'Hz'),eng(me[1],'Hz'))+kv2(T('Etkin hata','Rms error'),T('en çok ','at most ')+'/√6 = '+eng(q/Math.sqrt(6),'Hz'),eng(me[0],'Hz'))+kv(T('Sayaç en az','Counter needs at least'),Math.ceil(Math.log2(nn+1))+' bit')}
on('bN bR bV bB',bol);

// ================================================================ 7. döngü tasarımı
function tas(){const fR=Pz('#sR',10)*1e6,N=Pz('#sN',64),KV=Pz('#sK',1)*1e9,R=Pz('#sO',2)*1e3,fu=Pz('#sU',500)*1e3,PM=clamp(Pz('#sP',60),20,82),G=Math.max(.01,Pz('#sG',1)),hop=Pz('#sH',10)*1e6,d=tasar(fu,PM,R,KV,N),p={...d,I:d.I*G},u=ucg(p);
 const F=logsp(fu/300,fu*300,260),L=F.map(f=>Lp(p,f)),ph=L.map(q=>{const a=deg(carg(q));return a>0?a-360:a});
 plot($('#tasP1'),{x0:F[0],x1:F[259],xlog:1,y0:-100,y1:120,xl:T('frekans (Hz)','frequency (Hz)'),yl:'|L| (dB)',y2:{y0:-190,y1:-80,l:T('faz (°)','phase (°)')},s:[{x:F,y:cl(L.map(q=>db(cabs(q))),-100,120),c:'s1',l:'|L|'},{x:F,y:ph,c:'s2',l:T('faz','phase'),ax:2}],h:[{v:0,c:'ref'}],v:[{v:u.f,c:'vm'},{v:d.fz,c:'vz'},{v:d.fp,c:'vz'}]});
 // normalize: zaman ωu cinsinden
 const x=Math.sqrt(1+d.kc),wz=1/x,wp=x,k=G*x,S=tfsim([k*wz,k],[k*wz,k,wp],70,14000),t=S.t.map(v=>v/(TAU*fu)*1e6),ov=Math.max(...S.y)-1,ts=e=>settle(t,S.y,1,e),z=[.01,.001,.0001].map(ts),te=Math.min(t[14000],Math.max(ts(.001)*1.3||0,6/(fu)*1e6*.4)||t[14000]);
 plot($('#tasP2'),{x0:0,x1:te,y0:0,y1:hop/1e6*Math.max(1.15,1+ov*1.15),xl:T('zaman (µs)','time (µs)'),yl:T('frekans atlaması (MHz)','frequency hop (MHz)'),s:[{x:thin(t.filter(v=>v<=te)),y:thin(S.y.filter((_,i)=>t[i]<=te)).map(v=>v*hop/1e6),c:'s1'}],h:[{v:hop/1e6,c:'vm'}]});
 let s=Z.box(14,40,50,34,'PFD')+Z.ar(0,57,14,57)+Z.w([64,57],[78,57])+Z.box(78,40,40,34,'CP')+Z.w([118,57],[222,57])+Z.dot(142,57)+Z.rv(142,57,44,'R')+Z.cv(142,101,34,'C'+sb('1'))+Z.gnd(142,135)+Z.dot(192,57)+Z.cv(192,57,50,'C'+sb('2'))+Z.gnd(192,107)+Z.box(222,40,44,34,'VCO')+Z.ar(266,57,298,57)+Z.dot(282,57)+Z.w([282,57],[282,166],[96,166])+Z.box(52,151,44,30,'÷N')+Z.w([52,166],[39,166])+Z.ar(39,166,39,74)+Z.t(4,28,'f'+sb('R')+' = '+eng(fR,'Hz'));draw('#tasSch',190,s);
 const tk=settle(t,S.y,1,1e3/hop);
 $('#tasOut').innerHTML=kv('K<sub>c</sub> = C₁/C₂',fx(d.kc,1))+kv('C₁ · C₂',eng(d.C1,'F')+' · '+eng(d.C2,'F'))+kv('I<sub>CP</sub> = (ω<sub>u</sub>N/K<sub>VCO</sub>R)(1 + C₂/C₁)',eng(d.I,'A'))+kv(T('Sıfır · kutup','Zero · pole'),eng(d.fz,'Hz')+' · '+eng(d.fp,'Hz'))+kv2(T('Birim kazanç frekansı','Unity-gain frequency'),T('istenen ','wanted ')+eng(fu,'Hz'),eng(u.f,'Hz'))+kv2(T('Faz payı','Phase margin'),T('istenen ','wanted ')+fx(PM,0)+'°',fx(u.pm,1)+'°',u.pm<45?'bad':'')
  +kv(T('Aşım','Overshoot'),pct(ov))+kv(T('Oturma %1 · %0,1 · %0,01','Settling 1% · 0.1% · 0.01%'),z.map(v=>isFinite(v)?fx(v,2):'—').join(' · ')+' µs')+kv(T('1 kHz hataya kalan süre','Time to a 1 kHz error'),isFinite(tk)?eng(tk*1e-6,'s'):'—')+kv(T('Darbede dirençteki sıçrama I·R','Pulse step on the resistor I·R'),eng(p.I*R,'V'))+kv('f<sub>R</sub>/f<sub>u</sub>',fx(fR/u.f,1),fR/u.f<10?'bad':'good')}
on('sR sN sK sO sU sP sG sH',tas);

// ================================================================ 8. örnekleme
const orS=(PM,r)=>{const q=Math.tan(PM*PI/180),x=q+Math.sqrt(1+q*q),wz=TAU/x,wp=TAU*x,k=TAU*wz,T=1/r,c=1/wp-1/wz;return{T,a:Math.exp(-wp*T),c,k,x,B:[-c,1,1],C:[k,0,k*c]}};
const orKar=o=>{const {T,a,B,C}=o,b=[B[0]*T,B[1]*T,B[2]*T];const M=[[1-b[0]*C[0],0,-b[0]*C[2]],[-b[1]*C[0],1,-b[1]*C[2]],[-b[2]*C[0],0,1-b[2]*C[2]]],A=[[1,T,0],[0,1,0],[0,0,a]];const X=A.map(r=>[0,1,2].map(j=>r[0]*M[0][j]+r[1]*M[1][j]+r[2]*M[2][j]));
 const tr=X[0][0]+X[1][1]+X[2][2],m=X[0][0]*X[1][1]-X[0][1]*X[1][0]+X[0][0]*X[2][2]-X[0][2]*X[2][0]+X[1][1]*X[2][2]-X[1][2]*X[2][1],d=X[0][0]*(X[1][1]*X[2][2]-X[1][2]*X[2][1])-X[0][1]*(X[1][0]*X[2][2]-X[1][2]*X[2][0])+X[0][2]*(X[1][0]*X[2][1]-X[1][1]*X[2][0]);return[-d,m,-tr]};
const jury=([a0,a1,a2])=>Math.abs(a0)<1&&1+a2+a1+a0>0&&1-a2+a1-a0>0&&Math.abs(a0*a0-1)>Math.abs(a0*a2-a1);
const orL=(o,f)=>{const z=cexp([0,TAU*f*o.T]),i1=cinv(csub(z,[1,0])),i3=cinv(csub(z,[o.a,0]));/* C(zI−A)^{-1}AB·T */const {T,a,B,C}=o,v=[B[0]+T*B[1],B[1],a*B[2]],x1=cadd(cs(i1,v[0]),cs(cmul(i1,i1),T*v[1])),x3=cs(i3,v[2]);return cs(cadd(cs(x1,C[0]),cs(x3,C[2])),T)};
const orPM=(PM,r)=>{const o=orS(PM,r),f1=r/2*.9999;let lo=.2,hi=NaN,g=cabs(orL(o,lo));for(let f=.2;f<f1;f+=Math.min(.02,r/200)){if(cabs(orL(o,f))<1){hi=f;break}lo=f}if(!isFinite(hi))return NaN;for(let i=0;i<25;i++){const m=(lo+hi)/2;cabs(orL(o,m))>1?lo=m:hi=m}let p=deg(carg(orL(o,lo)));if(p>0)p-=360;return 180+p};
function orn(){const r=Math.max(2.2,Pz('#oR',8)),PM=clamp(Pz('#oP',60),20,80),o=orS(PM,r),st=jury(orKar(o)),x=o.x,k=x,S=tfsim([k/x,k],[k/x,k,x],TAU*5,4000);let a=1.5,b=30;for(let i=0;i<50;i++){const m=(a+b)/2;jury(orKar(orS(PM,m)))?b=m:a=m}
 const q=[0,0,0],Y=[],X=[],n=Math.ceil(5*r);for(let i=0;i<=n;i++){const y=o.C[0]*q[0]+o.C[2]*q[2];X.push(i*o.T);Y.push(y);const e=1-y;const w=q.map((v,j)=>v+o.T*o.B[j]*e);q[0]=w[0]+o.T*w[1];q[1]=w[1];q[2]=o.a*w[2]}
 const sx=[],sy=[];X.forEach((v,i)=>{sx.push(v,v+o.T);sy.push(Y[i],Y[i])});const ov=Math.max(...Y)-1,oc=Math.max(...S.y)-1;
 plot($('#ornP1'),{x0:0,x1:5,y0:Math.min(0,st?0:-.5),y1:st?Math.max(1.4,(1+ov)*1.08):3,xl:T('zaman (1/f_u)','time (1/f_u)'),yl:T('faz basamağı yanıtı','phase step response'),s:[{x:thin(S.t.map(v=>v/TAU)),y:thin(S.y),c:'s2d',l:T('sürekli model','continuous model')},{x:sx.filter(v=>v<=5),y:cl(sy.filter((_,i)=>sx[i]<=5),st?-1:-.5,3),c:'s1',l:T('örneklenmiş döngü','sampled loop')}],h:[{v:1,c:'ref'}]});
 const R=rng(Math.max(2.4,b+.02),30,110),Q=R.map(v=>orPM(PM,v));plot($('#ornP2'),{x0:2,x1:30,y0:0,y1:PM*1.15,xl:'f_R / f_u',yl:T('gerçek faz payı (°)','real phase margin (°)'),s:[{x:R,y:Q,c:'s1',l:T('örneklenmiş','sampled')},{x:R,y:R.map(v=>Math.max(0,PM-180/v)),c:'s2d',l:T('yarım periyot gecikme','half-period delay')}],h:[{v:PM,c:'ref'}],v:[{v:r,c:'vm'},{v:b,c:'vz'},{v:10,c:'vz'}]});
 let s='';const cz=(y,f)=>{let p='';for(let i=0;i<=230;i++)p+=(i?'L':'M')+(40+i)+' '+(y-34*f(i/230*6)).toFixed(1);return`<path d="${p}"/>`},fn=t=>.5+.45*Math.sin(t*1.1-.6);s+=cz(74,fn);let p='';for(let i=0;i<6;i++){const y=134-34*(fn(i)-.5)-17;p+=(i?'L':'M')+(40+i*230/6)+' '+y+'H'+(40+(i+1)*230/6)}s+=`<path d="${p}"/>`+[0,1,2,3,4,5].map(i=>`<line x1="${40+i*230/6}" x2="${40+i*230/6}" y1="30" y2="146" stroke-dasharray="3 4"/><circle class="dot" cx="${40+i*230/6}" cy="${74-34*fn(i)}" r="2.8"/>`).join('')+Z.t(8,24,T('faz hatası: her T_R\'de bir ölçüm','phase error: one sample per T_R'),'cap')+Z.t(8,172,'f'+sb('u')+' = f'+sb('R')+'/'+fx(r,1));draw('#ornSch',190,s);
 const pm=orPM(PM,r),K=TAU/r;$('#ornOut').innerHTML=kv2(T('Gerçek faz payı','Real phase margin'),PM+'° − 180°/r = '+fx(PM-180/r,1)+'°',st?fx(pm,1)+'°':T('kararsız','unstable'),'')+kv(T('Örneklemenin götürdüğü','Lost to sampling'),st?fx(PM-pm,1)+'°':'—',st&&PM-pm<8?'good':'bad')+kv(T('Aşım: sürekli · örneklenmiş','Overshoot: continuous · sampled'),pct(oc)+' · '+(st?pct(ov):'∞'))+kv(T('Kararlılık sınırı f<sub>R</sub>/f<sub>u</sub>','Stability limit f<sub>R</sub>/f<sub>u</sub>'),fx(b,2),r<b*1.3?'bad':'')+kv(T('Durum','State'),st?(r>=10?T('kural (10) sağlanıyor','the rule of 10 is met'):T('kararlı ama 10 kuralının altında','stable but below the rule of 10')):T('kararsız','unstable'),st&&r>=10?'good':'bad')
  +kv(T('Bir çevrimde kalan hata: V geç · V erken','Error left after one cycle: V late · V early'),fx(1/(1+K),3)+' · '+fx(1-K,3))}
on('oR oP',orn);

// ================================================================ 9. ölü bölge
const gez=(z,K,s,n,sd,iz)=>{const g=gauss(sd);let e=0,u=0,a=0,m=0;const o=[];for(let i=0;i<n;i++){const x=Math.abs(e)>z?e:0;u+=K*K/16*x;e+=s*g()-K*x-u;if(i>n/30){a+=e*e;m++}if(iz&&i>2000&&i<5000)o.push(e)}return iz?o:Math.sqrt(a/m)};
function olu(){const z=Math.max(0,Pz('#uZ',20)),fR=Pz('#uF',100)*1e6,fu=Pz('#uU',2)*1e6,s=Pz('#uS',1),to=Pz('#uT',.5)*1e-9,K=Math.min(1.2,TAU*fu/fR),r=mean([1,2,3].map(q=>gez(z,K,s,40000,q))),r0=gez(0,K,s,40000,1),hl=s/Math.sqrt(2*K),A=gez(z,K,s,5000,4,1),B=gez(0,K,s,5000,4,1),X=rng(0,2999,2999).map(i=>i/fR*1e6),y=Math.max(...A.map(Math.abs),4*r0)*1.2;
 plot($('#oluP1'),{x0:0,x1:X[2998],y0:-y,y1:y,xl:T('zaman (µs)','time (µs)'),yl:T('faz hatası (ps)','phase error (ps)'),s:[{x:thin(X,900),y:thin(A,900),c:'s2',l:T('ölü bölgeyle','with dead zone')},{x:thin(X,900),y:thin(B,900),c:'s1',l:T('ölü bölgesiz','without')}],h:z?[{v:z,c:'vm'},{v:-z,c:'vm'}]:[]});
 const zm=Math.max(50,z*1.5),Q=rng(0,zm,11),M=Q.map(q=>mean([5,6].map(k=>gez(q,K,s,20000,k)))),hf=q=>Math.sqrt(hl*hl+q*q/3);
 plot($('#oluP2'),{x0:0,x1:zm,y0:0,y1:hf(zm)*1.25,xl:T('ölü bölge ± (ps)','dead zone ± (ps)'),yl:T('etkin titreme (ps)','rms jitter (ps)'),lgl:1,s:[{x:Q,y:M,c:'s1',l:T('benzetim','simulation')},{x:rng(0,zm,60),y:rng(0,zm,60).map(hf),c:'s2d',l:'√(σ² + z²/3)'}],v:[{v:z,c:'vm'}]});
 // kapılanmış beyaz gürültü: periyot ortalamasının gücü
 const TR=1/fR,D=clamp(to/TR,0,1),m=200,k=Math.max(1,Math.round(D*m)),g=gauss(9);let a=0,b=0;for(let i=0;i<4000;i++){let q=0,w=0;for(let j=0;j<m;j++){const v=g();w+=v;if(j<k)q+=v}a+=q*q;b+=w*w}
 let sc=`<path d="M20 96H280M150 20V172"/><path class="ln2" d="M40 160L${150-Math.min(60,z*.8)} 96H${150+Math.min(60,z*.8)}L260 32"/>`+Z.t(158,30,T('ortalama akım','average current'))+Z.t(236,114,T('hata','error'))+Z.t(20,184,'±'+fx(z,1)+' ps','ttl');draw('#oluSch',190,sc);
 $('#oluOut').innerHTML=kv2(T('Ölü bölgesiz titreme','Jitter without dead zone'),'σ/√(2K) = '+fx(hl,2)+' ps',fx(r0,2)+' ps')+kv2(T('Ölü bölgeyle titreme','Jitter with dead zone'),'√(σ² + z²/3) = '+fx(hf(z),1)+' ps',fx(r,1)+' ps',r>2*r0?'bad':'')+kv(T('Ölü bölge faz olarak','Dead zone as phase'),'± '+fx(z*1e-12*fR*360,2)+'°')+kv2(T('Pompa gürültüsünün içeri giren payı','Share of pump noise let in'),'t<sub>ov</sub>/T<sub>R</sub> = '+pct(D,2),pct(a/b,2))+kv(T('Örtüşmenin en yüksek f<sub>R</sub> sınırı','Highest f<sub>R</sub> allowed by the overlap'),'1/2t<sub>ov</sub> = '+eng(1/(2*to),'Hz'))}
on('uZ uF uU uS uT',olu);

// ================================================================ 10. referans çıkıntısı
function cik(){const fR=Pz('#cF',25)*1e6,N=Pz('#cN',40),KV=Pz('#cK',300)*1e6,I=Pz('#cI',100)*1e-6,R=Pz('#cR',8.4)*1e3,C1=Pz('#c1',76)*1e-12,C2=Math.max(0,Pz('#c2',4.7)*1e-12),IL=Pz('#cL',10)*1e-9,e=Pz('#cE',5)/100,dt=Pz('#cD',20)*1e-12,to=Pz('#cO',250)*1e-12,TR=1/fR,p={R,C1,C2,N,KV,I};
 const har=(d,m)=>{const w=TAU*m*fR;let s=[0,0];for(const [a,b,i] of d){const q=csub(cexp([0,-w*a]),cexp([0,-w*(a+b)]));s=cadd(s,cs(cmul(q,[0,-1]),i/w))}return cs(s,2/TR)},sp=(d,m,q=p)=>20*Math.log10(KV*cabs(har(d,m))*cabs(Zf(q,m*fR))/(2*m*fR)),bt=e*to;
 const dl=[[0,IL*TR/I,I]],de=[[0,bt,-I],[bt,to,e*I]],dd=[[0,dt,-I],[to,dt,I]],Zr=cabs(Zf(p,fR)),d2=x=>20*Math.log10(KV*x*Zr/(2*fR)),hl=d2(2*IL),he=d2(2*I*bt/TR*TAU*fR*(bt+to)/2),hd=d2(2*I*dt/TR*TAU*fR*to);
 const M=rng(1,8,8),A=M.map(m=>sp(dl,m)),B=M.map(m=>sp(de,m)),C=M.map(m=>sp(dd,m)),al=[...A,...B,...C].filter(isFinite),y1=Math.ceil(Math.max(...al,-90)/10)*10+10,y0=Math.floor(Math.min(...al)/10)*10;
 plot($('#cikP1'),{x0:1,x1:8,y0:Math.max(y0,y1-110),y1,xl:'m (m·f_R)',yl:T('çıkıntı (dBc)','spur (dBc)'),s:[{x:M,y:A,c:'s2',l:T('sızıntı','leakage')},{x:M,y:C,c:'s1',l:T('gecikme farkı','delay mismatch')},{x:M,y:B,c:'s3',l:T('akım farkı','current mismatch')}]});
 const X=logsp(C1/300,C1/2.5,50),top=c=>10*Math.log10([dl,de,dd].reduce((s,d)=>{const v=sp(d,1,{...p,C2:c});return s+(isFinite(v)?10**(v/10):0)},0)),t0=top(C2),u=ucg(p),Y=X.map(top),yy=Math.ceil(Math.max(...Y)/10)*10;
 plot($('#cikP2'),{x0:X[0]*1e12,x1:X[49]*1e12,xlog:1,xf:v=>fx(v,v<1?1:0),y0:yy-50,y1:yy,xl:'C₂ (pF)',yl:T('toplam çıkıntı (dBc)','total spur (dBc)'),y2:{y0:0,y1:90,l:T('faz payı (°)','phase margin (°)')},s:[{x:X.map(v=>v*1e12),y:Y,c:'s1',l:T('çıkıntı','spur')},{x:X.map(v=>v*1e12),y:X.map(c=>ucg({...p,C2:c}).pm),c:'s2',l:T('faz payı','phase margin'),ax:2}],v:[{v:C2*1e12,c:'vm'}]});
 const bl=(x,w,h,y)=>`<path class="fil" d="M${x} ${y}V${y-h}H${x+w}V${y}Z"/>`,ln=(y,l)=>`<path d="M20 ${y}H282"/>`+Z.t(20,y-26,l,'cap');draw('#cikSch',190,ln(48,T('sızıntı: tek darbe','leakage: single pulse'))+bl(170,8,24,48)+`<path d="M178 52H282M20 52H170" stroke-dasharray="3 4"/>`+ln(108,T('akım farkı: eşit alan','current mismatch: equal area'))+bl(170,8,-24,108)+bl(178,60,4,108)+ln(162,T('gecikme farkı: iki uç','delay mismatch: both ends'))+bl(170,8,-20,162)+bl(236,8,20,162));
 $('#cikOut').innerHTML=kv2(T('Sızıntı','Leakage'),'2I<sub>L</sub> → '+fx(hl,1)+' dBc',fx(A[0],1)+' dBc')+kv2(T('Akım farkı','Current mismatch'),T('iki darbe: ','two pulses: ')+fx(he,1)+' dBc',fx(B[0],1)+' dBc')+kv(T('… yalnız ilk darbe sayılsa','… counting only the first pulse'),fx(sp([de[0]],1),1)+' dBc')+kv2(T('Gecikme farkı','Delay mismatch'),fx(hd,1)+' dBc',fx(C[0],1)+' dBc')+kv(T('Toplam (güç)','Total (power)'),fx(t0,1)+' dBc',t0>-70?'bad':'good')
  +kv(T('Kilitteki kayma: sızıntı · akım farkı','Offset in lock: leakage · mismatch'),eng(IL*TR/I,'s')+' · '+eng(bt,'s'))+kv('|Z(f<sub>R</sub>)|',eng(Zr,'Ω')+' (R: '+eng(R,'Ω')+')')+kv(T('Bant · faz payı','Bandwidth · phase margin'),eng(u.f,'Hz')+' · '+fx(u.pm,1)+'°',u.pm<45?'bad':'')}
on('cF cN cK cI cR c1 c2 cL cE cD cO',cik);

// ================================================================ 11. gürültü bütçesi
const GL=()=>({ref:T('Referans','Reference'),cp:T('Yük pompası','Charge pump'),R:T('Direnç','Resistor'),vco:'VCO',div:T('Bölücü','Divider')});
function gur(){const fR=Pz('#gF',40)*1e6,N=Pz('#gN',64),KV=Pz('#gK',1)*1e9,R=Pz('#gO',2)*1e3,fu=Pz('#gU',1)*1e6,PM=clamp(Pz('#gP',60),20,82),o={fR,Lr:Pz('#gR',-148),Ld:Pz('#gD',-155),Lv:Pz('#gV',-112),fc:Pz('#gC',200)*1e3,tov:Pz('#gT',.5)*1e-9},mk=f=>({...tasar(f,PM,R,KV,N),...o}),q=mk(fu),s=sig(q,900),w0=TAU*N*fR,l=GL();
 const F=logsp(3e3,fR/2,240),D=F.map(f=>cik1(q,f)),dB=v=>p10(v/2),tt=D.map(d=>dB(GK.reduce((a,k)=>a+d[k],0))),y1=Math.ceil(Math.max(...tt)/10)*10+10;
 plot($('#gurP1'),{x0:3e3,x1:fR/2,xlog:1,y0:y1-60,y1,xl:T('kayma frekansı (Hz)','offset frequency (Hz)'),yl:'𝓛 (dBc/Hz)',s:[{x:F,y:cl(tt,y1-60,y1),c:'s1',l:T('toplam','total')},{x:F,y:cl(D.map(d=>dB(d.vco)),y1-60,y1),c:'s2',l:'VCO'},{x:F,y:cl(D.map(d=>dB(d.R)),y1-60,y1),c:'s2d',l:l.R},{x:F,y:cl(D.map(d=>dB(d.ref+d.div)),y1-60,y1),c:'s3',l:T('ref. + bölücü','ref. + divider')},{x:F,y:cl(D.map(d=>dB(d.cp)),y1-60,y1),c:'s1d',l:l.cp}],v:[{v:fu,c:'vm'}]});
 const X=logsp(fR/800,fR/8,26),Y=X.map(f=>sig(mk(f),160));let bi=0;Y.forEach((v,i)=>{if(v.top<Y[bi].top)bi=i});let a=X[Math.max(0,bi-1)],b=X[Math.min(25,bi+1)];for(let i=0;i<16;i++){const m1=a*(b/a)**.38,m2=a*(b/a)**.62;sig(mk(m1),160).top<sig(mk(m2),160).top?b=m2:a=m1}const fb=Math.sqrt(a*b),sb1=sig(mk(fb),600).top;
 const m=Math.min(...Y.map(v=>v.top))*1e15;plot($('#gurP2'),{x0:X[0],x1:X[25],xlog:1,y0:0,y1:m*3,xl:'f_u (Hz)',yl:T('titreme (fs)','jitter (fs)'),s:[{x:X,y:cl(Y.map(v=>v.top*1e15),0,m*3),c:'s1',l:T('toplam','total')},{x:X,y:cl(Y.map(v=>Math.hypot(v.R,v.vco)*1e15),0,m*3),c:'s2',l:T('direnç + VCO','resistor + VCO')},{x:X,y:cl(Y.map(v=>Math.hypot(v.ref,v.div)*1e15),0,m*3),c:'s3',l:T('ref. + bölücü','ref. + divider')}],v:[{v:fu,c:'vm'},{v:fb,c:'vz'}]});
 const S=kay(q,1e6),lp=fu*PI/2,hp=PI/(2*fu),h={ref:S.ref*N*N*lp,div:S.div*N*N*lp,cp:S.cp*(TAU*N/q.I)**2*lp,R:S.R*KV*KV*hp,vco:2*10**(o.Lv/10)*1e12*hp},ht=Math.sqrt(GK.reduce((z,k)=>z+h[k],0))/w0;
 draw('#gurSch',190,dng('PFD','CP + Z','VCO','÷N')+GK.map((k,i)=>`<circle class="dot" cx="${[16,88,129,205,190][i]}" cy="${[62,62,78,46,124][i]}" r="4"/>`).join('')+Z.t(8,166,T('noktalar: gürültünün girdiği yerler','dots: where noise enters'),'cap'));
 $('#gurOut').innerHTML=['R','vco','ref','cp','div'].map(k=>kv2(l[k],fx(Math.sqrt(h[k])/w0*1e15,0)+' fs',fx(s[k]*1e15,0)+' fs · '+pct((s[k]/s.top)**2,0))).join('')+kv2(T('Toplam','Total'),fx(ht*1e15,0)+' fs',fx(s.top*1e15,0)+' fs')+kv(T('En iyi bant','Best bandwidth'),eng(fb,'Hz')+' → '+fx(sb1*1e15,0)+' fs',Math.abs(s.top/sb1-1)<.06?'good':'')+kv('I<sub>CP</sub> · C₁ · C₂',eng(q.I,'A')+' · '+eng(q.C1,'F')+' · '+eng(q.C2,'F'))
  +kv2(T('Direncin V<sub>c</sub>\'deki gürültüsü','Resistor noise on V<sub>c</sub>'),'√(kT·C₁/C₂(C₁+C₂)) = '+eng(Math.sqrt(KT*q.C1/q.C2/(q.C1+q.C2)),'V'),(()=>{const f=logsp(10,1e11,3000),d=q.C1+q.C2;return eng(Math.sqrt(trap(f,f.map(x=>4*KT*R*(q.C1/d)**2/(1+(TAU*x*R*q.C1*q.C2/d)**2)))),'V')})())}
on('gF gN gK gO gU gP gR gD gV gC gT',gur);

// ================================================================ 12. N aralığı
function ara(){const fR=Pz('#rF',40)*1e6,N0=Math.max(1,Pz('#rT',32)),N=Math.max(1,Pz('#rN',16)),fu=Pz('#rU',1)*1e6,Lv=Pz('#rV',-118),y=segv('#rY'),o={fR,Lr:-148,Ld:-155,fc:2e5,tov:.5e-9},kur=(n,yo)=>{const p={...tasar(fu,60,2e3,1e9,N0),...o},x=n/N0;if(yo==='i')p.I*=x;if(yo==='r'){p.R*=x;p.C1/=x;p.C2/=x}if(yo==='k')p.KV*=x;p.N=n;p.Lv=Lv+20*Math.log10(x);return p};
 const p0=kur(N0,'0'),p=kur(N,y),p1=kur(N,'0'),s=sig(p,900),s0=sig(p0,900),u=ucg(p),Y={0:T('yok','none'),i:'I_CP',r:'R, C',k:'K_VCO'},a=Math.min(N,N0)*.8,b=Math.max(N,N0)*1.1,X=rng(a,b,18),ys=['0','i','r','k'].map(q=>X.map(n=>sig(kur(n,q),160).top*1e15)),m=Math.max(...ys.flat());
 plot($('#araP1'),{x0:a*fR/1e6,x1:b*fR/1e6,y0:0,y1:m*1.15,xl:T('çıkış frekansı (MHz)','output frequency (MHz)'),yl:T('titreme (fs)','jitter (fs)'),s:ys.map((v,i)=>({x:X.map(n=>n*fR/1e6),y:v,c:['s3','s2','s2d','s1'][i],l:[Y[0],Y.i,Y.r,Y.k][i]})),v:[{v:N*fR/1e6,c:'vm'}]});
 const F=logsp(fu/50,fu*50,200),G=q=>cl(F.map(f=>db(cabs(Lp(q,f)))),-60,80);plot($('#araP2'),{x0:fu/50,x1:fu*50,xlog:1,y0:-60,y1:80,xl:T('frekans (Hz)','frequency (Hz)'),yl:'|L| (dB)',s:[{x:F,y:G(p0),c:'s3',l:'N = '+fx(N0,0)},{x:F,y:G(p1),c:'s2',l:'N = '+fx(N,0)+T(', telafisiz',', uncompensated')},{x:F,y:G(p),c:'s1d',l:T('seçilen','selected')}],h:[{v:0,c:'ref'}],v:[{v:u.f,c:'vm'}]});
 draw('#araSch',190,dng('PFD','CP + RC','VCO','÷'+fx(N,0),T('Tasarım: N = ','Design: N = ')+fx(N0,0)+' · '+T('telafi: ','compensation: ')+({0:Y[0],i:'I'+sb('CP'),r:'R, C',k:'K'+sb('VCO')}[y])));
 const l=GL(),al=['0','i','r','k'].map(q=>[q,sig(kur(N,q),500).top]),bs=al.reduce((z,v)=>v[1]<z[1]?v:z);
 $('#araOut').innerHTML=kv2(T('Bant','Bandwidth'),T('tasarım ','design ')+eng(fu,'Hz'),eng(u.f,'Hz'),'')+kv2(T('Faz payı','Phase margin'),T('tasarım 60°','design 60°'),fx(u.pm,1)+'°')+kv(T('Titreme (tasarım N\'de)','Jitter (at design N)'),fx(s0.top*1e15,0)+' fs')+kv(T('Titreme (çalışılan N\'de)','Jitter (at operating N)'),fx(s.top*1e15,0)+' fs',s.top>1.2*s0.top?'bad':'good')+kv(T('… dirençten · pompadan · VCO\'dan','… resistor · pump · VCO'),[s.R,s.cp,s.vco].map(v=>fx(v*1e15,0)).join(' · ')+' fs')
  +kv(T('Dört yol: yok · I<sub>CP</sub> · R,C · K<sub>VCO</sub>','Four paths: none · I<sub>CP</sub> · R,C · K<sub>VCO</sub>'),al.map(v=>fx(v[1]*1e15,0)).join(' · ')+' fs')+kv(T('En temizi','Cleanest'),({0:Y[0],i:'I<sub>CP</sub>',r:'R, C',k:'K<sub>VCO</sub>'})[bs[0]],'good')+kv('I<sub>CP</sub> · R · C₁',eng(p.I,'A')+' · '+eng(p.R,'Ω')+' · '+eng(p.C1,'F'))}
seg('#rY',ara);on('rF rT rN rU rV',ara);

// ================================================================ 13. halka osilatör
const halka=q=>{const {n,V,C,b,vt,I0}=q,lm=.1,Is=b/2*(V-vt)**2,I=I0>0?Math.min(I0,Is):Is,td=.75*C*V/I,dt=td/160,K=Math.min(90000,Math.round(2*n*td*13/dt)),x=new Float64Array(n),y=new Float64Array(n),Y=[...Array(Math.min(3,n))].map(()=>new Float64Array(K));for(let i=1;i<n;i+=2)x[i]=V;x[0]+=1e-3*V;let ia=0;
 for(let k=0;k<K;k++){let s=0;for(let i=0;i<n;i++){const v=x[(i+n-1)%n];let u=idm(V-v,V-x[i],b,vt,lm),d=idm(v,x[i],b,vt,lm);if(I0>0){u=Math.min(u,I0);d=Math.min(d,I0)}y[i]=x[i]+dt/C*(u-d);s+=u}x.set(y);if(k>K*.5)ia+=s;for(let i=0;i<Y.length;i++)Y[i][k]=x[i]}
 const f=V>vt&&ptp(Y[0].subarray(Math.floor(K*.7)))>.3*V?gecis(i=>i*dt,Y[0],V/2):0;return{f,Y,dt,K,I:ia/(K*.5)}};
function hal(){const n=clamp(Math.round(Pz('#hN',3)),2,9),V=Pz('#hV',1.8),C=Pz('#hC',10)*1e-15,b=Pz('#hB',500)*1e-6,vt=Pz('#hT',.45),I0=Math.max(0,Pz('#hI',0))*1e-6,fo=Pz('#hO',1)*1e6,q={n,V,C,b,vt,I0},r=halka(q),f=r.f,Is=b/2*Math.max(0,V-vt)**2,I=I0>0?Math.min(I0,Is):Is,fh=I/(n*C*V),dv=.01*V,kv0=f?(halka({...q,V:V+dv}).f-halka({...q,V:V-dv}).f)/(2*dv):0;
 const T0_=f?2.5/f:r.K*r.dt,a=f?Math.max(0,r.K-Math.round(T0_/r.dt)):0,ix=[...Array(r.K-a)].map((_,i)=>i),t=thin(ix).map(i=>i*r.dt*1e12);
 plot($('#halP1'),{x0:0,x1:Math.max(1e-3,(r.K-a)*r.dt*1e12),y0:-.05*V,y1:V*1.1,xl:T('zaman (ps)','time (ps)'),yl:'V',s:r.Y.map((y,i)=>({x:t,y:thin(Array.from(y.subarray(a))),c:['s1','s2','s3'][i],l:'ABC'[i]}))});
 const X=rng(vt+.25,Math.max(V*1.15,vt+.8),9),W=X.map(v=>halka({...q,V:v}).f/1e9);
 plot($('#halP2'),{x0:X[0],x1:X[8],y0:0,y1:Math.max(...W,.1)*1.2,xl:T('besleme (V)','supply (V)'),yl:T('frekans (GHz)','frequency (GHz)'),lgl:1,s:[{x:X,y:W,c:'s1',l:T('benzetim','simulation')}],v:[{v:V,c:'vm'}]});
 const gm=2*b*(V/2-vt)*(1+.05*V),gd=b*(V/2-vt)**2*.1,Ln=f?p10(2*KT/r.I*((4/3)/(V-vt)+1/V)*(f/fo)**2):NaN;
 let s='';const m=Math.min(n,4),dx=60;for(let i=0;i<m;i++){const x=34+i*dx;s+=inv(x,60)+Z.w([x+28,60],[x+dx,60])+Z.dot(x+42,60)+(i===0?Z.cv(x+42,60,40,'C')+Z.gnd(x+42,100):'')}s+=Z.w([34+m*dx,60],[34+m*dx,146],[18,146],[18,60],[34,60])+Z.t(8,24,n+T(' evirici',' inverters')+(n>4?T(' (4 çizildi)',' (4 drawn)'):''),'ttl')+Z.t(8,178,I0>0?T('akım sınırlı','current limited'):'V'+sb('DD')+T(' ile ayarlanır',' tunes it'),'cap');draw('#halSch',190,s);
 $('#halOut').innerHTML=(f?'':kv(T('Durum','State'),n%2?T('salınım yok','no oscillation'):T('çift sayı: kilitlendi','even count: latched'),'bad'))+kv2(T('Frekans','Frequency'),'I/(N·C·V<sub>DD</sub>) = '+eng(fh,'Hz'),f?eng(f,'Hz'):'0')+kv(T('Evirici gecikmesi 1/(2Nf)','Inverter delay 1/(2Nf)'),f?eng(1/(2*n*f),'s'):'—')+kv2(T('Güç','Power'),'N·C·V²·f = '+eng(n*C*V*V*f,'W'),eng(r.I*V,'W'))+kv(T('Besleme duyarlılığı','Supply sensitivity'),f?fx(kv0/1e9,2)+' GHz/V · 1 mV → '+eng(kv0*1e-3,'Hz'):'—')
  +kv(T('Denge noktasındaki kazanç','Gain at the balance point'),V/2>vt?fx(gm/gd,0)+T(' (en az ',' (at least ')+fx(n%2?1/Math.cos(PI/n):NaN,2)+')':T('eşiğin altında','below threshold'))+kv(T('Faz gürültüsü, ','Phase noise, ')+eng(fo,'Hz')+T(' (formül)',' (formula)'),f?fx(Ln,1)+' dBc/Hz':'—')}
on('hN hV hC hB hT hI hO',hal);

// ================================================================ 14. gecikme hücresi
const dhal=(Ib,R,C,b,n)=>{const tau=R*C,dt=tau/80,vm=Math.sqrt(2*Ib/b),K=Math.round(n*3.2*tau*9/dt),x=new Float64Array(n),y=new Float64Array(n),Y=new Float64Array(K);x[0]=.02;for(let k=0;k<K;k++){for(let i=0;i<n;i++){const w=clamp(x[(i+n-1)%n],-vm,vm);y[i]=x[i]+dt/C*(-b/2*w*Math.sqrt(4*Ib/b-w*w)-x[i]/R)}x.set(y);Y[k]=x[0]}const h=Y.subarray(Math.floor(K*.6)),A=ptp(h)/2;return{f:A>.05*Ib*R?gecis(i=>i*dt,Y,0,.5):0,A,Y,dt}};
function hcr(){let n=clamp(Math.round(Pz('#dN',3)),3,7);const Ib=Pz('#dI',200)*1e-6,R=Pz('#dR',2)*1e3,C=Pz('#dC',20)*1e-15,ov=Pz('#dO',.15),k=Math.max(.1,Pz('#dK',1)),V=Pz('#dV',1.2),vt=Pz('#dT',.45),B=Pz('#dB',200)*1e-6,rep=segv('#dM')==='r',b=Ib/ov**2,go=q=>dhal(rep?Ib*q:Ib,R/q,C,b,n),r=go(k),I1=rep?Ib*k:Ib,R1=R/k,gmR=Math.sqrt(b*I1)*R1,nd=1/Math.cos(PI/n);
 const X=rng(.4,2.2,19),W=X.map(go),fm=Math.max(...W.map(w=>w.f))/1e9,am=Math.max(...W.map(w=>w.A))*1e3;
 plot($('#hcrP1'),{x0:.4,x1:2.2,y0:0,y1:fm*1.2||1,xl:T('hız çarpanı','speed factor'),yl:T('frekans (GHz)','frequency (GHz)'),y2:{y0:0,y1:am*1.3||1,l:T('genlik (mV)','amplitude (mV)')},lgl:1,s:[{x:X,y:W.map(w=>w.f?w.f/1e9:NaN),c:'s1',l:T('frekans','frequency')},{x:X,y:W.map(w=>w.f?w.A*1e3:NaN),c:'s2',l:T('genlik','amplitude'),ax:2}],v:[{v:k,c:'vm'}]});
 const id=(g,v)=>idm(g,v,B,vt,0),v=rng(0,V*1.1,150),sm=v.map(x=>(id(V,x)+id(x,x))*1e6),tr=v.map(x=>id(V,x)*1e6),Iy=(id(V,V)+id(V,V))*1e6;
 plot($('#hcrP2'),{x0:0,x1:V*1.1,y0:0,y1:Math.max(...sm)*1.1||1,xl:T('yük gerilimi (V)','load voltage (V)'),yl:T('akım (µA)','current (µA)'),lgl:1,s:[{x:v,y:sm,c:'s1',l:T('simetrik yük','symmetric load')},{x:v,y:tr,c:'s2d',l:T('yalnız doğrusal','triode only')}],v:[{v:V/2,c:'vm'},{v:V,c:'vz'}],h:[{v:Iy,c:'ref'}]});
 // eğim simetrisi: ±%25 akım noktalarında
 const FI=x=>id(V,x)+id(x,x),FJ=x=>id(V,x),bul=(F,I,h)=>{let a=0,b_=h;for(let i=0;i<50;i++){const m=(a+b_)/2;F(m)<I?a=m:b_=m}return(a+b_)/2},eg=(F,x)=>(F(x+1e-5)-F(x-1e-5))/2e-5,as=(F,It,h)=>{const p=eg(F,bul(F,It*.25,h)),q=eg(F,bul(F,It*.75,h));return Math.abs(p-q)/((p+q)/2)},jm=FJ(V-vt)*.9;
 const m1=Z.mos(98,96),m2=Z.mos(202,96,false,true);draw('#hcrSch',190,Z.rail(100,200,14)+Z.w([116,14],[116,18])+Z.rv(116,18,40,'R')+Z.w([184,14],[184,18])+Z.rv(184,18,40,'')+Z.w([116,58],m1.top)+Z.w([184,58],m2.top)+m1.s+m2.s+Z.dot(116,64)+Z.dot(184,64)+Z.w([116,64],[84,64])+Z.t(44,68,'V'+sb('on'))+Z.w([184,64],[214,64])+Z.t(218,68,'V'+sb('op'))+Z.w(m1.bot,[116,128],[184,128],m2.bot)+Z.isrc(150,128,36,'I'+sb('b'))+Z.gnd(150,164)+Z.t(8,184,n+T(' kat',' stages'),'cap'));
 $('#hcrOut').innerHTML=kv2(T('Frekans','Frequency'),'tan(π/N)/2πRC = '+eng(Math.tan(PI/n)/(TAU*R1*C),'Hz'),r.f?eng(r.f,'Hz'):T('salınmıyor','no oscillation'))+kv2(T('Genlik','Amplitude'),'I<sub>b</sub>R = '+eng(I1*R1,'V'),r.f?eng(r.A,'V')+' · '+pct(r.A/(I1*R1),0):'—')+kv(T('Hücre kazancı g<sub>m</sub>R','Cell gain g<sub>m</sub>R'),fx(gmR,2)+T(' (en az ',' (at least ')+fx(nd,2)+')',gmR<nd?'bad':'good')+kv(T('Katta harcanan akım','Current per stage'),eng(I1,'A'))
  +kv2(T('Simetrik yükün akımı, V<sub>ctrl</sub>\'de','Symmetric load current at V<sub>ctrl</sub>'),'β(V−|V<sub>tp</sub>|)² = '+eng(B*Math.max(0,V-vt)**2,'A'),eng(Iy*1e-6,'A'))+kv(T('Eğim farkı ±%25 akımda: simetrik · doğrusal','Slope difference at ±25% current: symmetric · triode'),V>2*vt?pct(Math.round(as(FI,Iy*1e-6,V)*1e4)/1e4,0)+' · '+pct(as(FJ,jm,V-vt),0):'—')}
seg('#dM',hcr);on('dN dI dR dC dO dK dV dT dB',hcr);

// ================================================================ 15. tampon ve çapraz evirici
const tmp=(Rf,w,Ca,Cp,vh,mod)=>{const C0_=1e-14,V=1.8,dt=1.2e-13,K=30000,x=[0,vh,0],D=(C0_+Ca)*(Ca+Cp)-Ca*Ca,X=new Float64Array(K),U=new Float64Array(K),B=new Float64Array(K);let vx=.9,vy=.9,vb=0;
 for(let k=0;k<K;k++){const a=evi(x[2],x[0],vh),b=evi(x[0],x[1],vh),c=evi(x[1],x[2],vh);if(mod===1){x[0]+=dt*a/C0_;vb=clamp(vb+dt*evi(x[0],vb,V)/C0_,0,V)}else if(mod===2)x[0]+=dt*a/C0_;else{const ix=Rf>0?(vy-vx)/Rf:w*evi(vx,vx,V);x[0]+=dt*((Ca+Cp)*a+Ca*ix)/D;vx+=dt*(Ca*a+(C0_+Ca)*ix)/D;if(Rf>0)vy+=dt*(w*evi(vx,vy,V)-(vy-vx)/Rf)/C0_;vb=clamp(vb+dt*evi(Rf>0?vy:vx,vb,V)/C0_,0,V)}x[1]+=dt*b/C0_;x[2]+=dt*c/C0_;X[k]=x[0];U[k]=vx;B[k]=vb}
 const h=K/2,sb_=B.subarray(h);let u=0;for(const v of sb_)if(v>V/2)u++;return{f:gecis(i=>i*dt,X,vh/2,.5),vx:ptp(U.subarray(h)),duty:u/h,X,U,B,dt,K}};
const capraz=(y,N,sd)=>{const n=2*N,dt=4e-13,K=8000,g=gauss(sd),x=[...Array(n)].map(()=>.9+.01*g()),z=x.slice(),A=new Float64Array(K);for(let k=0;k<K;k++){for(let i=0;i<n;i++)z[i]=clamp(x[i]+dt*(evi(x[(i+n-1)%n],x[i],1.8)+y*evi(x[(i+N)%n],x[i],1.8))/1e-14,0,1.8);for(let i=0;i<n;i++)x[i]=z[i];A[k]=x[0]}return ptp(A.subarray(K*.7))>.5?gecis(i=>i*dt,A,.9,.6):0};
const cpz={};
function tam(){const Ca=Math.max(.01,Pz('#mC',20))*1e-15,w=clamp(Pz('#mW',.1),.01,3),Rf=Math.max(0,Pz('#mR',0))*1e3,Cp=Math.max(.5,Pz('#mP',5))*1e-15,vh=clamp(Pz('#mV',1.2),.7,1.8),y=Math.max(0,Pz('#mY',.3)),r=tmp(Rf,w,Ca,Cp,vh,0),d=tmp(0,w,Ca,Cp,vh,1),f0=d.f;
 const a=Math.max(0,r.K-Math.round(2.5/(f0||2e9)/r.dt)),t=thin([...Array(r.K-a)].map((_,i)=>i*r.dt*1e12)),g=A=>thin(Array.from(A.subarray(a)));
 plot($('#tamP1'),{x0:0,x1:(r.K-a)*r.dt*1e12,y0:-.1,y1:2.1,xl:T('zaman (ps)','time (ps)'),yl:'V',s:[{x:t,y:g(r.X),c:'s3',l:T('halka','ring')},{x:t,y:g(r.U),c:'s1',l:'V_x'},{x:t,y:g(r.B),c:'s2',l:T('çıkış','output')}],h:[{v:.9,c:'ref'}]});
 const Q=[0,.05,.1,.2,.3,.5,.7,.9,1.1],W=Q.map(q=>cpz[q]??(cpz[q]=capraz(q,4,3)/1e9)),fy=capraz(y,4,3);
 plot($('#tamP2'),{x0:0,x1:1.2,y0:0,y1:5,xl:T('çapraz evirici boyu (ana eviriciye oran)','cross-coupled size (relative to main)'),yl:T('dört katlı halka (GHz)','four-stage ring (GHz)'),lgl:0,s:[{x:Q,y:W,c:'s1'}],v:[{v:y,c:'vm'}]});
 let s='';for(let i=0;i<3;i++)s+=inv(12+i*38,70)+Z.w([12+i*38+28,70],[12+(i+1)*38,70]);s+=Z.w([126,70],[126,112],[6,112],[6,70],[12,70])+Z.dot(126,70)+Z.ch(126,70,34,'C'+sb('ac'))+Z.dot(166,70)+Z.w([160,70],[184,70])+inv(184,70)+Z.w([212,70],[240,70])+Z.dot(222,70)+Z.w([166,70],[166,30])+(Rf>0?Z.rh(166,30,56,'R'+sb('f')):Z.w([166,30],[222,30]))+Z.w([222,30],[222,70])+inv(240,70)+Z.ar(268,70,294,70)+Z.t(156,92,'V'+sb('x'))+Z.t(24,140,fx(vh,2)+' V','ttl')+Z.t(200,140,'1.8 V','ttl');draw('#tamSch',190,s);
 $('#tamOut').innerHTML=kv(T('Yüksüz halka','Unloaded ring'),eng(f0,'Hz'))+kv(T('Tamponla','With the buffer'),r.f?eng(r.f,'Hz')+' ('+fx(100*(r.f/f0-1),1)+' %)':T('salınım durdu','oscillation stopped'),r.f<.9*f0?'bad':'good')+kv2(T('V<sub>x</sub> salınımı (tepeden tepeye)','V<sub>x</sub> swing (peak to peak)'),'V·C<sub>ac</sub>/(C<sub>ac</sub>+C<sub>p</sub>) = '+fx(vh*Ca/(Ca+Cp),2)+' V',fx(r.vx,2)+' V',r.vx<.5?'bad':'')+kv(T('Çıkışın 1\'de kalma oranı: AC · doğrudan','Output high fraction: AC · direct'),pct(r.duty,0)+' · '+pct(d.duty,0),Math.abs(r.duty-.5)<.06?'good':'bad')
  +kv(T('C<sub>ac</sub>/C<sub>p</sub> (4 iyi denge)','C<sub>ac</sub>/C<sub>p</sub> (4 is a good balance)'),fx(Ca/Cp,1))+kv(T('Dört katlı halka, çapraz ','Four-stage ring, cross ')+fx(y,2),fy?eng(fy,'Hz'):T('kilitlendi, salınmıyor','latched, no oscillation'),fy?'good':'bad')}
on('mC mW mR mP mV mY',tam);

// ================================================================ 16. besleme
function bes(){const tp=segv('#eT'),gm=Pz('#eG',.8)/1e3,gd=1/(Pz('#eD',125)*1e3),gv=1/(Pz('#eV',4.6)*1e3),A0=Pz('#eA',66),fa=Pz('#eF',.32)*1e6,Co=Pz('#eC',.3)*1e-12,rp=Pz('#eR',10)/1e3,fm=Pz('#eM',10)*1e6,Kv=Pz('#eK',4.2)*1e9,fu=Pz('#eU',1)*1e6;
 const H=f=>{const Yo=[gv+gd,TAU*f*Co],A=cdiv([A0,0],[1,f/fa]);return tp==='a'?cdiv([gd,0],cadd(Yo,cs(A,gm))):tp==='p'?cdiv([gd+gm,0],Yo):tp==='v'?cdiv([gd,0],Yo):cdiv([gd,0],cadd(Yo,[gm,0]))},Ro=1/(gv+gd),T0_=A0*gm*Ro,h0={a:gd*Ro/(1+T0_),p:(gd+gm)*Ro,v:gd*Ro,n:gd/(gv+gd+gm)}[tp];
 const F=logsp(1e4,1e10,260),G=F.map(f=>db(cabs(H(f)))),y1=Math.ceil(Math.max(...G)/10)*10+10;
 plot($('#besP1'),{x0:1e4,x1:1e10,xlog:1,y0:y1-100,y1,xl:T('frekans (Hz)','frequency (Hz)'),yl:T('halka beslemesi / V_DD (dB)','ring supply / V_DD (dB)'),s:[{x:F,y:cl(G,y1-100,y1),c:'s1'}],h:[{v:0,c:'ref'}],v:[{v:fm,c:'vm'}]});
 const sp=(f,pll)=>20*Math.log10(rp*cabs(H(f))*Kv/(2*f)*(pll?f/Math.hypot(f,fu):1)),a=F.map(f=>sp(f,1)),b=F.map(f=>sp(f,0)),w=F.map((f,i)=>a[i]),mx=Math.max(...w),yt=Math.ceil(mx/10)*10+10;
 plot($('#besP2'),{x0:1e4,x1:1e10,xlog:1,y0:yt-80,y1:yt,xl:T('dalgalanma frekansı (Hz)','ripple frequency (Hz)'),yl:T('çıkıntı (dBc)','spur (dBc)'),s:[{x:F,y:cl(a,yt-80,yt),c:'s2',l:T('PLL ile','with the PLL')},{x:F,y:cl(b,yt-80,yt),c:'s1d',l:T('serbest halka','free-running ring')}],v:[{v:fm,c:'vm'},{v:fu,c:'vz'}]});
 let pm=NaN,fr=NaN;if(tp==='a'&&T0_>1){const L=f=>cdiv([A0*gm,0],cmul([1,f/fa],[gv+gd,TAU*f*Co]));let lo=1,hi=13;for(let i=0;i<50;i++){const m=(lo+hi)/2;cabs(L(10**m))>1?lo=m:hi=m}fr=10**lo;pm=180+deg(carg(L(fr)))}
 let s='';const P_=tp!=='n',m=Z.mos(180,66,P_);s+=Z.rail(170,214,14)+Z.w([198,14],m.top)+m.s+Z.w(m.bot,[198,120])+Z.dot(198,104)+Z.box(170,120,58,30,T('halka','ring'))+Z.gnd(199,150)+Z.w([198,104],[262,104])+Z.cv(262,104,40,'C'+sb('o'))+Z.gnd(262,144);if(tp==='a')s+=`<path d="M100 40V92L140 66Z"/>`+Z.t(104,58,'−')+Z.t(104,84,'+')+Z.w([140,66],m.g)+Z.w([198,104],[80,104],[80,78],[100,78])+Z.w([66,54],[100,54])+Z.t(30,58,'V'+sb('ctrl'));else s+=Z.w([100,66],m.g)+Z.t(62,70,'V'+sb('ctrl'))+(tp==='p'?Z.cv(116,66,36,'')+Z.gnd(116,102):tp==='v'?Z.cv(116,24,42,'')+Z.w([116,24],[116,14],[170,14]):Z.cv(116,66,36,'')+Z.gnd(116,102))+Z.dot(116,66);draw('#besSch',190,s);
 const x=cabs(H(fm));$('#besOut').innerHTML=kv2(T('Alçak frekansta','At low frequency'),{a:'α/(1+T₀)',p:'(1+g<sub>m</sub>r<sub>ds</sub>)/(1+r<sub>ds</sub>/r<sub>v</sub>)',v:'1/(1+r<sub>ds</sub>/r<sub>v</sub>)',n:'1/(1+r<sub>ds</sub>/r<sub>v</sub>+g<sub>m</sub>r<sub>ds</sub>)'}[tp]+' = '+fx(db(h0),1)+' dB',fx(G[0],1)+' dB',G[0]>0?'bad':'good')+kv(eng(fm,'Hz')+T('\'de','')+' ',fx(db(x),1)+' dB')+kv(T('En kötü yer','Worst point'),fx(Math.max(...G),1)+' dB @ '+eng(F[G.indexOf(Math.max(...G))],'Hz'))+kv(T('Frekans sapması','Frequency deviation'),eng(rp*x*Kv,'Hz'))
  +kv(T('Çıkıntı: serbest · PLL ile','Spur: free running · with the PLL'),rp*x*Kv/fm>.5?T('küçük sapma sınırı aşıldı','above the small-deviation limit'):fx(sp(fm,0),1)+' · '+fx(sp(fm,1),1)+' dBc',sp(fm,1)>-50?'bad':'good')+kv(T('En tehlikeli dalgalanma frekansı','Most dangerous ripple frequency'),eng(F[w.indexOf(mx)],'Hz'))+(tp==='a'?kv(T('Düzenleyici: döngü kazancı · bant · faz payı','Regulator: loop gain · bandwidth · phase margin'),fx(T0_,0)+' · '+eng(fr,'Hz')+' · '+fx(pm,0)+'°',pm<50?'bad':'good'):'')}
seg('#eT',bes);on('eG eD eV eA eF eC eR eM eK eU',bes);

// ================================================================ 17. PFD
const kilit=(tr,f0,fR,N,iz)=>{const I=1e-4,R=2e3,C=4e-10,K=3e8,o=[],ts=1500/fR;let v=0,ph=.3,t=0,up=0,dn=0,rst=1e99,nR=1,son=0;let ad=0;while(t<ts&&ad++<6e4){const i=I*(up-dn),f=Math.max(0,(f0+K*(v+i*R))/N),s=K*i/C/N,k=1-ph,d=f*f+2*s*k,tV=d>=0&&f+Math.sqrt(Math.max(0,d))>0?2*k/(f+Math.sqrt(d)):1e9,tR=nR/fR-t,tS=rst<1e98?rst-t:1e9,h=Math.max(0,Math.min(tV,tR,tS));v+=i*h/C;ph+=f*h+s*h*h/2;t+=h;if(h===tS){up=dn=0;rst=1e99}else if(h===tV){ph=0;if(rst>1e98)dn=1}else{nR++;if(rst>1e98)up=1}if(up&&dn&&rst>1e98)rst=t+tr;const F=f0+K*v;if(Math.abs(F/(N*fR)-1)>.005)son=t;if(iz)o.push([t,F])}return{t:son<ts*.98?son:NaN,o}};
function pfd(){const y=segv('#fY'),g2=Pz('#f2',20)*1e-12,g4=Pz('#f4',30)*1e-12,td=Math.max(0,Pz('#fT',40))*1e-12,sk=Pz('#fG',2.4)*1e-12,fR=Pz('#fR',25)*1e6,N=Pz('#fN',40),f0=Pz('#f0',700)*1e6,ov=y==='1'?g4+td:2*g2+g4+td,rs=2*g2+g4+td,TR=1/fR,x=rs*fR;
 // kapı benzetimi: V, R'den 5·g2 sonra düşer; tek çevrim, olay sırası
 const dv=5*g2,sr_=dv+rs*2.5+6*g2,dt=Math.max(.25e-12,sr_/40000),n=Math.ceil(sr_/dt),dl=(a,d)=>{const m=Math.round(d/dt);return i=>i<m?a[0]:a[i-m]},mk=v=>new Uint8Array(n).fill(v),R=mk(1),V=mk(1),Rx=mk(0),Ry=mk(1),Vx=mk(0),Vy=mk(1),Rq=mk(0),Vq=mk(0),U=mk(1),D=mk(1),S=mk(1),i0=Math.round(2*g2/dt),iv=i0+Math.round(dv/dt),g3=(g2+g4)/2,G=(o,d,...q)=>{const z=q.map(a=>dl(a,d));return i=>{let r=1;for(const f of z)r&=f(i);o[i]=1-r}},ad=[G(Rx,g2,R,U),G(Vx,g2,V,D),G(Rq,g2,Ry,S),G(Vq,g2,Vy,S),G(Ry,g2,Rx,Rq),G(Vy,g2,Vx,Vq),...(y==='1'?[G(U,g3,Rx,Ry,S),G(D,g3,Vx,Vy,S)]:[G(U,g2,Rx,Ry),G(D,g2,Vx,Vy)]),G(S,g4+td,Rx,Ry,Vx,Vy)];for(let i=0;i<n;i++){if(i>=i0)R[i]=0;if(i>=iv)V[i]=0;if(i)for(const f of ad)f(i)}
 const gen=a=>{let c=0,b=-1;for(let i=1;i<n;i++)if(!a[i])c++;return c*dt},co=(()=>{let c=0;for(let i=1;i<n;i++)if(!U[i]&&!D[i])c++;return c*dt})(),ro=gen(S);
 const r=kilit(rs,f0,fR,N,true),r0=kilit(0,f0,fR,N,false),O=thin(r.o,900),te=Math.min(1500/fR,Math.max(2.2*(r.t||1),12/fR*20)),sm=O.filter(q=>q[0]<=te);
 plot($('#pfdP1'),{x0:0,x1:te*1e6,y0:Math.min(f0,...sm.map(q=>q[1]))/1e9*.98,y1:Math.max(N*fR,...sm.map(q=>q[1]))/1e9*1.03,xl:T('zaman (µs)','time (µs)'),yl:T('VCO (GHz)','VCO (GHz)'),s:[{x:sm.map(q=>q[0]*1e6),y:sm.map(q=>q[1]/1e9),c:'s1'}],h:[{v:N*fR/1e9,c:'vm'}]});
 const X=rng(0,.5,11),Y=X.map(q=>kilit(q*TR,f0,fR,N,false).t*1e6);plot($('#pfdP2'),{x0:0,x1:.55,y0:0,y1:Math.max(...Y.filter(isFinite),1)*1.15,xl:'T_RST / T_R',yl:T('yakalama süresi (µs)','acquisition time (µs)'),lgl:1,s:[{x:X,y:Y,c:'s1'}],v:[{v:Math.max(x,1e-4),c:'vm'},{v:.5,c:'vz'}]});
 let s='';const w=(a,yy,l)=>{let p='';const m=n-1,sc=236/m;let pr=-1;for(let i=0;i<n;i++)if(a[i]!==pr){p+=(i?`H${(52+i*sc).toFixed(1)}V`:`M52 `)+(yy-(a[i]?18:0));pr=a[i]}return `<path d="${p}H288"/>`+Z.t(8,yy-4,l)};s+=w(R,32,'R')+w(V,66,'V')+w(U,100,'<tspan text-decoration="overline">UP</tspan>')+w(D,134,'<tspan text-decoration="overline">DN</tspan>')+w(S,168,'<tspan text-decoration="overline">RST</tspan>');draw('#pfdSch',190,s);
 $('#pfdOut').innerHTML=kv2(T('Örtüşme','Overlap'),(y==='1'?'t<sub>N4</sub> + t<sub>d</sub>':'2t<sub>N2</sub> + t<sub>N4</sub> + t<sub>d</sub>')+' = '+eng(ov,'s'),eng(co,'s'))+kv2(T('Sıfırlama süresi','Reset time'),'2t<sub>N2</sub> + t<sub>N4</sub> + t<sub>d</sub> = '+eng(rs,'s'),eng(ro,'s'))+kv(T('En yüksek f<sub>R</sub> = 1/2T<sub>RST</sub>','Highest f<sub>R</sub> = 1/2T<sub>RST</sub>'),eng(1/(2*rs),'Hz'),fR>1/(2*rs)?'bad':'good')+kv(T('Sıfırlama / periyot','Reset / period'),fx(x,4))
  +kv(T('Yakalama süresi (%0,5 içine)','Acquisition time (within 0.5%)'),isFinite(r.t)?eng(r.t,'s'):T('kilitlenmedi','no lock'),isFinite(r.t)?'':'bad')+kv(T('… sıfırlama anında bitseydi','… with instant reset'),eng(r0.t,'s'))+kv(T('Giriş farkının kilitteki kayması','Lock offset from the input skew'),eng(sk,'s')+' · '+fx(360*sk*fR,3)+'°')}
seg('#fY',pfd);on('f2 f4 fT fG fR fN f0',pfd);

// ================================================================ 18. yük pompası
const bis=(f,a,b,n=36)=>{for(let i=0;i<n;i++){const m=(a+b)/2;f(m)>0?a=m:b=m}return(a+b)/2};
function pom(){const tp=segv('#qT'),VD=Pz('#qD',1.8),I=Pz('#qI',100)*1e-6,ov=Pz('#qO',.2),lm=Pz('#qL',.15),vc=clamp(Pz('#qV',.5),.01,VD-.01),dQ=Pz('#qQ',2)*1e-15,to=Pz('#qS',250)*1e-12,M=Math.max(0,Pz('#qM',8)),vt=.45,b=2*I/ov**2,ik=(g,v)=>idm(g,v,b,vt,lm),vg=bis(g=>I-ik(g,g),vt,vt+4*ov);
 const x0=ov+.05,g1=bis(g=>I-ik(g,x0),vt,vt+4*ov),g2=x0+bis(g=>I-ik(g,.4),vt,vt+4*ov),ks=v=>v<=0?0:ik(g1,bis(x=>ik(g2-x,v-x)-ik(g1,x),0,v)),kop=gp=>bis(x=>ik(gp,VD-x)-ik(vg,x),0,VD,30),ak=(v,t)=>{if(t==='b')return[ik(vg,VD-v),ik(vg,v)];if(t==='k')return[ks(VD-v),ks(v)];const gp=bis(g=>100*(v-kop(g))-(g-vg),.3,VD,30);return[ik(gp,VD-v),ik(vg,v)]},mm=v=>2*(v[0]-v[1])/(v[0]+v[1]);
 const X=rng(.05,VD-.05,61),Y=X.map(v=>ak(v,tp));plot($('#pomP1'),{x0:0,x1:VD,y0:0,y1:I*1.5e6,xl:'V_ctrl (V)',yl:T('akım (µA)','current (µA)'),s:[{x:X,y:Y.map(v=>v[0]*1e6),c:'s1',l:'I_UP'},{x:X,y:Y.map(v=>v[1]*1e6),c:'s2',l:'I_DN'}],v:[{v:vc,c:'vm'}]});
 const m3=['b','k','i'].map(t=>X.map(v=>100*mm(ak(v,t))));plot($('#pomP2'),{x0:0,x1:VD,y0:-25,y1:25,xl:'V_ctrl (V)',yl:T('uyumsuzluk (%)','mismatch (%)'),s:m3.map((y,i)=>({x:X,y:cl(y,-25,25),c:['s3','s2','s1'][i],l:[T('basit','simple'),T('kaskod','cascode'),T('izleyen kutup','tracking bias')][i]})),h:[{v:0,c:'ref'}],v:[{v:vc,c:'vm'}]});
 const a=ak(vc,tp),e=mm(a),rg=X.filter((v,i)=>Math.abs(100*mm(Y[i]))<5),of=e*to+dQ/I,mp=Z.mos(150,52,true),mn=Z.mos(150,124);
 let s=Z.rail(140,186,12)+Z.w([168,12],mp.top)+mp.s+mn.s+Z.w(mp.bot,mn.top)+Z.gnd(...mn.bot)+Z.dot(168,88)+Z.w([168,88],[236,88])+Z.t(240,92,'V'+sb('ctrl'))+Z.t(192,56,'I'+sb('UP')+' = '+fx(a[0]*1e6,1)+' µA')+Z.t(192,128,'I'+sb('DN')+' = '+fx(a[1]*1e6,1)+' µA');
 s+=tp==='i'?`<path d="M62 30V74L98 52Z"/>`+Z.t(66,48,'−')+Z.t(66,68,'+')+Z.w([98,52],mp.g)+Z.t(8,44,'V'+sb('ctrl'))+Z.t(8,68,T('kopya','replica'))+Z.w([40,40],[62,40])+Z.w([48,64],[62,64])+Z.w([100,124],mn.g)+Z.t(70,128,'V'+sb('bn')):Z.w([100,52],mp.g)+Z.t(70,56,'V'+sb('bp'))+Z.w([100,124],mn.g)+Z.t(70,128,'V'+sb('bn'))+(tp==='k'?Z.t(8,176,T('her kolda bir kaskod transistör daha','one more cascode device in each arm'),'cap'):'');draw('#pomSch',190,s);
 $('#pomOut').innerHTML=kv2(T('Uyumsuzluk (UP − DN)','Mismatch (UP − DN)'),tp==='b'?'λ(V<sub>DD</sub> − 2V<sub>ctrl</sub>)/(1 + λV<sub>DD</sub>/2) = '+pct(lm*(VD-2*vc)/(1+lm*VD/2)):T('ideal 0','ideal 0'),pct(e,2),Math.abs(e)>.05?'bad':'good')+kv(T('%5 eşlik aralığı','Range with 5% match'),rg.length?fx(rg[0],2)+' – '+fx(rg[rg.length-1],2)+' V':'—')+kv(T('Akımın aralıktaki değişimi','Current change over that range'),rg.length?(()=>{const q=Y.filter((_,i)=>Math.abs(100*mm(Y[i]))<5).map(v=>(v[0]+v[1])/2);return pct(Math.max(0,(Math.max(...q)-Math.min(...q))/I-1e-9),1)})():'—')
  +kv(T('Kayma: akım farkından · yük farkından','Offset: from mismatch · from charge'),eng(e*to,'s')+' · '+eng(dQ/I,'s'))+kv(T('Toplam statik kayma','Total static offset'),eng(of,'s'),Math.abs(of)>3e-11?'bad':'')+kv(T('Kutuplamanın gürültü bedeli 1 + M','Bias noise cost 1 + M'),'+'+fx(p10(1+M),1)+' dB')}
seg('#qT',pom);on('qD qI qO qL qV qQ qS qM',pom);

// ================================================================ 19. TDC
function sdt(){const tau=Math.max(.1,Pz('#zT',20))*1e-12,fR=Pz('#zF',40)*1e6,A=Pz('#zA',5)*1e-9,sg=Math.max(0,Pz('#zS',5))/100,M=clamp(Math.round(A/tau),2,3000),g=gauss(12),L=Math.max(60,Math.min(400,Math.round(4e5/M))),k0=Math.max(1,Math.floor(M/120)),nk=Math.floor(M/k0),S=new Float64Array(nk+1),iz=[];let ort=[],bir=null;
 for(let l=0;l<L;l++){const h=new Float64Array(M+1);for(let i=1;i<=M;i++)h[i]=h[i-1]+sg*g();if(!l)bir=h.map((v,i)=>v-h[M]*i/M);const y=[];let mx=0;for(let i=0;i<=M;i++){const v=h[i]-h[M]*i/M;mx=Math.max(mx,Math.abs(v));if(i%k0===0){S[i/k0]+=v*v;y.push(v)}}ort.push(mx);if(l<3)iz.push(y)}ort.sort((a,b)=>a-b);
 const sm=Math.sqrt(Math.max(...S)/L),sh=sg*Math.sqrt(M)/2,X=[...Array(nk+1)].map((_,i)=>i*k0),q=rng(-5.5,5.5,900),ed=i=>Math.sign(i)*(Math.abs(i)+(bir[Math.min(M,Math.abs(i))]||0)*1),kod=x=>{let c=0;const a=Math.abs(x);while(c<M&&a>=c+1+(bir[Math.min(M,c+1)]||0))c++;return Math.sign(x)*c};
 plot($('#sdtP1'),{x0:-5.5*tau*1e12,x1:5.5*tau*1e12,y0:-6,y1:6,xl:T('zaman farkı (ps)','time difference (ps)'),yl:T('kod (LSB)','code (LSB)'),lgl:1,s:[{x:q.map(v=>v*tau*1e12),y:q,c:'s2d',l:T('ideal doğru','ideal line')},{x:q.map(v=>v*tau*1e12),y:q.map(kod),c:'s1',l:'TDC'}],h:[{v:0,c:'ref'}]});
 const ym=Math.max(.2,...iz.flat().map(Math.abs),sm*2.4);plot($('#sdtP2'),{x0:0,x1:M,y0:-ym,y1:ym,xl:T('hücre','cell'),yl:T('biriken hata (LSB)','accumulated error (LSB)'),s:[...iz.map(y=>({x:X,y,c:'s3'})),{x:X,y:Array.from(S).map(v=>Math.sqrt(v/L)),c:'s1',l:T('etkin (rms)','rms')},{x:X,y:X.map(i=>sg*Math.sqrt(i*(M-i)/M)),c:'s2d',l:T('formül','formula')}],h:[{v:0,c:'ref'}]});
 let s='';for(let i=0;i<4;i++){const x=26+i*62;s+=`<path class="blk" d="M${x} 38V66L${x+26} 52Z"/>`+Z.t(x+4,32,'τ')+Z.w([x+26,52],[x+62,52])+Z.dot(x+42,52)+Z.w([x+42,52],[x+42,86])+Z.box(x+26,86,32,30,'D')+Z.w([x+42,116],[x+42,142])+Z.w([x+18,132],[x+18,101],[x+26,101])}s+=Z.w([8,52],[26,52])+Z.t(6,44,'V')+Z.w([8,132],[230,132])+Z.t(6,126,'R')+Z.t(20,164,T('1\'leri say: ','count the ones: ')+M+T(' hücre',' cells'));draw('#sdtSch',190,s);
 $('#sdtOut').innerHTML=kv(T('Hücre (bir yön) · düzey','Cells (one side) · levels'),M+' · '+(2*M+1)+' = '+fx(Math.log2(2*M+1),1)+' bit')+kv(T('Tam aralık (±T<sub>R</sub>) için hücre','Cells for the full range (±T<sub>R</sub>)'),fx(1/fR/tau,0))+kv('K<sub>TDC</sub> = T<sub>R</sub>/2πτ',fx(1/(TAU*fR*tau),1)+' LSB/rad')+kv2(T('Orta noktadaki hata σ','Error σ at the middle'),'σ√M/2 = '+fx(sh,3)+' LSB',fx(sm,3)+' LSB',sm>.5?'bad':'good')+kv(T('Bir hattın en büyük hatası (ortanca)','Largest error of a line (median)'),fx(ort[Math.floor(L/2)],2)+' LSB · '+eng(ort[Math.floor(L/2)]*tau,'s'))+kv(T('Nicemleme gürültüsü τ/√12','Quantization noise τ/√12'),eng(tau/Math.sqrt(12),'s'))+kv(T('Denenen rastgele hat','Random lines tried'),''+L)}
on('zT zF zA zS',sdt);

// ================================================================ 20. sayısal süzgeç
const syL=(r,oz,g,x)=>{/* x = f/fu, r = fR/fu */const a=TAU/r,z=a/oz,Zz=cexp([0,-TAU*x/r]),d=csub([1,0],Zz);let k=cdiv(cadd([a,0],cs(cdiv([1,0],d),a*z)),d);return cmul(k,cexp([0,-TAU*x/r*(1+g)]))};
const syPM=(r,oz,g)=>{let lo=.2,hi=NaN;for(let x=.2;x<r/2;x+=Math.min(.02,r/300)){if(cabs(syL(r,oz,g,x))<1){hi=x;break}lo=x}if(!isFinite(hi))return NaN;for(let i=0;i<25;i++){const m=(lo+hi)/2;cabs(syL(r,oz,g,m))>1?lo=m:hi=m}let p=deg(carg(syL(r,oz,g,lo)));if(p>20)p-=360;/* sarma: gecikme küçük payda −360'a yaklaşmaz */return 180+p};
const syB=(r,oz,g,n)=>{const a=TAU/r,z=a/oz,q=Array(g+1).fill(0),Y=[];let o=0,I=0;for(let i=0;i<n;i++){Y.push(o);const e=1-o;I+=a*z*e;q.push(a*e+I);o+=q.shift()*1;if(Math.abs(o)>1e6)break}return Y};
function say(){const fR=Pz('#xF',40)*1e6,N=Pz('#xN',32),dt=Pz('#xT',20)*1e-12,Kd=Pz('#xK',100)*1e3,fu=Pz('#xU',2)*1e6,oz=Math.max(1,Pz('#xZ',10)),g=clamp(Math.round(Pz('#xG',0)),0,4),r=Math.max(2.05,fR/fu),Kt=1/(TAU*fR*dt),KP=fu*N/(Kt*Kd),KI=KP*TAU*fu/oz/fR,pc=deg(Math.atan(oz)),x1=(()=>{let v=1;for(let i=0;i<30;i++)v=Math.sqrt((1+Math.sqrt(1+4/(oz*oz)))/2);return v})();
 const coz=q=>{const Y=syB(q,oz,g,4000);return Math.max(...Y.slice(-50).map(v=>Math.abs(v-1)))<.2&&Y.length===4000};let a=1.5,b=60;for(let i=0;i<30;i++){const m=(a+b)/2;coz(m)?b=m:a=m}const st=r>b,pm=syPM(r,oz,g),nn=Math.ceil(6*r),Y=syB(r,oz,g,nn+1),sx=[],sy=[];Y.forEach((v,i)=>{sx.push(i/r,(i+1)/r);sy.push(v,v)});
 const S=tfsim([1/oz,1],[1/oz,1],TAU*6,2000);plot($('#sayP1'),{x0:0,x1:6*1e6/fu,y0:st?0:-1,y1:st?Math.max(1.4,Math.max(...Y)*1.08):3,xl:T('zaman (µs)','time (µs)'),yl:T('faz basamağı yanıtı','phase step response'),s:[{x:thin(S.t.map(v=>v/TAU/fu*1e6)),y:thin(S.y),c:'s2d',l:T('sürekli yaklaşım','continuous approx.')},{x:sx.map(v=>v/fu*1e6),y:cl(sy,-1,3),c:'s1',l:T('çevrim çevrim','cycle by cycle')}],h:[{v:1,c:'ref'}]});
 const R=logsp(Math.max(b*1.02,2.5),200,70);plot($('#sayP2'),{x0:2,x1:200,xlog:1,xf:v=>''+v,y0:0,y1:95,xl:'f_R / f_u',yl:T('faz payı (°)','phase margin (°)'),lgl:0,s:[{x:R,y:R.map(()=>pc),c:'s2d',l:T('sürekli','continuous')},{x:R,y:R.map(q=>syPM(q,oz,0)),c:'s1',l:T('örneklenmiş','sampled')},{x:R,y:R.map(q=>q>(g?b:4)?clamp(syPM(q,oz,Math.max(1,g)),0,90):NaN),c:'s2',l:T('ek gecikme: ','extra delay: ')+Math.max(1,g)}],v:[{v:r,c:'vm'},{v:b,c:'vz'}]});
 let s=Z.t(2,60,'R')+Z.ar(8,66,18,66)+Z.box(18,50,40,32,'TDC')+Z.w([58,66],[74,66])+Z.dot(74,66)+Z.w([74,66],[74,36],[84,36])+Z.box(84,22,44,28,'K'+sb('P'))+Z.w([74,66],[74,96],[84,96])+Z.box(84,80,66,32,'K'+sb('I')+' Σ')+Z.w([128,36],[166,36],[166,53])+Z.w([150,96],[166,96],[166,79])+Z.sum(166,66)+Z.ar(179,66,194,66)+(g?Z.box(194,50,30,32,'z'+`<tspan dy="-5" font-size="9">−${g}</tspan>`)+Z.ar(224,66,234,66):Z.w([194,66],[234,66]))+Z.box(234,50,42,32,'DCO')+Z.ar(276,66,298,66)+Z.dot(286,66)+Z.w([286,66],[286,146],[174,146])+Z.box(130,131,44,30,'÷N')+Z.w([130,146],[38,146])+Z.ar(38,146,38,82);draw('#saySch',190,s);
 $('#sayOut').innerHTML=kv('K<sub>TDC</sub> = T<sub>R</sub>/2πΔt',fx(Kt,1)+' LSB/rad')+kv('K<sub>P</sub> = f<sub>u</sub>N/(K<sub>TDC</sub>K<sub>DCO</sub>)',fx(KP,3))+kv('K<sub>I</sub> = K<sub>P</sub>ω<sub>z</sub>/f<sub>R</sub>',KI.toPrecision(3)+' ≈ 1/'+fx(1/KI,0)+' · '+Math.max(0,Math.ceil(Math.log2(1/KI)))+T(' kesir biti',' fractional bits'))+kv2(T('Faz payı','Phase margin'),'arctan(ω<sub>u</sub>/ω<sub>z</sub>) = '+fx(pc,1)+'°',st?fx(pm,1)+'°':T('kararsız','unstable'),'')+kv(T('Örnekleme ve gecikmenin götürdüğü','Lost to sampling and delay'),st?fx(pc-pm,1)+'°':'—',st&&pm>50?'good':'bad')
  +kv(T('Kararlılık sınırı','Stability limit'),'f<sub>u</sub> < '+fx(1/b,3)+' f<sub>R</sub> = '+eng(fR/b,'Hz'),st?'':'bad')+kv(T('Aşım','Overshoot'),st?pct(Math.max(...Y)-1):'∞')+kv(T('Tam çevrimlik hatada DCO sıçraması','DCO step at a full-cycle error'),eng(KP*TAU*Kt*Kd,'Hz'))}
on('xF xN xT xK xU xZ xG',say);

// ================================================================ 21. sayısal ve karma
const krB=(tp,q,n,sd,iz)=>{const {TR,a,z,d,sr,sv,s0}=q,g=gauss(sd);let t=0,I=0,ac=0,m=0;const o=[];for(let i=0;i<n;i++){const e=t+sr*g(),k=tp==='i'?e:tp==='b'?(e<0?-1:1)*s0*Math.sqrt(PI/2):d>0?d*Math.round(e/d):e,p=tp==='s'?k:e;I+=a*z*TR*TR*k;t=t-a*TR*p-I+sv*g();if(i>n/4){ac+=t*t;m++}if(iz&&i>=n-600)o.push(t)}return iz?o:Math.sqrt(ac/m)};
function kar(){const fR=Pz('#wF',40)*1e6,N=Pz('#wN',32),d=Math.max(0,Pz('#wT',20))*1e-12,fu=Pz('#wU',1)*1e6,oz=Math.max(1.5,Pz('#wZ',10)),sr=Math.max(0,Pz('#wR',1))*1e-12,Lv=Pz('#wV',-118),dD=Pz('#wD',10)*1e3,TR=1/fR,W0=TAU*N*fR,kn=10**(Lv/10)*1e12,a=TAU*fu,z=a/oz;
 const tdc=(D,f,i)=>D*Math.sqrt(TAU*f*((i?0:1)+1/oz)/24/fR),bir=(f,k=kn)=>Math.sqrt(PI*k/f)/W0,ref=f=>sr*Math.sqrt(TAU*f*(1+1/oz)/2/fR),h=(...v)=>Math.sqrt(v.reduce((s,q)=>s+q*q,0)),sv=TAU*Math.sqrt(kn*TR)/W0,q={TR,a,z,d,sr,sv,s0:0},id=h(ref(fu),bir(fu));q.s0=h(sr,id);
 const ol=t=>rms([1,2,3,4,5,6].map(k=>krB(t,q,14000,k))),b={i:ol('i'),s:ol('s'),k:ol('k'),b:ol('b')},Kb=.76*q.s0*Math.sqrt(12),L={i:id,s:h(id,tdc(d,fu)),k:h(id,tdc(d,fu,1)),b:h(id,tdc(Kb,fu,1))};
 const X=logsp(fR/2000,fR/8,60),f=v=>v*1e15,M=Math.min(...X.map(x=>h(ref(x),bir(x))))*1e15*6;
 plot($('#karP1'),{x0:X[0],x1:X[59],xlog:1,y0:0,y1:M,xl:'f_u (Hz)',yl:T('titreme, doğrusal model (fs)','jitter, linear model (fs)'),s:[{x:X,y:cl(X.map(x=>f(h(ref(x),bir(x),tdc(d,x)))),0,M),c:'s2',l:T('sayısal','digital')},{x:X,y:cl(X.map(x=>f(h(ref(x),bir(x),tdc(d,x,1)))),0,M),c:'s1',l:T('karma','hybrid')},{x:X,y:cl(X.map(x=>f(h(ref(x),bir(x)))),0,M),c:'s3',l:T('nicemlemesiz','no quantization')}],v:[{v:fu,c:'vm'}]});
 const A=krB('s',q,6000,3,1),B=krB('b',q,6000,3,1),y=Math.max(...A.map(Math.abs),...B.map(Math.abs))*1.2e12;plot($('#karP2'),{x0:0,x1:600,y0:-y,y1:y,xl:T('referans çevrimi','reference cycle'),yl:T('çıkış kenar hatası (ps)','output edge error (ps)'),s:[{x:A.map((_,i)=>i),y:A.map(v=>v*1e12),c:'s2',l:T('sayısal','digital')},{x:B.map((_,i)=>i),y:B.map(v=>v*1e12),c:'s1',l:T('karma, 1 bit','hybrid, 1 bit')}],h:[{v:0,c:'ref'}]});
 draw('#karSch',190,Z.t(2,52,'R')+Z.ar(6,58,20,58)+Z.box(20,42,42,32,'PFD')+Z.w([62,50],[104,50])+Z.box(104,30,88,32,T('oransal','prop. path'))+Z.w([192,46],[212,46],[212,60])+Z.w([62,68],[76,68],[76,112],[84,112])+Z.box(84,96,40,32,'TDC')+Z.ar(124,112,138,112)+Z.box(138,96,54,32,'K'+sb('I')+' Σ')+Z.w([192,112],[212,112],[212,86])+Z.sum(212,73)+Z.ar(225,73,236,73)+Z.box(236,57,42,32,'VCO')+Z.ar(278,73,298,73)+Z.dot(288,73)+Z.w([288,73],[288,162],[170,162])+Z.box(126,147,44,30,'÷N')+Z.w([126,162],[41,162])+Z.ar(41,162,41,74));
 const g=(n,k)=>kv2(n,T('doğrusal ','linear ')+fx(f(L[k]),0)+' fs',fx(f(b[k]),0)+' fs',''),fb=Math.sqrt(PI*kn/(W0*W0)/(d*d*TAU*(1+1/oz)/24/fR)),sd=bir(fu,dD*dD/12/fR);
 $('#karOut').innerHTML=g(T('Nicemlemesiz ideal döngü','Ideal loop without quantization'),'i')+g(T('Sayısal, ','Digital, ')+eng(d,'s')+' TDC','s')+g(T('Karma, ','Hybrid, ')+eng(d,'s')+' TDC','k')+g(T('Karma, 1 bitlik TDC','Hybrid, 1-bit TDC'),'b')+kv(T('TDC payı: sayısal · karma','TDC share: digital · hybrid'),eng(tdc(d,fu),'s')+' · '+eng(tdc(d,fu,1),'s')+' ('+fx(Math.sqrt(1+oz),1)+'×)')+kv(T('En iyi bant (TDC + VCO)','Best bandwidth (TDC + VCO)'),d>0?eng(fb,'Hz')+' → '+eng(h(tdc(d,fb),bir(fb)),'s'):'—')
  +kv(T('1 bitin eşdeğer TDC adımı','Equivalent TDC step of 1 bit'),eng(Kb,'s'))+kv(T('DAC basamağının ayrıca ekleyeceği','Extra jitter from the DAC step'),eng(sd,'s'),sd>bir(fu)/3?'bad':'good')+kv(T('Doğrusal model geçerli mi? (titreme/adım)','Is the linear model valid? (jitter/step)'),d>0?fx(q.s0/d,2)+(q.s0/d>=.2?T(' evet',' yes'):T(' hayır, ölü bölge',' no, dead zone')):'—',q.s0/d>=.2||!d?'good':'bad')}
on('wF wN wT wU wZ wR wV wD',kar);

// ================================================================ 22. delta-sigma DAC
function dsm(){const L=+segv('#vL'),A=Pz('#vA',512)*1e6,B=clamp(Math.round(Pz('#vB',5)),1,18),fs=Pz('#vS',640)*1e6,fp=Math.max(0,Pz('#vP',10)*1e6),fu=Pz('#vU',1)*1e6,fo=Pz('#vO',1.28)*1e9,Kc=Pz('#vK',1)*1e12,rv=Pz('#vR',500),df=A/2**B,W0=TAU*fo,a=TAU*fu,z=a/10;
 const S=(f,l,F,pl)=>{const x=PI*f/F,y=x<1e-9?1:(Math.sin(x)/x)**2,w=TAU*f,D=cadd([1,0],cs(cmul([z,w],[-1,0]),a/(w*w)));return df*df/12/F*(2*Math.abs(Math.sin(x)))**(2*l)*y/(f*f)/(pl?cabs(D)**2:1)/(fp>0?1+(f/fp)**2:1)},J=(l,F,n=1500)=>{const f=logsp(100,F/2,n);return Math.sqrt(2*trap(f,f.map(q=>S(q,l,F,1))))/W0},j=J(L,fs,6000);
 const F=logsp(1e4,fs/2,300),G=l=>F.map(f=>p10(S(f,l,fs,1))),g=[0,1,2].map(G),y1=Math.ceil(Math.max(...g[L],...g[0])/10)*10+10;plot($('#dsmP1'),{x0:1e4,x1:fs/2,xlog:1,y0:y1-100,y1,xl:T('kayma frekansı (Hz)','offset frequency (Hz)'),yl:T('çıkıştaki DAC gürültüsü (dBc/Hz)','DAC noise at the output (dBc/Hz)'),s:g.map((y,i)=>({x:F,y:cl(y,y1-100,y1),c:i===L?'s1':['s3','s2','s2d'][i],l:[T('düz atma','truncation'),T('1. derece','1st order'),T('2. derece','2nd order')][i]})),v:[{v:fu,c:'vm'},{v:fp||1,c:'vz'}]});
 const X=logsp(2e7,2e9,26),Y=[0,1,2].map(l=>X.map(f=>Math.log10(J(l,f,400)*1e15)));plot($('#dsmP2'),{x0:2e7,x1:2e9,xlog:1,y0:Math.floor(Math.min(...Y.flat())),y1:Math.ceil(Math.max(...Y.flat())),xl:T('delta-sigma saati (Hz)','delta-sigma clock (Hz)'),yl:T('log₁₀ titreme (fs)','log₁₀ jitter (fs)'),s:Y.map((y,i)=>({x:X,y,c:i===L?'s1':['s3','s2','s2d'][i],l:[T('düz atma','truncation'),T('1. derece','1st order'),T('2. derece','2nd order')][i]})),v:[{v:fs,c:'vm'}]});
 draw('#dsmSch',190,Z.t(4,30,T('sözcük','word'))+Z.ar(4,58,26,58)+Z.box(26,42,44,32,L?'ΔΣ'+L:'≫')+Z.ar(70,58,90,58)+Z.t(66,88,B+' bit')+Z.box(90,42,50,32,'IDAC')+Z.w([140,58],[222,58])+(fp?Z.dot(178,58)+Z.cv(178,58,46,'C'+sb('P'))+Z.gnd(178,104):'')+Z.box(222,42,44,32,T('halka','ring'))+Z.ar(266,58,296,58)+Z.t(4,152,T('basamak ','step ')+eng(df,'Hz'))+Z.t(4,174,'f'+sb('s')+' = '+eng(fs,'Hz')));
 const jh=Math.sqrt(PI*df*df/12/fs/fu)/W0,al=[0,1,2].map(l=>J(l,fs)),es=(()=>{const d=j*W0*Math.sqrt(12*4e7*fu/PI);return Math.log2(A/d)})(),fN=fu*fo/4e7;
 $('#dsmOut').innerHTML=kv(T('DAC basamağı','DAC step'),eng(df,'Hz'))+(L===0?kv2(T('Titreme','Jitter'),'√(πΔf²/12f<sub>s</sub>f<sub>u</sub>)/2πf₀ = '+eng(jh,'s'),eng(j,'s')):kv(T('Titreme','Jitter'),eng(j,'s'),j>1e-12?'bad':'good'))+kv(T('Düz · 1. · 2. derece','Plain · 1st · 2nd order'),al.map(v=>eng(v,'s')).join(' · '))+kv(T('Aynı titreme için 40 MHz\'te düz DAC','Plain DAC at 40 MHz for the same jitter'),fx(es,1)+' bit')+kv(T('Aşırı örnekleme f<sub>s</sub>/2f<sub>u</sub>','Oversampling f<sub>s</sub>/2f<sub>u</sub>'),fx(fs/2/fu,0)+'×',fs/2/fu<50&&L?'bad':'good')
  +(fp?kv(T('C<sub>P</sub> · faz payından yediği','C<sub>P</sub> · phase margin it costs'),eng(1/(TAU*rv*fp),'F')+' · '+fx(deg(Math.atan(fu/fp)),1)+'°'):'')+kv(T('Oransal yolun akımı (40 MHz referans)','Proportional path current (40 MHz reference)'),'2πf<sub>u</sub>N/K<sub>CCO</sub> = '+eng(TAU*fN/Kc,'A'))}
seg('#vL',dsm);on('vA vB vS vP vU vO vK vR',dsm);

const hepsi=[tit,kil,tip,yak,alg,bol,tas,orn,olu,cik,gur,ara,hal,hcr,tam,bes,pfd,pom,sdt,say,kar,dsm],yap=fn=>{try{fn()}catch(e){console.error(fn.name,e)}};
// ekrana yaklaşan modül hesaplanır; dil değişince görünenler yenilenir, kalanlar sırası gelince
const taze=new Set(),goz=new IntersectionObserver(z=>{for(const q of z)if(q.isIntersecting&&!taze.has(q.target.id)){taze.add(q.target.id);yap(hepsi.find(f=>f.name===q.target.id))}},{rootMargin:'600px 0px'});
hepsi.forEach(f=>goz.observe($('#'+f.name)));
// boşta kalan zamanda gerisi de sırayla hesaplanır; gözlemci çalışmasa da sayfa dolar
let sira=0;const kalan=()=>{clearTimeout(sira);const f=hepsi.find(f=>!taze.has(f.name));if(f){sira=setTimeout(()=>{if(!taze.has(f.name)){taze.add(f.name);yap(f)}kalan()},40)}};setTimeout(kalan,300);
document.addEventListener('langchange',()=>{const v=[...taze];taze.clear();v.forEach(id=>{const e=$('#'+id),r=e.getBoundingClientRect();if(r.bottom>-600&&r.top<innerHeight+600){taze.add(id);yap(hepsi.find(f=>f.name===id))}else{goz.unobserve(e);goz.observe(e)}});kalan()});
"""

CSS = ""
