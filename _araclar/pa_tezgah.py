"""PA Tezgâhı: güç kuvvetlendiricisi (PA) ders notlarına bağlı etkileşimli modüller.

On altı modül, serinin 22 dersini kapsar: iletim açısı, F, E ve J sınıfları, yük çekme ve gömme,
transistör ve yük doğrusu, geniş bant uyum, Doherty, yük modülasyonlu dengeli PA, outphasing,
zarf izleme, ön bozma, dağıtılmış PA, nötrleme ve kararlılık, kazanç zinciri ve birleştirme,
dizi ve EIRP. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana verilir.
Değerler öğretim amaçlı örnektir. Ortak JS yardımcıları analog.py, rfic_tezgah.py ve
mikrodalga_tezgah.py'den alınır.
"""

from etkilesimli import COMMON_JS, head
import mikrodalga_tezgah as MT
import rfic_tezgah as RT

N = "../../ders-notlari/pa/"


def _ln(codes):
    return " · ".join(f'<a href="{N}{c.lower()}.html">{c}</a>' for c in codes)


_f = MT._f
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

    mods = [("aci", "1", "İletim açısı", "Conduction angle"), ("fsin", "2", "F sınıfı", "Class F"),
            ("esin", "3", "E sınıfı", "Class E"), ("jsin", "4", "J sınıfı", "Class J"),
            ("yuk", "5", "Yük çekme", "Load pull"), ("trz", "6", "Transistör", "Device"),
            ("uyum", "7", "Uyum", "Matching"), ("doh", "8", "Doherty", "Doherty"),
            ("lmba", "9", "LMBA", "LMBA"), ("ofz", "10", "Outphasing", "Outphasing"),
            ("zarf", "11", "Zarf izleme", "Envelope tracking"), ("dpd", "12", "Ön bozma", "Predistortion"),
            ("dag", "13", "Dağıtılmış PA", "Distributed PA"), ("notr", "14", "Nötrleme", "Neutralization"),
            ("zinc", "15", "Zincir", "Chain"), ("dizi", "16", "Dizi", "Array")]
    nav = "".join(f'<a href="#{i}">{n} · {t(a, e)}</a>' for i, n, a, e in mods)
    body = head(t, b, t("Araçlar · Güç kuvvetlendiricisi", "Tools · Power amplifiers"), "PA <em>Tezgâhı</em>", "PA <em>Bench</em>",
                "Güç kuvvetlendiricisi serisinin 22 dersine bağlı etkileşimli eşlikçi. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana durur: dalga biçiminin sayısal Fourier çözümlemesi, düğüm analizi, kuplör çözümü ya da istatistiksel ortalama. Aradaki fark, formülün neyi dışarıda bıraktığını gösterir.",
                "An interactive companion to all 22 lectures of the power amplifier series. Each module shows the hand formula from the lecture notes next to the page's own calculation: numerical Fourier analysis of the waveform, nodal analysis, a coupler solution or a statistical average. The difference shows what the formula leaves out.")
    body += f"""
<nav class="jump" style="margin-top:26px">{nav}</nav>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>"""

    body += sec("aci", "1", "İletim açısı: A, AB, B ve C", "Conduction angle: A, AB, B and C",
                "Sakin akım iletim açısını belirler. Drain akımı örneklenip Fourier bileşenlerine ayrılır ve kapalı formüllerle karşılaştırılır; harmonikler kısa devre sayılır. İkinci grafikte kutuplama ve yük sabit tutulup sürüş azaltılır: tepe verimi yüksek olan sınıf, geri çekilmede de daha iyidir.",
                "The quiescent current sets the conduction angle. The drain current is sampled, split into Fourier components and compared with the closed-form expressions; harmonics are assumed shorted. In the second plot bias and load stay fixed while the drive is reduced: the class with the higher peak efficiency also does better in back-off.",
                _seg("aS", [(k, t(k + " sınıfı", "Class " + k)) for k in ("A", "AB", "B", "C")]), 190,
                _f("aV", "V<sub>DD</sub> (V)", 5) + _f("aVk", "V<sub>k</sub> (V)", 0) + _f("aI", "I<sub>max</sub> (mA)", 500)
                + _f("aIq", "I<sub>Q</sub> (mA)", 125) + _f("aBo", t("Geri çekilme (dB)", "Back-off (dB)"), 6),
                [("aciP1", 300), ("aciP2", 300)], ["PA-01", "PA-02", "PG-03"],
                "Düğmeler I<sub>Q</sub>'yu ayarlar: A için I<sub>max</sub>/2, AB için I<sub>max</sub>/4, B için 0, C için −I<sub>max</sub>/4. Ara değerleri elle yazabilirsin; düğme girilen değerin sınıfını gösterir. Eksi I<sub>Q</sub>, kutuplamanın eşiğin altında olduğu anlamına gelir.", "The buttons set I<sub>Q</sub>: I<sub>max</sub>/2 for A, I<sub>max</sub>/4 for AB, 0 for B and −I<sub>max</sub>/4 for C. You can also type any value in between; the highlighted button follows it. A negative I<sub>Q</sub> means the bias is below threshold.")

    body += sec("fsin", "2", "F sınıfı: harmonikle biçimlendirme", "Class F: harmonic shaping",
                "Akım yarım sinüs, gerilime ise tek harmonikler eklenir. Sayfa, gerilim sıfırın altına inmeden temel bileşeni en büyük yapan harmonik oranlarını arayarak bulur ve kapalı formülle karşılaştırır. Üçüncü harmonik işin çoğunu yapar; sonrakiler giderek daha az kazandırır.",
                "The current is a half sine while odd harmonics are added to the voltage. The page searches for the harmonic ratios that maximize the fundamental without letting the voltage drop below zero, and compares the result with the closed form. The third harmonic does most of the work; each further one brings less.",
                _seg("fsM", [("1", t("Yalnız f₀", "f₀ only")), ("2", "+3f₀"), ("3", "+3f₀, 5f₀"), ("4", "+3f₀, 5f₀, 7f₀")]), 190,
                _f("fV", "V<sub>DD</sub> (V)", 5) + _f("fVk", "V<sub>k</sub> (V)", 0) + _f("fI", "I<sub>max</sub> (mA)", 500),
                [("fsinP1", 300), ("fsinP2", 300)], ["PA-03"])

    body += sec("esin", "3", "E sınıfı: anahtar ve sıfır gerilimde kapanma", "Class E: a switch closing at zero voltage",
                "Anahtar, üstündeki gerilim ve eğimi sıfırken kapanır. İletim açısı seçilince dalga biçimleri sayısal olarak integre edilir; yük direnci, paralel kapasite ve seri reaktans bunlardan çıkar. Açı küçüldükçe gerilim tepesi düşer, akım tepesi ve gereken kapasite büyür.",
                "The switch closes when both its voltage and its slope are zero. For a chosen conduction angle the waveforms are integrated numerically, and the load resistance, shunt capacitance and series reactance follow. A smaller angle lowers the voltage peak but raises the current peak and the required capacitance.",
                "", 190,
                _f("eA", t("Kapalı kalma açısı (°)", "Closed angle (°)"), 160) + _f("eV", "V<sub>DD</sub> (V)", 28) + _f("eP", "P<sub>out</sub> (W)", 50)
                + _f("eF", "f (GHz)", 1) + _f("eC", t("Transistörün C<sub>out</sub>'u (pF)", "Device C<sub>out</sub> (pF)"), 4),
                [("esinP1", 300), ("esinP2", 300)], ["PA-04"])

    body += sec("jsin", "4", "J sınıfı ve sürekli modlar", "Class J and continuous modes",
                "Temel bileşendeki reaktans, ikinci harmonikteki ters işaretli reaktansla dengelenirse B sınıfının gücü ve verimi değişmez. α bu aileyi tarar. İkinci harmonik yükü ideal değerinden kaydırınca gerilim sıfırı keser; sayfa, sürüşün ne kadar azaltılması gerektiğini dalga biçiminden bulur.",
                "If the reactance at the fundamental is balanced by one of opposite sign at the second harmonic, class B power and efficiency are unchanged. α sweeps this family. Moving the second-harmonic load away from its ideal value pushes the voltage below zero; the page finds from the waveform how far the drive must be reduced.",
                "", 190,
                _f("jA", "α (−1…1)", 1) + _f("jK", t("2. harmonik yükü / ideal", "2nd-harmonic load / ideal"), 1) + _f("jV", "V<sub>DD</sub> (V)", 28)
                + _f("jI", "I<sub>max</sub> (A)", 2) + _f("jF", "f (GHz)", 2),
                [("jsinP1", 300), ("jsinP2", 300)], ["PA-05", "PG-03"])

    body += sec("yuk", "5", "Yük çekme eğrileri ve gömme", "Load-pull contours and embedding",
                "Akım kaynağı düzleminde eş güç eğrileri iki yaydan oluşur: sabit direnç (akım sınırı) ve sabit iletkenlik (gerilim sınırı). Çıkış kapasitesi ve bağlantı endüktansı bu eğrileri döndürür. Paket düzleminde girdiğin yük içeri taşınır, gerçekte hangi gücü verdiği hesaplanır.",
                "At the current-generator plane, equal-power contours consist of two arcs: constant resistance (current limit) and constant conductance (voltage limit). Output capacitance and bond inductance rotate them. The load you enter at the package plane is carried inside and the power it really delivers is computed.",
                "", 190,
                _f("yV", "V<sub>DD</sub> − V<sub>k</sub> (V)", 24) + _f("yI", "I<sub>max</sub> (A)", 2.4) + _f("yC", "C<sub>out</sub> (pF)", 1.5) + _f("yL", "L (nH)", 0.2)
                + _f("yF", "f (GHz)", 6) + _f("yD", t("Eğri (dB)", "Contour (dB)"), 1) + _f("yR", "R<sub>L</sub> (Ω)", 12) + _f("yX", "X<sub>L</sub> (Ω)", 0) + _f("yZ", "Z₀ (Ω)", 20),
                [("yukP1", 330)], ["PA-01", "PG-01", "PC-02"])

    body += sec("trz", "6", "Transistör seçimi: gerilim, akım ve yük", "Choosing a device: voltage, current and load",
                "Aynı güç yüksek gerilimle alınırsa yük direnci büyür, akım ve çevre küçülür. Tuzaklar GaN'da dizi kaydırır ve akımı azaltır; bu yüzden DC eğrisinden okunan güç yoğunluğuna yüksek beslemede ulaşılamaz. Paralel ve yığın bağlama aynı gücü çok farklı yük dirençleriyle verir.",
                "Delivering the same power at a higher voltage raises the load resistance and shrinks the current and periphery. In GaN, traps shift the knee and reduce the current, so the power density read off the DC curves is out of reach at high supply. Paralleling and stacking give the same power with very different load resistances.",
                "", 190,
                _f("tP", "P (W)", 30) + _f("tV", "V<sub>DD</sub> (V)", 28) + _f("tVk", "V<sub>k</sub> (V)", 5) + _f("tJ", "I<sub>max</sub> (A/mm)", 1)
                + _f("tC", "C<sub>ds</sub> (pF/mm)", 0.25) + _f("tF", "f (GHz)", 6) + _f("tN", t("Transistör sayısı", "Number of devices"), 4)
                + _f("tA", t("Diz kayması (V/V)", "Knee shift (V/V)"), 0.1) + _f("tB", t("Akım kaybı (%/V)", "Current loss (%/V)"), 0.4),
                [("trzP1", 300), ("trzP2", 300)], ["PG-02", "PC-03", "PD-01"])

    body += sec("uyum", "7", "RC hedefine geniş bant uyum", "Broadband matching to an RC target",
                "Transistörün istediği yük R ile C'nin paralel eşdeğeridir ve frekansla değişir. Merkez frekansta kusursuz bir L kesimi zinciri kurulur, sonra bant boyunca iki hedefe göre yansıması hesaplanır: sabit empedans varsayımı iyimserdir. Dolu eğri, aynı topolojinin eleman değerleri RC hedefine göre aranınca ne kazanıldığını gösterir. Bode-Fano, kayıpsız sonsuz ağın bile geçemeyeceği sınırdır.",
                "The load a transistor wants is a parallel RC equivalent that varies with frequency. A chain of L sections, exact at the center frequency, is evaluated across the band against two targets: assuming a fixed impedance is optimistic. The solid curve shows what the same topology gains when its element values are searched against the RC target. Bode-Fano is the limit even an infinite lossless network cannot beat.",
                "", 190,
                _f("uR", "R<sub>p</sub> (Ω)", 40) + _f("uC", "C<sub>p</sub> (pF)", 0.6) + _f("u1", "f₁ (GHz)", 6) + _f("u2", "f₂ (GHz)", 12)
                + _f("uN", t("L kesimi sayısı", "Number of L sections"), 2) + _f("uQ", "Q<sub>L</sub>", 15),
                [("uyumP1", 300), ("uyumP2", 300)], ["PC-02", "PD-01", "PD-02"])

    body += sec("doh", "8", "Doherty ve ortalama verim", "Doherty and average efficiency",
                "Kırılma noktası, yardımcı transistörün açıldığı genliktir; 0,5 klasik eşit Doherty'dir. Verim eğrisi zarfın dağılımıyla ağırlıklandırılır: Rayleigh dağılımlı, tepesi kırpılmış bir işaretin ortalama gücü, ortalama DC güce bölünür. Tek noktadan okunan verim bu ortalamayı tutmaz.",
                "The breakpoint is the amplitude at which the auxiliary device turns on; 0.5 is the classic symmetric Doherty. The efficiency curve is weighted by the envelope statistics: average output power of a clipped Rayleigh signal divided by average DC power. Reading the efficiency at one point does not give this average.",
                "", 190,
                _f("oB", t("Kırılma noktası (0.2–0.9)", "Breakpoint (0.2–0.9)"), 0.5) + _f("oP", "PAPR (dB)", 8) + _f("oR", t("Ana R<sub>opt</sub> (Ω)", "Main R<sub>opt</sub> (Ω)"), 50) + _f("oW", t("Ortalama çıkış (W)", "Average output (W)"), 5),
                [("dohP1", 300), ("dohP2", 300)], ["PG-03", "PC-01", "PC-03"])

    body += sec("lmba", "9", "Yük modülasyonlu dengeli PA (LMBA)", "Load-modulated balanced amplifier (LMBA)",
                "Çıkış kuplörünün yalıtılmış kapısına bir kontrol işareti verilir. Dört kapılı kuplör sayısal olarak çözülür: iki ana transistör aynı yükü görür ve bu yük, kontrol akımının genliği ve fazıyla abağın her yerine taşınabilir. Kontrol gücü kaybolmaz, çıkışa eklenir.",
                "A control signal is injected into the isolated port of the output coupler. The four-port coupler is solved numerically: both main transistors see the same load, and the amplitude and phase of the control current can move it anywhere on the chart. The control power is not lost; it adds to the output.",
                "", 190,
                _f("lK", "I<sub>c</sub>/I<sub>b</sub>", 0.3) + _f("lF", t("Faz (°)", "Phase (°)"), 0) + _f("lZ", "Z₀ (Ω)", 50) + _f("lE", t("Kontrol PA verimi (%)", "Control PA efficiency (%)"), 50),
                [("lmbaP1", 330), ("lmbaP2", 330)], ["PG-06"])

    body += sec("ofz", "10", "Outphasing ve Chireix reaktansı", "Outphasing and the Chireix reactance",
                "İki transistör sabit genlikte çalışır, çıkış gücünü aralarındaki faz ayarlar. Reaktans olmadan verim B sınıfıyla aynıdır; bütün kazanç birleştiricideki iki küçük reaktanstan gelir. Tolerans, eğrinin yüksek geri çekilmede ne kadar oynadığını gösterir. Sabit sürüşte PAE, kazanç az ise hızla düşer.",
                "Two transistors run at constant amplitude while the phase between them sets the output power. Without the reactances the efficiency equals class B; the whole benefit comes from two small reactances in the combiner. The tolerance shows how much the curve moves in deep back-off. With constant drive, PAE falls quickly if the gain is low.",
                "", 190,
                _f("xX", "X/R", 1.3) + _f("xB", t("Geri çekilme (dB)", "Back-off (dB)"), 8) + _f("xT", t("Reaktans toleransı (%)", "Reactance tolerance (%)"), 20) + _f("xG", t("Tepe kazancı (dB)", "Peak gain (dB)"), 12),
                [("ofzP1", 330), ("ofzP2", 330)], ["PC-04", "PD-02"])

    body += sec("zarf", "11", "Zarf izleme", "Envelope tracking",
                "Sayfa 64 taşıyıcılı bir OFDM zarfı üretir, tepesini kırpar ve beslemeyi zarfa göre ayarlar. Taban, beslemenin dize inmesini önler. Yavaş zarf, işaretin üstünde kalan dar bantlı bir beslemedir: modülatörün işi kolaylaşır, kazancın bir kısmı gider. Son söz modülatör verimindedir.",
                "The page generates a 64-carrier OFDM envelope, clips its peaks and shapes the supply to follow it. The floor keeps the supply above the knee. The slow envelope is a narrowband supply that stays above the signal: it eases the modulator's job and gives up part of the gain. The modulator efficiency has the last word.",
                "", 190,
                _f("zP", "PAPR (dB)", 9) + _f("zT", t("Taban (tepenin %'si)", "Floor (% of peak)"), 10) + _f("zV", t("Tepe besleme (V)", "Peak supply (V)"), 28)
                + _f("zM", t("Modülatör verimi (%)", "Modulator efficiency (%)"), 70) + _f("zB", t("Yavaş zarf bandı / işaret bandı", "Slow bandwidth / signal bandwidth"), 0.2),
                [("zarfP1", 300), ("zarfP2", 300)], ["PC-05"],
                "İşaret her açılışta aynıdır; sayılar kısa bir örnekten geldiği için ders notundaki uzun kayıttan birkaç puan ayrılabilir.",
                "The signal is the same on every load; because it is a short sample, the numbers can differ by a few points from the long record in the notes.")

    body += sec("dpd", "12", "Doğrusallık ve ön bozma", "Linearity and predistortion",
                "Yumuşak sıkışan ve fazı dönen bir PA iki tonla sürülür. C/I, çıkışın Fourier bileşenlerinden bulunur. Ön bozma tersi alınmış eğriyi uygular, ama genlik ve faz hatası düzeltmeyi sınırlar. Doyma aşılamaz: ideal sınırlayıcı, ön bozmanın ulaşabileceği en iyi durumdur.",
                "A PA with soft compression and phase rotation is driven by two tones; C/I comes from the Fourier components of the output. Predistortion applies the inverse curve, but amplitude and phase errors limit the correction. Saturation cannot be passed: an ideal limiter is the best predistortion can reach.",
                "", 190,
                _f("pP", t("Rapp p", "Rapp p"), 1.2) + _f("pF", t("AM-PM (°)", "AM-PM (°)"), 35) + _f("pB", t("Çıkış geri çekilmesi (dB)", "Output back-off (dB)"), 5)
                + _f("pG", t("Düzeltme genlik hatası (dB)", "Correction amplitude error (dB)"), 0.5) + _f("pT", t("Düzeltme faz hatası (°)", "Correction phase error (°)"), 3),
                [("dpdP1", 300), ("dpdP2", 300)], ["PG-05", "PC-02"])

    body += sec("dag", "13", "Dağıtılmış PA: sonlandırmasız drain hattı", "Distributed PA: drain line without termination",
                "Drain hattının empedansı her hücreden sonra düşer, böylece bütün akımlar aynı gerilimle çıkışa akar. Boyutlar kapalı formülle bulunur; ardından gerçek hat parçaları ve C<sub>ds</sub> ile düğüm analizi yapılır ve her hücrenin gördüğü yük hesaplanır. Sürüş, hiçbir hücre gerilim sınırını aşmayacak kadar kısılır; bu yüzden tek bir uyumsuz hücre bütün gücü düşürür.",
                "The drain line impedance steps down after each cell so that all currents flow to the output at the same voltage. Sizes come from a closed form; nodal analysis with real line sections and C<sub>ds</sub> then gives the load each cell sees. The drive is reduced until no cell exceeds its voltage limit, so a single mismatched cell lowers the total power.",
                "", 190,
                _f("nN", t("Hücre sayısı (2–12)", "Number of cells (2–12)"), 6) + _f("nV", "V<sub>DD</sub> (V)", 20) + _f("nZ", t("İlk hat Z₁ (Ω)", "First line Z₁ (Ω)"), 100) + _f("nR", "R<sub>L</sub> (Ω)", 50)
                + _f("nK", t("Hat Z çarpanı", "Line Z scale"), 1.2) + _f("nD", t("Drain gecikmesi (ps)", "Drain delay (ps)"), 3.5) + _f("nG", t("Kapı gecikmesi (ps)", "Gate delay (ps)"), 8) + _f("nF", "f (GHz)", 8),
                [("dagP1", 300), ("dagP2", 300)], ["PG-04", "PD-03"],
                "Transistör: 20 V'ta 80 Ω·mm ve 2.5 W/mm, 0.25 pF/mm (VARSAYIM). Burada bütün hatlar aynı gecikmeyi paylaşır; PD-03'te her hat ayrı ayrı en iyilenir.", "Device: 80 Ω·mm and 2.5 W/mm at 20 V, 0.25 pF/mm (ASSUMPTION). Here all lines share one delay; PD-03 optimizes each line separately.")

    body += sec("notr", "14", "Nötrleme, kararlılık ve kazanç sınırı", "Neutralization, stability and the gain limit",
                "Diferansiyel çiftte çapraz bağlı C<sub>N</sub>, C<sub>gd</sub> geri beslemesini siler. K ve en yüksek kazanç, transistörün Y parametrelerinden hesaplanır. K &lt; 1 iken gösterilen değer kullanılabilir kazanç değil, MSG'dir. Kayıpsız gömmeyle ulaşılabilecek sınır tek taraflı kazanç U'dan gelir.",
                "In a differential pair, cross-coupled C<sub>N</sub> cancels the C<sub>gd</sub> feedback. K and the maximum gain are computed from the device Y parameters. For K &lt; 1 the value shown is MSG, not usable gain. The limit reachable with lossless embedding follows from the unilateral gain U.",
                "", 190,
                _f("qG", "g<sub>m</sub> (mS)", 60) + _f("qS", "C<sub>gs</sub> (fF)", 60) + _f("qD", "C<sub>gd</sub> (fF)", 20) + _f("qR", "R<sub>g</sub> (Ω)", 8)
                + _f("qO", "g<sub>ds</sub> (mS)", 5) + _f("qF", "f (GHz)", 28) + _f("qN", "C<sub>N</sub> (fF)", 18),
                [("notrP1", 300), ("notrP2", 300)], ["PC-02", "PD-04", "PD-05"])

    body += sec("zinc", "15", "Kazanç, PAE zinciri ve güç birleştirme", "Gain, PAE chain and power combining",
                "Transistörün kazancı f<sub>max</sub>'a yaklaştıkça erir ve sürüş gücü PAE'yi yer. Zincir, çıkıştan geriye doğru kat kat toplanır: her sürücü, sonraki katın girişini ve ara kaybı karşılar. İkinci grafik birleştirme kaybının sayıyla nasıl büyüdüğünü gösterir; ağaç birleştirici her ikiye katlamada bir seviye ekler.",
                "Device gain melts away as the frequency approaches f<sub>max</sub> and the drive power eats PAE. The chain is summed backwards from the output: each driver supplies the next stage's input plus the interstage loss. The second plot shows how combining loss grows with count; a tree combiner adds one level per doubling.",
                "", 190,
                _f("cM", "f<sub>max</sub> (GHz)", 250) + _f("cF", "f (GHz)", 60) + _f("cS", t("Sıkışma (dB)", "Compression (dB)"), 3) + _f("cE", "η<sub>D</sub> (%)", 35)
                + _f("cN", t("Kat sayısı", "Number of stages"), 4) + _f("cI", t("Ara kayıp (dB)", "Interstage loss (dB)"), 1) + _f("cO", t("Çıkış ağı kaybı (dB)", "Output network loss (dB)"), 0.7)
                + _f("cK", t("Birleştirilen PA (2ᵏ)", "Combined PAs (2ᵏ)"), 8) + _f("cL", t("Seviye başına kayıp (dB)", "Loss per level (dB)"), 0.5),
                [("zincP1", 300), ("zincP2", 300)], ["PC-01", "PG-04", "PD-04"])

    body += sec("dizi", "16", "Dizi: EIRP, eleman sayısı ve PA gücü", "Array: EIRP, element count and PA power",
                "EIRP eleman sayısının karesiyle artar. Bu yüzden büyük dizide PA küçülür, ama her elemanın sabit ek tüketimi toplanır. En az DC güç, PA'ların harcadığı ile ek devrelerin harcadığının eşit olduğu yerdedir. Sayfa bütün tam sayıları dener ve kapalı formülle karşılaştırır.",
                "EIRP grows with the square of the element count. The PA therefore shrinks in a large array, but the fixed overhead of every element adds up. DC power is lowest where the PAs and the overhead circuits consume the same amount. The page tries every integer and compares the result with the closed form.",
                "", 190,
                _f("rE", "EIRP (dBm)", 60) + _f("rN", "N", 256) + _f("rG", t("Eleman kazancı (dBi)", "Element gain (dBi)"), 5) + _f("rH", t("PA verimi (%)", "PA efficiency (%)"), 20) + _f("rO", t("Eleman başına ek güç (W)", "Overhead per element (W)"), 0.15),
                [("diziP1", 300), ("diziP2", 300)], ["PC-01", "PC-03", "PD-06"])

    return body + "<script>{" + COMMON_JS + RT.HELPERS + RT.ZLIB + MT.BASE + JS + "}</script>"


JS = r"""
const cexp=a=>{const e=Math.exp(a[0]);return[e*Math.cos(a[1]),e*Math.sin(a[1])]},cs=(a,k)=>[a[0]*k,a[1]*k];
const cf=(a,d=1)=>fx(a[0],d)+(a[1]<0?' − j':' + j')+fx(Math.abs(a[1]),d);
const p10=x=>10*Math.log10(x),dbm=w=>p10(w*1e3),clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),pct=(v,d=1)=>fx(100*v,d)+' %';
const NF=2048,TH=[...Array(NF)].map((_,i)=>TAU*i/NF-PI),mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
const harm=(w,n)=>{let c=0,s=0;for(let i=0;i<w.length;i++){c+=w[i]*Math.cos(n*TH[i]);s+=w[i]*Math.sin(n*TH[i])}return[2*c/w.length,2*s/w.length]};
const on=(ids,fn)=>ids.split(' ').forEach(i=>$('#'+i).addEventListener('input',fn));
const cl=(y,lo,hi)=>y.map(v=>v>=lo&&v<=hi?v:NaN);
const every=(a,k)=>a.filter((_,i)=>i%k===0);
// Smith abağı: verilen merkez ve yarıçapta ızgara
const smg=(cx,cy,R,id,ttl)=>{let s=`<defs><clipPath id="${id}"><circle cx="${cx}" cy="${cy}" r="${R}"/></clipPath></defs><g clip-path="url(#${id})">`;
 for(const r of [0.2,0.5,1,2,5])s+=`<circle class="${r===1?'smg1':'smg'}" cx="${cx+R*r/(1+r)}" cy="${cy}" r="${R/(1+r)}"/>`;
 for(const x of [0.2,0.5,1,2,5])for(const g of [1,-1])s+=`<circle class="${x===1?'smg1':'smg'}" cx="${cx+R}" cy="${cy-g*R/x}" r="${R/x}"/>`;
 return s+`<line class="smg1" x1="${cx-R}" x2="${cx+R}" y1="${cy}" y2="${cy}"/></g><circle class="smg1" cx="${cx}" cy="${cy}" r="${R}"/>`+(ttl?`<text x="${cx}" y="18" text-anchor="middle">${ttl}</text>`:'')};
const z2g=(z,z0)=>cdiv(csub(z,[z0,0]),cadd(z,[z0,0]));
const spath=(gs,cx,cy,R,c)=>`<path class="${c}" d="${gs.map((g,i)=>(i?'L':'M')+(cx+R*g[0]).toFixed(1)+' '+(cy-R*g[1]).toFixed(1)).join('')}"/>`;
const spt=(g,cx,cy,R,c,l,dx=8,dy=-8)=>`<circle class="${c}" cx="${(cx+R*g[0]).toFixed(1)}" cy="${(cy-R*g[1]).toFixed(1)}" r="5"/>`+(l?`<text x="${(cx+R*g[0]+dx).toFixed(1)}" y="${(cy-R*g[1]+dy).toFixed(1)}">${l}</text>`:'');
const lgd=(x,y,it)=>it.map(([c,l],i)=>`<line class="${c}" x1="${x}" x2="${x+24}" y1="${y+i*18}" y2="${y+i*18}"/><text x="${x+30}" y="${y+4+i*18}">${l}</text>`).join('');
// ortak PA çekirdeği: besleme şoku ve transistör, çıkış düğümü (78,70)
const core=(l='')=>{const m=Z.mos(60,100,false,false,'');return Z.rail(62,94,18)+ZR.lv(78,18,48,'')+Z.w([78,66],m.top)+m.s+Z.gnd(...m.bot)+Z.dot(78,70)+Z.t(8,96,'V'+sb('gs'))+(l?Z.t(6,150,l,'cap'):'')};

// ================================================================ 1. iletim açısı
const four=(q,p,st=1)=>{let a=0,b1=0;for(let i=0;i<NF;i+=st){const c=Math.cos(TH[i]),v=Math.max(q+p*c,0);a+=v;b1+=v*c}return[a*st/NF,2*b1*st/NF]};
function bo_eff(q,p0,bo,V1,Vdd){const f0=four(q,p0,8)[1],tg=f0*10**(-bo/20);let lo=0,hi=p0;for(let k=0;k<24;k++){const m=(lo+hi)/2;four(q,m,8)[1]<tg?lo=m:hi=m}const [a,b]=four(q,hi,8);return{eta:0.5*b*b*V1/f0/(a*Vdd),pdc:a*Vdd,pout:0.5*b*b*V1/f0}}
function aci(){const Vd=P('#aV',5),Vk=P('#aVk',0),Im=P('#aI',500)/1e3,Iq=Math.min(P('#aIq',125)/1e3,Im*0.5),bo=Math.max(0,P('#aBo',6)),V1=Vd-Vk,p=Im-Iq,al=Iq>=Im/2?TAU:2*Math.acos(clamp(-Iq/p,-1,1));
 const k=1-Math.cos(al/2),hI0=Im/TAU*(2*Math.sin(al/2)-al*Math.cos(al/2))/k,hI1=Im/TAU*(al-Math.sin(al))/k,[I0,I1]=four(Iq,p),R=V1/I1,Pm=V1*I1/2,eta=Pm/(I0*Vd);
 const x=every(TH,8).map(deg),i=every(TH,8).map(a=>1e3*Math.max(Iq+p*Math.cos(a),0)),v=every(TH,8).map(a=>Vd-V1*Math.cos(a));
 plot($('#aciP1'),{x0:-180,x1:180,y0:0,y1:Im*1400,xl:T('faz (°)','phase (°)'),yl:'i_D (mA)',y2:{y0:0,y1:2.8*Vd,l:'v_DS (V)'},lgl:1,s:[{x,y:i,c:'s1',l:'i_D'},{x,y:v,c:'s2',l:'v_DS',ax:2}],h:[{v:I0*1e3,c:'vm'}]});
 const b=rng(0,14,43),cur=(q)=>b.map(z=>100*bo_eff(q,Im-q,z,V1,Vd).eta);const me=cur(Iq);
 plot($('#aciP2'),{x0:-14,x1:0,y0:0,y1:85,xl:T('tepe güce göre çıkış (dB)','output relative to peak (dB)'),yl:T('drain verimi (%)','drain efficiency (%)'),lgl:1,s:[{x:b.map(z=>-z),y:me,c:'s2',l:T('seçilen','selected')},{x:b.map(z=>-z),y:cur(0),c:'s1',l:T('B sınıfı','class B')},{x:b.map(z=>-z),y:cur(Im/2),c:'s3',l:T('A sınıfı','class A')}],v:[{v:-bo,c:'vm'}]});
 let hot=0,hp=0;for(let z=0;z<=14;z+=0.1){const e=bo_eff(Iq,p,z,V1,Vd),h=e.pdc-e.pout;if(h>hp){hp=h;hot=z}}if(Iq*Vd>hp){hp=Iq*Vd;hot=99}
 const cls=al>TAU-1e-6?'A':al>PI+1e-3?'AB':al>PI-1e-3?'B':'C',e=bo_eff(Iq,p,bo,V1,Vd);
 $$('#aS button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===cls));
 draw('#aciSch',190,core()+Z.w([78,70],[120,70])+Z.ch(120,70,30,'')+Z.w([150,70],[250,70])+Z.dot(190,70)+Z.w([190,70],[190,82])+Z.box(166,82,48,34,'f₀')+Z.w([190,116],[190,130])+Z.gnd(190,130)+Z.w([250,70],[250,80])+Z.rv(250,80,46,'')+Z.w([250,126],[250,130])+Z.gnd(250,130)+Z.t(206,58,'R = '+fx(R,1)+' Ω')+Z.t(104,176,T('harmonikler kısa devre','harmonics shorted'),'cap')+Z.t(8,176,T(cls+' sınıfı','class '+cls),'ttl'));
 $('#aciOut').innerHTML=kv(T('Sınıf ve iletim açısı','Class and conduction angle'),cls+' · '+fx(deg(al),0)+'°')+kv2('I<sub>DC</sub>',fx(hI0*1e3,1)+' mA',fx(I0*1e3,1)+' mA')+kv2('I₁',fx(hI1*1e3,1)+' mA',fx(I1*1e3,1)+' mA')+kv('R<sub>opt</sub> = (V<sub>DD</sub> − V<sub>k</sub>)/I₁',fx(R,1)+' Ω')
  +kv('P<sub>out</sub>',fx(dbm(Pm),2)+' dBm · '+eng(Pm,'W'))+kv2(T('Drain verimi','Drain efficiency'),pct(V1*hI1/2/(hI0*Vd)),pct(eta))+kv(fx(bo,1)+' dB '+T('geride verim','back-off efficiency'),pct(e.eta))+kv(T('En çok ısındığı yer','Hottest point'),(hot>90?T('sürüş yokken','with no drive'):fx(hot,1)+' dB '+T('geride','back-off'))+' · '+eng(hp,'W'))}
// sınıf düğmeleri I_Q'yu yazar; I_max değişince I_Q/I_max oranı (ve sınıf) korunur
let aQ=0.25;const aSet=()=>{$('#aIq').value=+(aQ*P('#aI',500)).toFixed(2)};
$$('#aS button').forEach(x=>x.addEventListener('click',()=>{aQ={A:0.5,AB:0.25,B:0,C:-0.25}[x.dataset.v];aSet();aci()}));
$('#aIq').addEventListener('input',()=>{aQ=P('#aIq',125)/P('#aI',500)});$('#aI').addEventListener('input',()=>{if(P('#aI',0)>0)aSet()});
on('aV aVk aI aIq aBo',aci);

// ================================================================ 2. F sınıfı
const fcache={};
function fopt(m){if(fcache[m])return fcache[m];const n=241,c=[...Array(m)].map((_,k)=>rng(0,PI,n).map(a=>Math.cos((2*k+1)*a)));const pk=b=>{let mx=-9;for(let i=0;i<n;i++){let s=c[0][i];for(let k=1;k<m;k++)s+=b[k-1]*c[k][i];if(s>mx)mx=s}return mx};
 let b=Array(m-1).fill(0);if(m>1){let D=[[]];for(let k=1;k<m;k++)D=D.flatMap(d=>[-1,-.5,0,.5,1].map(v=>[...d,v]));let st=0.2,f=pk(b);while(st>1e-5){let bi=null,bf=f-1e-12;for(const d of D){const q=b.map((v,k)=>v+st*d[k]),g=pk(q);if(g<bf){bf=g;bi=q}}if(bi){b=bi;f=bf}else st/=2}}
 return fcache[m]={g:1/pk(b),b}}
function fsin(){const m=+segv('#fsM'),Vd=P('#fV',5),Vk=P('#fVk',0),Im=P('#fI',500)/1e3,V=Vd-Vk,o=fopt(m),h=2*m-1,gh=n=>{const k=(n+1)/2;return 2/((k+1)*Math.tan(PI/(2*(k+1))))},V1=o.g*V,I1=Im/2,I0=Im/PI,R1=V1/I1,Po=V1*I1/2,eta=Po/(Vd*I0);
 const A=every(TH,8),x=A.map(deg),v=A.map(a=>Vd-V1*(Math.cos(a)+o.b.reduce((s,q,k)=>s+q*Math.cos((2*k+3)*a),0))),i=A.map(a=>1e3*Im*Math.max(Math.cos(a),0));
 plot($('#fsinP1'),{x0:-180,x1:180,y0:0,y1:Im*1400,xl:T('faz (°)','phase (°)'),yl:'i_D (mA)',y2:{y0:0,y1:2.8*Vd,l:'v_DS (V)'},lgl:1,s:[{x,y:i,c:'s1',l:'i_D'},{x,y:v,c:'s2',l:'v_DS',ax:2}]});
 const hs=[1,3,5,7,9,11,13,15];plot($('#fsinP2'),{x0:1,x1:15,y0:70,y1:112,xl:T('en yüksek harmonik','highest harmonic'),yl:T('ideal verim (%)','ideal efficiency (%)'),lgl:0,s:[{x:hs,y:hs.map(n=>100*PI/4*gh(n)),c:'s1',l:T('kapalı formül','closed form')},{x:[1,3,5,7],y:[1,2,3,4].map(k=>100*PI/4*fopt(k).g),c:'s2d',l:T('arama sonucu','search result')}],h:[{v:100,c:'ref'}],v:[{v:h+1e-6,c:'vz'}]});
 draw('#fsinSch',190,core()+Z.w([78,70],[104,70])+(m>1?Z.box(104,54,58,32,m>2?'3f₀…':'3f₀'):Z.w([104,70],[162,70]))+Z.w([162,70],[258,70])+Z.dot(200,70)+Z.w([200,70],[200,82])+Z.box(176,82,48,34,'f₀')+Z.w([200,116],[200,130])+Z.gnd(200,130)+Z.w([258,70],[258,80])+Z.rv(258,80,46,'')+Z.w([258,126],[258,130])+Z.gnd(258,130)+(m>1?Z.t(104,44,T('tek: açık','odd: open'),'cap'):'')+Z.t(168,170,T('çift: kısa','even: short'),'cap')+Z.t(206,58,'R₁ = '+fx(R1,1)+' Ω'));
 $('#fsinOut').innerHTML=kv2('V₁/(V<sub>DD</sub> − V<sub>k</sub>)',fx(gh(h),3),fx(o.g,3))+kv(T('Harmonik oranları (V₁\'e göre)','Harmonic ratios (to V₁)'),o.b.length?o.b.map((q,k)=>(2*k+3)+'f₀: '+fx(q,3)).join(' · '):'—')+kv('R₁ = V₁/(I<sub>max</sub>/2)',fx(R1,1)+' Ω')+kv('P<sub>out</sub>',fx(dbm(Po),2)+' dBm')
  +kv2(T('Drain verimi','Drain efficiency'),pct(PI/4*gh(h)*V/Vd),pct(eta))+kv(T('B sınıfına göre güç','Power over class B'),'+'+fx(p10(o.g),2)+' dB')+kv(T('Sınır (sonsuz harmonik)','Limit (infinite harmonics)'),'4/π = 1.273 · 100 %')}
seg('#fsM',fsin);on('fV fVk fI',fsin);

// ================================================================ 3. E sınıfı
function clsE(dg,n=1201){const al=dg*PI/180,ph=Math.atan((Math.cos(al)-1)/(TAU-al+Math.sin(al))),a=-1/Math.sin(ph),th=rng(0,TAU,n),d=th[1];
 const q=th.map(x=>x>al?(x-al)+a*(Math.cos(al+ph)-Math.cos(x+ph)):0),isw=th.map(x=>x<=al?1+a*Math.sin(x+ph):0),mn=y=>{let s=0;for(let i=1;i<n;i++)s+=(y[i]+y[i-1])/2;return s*d/TAU},wC=mn(q),v=q.map(z=>z/wC);
 const vr=2*mn(v.map((z,i)=>z*Math.cos(th[i]))),vi=-2*mn(v.map((z,i)=>z*Math.sin(th[i]))),Io=cs(cexp([0,ph-PI/2]),-a),Zl=cdiv([vr,vi],Io);
 return{th,v,isw,a,ph,wC,R:2/a/a,Zl,vpk:Math.max(...v),ipk:Math.max(...isw),i2:mn(isw.map(z=>z*z))}}
let eCurve;
function esin(){const dg=clamp(P('#eA',160),60,240),Vd=P('#eV',28),Po=P('#eP',50),f=P('#eF',1)*1e9,Cd=P('#eC',4)*1e-12,w=TAU*f,o=clsE(dg),Id=Po/Vd,k=Vd*Vd/Po,R=o.R*k,C=o.wC/k/w,X=o.Zl[1]*k,fm=o.wC/k/TAU/Cd;
 plot($('#esinP1'),{x0:0,x1:360,y0:0,y1:Math.max(4,o.ipk*1.15),xl:T('faz (°)','phase (°)'),yl:'i_S / I_DC',y2:{y0:0,y1:Math.max(4,o.vpk*1.15),l:'v / V_DD'},s:[{x:o.th.map(deg),y:o.isw,c:'s1',l:'i_S'},{x:o.th.map(deg),y:o.v,c:'s2',l:'v',ax:2}]});
 if(!eCurve){const d=rng(80,230,51);eCurve={d,o:d.map(z=>clsE(z,601))}}
 plot($('#esinP2'),{x0:80,x1:230,y0:1,y1:8,xl:T('kapalı kalma açısı (°)','closed angle (°)'),yl:T('tepe / DC','peak / DC'),y2:{y0:0,y1:2.5,l:'ωC·V²/P'},s:[{x:eCurve.d,y:eCurve.o.map(z=>z.vpk),c:'s2',l:T('gerilim tepesi','voltage peak')},{x:eCurve.d,y:eCurve.o.map(z=>z.ipk),c:'s1',l:T('akım tepesi','current peak')},{x:eCurve.d,y:cl(eCurve.o.map(z=>z.wC),0,2.5),c:'s3',l:'ωC·V²/P',ax:2}],v:[{v:dg,c:'vm'}]});
 draw('#esinSch',190,Z.rail(56,88,18)+ZR.lv(72,18,46,'')+Z.w([72,64],[72,84])+Z.dot(72,70)+`<path d="M72 84L${72+16} 110M72 114V130"/>`+Z.dot(72,84)+Z.dot(72,114)+Z.gnd(72,130)+Z.t(32,104,'S')+Z.w([72,70],[122,70])+Z.dot(122,70)+Z.cv(122,70,60,'C')+Z.gnd(122,130)+Z.w([122,70],[132,70])+ZR.lh(132,70,44,'L₀')+Z.ch(176,70,30,'C₀')+ZR.lh(206,70,44,'jX')+Z.rv(250,70,60,'R')+Z.gnd(250,130)+Z.t(8,176,'C = '+eng(C,'F')+' · R = '+fx(R,1)+' Ω'));
 $('#esinOut').innerHTML=kv('φ · a',fx(deg(o.ph),1)+'° · '+fx(o.a,3))+kv2('R = 2V²/(a²P)',T('%50 klasik: ','50% classic: ')+fx(0.577*k,2)+' Ω',fx(R,2)+' Ω')+kv2('C',T('%50 klasik: ','50% classic: ')+eng(0.1836/(w*0.5768*k),'F'),eng(C,'F'))+kv('X/R · L<sub>X</sub>',fx(X/R,2)+' · '+eng(X/w,'H'))
  +kv(T('Gerilim tepesi','Voltage peak'),fx(o.vpk,2)+' × V<sub>DD</sub> = '+fx(o.vpk*Vd,1)+' V')+kv(T('Akım tepesi','Current peak'),fx(o.ipk,2)+' × I<sub>DC</sub> = '+fx(o.ipk*Id,2)+' A')+kv(T('R<sub>on</sub> kaybı (1 Ω başına)','R<sub>on</sub> loss (per 1 Ω)'),eng(o.i2*Id*Id,'W'))+kv(T('C<sub>out</sub> ile en yüksek frekans','Highest frequency with C<sub>out</sub>'),eng(fm,'Hz'),fm<f?'bad':'good')}
on('eA eV eP eF eC',esin);

// ================================================================ 4. J sınıfı
const jback=(x1,x2)=>{let mx=0;const a=0.5*2,b=2/(3*PI)*2;for(let i=0;i<NF;i+=4){const t=TH[i],v=a*(Math.cos(t)-x1*Math.sin(t))-b*x2*Math.sin(2*t);if(v>mx)mx=v}return Math.min(1,1/mx)};
function jsin(){const al=clamp(P('#jA',1),-1,1),k=P('#jK',1),Vd=P('#jV',28),Im=P('#jI',2),f=P('#jF',2)*1e9,Ro=2*Vd/Im,x2i=-al*3*PI/8,x2=x2i*k,s=jback(al,x2);
 const A=every(TH,8),v=A.map(t=>Vd*(1-s*((Math.cos(t)-al*Math.sin(t))-2/(3*PI)*2*x2*Math.sin(2*t)))),i=A.map(t=>s*Im*Math.max(Math.cos(t),0));
 const vf=TH.map(t=>1-s*((Math.cos(t)-al*Math.sin(t))-2/(3*PI)*2*x2*Math.sin(2*t))),cf_=TH.map(t=>s*Math.max(Math.cos(t),0)),V1=harm(vf,1),I1=harm(cf_,1),Pn=-(V1[0]*I1[0]+V1[1]*I1[1])/2,eta=Pn/mean(cf_),Po=Pn*Vd*Im;
 plot($('#jsinP1'),{x0:-180,x1:180,y0:0,y1:Im*1.8,xl:T('faz (°)','phase (°)'),yl:'i_D (A)',y2:{y0:0,y1:3.3*Vd,l:'v_DS (V)'},lgl:1,s:[{x:A.map(deg),y:i,c:'s1',l:'i_D'},{x:A.map(deg),y:v,c:'s2',l:'v_DS',ax:2}]});
 const a=rng(-1,1,81);plot($('#jsinP2'),{x0:-1,x1:1,y0:0,y1:110,xl:T('temel bileşende X₁/R_opt','X₁/R_opt at the fundamental'),yl:T('verim (%)','efficiency (%)'),lgl:1,s:[{x:a,y:a.map(z=>78.54*jback(z,-z*3*PI/8)),c:'s1',l:T('X₂ birlikte','X₂ tracks')},{x:a,y:a.map(z=>78.54*jback(z,x2)),c:'s2',l:T('X₂ sabit','X₂ fixed')},{x:a,y:a.map(z=>78.54*jback(z,0)),c:'s3',l:T('X₂ = 0','X₂ = 0')}],v:[{v:al+(al===-1?1e-6:al===1?-1e-6:0),c:'vm'}]});
 draw('#jsinSch',190,core()+Z.w([78,70],[130,70])+Z.dot(130,70)+Z.cv(130,70,60,'C'+sb('ds'),'par')+Z.gnd(130,130)+Z.w([130,70],[190,70])+Z.box(190,50,66,42,'Z(f)')+Z.w([223,92],[223,130])+Z.gnd(223,130)+Z.t(8,168,'Z₁ = '+cf([Ro,al*Ro],1)+' Ω')+Z.t(8,184,'Z₂ = '+cf([0,x2*Ro],1)+' Ω'));
 $('#jsinOut').innerHTML=kv('R<sub>opt</sub> = 2V<sub>DD</sub>/I<sub>max</sub>',fx(Ro,1)+' Ω')+kv('Z₁ = R<sub>opt</sub>(1 + jα)',cf([Ro,al*Ro],1)+' Ω')+kv2('Z₂','−jα(3π/8)R = '+cf([0,x2i*Ro],1)+' Ω',cf([0,x2*Ro],1)+' Ω')+kv(T('Gerilim tepesi','Voltage peak'),fx(Math.max(...vf),2)+' × V<sub>DD</sub>')
  +kv(T('İzin verilen sürüş','Allowed drive'),pct(s,0),s<0.97?'bad':'good')+kv2(T('Drain verimi','Drain efficiency'),'78.5 %',pct(eta))+kv('P<sub>out</sub>',fx(dbm(Po),1)+' dBm')+kv(T('Z₂\'yi tek başına veren C','C that alone gives Z₂'),x2<0?eng(1/(2*TAU*f*-x2*Ro),'F'):'—')}
on('jA jK jV jI jF',jsin);

// ================================================================ 5. yük çekme
function yuk(){const V=P('#yV',24),Im=P('#yI',2.4),C=P('#yC',1.5)*1e-12,L=P('#yL',0.2)*1e-9,w=TAU*P('#yF',6)*1e9,D=Math.max(0.05,P('#yD',1)),ZL=[P('#yR',12),P('#yX',0)],z0=P('#yZ',20),Ro=2*V/Im,Pm=V*Im/4;
 const out=z=>csub(cinv(csub(cinv(z),[0,w*C])),[0,w*L]),inn=z=>cinv(cadd(cinv(cadd(z,[0,w*L])),[0,w*C]));
 const cont=d=>{const k=10**(-d/10),s=rng(-1,1,40).map(x=>x*Math.sqrt(1-k*k));return[...s.map(x=>[k,x]),...s.map(x=>cinv([k,x])),[k,s[0]]].map(z=>cs(z,Ro))};
 const pw=z=>{const a=cabs(z);return a<=Ro?(Im/2)**2*z[0]/2:V*V/2*z[0]/a/a},zi=inn(ZL),Pg=pw(zi),zb=out([Ro,0]);
 const R=138,cy=172,c1=180,c2=540;let s=smg(c1,cy,R,'yS1',T('akım kaynağı düzlemi','current-generator plane'))+smg(c2,cy,R,'yS2',T('paket düzlemi','package plane'));
 for(const [d,c] of [[D,'s2'],[2*D,'s1'],[3*D,'s3']]){const z=cont(d);s+=spath(z.map(q=>z2g(q,z0)),c1,cy,R,c)+spath(z.map(q=>z2g(out(q),z0)),c2,cy,R,c)}
 s+=spt(z2g([Ro,0],z0),c1,cy,R,'ph','R'+sb('opt'))+spt(z2g(zb,z0),c2,cy,R,'ph','')+spt(z2g(zi,z0),c1,cy,R,'pz','')+spt(z2g(ZL,z0),c2,cy,R,'pz','Z'+sb('L'))+lgd(330,280,[['s2','−'+fx(D,1)+' dB'],['s1','−'+fx(2*D,1)+' dB'],['s3','−'+fx(3*D,1)+' dB']]);
 $('#yukP1').innerHTML=s;const k=10**(-D/10);
 draw('#yukSch',190,Z.isrc(50,50,80,'')+Z.w([50,50],[50,40],[110,40])+Z.w([50,130],[50,140],[250,140])+Z.dot(110,40)+Z.cv(110,40,100,'C'+sb('out'),'par')+Z.w([110,40],[140,40])+ZR.lh(140,40,60,'L','par')+Z.w([200,40],[250,40],[250,60])+Z.rv(250,60,50,'')+Z.w([250,110],[250,140])+Z.t(214,30,'Z'+sb('L'))+Z.t(20,164,T('kesikli: paket düzlemi','dashed: package plane'),'cap')+'<path class="dash" d="M212 20V150"/>'+Z.t(66,180,'Z'+sb(T('iç','int'))+' = '+cf(zi,1)+' Ω'));
 $('#yukOut').innerHTML=kv('R<sub>opt</sub> = 2V/I<sub>max</sub>',fx(Ro,1)+' Ω')+kv(T('Paket düzleminde en iyi yük','Best load at the package plane'),cf(zb,1)+' Ω')+kv(T('En yüksek güç VI<sub>max</sub>/4','Maximum power VI<sub>max</sub>/4'),fx(dbm(Pm),1)+' dBm')+kv(T('Akım kaynağının gördüğü yük','Load seen by the current source'),cf(zi,1)+' Ω')+kv(T('Bu yükle güç','Power with this load'),fx(dbm(Pg),1)+' dBm',p10(Pm/Pg)>1?'bad':'good')
  +kv(T('Kayıp','Loss'),fx(p10(Pm/Pg),2)+' dB')+kv(cabs(zi)<=Ro?T('Sınır: akım','Limit: current'):T('Sınır: gerilim','Limit: voltage'),'|Z| = '+fx(cabs(zi)/Ro,2)+' R<sub>opt</sub>')+kv(T('−'+fx(D,1)+' dB için reaktans payı','Reactance margin for −'+fx(D,1)+' dB'),'±'+fx(Math.sqrt(1-k*k),2)+' R<sub>opt</sub>')}
on('yV yI yC yL yF yD yR yX yZ',yuk);

// ================================================================ 6. transistör
function trz(){const Pw=P('#tP',30),V=P('#tV',28),Vk=P('#tVk',5),J=P('#tJ',1),Cm=P('#tC',0.25)*1e-12,w=TAU*P('#tF',6)*1e9,n=Math.max(1,Math.round(P('#tN',4))),a=P('#tA',0.1),b=P('#tB',0.4)/100;
 const I=4*Pw/(V-Vk),R=2*(V-Vk)/I,pd=(V-Vk)*J/4,W=Pw/pd,pt=v=>Math.max(0,(v-Vk-a*v)*J*(1-b*v)/4),Wt=Pw/pt(V),vk=Vk+a*V,Rt=2*(V-vk)/(J*(1-b*V)*Wt),Q=w*Cm*Wt*Rt;
 const v=logsp(Math.max(3,Vk*1.3),100,80);plot($('#trzP1'),{x0:v[0],x1:100,xlog:1,xf:z=>fx(z,0),y0:0,y1:75,xl:'V_DD (V)',yl:'R_opt (Ω)',lgl:1,s:[[Pw/3,'s3'],[Pw,'s2'],[Pw*3,'s1']].map(([p,c])=>({x:v,y:cl(v.map(z=>z>Vk?(z-Vk)**2/(2*p):NaN),0,75),c,l:eng(p,'W',2)})),h:[{v:50,c:'ref'}],v:[{v:V,c:'vm'}]});
 const u=rng(Vk+1,60,80);plot($('#trzP2'),{x0:0,x1:60,y0:0,y1:Math.max(4,(60-Vk)*J/4*1.05),xl:'V_DD (V)',yl:'W/mm',lgl:1,s:[{x:u,y:u.map(z=>(z-Vk)*J/4),c:'s1',l:T('DC eğrisinden','from DC curves')},{x:u,y:u.map(pt),c:'s2',l:T('tuzaklarla','with traps')}],v:[{v:V,c:'vm'}]});
 const m1=Z.mos(36,96),m2=Z.mos(86,96),s1=Z.mos(200,126),s2=Z.mos(200,74);
 draw('#trzSch',190,m1.s+m2.s+Z.w(m1.top,[54,60],[104,60],m2.top)+Z.dot(78,60)+Z.w([78,60],[78,40])+Z.gnd(...m1.bot)+Z.gnd(...m2.bot)+Z.t(36,30,T('paralel','parallel'),'ttl')+s1.s+s2.s+Z.w(s1.top,s2.bot)+Z.w(s2.top,[218,40])+Z.gnd(...s1.bot)+Z.t(186,30,T('yığın','stack'),'ttl')+Z.t(20,172,'R = '+fx(R/n,2)+' Ω')+Z.t(180,184,'R = '+fx(R*n,1)+' Ω'));
 $('#trzOut').innerHTML=kv('I<sub>max</sub> = 4P/(V<sub>DD</sub> − V<sub>k</sub>)',fx(I,2)+' A')+kv('R<sub>opt</sub>',fx(R,2)+' Ω · 50 Ω : '+fx(50/R,1))+kv2(T('Güç yoğunluğu','Power density'),fx(pd,2)+' W/mm',fx(pt(V),2)+' W/mm')+kv2(T('Gereken çevre','Required periphery'),fx(W,2)+' mm',fx(Wt,2)+' mm')
  +kv(T('B sınıfı verim, tuzaklarla','Class B efficiency with traps'),pct(PI/4*(1-vk/V)))+kv(T('Çıkış Q\'su ωC<sub>ds</sub>R','Output Q, ωC<sub>ds</sub>R'),fx(Q,2))+kv(n+T(' transistör paralel',' devices in parallel'),fx(n*Pw,0)+' W · '+fx(R/n,2)+' Ω')+kv(n+T(' transistör yığın',' devices stacked'),fx(n*Pw,0)+' W · '+fx(R*n,1)+' Ω')}
on('tP tV tVk tJ tC tF tN tA tB',trz);

// ================================================================ 7. uyum
const ladder=(x,up,f)=>{const w=TAU*f;let z=[50,0];for(let k=0;k<x.length-1;k+=2){const L=[0,w*x[k]],C=[0,w*x[k+1]];if(up){z=cadd(cinv(cadd(cinv(z),C)),L)}else{z=cinv(cadd(cinv(cadd(z,L)),C))}}return cadd(z,[0,w*x[x.length-1]])};
const mc={};
function mopt(o,n,up,f1,f2,Rp,Cp){const key=[n,f1,f2,Rp,Cp].join();if(mc[key])return mc[key];const F=rng(f1,f2,15),T_=F.map(f=>cinv([1/Rp,-TAU*f*Cp])),J=x=>{let m=0;for(let i=0;i<15;i++){const z=ladder(x,up,F[i]),t=T_[i];m=Math.max(m,cabs(cdiv(csub(z,t),cadd(z,[t[0],-t[1]]))))}return m};
 let s=7;const rn=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648};let x=[...o.ph.flat(),o.Lx],c=J(x),st=.3;for(let i=0;i<5000;i++){const y=x.map(v=>rn()<.5?v*Math.exp(st*(2*rn()-1)):v),d=J(y);if(d<c){x=y;c=d;st=Math.min(.5,st*1.3)}else st=Math.max(1e-3,st*.985);if(i%1000===999)st=.3}return mc[key]=x}
function uyum(){const Rp=P('#uR',40),Cp=P('#uC',0.6)*1e-12,f1=P('#u1',6)*1e9,f2=Math.max(P('#u2',12)*1e9,f1*1.01),n=clamp(Math.round(P('#uN',2)),1,8),QL=P('#uQ',15),RL=50,f0=Math.sqrt(f1*f2),w0=TAU*f0;
 const tgt=f=>cinv([1/Rp,-TAU*f*Cp]),z0=tgt(f0),Rs=z0[0],up=RL>=Rs,rt=up?RL/Rs:Rs/RL,r1=rt**(1/n),q=Math.sqrt(Math.max(0,r1-1));
 const net=(f,ql)=>{const w=TAU*f;let z=[RL,0],e=1,ph=[];let R=RL;for(let k=0;k<n;k++){const hi=up?R:R*r1,lo=up?R/r1:R,L=q*lo/w0,C=q/hi/w0;const ser=()=>{const y=cadd(z,[w*L/ql,w*L]);e*=z[0]/y[0];z=y},sh=()=>{z=cinv(cadd(cinv(z),[0,w*C]))};if(up){sh();ser();R=lo}else{ser();sh();R=hi}ph.push([L,C])}const es=e,Lx=z0[1]/w0,y=cadd(z,[w*Lx/ql,w*Lx]);e*=z[0]/y[0];return{z:y,e,es,ph,Lx}};
 const G=(z,t)=>cabs(cdiv(csub(z,t),cadd(z,[t[0],-t[1]]))),F=rng(f1*0.8,f2*1.15,161),A=F.map(f=>db(Math.max(1e-3,G(net(f,1e9).z,tgt(f))))),O=mopt(net(f0,1e9),n,up,f1,f2,Rp,Cp),Co=F.map(f=>db(Math.max(1e-3,G(ladder(O,up,f),tgt(f))))),B=F.map(f=>db(Math.max(1e-3,G(net(f,1e9).z,z0)))),inb=F.map(f=>f>=f1&&f<=f2),wr=(a)=>Math.max(...a.filter((_,i)=>inb[i])),BF=-PI/((f2-f1)*TAU*Rp*Cp)*20/Math.LN10;
 plot($('#uyumP1'),{x0:F[0]/1e9,x1:F[160]/1e9,y0:-45,y1:15,xl:'f (GHz)',yl:T('yansıma (dB)','reflection (dB)'),lgl:1,s:[{x:F.map(z=>z/1e9),y:B,c:'s1d',l:T('sabit hedef','fixed target')},{x:F.map(z=>z/1e9),y:A,c:'s2d',l:T('RC transistör','RC device')},{x:F.map(z=>z/1e9),y:Co,c:'s2',l:T('RC\'ye iyileştirilmiş','optimized for RC')}],h:[{v:BF,c:'vz'}],v:[{v:f1/1e9,c:'vm'},{v:f2/1e9,c:'vm'}]});
 const K=[1,2,3,4,5,6],eh=(r,k,Q)=>1/(1+Math.sqrt(Math.max(0,r**(1/k)-1))/Q)**k;
 const lo=Math.floor(100*Math.min(eh(20,1,QL),eh(rt,1,QL))/10)*10;plot($('#uyumP2'),{x0:1,x1:6,y0:lo,y1:100,xl:T('L kesimi sayısı','number of L sections'),yl:T('ağ verimi (%)','network efficiency (%)'),s:[[rt,'s2',T('bu oran ','this ratio ')+fx(rt,1)],[10,'s1',T('oran 10','ratio 10')],[20,'s3',T('oran 20','ratio 20')]].map(([r,c,l])=>({x:K,y:K.map(k=>100*eh(r,k,QL)),c,l})),v:[{v:Math.min(n,6)+(n===1?1e-6:0),c:'vm'}]});
 const o=net(f0,QL),x=o.ph[0];
 let sc=Z.isrc(30,56,64,'')+Z.w([30,56],[30,44],[66,44])+Z.w([30,120],[30,134],[262,134])+Z.dot(66,44)+Z.cv(66,44,90,'C'+sb('p'),'par')+Z.w([66,44],[84,44])+ZR.lh(84,44,44,'')+Z.w([128,44],[140,44])+ZR.lh(140,44,44,'L')+Z.w([184,44],[262,44],[262,60])+Z.dot(200,44)+Z.cv(200,44,90,'C')+Z.rv(262,60,50,'')+Z.w([262,110],[262,134])+Z.t(240,36,'50 Ω')+`<rect class="unit" x="136" y="20" width="98" height="122" rx="6"/>`+Z.t(170,158,'× '+n,'ttl')+Z.t(8,180,T('istenen: ','target: ')+cf(z0,1)+' Ω');draw('#uyumSch',190,sc);
 $('#uyumOut').innerHTML=kv(T('İstenen yük, f₀ = ','Target load, f₀ = ')+fx(f0/1e9,2)+' GHz',cf(z0,1)+' Ω')+kv(T('Dönüşüm oranı · kesim Q\'su','Transformation ratio · section Q'),fx(rt,2)+' · '+fx(q,2))+kv(T('Yüke en yakın kesim','Section nearest the load'),eng(x[0],'H')+' · '+eng(x[1],'F'))+kv2(T('L kesimlerinin verimi','L-section efficiency'),pct(eh(rt,n,QL)),pct(o.es))
  +kv(T('Telafi bobiniyle ağ kaybı','Network loss with compensation coil'),fx(-p10(o.e),2)+' dB')+kv2(T('Bant içi en kötü yansıma','Worst in-band reflection'),T('sabit hedef ','fixed target ')+fx(wr(B),1)+' dB',fx(wr(A),1)+' dB')+kv(T('RC hedefine iyileştirilince','After optimizing for the RC target'),fx(wr(Co),1)+' dB','good')+kv(T('Bode-Fano sınırı','Bode-Fano limit'),fx(BF,1)+' dB')+kv(T('En kötü uyumsuzluk kaybı','Worst mismatch loss'),fx(-p10(1-10**(wr(A)/10)),2)+' → '+fx(-p10(1-10**(wr(Co)/10)),2)+' dB')}
on('uR uC u1 u2 uN uQ',uyum);

// ================================================================ 8. Doherty
const eD=(v,b)=>v<=b?PI/4*v/b:PI/4*v*v/(v*b+v-b);
const ray=(papr,pdc)=>{const g=10**(papr/20),n=4000;let po=0,pd=0;for(let i=0;i<n;i++){const e=(i+0.5)*5/n,p=2*e*Math.exp(-e*e),v=Math.min(e/g,1);po+=p*v*v;pd+=p*pdc(v)}return[po/pd,po*5/n]};
function doh(){const b=clamp(P('#oB',0.5),0.2,0.9),pa=clamp(P('#oP',8),0,14),R=P('#oR',50),Pw=P('#oW',5),dA=()=>2,dB=v=>4/PI*v,dD=v=>v<=b?4/PI*b*v:4/PI*(v*b+v-b),mA=ray(pa,dA)[0],mB=ray(pa,dB)[0],[mD,pn]=ray(pa,dD);
 const z=rng(0,14,113),x=z.map(q=>-q),V=z.map(q=>10**(-q/20));plot($('#dohP1'),{x0:-14,x1:0,y0:0,y1:85,xl:T('tepe güce göre çıkış (dB)','output relative to peak (dB)'),yl:T('drain verimi (%)','drain efficiency (%)'),lgl:1,s:[{x,y:V.map(v=>100*eD(v,b)),c:'s2',l:'Doherty'},{x,y:V.map(v=>25*PI*v),c:'s1',l:T('B sınıfı','class B')},{x,y:V.map(v=>50*v*v),c:'s3',l:T('A sınıfı','class A')}],v:[{v:-pa,c:'vm',l:T('ortalama','average')},{v:20*Math.log10(b),c:'vz'}]});
 const u=rng(0.01,1,120);plot($('#dohP2'),{x0:0,x1:1,y0:0,y1:1.5,xl:T('çıkış genliği (tepe = 1)','output amplitude (peak = 1)'),yl:T('gerilim, akım (göreli)','voltage, current (relative)'),y2:{y0:0,y1:R/b*1.5,l:T('ana yük (Ω)','main load (Ω)')},lgl:1,s:[{x:u,y:u.map(v=>Math.min(1,v/b)),c:'s1',l:T('ana gerilim','main voltage')},{x:u,y:u,c:'s1d',l:T('ana akım','main current')},{x:u,y:u.map(v=>Math.max(0,(v-b)/(1-b))),c:'s3',l:T('yardımcı akım','auxiliary current')},{x:u,y:u.map(v=>R*Math.min(1/b,1/v)),c:'s2',l:T('ana yük','main load'),ax:2}]});
 draw('#dohSch',190,Z.w([6,95],[26,95])+Z.dot(26,95)+Z.w([26,95],[26,50],[50,50])+Z.w([26,95],[26,140],[36,140])+ZR.tl(36,140,34,'λ/4')+Z.w([70,140],[84,140])+Z.box(50,32,62,36,T('ana','main'))+Z.box(84,122,62,36,T('yard.','aux.'))+Z.w([112,50],[136,50])+ZR.tl(136,50,54,'λ/4')+Z.w([190,50],[214,50],[214,140],[146,140])+Z.dot(214,95)+Z.w([214,95],[262,95],[262,100])+Z.rv(262,100,46,'')+Z.gnd(262,146)+Z.t(244,86,'R'+sb('L'))+Z.t(30,182,T('yardımcı '+fx(20*Math.log10(b),1)+' dB\'de açılır','auxiliary turns on at '+fx(20*Math.log10(b),1)+' dB'),'cap'));
 const vm=10**(-pa/20);
 $('#dohOut').innerHTML=kv(T('İkinci verim tepesi','Second efficiency peak'),fx(20*Math.log10(b),1)+' dB')+kv(T('Güç payı ana : yardımcı','Power split main : auxiliary'),fx(b/(1-b)<1?1:b/(1-b),2)+' : '+fx(b/(1-b)<1?(1-b)/b:1,2))+kv(T('Ana yük: tepe → geri çekilme','Main load: peak → back-off'),fx(R,0)+' → '+fx(R/b,0)+' Ω')+kv2(T('Doherty ortalama verim','Doherty average efficiency'),pct(eD(vm,b))+T(' (tek nokta)',' (one point)'),pct(mD))
  +kv2(T('B sınıfı ortalama','Class B average'),pct(PI/4*vm),pct(mB))+kv2(T('A sınıfı ortalama','Class A average'),pct(0.5*vm*vm),pct(mA))+kv(T('Doherty ısısı','Doherty heat'),fx(Pw/mD-Pw,1)+' W')+kv(T('B sınıfı ısısı','Class B heat'),fx(Pw/mB-Pw,1)+' W')}
on('oB oP oR oW',doh);

// ================================================================ 9. LMBA
function cpl(r,ph,Z0){const k=-1/Math.SQRT2,S=[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]].map((a,i)=>a.map((v,j)=>[k*v,k*([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]][i][j])])),q=1/Math.sqrt(Z0);
 const A=[1,2,3].map(i=>[1,2,3].map(j=>cs(csub([i===j?1:0,0],S[i][j]),q))),I=[[1,0],[0,1],cs(cexp([0,ph]),r)],B=I.map(z=>z.slice());
 for(let c=0;c<3;c++){let p=c;for(let i=c+1;i<3;i++)if(cabs(A[i][c])>cabs(A[p][c]))p=i;[A[c],A[p]]=[A[p],A[c]];[B[c],B[p]]=[B[p],B[c]];for(let i=c+1;i<3;i++){const f=cdiv(A[i][c],A[c][c]);for(let j=c;j<3;j++)A[i][j]=csub(A[i][j],cmul(f,A[c][j]));B[i]=csub(B[i],cmul(f,B[c]))}}
 const a=[[0,0],[0,0],[0,0],[0,0]];for(let i=2;i>=0;i--){let s=B[i];for(let j=i+1;j<3;j++)s=csub(s,cmul(A[i][j],a[j+1]));a[i+1]=cdiv(s,A[i][i])}
 const bb=S.map(r=>r.reduce((s,v,j)=>cadd(s,cmul(v,a[j])),[0,0])),V=a.map((v,i)=>cs(cadd(v,bb[i]),Math.sqrt(Z0))),pw=(v,i)=>0.5*(v[0]*i[0]+v[1]*i[1]);
 return{za:cdiv(V[1],I[0]),zb:cdiv(V[2],I[1]),pb:pw(V[1],I[0])+pw(V[2],I[1]),pc:pw(V[3],I[2]),po:0.5*cabs(bb[0])**2}}
function lmba(){const k=clamp(P('#lK',0.3),0,2),ph=P('#lF',0)*PI/180,Z0=P('#lZ',50),ec=P('#lE',50)/100,o=cpl(k,ph,Z0),hz=[Z0*(1-Math.SQRT2*k*Math.cos(ph)),-Z0*Math.SQRT2*k*Math.sin(ph)],g=z2g(o.za,Z0),g2=cabs(g)**2,R=145,cx=250,cy=172;
 let s=smg(cx,cy,R,'lmS','');for(const [m,c] of [[k,'s2'],[k/2,'s1'],[k*1.5,'s3']])s+=spath(rng(0,TAU,73).map(a=>z2g([Z0*(1-Math.SQRT2*m*Math.cos(a)),-Z0*Math.SQRT2*m*Math.sin(a)],Z0)).filter(q=>cabs(q)<1.02),cx,cy,R,c);
 s+=spt(g,cx,cy,R,'ph','Z'+sb('A'))+lgd(450,40,[['s1','I'+sb('c')+'/I'+sb('b')+' = '+fx(k/2,2)],['s2',fx(k,2)],['s3',fx(1.5*k,2)]])+`<text x="450" y="110" class="vl">${T('eğri: faz 0–360°','curve: phase 0–360°')}</text>`;$('#lmbaP1').innerHTML=s;
 const i=rng(0.04,1,240),bz=i.map(v=>Math.min(0.5/v,2)),v=i.map((q,j)=>q*bz[j]/0.5),pb=i.map((q,j)=>q*q*bz[j]),pc=bz.map((z,j)=>(z-1)**2/(4*z)*pb[j]),P0=pb[239]+pc[239],bo=pb.map((p,j)=>p10((p+pc[j])/P0)),eb=v.map(q=>PI/4*q),et=pb.map((p,j)=>100*(p+pc[j])/(p/eb[j]+pc[j]/ec)),at=x=>{let j=0;while(j<239&&bo[j]<x)j++;return et[j]};
 plot($('#lmbaP2'),{x0:-14,x1:0,y0:0,y1:90,xl:T('tepe güce göre çıkış (dB)','output relative to peak (dB)'),yl:T('verim (%)','efficiency (%)'),lgl:1,s:[{x:bo.map(q=>Math.max(q,-14)),y:cl(bo,-14,0.01).map((q,j)=>isNaN(q)?NaN:et[j]),c:'s2',l:T('LMBA, kontrol dahil','LMBA with control')},{x:bo.map(q=>Math.max(q,-14)),y:bo.map((q,j)=>q<-14?NaN:100*eb[j]),c:'s2d',l:T('yalnız ana çift','main pair only')},{x:rng(-14,0,60),y:rng(-14,0,60).map(q=>78.54*10**(q/20)),c:'s1',l:T('B sınıfı','class B')}]});
 draw('#lmbaSch',190,Z.box(10,44,36,90,'90°')+Z.w([0,60],[10,60])+Z.box(84,42,40,36,'A')+Z.box(84,100,40,36,'B')+Z.w([46,60],[84,60])+Z.w([46,118],[84,118])+Z.w([124,60],[166,60])+Z.w([124,118],[166,118])+Z.box(166,44,36,90,'90°')+Z.w([202,118],[270,118])+Z.out(270,118)+Z.w([202,60],[236,60],[236,40])+Z.box(204,6,64,34,'CSP')+Z.t(208,78,'I'+sb('c')+'∠φ')+Z.t(20,166,'Z'+sb('A')+' = Z'+sb('B')+' = '+cf(o.za,1)+' Ω'));
 $('#lmbaOut').innerHTML=kv2('Z<sub>A</sub>','Z₀(1 − √2·I<sub>c</sub>/I<sub>b</sub>·e<sup>jφ</sup>) = '+cf(hz,1)+' Ω',cf(o.za,1)+' Ω')+kv('Z<sub>B</sub>',cf(o.zb,1)+' Ω')+kv('|Γ|',fx(Math.sqrt(g2),3)+' · '+fx(p10(Math.max(g2,1e-9)),1)+' dB')+kv2('P<sub>csp</sub>/P<sub>'+T('ana','main')+'</sub>',g2<1?fx(g2/(1-g2),4):'—',fx(o.pc/o.pb,4))
  +kv(T('Güç dengesi: çıkış / toplam','Power balance: output / total'),fx(o.po/(o.pb+o.pc),4),Math.abs(o.po/(o.pb+o.pc)-1)<1e-6?'good':'bad')+kv(T('Tepede verim','Efficiency at peak'),fx(et[239],1)+' %')+kv(T('−6 dB ve −8 dB\'de','At −6 dB and −8 dB'),fx(at(-6),1)+' % · '+fx(at(-8),1)+' %')}
on('lK lF lZ lE',lmba);

// ================================================================ 10. outphasing
const oY=(p,xr)=>[2*Math.sin(p)**2,Math.sin(2*p)-(isFinite(xr)&&xr>0?1/xr:0)],oE=(bo,xr)=>{const y=oY(Math.asin(10**(-bo/20)),xr);return PI/4*y[0]/cabs(y)};
function ofz(){const xr=P('#xX',1.3),bo=Math.max(0,P('#xB',8)),tl=P('#xT',20)/100,G=10**(P('#xG',12)/10),ph=Math.asin(10**(-bo/20)),y=oY(ph,xr),e=oE(bo,xr),z=rng(0,14,141),x=z.map(q=>-q);
 plot($('#ofzP1'),{x0:-14,x1:0,y0:0,y1:130,xl:T('tepe güce göre çıkış (dB)','output relative to peak (dB)'),yl:T('verim (%)','efficiency (%)'),lgl:1,s:[{x,y:z.map(q=>100*oE(q,xr)),c:'s2',l:'X/R = '+fx(xr,2)},{x,y:z.map(q=>100*oE(q,xr*(1-tl))),c:'s4',l:'−'+fx(100*tl,0)+' %'},{x,y:z.map(q=>100*oE(q,xr*(1+tl))),c:'s2d',l:'+'+fx(100*tl,0)+' %'},{x,y:z.map(q=>78.54*10**(-q/20)),c:'s1',l:T('B sınıfı','class B')},{x,y:cl(z.map(q=>100*oE(q,xr)*(1-10**(q/10)/G)),0,100),c:'s3',l:T('PAE, sabit sürüş','PAE, fixed drive')}],v:[{v:-bo,c:'vm'}]});
 const gm=q=>cdiv(csub([1,0],q),cadd([1,0],q)),R=145,cx=250,cy=172,pp=rng(0.02,PI/2,120);let s=smg(cx,cy,R,'ofS','')+spath(pp.map(p=>gm(oY(p,xr))),cx,cy,R,'s1')+spath(pp.map(p=>{const q=oY(p,xr);return gm([q[0],-q[1]])}),cx,cy,R,'s2')+spt(gm(y),cx,cy,R,'pz','1')+spt(gm([y[0],-y[1]]),cx,cy,R,'ph','2')+lgd(450,40,[['s1',T('1. transistör','transistor 1')],['s2',T('2. transistör','transistor 2')]])+`<text x="450" y="96" class="vl">${T('Z₀ = R, eğri: faz','Z₀ = R, curve: phase')}</text>`;$('#ofzP2').innerHTML=s;
 const sn=1/xr,r1=sn<=1?[Math.asin(sn)/2,PI/2-Math.asin(sn)/2].map(p=>20*Math.log10(Math.sin(p))):null;
 draw('#ofzSch',190,Z.vsrc(30,90,'+φ')+Z.w([30,80],[30,40],[116,40])+Z.w([30,100],[30,120])+Z.gnd(30,120)+Z.dot(84,40)+ZR.lv(84,40,56,'')+Z.gnd(84,96)+Z.t(96,84,'jX')+Z.rh(116,40,68,'R'+sb('L'))+Z.w([184,40],[268,40],[268,80])+Z.dot(216,40)+Z.cv(216,40,56,'')+Z.gnd(216,96)+Z.t(180,84,'−jX')+Z.vsrc(268,90,'−φ')+Z.w([268,100],[268,120])+Z.gnd(268,120)+Z.t(20,168,'φ = '+fx(deg(ph),1)+'° · Y₁R = '+cf(y,2)));
 $('#ofzOut').innerHTML=kv2(T('Verim, ','Efficiency, ')+fx(bo,1)+T(' dB geride',' dB back-off'),T('reaktanssız ','no reactance ')+pct(PI/4*Math.sin(ph)),pct(e))+kv(T('Tepe güçte','At peak power'),pct(oE(0,xr)))+kv(T('Yükün gerçel olduğu güçler','Powers with a real load'),r1?fx(r1[1],1)+' · '+fx(r1[0],1)+' dB':T('yok (X < R)','none (X < R)'))+kv(T('Transistörün gördüğü yük','Load seen by a transistor'),cf(cinv(y),2)+' × R')
  +kv(T('−%','−')+fx(100*tl,0)+T(' reaktansla','% reactance'),pct(oE(bo,xr*(1-tl))))+kv(T('+%','+')+fx(100*tl,0)+T(' reaktansla','% reactance'),pct(oE(bo,xr*(1+tl))))+kv(T('PAE, sabit sürüş','PAE, fixed drive'),pct(e*(1-10**(bo/10)/G)))+kv(T('PAE, B sınıfı','PAE, class B'),pct(PI/4*Math.sin(ph)*(1-1/G)))}
on('xX xB xT xG',ofz);

// ================================================================ 11. zarf izleme
const NE=1024,ENV=(()=>{let s=20261;const rn=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648},g=()=>Math.sqrt(-2*Math.log(rn()+1e-12))*Math.cos(TAU*rn());const re=new Float64Array(NE),im=new Float64Array(NE);for(let k=-32;k<32;k++){const a=g(),b=g();for(let i=0;i<NE;i++){const t=TAU*(k+0.5)*i/NE,c=Math.cos(t),d=Math.sin(t);re[i]+=a*c-b*d;im[i]+=a*d+b*c}}const e=[...re].map((v,i)=>Math.hypot(v,im[i])),r=Math.sqrt(mean(e.map(v=>v*v)));return e.map(v=>v/r)})();
const CT=[...Array(NE)].map((_,i)=>Math.cos(TAU*i/NE)),ST=[...Array(NE)].map((_,i)=>Math.sin(TAU*i/NE));
const lowp=(x,K)=>{const y=new Float64Array(NE).fill(mean(x));for(let k=1;k<=K;k++){let a=0,b=0;for(let i=0;i<NE;i++){const j=(k*i)%NE;a+=x[i]*CT[j];b+=x[i]*ST[j]}a*=2/NE;b*=2/NE;for(let i=0;i<NE;i++){const j=(k*i)%NE;y[i]+=a*CT[j]+b*ST[j]}}return[...y]};
const slowE=(e,B)=>{const K=Math.round(B*64);if(K<1)return e.map(()=>Math.max(...e));let s=lowp(e,K);for(let n=0;n<50;n++){const d=lowp(e.map((v,i)=>Math.max(v-s[i],0)),K);s=s.map((v,i)=>v+1.6*d[i])}let m=0;e.forEach((v,i)=>{m=Math.max(m,v-s[i])});return s.map(v=>v+m)};
function zarf(){const pa=clamp(P('#zP',9),3,14),b=Math.max(0.001,P('#zT',10)/100),V=P('#zV',28),mo=P('#zM',70)/100,B=clamp(P('#zB',0.2),0,2),e=ENV.map(v=>Math.min(v/10**(pa/20),1)),v=e.map(q=>q+b*Math.exp(-q/b)),sl=slowE(e,B),e2=mean(e.map(q=>q*q)),eta=s=>PI/4*e2/mean(s.map((q,i)=>q*e[i])),eF=PI/4*e2/mean(e),eS=eta(v),eL=eta(sl);
 const ix=rng(0,319,320),x=ix.map(i=>i/16),sg=a=>ix.map(i=>a[i+300]*V);plot($('#zarfP1'),{x0:0,x1:20,y0:0,y1:V*1.45,xl:T('zaman (1 / işaret bandı)','time (1 / signal bandwidth)'),yl:'V',s:[{x,y:sg(e),c:'s3',l:T('RF zarfı','RF envelope')},{x,y:sg(v),c:'s1',l:T('biçimli besleme','shaped supply')},{x,y:sg(sl),c:'s2',l:T('yavaş besleme','slow supply')}],h:[{v:V,c:'ref'}]});
 const bb=[0.02,0.05,0.1,0.2,0.35,0.5,0.7,1,1.5],k=bb.map(q=>100*eta(slowE(e,q)));plot($('#zarfP2'),{x0:0.02,x1:1.5,xlog:1,xf:q=>fx(q,2),y0:0,y1:120,xl:T('yavaş zarf bandı / işaret bandı','slow bandwidth / signal bandwidth'),yl:T('PA drain verimi (%)','PA drain efficiency (%)'),lgl:1,s:[{x:bb,y:k,c:'s2',l:T('yavaş zarf','slow envelope')},{x:bb,y:bb.map(()=>100*eS),c:'s1',l:T('biçimli zarf','shaped envelope')},{x:bb,y:bb.map(()=>100*eF),c:'s3',l:T('sabit besleme','fixed supply')}],v:[{v:B,c:'vm'}]});
 const be=eF/eS;draw('#zarfSch',190,Z.w([6,110],[34,110])+Z.dot(24,110)+Z.w([24,110],[24,46],[44,46])+Z.box(44,28,54,36,'|x|')+Z.ar(98,46,120,46)+Z.box(122,28,76,36,T('modül.','modul.'))+Z.w([198,46],[214,46],[214,76])+Z.box(80,94,54,32,'DRV')+Z.w([34,110],[80,110])+Z.w([134,110],[188,110])+`<path class="blk" d="M188 82V138L240 110Z"/>`+Z.t(196,114,'PA','bt')+Z.w([214,76],[214,96])+Z.w([240,110],[280,110])+Z.out(280,110,'')+Z.t(222,66,'V'+sb('DD')+'(t)')+Z.t(20,172,T('ortalama besleme ','average supply ')+fx(V*mean(v),1)+' V'));
 $('#zarfOut').innerHTML=kv(T('Sabit besleme','Fixed supply'),pct(eF))+kv2(T('Biçimli zarf','Shaped envelope'),T('ideal izleme 78.5 %','ideal tracking 78.5%'),pct(eS))+kv(T('Yavaş zarf','Slow envelope'),pct(eL)+' · k = '+fx(eL/(PI/4),2))+kv(T('Modülatörle toplam, biçimli','Total with modulator, shaped'),pct(eS*mo),eS*mo>eF?'good':'bad')
  +kv(T('Modülatörle toplam, yavaş','Total with modulator, slow'),pct(eL*mo),eL*mo>eF?'good':'bad')+kv(T('Başa baş modülatör verimi','Break-even modulator efficiency'),pct(be))+kv(T('Ortalama besleme','Average supply'),fx(V*mean(v),1)+' V')+kv(T('Zarf gücünün DC\'deki payı','Share of envelope power at DC'),pct(mean(v)**2/mean(v.map(q=>q*q)),0))}
on('zP zT zV zM zB',zarf);

// ================================================================ 12. ön bozma
function dpd(){const p=Math.max(0.3,P('#pP',1.2)),ph=P('#pF',35)*PI/180,bo=Math.max(0,P('#pB',5)),ge=10**(P('#pG',0.5)/20),te=P('#pT',3)*PI/180;
 const am=r=>r/(1+r**(2*p))**(1/(2*p)),pm=r=>ph*r*r/(1+r*r),top=0.97,cor=r=>{const q=Math.min(r,top);return[q,0]},pa=r=>cs(cexp([0,pm(r)]),am(r)),rt=cexp([0,te]),dp=r=>{const y=pa(r),d=csub(y,cor(r));return csub(y,cs(cmul(rt,d),ge))},lim=r=>[Math.min(r,1),0];
 const M=256,cc=[...Array(M)].map((_,i)=>Math.cos(TAU*(i+0.5)/M)),c3=[...Array(M)].map((_,i)=>Math.cos(3*TAU*(i+0.5)/M));
 const tone=(f,a)=>{let c=[0,0],d=[0,0];for(let i=0;i<M;i++){const x=a*cc[i],y=cs(f(Math.abs(x)),Math.sign(x));c=cadd(c,cs(y,cc[i]));d=cadd(d,cs(y,c3[i]))}const C=2*cabs(cs(c,1/M))**2,I=2*cabs(cs(d,1/M))**2;return[p10(C),p10(C/Math.max(I,1e-14))]};
 const dr=logsp(0.05,20,130),cv=f=>dr.map(a=>tone(f,a)),A=cv(pa),B=cv(dp),L=cv(lim),pr=cv(cor);
 const at=(c,b)=>{for(let i=1;i<c.length;i++)if(c[i][0]>=-b){const t=(-b-c[i-1][0])/(c[i][0]-c[i-1][0]);return c[i-1][1]+t*(c[i][1]-c[i-1][1])}return NaN},need=(c,v)=>{for(let i=c.length-1;i>0;i--)if(c[i][1]<v&&c[i-1][1]>=v){const t=(v-c[i][1])/(c[i-1][1]-c[i][1]);return -(c[i][0]+t*(c[i-1][0]-c[i][0]))}return NaN};
 const r=rng(0,3,121);plot($('#dpdP1'),{x0:0,x1:3,y0:0,y1:1.6,xl:T('giriş genliği','input amplitude'),yl:T('çıkış genliği','output amplitude'),y2:{y0:0,y1:80,l:'AM-PM (°)'},lgl:0,s:[{x:r,y:r.map(am),c:'s1',l:T('PA genliği','PA amplitude')},{x:r,y:r.map(q=>Math.min(q,1)),c:'s1d',l:T('ideal sınırlayıcı','ideal limiter')},{x:r,y:r.map(q=>deg(pm(q))),c:'s2',l:T('faz kayması','phase shift'),ax:2}]});
 const sr=(c,k,l)=>({x:c.map(q=>q[0]),y:cl(c.map(q=>q[1]),0,75),c:k,l});plot($('#dpdP2'),{x0:-15,x1:0,y0:0,y1:90,xl:T('çıkış geri çekilmesi (dB)','output back-off (dB)'),yl:'C/I (dB)',s:[sr(A.filter(q=>q[0]>-15),'s1',T('PA tek başına','PA alone')),sr(B.filter(q=>q[0]>-15),'s2',T('ön bozma, hatalı','DPD with error')),sr(L.filter(q=>q[0]>-15),'s3',T('ideal sınırlayıcı','ideal limiter'))],v:[{v:-bo,c:'vm'}],h:[{v:30,c:'ref'}]});
 const hc=-p10(Math.max(1e-9,1+ge*ge-2*ge*Math.cos(te))),a=at(A,bo),b=at(B,bo),im=(f,x)=>{const q=tone(f,x);return q[0]-q[1]},da=(()=>{let lo=0.01,hi=top;for(let i=0;i<30;i++){const m=(lo+hi)/2;tone(pa,m)[0]<-bo?lo=m:hi=m}return lo})(),imp=im(pa,da)-im(dp,da);
 draw('#dpdSch',190,Z.w([6,80],[30,80])+Z.box(30,60,70,40,T('ters','inverse'))+Z.ar(100,80,140,80)+`<path class="blk" d="M142 48V112L200 80Z"/>`+Z.t(150,85,'PA','bt')+Z.w([200,80],[276,80])+Z.out(276,80,'')+Z.dot(236,80)+Z.w([236,80],[236,142],[178,142])+Z.box(94,124,84,36,T('karşılaştır','compare'))+Z.w([94,142],[64,142])+Z.ar(64,142,64,102)+Z.t(20,182,T('hata: ','error: ')+fx(20*Math.log10(ge),1)+' dB, '+fx(deg(te),1)+'°','cap'));
 $('#dpdOut').innerHTML=kv(T('C/I, PA tek başına','C/I, PA alone'),fx(a,1)+' dB')+kv(T('C/I, ön bozma ile','C/I with predistortion'),fx(b,1)+' dB',b>a?'good':'bad')+kv2(T('Bozulmadaki azalma, aynı sürüşte','Distortion reduction at the same drive'),'−10log(1 + g² − 2g cosθ) = '+fx(hc,1)+' dB',fx(imp,1)+' dB')+kv(T('C/I iyileşmesi, aynı çıkışta','C/I improvement at the same output'),fx(b-a,1)+' dB')+kv(T('30 dB için geri çekilme, PA','Back-off for 30 dB, PA'),fx(need(A,30),1)+' dB')
  +kv(T('30 dB için, kusursuz ön bozma','For 30 dB, perfect DPD'),fx(need(pr,30),1)+' dB')+kv(T('30 dB için, ideal sınır','For 30 dB, ideal limit'),fx(need(L,30),1)+' dB')+kv(T('B sınıfı verim karşılığı','Class B efficiency'),pct(PI/4*10**(-need(A,30)/20),0)+' → '+pct(PI/4*10**(-need(pr,30)/20),0))}
on('pP pF pB pG pT',dpd);

// ================================================================ 13. dağıtılmış PA
function dag(){const n=clamp(Math.round(P('#nN',6)),2,12),V=P('#nV',20),Z1=P('#nZ',100),RL=P('#nR',50),kz=P('#nK',1.2),td=P('#nD',3)*1e-12,tg=P('#nG',4)*1e-12,f0=P('#nF',10)*1e9,rm=80*V/20,pm=2.5*V/20,cm=0.25e-12;
 const W=rm/RL,w1=Math.min(rm/Z1,W*0.9),w=[w1,...Array(n-1).fill((W-w1)/(n-1))],cum=w.map((_,i)=>w.slice(0,i+1).reduce((a,b)=>a+b)),Zk=cum.map(c=>rm/c),Zu=Zk.map((z,i)=>i===n-1?z:z*kz);
 const loads=f=>{const o=TAU*f,els=[];for(let k=0;k<n;k++){els.push({t:'Y',a:k+1,b:0,y:[0,o*cm*w[k]]});const c=[0,-1/(Zu[k]*Math.tan(o*td))],s=[0,1/(Zu[k]*Math.sin(o*td))];if(k<n-1){els.push({t:'Y',a:k+1,b:k+2,y:cs(s,-1)},{t:'Y',a:k+1,b:0,y:cadd(c,s)},{t:'Y',a:k+2,b:0,y:cadd(c,s)})}else els.push({t:'R',a:k+1,b:0,v:RL})}
  const I=w.map((q,k)=>cs(cexp([0,-o*tg*k]),q)),v=solve(n,els,I.map((q,k)=>[k+1,q]),o);return I.map((q,k)=>cs(cdiv(v[k+1],q),w[k]/rm))};
 const ptot=f=>{const z=loads(f);let mx=Math.max(1,...z.map(cabs));return z.reduce((s,q,k)=>s+q[0]*w[k],0)/W/mx/mx},F=rng(1,24,93),pw=F.map(f=>p10(Math.max(1e-3,ptot(f*1e9)))),z=loads(f0);
 const K=[...Array(n)].map((_,i)=>i+1),stp=(a)=>{const x=[],y=[];a.forEach((v,i)=>{x.push(i+0.5,i+1.5);y.push(v,v)});return{x,y}},s1=stp(z.map(q=>q[0])),s2=stp(Zk),sw=stp(w.map(q=>q*1e3));
 plot($('#dagP1'),{x0:0.5,x1:n+0.5,y0:0,y1:Math.max(130,Z1*1.3),xl:T('hücre','cell'),yl:T('ideal hat empedansı (Ω)','ideal line impedance (Ω)'),y2:{y0:-0.5,y1:1.5,l:T('Re Z / R_opt','Re Z / R_opt')},s:[{...s2,c:'s1',l:T('hat Z_k','line Z_k')},{...s1,c:'s2',l:T('hücre yükü','cell load'),ax:2}]});
 plot($('#dagP2'),{x0:1,x1:24,y0:-12,y1:1,xl:'f (GHz)',yl:T('ideal güce göre (dB)','relative to ideal power (dB)'),s:[{x:F,y:pw,c:'s2',l:T('toplam güç','total power')}],h:[{v:-3,c:'ref'}],v:[{v:f0/1e9,c:'vm'}]});
 let sc='';for(let k=0;k<4;k++){const x=30+k*58;sc+=Z.box(x,78,30,30,k===3?'Q'+n:k===2?'…':'Q'+(k+1))+Z.w([x+15,78],[x+15,50])+Z.w([x+15,108],[x+15,136])+Z.dot(x+15,50);if(k<3)sc+=ZR.tl(x+21,50,46,'')+Z.w([x+15,136],[x+73,136])}
 sc+=Z.w([219,50],[262,50],[262,62])+Z.rv(262,62,46,'')+Z.gnd(262,108)+Z.t(240,40,fx(RL,0)+' Ω')+Z.w([14,136],[45,136])+Z.t(6,156,T('giriş hattı','gate line'),'cap')+Z.t(52,30,fx(Zk[0],0)+' Ω → '+fx(Zk[n-1],0)+' Ω')+Z.t(6,180,'W = '+fx(W,2)+' mm');draw('#dagSch',190,sc);
 const Pi=W*pm,Pa=Pi*ptot(f0),bw=(()=>{let a=0;for(let i=0;i<F.length;i++)if(pw[i]>=-3)a=F[i];else if(a)break;return a})();
 $('#dagOut').innerHTML=kv(T('Toplam çevre','Total periphery'),fx(W,2)+' mm')+kv(T('İlk hücre · diğerleri','First cell · the others'),fx(w[0],2)+' mm · '+fx(w[1]*1e3,0)+' µm')+kv(T('Hat empedansları (ideal)','Line impedances (ideal)'),Zk.map(q=>fx(q,0)).join(' · ')+' Ω')+kv2(T('Çıkış gücü, ','Output power, ')+fx(f0/1e9,1)+' GHz','V²/2R → '+fx(Pi,1)+' W',fx(Pa,1)+' W')
  +kv(T('En zayıf hücre Re Z/R<sub>opt</sub>','Weakest cell Re Z/R<sub>opt</sub>'),fx(Math.min(...z.map(q=>q[0])),2),Math.min(...z.map(q=>q[0]))<0.3?'bad':'good')+kv(T('−3 dB üst frekans','−3 dB upper frequency'),bw?fx(bw,1)+' GHz':'—')+kv(T('Gerilim sınırındaki sürüş','Drive at the voltage limit'),pct(1/Math.max(1,...z.map(cabs)),0))}
on('nN nV nZ nR nK nD nG nF',dag);

// ================================================================ 14. nötrleme
const yfet=(o,f,cn)=>{const w=TAU*f,gg=1/o.R,yi=[0,w*(o.S+o.D+cn)],D=cadd([gg,0],yi),m=[0,w*(o.D-cn)],gm=[o.G,0],a=csub([gg,0],cdiv([gg*gg,0],D)),b=cs(cdiv(m,D),-gg),c=cs(cdiv(csub(gm,m),D),gg),d=cadd([o.O,w*(40e-15+o.D+cn)],cdiv(cmul(csub(gm,m),m),D));return[a,b,c,d]};
const kgu=y=>{const pr=cmul(y[1],y[2]),K=(2*y[0][0]*y[3][0]-pr[0])/cabs(pr),m=cabs(y[2])/cabs(y[1]),U=cabs(csub(y[2],y[1]))**2/(4*(y[0][0]*y[3][0]-y[1][0]*y[2][0]));return{K,g:K>1?m*(K-Math.sqrt(K*K-1)):m,U}};
function notr(){const o={G:P('#qG',60)/1e3,S:P('#qS',60)*1e-15,D:P('#qD',20)*1e-15,R:P('#qR',8),O:P('#qO',5)/1e3},f=P('#qF',28)*1e9,cn=P('#qN',18)*1e-15,a=kgu(yfet(o,f,cn)),z=kgu(yfet(o,f,0)),U=z.U,ft=o.G/(TAU*(o.S+o.D)),gl=U>1?2*U-1+2*Math.sqrt(U*(U-1)):NaN;
 const x=rng(0,2*o.D*1e15,161).map(q=>q+0.001),k=x.map(q=>kgu(yfet(o,f,q*1e-15)));plot($('#notrP1'),{x0:0,x1:2*o.D*1e15,y0:0,y1:35,xl:'C_N (fF)',yl:T('kazanç, MAG ya da MSG (dB)','gain, MAG or MSG (dB)'),y2:{y0:0,y1:5,l:'K'},lgl:1,s:[{x,y:k.map(q=>p10(q.g)),c:'s1',l:T('kazanç','gain')},{x,y:cl(k.map(q=>q.K),0,5),c:'s2',l:'K',ax:2}],h:[{v:1,c:'ref2',ax:2}],v:[{v:cn*1e15,c:'vm'}]});
 const F=logsp(5e9,500e9,140),s0=F.map(q=>kgu(yfet(o,q,0))),s1=F.map(q=>kgu(yfet(o,q,cn)));plot($('#notrP2'),{x0:5e9,x1:500e9,xlog:1,xf:q=>fx(q/1e9,0)+'G',y0:-5,y1:40,xl:'f (Hz)',yl:'dB',s:[{x:F,y:cl(s0.map(q=>p10(q.g)),-5,40),c:'s3',l:T('nötrsüz','no neutralization')},{x:F,y:cl(s1.map(q=>p10(q.g)),-5,40),c:'s1',l:T('C_N ile','with C_N')},{x:F,y:cl(s0.map(q=>p10(q.U)),-5,40),c:'s2',l:'U'}],h:[{v:0,c:'ref'}],v:[{v:f,c:'vm'}]});
 let fm=NaN;for(let i=1;i<F.length;i++)if(s0[i].U<1&&s0[i-1].U>=1){fm=F[i-1]*(F[i]/F[i-1])**(p10(s0[i-1].U)/(p10(s0[i-1].U)-p10(s0[i].U)));break}
 const m1=Z.mos(80,110),m2=Z.mos(220,110,false,true);draw('#notrSch',190,m1.s+m2.s+Z.w(m1.bot,[98,150],[202,150],m2.bot)+Z.dot(150,150)+Z.w([150,150],[150,156])+Z.gnd(150,156)+Z.w(m1.top,[98,26])+Z.w(m2.top,[202,26])+Z.w([20,110],m1.g)+Z.w([280,110],m2.g)+Z.dot(46,110)+Z.dot(254,110)+Z.w([46,110],[46,62],[120,62])+Z.ch(120,62,24,'')+Z.w([144,62],[202,62])+Z.dot(202,62)+Z.w([254,110],[254,44],[180,44])+Z.ch(156,44,24,'')+Z.w([156,44],[98,44])+Z.dot(98,44)+Z.t(136,24,'C'+sb('N'))+Z.t(120,92,'2 × C'+sb('N')));
 $('#notrOut').innerHTML=kv(T('Nötrsüz: K · kazanç','Without: K · gain'),fx(z.K,2)+' · '+fx(p10(z.g),1)+' dB ('+(z.K>1?'MAG':'MSG')+')')+kv(T('C<sub>N</sub> ile K','K with C<sub>N</sub>'),a.K>99?'> 99':fx(a.K,2),a.K>1?'good':'bad')+kv(T('C<sub>N</sub> ile kazanç','Gain with C<sub>N</sub>'),fx(p10(a.g),1)+' dB ('+(a.K>1?'MAG':'MSG')+')')+kv(T('Tek taraflı kazanç U','Unilateral gain U'),fx(p10(U),1)+' dB')
  +kv('G<sub>'+T('sınır','lim')+'</sub> = 2U − 1 + 2√(U(U−1))',isFinite(gl)?fx(p10(gl),1)+' dB':'—')+kv2('f<sub>max</sub> (U = 1)','f<sub>T</sub>/2√(R<sub>g</sub>(g<sub>ds</sub> + 2πf<sub>T</sub>C<sub>gd</sub>)) = '+eng(ft/2/Math.sqrt(o.R*(o.O+TAU*ft*o.D)),'Hz'),isFinite(fm)?eng(fm,'Hz'):'> 500 GHz')}
on('qG qS qD qR qO qF qN',notr);

// ================================================================ 15. zincir
function zinc(){const fm=P('#cM',250),f=P('#cF',60),sq=P('#cS',3),e=P('#cE',35)/100,n=clamp(Math.round(P('#cN',4)),1,12),Li=P('#cI',1),Lo=P('#cO',0.7),N=Math.max(1,P('#cK',8)),lv=P('#cL',0.5),Gs=10**(-sq/10)*(fm/f)**2;
 const ch=(q,k)=>{let p=1,dc=0;const l=10**(-Li/10);for(let i=0;i<k;i++){dc+=p/e;p=p/q/l}return(10**(-Lo/10)-p)/dc},pae=(q)=>e*(1-1/q);
 const x=rng(0.03,0.95,140);plot($('#zincP1'),{x0:0,x1:1,y0:0,y1:Math.max(10,100*e*1.1),xl:'f / f_max',yl:'PAE (%)',s:[{x,y:x.map(r=>Math.max(0,100*pae(1/r/r))),c:'s1',l:T('tek kat, kayıpsız','one stage, lossless')},{x,y:x.map(r=>Math.max(0,100*pae(10**(-sq/10)/r/r))),c:'s1d',l:T('sıkışmayla','with compression')},{x,y:x.map(r=>Math.max(0,100*ch(10**(-sq/10)/r/r,n))),c:'s2',l:n+T(' kat, kayıplı',' stages, with loss')}],v:[{v:f/fm,c:'vm'}]});
 const k=rng(0,10,11);plot($('#zincP2'),{x0:0,x1:10,y0:0,y1:100,xl:T('birleştirilen PA sayısı','number of combined PAs'),xf:v=>2**v===Math.round(2**v)?''+2**v:'',yl:T('birleştirme verimi (%)','combining efficiency (%)'),lgl:0,s:[[0.2,'s1'],[lv,'s2'],[1,'s3']].map(([q,c])=>({x:k,y:k.map(v=>100*10**(-q*v/10)),c,l:fx(q,1)+T(' dB/seviye',' dB/level')})),v:[{v:Math.max(1e-6,Math.log2(N)),c:'vm'}]});
 const lev=Math.ceil(Math.log2(N)-1e-9),ec=10**(-lv*lev/10),c=ch(Gs,n),g=p10(Gs),net=n*g-(n-1)*Li-Lo;
 let s='';const w=Math.min(3,n);for(let i=0;i<w;i++){const x=24+i*70,h=14+i*7;s+=`<path class="blk" d="M${x} ${80-h}V${80+h}L${x+34} 80Z"/>`+(i<w-1?Z.w([x+34,80],[x+42,80])+Z.box(x+42,70,18,20,'')+Z.w([x+60,80],[x+70,80]):Z.w([x+34,80],[x+46,80])+Z.box(x+46,68,24,24,'')+Z.w([x+70,80],[x+90,80]))}s+=Z.w([6,80],[24,80])+Z.t(20,126,T('kat kazancı ','stage gain ')+fx(g,1)+' dB')+Z.t(20,146,T('ara kayıp ','interstage ')+fx(Li,1)+' dB')+Z.t(20,166,n+T(' kat',' stages'),'ttl');draw('#zincSch',190,s);
 $('#zincOut').innerHTML=kv2(T('Kat kazancı','Stage gain'),'(f<sub>max</sub>/f)² = '+fx(p10((fm/f)**2),1)+' dB',fx(g,1)+' dB',g<3?'bad':'')+kv(T('Tek kat PAE = η<sub>D</sub>(1 − 1/G)','Single-stage PAE = η<sub>D</sub>(1 − 1/G)'),pct(Math.max(0,pae(Gs))),pae(Gs)<=0?'bad':'')+kv2(n+T(' kat, kayıplı PAE',' stages, PAE with loss'),T('çıkış katı: ','last stage: ')+pct(ch(Gs,1)),pct(c),c<=0?'bad':'')+kv(T('Zincirin net kazancı','Net chain gain'),fx(net,1)+' dB')
  +kv(T('Çıkış kaybı için gereken fazla güç','Extra power for the output loss'),'+'+pct(10**(Lo/10)-1,0))+kv(fx(N,0)+T(' PA birleştirme verimi',' PAs combining efficiency'),pct(ec)+' · '+lev+T(' seviye',' levels'))+kv(T('Net güç artışı','Net power gain'),fx(p10(N*ec),1)+' dB')+kv(T('Birleştirme sonrası PAE','PAE after combining'),pct(Math.max(0,c)*ec))}
on('cM cF cS cE cN cI cO cK cL',zinc);

// ================================================================ 16. dizi
function dizi(){const E=P('#rE',60),N=Math.max(1,Math.round(P('#rN',256))),G=P('#rG',5),h=P('#rH',20)/100,Po=Math.max(1e-4,P('#rO',0.15)),A=10**((E-G-30)/10),pe=n=>A/n/n,dc=n=>n*(pe(n)/h+Po),hN=Math.sqrt(A/h/Po);let bn=1,bd=dc(1);for(let n=2;n<=20000;n++){const d=dc(n);if(d<bd){bd=d;bn=n}}
 const x=logsp(4,4096,120);plot($('#diziP1'),{x0:4,x1:4096,xlog:1,xf:v=>fx(v,0),y0:Math.floor((E-G-72)/10)*10,y1:Math.ceil((E-G-6)/10)*10,xl:'N',yl:'dBm',s:[{x,y:x.map(n=>dbm(pe(n))),c:'s2',l:T('PA başına','per PA')},{x,y:x.map(n=>dbm(pe(n)*n)),c:'s1',l:T('toplam RF','total RF')}],v:[{v:N,c:'vm'}]});
 plot($('#diziP2'),{x0:4,x1:4096,xlog:1,xf:v=>fx(v,0),y0:0,y1:bd*7,xl:'N',yl:T('DC güç (W)','DC power (W)'),lgl:0,s:[{x,y:cl(x.map(n=>dc(n)),0,bd*7),c:'s2',l:T('toplam','total')},{x,y:cl(x.map(n=>n*pe(n)/h),0,bd*7),c:'s1',l:T('PA\'lar','PAs')},{x,y:cl(x.map(n=>n*Po),0,bd*7),c:'s3',l:T('ek devreler','overhead')}],v:[{v:N,c:'vm'},{v:bn,c:'vz'}]});
 const p=pe(N),sq=Math.sqrt(N);let s='';for(let i=0;i<5;i++){const x=40+i*52;s+=ZR.ant(x,60)+`<path class="blk" d="M${x-11} 88H${x+11}L${x} 64Z"/>`+Z.w([x,60],[x,64])+Z.w([x,88],[x,98])+`<circle cx="${x}" cy="108" r="10"/><path d="M${x-9} 117L${x+10} 98"/>`+Z.w([x,118],[x,132])}s+=Z.w([40,132],[248,132])+Z.w([144,132],[144,146])+Z.t(8,166,'N = '+N)+Z.t(8,184,T('PA başına ','per PA ')+fx(dbm(p),1)+' dBm');draw('#diziSch',190,s);
 $('#diziOut').innerHTML=kv('P<sub>PA</sub> = EIRP − 20log N − G<sub>e</sub>',fx(dbm(p),1)+' dBm')+kv(T('Toplam RF güç','Total RF power'),eng(p*N,'W'))+kv(T('Toplam DC güç','Total DC power'),fx(dc(N),1)+' W',dc(N)>1.5*bd?'bad':'good')+kv2(T('En iyi N','Best N'),T('√(A/ηP<sub>ek</sub>) = ','√(A/ηP<sub>ov</sub>) = ')+fx(hN,0),''+bn)
  +kv(T('En iyide PA gücü · DC','PA power · DC at the best N'),fx(dbm(pe(bn)),1)+' dBm · '+fx(bd,1)+' W')+kv(T('Hüzme genişliği, doğrusal dizi','Beamwidth, linear array'),fx(101.5/N,2)+'°')+kv(T('Hüzme genişliği, kare panel','Beamwidth, square panel'),fx(101.5/sq,1)+'°')}
on('rE rN rG rH rO',dizi);

const all=()=>{for(const fn of [aci,fsin,esin,jsin,yuk,trz,uyum,doh,lmba,ofz,zarf,dpd,dag,notr,zinc,dizi]){try{fn()}catch(e){console.error(fn.name,e)}}};document.addEventListener('langchange',all);all();
"""

CSS = """
/* pa tezgahı */
"""
