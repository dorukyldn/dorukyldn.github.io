"""Kriyojenik Tezgâhı: kriyojenik elektronik ders notlarına bağlı etkileşimli modüller.

Otuz beş modül, serinin 68 dersini kapsar: foton sayısı, kuantum kuyusu ve tünelleme, bantlar,
donma, kriyostat, soğukta eşik, eşik altı eğim, hareketlilik, C-V, gürültü, ADC, okuma zinciri,
salıngaç, kübit kapıları, çoklama, hata düzeltme, spin okuma, FDSOI ve nano levha transistörler.
Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana verilir. Değerler
öğretim amaçlı örnektir. Ortak JS yardımcıları analog.py, rfic_tezgah.py ve
mikrodalga_tezgah.py'den alınır.
"""

from etkilesimli import COMMON_JS, head
import mikrodalga_tezgah as MT
import rfic_tezgah as RT

N = "../../ders-notlari/kriyo/"


def _ln(codes):
    return " · ".join(f'<a href="{N}{c.lower()}.html">{c}</a>' for c in codes)


_f = MT._f


def _seg(i, opts, sel=0):
    sar = ' style="flex-wrap:wrap;border-radius:20px"' if len(opts) > 2 else ""  # dar ekranda satır kırılır
    return f'<div class="seg" id="{i}"{sar}>' + "".join(
        f'<button data-v="{v}" aria-pressed="{"true" if k == sel else "false"}">{l}</button>' for k, (v, l) in enumerate(opts)) + "</div>"


MODS = [("fot", "Foton ve sıcaklık", "Photons and temperature"),
        ("kuy", "Kuantum kuyusu", "Quantum well"),
        ("tun", "Engel ve tünelleme", "Barrier and tunnelling"),
        ("bnt", "Enerji bantları", "Energy bands"),
        ("fer", "Fermi dağılımı", "Fermi distribution"),
        ("don", "Donma", "Freeze-out"),
        ("dir", "Özdirenç ve hız", "Resistivity and velocity"),
        ("kri", "Kriyostat ve kablo", "Cryostat and wires"),
        ("esk", "Eşik gerilimi", "Threshold voltage"),
        ("gov", "Gövde etkisi", "Body effect"),
        ("iyo", "Alanla iyonlaşma", "Field ionisation"),
        ("psn", "Tükenim ve kanal yükü", "Depletion and channel charge"),
        ("mos", "Akım eğrileri", "Current curves"),
        ("ssl", "Eşik altı eğim", "Subthreshold slope"),
        ("hrk", "Kanal hareketliliği", "Channel mobility"),
        ("gmi", "g_m/I_D ve hız", "g_m/I_D and speed"),
        ("knk", "Kıvrım (kink)", "Kink"),
        ("cvv", "C–V eğrisi", "C–V curve"),
        ("gur", "Transistör gürültüsü", "Transistor noise"),
        ("adc", "Soğuk ADC", "Cold ADC"),
        ("zin", "Okuma zinciri", "Readout chain"),
        ("sal", "Salıngaç ve PLL", "Oscillator and PLL"),
        ("anh", "İletim kapısı", "Transmission gate"),
        ("blk", "Kübit kapıları", "Qubit gates"),
        ("drb", "Darbe ve sızma", "Pulse and leakage"),
        ("iki", "İki kübit ve dolanıklık", "Two qubits and entanglement"),
        ("cok", "Çoklama", "Multiplexing"),
        ("hat", "Hata düzeltme", "Error correction"),
        ("olc", "Kuantum ölçüm", "Quantum metrology"),
        ("spd", "Tek foton algılayıcısı", "Single-photon detector"),
        ("okm", "Spin okuma", "Spin readout"),
        ("fds", "FDSOI, 5,5 K", "FDSOI, 5.5 K"),
        ("prz", "Nano levha parazitleri", "Nanosheet parasitics"),
        ("ztc", "Kesişme ve ısınma", "Crossing and heating"),
        ("kks", "Kısa kanalda tünelleme", "Short-channel tunnelling")]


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

    def alan(*a):
        return "".join(_f(i, tr if tr == en else t(tr, en), v) for i, tr, en, v in a)

    def mod(sid, tr, en, ntr, nen, row, fields, lect, *extra):
        return sec(sid, tr, en, ntr, nen, row, alan(*fields), [sid + "P1", sid + "P2"], lect, *extra)

    nav = "".join(f'<a href="#{i}">{n} · {t(a, e)}</a>' for n, (i, a, e) in enumerate(MODS, 1))
    body = head(t, b, t("Araçlar · Kriyojenik", "Tools · Cryogenics"), "Kriyojenik <em>Tezgâhı</em>", "Cryogenic <em>Bench</em>",
                "Kriyojenik elektronik serisinin 68 dersine bağlı etkileşimli eşlikçi. Sıcaklığı oda sıcaklığından milikelvine indirin; taşıyıcıların donmasını, eşiğin yükselmesini, eşik altı eğimin duvara çarpmasını, okuma zincirinin gürültüsünü ve kübitin hatasını izleyin. Her modülde ders notundaki el formülü ile sayfanın kendi hesabı yan yana durur; aradaki fark, formülün soğukta neyi kaçırdığını gösterir.",
                "An interactive companion to all 68 lectures of the cryogenic electronics series. Take the temperature from room down to millikelvin and watch the carriers freeze out, the threshold rise, the subthreshold slope hit its wall, the noise of the readout chain and the error of the qubit. Each module shows the hand formula from the lecture notes next to the page's own calculation; the difference shows what the formula misses in the cold.")
    body += f"""
<nav class="jump" style="margin-top:26px">{nav}</nav>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>"""

    body += mod("fot", "Foton ve sıcaklık: kübit neden milikelvin ister?", "Photons and temperature: why does a qubit need millikelvin?",
                "Bir devre kipinde ısıdan gelen fotonlar vardır. Sayıları birin çok altına inmeden devre kuantum davranışını göstermez. Frekansı artırmak da sıcaklığı düşürmek kadar işe yarar.",
                "Every circuit mode holds photons that come from heat. Until their number is well below one, the circuit does not show quantum behaviour. Raising the frequency helps as much as lowering the temperature.",
                "",
                [("foF", "Frekans (GHz)", "Frequency (GHz)", 5), ("foT", "Sıcaklık (K)", "Temperature (K)", 0.02), ("foA", "Hat zayıflatması (dB)", "Line attenuation (dB)", 60)],
                ["K1-01", "K6-48", "K6-49", "K6-51"])

    body += mod("kuy", "Kuantum kuyusu: ince kanalda düzeyler", "Quantum well: levels in a thin channel",
                "Elektron dar bir yere sıkışınca enerjisi basamaklara ayrılır. Ders kitabının sonsuz kuyusu düzeyleri olduğundan yüksek gösterir; sayfa sonlu kuyuyu çözer. Basamak aralığı kT'yi geçince kanal kuantum kuyusu gibi davranır, soğukta bu çok daha geniş yapılarda olur.",
                "When an electron is squeezed into a narrow space its energy splits into steps. The textbook's infinite well puts the levels too high; the page solves the finite well. Once the step exceeds kT the channel behaves like a quantum well, and in the cold this happens in much wider structures.",
                "",
                [("kyA", "Genişlik a (nm)", "Width a (nm)", 1), ("kyU", "Derinlik U (eV)", "Depth U (eV)", 2), ("kyM", "Etkin kütle (m₀)", "Effective mass (m₀)", 1), ("kyT", "Sıcaklık (K)", "Temperature (K)", 300)],
                ["K1-02", "K1-03"])

    body += mod("tun", "Engel ve tünelleme: soğutmanın kapatamadığı sızıntı", "Barrier and tunnelling: the leakage that cooling cannot stop",
                "Isıyla engelin üstünden atlayan elektronlar soğukta yok olur, içinden geçenler kalır. Enerjisi engelden yüksek olan elektron bile kısmen geri yansır; iki farklı empedanslı hattın birleşimindeki gibi.",
                "Electrons that hop over a barrier thanks to heat disappear in the cold; those that pass through it remain. Even an electron with more energy than the barrier is partly reflected, as at the junction of two lines with different impedances.",
                "",
                [("tuV", "Engel V (eV)", "Barrier V (eV)", 2), ("tuE", "Elektron E (eV)", "Electron E (eV)", 1), ("tuL", "Kalınlık (nm)", "Thickness (nm)", 0.5), ("tuM", "Etkin kütle (m₀)", "Effective mass (m₀)", 1), ("tuT", "Sıcaklık (K)", "Temperature (K)", 300)],
                ["K1-01", "K1-03", "K7-66"])

    body += mod("bnt", "Enerji bantları: kristal bir süzgeçtir", "Energy bands: the crystal is a filter",
                "Periyodik engeller bazı enerjileri geçirir, bazılarını geri yansıtır; bağlı rezonatörlerden kurulan bir bant geçiren süzgeç gibi. P büyüdükçe bantlar daralır, elektron ağırlaşır. Eğrinin ±1 şeridinde kaldığı yerler izinli bantlardır.",
                "Periodic barriers pass some energies and reflect others, like a band-pass filter built from coupled resonators. As P grows the bands narrow and the electron gets heavier. The allowed bands are where the curve stays inside the ±1 strip.",
                "",
                [("bnP", "Engel gücü P", "Barrier strength P", 4.712), ("bnA", "Örgü aralığı a (nm)", "Lattice period a (nm)", 0.5), ("bnU", "Hareketlilik (cm²/Vs)", "Mobility (cm²/Vs)", 1400), ("bnM", "İletim kütlesi (m₀)", "Conductivity mass (m₀)", 0.26)],
                ["K1-04", "K1-05"])

    body += mod("fer", "Fermi dağılımı: soğukta keskinleşen kenar", "Fermi distribution: an edge that sharpens in the cold",
                "Dolu ile boş durumlar arasındaki geçiş 4,4 kT genişliğindedir. Oda sıcaklığında kanalın basamaklı durum yoğunluğu görünmez, birkaç kelvinde ortaya çıkar. Geçiş kübit aralığından darlaşınca iki durum birbirinden ayrılabilir.",
                "The passage from filled to empty states is 4.4 kT wide. At room temperature the stepped density of states of the channel is invisible; at a few kelvin it appears. Once the edge is narrower than the qubit spacing, the two states can be told apart.",
                "",
                [("feT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("feE", "E − E<sub>F</sub> (meV)", "E − E<sub>F</sub> (meV)", 1), ("feW", "Kanal kalınlığı (nm)", "Channel thickness (nm)", 5), ("feF", "İlk alt banda göre E<sub>F</sub> (meV)", "E<sub>F</sub> above the first subband (meV)", 30)],
                ["K1-06", "K3-16"])

    body += mod("don", "Donma: taşıyıcılar atomlarına geri döner", "Freeze-out: carriers return to their atoms",
                "Katkı atomunun elektronu yaklaşık 45 meV ile bağlıdır. Sıcaklık düştükçe bağ kopmaz olur ve silisyum yalıtkana döner. Azıcık ters katkı (telafi) soğukta farkı kat kat büyütür.",
                "The electron of a dopant atom is bound by about 45 meV. As the temperature falls the bond no longer breaks and silicon turns into an insulator. A little opposite doping (compensation) makes a far larger difference in the cold.",
                _seg("doS", [("n", t("n tipi", "n type")), ("p", t("p tipi", "p type"))], 0),
                [("doN", "Katkı (cm⁻³)", "Doping (cm⁻³)", "1e16"), ("doA", "Ters katkı (cm⁻³)", "Opposite doping (cm⁻³)", 0), ("doE", "Bağlanma enerjisi (meV)", "Binding energy (meV)", 45), ("doT", "Sıcaklık (K)", "Temperature (K)", 77)],
                ["K1-07", "K3-16", "K3-17", "K3-19", "K3-22", "K3-23", "K4-29"])

    body += mod("dir", "Hacimde iletim: hareketlilik artar, taşıyıcı azalır", "Bulk conduction: mobility rises, carriers vanish",
                "Soğudukça örgü titreşimi azalır ve elektron daha az çarpışır. Ama aynı anda taşıyıcılar donar; ikisinin çarpımı bir sıcaklıkta tepe yapar. Yüksek alanda hız doyar ve hareketlilikteki artış işe yaramaz.",
                "As it gets colder the lattice vibrates less and the electron collides less often. At the same time the carriers freeze out, so the product peaks at some temperature. At high field the velocity saturates and the higher mobility no longer helps.",
                _seg("diS", [("n", t("n tipi", "n type")), ("p", t("p tipi", "p type"))], 0),
                [("diN", "Katkı (cm⁻³)", "Doping (cm⁻³)", "1e16"), ("diT", "Sıcaklık (K, en az 30)", "Temperature (K, at least 30)", 77), ("diE", "Elektrik alanı (V/cm)", "Electric field (V/cm)", 1000)],
                ["K1-05", "K3-17", "K3-18", "K3-19"], "Hareketlilik bağıntısı 200 K'nin altında yalnız eğilimi gösterir.", "Below 200 K the mobility formula shows only the trend.")

    body += mod("kri", "Kriyostat: soğukta bir vatın bedeli", "Cryostat: the price of one watt in the cold",
                "4 K'de harcanan her vat, prizden kilovatlar çeker. Milikelvin katında ise asıl sorun devrenin gücü değil, tellerin taşıdığı ısıdır: iyi iletken ısıyı da iyi taşır.",
                "Every watt spent at 4 K draws kilowatts from the wall. At the millikelvin stage the main problem is not the circuit's power but the heat carried by the wires: a good conductor carries heat well too.",
                "",
                [("krP", "Soğukta harcanan güç (W)", "Power spent in the cold (W)", 1), ("krT", "Katın sıcaklığı (K)", "Stage temperature (K)", 4.2), ("krE", "Verim, Carnot'nun yüzdesi", "Efficiency, % of Carnot", 1), ("krN", "Tel sayısı", "Number of wires", 100), ("krR", "Bir telin direnci (Ω)", "Resistance of one wire (Ω)", 1), ("krH", "Telin sıcak ucu (K)", "Hot end of the wire (K)", 3.5), ("krC", "Soğuk ucu (K)", "Cold end (K)", 0.01), ("krB", "Soğutma bütçesi (µW)", "Cooling budget (µW)", 10)],
                ["K2-14", "K3-15", "K6-49"])

    body += mod("esk", "Eşik gerilimi: soğukta neden yükselir?", "Threshold voltage: why does it rise in the cold?",
                "Artışın nedeni bant aralığı değil, Fermi düzeyinin bant kenarına yapışmasıdır. Donma artışı biraz frenler, bant kenarındaki tuzaklar ise büyütür. Oda sıcaklığındaki doğrusal katsayıyı 4 K'ye uzatmak artışı abartır.",
                "The rise comes not from the band gap but from the Fermi level pinning to the band edge. Freeze-out slows it a little, traps at the band edge add to it. Extending the linear room-temperature coefficient down to 4 K overstates the rise.",
                "",
                [("esN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e18"), ("esX", "Oksit kalınlığı (nm)", "Oxide thickness (nm)", 2), ("esT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("esD", "Bant kenarı tuzağı (cm⁻²)", "Band-edge traps (cm⁻²)", 0)],
                ["K2-11", "K3-20", "K3-21", "K3-22", "K3-23", "K4-31", "K4-32"])

    body += mod("gov", "Gövde etkisi: eşiği geri çekmenin yolu", "Body effect: a way to pull the threshold back",
                "Gövdeye verilen ters gerilim eşiği yükseltir, ileri gerilim düşürür. Oda sıcaklığında ileri yönde gidilecek yer azdır; soğukta eklem geç açıldığı için pay ikiye katlanır. Aynı etki kaynak izleyicinin kazancını birin altına çeker.",
                "Reverse body voltage raises the threshold, forward voltage lowers it. At room temperature there is little room in the forward direction; in the cold the junction turns on later and the range doubles. The same effect pulls the source follower's gain below one.",
                "",
                [("goN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e18"), ("goX", "Oksit kalınlığı (nm)", "Oxide thickness (nm)", 2), ("goT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("goV", "V<sub>SB</sub> (V)", "V<sub>SB</sub> (V)", -0.9), ("goI", "İzleyici akımı (µA)", "Follower current (µA)", 100), ("goK", "µC<sub>ox</sub>W/L (mA/V²)", "µC<sub>ox</sub>W/L (mA/V²)", 2)],
                ["K2-12"])

    body += mod("iyo", "Donmuş gövdede kapı alanı ne yapar?", "What does the gate field do in a frozen body?",
                "Donmuş bir elektron soğukta saatlerce, yıllarca bekleyebilir. Elektrik alanı engeli indirir ve süreyi basamaklarca kısaltır. Bantları birkaç on milivolt bükmek de alıcıları neredeyse tümüyle iyonlaştırır; eşik denklemi bu yüzden soğukta da geçerlidir.",
                "A frozen electron can wait for hours or years in the cold. An electric field lowers the barrier and shortens the time by many decades. Bending the bands by a few tens of millivolts also ionises nearly all acceptors, which is why the threshold equation still holds in the cold.",
                "",
                [("iyT", "Sıcaklık (K)", "Temperature (K)", 25), ("iyF", "Alan (V/cm)", "Field (V/cm)", 3300), ("iyE", "Bağlanma enerjisi (meV)", "Binding energy (meV)", 45), ("iyN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e17"), ("iyP", "Bant bükülmesi (mV)", "Band bending (mV)", 25)],
                ["K3-24", "K3-25", "K4-29"], "Bekleme süresi 25 K'de 1 saniyeye oturtulmuştur; soğukta tünelleme hesaba katılmaz.", "The dwell time is anchored at 1 second at 25 K; tunnelling in the cold is not included.")

    body += mod("psn", "Poisson denklemi: tükenim ve kanal yükü", "Poisson's equation: depletion and channel charge",
                "Ders kitabı tükenim bölgesini keskin kenarlı çizer. Sayfa denklemi derinlik boyunca çözer: kenar oda sıcaklığında yumuşak, 4 K'de gerçekten keskindir. Kanal da soğukta birkaç milivoltluk bükülmeyle açılır.",
                "The textbook draws the depletion region with a sharp edge. The page solves the equation along the depth: the edge is soft at room temperature and really is sharp at 4 K. In the cold the channel also opens within a few millivolts of bending.",
                "",
                [("psN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e17"), ("psP", "Yüzey bükülmesi ψ<sub>S</sub> (V)", "Surface bending ψ<sub>S</sub> (V)", 0.5), ("psT", "Sıcaklık (K)", "Temperature (K)", 4.2)],
                ["K2-09", "K2-10", "K4-26", "K4-27"])

    body += mod("mos", "Akım eğrileri: soğuk transistör daha mı hızlı?", "Current curves: is a cold transistor faster?",
                "Hareketlilik artar, eşik yükselir; iki etki bir kapı geriliminde eşitlenir. Bunun üstünde soğuk transistör kazanır, altında kaybeder. Kapalıyken akan akım ise basamaklarca düşer.",
                "Mobility rises and so does the threshold; the two effects balance at one gate voltage. Above it the cold transistor wins, below it loses. The current that flows when it is off falls by many decades.",
                "",
                [("moG", "V<sub>GS</sub> (V)", "V<sub>GS</sub> (V)", 0.8), ("moD", "V<sub>DS</sub> (V)", "V<sub>DS</sub> (V)", 1), ("moK", "µC<sub>ox</sub>W/L, 300 K (mA/V²)", "µC<sub>ox</sub>W/L, 300 K (mA/V²)", 1), ("moV", "Eşik, 300 K (V)", "Threshold, 300 K (V)", 0.35), ("moS", "4 K'de eşik artışı (V)", "Threshold rise at 4 K (V)", 0.1), ("moL", "λ (V⁻¹)", "λ (V⁻¹)", 0.1), ("moT", "Sıcaklık (K)", "Temperature (K)", 4.2)],
                ["K2-08", "K2-09", "K2-10", "K2-11", "K2-13", "K2-14", "K3-20", "K4-34"])

    body += mod("ssl", "Eşik altı eğim: duvar nerede?", "Subthreshold slope: where is the wall?",
                "Eğim sıcaklıkla orantılı düşmeliydi, ama 40 K dolayında düzleşir. Bant kenarının altındaki birkaç milielektronvoltluk kuyruk buna yeter. Oksidi inceltmek oda sıcaklığında işe yarar, 4 K'de pek yaramaz.",
                "The slope should fall in proportion to temperature, but it flattens near 40 K. A tail of a few millielectronvolts below the band edge is enough to cause it. Thinning the oxide helps at room temperature and hardly at all at 4 K.",
                "",
                [("slN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e18"), ("slX", "Oksit kalınlığı (nm)", "Oxide thickness (nm)", 2), ("slD", "Tuzak D<sub>it</sub> (cm⁻²eV⁻¹)", "Traps D<sub>it</sub> (cm⁻²eV⁻¹)", "1e11"), ("slW", "Bant kuyruğu (meV)", "Band tail (meV)", 3.5), ("slT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("slB", "V<sub>SB</sub> (V)", "V<sub>SB</sub> (V)", 0)],
                ["K2-14", "K4-28", "K4-36", "K4-37"])

    body += mod("hrk", "Kanal hareketliliği: direnci kim yapıyor?", "Channel mobility: who makes the resistance?",
                "Oda sıcaklığında direncin çoğu örgü titreşimindendir ve soğutarak atılabilir. Geriye yüklü merkezler ve yüzey pürüzü kalır; ikisi de üretim kalitesidir. Bu yüzden kazanç kapı gerilimine göre çok değişir.",
                "At room temperature most of the resistance comes from lattice vibration and can be cooled away. What remains is charged centres and surface roughness, both a matter of fabrication quality. The gain therefore depends strongly on gate voltage.",
                "",
                [("hkN", "Kanaldaki elektron (cm⁻²)", "Channel electrons (cm⁻²)", "3e12"), ("hkT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("hkD", "Tükenim yükü (cm⁻²)", "Depletion charge (cm⁻²)", "1.5e12"), ("hkC", "Coulomb sınırı (cm²/Vs)", "Coulomb limit (cm²/Vs)", 5000), ("hkR", "300 K'de geri saçılma r", "Backscatter r at 300 K", 0.45), ("hkU", "Serbest yolun sıcaklık üssü", "Temperature exponent of the mean free path", 1.3)],
                ["K4-30", "K4-33"])

    body += mod("gmi", "g<sub>m</sub>/I<sub>D</sub>: soğuğun asıl armağanı", "g<sub>m</sub>/I<sub>D</sub>: the real gift of the cold",
                "Soğuk transistörün tepe hızı biraz artar, ama aynı hıza çok daha az akımla ulaşır. Güç bütçesi vat değil milivat olan bir katta önemli olan budur. Etkin sıcaklık bant kuyruğu yüzünden taban sıcaklığından yüksektir.",
                "The peak speed of a cold transistor rises a little, but it reaches the same speed with far less current. On a stage whose budget is milliwatts, that is what counts. Because of the band tail the effective temperature is higher than the bath temperature.",
                "",
                [("gmI", "Akım (µA/µm)", "Current (µA/µm)", 10), ("gmF", "Hedef f<sub>T</sub> (GHz)", "Target f<sub>T</sub> (GHz)", 60), ("gmC", "Kapı sığası (fF/µm)", "Gate capacitance (fF/µm)", 0.69), ("gmT", "Etkin sıcaklık (K)", "Effective temperature (K)", 45), ("gmM", "Soğukta hareketlilik oranı", "Mobility ratio in the cold", 2)],
                ["K2-11", "K4-37", "K7-61"])

    body += mod("knk", "Kıvrım: donmuş gövde akımı neden sıçratır?", "The kink: why does a frozen body make the current jump?",
                "Savak yakınındaki çarpışmalar delik üretir. Gövde iletkense delikler akıp gider; donmuşsa birikir, gövdeyi yükler ve eşiği düşürür. Direnci değiştirip aynı çarpma akımının iki farklı sonucunu izleyin.",
                "Collisions near the drain create holes. If the body conducts they flow away; if it is frozen they pile up, charge the body and lower the threshold. Change the resistance and watch the same impact current give two different results.",
                "",
                [("knG", "V<sub>GS</sub> (V)", "V<sub>GS</sub> (V)", 2), ("knR", "Gövde direnci, log₁₀ R<sub>B</sub>", "Body resistance, log₁₀ R<sub>B</sub>", 8), ("knD", "V<sub>DS</sub> (V)", "V<sub>DS</sub> (V)", 6)],
                ["K2-13", "K4-35"])

    body += mod("cvv", "C–V eğrisi: soğukta kim yetişemiyor?", "C–V curve: who cannot keep up in the cold?",
                "Kapının sığası birikim, tükenim ve evirtimde değişir. Yalın bir kapasitörde evirtim elektronları ısıyla doğar; 77 K'de bu evrenin yaşından uzun sürer. Transistörde elektronu kaynak verdiği için kapı–kanal sığası soğukta da ölçülür.",
                "The gate capacitance changes between accumulation, depletion and inversion. In a bare capacitor the inversion electrons are born from heat; at 77 K that takes longer than the age of the universe. In a transistor the source supplies them, so the gate–channel capacitance can still be measured in the cold.",
                "",
                [("cvN", "Gövde katkısı (cm⁻³)", "Body doping (cm⁻³)", "1e17"), ("cvX", "Oksit kalınlığı (nm)", "Oxide thickness (nm)", 5), ("cvT", "Sıcaklık (K)", "Temperature (K)", 77), ("cvQ", "Sabit yük (cm⁻²)", "Fixed charge (cm⁻²)", 0), ("cvD", "Tuzak D<sub>it</sub> (cm⁻²eV⁻¹)", "Traps D<sub>it</sub> (cm⁻²eV⁻¹)", 0)],
                ["K2-09", "K4-38", "K4-39", "K4-40", "K4-41"], "Eğriler ideal gövde içindir; donmuş gövdenin seri direnci ölçümde birikim sığasını ayrıca düşürür.", "The curves assume an ideal body; the series resistance of a frozen body lowers the measured accumulation capacitance further.")

    body += mod("gur", "Transistör gürültüsü: ısıl gider, 1/f kalır", "Transistor noise: thermal goes, 1/f stays",
                "Soğutmak ısıl gürültüyü düşürür, 1/f gürültüsüne pek dokunmaz. Köşe frekansı bu yüzden megahertzlerden gigahertze kaçar. Alçak frekanslı devre soğuktan az, birkaç gigahertzlik yükselteç çok kazanır.",
                "Cooling lowers thermal noise and hardly touches 1/f noise. The corner frequency therefore escapes from megahertz to gigahertz. A low-frequency circuit gains little from the cold; an amplifier at a few gigahertz gains a lot.",
                "",
                [("guG", "g<sub>m</sub> (mS)", "g<sub>m</sub> (mS)", 50), ("guW", "Genişlik W (µm)", "Width W (µm)", 100), ("guL", "Boy L (nm)", "Length L (nm)", 40), ("guK", "1/f katsayısı K (10⁻²⁵ J)", "1/f coefficient K (10⁻²⁵ J)", 3), ("guT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("guS", "Öz ısınma (K)", "Self-heating (K)", 0), ("guF", "Çalışma frekansı (Hz)", "Operating frequency (Hz)", "6e9")],
                ["K4-42"])

    body += mod("adc", "Soğuk ADC: kapasite ne kadar küçülür?", "Cold ADC: how small can the capacitor be?",
                "Örnekleme anahtarı kapasitenin üstünde √(kT/C) gürültüsü bırakır. 4 K'de aynı bit sayısı yetmiş kat küçük kapasiteyle tutar. Sayfa bir sinüsü gerçekten örnekleyip yuvarlar ve etkin bit sayısını hatadan ölçer.",
                "The sampling switch leaves √(kT/C) noise on the capacitor. At 4 K the same number of bits needs a capacitor seventy times smaller. The page really samples and rounds a sine wave and measures the effective bits from the error.",
                "",
                [("adN", "Bit sayısı", "Bits", 12), ("adV", "Tam ölçek (V)", "Full scale (V)", 1), ("adT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("adC", "Örnekleme sığası (fF)", "Sampling capacitance (fF)", 12), ("adE", "Adım başına enerji (fJ)", "Energy per step (fJ)", 50), ("adF", "Örnekleme hızı (Hz)", "Sampling rate (Hz)", "1e9"), ("adB", "Soğutma bütçesi (W)", "Cooling budget (W)", 1.5)],
                ["K5-43"])

    body += mod("zin", "Okuma zinciri: ilk katın sözü geçer", "Readout chain: the first stage decides",
                "Kübitten birkaç foton çıkar. Yükseltecin gürültüsü önündeki kayıpla büyür, kazancı düşükse arkadaki kablo ve oda sıcaklığı devresi de söz sahibi olur. Sonuç doğrudan okuma süresidir. İzolatörler yükseltecin geri yaydığı fotonları keser.",
                "Only a few photons leave the qubit. The amplifier's noise is multiplied by the loss in front of it, and if its gain is low the cable and the room-temperature circuit behind it also count. The result is directly the readout time. Isolators stop the photons that the amplifier sends back.",
                "",
                [("ziL", "Öndeki kayıp (dB)", "Loss in front (dB)", 3), ("ziT", "LNA gürültü sıcaklığı (K)", "LNA noise temperature (K)", 4), ("ziG", "LNA kazancı (dB)", "LNA gain (dB)", 35), ("ziC", "Kablo kaybı (dB)", "Cable loss (dB)", 10), ("ziN", "Rezonatördeki foton", "Photons in the resonator", 10), ("ziK", "Rezonatör bandı (MHz)", "Resonator bandwidth (MHz)", 1), ("ziF", "Frekans (GHz)", "Frequency (GHz)", 6), ("ziI", "20 dB'lik izolatör", "20 dB isolators", 2)],
                ["K5-44", "K5-45"])

    body += mod("sal", "Salıngaç: sıcaklık 71 kat düştü, gürültü neden düşmedi?", "Oscillator: 71 times colder, so why not 71 times quieter?",
                "Yalnız ısıl gürültü olsaydı kazanç 25 dB'yi geçerdi. Atış gürültüsü sıcaklığa bakmaz, 1/f köşesi ise yukarı kaçar. Döngü, yakın gürültüyü referansınkiyle değiştirir; en iyi bant ikisinin kesiştiği yerdedir.",
                "With thermal noise alone the gain would exceed 25 dB. Shot noise ignores temperature and the 1/f corner moves up. The loop replaces the close-in noise with that of the reference; the best bandwidth is where the two cross.",
                "",
                [("saF", "Frekans (GHz)", "Frequency (GHz)", 6), ("saP", "Rezonatör gücü (mW)", "Tank power (mW)", 1), ("saQ", "Q", "Q", 22), ("saT", "Etkin gürültü sıcaklığı (K)", "Effective noise temperature (K)", 42), ("saC", "1/f köşesi (MHz)", "1/f corner (MHz)", 1.5), ("saB", "PLL bandı (kHz)", "PLL bandwidth (kHz)", 200), ("saR", "Çıkışta referans gürültüsü (dBc/Hz)", "Reference noise at the output (dBc/Hz)", -105)],
                ["K5-46", "K5-47"])

    body += mod("anh", "İletim kapısı: ortadaki gerilim tuzağı", "Transmission gate: the mid-voltage trap",
                "Soğukta iki eşik de büyür. Toplamları beslemeyi geçerse orta gerilimde iki transistör de kapanır ve anahtar yüz kat dirençli olur. Kapıyı beslemenin üstüne sürmek ya da düşük eşikli aygıt seçmek ortayı açar.",
                "In the cold both thresholds grow. If their sum exceeds the supply, both transistors are off at mid-voltage and the switch becomes a hundred times more resistive. Driving the gate above the supply or using low-threshold devices opens the middle.",
                "",
                [("anV", "Besleme (V)", "Supply (V)", 0.9), ("anA", "Eşik, 300 K (V)", "Threshold, 300 K (V)", 0.33), ("anB", "Eşik, soğuk (V)", "Threshold, cold (V)", 0.46), ("anT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("anM", "Soğukta hareketlilik oranı", "Mobility ratio in the cold", 2.5), ("anS", "NMOS kapı takviyesi (V)", "NMOS gate boost (V)", 0), ("anC", "Yük sığası (fF)", "Load capacitance (fF)", 100)],
                ["K2-08", "K5-47"])

    body += mod("blk", "Kübit kapıları: her kapı bir dönmedir", "Qubit gates: every gate is a rotation",
                "Kapı dizisini harflerle yazın: X, Y, Z, H, S, T. Kırmızı ok kübitin son durumudur. Darbe genliğindeki hata dönme açısını şaşırtır, bekleme ise oku kısaltır. En çok kaç kapı sığacağını T₂ söyler.",
                "Type the gate sequence in letters: X, Y, Z, H, S, T. The red arrow is the final state of the qubit. An error in the pulse amplitude spoils the rotation angle, and waiting shortens the arrow. T₂ says how many gates fit.",
                "",
                [("blS", "Kapı dizisi", "Gate sequence", "HTH"), ("blE", "Genlik hatası (%)", "Amplitude error (%)", 1), ("blG", "Kapı süresi (ns)", "Gate time (ns)", 30), ("bl1", "T₁ (µs)", "T₁ (µs)", 100), ("bl2", "T₂ (µs)", "T₂ (µs)", 60)],
                ["K6-49", "K6-50", "K6-55"])

    body += mod("drb", "Denetim darbesi: hız ile temizlik arasında", "Control pulse: between speed and cleanliness",
                "Süperiletken kübitin üçüncü düzeyi vardır ve kısa darbenin tayfı oraya taşar. Aynı hattaki komşu da biraz döner. Sayfa üç düzeyi zamanda çözer; yumuşak darbenin neden bin kat temiz olduğu grafikte görünür.",
                "A superconducting qubit has a third level, and the spectrum of a short pulse spills into it. A neighbour on the same line also turns a little. The page solves the three levels in time; the plot shows why a smooth pulse is a thousand times cleaner.",
                _seg("drS", [("k", t("Dikdörtgen", "Square")), ("s", t("Yumuşak", "Smooth"))], 0),
                [("drG", "Darbe süresi (ns)", "Pulse duration (ns)", 20), ("drA", "Uyumsuzluk α (MHz)", "Anharmonicity α (MHz)", -300), ("drD", "Komşunun frekans farkı (MHz)", "Neighbour detuning (MHz)", 100), ("drE", "Genlik hatası (%)", "Amplitude error (%)", 0)],
                ["K6-52"])

    body += mod("iki", "CNOT ve dolanıklık", "CNOT and entanglement",
                "Etkileşim, hedefin frekansını denetime göre kaydırır. Oran √15 seçilirse denetim 0 iken hedef iki tam tur atıp başa döner, 1 iken ters çevrilir. Sağdaki grafik, dolanık fotonu lifle uzağa yollamanın neden yineleyici istediğini gösterir.",
                "The interaction shifts the target's frequency according to the control. With a ratio of √15 the target makes two full turns and returns when the control is 0, and flips when it is 1. The right plot shows why sending an entangled photon far through fibre needs a repeater.",
                "",
                [("ikJ", "J/Ω", "J/Ω", 3.873), ("ikT", "Darbe süresi / π darbesi", "Pulse / π pulse", 1), ("ikC", "Denetimin 1 olasılığı (%)", "Control in 1 (%)", 50), ("ikL", "Lif boyu (km)", "Fibre length (km)", 100), ("ikA", "Lif kaybı (dB/km)", "Fibre loss (dB/km)", 0.2), ("ikR", "Yollanan foton (1/s)", "Photons sent (1/s)", "1e9")],
                ["K6-51", "K6-53", "K6-55"])

    body += mod("cok", "Çoklama: bin kübite kaç hat?", "Multiplexing: how many lines for a thousand qubits?",
                "Her kübite ayrı hat çekmek soğutucuyu doldurur. Frekans paylaşımı kanal aralığı ve doğrusallık ister, zaman paylaşımı bekletir, satır–sütun düzeni tazeleme ister. Hangisinin nerede tükendiğini sayılardan görün.",
                "Running a separate line to every qubit fills the refrigerator. Frequency sharing needs channel spacing and linearity, time sharing makes qubits wait, and row–column wiring needs refreshing. See from the numbers where each one runs out.",
                "",
                [("ckN", "Kübit sayısı", "Number of qubits", 1024), ("ckM", "Hat başına kübit", "Qubits per line", 8), ("ckK", "Rezonatör çizgi genişliği (MHz)", "Resonator linewidth (MHz)", 2), ("ckA", "Kanal aralığı (MHz)", "Channel spacing (MHz)", 50), ("ckB", "Yükselteç bandı (MHz)", "Amplifier bandwidth (MHz)", 500), ("ckT", "Bir okuma (µs)", "One readout (µs)", 1), ("ck1", "T₁ (µs)", "T₁ (µs)", 100), ("ckR", "Algılayıcı direnci (kΩ)", "Sensor resistance (kΩ)", 100), ("ckC", "Kablo sığası (pF)", "Cable capacitance (pF)", 500)],
                ["K5-45", "K6-53", "K6-54"])

    body += mod("hat", "Hata düzeltme: iyi elektronik kübit kazandırır", "Error correction: good electronics saves qubits",
                "Bir mantıksal kübit yüzlerce fiziksel kübitten kurulur. Fiziksel hata eşiğe yaklaştıkça sayı patlar ve soğutma bütçesinden kübit başına düşen güç erir. Denetimi iyileştirmek en ucuz çözümdür.",
                "One logical qubit is built from hundreds of physical ones. As the physical error approaches the threshold the number explodes and the power available per qubit melts away. Improving the control is the cheapest fix.",
                "",
                [("haP", "Fiziksel hata (%)", "Physical error (%)", 0.1), ("haH", "Hedef mantıksal hata, 10⁻ⁿ", "Target logical error, 10⁻ⁿ", 12), ("haM", "Mantıksal kübit", "Logical qubits", 100), ("haW", "4 K'de soğutma gücü (W)", "Cooling power at 4 K (W)", 1.5)],
                ["K6-55"])

    body += mod("olc", "Kuantum ölçüm: gürültünün tabanı ve gerilimin cetveli", "Quantum metrology: the noise floor and the voltage ruler",
                "Bir direnci ne kadar soğutursanız soğutun, gürültüsü hf/2'nin altına inmez. Josephson ekleminin basamakları ise yalnız frekansa bağlıdır; volt bu yüzden onlarla tanımlanır. Dolanık algılayıcılar √N kat daha duyarlıdır.",
                "However cold a resistor gets, its noise does not fall below hf/2. The steps of a Josephson junction depend on frequency alone, which is why the volt is defined with them. Entangled sensors are √N times more sensitive.",
                "",
                [("olF", "Frekans (GHz)", "Frequency (GHz)", 70), ("olT", "Sıcaklık (K)", "Temperature (K)", 4.2), ("olV", "Üretilecek gerilim (V)", "Voltage to produce (V)", 1), ("olN", "Algılayıcı sayısı", "Number of sensors", 100), ("ol2", "Spin T₂ (ms)", "Spin T₂ (ms)", 1), ("olS", "Ölçüm süresi (s)", "Measurement time (s)", 1)],
                ["K6-56"])

    body += mod("spd", "Tek foton algılayıcısı: soğutmanın iki yüzü", "Single-photon detector: two sides of cooling",
                "Her sayımdan sonra algılayıcı kısa süre kördür, bu yüzden yüksek ışıkta sayım doyar. Soğutmak karanlık sayımı azaltır ama tuzaklar yavaş boşaldığı için artçı darbeleri artırır. Sayfa yirmi bin rastgele fotonu tek tek sayar.",
                "After each count the detector is blind for a short time, so the count saturates at high light. Cooling lowers the dark counts but traps empty slowly and afterpulses increase. The page counts twenty thousand random photons one by one.",
                "",
                [("spR", "Gelen foton (1/s)", "Arriving photons (1/s)", "1e6"), ("spD", "Ölü süre (ns)", "Dead time (ns)", 20), ("spT", "Sıcaklık (K)", "Temperature (K)", 250), ("spN", "Tünelleme tabanı (1/s)", "Tunnelling floor (1/s)", 5), ("spE", "Tuzak derinliği (eV)", "Trap depth (eV)", 0.1), ("spV", "Algılama verimi (%)", "Detection efficiency (%)", 50)],
                ["K6-57"])

    body += mod("okm", "Spin okuma: tek atışta doğru yanıt", "Spin readout: the right answer in one shot",
                "Okuma süresi kısaysa gürültü, uzunsa spinin gevşemesi yanıltır; arada en iyi bir süre vardır. Üst düzeydeki elektronun hazneye kaçması ise ancak Zeeman aralığı ısının çok üstündeyse güvenilirdir.",
                "If the readout is short, noise misleads; if it is long, the spin relaxes. In between there is a best time. The escape of the upper-level electron to the reservoir is reliable only if the Zeeman splitting is far above the thermal energy.",
                "",
                [("okI", "Akım farkı (nA)", "Current difference (nA)", 0.3), ("okR", "Algılayıcı direnci (kΩ)", "Sensor resistance (kΩ)", 50), ("okS", "Okuma süresi (µs)", "Readout time (µs)", 1.7), ("ok1", "T₁ (ms)", "T₁ (ms)", 5), ("okT", "Yükselteç sıcaklığı (K)", "Amplifier temperature (K)", 4), ("okB", "Manyetik alan (T)", "Magnetic field (T)", 1), ("okE", "Elektron sıcaklığı (K)", "Electron temperature (K)", 0.1)],
                ["K6-58", "K6-59"])

    body += mod("fds", "22 nm FDSOI: arka kapı ve f<sub>T</sub>", "22 nm FDSOI: back gate and f<sub>T</sub>",
                "İnce silisyumun altındaki arka kapı eşiği volt başına yaklaşık 80 mV kaydırır ve soğuğun yükselttiği eşiği geri çeker. Hızı ise yarıdan fazla dış parazitler belirler: soğutmak iletkenliği artırır, parazite dokunmaz.",
                "The back gate under the thin silicon shifts the threshold by about 80 mV per volt and pulls back the rise caused by the cold. More than half of the speed is set by extrinsic parasitics: cooling raises the transconductance and leaves the parasitics alone.",
                "",
                [("fdT", "Sıcaklık (K)", "Temperature (K)", 5.5), ("fdB", "Arka kapı (V)", "Back gate (V)", 1.5), ("fdG", "V<sub>GS</sub> (V)", "V<sub>GS</sub> (V)", 0.6), ("fdX", "Azaltılan dış sığa (%)", "Extrinsic capacitance removed (%)", 0)],
                ["K7-60", "K7-61", "K7-62"], "Model, derste verilen ölçümlere yaklaşık oturtulmuş bir örnektir.", "The model is an example fitted loosely to the measurements given in the lecture.")

    body += mod("prz", "Nano levha: çok kanal, çok parazit", "Nanosheet: more channel, more parasitics",
                "Levhaları üst üste koymak aynı tabandan daha çok akım çıkarır. Karşılığında kapı ile kaynak arasındaki yüz büyür. Ara parçanın malzemesi ve kalınlığı bu bedeli belirler; paralel levha formülü saçak alanı kaçırır.",
                "Stacking sheets draws more current from the same footprint. In return the face between gate and source grows. The material and thickness of the spacer set this price; the parallel-plate formula misses the fringe field.",
                "",
                [("prS", "Ara parça (nm)", "Spacer (nm)", 5), ("prK", "Ara parça ε<sub>r</sub>", "Spacer ε<sub>r</sub>", 4.4), ("prN", "Levha sayısı", "Number of sheets", 3), ("prW", "Levha genişliği (nm)", "Sheet width (nm)", 30), ("prH", "Levha kalınlığı (nm)", "Sheet thickness (nm)", 5), ("prG", "Levhalar arası kapı (nm)", "Gate between sheets (nm)", 10)],
                ["K7-63"])

    body += mod("ztc", "Kesişme noktası ve kendi kendine ısınma", "Crossing point and self-heating",
                "İki sıcaklığın akım eğrileri tek bir gerilimde kesişir; orada kutuplanan devre sıcaklığı az hisseder. Soğukta oksit ısıyı çok kötü iletir: taban 4 K iken kanal onlarca kelvin olabilir. Isı direnci sabit değildir, sayfa sıcaklıkla değişimini izler.",
                "The current curves of two temperatures cross at one voltage; a circuit biased there hardly feels temperature. In the cold the oxide conducts heat very badly: with a 4 K base the channel can sit tens of kelvin higher. The thermal resistance is not constant, and the page follows its change with temperature.",
                "",
                [("ztA", "Sıcaklık 1 (K)", "Temperature 1 (K)", 300), ("ztB", "Sıcaklık 2, taban (K)", "Temperature 2, base (K)", 4), ("ztV", "V<sub>GS</sub> (V)", "V<sub>GS</sub> (V)", 0.7), ("ztD", "V<sub>DS</sub> (V)", "V<sub>DS</sub> (V)", 0.8), ("ztI", "300 K, 0,9 V'ta akım (µA/µm)", "Current at 300 K, 0.9 V (µA/µm)", 500), ("ztO", "Oksit kalınlığı (nm)", "Oxide thickness (nm)", 25), ("ztM", "Soğumayan direnç payı", "Resistance share that does not cool", 0.35)],
                ["K3-19", "K7-64", "K7-65"])

    body += mod("kks", "Çok kısa kanal: engel artık geçirgen", "Very short channel: the barrier leaks",
                "Kanal birkaç nanometreye inince elektronlar engelin üstünden değil içinden geçer. Kritik sıcaklığın altında soğutmak akımı da eğimi de düzeltmez. Akım tayfı, elektronların hangi enerjiden geçtiğini gösterir.",
                "When the channel shrinks to a few nanometres electrons pass through the barrier rather than over it. Below the critical temperature cooling improves neither the current nor the slope. The current spectrum shows at which energy the electrons pass.",
                "",
                [("ksL", "Engel boyu (nm)", "Barrier length (nm)", 6), ("ksE", "Engel yüksekliği (eV)", "Barrier height (eV)", 0.3), ("ksT", "Sıcaklık (K)", "Temperature (K)", 77), ("ksV", "V<sub>DS</sub> (V)", "V<sub>DS</sub> (V)", 0.1), ("ksM", "Etkin kütle (m₀)", "Effective mass (m₀)", 0.19)],
                ["K7-66", "K7-67", "K7-68"])

    return body + "<script>{" + COMMON_JS + RT.HELPERS + RT.ZLIB + MT.BASE + JS + "}</script>"


JS = r"""
// giriş okuma: aralık dışına çıkan değer sınıra çekilir
const G=(q,d,a,b)=>Math.min(b,Math.max(a,P(q,d))),Gi=(q,d,a,b)=>Math.round(G(q,d,a,b));
const p10=x=>10*Math.log10(x),clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),pct=(v,d=1)=>v>0&&v<1e-4?us(100*v)+' %':fx(100*v,d)+' %';
const on=(ids,fn)=>ids.split(' ').forEach(i=>$('#'+i).addEventListener('input',fn));
const l10=x=>x>0?Math.log10(x):-400,cl=(y,lo,hi)=>y.map(v=>v>=lo&&v<=hi?v:NaN),alt=(y,lo)=>y.map(v=>v>lo?v:lo);
const kok=(f,a,b,n=50)=>{let u=f(a);for(let i=0;i<n;i++){const m=(a+b)/2,v=f(m);if((v>0)===(u>0)){a=m;u=v}else b=m}return(a+b)/2};
const rnd=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
// üslü yazım: 3,6×10¹⁵; us10 logaritmadan yazar, taşmaz
const UST='⁰¹²³⁴⁵⁶⁷⁸⁹',ust=n=>(n<0?'⁻':'')+[...String(Math.abs(n))].map(c=>UST[c]).join(''),us10=l=>{if(!isFinite(l))return'—';let e=Math.floor(l+1e-9),m=10**(l-e);if(m>=9.95){m=1;e++}return Math.abs(e)>60?'10'+ust(Math.round(l)):m.toFixed(1)+'×10'+ust(e)},us=x=>x>0?us10(Math.log10(x)):'0';
const say=(x,d=2)=>x>0&&(x<1e-3||x>=9999.5)?us(x):fx(x,d),Tk=t=>(t<1?fx(t*1e3,t<.01?1:0)+' mK':fx(t,t<10&&t%1?1:0)+' K');
// değişmezler ve silisyum; E eV, N cm⁻³, T K
const QE=1.602176634e-19,KQ=KB/QE,HP=6.62607015e-34,HB=HP/TAU,ME=9.1093837e-31,ES=11.7*EPS0,EOX=3.9*EPS0,L10=Math.LN10;
const lna=(a,b)=>Math.max(a,b)+Math.log1p(Math.exp(-Math.abs(a-b))),l1e=x=>x>40?x:Math.log1p(Math.exp(x));
const Ncv=(T,m)=>2*(TAU*m*ME*KB*T/(HP*HP))**1.5/1e6,NCf=T=>Ncv(T,1.08),NVf=T=>Ncv(T,.56),Eg=T=>1.17-4.73e-4*T*T/(T+636),lni=T=>.5*Math.log(NCf(T)*NVf(T))-Eg(T)/(2*KQ*T);
// donma: serbest oranın ln'i; Fermi potansiyeli tam iyonlaşmayla (pF) ve donmayla (pFs)
const lnfr=(N,T,Ed=.045,g=4,Nb=NVf(T))=>Math.LN2-lna(0,.5*lna(0,Math.log(4*N)-Math.log(Nb/g)+Ed/(KQ*T)));
const pF=(N,T)=>KQ*T*(Math.log(N)-lni(T)),pFs=(N,T)=>pF(N,T)+KQ*T*lnfr(N,T);
const taban=(T,w)=>w*(1+(KQ*T/w)**3)**(1/3);// kT ile bant kuyruğu arasında yumuşak geçiş
const ndP=(N,T,vb=0)=>Math.sqrt(ES*QE*N*1e6/(2*Math.max(.05,1.5*pF(N,T)+vb)));
const TX=(a=4,b=300,n=120)=>rng(a,b,n);

// ================================================================ 1. foton sayısı
function fot(){const f=G('#foF',5,.01,1e6)*1e9,t=G('#foT',.02,.001,1e4),A=G('#foA',40,0,200),ns=(f,t)=>1/Math.expm1(HP*f/(KB*t)),ex=(f,t)=>1/(1+Math.exp(HP*f/(KB*t))),X=logsp(.004,400,200),x=HP*f/(KB*t),n=ns(f,t),tn=HP*f/KB/Math.log(101),n3=ns(f,300),art=n3*10**(-A/10);
 plot($('#fotP1'),{x0:.004,x1:400,xlog:1,y0:-8,y1:5,xl:T('sıcaklık (K)','temperature (K)'),yl:T('log₁₀ foton sayısı','log₁₀ photon number'),lgl:1,s:[{x:X,y:cl(X.map(v=>l10(ns(f,v))),-8,9),c:'s1',l:eng(f,'Hz')},{x:X,y:cl(X.map(v=>l10(KB*v/(HP*f))),-8,9),c:'s2d',l:'kT/hf'},{x:X,y:cl(X.map(v=>l10(ns(4*f,v))),-8,9),c:'s4',l:eng(4*f,'Hz')}],h:[{v:0,c:'ref'}],v:[{v:t,c:'vm',l:Tk(t)}]});
 plot($('#fotP2'),{x0:.004,x1:400,xlog:1,y0:0,y1:55,xl:T('sıcaklık (K)','temperature (K)'),yl:T('1 durumunda olma (%)','population of state 1 (%)'),lgl:1,s:[{x:X,y:X.map(v=>100*ex(f,v)),c:'s1',l:eng(f,'Hz')},{x:X,y:X.map(v=>100*ex(4*f,v)),c:'s4',l:eng(4*f,'Hz')}],h:[{v:50,c:'vz'}],v:[{v:t,c:'vm',l:Tk(t)}]});
 const p=ex(f,t);draw('#fotSch',190,Z.w([70,50],[190,50])+Z.w([70,140],[190,140])+Z.t(196,54,'|1⟩')+Z.t(196,144,'|0⟩')+`<path class="par" d="M130 136V56" marker-end="url(#anAh)"/>`+Z.t(138,100,'hf = '+eng(HP*f/QE,'eV'))+[...Array(10)].map((_,i)=>`<circle class="dot" cx="${78+i*11}" cy="${i<Math.round(10*p)?50:140}" r="4"/>`).join('')+Z.t(70,26,T('on kübitten uyarılı olan: ','excited out of ten: ')+Math.round(10*p),'cap')+Z.t(70,172,'T = '+Tk(t),'cap'));
 $('#fotOut').innerHTML=kv('hf/k',eng(HP*f/KB,'K')+' · hf = '+eng(HP*f/QE,'eV'))+kv2(T('Kip başına ısıl foton','Thermal photons per mode'),'kT/hf = '+say(KB*t/(HP*f)),n>0?say(n):us10(-x/L10))+kv(T('Isıl dengede 1 durumu','State 1 in equilibrium'),pct(p,2),p<.01?'good':'bad')+kv(T('0,01 fotonun altı için','Below 0.01 photon needs'),'T < '+eng(tn,'K'))+kv(T('300 K gürültüsünden geriye kalan','What is left of the 300 K noise'),fx(n3,n3<10?2:0)+' → '+say(art,3)+T(' foton',' photons'),art<.01?'good':'')+kv(T('Aynı temizlikte 4 kat frekans','Four times the frequency, same purity'),Tk(4*t))}
on('foF foT foA',fot);

// ================================================================ 2. kuantum kuyusu
function duzeyler(U,a,m){const z0=Math.sqrt(2*m*ME*U*QE)*a/2/HB,r=[];for(let n=0;n*PI/2<z0&&n<40;n++){const g=z=>z-n*PI/2-Math.atan(Math.sqrt(Math.max(0,z0*z0-z*z))/z),z=kok(g,n*PI/2+1e-12,Math.min(z0,(n+1)*PI/2)),k=2*z/a,q=2*Math.sqrt(Math.max(0,z0*z0-z*z))/a,c=n%2?Math.sin(z):Math.cos(z),ic=a/2+(n%2?-1:1)*Math.sin(2*z)/(2*k),ds=q>0?c*c/q:1e9*a;r.push({n,E:(HB*k)**2/(2*m*ME)/QE,k,q,c,N:1/Math.sqrt(ic+ds),dis:ds/(ic+ds)})}return r}
function kuy(){const a=G('#kyA',1,.1,500)*1e-9,U=G('#kyU',2,.001,50),m=G('#kyM',1,.01,5),t=G('#kyT',300,.01,1e3),D=duzeyler(U,a,m),e1=(PI*HB/a)**2/(2*m*ME)/QE,X=rng(-1.2,1.2,400),W=['s1','s2','s3'],olc=Math.min(U,D[Math.min(2,D.length-1)].E*1.5)*.13;
 const psi=(d,x)=>{const s=x*a,h=a/2;return d.N*Math.sqrt(a/2)*(Math.abs(s)<h?(d.n%2?Math.sin(d.k*s):Math.cos(d.k*s)):(d.n%2&&s<0?-1:1)*d.c*Math.exp(-d.q*(Math.abs(s)-h)))},y1=Math.min(U*1.12,D[Math.min(2,D.length-1)].E*1.7+1e-9),mv=y1<.3?1e3:1;
 plot($('#kuyP1'),{x0:-1.2*a*1e9,x1:1.2*a*1e9,y0:0,y1:y1*mv,xl:T('konum (nm)','position (nm)'),yl:T('enerji (','energy (')+(mv>1?'meV)':'eV)'),s:[{x:[-1.2,-.5,-.5,.5,.5,1.2].map(v=>v*a*1e9),y:[U,U,0,0,U,U].map(v=>v*mv),c:'s4'},...D.slice(0,3).map((d,i)=>({x:X.map(v=>v*a*1e9),y:X.map(v=>(d.E+olc*psi(d,v))*mv),c:W[i],l:'E'+(i+1)+' = '+eng(d.E,'eV')}))],h:D.slice(0,3).map(d=>({v:d.E*mv,c:'vm'}))});
 const w=logsp(1,200,60),lg=x=>Math.log10(x*1e3),ar=w.map(v=>{const q=duzeyler(U,v*1e-9,m);return q.length>1?lg(q[1].E-q[0].E):NaN}),kt=KQ*t;
 plot($('#kuyP2'),{x0:1,x1:200,xlog:1,y0:-3,y1:4,xl:T('kuyu genişliği (nm)','well width (nm)'),yl:T('log₁₀ aralık (meV)','log₁₀ spacing (meV)'),s:[{x:w,y:ar,c:'s1',l:T('sonlu kuyu','finite well')},{x:w,y:w.map(v=>lg(3*(PI*HB/(v*1e-9))**2/(2*m*ME)/QE)),c:'s2d',l:T('sonsuz kuyu','infinite well')}],h:[{v:lg(kt),c:'vz'},{v:lg(KQ*4.2),c:'vm'}],v:[{v:a*1e9,c:'vm',l:fx(a*1e9,1)+' nm'}]});
 const bas=Math.sqrt(3*(PI*HB)**2/(2*m*ME*KB*t)),d2=D.length>1?D[1].E-D[0].E:NaN,by=e=>160-120*Math.min(1,e/U);draw('#kuySch',190,Z.w([20,40],[90,40],[90,160],[210,160],[210,40],[280,40])+D.slice(0,6).map((d,i)=>`<path class="${i?'blk':'par'}" d="M90 ${by(d.E)}H210"/>`).join('')+Z.ar(150,172,212,172)+Z.ar(150,172,88,172)+Z.t(128,187,'a = '+fx(a*1e9,1)+' nm','cap')+Z.t(216,104,'U = '+eng(U,'eV')));
 $('#kuyOut').innerHTML=kv2(T('İlk düzey','First level'),'π²ħ²/2ma² = '+eng(e1,'eV'),eng(D[0].E,'eV'))+kv(T('Bağlı düzey sayısı','Bound levels'),D.length>=40?'≥ 40':D.length)+kv(T('Kuyunun dışında bulunma','Probability outside the well'),D.slice(0,2).map((d,i)=>'E'+(i+1)+': '+pct(d.dis,1)).join(' · '))+kv(T('İlk iki düzeyin aralığı','Spacing of the first two levels'),isFinite(d2)?eng(d2,'eV')+' = '+fx(d2/kt,1)+' kT':T('ikinci düzey yok','no second level'),d2>kt?'good':'')+kv(T('Aralığın kT olduğu genişlik','Width where the spacing equals kT'),fx(bas*1e9,1)+' nm @ '+Tk(t))+kv(T('Isıl dalga boyu','Thermal wavelength'),eng(HP/Math.sqrt(TAU*m*ME*KB*t),'m'))}
on('kyA kyU kyM kyT',kuy);

// ================================================================ 3. engel
function tun(){const V=G('#tuV',2,.001,20),E=G('#tuE',1,.0005,40),L=G('#tuL',.5,.01,50),m=G('#tuM',1,.01,5),t=G('#tuT',300,.01,2e3),c=Math.sqrt(2*m*ME*QE)/HB*1e-9;
 const lt=(E,L)=>{const d=V-E;if(Math.abs(d)<1e-9*V)return-Math.log10(1+(c*L)**2*E/4*1);const s=c*Math.sqrt(Math.abs(d))*L;if(d>0){if(s>300)return(-2*s+Math.log(16*E*d/V/V))/L10;return-Math.log10(1+V*V*Math.sinh(s)**2/(4*E*d))}return-Math.log10(1+V*V*Math.sin(s)**2/(-4*E*d))},w=(E,L)=>E<V?-2*c*Math.sqrt(V-E)*L/L10:0,R=E>V?((Math.sqrt(E)-Math.sqrt(E-V))/(Math.sqrt(E)+Math.sqrt(E-V)))**2:1;
 const X=rng(.01,Math.max(3*L,1),160),y0=Math.max(-40,Math.floor(Math.min(lt(E,X[159]),w(E,X[159]))/2)*2-1),l0=lt(E,L);plot($('#tunP1'),{x0:0,x1:X[159],y0,y1:.5,xl:T('engel kalınlığı (nm)','barrier thickness (nm)'),yl:T('log₁₀ geçme olasılığı','log₁₀ transmission'),s:[{x:X,y:alt(X.map(v=>lt(E,v)),y0),c:'s1',l:T('tam çözüm','exact')},{x:X,y:alt(X.map(v=>w(E,v)),y0),c:'s2d',l:'e^(−2κL)'}],v:[{v:L,c:'vm',l:fx(L,2)+' nm'}]});
 const e=rng(.004,3,500);plot($('#tunP2'),{x0:0,x1:3,y0:0,y1:1.05,xl:'E / V',yl:T('geçme olasılığı','transmission'),lgl:1,s:[{x:e,y:e.map(v=>10**lt(v*V,L)),c:'s1',l:T('engel','barrier')},{x:e,y:e.map(v=>v<=1?0:1-((Math.sqrt(v)-Math.sqrt(v-1))/(Math.sqrt(v)+Math.sqrt(v-1)))**2),c:'s2',l:T('basamak','step')}],v:[{v:E/V,c:'vm'}]});
 const y=v=>150-Math.min(1.35,v/V)*85;draw('#tunSch',190,Z.w([10,150],[120,150],[120,65],[180,65],[180,150],[290,150])+Z.w([10,y(E)],[112,y(E)]).replace('<path','<path class="dash"')+(()=>{let d='',a=14,q=.25;for(let x=10;x<=118;x++)d+=(d?'L':'M')+x+' '+(y(E)-a*Math.sin((x-120)*q)).toFixed(1);const b=a*Math.max(.04,10**(l0/2));d+='';let g='';for(let x=182;x<=290;x++)g+=(g?'L':'M')+x+' '+(y(E)-b*Math.sin((x-182)*q)).toFixed(1);return`<path class="blk" d="${d}"/><path class="par" d="${g}"/>`})()+Z.t(126,58,'V = '+eng(V,'eV'))+Z.t(12,30,'E = '+eng(E,'eV'))+Z.t(136,168,fx(L,2)+' nm','cap'));
 $('#tunOut').innerHTML=kv2(T('Geçme olasılığı','Transmission'),'e^(−2κL) = '+(E<V?us10(w(E,L)):'1'),l0<-3?us10(l0):pct(10**l0,2))+kv(T('Dalganın sönme boyu 1/κ','Decay length 1/κ'),E<V?fx(1/(c*Math.sqrt(V-E)),3)+' nm':T('sönmez','no decay'))+kv(T('Kalınlık 0,1 nm artarsa','If 0.1 nm is added'),'÷ '+fx(10**(l0-lt(E,L+.1)),1))+kv(T('Engeli ısıyla aşma e^(−ΔE/kT)','Thermal hop e^(−ΔE/kT)'),E<V?us10(-(V-E)/(KQ*t)/L10)+' @ '+Tk(t):'1')+kv(T('Hangisi baskın?','Which one wins?'),E>=V?T('elektron zaten engelin üstünde','already above the barrier'):l0>-(V-E)/(KQ*t)/L10?T('tünelleme: soğutmak kapatmaz','tunnelling: cooling does not stop it'):T('ısıl aşma: soğutmak kapatır','thermal: cooling stops it'),E<V&&l0>-(V-E)/(KQ*t)/L10?'bad':'good')+kv(T('Aynı yükseklikte basamaktan yansıma','Reflection from a step of this height'),pct(R,1))}
on('tuV tuE tuL tuM tuT',tun);

// ================================================================ 4. Kronig–Penney bantları
function bnt(){const p=G('#bnP',4.712,.05,60),a=G('#bnA',.5,.05,20)*1e-9,mu=G('#bnU',1400,1,1e6)*1e-4,me=G('#bnM',.26,.01,5),f=z=>p*(z<1e-6?1:Math.sin(z)/z)+Math.cos(z),En=z=>(HB*z/a)**2/(2*ME)/QE,Bn=[];
 for(let n=0;n<4;n++){const v=(n+1)*PI,s=n%2?-1:1,g=z=>s*f(z)-1;Bn.push([kok(g,n*PI+1e-9+(n?1e-6:0),v-1e-9,60),v])}
 const z=rng(.01,4*PI,900);plot($('#bntP1'),{x0:0,x1:4,y0:-2.5,y1:Math.max(3,Math.min(8,p+1.5)),xl:'αa/π',yl:'P·sin(αa)/αa + cos(αa)',s:[{x:z.map(v=>v/PI),y:z.map(f),c:'s1'},...Bn.map(([u,v])=>({x:[u/PI,v/PI],y:[0,0],c:'s2'}))],h:[{v:1,c:'vz'},{v:-1,c:'vz'}]});
 const S=[],W=['s1','s2','s3'];Bn.slice(0,3).forEach(([u,v],n)=>{const q=rng(u,v,160),k=q.map(x=>Math.acos(clamp(f(x),-1,1))/PI),e=q.map(En),o=k.map((_,i)=>i).sort((i,j)=>k[i]-k[j]),kk=o.map(i=>k[i]),ee=o.map(i=>e[i]);S.push({x:[...kk.map(x=>-x).reverse(),...kk],y:[...[...ee].reverse(),...ee],c:W[n],l:T('bant ','band ')+(n+1)})});const y1=En(3*PI)*1.12;plot($('#bntP2'),{x0:-1,x1:1,y0:0,y1,xl:'ka/π',yl:T('enerji (eV)','energy (eV)'),s:S});
 // tabandaki etkin kütle: E(k) ≈ E0 + ħ²k²/2m*
 const [u,v]=Bn[0],zq=kok(x=>f(x)-Math.cos(.05*PI),u,v),ms=(HB*.05*PI/a)**2/(2*(En(zq)-En(u))*QE)/ME,g1=En(Bn[1][0])-En(PI),tau=mu*me*ME/QE,vt=Math.sqrt(3*KB*300/(me*ME)),y=e=>172-150*Math.min(1,e/y1);
 draw('#bntSch',190,Bn.slice(0,3).map(([u,v],i)=>`<rect class="blk"${i==1?` style="stroke:var(--hot)"`:""} x="60" y="${y(En(v)).toFixed(1)}" width="110" height="${Math.max(2,y(En(u))-y(En(v))).toFixed(1)}"/>`+Z.t(178,(y(En(u))+y(En(v)))/2+4,T('bant ','band ')+(i+1),'cap')).join('')+Z.ar(40,176,40,14)+Z.t(26,12,'E')+Z.t(64,(y(En(PI))+y(En(Bn[1][0])))/2+4,T('yasak aralık ','gap ')+fx(g1,2)+' eV'));
 $('#bntOut').innerHTML=Bn.slice(0,2).map(([u,v],i)=>kv(T('Bant ','Band ')+(i+1),fx(En(u),2)+' … '+fx(En(v),2)+' eV · '+T('genişlik ','width ')+fx(En(v)-En(u),2)+' eV')).join('')+kv(T('Yasak aralık','Band gap'),fx(g1,2)+' eV')+kv2(T('Bant tabanında etkin kütle','Effective mass at the band bottom'),T('serbest elektron 1 m₀','free electron 1 m₀'),fx(ms,2)+' m₀')+kv(T('Çarpışmalar arası süre µm*/q','Time between collisions µm*/q'),eng(tau,'s'))+kv(T('300 K\'de serbest yol','Mean free path at 300 K'),eng(tau*vt,'m')+' · v = '+us(vt)+' m/s')}
on('bnP bnA bnU bnM',bnt);

// ================================================================ 5. Fermi ve durum yoğunluğu
function fer(){const t=G('#feT',4.2,.005,1e3),e=G('#feE',10,-2e3,2e3)*1e-3,w=G('#feW',5,.5,200)*1e-9,ef=G('#feF',30,-500,2e3)*1e-3,kt=KQ*t,fd=(E,t)=>1/(1+Math.exp(Math.min(700,E/(KQ*t)))),X=rng(-80,80,600);
 plot($('#ferP1'),{x0:-80,x1:80,y0:0,y1:1.05,xl:'E − E_F (meV)',yl:T('dolu olma olasılığı','occupation'),s:[{x:X,y:X.map(v=>fd(v/1e3,t)),c:'s1',l:Tk(t)},{x:X,y:X.map(v=>fd(v/1e3,300)),c:'s2d',l:'300 K'}],v:[{v:e*1e3,c:'vm'}]});
 const g2=2*.19*ME/(PI*HB*HB)*QE/1e4,E1=(PI*HB/w)**2/(2*.916*ME)/QE,En=n=>E1*(n*n-1),gs=E=>{let n=0;while(n<200&&En(n+1)<=E)n++;return n},top=Math.max(.15,ef*2,En(2)*1.6),Y=rng(-.02*top,top,600),Ns=t=>{let s=0;for(let n=1;n<200&&En(n)<ef+60*KQ*Math.max(t,1);n++)s+=g2*KQ*t*l1e((ef-En(n))/(KQ*t));return s},ym=Math.min(8,gs(top)+1);
 plot($('#ferP2'),{x0:-20*top,x1:1e3*top,y0:0,y1:ym,xl:T('ilk alt banda göre enerji (meV)','energy above the first subband (meV)'),yl:T('durum · doluluk (g₂B)','states · occupation (g₂D)'),s:[{x:Y.map(v=>1e3*v),y:Y.map(gs),c:'s4',l:T('durum yoğunluğu','density of states')},{x:Y.map(v=>1e3*v),y:Y.map(v=>gs(v)*fd(v-ef,t)),c:'s1',l:T('dolu, ','filled, ')+Tk(t)},{x:Y.map(v=>1e3*v),y:Y.map(v=>gs(v)*fd(v-ef,300)),c:'s2d',l:T('dolu, 300 K','filled, 300 K')}],v:[{v:ef*1e3,c:'vm',l:'E_F'}]});
 const gn=2*Math.log(9)*kt,f=fd(e,t),q=v=>150-115*v;let d='';for(let i=0;i<=120;i++){const E=(i-60)/60*.08;d+=(i?'L':'M')+(40+i*1.8)+' '+q(fd(E,t)).toFixed(1)}draw('#ferSch',190,Z.ar(34,154,34,22)+Z.ar(34,154,276,154)+`<path class="blk" d="${d}"/><path class="dash" d="M148 26V154"/>`+Z.t(140,172,'E'+sb('F'))+Z.t(12,40,'1')+Z.t(12,154,'0')+Z.t(170,46,T('geçiş ','edge ')+eng(gn,'eV')));
 $('#ferOut').innerHTML=kv2(T('Bu enerjide doluluk','Occupation at this energy'),'e^(−E/kT) = '+(e>0?us10(-e/kt/L10):'—'),f<1e-3?us10(-e/kt/L10):fx(f,3))+kv(T('%90 → %10 geçiş genişliği','90 % → 10 % edge width'),'4,4 kT = '.replace(',',T(',','.'))+eng(gn,'eV'))+kv(T('Aynı enerjinin frekansı','Same energy as a frequency'),eng(gn*QE/HP,'Hz')+(gn*QE/HP<5e9?T(' · kübit aralığından dar',' · below the qubit spacing'):''),gn*QE/HP<5e9?'good':'')+kv(T('İkinci alt bant','Second subband'),eng(En(2),'eV')+' = '+fx(En(2)/kt,1)+' kT')+kv(T('Alt bant başına durum','States per subband'),us(g2)+' cm⁻²eV⁻¹')+kv2(T('Kanaldaki elektron','Electrons in the channel'),T('g₂B·E_F = ','g₂D·E_F = ')+us(g2*Math.max(0,ef)),us(Ns(t))+' cm⁻²')}
on('feT feE feW feF',fer);

// ================================================================ 6. donma
function don(){const N=G('#doN',1e16,1e12,1e20),Ed=G('#doE',45,1,400)/1e3,t=G('#doT',77,1,900),A=Math.min(G('#doA',0,0,1e20),.999*N),ny=segv('#doS')==='n',g=ny?2:4,Nb=ny?NCf:NVf,D=N-A,mott=3.7e18*(Ed/.045)**3;
 const ln=t=>{const a=Math.log(Nb(t)/g)-Ed/(KQ*t);let x;if(A>0){if(a<-600)x=a+Math.log(D/A);else{const n1=Math.exp(a),b=n1+A;x=Math.log(2*n1*D/(b+Math.sqrt(b*b+4*n1*D)))}}else x=Math.log(D)+lnfr(D,t,Ed,g,Nb(t));const i=lni(t);return i-x>-30?Math.log(Math.exp(x)/2+Math.sqrt(Math.exp(2*x)/4+Math.exp(2*i))):x};
 const X=rng(4,700,350),Lt=ln(t)/L10,y=X.map(v=>ln(v)/L10);plot($('#donP1'),{x0:0,x1:700,y0:6,y1:19,xl:T('sıcaklık (K)','temperature (K)'),yl:T('log₁₀ taşıyıcı (cm⁻³)','log₁₀ carriers (cm⁻³)'),s:[{x:X,y:cl(y,6,21),c:'s1',l:T('serbest taşıyıcı','free carriers')},{x:X,y:X.map(()=>Math.log10(D)),c:'s2d',l:T('tam iyonlaşma','full ionisation')},{x:X,y:cl(X.map(v=>lni(v)/L10),6,21),c:'s4',l:'nᵢ'}],v:[{v:t,c:'vm',l:Tk(t)}]});
 const fark=v=>1e3*KQ*v*(Math.log(Nb(v))-ln(v)),Xt=logsp(2,600,160),yf=Xt.map(fark);plot($('#donP2'),{x0:2,x1:600,xlog:1,y0:0,y1:Math.max(300,Math.ceil(Math.max(...yf)/100)*100),xl:T('sıcaklık (K)','temperature (K)'),yl:ny?'E_C − E_F (meV)':'E_F − E_V (meV)',lgl:1,s:[{x:Xt,y:yf,c:'s1',l:T('donma hesaba katılı','with freeze-out')},{x:Xt,y:alt(Xt.map(v=>1e3*KQ*v*Math.log(Nb(v)/D)),0),c:'s2d',l:T('tam iyonlaşma sayılırsa','assuming full ionisation')}],h:[{v:1e3*Ed,c:'vz'},{v:500*Ed,c:'vm'}],v:[{v:t,c:'vm'}]});
 const r=10**(Lt)/D,t90=kok(v=>ln(v)-Math.log(.9*D),15,ln(700)>Math.log(.9*D)?300+400*(ln(300)<Math.log(.9*D)):700),say10=Math.round(clamp(r,0,1)*8);draw('#donSch',190,Z.w([30,40],[270,40])+Z.w([30,150],[270,150])+Z.t(34,30,ny?'E'+sb('C'):'E'+sb('V'))+Z.t(34,168,ny?'E'+sb('V'):'E'+sb('C'))+[...Array(8)].map((_,i)=>`<path class="blk" d="M${42+i*28} 74h16"/><circle class="dot" cx="${50+i*28}" cy="${i<say10?32:74}" r="4.5"/>`).join('')+Z.t(120,104,'E'+sb('d')+' = '+fx(1e3*Ed,0)+' meV = '+fx(Ed/(KQ*t),1)+' kT')+Z.t(120,124,T('serbest: ','free: ')+(r<1e-3?us10(Lt-Math.log10(D)):pct(Math.min(r,1),0)),'cap'));
 $('#donOut').innerHTML=kv2(T('Serbest taşıyıcı','Free carriers'),T('N = ','N = ')+us(D),us10(Lt)+' cm⁻³')+kv(T('İyonlaşan oran','Ionised fraction'),r>1.02?T('ısıl çiftler baskın','thermal pairs dominate'):r<1e-3?us10(Lt-Math.log10(D)):pct(Math.min(r,1),1),r>.9?'good':r<.2?'bad':'')+kv(T('%90 iyonlaşma sıcaklığı','90 % ionisation temperature'),ln(700)<Math.log(.9*D)?'> 700 K':fx(t90,0)+' K')+kv(T('Fermi düzeyinin yeri','Fermi level'),fx(fark(t),1)+T(' meV, banttan',' meV from the band'))+kv(T('Katkı atomları arası','Dopant spacing'),fx(N**(-1/3)*1e7,1)+' nm')+kv(T('Metal geçişi','Metal transition'),N>=mott?T('üstünde: bu formül geçmez, malzeme donmaz','above it: the formula fails, no freeze-out'):T('altında (','below it (')+us(mott)+' cm⁻³)',N>=mott?'good':'')+kv('nᵢ',us10(lni(t)/L10)+' cm⁻³')}
seg('#doS',don);on('doN doE doT doA',don);

// ================================================================ 7. hacimde hareketlilik, özdirenç ve hız
const arora=(N,t,ny)=>{const s=t/300,[a,b,c,d]=ny?[88,7.4e8,2.33,1.26e17]:[54.3,1.36e8,2.23,2.35e17];return a*s**-.57+b*t**-c/(1+N/(d*s**2.4)*.88*s**-.146)},vdoy=t=>2.4e7/(1+.8*Math.exp(t/600));
function dir(){const N=G('#diN',1e16,1e12,1e20),t=G('#diT',77,30,600),E=G('#diE',1e3,1,1e6),ny=segv('#diS')==='n',g=ny?2:4,Nb=ny?NCf:NVf,n=t=>N*Math.exp(N>3.7e18?0:lnfr(N,t,.045,g,Nb(t))),mu=t=>arora(N,t,ny),X=logsp(30,600,160),sg=t=>QE*n(t)*mu(t);
 plot($('#dirP1'),{x0:30,x1:600,xlog:1,y0:1,y1:5.5,xl:T('sıcaklık (K)','temperature (K)'),yl:T('log₁₀ hareketlilik (cm²/Vs)','log₁₀ mobility (cm²/Vs)'),xf:v=>v,s:[{x:X,y:X.map(v=>l10(mu(v))),c:'s1',l:us(N)+' cm⁻³'},{x:X,y:X.map(v=>l10(arora(1e13,v,ny))),c:'s2d',l:T('neredeyse saf','nearly pure')}],v:[{v:t,c:'vm',l:Tk(t)}]});
 const Y=X.map(v=>l10(sg(v))),m=Math.max(...Y);plot($('#dirP2'),{x0:30,x1:600,xlog:1,y0:Math.floor(m)-6,y1:Math.ceil(m),xl:T('sıcaklık (K)','temperature (K)'),yl:T('log₁₀ iletkenlik (S/cm)','log₁₀ conductivity (S/cm)'),lgl:1,s:[{x:X,y:alt(Y,Math.floor(m)-6),c:'s1',l:T('donmayla','with freeze-out')},{x:X,y:X.map(v=>l10(QE*N*mu(v))),c:'s2d',l:T('donma yok sayılırsa','ignoring freeze-out')}],v:[{v:t,c:'vm',l:Tk(t)}]});
 let tm=X[0];X.forEach((v,i)=>{if(Y[i]===m)tm=v});const M=mu(t),vs=vdoy(t),vv=M*E/(1+M*E/vs);draw('#dirSch',190,`<rect class="blk" x="50" y="60" width="190" height="60"/>`+(()=>{const r=rnd(3);let x=60,y=90,d='M60 90';for(let i=0;i<14;i++){x+=12;y=clamp(90+(r()-.5)*56,66,114);d+=`L${x} ${y.toFixed(0)}`}return`<path class="par" d="${d}"/>`})()+Z.ar(232,140,60,140)+Z.t(110,158,'E = '+eng(E,'V/cm'))+Z.t(60,44,'v = '+us(vv)+' cm/s')+Z.dot(60,90));
 $('#dirOut').innerHTML=kv(T('Hareketlilik','Mobility'),(M>=9999?String(Math.round(M)):fx(M,0))+' cm²/Vs · 300 K: '+fx(mu(300),0))+kv2(T('Özdirenç','Resistivity'),'1/(qNµ) = '+eng(1/(QE*N*M),'Ω·cm'),eng(1/sg(t),'Ω·cm'))+kv(T('İletkenlik tepesi','Conductivity peak'),fx(tm,0)+' K')+kv2(T('Sürüklenme hızı','Drift velocity'),'µE = '+us(M*E),us(vv)+' cm/s')+kv(T('Doymanın başladığı alan','Field where saturation starts'),eng(vs/M,'V/cm'))+kv(T('Katkı atomları arası','Dopant spacing'),fx(N**(-1/3)*1e7,1)+' nm'+(N>3.7e18?T(' · metal gibi, donmaz',' · metallic, no freeze-out'):''))}
seg('#diS',dir);on('diN diT diE',dir);

// ================================================================ 8. kriyostat
function kri(){const Pw=G('#krP',1,1e-9,1e4),t=G('#krT',4.2,.005,299),et=G('#krE',1,.01,100)/100,n=G('#krN',100,1,1e6),R=G('#krR',1,1e-4,1e5),t1=G('#krH',3.5,.02,300),t2=Math.min(G('#krC',.01,.002,299),t1),B=G('#krB',10,1e-3,1e9)*1e-6,car=t=>(300-t)/t,L0=2.44e-8,X=logsp(.01,290,160);
 plot($('#kriP1'),{x0:.01,x1:300,xlog:1,y0:-2,y1:8,xl:T('soğuk katın sıcaklığı (K)','cold stage temperature (K)'),yl:T('log₁₀ prizden güç / W','log₁₀ wall power per W'),s:[{x:X,y:X.map(v=>l10(car(v)/et)),c:'s1',l:T('gerçek makine','real machine')},{x:X,y:X.map(v=>l10(car(v))),c:'s2d',l:T('Carnot sınırı','Carnot limit')}],v:[{v:t,c:'vm',l:Tk(t)}]});
 // telin ısısı: κ = L0·T/ρ olan telde sıcaklık profili adım adım izlenir
 const M=400;let Q=0;for(let i=0;i<M;i++){const T_=t2+(t1-t2)*(i+.5)/M;Q+=L0*T_/R*(t1-t2)/M}const r=logsp(.01,1e4,120);plot($('#kriP2'),{x0:.01,x1:1e4,xlog:1,y0:-12,y1:0,xl:T('bir telin direnci (Ω)','resistance of one wire (Ω)'),yl:T('log₁₀ taşınan ısı (W)','log₁₀ heat carried (W)'),s:[{x:r,y:r.map(v=>l10(n*L0*(t1*t1-t2*t2)/2/v)),c:'s1',l:fx(n,0)+T(' tel',' wires')},{x:r,y:r.map(v=>l10(L0*(t1*t1-t2*t2)/2/v)),c:'s4',l:T('tek tel','one wire')}],h:[{v:l10(B),c:'vz'}],v:[{v:R,c:'vm'}]});
 const kat=[['300 K',14],['50 K',50],['4 K',86],['0,1 K'.replace(',',T(',','.')),122],['10 mK',158]];draw('#kriSch',190,kat.map(([a,y],i)=>`<rect class="blk"${i==4?` style="stroke:var(--hot)"`:""} x="${60+i*8}" y="${y}" width="${150-i*16}" height="8"/>`+Z.t(218,y+9,a,'cap')).join('')+Z.w([120,22],[120,158])+Z.w([150,22],[150,158])+Z.t(6,110,T('teller','wires'),'cap')+Z.ar(46,106,116,106));
 $('#kriOut').innerHTML=kv2(T('Prizden çekilen güç','Power from the wall'),T('Carnot ','Carnot ')+eng(Pw*car(t),'W'),eng(Pw*car(t)/et,'W'))+kv(T('4,2 K\'de kaynayan helyum','Helium boiled at 4.2 K'),say(Pw*3600/(20.9*125),2)+T(' L/saat',' L/hour'))+kv2(T('Tek telin taşıdığı ısı','Heat through one wire'),'L₀(T₁²−T₂²)/2R = '+eng(L0*(t1*t1-t2*t2)/2/R,'W'),eng(Q,'W'))+kv(T('Bütün teller','All wires'),eng(n*Q,'W')+' / '+eng(B,'W'),n*Q<B?'good':'bad')+kv(T('Bütçeye sığan tel','Wires that fit the budget'),Q>0?say(Math.floor(B/Q),0):'∞')+kv(T('Isıl gerilim 1 kT/q','Thermal voltage kT/q'),eng(KQ*t,'V'))}
on('krP krT krE krN krR krH krC krB',kri);

// ================================================================ 9. eşik gerilimi
const tuzV=(N,T,N0,cox)=>{const a=pF(N,T),s=.011,Ef=-(Eg(T)/2-a),kt=KQ*T;let g=0;const M=400;for(let i=0;i<M;i++){const e=-6*s*(1-(i+.5)/M),x=(e-Ef)/kt;g+=N0/(s*Math.sqrt(PI))*Math.exp(-((e/s)**2))/(1+Math.exp(clamp(x,-600,600)))*6*s/M}return QE*g*1e4/cox};
function vtm(N,T,tox,vsb=0,N0=0){const cox=EOX/tox,f=pF(N,T),fs=pFs(N,T),ps=Math.max(.05,f+fs+vsb),qd=Math.sqrt(2*ES*QE*N*1e6*ps)/cox;return{f,fs,ps,qd,cox,tz:N0?tuzV(N,T,N0,cox):0,vt:f-Eg(T)/2+qd+(N0?tuzV(N,T,N0,cox):0),xd:Math.sqrt(2*ES*ps/(QE*N*1e6))}}
function esk(){const N=G('#esN',1e18,1e14,3e18),tox=G('#esX',2,.3,100)*1e-9,t=G('#esT',4.2,2,450),N0=G('#esD',0,0,1e14),X=TX(2,400,130),Z0=v=>vtm(N,v,tox,0,0).vt,z=vtm(N,t,tox,0,N0),o=vtm(N,300,tox,0,N0),Y=X.map(Z0),Yt=X.map(v=>vtm(N,v,tox,0,N0).vt),lo=Math.floor(Math.min(...Y)*10-.5)/10,hi=Math.ceil(Math.max(...Yt)*10+.5)/10;
 plot($('#eskP1'),{x0:0,x1:400,y0:lo,y1:hi,xl:T('sıcaklık (K)','temperature (K)'),yl:T('eşik gerilimi (V)','threshold voltage (V)'),s:[{x:X,y:Yt,c:'s1',l:N0?T('tuzaklarla','with traps'):T('kriyojenik model','cryogenic model')},...(N0?[{x:X,y:Y,c:'s4',l:T('tuzaksız','no traps')}]:[]),{x:X,y:X.map(v=>o.vt+(v-300)*(vtm(N,310,tox,0,N0).vt-vtm(N,290,tox,0,N0).vt)/20),c:'s2d',l:T('oda sıcaklığı eğimi','room-temperature slope')}],v:[{v:t,c:'vm',l:Tk(t)}]});
 plot($('#eskP2'),{x0:0,x1:400,y0:0,y1:.7,xl:T('sıcaklık (K)','temperature (K)'),yl:T('gerilim (V)','potential (V)'),s:[{x:X,y:X.map(v=>pF(N,v)),c:'s2d',l:T('φ_F, tam iyonlaşma','φ_F, full ionisation')},{x:X,y:X.map(v=>pFs(N,v)),c:'s1',l:T('φ_F, donmayla','φ_F, with freeze-out')},{x:X,y:X.map(v=>Eg(v)/2),c:'s4',l:'E_G/2'}],v:[{v:t,c:'vm'}]});
 const p=z.fs,el=-(Eg(t)/2+p)+2*p+Math.sqrt(4*ES*QE*N*1e6*p)/z.cox;draw('#eskSch',190,`<rect class="blk" x="70" y="26" width="120" height="18"/><rect class="blk" x="70" y="48" width="120" height="8"/><path class="dash" d="M50 56V170M210 56V170"/>`+Z.w([40,56],[220,56])+[...Array(24)].map((_,i)=>`<path d="M${58+i%8*19} ${72+Math.floor(i/8)*20}h7"/>`).join('')+Z.ar(236,58,236,134)+Z.t(242,100,fx(z.xd*1e9,0)+' nm')+Z.t(96,40,T('n⁺ kapı','n⁺ gate'))+Z.t(196,55,fx(tox*1e9,1)+' nm','cap')+Z.t(76,156,T('p gövde ','p body ')+us(N),'cap'));
 $('#eskOut').innerHTML=kv2(T('Eşik gerilimi','Threshold voltage')+' @ '+Tk(t),'φ_ms+2φ_F+Q_d/C_ox = '+fx(el,3)+' V',fx(z.vt,3)+' V')+kv(T('300 K\'den fark','Change from 300 K'),(z.vt>=o.vt?'+':'−')+fx(Math.abs(z.vt-o.vt)*1e3,0)+' mV')+kv(T('Payı: φ_F · aralık · tükenim · tuzak','Shares: φ_F · gap · depletion · traps'),[z.f-o.f,(Eg(300)-Eg(t))/2,z.qd-o.qd,z.tz-o.tz].map(v=>fx(Math.abs(v)<5e-5?0:1e3*v,0)).join(' · ')+' mV')+kv(T('Donmanın φ_F\'den düşürdüğü','Freeze-out lowers φ_F by'),fx((z.f-z.fs)*1e3,1)+' mV')+kv(T('Eğim, 100–300 K','Slope, 100–300 K'),fx((Z0(300)-Z0(100))/.2,2)+' mV/K')+kv(T('Katkısız taşıyıcı nᵢ','Intrinsic density nᵢ'),us10(lni(t)/L10)+' cm⁻³'+(lni(t)/L10<-308?T(' · 64 bit sayıya sığmaz',' · underflows a 64-bit float'):''))}
on('esN esX esT esD',esk);

// ================================================================ 10. gövde etkisi
function gov(){const N=G('#goN',1e18,1e14,3e18),tox=G('#goX',2,.3,100)*1e-9,t=G('#goT',4.2,2,450),vb=G('#goV',-.9,-3,10),I=G('#goI',100,.01,1e5)*1e-6,K=G('#goK',2,.001,1e3)*1e-3,cox=EOX/tox,ga=Math.sqrt(2*QE*ES*N*1e6)/cox,F=t=>pF(N,t)+pFs(N,t),dv=(v,t)=>ga*(Math.sqrt(Math.max(F(t)+v,.02))-Math.sqrt(F(t))),gmax=t=>-clamp(Eg(t)-.17-.55*t/300,.2,.95),vv=Math.max(vb,-F(t)+.02),X=rng(-1,3,200),lim=gmax(t);
 const ym=Math.ceil(Math.max(dv(3,300),dv(3,t))*1.15*20)/20,yn=-Math.ceil(-Math.min(dv(-1,300),dv(-1,t))*1.1*20)/20;plot($('#govP1'),{x0:-1,x1:3,y0:yn,y1:ym,xl:'V_SB (V)',yl:T('eşikteki değişim (V)','threshold change (V)'),lgl:1,s:[{x:X,y:X.map(v=>v>=lim?dv(v,t):NaN),c:'s1',l:Tk(t)},{x:X,y:X.map(v=>v>=gmax(300)?dv(v,300):NaN),c:'s2d',l:'300 K'}],h:[{v:0,c:'ref'}],v:[{v:vv,c:'vm'}]});
 const v0=.3,ov=Math.sqrt(2*I/K),vi=rng(v0+ov+.05,v0+ov+2.55,120),vo=vi.map(u=>kok(y=>u-y-v0-dv(y,t)-ov,-.05,u)),gn=vo.map((y,i)=>i?(y-vo[i-1])/(vi[i]-vi[i-1]):NaN);gn[0]=gn[1];const h=(v)=>ga/2/Math.sqrt(F(t)+v);
 plot($('#govP2'),{x0:vi[0],x1:vi[119],y0:.5,y1:1.05,xl:T('kaynak izleyici girişi (V)','source follower input (V)'),yl:T('kazanç','gain'),s:[{x:vi,y:gn,c:'s1',l:T('gövde toprakta','body grounded')},{x:vi,y:vi.map(()=>1),c:'s2d',l:T('gövde kaynağa bağlı','body tied to source')}]});
 const M=Z.mos(150,80,false,false,'');draw('#govSch',190,Z.rail(150,186,20)+Z.w([168,20],M.top)+M.s+Z.w(M.bot,[168,128])+Z.isrc(168,128,36,'I')+Z.gnd(168,164)+Z.w([90,80],M.g)+Z.t(60,84,'V'+sb('in'))+Z.w([168,118],[226,118])+Z.dot(168,118)+Z.t(230,122,'V'+sb('out'))+`<path class="par" d="M152 80H214V96"/>`+Z.t(218,84,T('gövde','body'),'par'));
 $('#govOut').innerHTML=kv(T('Gövde katsayısı γ','Body coefficient γ'),fx(ga,3)+' V<sup>½</sup> · 2φ_F = '+fx(F(t),2)+' V')+kv(T('Eşikteki değişim, V_SB = ','Threshold change, V_SB = ')+fx(vb,2)+' V',(vb<lim?T('eklem iletir: ','junction conducts: '):'')+fx(1e3*dv(vv,t),0)+' mV',vb<lim?'bad':'')+kv(T('Güvenli ileri gövde gerilimi','Safe forward body bias'),'300 K: '+fx(-gmax(300),2)+' V → '+fx(1e3*dv(gmax(300),300),0)+' mV · '+Tk(t)+': '+fx(-lim,2)+' V → '+fx(1e3*dv(lim,t),0)+' mV')+kv2(T('İzleyici kazancı, girişte','Follower gain, low end'),'1/(1+η) = '+fx(1/(1+h(vo[1])),3),fx(gn[1],3))+kv2(T('İzleyici kazancı, uçta','Follower gain, high end'),'1/(1+η) = '+fx(1/(1+h(vo[119])),3),fx(gn[119],3))+kv(T('Kazancın oynaması','Gain variation'),fx(100*(gn[119]/gn[1]-1),1)+' %')}
on('goN goX goT goV goI goK',gov);

// ================================================================ 11. alan destekli iyonlaşma
function iyo(){const t=G('#iyT',25,2,600),F=G('#iyF',3300,0,1e7),Ed=G('#iyE',45,5,300)/1e3,N=G('#iyN',1e17,1e13,3e18),ps=G('#iyP',25,0,1500)/1e3,pf=F=>Math.min(Ed,Math.sqrt(QE*F*100/(PI*ES))),lt=(t,F)=>((Ed-pf(F))/(KQ*t)-.045/(KQ*25))/L10,X=logsp(100,1e5,200),yz=l=>l>4.5?(l-Math.log10(3.156e7)>4?us10(l-Math.log10(3.156e7)):say(10**(l-7.499),1))+T(' yıl',' years'):eng(10**l,'s');
 plot($('#iyoP1'),{x0:100,x1:1e5,xlog:1,y0:-14,y1:Math.min(60,Math.max(4,Math.ceil(lt(t,100)/5)*5)),xl:T('elektrik alanı (V/cm)','electric field (V/cm)'),yl:T('log₁₀ bekleme (s)','log₁₀ dwell time (s)'),s:[{x:X,y:cl(X.map(v=>lt(t,v)),-15,61),c:'s1',l:Tk(t)},{x:X,y:cl(X.map(v=>lt(77,v)),-15,61),c:'s2',l:'77 K'},{x:X,y:X.map(()=>Math.min(60,lt(t,0))),c:'s2d',l:Tk(t)+T(', alansız',', no field')}],h:[{v:7.5,c:'vm'},{v:0,c:'ref'}],v:[{v:F,c:'vm'}]});
 const oran=(p,t)=>{const d=Ed-KQ*t*(Math.log(NVf(t)/N)-lnfr(N,t,Ed));return 1/(1+4*Math.exp(clamp((d-p)/(KQ*t),-600,600)))},Y=rng(0,.16,240);plot($('#iyoP2'),{x0:0,x1:160,y0:0,y1:105,xl:T('bant bükülmesi (mV)','band bending (mV)'),yl:T('iyonlaşan alıcı (%)','ionised acceptors (%)'),s:[[300,'s2'],[77,'s4'],[t,'s1']].map(([v,c])=>({x:Y.map(x=>1e3*x),y:Y.map(x=>100*oran(x,v)),c,l:Tk(v)})),h:[{v:20,c:'vm'}],v:[{v:1e3*ps,c:'vm'}]});
 const p99=kok(p=>oran(p,t)-.99,0,1),gA=T_=>{const g=Math.tanh(.063/(2*KQ*300))/Math.tanh(.063/(2*KQ*T_));return g*7.03e5*Math.exp(-g*1.231e6/3e5)},s=pf(F)/Ed;let d='';for(let x=20;x<=280;x+=2){const u=Math.abs(x-150)/10+.45,v=60+44/u*2-0*x-(x-150)*.36*s;d+=(d?'L':'M')+x+' '+Math.min(168,v).toFixed(1)}draw('#iyoSch',190,`<path class="blk" d="${d}"/>`+`<path class="par" d="M138 122h24"/>`+Z.dot(150,122)+Z.ar(158,114,206,Math.max(34,66-22*s))+Z.t(20,24,T('engel ','barrier ')+fx(1e3*Ed,0)+' → '+fx(1e3*(Ed-pf(F)),1)+' meV')+Z.t(168,140,T('katkı atomu','dopant'),'cap'));
 $('#iyoOut').innerHTML=kv(T('Engeldeki iniş (Poole–Frenkel)','Barrier lowering (Poole–Frenkel)'),fx(1e3*pf(F),1)+' meV')+kv2(T('Tuzakta bekleme süresi','Dwell time in the trap'),T('alansız ','no field ')+yz(lt(t,0)),yz(lt(t,F)))+kv(T('Engelin tümüyle kalktığı alan','Field that removes the barrier'),us(Ed*Ed*PI*ES/QE/100)+' V/cm')+kv2(T('İyonlaşan oran','Ionised fraction'),T('bükülme yok ','no bending ')+(()=>{const o=oran(0,t),l=-(Ed-KQ*t*(Math.log(NVf(t)/N)-lnfr(N,t,Ed)))/(KQ*t)/L10-Math.log10(4);return o<1e-4?us10(l):pct(o,1)})(),oran(ps,t)<1e-4?'< 0,01 %'.replace(',',T(',','.')):pct(oran(ps,t),1))+kv(T('%99 iyonlaşma için bükülme','Bending for 99 % ionisation'),fx(1e3*p99,0)+' mV')+kv(T('Çarpma iyonlaşması, 3×10⁵ V/cm, 300 K\'ye oran','Impact ionisation, 3×10⁵ V/cm, vs 300 K'),fx(gA(t)/gA(300),2)+' ×')}
on('iyT iyF iyE iyN iyP',iyo);

// ================================================================ 12. Poisson ve yükler
function yuk(ps,N,t){const U=KQ*t,l=lnfr(N,t),f0=Math.exp(l),a=Math.log(4)+(.045-U*(Math.log(NVf(t)/N)-l))/U,pt=pF(N,t)+pFs(N,t),F=U*(lna(ps/U,a)-lna(0,a)),Pp=f0*U*(1-Math.exp(-ps/U)),M=U*Math.exp(clamp((ps-pt)/U,-600,60)),c=2*QE*ES*N*1e6,Qt=Math.sqrt(Math.max(c*(F-Pp+M),1e-40)),Qf=Math.sqrt(Math.max(c*(F-Pp),1e-40));return[Qf,c*M/(Qt+Qf)]}
function poi(N,t,ps,n=3000){const U=KQ*t,f0=Math.exp(lnfr(N,t)),d=.045-U*(Math.log(NVf(t)/N)-lnfr(N,t)),p=[],E=[],fi=[],fp=[];let s=0,ro=0,pv=0;for(let i=0;i<n;i++){const v=1e-6*(ps/1e-6)**(i/(n-1)),a=1/(1+4*Math.exp(clamp((d-v)/U,-600,600))),h=f0*Math.exp(-v/U),r=QE*N*1e6*(a-h);if(i)s+=(r+ro)/2*(v-pv);ro=r;pv=v;const e=Math.sqrt(Math.max(2/ES*s,1e-30));if(e>100){p.push(v);E.push(e);fi.push(a);fp.push(h)}}const y=Array(p.length).fill(0);for(let i=p.length-2;i>=0;i--)y[i]=y[i+1]+(p[i+1]-p[i])*(1/E[i]+1/E[i+1])/2;return{p,E,fi,fp,y:y.map(v=>v*1e9)}}
function psn(){const N=G('#psN',1e17,1e14,3e18),ps=G('#psP',.5,.05,1.4),t=G('#psT',4.2,3,450),A=poi(N,t,ps),B=poi(N,300,ps),xd=Math.sqrt(2*ES*ps/(QE*N*1e6))*1e9,s=(o,k)=>{const q=[];for(let i=0;i<o.y.length;i+=4)if(o.y[i]<2.2*xd)q.push(i);return{x:q.map(i=>o.y[i]),y:q.map(i=>100*o[k][i])}},X=2*xd;
 plot($('#psnP1'),{x0:0,x1:X,y0:0,y1:108,xl:T('yüzeyden derinlik (nm)','depth from the surface (nm)'),yl:T('katkıya oranı (%)','share of doping (%)'),s:[{...s(A,'fi'),c:'s1',l:T('iyon, ','ions, ')+Tk(t)},{...s(B,'fi'),c:'s2',l:T('iyon, 300 K','ions, 300 K')},{...s(B,'fp'),c:'s2d',l:T('delik, 300 K','holes, 300 K')},{...s(A,'fp'),c:'s1d',l:T('delik, ','holes, ')+Tk(t)}],v:[{v:xd,c:'vm',l:'√(2εψ/qN)'}]});
 const w=rng(.05,1.35,300),L=t=>w.map(v=>l10(yuk(v,N,t)[1]*1e2));plot($('#psnP2'),{x0:0,x1:1.35,y0:-13,y1:-3,xl:T('yüzey bükülmesi ψ_S (V)','surface bending ψ_S (V)'),yl:T('log₁₀ yük (C/cm²)','log₁₀ charge (C/cm²)'),lgl:1,s:[{x:w,y:cl(L(t),-13,-3),c:'s1',l:T('hareketli, ','mobile, ')+Tk(t)},{x:w,y:cl(L(300),-13,-3),c:'s2',l:T('hareketli, 300 K','mobile, 300 K')},{x:w,y:cl(w.map(v=>l10(yuk(v,N,t)[0]*1e2)),-13,-3),c:'s4',l:T('sabit yük','fixed charge')}],v:[{v:ps,c:'vm'}]});
 const yari=o=>{for(let i=o.fi.length-1;i>0;i--)if(o.fi[i]-o.fp[i]<.5)return o.y[i];return o.y[0]},pen=t=>{const f=l=>kok(v=>l10(yuk(v,N,t)[1]*1e2)-l,.3,1.6);return[f(-9),f(-6)]},a=pen(t),b=pen(300),bas=o=>{let i=o.fi.length-1;while(i>0&&o.fi[i]-o.fp[i]>.9)i--;let j=i;while(j>0&&o.fi[j]-o.fp[j]>.1)j--;return o.y[j]-o.y[i]},wd=Math.min(1,yari(A)/X)*230;
 draw('#psnSch',190,`<rect class="blk" x="16" y="30" width="16" height="130"/><path d="M36 30V160"/>`+[...Array(40)].map((_,i)=>{const x=52+(i%10)*23,y=48+Math.floor(i/10)*32;return x-42<wd?`<path class="par" d="M${x-5} ${y}h10"/>`:t<40?`<circle cx="${x}" cy="${y}" r="5"/>`:`<path d="M${x-5} ${y}h10M${x} ${y-5}v10"/>`}).join('')+Z.t(40,20,'x'+sb('d')+' ≈ '+fx(yari(A),0)+' nm')+Z.t(120,182,t<40?T('gövde: donmuş, nötr','body: frozen, neutral'):T('gövde: delik dolu','body: full of holes'),'cap'));
 $('#psnOut').innerHTML=kv2(T('Tükenim derinliği','Depletion depth'),'√(2εψ/qN) = '+fx(xd,1)+' nm',fx(yari(A),1)+' nm')+kv(T('Kenarın kalınlığı, ','Edge thickness, ')+Tk(t)+' · 300 K',fx(bas(A),1)+' · '+fx(bas(B),1)+' nm')+kv(T('Yüzey alanı','Surface field'),us(A.E[A.E.length-1]/100)+' V/cm')+kv(T('Sabit yük','Fixed charge'),us(yuk(ps,N,t)[0]*1e-4)+' C/cm²')+kv(T('Kanalı 1000 kat açan bükülme','Bending that opens the channel 1000×'),Tk(t)+': '+fx(1e3*(a[1]-a[0]),1)+' mV · 300 K: '+fx(1e3*(b[1]-b[0]),0)+' mV','good')+kv(T('En büyük tükenim (eşikte)','Maximum depletion (threshold)'),fx(vtm(N,t,1e-9).xd*1e9,0)+' nm')}
on('psN psP psT',psn);

// ================================================================ 13. akım eğrileri
const muT=(T,r=.35)=>1/((1-r)*(T/300)**1.5+r),dVT=T=>(300-(T**4+55**4)**.25)/245;// hareketlilik oranı; eşik kayması 0…1
function mosI(vg,vd,t,o){const n=1.17,U=taban(t,.0032),K=o.K*muT(t,o.r),vt=o.vt+o.dv*dVT(t),F=x=>l1e(x)**2,vp=(vg-vt)/n,a=vp/(2*U),b=(vp-vd)/(2*U);return{I:2*n*K*U*U*(F(clamp(a,-4e3,4e3))-F(clamp(b,-4e3,4e3)))*(1+o.la*vd),vt,K,lI:a<-30?Math.log10(2*n*K*U*U)+2*a/L10:NaN}}
function mos(){const vg=G('#moG',.8,-1,5),vd=G('#moD',1,.001,5),K=G('#moK',1,1e-4,1e3)*1e-3,vt=G('#moV',.35,-1,2),dv=G('#moS',.1,-.5,.6),la=G('#moL',.1,0,2),t=G('#moT',4.2,2,450),o={K,vt,dv,la},X=rng(0,Math.max(1.2,vd*1.2),120),I=(g,d,t)=>mosI(g,d,t,o).I,A=X.map(v=>I(vg,v,t)*1e6),B=X.map(v=>I(vg,v,300)*1e6),A2=X.map(v=>I(vg-.15,v,t)*1e6),ym=Math.max(...A,...B,1e-6)*1.1;
 plot($('#mosP1'),{x0:0,x1:X[119],y0:0,y1:ym,xl:'V_DS (V)',yl:'I_D (µA)',s:[{x:X,y:A,c:'s1',l:Tk(t)},{x:X,y:A2,c:'s4',l:Tk(t)+', V_GS − 0.15 V'.replace('.',T(',','.'))},{x:X,y:B,c:'s2',l:'300 K'}],v:[{v:vd,c:'vm'}]});
 const lg=(g,t)=>{const m=mosI(g,vd,t,o);return isFinite(m.lI)?m.lI:l10(m.I)},W=rng(-.1,1.2,260);plot($('#mosP2'),{x0:-.1,x1:1.2,y0:-16,y1:-2,xl:'V_GS (V)',yl:'log₁₀ I_D (A)',s:[{x:W,y:cl(W.map(v=>lg(v,t)),-16.5,0),c:'s1',l:Tk(t)},{x:W,y:cl(W.map(v=>lg(v,300)),-16.5,0),c:'s2',l:'300 K'}],h:[{v:Math.log10(QE),c:'vm'}],v:[{v:vg,c:'vm'}]});
 const m=mosI(vg,vd,t,o),ov=vg-m.vt,nn=1.17,kare=ov>0?(vd<ov?m.K*(ov*vd-vd*vd/2):m.K*ov*ov/2*(1+la*vd)):0,h=1e-4,gm=(I(vg+h,vd,t)-I(vg-h,vd,t))/2/h,go=(I(vg,vd+h,t)-I(vg,vd-h,t))/2/h,of=lg(0,t),of3=lg(0,300);let z=NaN;for(let v=vt+.02;v<vt+1.5;v+=.002){if(I(v,vd,t)>I(v,vd,300)){z=v;break}}
 const Mm=Z.mos(120,96,false,false,'');draw('#mosSch',190,Mm.s+Z.w([50,96],Mm.g)+Z.t(8,90,'V'+sb('GS')+' = '+fx(vg,2))+Z.w(Mm.top,[138,30],[210,30])+Z.t(150,22,'V'+sb('DS')+' = '+fx(vd,2)+' V')+Z.w(Mm.bot,[138,150])+Z.gnd(138,150)+Z.ar(152,50,152,84)+Z.t(160,72,eng(m.I,'A'))+Z.t(160,100,ov<=0?T('eşik altı','subthreshold'):vd<ov?T('direnç bölgesi','triode'):T('doyma','saturation'),'cap'));
 $('#mosOut').innerHTML=kv2(T('Savak akımı','Drain current'),T('kare yasası ','square law ')+eng(kare,'A'),m.I>0?eng(m.I,'A'):us10(m.lI)+' A')+kv(T('Aynı kapı geriliminde 300 K','300 K at the same gate voltage'),eng(I(vg,vd,300),'A')+' · × '+fx(m.I/I(vg,vd,300),2),m.I>I(vg,vd,300)?'good':'bad')+kv(T('Soğuğun kazandırdığı gerilim','Voltage above which cold wins'),isFinite(z)?'V_GS > '+fx(z,2)+' V':T('kesişme yok','no crossing'))+kv(T('Kapalı akım, V_GS = 0','Off current, V_GS = 0'),Tk(t)+': '+us10(of)+' A · 300 K: '+us10(of3)+' A',of<of3?'good':'')+kv(T('Saniyedeki elektron','Electrons per second'),us10(of-Math.log10(QE)))+kv2(T('İç kazanç g_m·r_o','Intrinsic gain g_m·r_o'),'2/(λV_ov) = '+(ov>0&&la>0?fx(2/la/ov,0):'—'),go>0?fx(gm/go,0):'∞')+kv(T('Küçük V_DS direnci','Small-V_DS resistance'),(()=>{const r=1e-3/I(vg,1e-3,t);return isFinite(r)&&r<1e14?eng(r,'Ω'):T('açık devre','open')})())}
on('moG moD moK moV moS moL moT',mos);

// ================================================================ 14. eşik altı eğim
function ssl(){const N=G('#slN',1e18,1e14,3e18),tx=G('#slX',2,.3,100),D=G('#slD',0,0,1e15),w=G('#slW',3.5,0,60)/1e3,t=G('#slT',4.2,.02,450),vb=G('#slB',0,-.4,10),cit=QE*D*1e4,cd=ndP(N,Math.max(t,3),vb),pr=(x,c)=>1+((c??cd)+cit)/(EOX/(x*1e-9)),n=pr(tx),S=(t,m)=>1e3*L10*m*(w>0?taban(t,w):KQ*t),X=logsp(1,300,150),s=S(t,n),id=1e3*L10*n*KQ*t,ym=Math.ceil(S(300,n)*1.1/20)*20;
 plot($('#sslP1'),{x0:0,x1:300,y0:0,y1:ym,xl:T('sıcaklık (K)','temperature (K)'),yl:T('eğim (mV/ondalık)','slope (mV/decade)'),lgl:1,s:[{x:X,y:X.map(v=>S(v,pr(tx,ndP(N,Math.max(v,3),vb)))),c:'s1',l:T('bant kuyruğuyla','with band tail')},{x:X,y:X.map(v=>1e3*L10*KQ*v*pr(tx,ndP(N,Math.max(v,3),vb))),c:'s2d',l:'ln10·nkT/q'},{x:X,y:X.map(v=>1e3*L10*KQ*v),c:'s4',l:T('n = 1 sınırı','n = 1 limit')}],v:[{v:t,c:'vm',l:Tk(t)}]});
 const Q=rng(.5,20,120),c3=ndP(N,300,vb);plot($('#sslP2'),{x0:0,x1:20,y0:0,y1:Math.ceil(S(300,pr(20,c3))/50)*50+20,xl:T('oksit kalınlığı (nm)','oxide thickness (nm)'),yl:T('eğim (mV/ondalık)','slope (mV/decade)'),lgl:1,s:[{x:Q,y:Q.map(v=>S(300,pr(v,c3))),c:'s2',l:'300 K'},{x:Q,y:Q.map(v=>S(77,pr(v,ndP(N,77,vb)))),c:'s4',l:'77 K'},{x:Q,y:Q.map(v=>S(t,pr(v))),c:'s1',l:Tk(t)}],v:[{v:tx,c:'vm'}]});
 const cx=EOX/(tx*1e-9);draw('#sslSch',190,Z.w([110,20],[110,34])+Z.t(118,24,T('kapı','gate'))+Z.cv(110,34,50,'C'+sb('ox')+' '+fx(cx*1e3,1))+Z.dot(110,84)+Z.t(56,88,'ψ'+sb('S'))+Z.cv(110,84,60,'C'+sb('d')+' '+fx(cd*1e3,2))+Z.w([110,84],[200,84])+Z.cv(200,84,60,'C'+sb('it')+' '+fx(cit*1e3,2),'par')+Z.gnd(110,144)+Z.gnd(200,144)+Z.t(176,24,'mF/m²','cap'));
 const dk=.3/s*1e3,Dg=(1e-3*s/(L10*KQ*t)-n)*cx/QE/1e4;$('#sslOut').innerHTML=kv(T('Bölücü n = 1 + (C_d + C_it)/C_ox','Divider n = 1 + (C_d + C_it)/C_ox'),fx(n,3))+kv2(T('Eşik altı eğim','Subthreshold slope')+' @ '+Tk(t),'ln10·nkT/q = '+fx(id,id<10?2:1),fx(s,1)+T(' mV/ondalık',' mV/decade'))+kv(T('0,3 V eşik akımı kaç basamak keser?','Decades cut by a 0.3 V threshold'),fx(dk,0),dk>5?'good':'bad')+kv(T('Zayıf evirtimde g_m/I_D','g_m/I_D in weak inversion'),fx(1e3*L10/s,0)+' V⁻¹')+kv(T('Farkı yalnız tuzak yaratsaydı D_it','D_it if traps alone made the gap'),Dg>1e9?us(Dg)+' cm⁻²eV⁻¹':T('gerek yok','not needed'),Dg>1e13?'bad':'')+kv(T('Kuyruğun baskın olduğu sıcaklık','Tail dominates below'),'≈ '+fx(w/KQ,0)+' K')}
on('slN slX slD slW slT slB',ssl);

// ================================================================ 15. kanal hareketliliği
function mob(Ns,t,Nd=1.5e12,n0=5e3){const E=QE*(Nd+Ns/2)*1e4/ES/1e8,ph=450*E**-.3*(t/300)**-1.75,sr=1100*E**-2.6,co=n0*(Ns/1e12)*(.35+.65*t/300);return{m:1/(1/ph+1/sr+1/co),ph,sr,co,E}}
function hrk(){const Ns=G('#hkN',3e12,1e10,5e13),t=G('#hkT',4.2,1,450),Nd=G('#hkD',1.5e12,1e10,2e13),n0=G('#hkC',5e3,50,1e6),r3=G('#hkR',.45,.02,.98),us_=G('#hkU',1.3,0,3),z=mob(Ns,t,Nd,n0),z3=mob(Ns,300,Nd,n0),X=logsp(1e11,2e13,200),A=X.map(v=>mob(v,t,Nd,n0).m),B=X.map(v=>mob(v,300,Nd,n0).m),y=v=>v.map(l10);
 plot($('#hrkP1'),{x0:1e11,x1:2e13,xlog:1,xf:us,y0:1.5,y1:4.5,xl:T('kanaldaki elektron (cm⁻²)','channel electrons (cm⁻²)'),yl:T('log₁₀ hareketlilik (cm²/Vs)','log₁₀ mobility (cm²/Vs)'),lgl:1,s:[{x:X,y:y(A),c:'s1',l:Tk(t)},{x:X,y:y(B),c:'s2',l:'300 K'},{x:X,y:cl(X.map(v=>l10(mob(v,t,Nd,n0).co)),0,4.5),c:'s1d',l:T('yalnız Coulomb','Coulomb only')},{x:X,y:cl(X.map(v=>l10(mob(v,t,Nd,n0).sr)),0,4.5),c:'s4',l:T('yalnız pürüz','roughness only')}],v:[{v:Ns,c:'vm'}]});
 const rr=t=>1/(1+(1/r3-1)*(t/300)**-(us_+1)),W=logsp(4,300,120);plot($('#hrkP2'),{x0:4,x1:300,xlog:1,y0:0,y1:1.05,xl:T('sıcaklık (K)','temperature (K)'),yl:T('oran','ratio'),lgl:1,xf:v=>v,s:[{x:W,y:W.map(v=>(1-rr(v))/(1+rr(v))),c:'s1',l:T('balistik verim B','ballistic efficiency B')},{x:W,y:W.map(rr),c:'s2',l:T('geri saçılma r','backscatter r')},{x:W,y:W.map(v=>Math.sqrt(v/300)),c:'s2d',l:T('ısıl hız / 300 K','thermal speed / 300 K')}],v:[{v:t,c:'vm'}]});
 const pay=z=>[z.co,z.ph,z.sr].map(v=>100*z.m/v),p=pay(z),B1=t=>(1-rr(t))/(1+rr(t));let tepe=0;A.forEach((v,i)=>{if(v>A[tepe])tepe=i});
 const h=v=>v*1.1;draw('#hrkSch',190,Z.w([40,160],[280,160])+p.map((v,i)=>`<rect class="blk" x="${62+i*72}" y="${(160-h(v)).toFixed(1)}" width="40" height="${h(v).toFixed(1)}"/>`+Z.t(58+i*72,176,['Coulomb',T('fonon','phonon'),T('pürüz','rough')][i],'cap')+Z.t(66+i*72,(152-h(v)).toFixed(0),fx(v,0)+' %')).join('')+Z.t(40,18,T('direncin payı @ ','share of resistance @ ')+Tk(t),'cap'));
 $('#hrkOut').innerHTML=kv(T('Hareketlilik','Mobility'),fx(z.m,0)+' cm²/Vs · 300 K: '+fx(z3.m,0))+kv(T('Soğutmanın kazancı','Gain from cooling'),'× '+fx(z.m/z3.m,2),z.m>z3.m?'good':'bad')+kv(T('300 K\'de paylar: Coulomb · fonon · pürüz','Shares at 300 K: Coulomb · phonon · roughness'),pay(z3).map(v=>fx(v,0)).join(' · ')+' %')+kv(T('Hareketliliğin tepe yaptığı yoğunluk','Density at peak mobility'),us(X[tepe])+' cm⁻²')+kv(T('Dik alan','Vertical field'),fx(z.E,2)+' MV/cm')+kv(T('Kısa kanalda akım kazancı B·v','Short-channel current gain B·v'),'× '+fx(B1(t)/B1(300)*Math.sqrt(Math.max(t,40)/300),2)+' · B: '+fx(B1(300),2)+' → '+fx(B1(t),2))}
on('hkN hkT hkD hkC hkR hkU',hrk);

// ================================================================ 16. gm/ID ve hız
function gmi(){const I=G('#gmI',10,1e-4,1e4)*1e-6,ftm=G('#gmF',60,.01,2e3)*1e9,C=G('#gmC',.69,.01,100)*1e-15,te=G('#gmT',45,1,400),mu=G('#gmM',2,.1,20),nn=1.15,g=(I,t,m,gs)=>{const u=KQ*t,isp=2*nn*5.3e-4*m*55*u*u,v=I/(nn*u)*2/(1+Math.sqrt(1+4*I/isp));return 1/(1/v+1/gs)},m=[[300,1,1.95e-3],[te,mu,1.95e-3*(1+.4*clamp((300-te)/255,0,1)**1)]],m1=[m[0],[m[1][0],m[1][1],Math.min(2.35e-3,m[1][2])]],X=logsp(1e-7,1e-3,200),f=(I,q)=>g(I,...q)/(TAU*C);
 plot($('#gmiP1'),{x0:1e-7,x1:1e-3,xlog:1,y0:0,y1:Math.ceil(1/(nn*KQ*Math.min(te,300))/20)*20,xl:T('akım (A/µm)','current (A/µm)'),yl:'g_m/I_D (V⁻¹)',s:[{x:X,y:X.map(v=>g(v,...m1[1])/v),c:'s1',l:T('soğuk, etkin ','cold, effective ')+Tk(te)},{x:X,y:X.map(v=>g(v,...m1[0])/v),c:'s2',l:'300 K'}],v:[{v:I,c:'vm',l:eng(I,'A/µm')}]});
 plot($('#gmiP2'),{x0:1e-7,x1:1e-3,xlog:1,y0:-.5,y1:3,xl:T('akım (A/µm)','current (A/µm)'),yl:'log₁₀ f_T (GHz)',lgl:1,s:[{x:X,y:X.map(v=>l10(f(v,m1[1])/1e9)),c:'s1',l:T('soğuk','cold')},{x:X,y:X.map(v=>l10(f(v,m1[0])/1e9)),c:'s2',l:'300 K'}],h:[{v:l10(ftm/1e9),c:'vz'}],v:[{v:I,c:'vm'}]});
 const ak=q=>f(1,q)<ftm?NaN:10**kok(x=>f(10**x,q)-ftm,-14,0),a=ak(m1[0]),b=ak(m1[1]),tt=v=>isFinite(v)?eng(v,'A/µm'):T('ulaşılamaz','out of reach');const M=Z.mos(120,96,false,false,'');draw('#gmiSch',190,Z.isrc(138,14,44,'I'+sb('D'))+Z.w([138,58],M.top)+M.s+Z.w(M.bot,[138,150])+Z.gnd(138,150)+Z.w([50,96],M.g)+Z.w([70,96],[70,110])+Z.cv(70,104,44,'')+Z.gnd(70,148)+Z.t(24,132,'C'+sb('gg'))+Z.t(166,92,'g'+sb('m')+' = '+eng(g(I,...m1[1]),'S'))+Z.t(166,116,'f'+sb('T')+' = '+eng(f(I,m1[1]),'Hz')));
 $('#gmiOut').innerHTML=kv2(T('Soğukta g_m/I_D','g_m/I_D in the cold'),T('sınır q/nkT = ','limit q/nkT = ')+fx(1/(nn*KQ*te),0),fx(g(I,...m1[1])/I,1)+' V⁻¹')+kv2(T('300 K\'de g_m/I_D','g_m/I_D at 300 K'),T('sınır q/nkT = ','limit q/nkT = ')+fx(1/(nn*KQ*300),0),fx(g(I,...m1[0])/I,1)+' V⁻¹')+kv('f_T: '+T('soğuk','cold')+' · 300 K',eng(f(I,m1[1]),'Hz')+' · '+eng(f(I,m1[0]),'Hz'))+kv(eng(ftm,'Hz')+T(' için gereken akım',' needs'),T('soğuk ','cold ')+tt(b)+' · 300 K '+tt(a))+kv(T('Akım tasarrufu','Current saving'),isFinite(a/b)?fx(a/b,1)+' ×':'—',a>b?'good':'')}
on('gmI gmF gmC gmT gmM',gmi);

// ================================================================ 17. kıvrım
function kink(v,vg,Rb){const ov0=(vg-.8);const f=vb=>{const ov=Math.max(ov0+.35*vb,1e-9),ds=Math.min(v,ov),I=1.2e-4*(ov*ds-ds*ds/2)*(1+.01*Math.max(v-ov,0)),x=v-ov,Ib=x>.05?1.6*I*Math.exp(-16/x):0;return[Ib-vb/Rb-1e-9*Math.exp((vb-1)/.012),I,Ib]};let a=0,b=1.15;for(let i=0;i<50;i++){const m=(a+b)/2;if(f(m)[0]>0)a=m;else b=m}const m=(a+b)/2,r=f(m);return{I:r[1],vb:m,Ib:r[2]}}
function knk(){const vg=G('#knG',2,.85,8),R=10**G('#knR',8,0,12),vd=G('#knD',6,.05,12),R0=1e3,X=rng(0,Math.max(8,vd*1.1),160),A=X.map(v=>kink(v,vg,R)),B=X.map(v=>kink(v,vg,R0)),z=kink(vd,vg,R),z0=kink(vd,vg,R0),x1=X[159],ym=Math.max(...A.map(q=>q.I))*1.12e6;
 plot($('#knkP1'),{x0:0,x1,y0:0,y1:ym,xl:'V_DS (V)',yl:'I_D (µA)',lgl:1,s:[{x:X,y:A.map(q=>1e6*q.I),c:'s1',l:'R_B = '+eng(R,'Ω')},{x:X,y:B.map(q=>1e6*q.I),c:'s2d',l:T('R_B = 1 kΩ (sıcak)','R_B = 1 kΩ (warm)')}],v:[{v:vd,c:'vm'}]});
 plot($('#knkP2'),{x0:0,x1,y0:0,y1:1.2,xl:'V_DS (V)',yl:T('gövde gerilimi (V)','body voltage (V)'),lgl:1,s:[{x:X,y:A.map(q=>q.vb),c:'s1',l:'R_B = '+eng(R,'Ω')},{x:X,y:B.map(q=>q.vb),c:'s2d',l:'R_B = 1 kΩ'}],v:[{v:vd,c:'vm'}]});
 let k=NaN;for(let i=1;i<160;i++)if(A[i].vb>.5){k=X[i];break}draw('#knkSch',190,`<rect class="blk" x="40" y="60" width="56" height="26"/><rect class="blk" x="196" y="60" width="56" height="26"/>`+Z.w([30,60],[262,60])+`<rect class="blk" x="98" y="34" width="96" height="16"/>`+Z.t(62,54,'S')+Z.t(218,54,'D')+Z.ar(182,74,206,74)+`<path class="par" d="M184 80L150 108" marker-end="url(#anAh)"/>`+Z.t(100,100,T('delik','holes'),'par')+Z.rv(146,112,50,'R'+sb('B')+' = '+eng(R,'Ω'))+Z.gnd(146,162)+Z.t(20,130,'V'+sb('B')+' = '+fx(z.vb,2)+' V'));
 $('#knkOut').innerHTML=kv(T('Savak akımı','Drain current'),eng(z.I,'A')+T(' · gövde topraklıyken ',' · body well grounded ')+eng(z0.I,'A'))+kv(T('Kıvrımın eklediği','Added by the kink'),'+'+fx(100*(z.I/z0.I-1),1)+' %',z.I/z0.I>1.05?'bad':'good')+kv(T('Gövde gerilimi','Body voltage'),fx(z.vb,2)+' V')+kv(T('Eşikteki düşüş','Threshold drop'),fx(350*z.vb,0)+' mV')+kv(T('Çarpma akımı','Impact current'),eng(z.Ib,'A')+T(' · gövdeyi 1 V\'a çıkaran: ',' · needed for 1 V: ')+eng(1/R,'A'))+kv(T('Kıvrımın başladığı V_DS','Kink starts at V_DS'),isFinite(k)?fx(k,1)+' V':T('görünmez','not visible'))}
on('knG knR knD',knk);

// ================================================================ 18. C–V
function cvv(){const N=G('#cvN',1e17,1e14,2e18),tx=G('#cvX',5,.5,200)*1e-9,t=G('#cvT',300,8,450),Qf=G('#cvQ',0,-2e13,2e13),Dt=G('#cvD',0,0,2e13),cox=EOX/tx,egri=(t,hf)=>{const b=1/(KQ*t),f=pF(N,t),A=Math.sqrt(2*QE*N*1e6*ES/b),V=[],C=[],s1=2*f+12*KQ*t+.02,us_=2*b*f+Math.log(Math.max(4*b*f,1.1)),ex=x=>Math.exp(clamp(x,-700,600));for(let i=0;i<1400;i++){const lo=-12*KQ*t-.02;let p=i<500?lo+(-lo+.0)*i/500:i<900?1.5*f*(i-500)/400:1.5*f+(s1-1.5*f)*(i-900)/499;if(Math.abs(p)<1e-5)p=1e-5;const u=b*p,mn=ex(u-2*b*f),F2=Math.max(ex(-u)+u-1+mn,1e-14),Q=-Math.sign(p)*A*Math.sqrt(F2);let cs;if(hf){const w=Math.min(u,us_),g=Math.max(ex(-w)+w-1,1e-14);cs=A*b*Math.abs(1-ex(-w))/(2*Math.sqrt(g))}else cs=A*b*Math.abs(1-ex(-u)+mn)/(2*Math.sqrt(F2));
  const v=p-Q/cox-QE*Qf*1e4/cox+QE*Dt*1e4*(p-f)/cox;if(v<-3.5||v>4.5)continue;V.push(v);C.push(1/(1+cox/(cs+(hf?0:QE*Dt*1e4))))}return{V,C,f}};
 const a=egri(t,0),h=egri(t,1),r=egri(300,0),lm=Math.min(...h.C),x0=-2,x1=3;plot($('#cvvP1'),{x0,x1,y0:0,y1:1.08,xl:'V_G − V_FB₀ (V)',yl:'C / C_ox',s:[{x:a.V,y:a.C,c:'s1',l:T('yavaş işaret, ','slow signal, ')+Tk(t)},{x:h.V,y:h.C,c:'s2',l:T('hızlı işaret','fast signal')},{x:r.V,y:r.C,c:'s2d',l:T('yavaş, 300 K','slow, 300 K')}].map(q=>({...q,y:q.y.map((v,i)=>q.x[i]<x0||q.x[i]>x1?NaN:v)}))});
 // kapı–kanal sığası: iki boyutlu elektron gazı, Fermi–Dirac
 const cg=T_=>{const U=Math.hypot(KQ*T_,.003),A=.38*ME/(PI*HB*HB)*QE,V=[],C=[],cb=1.2e-3;for(let i=0;i<400;i++){const e=-14*U-.02+(.16+14*U+.02)*i/399,n=A*U*l1e(e/U),ci=QE*A/(1+Math.exp(clamp(-e/U,-500,500))),p=e+.45;V.push(p+QE*n/cox+cb*p/cox);C.push(cox*ci/(cox+cb+ci)*1e3)}return{V,C}},g1=cg(t),g3=cg(300);plot($('#cvvP2'),{x0:.2,x1:1.1,y0:0,y1:cox*1.05e3,xl:'V_GS (V)',yl:T('kapı–kanal sığası (mF/m²)','gate–channel cap. (mF/m²)'),lgl:1,s:[[g1,'s1',Tk(t)],[g3,'s2','300 K']].map(([q,c,l])=>({x:q.V,y:q.C.map((v,i)=>q.V[i]<.2||q.V[i]>1.1?NaN:v),c,l})),h:[{v:cox*1e3,c:'vm'}]});
 const vt=t=>{const f=pF(N,t);return 2*f+Math.sqrt(4*ES*QE*N*1e6*f)/cox+QE*(Dt*f-Qf)*1e4/cox},LD=Math.sqrt(ES*KQ*t/(QE*N*1e6)),cfb=1/(1+cox*LD/ES),faz=lni(t)/L10+Math.log10(QE*1e-5/2e-6/(TAU*.4*7e-7)),nu=1e-15*2.3e7*Math.sqrt(t/300)*NCf(t),dr=f=>KQ*t*Math.log(nu/(TAU*f)),fbO=(()=>{for(let i=1;i<a.V.length;i++){const u=-QE*Qf*1e4/cox-QE*Dt*1e4*a.f/cox;if(a.V[i]>=u)return a.C[i]}return NaN})();
 draw('#cvvSch',190,Z.w([120,14],[120,28])+Z.cv(120,28,48,'C'+sb('ox')+' = '+fx(cox*1e3,1)+' mF/m²')+Z.dot(120,76)+ZR.var(120,76,56,'C'+sb('s')+'(V, T)')+Z.rv(120,126,44,'R'+sb(T('gövde','body')),t<30?'par':'')+Z.gnd(120,168)+Z.t(14,100,t<30?T('gövde donuk','frozen body'):'','cap'));
 $('#cvvOut').innerHTML=kv2(T('Düz bantta C/C_ox','C/C_ox at flat band'),T('Debye ','Debye ')+fx(cfb,2),Dt?fx(fbO,2):fx(isFinite(fbO)?fbO:cfb,2))+kv(T('Hızlı işarette en küçük C/C_ox','Smallest C/C_ox, fast signal'),fx(lm,3)+T(' · oran ',' · ratio ')+fx(1/lm,1))+kv(T('Eşik (düz banttan)','Threshold (from flat band)'),fx(vt(t),2)+' V · 300 K: '+fx(vt(300),2)+' V')+kv(T('Sabit yükün kaydırması','Shift from fixed charge'),fx(-QE*Qf*1e4/cox||0,2)+' V')+kv(T('Azınlık taşıyıcının yetiştiği sıklık','Rate minority carriers can follow'),us10(faz)+' Hz'+(faz<-3?T(' · evirtimi kaynak beslemeli',' · source must supply inversion'):''),faz<-3?'bad':'')+kv(T('1 kHz – 1 MHz\'in gördüğü tuzaklar','Traps seen by 1 kHz – 1 MHz'),eng(dr(1e3),'eV')+' … '+eng(dr(1e6),'eV')+T(' derinde',' deep'))}
on('cvN cvX cvT cvQ cvD',cvv);

// ================================================================ 19. gürültü
function gur(){const gm=G('#guG',50,.001,1e5)*1e-3,W=G('#guW',100,.01,1e6)*1e-6,L=G('#guL',40,3,1e5)*1e-9,Kf=G('#guK',3,0,1e4)*1e-25,t=G('#guT',4.2,.01,450),dt=G('#guS',0,0,300),f0=G('#guF',6e9,1,1e12),cox=17.3e-3,te=t+dt,fl=Kf/(W*L*cox),th=T=>4*KB*T/gm,X=logsp(1e2,1e11,120),s=(T,f)=>Math.sqrt(th(T)+fl/f)*1e9,fc=T=>fl/th(T),Y=[...X.map(f=>l10(s(te,f))),...X.map(f=>l10(s(300,f)))];
 plot($('#gurP1'),{x0:1e2,x1:1e11,xlog:1,y0:Math.floor(Math.min(...Y)-.1),y1:Math.ceil(Math.max(...Y)+.1),xl:T('frekans (Hz)','frequency (Hz)'),yl:'log₁₀ nV/√Hz',s:[{x:X,y:X.map(f=>l10(s(te,f))),c:'s1',l:T('kanal ','channel ')+Tk(te)},{x:X,y:X.map(f=>l10(s(300,f))),c:'s2',l:'300 K'},{x:X,y:X.map(()=>l10(Math.sqrt(th(te))*1e9)),c:'s1d',l:T('yalnız ısıl','thermal only')}],v:[{v:f0,c:'vm'}]});
 const Q=logsp(1,300,120),yk=Q.map(v=>l10(Math.max(fc(v+dt),1)));plot($('#gurP2'),{x0:1,x1:300,xlog:1,xf:v=>v,y0:Math.floor(Math.min(...yk)),y1:Math.ceil(Math.max(...yk)+.01),xl:T('sıcaklık (K)','temperature (K)'),yl:T('log₁₀ köşe frekansı (Hz)','log₁₀ corner frequency (Hz)'),s:[{x:Q,y:yk,c:'s1'}],h:[{v:l10(f0),c:'vz'}],v:[{v:t,c:'vm'}]});
 const M=Z.mos(170,96,false,false,'');draw('#gurSch',190,M.s+Z.w([30,96],[48,96])+`<circle cx="66" cy="96" r="16"/><path class="blk" d="M56 98q5 -10 10 0t10 0"/>`+Z.w([82,96],M.g)+Z.t(26,66,'4kTγ/g'+sb('m')+' + K/WLC'+sb('ox')+'f')+Z.w(M.top,[188,40])+Z.w(M.bot,[188,150])+Z.gnd(188,150)+Z.t(26,136,fx(s(te,f0),3)+' nV/√Hz')+Z.t(26,154,'@ '+eng(f0,'Hz'),'cap'));
 const kz=f=>fx(20*Math.log10(s(300,f)/s(te,f)),1)+' dB';$('#gurOut').innerHTML=kv(T('Isıl taban','Thermal floor'),Tk(te)+': '+say(Math.sqrt(th(te))*1e9,3)+' · 300 K: '+say(Math.sqrt(th(300))*1e9,3)+' nV/√Hz')+kv(T('Köşe frekansı','Corner frequency'),Tk(te)+': '+eng(fc(te),'Hz')+' · 300 K: '+eng(fc(300),'Hz'),fc(te)>f0?'bad':'')+kv2(T('Seçilen frekansta gürültü','Noise at the chosen frequency'),T('yalnız ısıl ','thermal only ')+say(Math.sqrt(th(te))*1e9,3),say(s(te,f0),3)+' nV/√Hz')+kv(T('Soğutmanın kazancı','Gain from cooling'),'10 kHz: '+kz(1e4)+' · 1 GHz: '+kz(1e9)+' · '+eng(f0,'Hz')+': '+kz(f0),'good')+kv(T('Kapı alanı iki katına çıkarsa 1/f','1/f if the gate area doubles'),'−3 dB')}
on('guG guW guL guK guT guS guF',gur);

// ================================================================ 20. ADC
function adc(){const N=Gi('#adN',12,2,18),V=G('#adV',1,.05,10),t=G('#adT',4.2,.01,450),C=G('#adC',12,.01,1e6)*1e-15,Fm=G('#adE',50,.01,1e5)*1e-15,fs=G('#adF',1e9,1,1e12),B=G('#adB',1.5,1e-6,1e3),cm=(n,T)=>12*KB*T*4**n/(V*V),q2=n=>V*V/4**n/12,X=rng(4,18,60);
 plot($('#adcP1'),{x0:4,x1:18,y0:-4,y1:6,xl:T('bit sayısı','number of bits'),yl:T('log₁₀ en küçük sığa (fF)','log₁₀ smallest capacitance (fF)'),lgl:1,s:[{x:X,y:X.map(n=>l10(cm(n,t)*1e15)),c:'s1',l:Tk(t)},{x:X,y:X.map(n=>l10(cm(n,300)*1e15)),c:'s2',l:'300 K'}],h:[{v:l10(C*1e15),c:'vz'}],v:[{v:N,c:'vm'}]});
 // gerçek dönüştürme: sinüs, kT/C gürültüsü, yuvarlama; sayılan hatadan SNDR
 const D=V/2**N,sg=Math.sqrt(KB*t/C),r=rnd(7),M=16384;let h=0,sm=0;for(let i=0;i<M;i++){const x=V/2*Math.sin(TAU*(i*1021/M))*.9999,g=Math.sqrt(-2*Math.log(1-r()))*Math.cos(TAU*r()),y=clamp(Math.floor((x+sg*g+V/2)/D),0,2**N-1),z=(y+.5)*D-V/2;h+=(z-x)**2;sm+=x*x}
 const sn=p10(sm/h),en=(sn-1.76)/6.02,hz=T=>p10(V*V/8/(q2(N)+KB*T/C)),K=logsp(1e-17,1e-10,120),hh=(T,c)=>p10(V*V/8/(q2(N)+KB*T/c));plot($('#adcP2'),{x0:1e-17,x1:1e-10,xlog:1,y0:Math.max(0,Math.floor(6.02*N/10)*10-60),y1:Math.ceil((6.02*N+8)/10)*10,xl:T('örnekleme sığası (F)','sampling capacitance (F)'),yl:'SNDR (dB)',lgl:1,s:[{x:K,y:K.map(c=>hh(t,c)),c:'s1',l:Tk(t)},{x:K,y:K.map(c=>hh(300,c)),c:'s2',l:'300 K'}],h:[{v:6.02*N+1.76,c:'vm'}],v:[{v:C,c:'vz'}]});
 const P1=Fm*2**N*fs;draw('#adcSch',190,Z.w([20,70],[64,70],[88,54])+Z.dot(64,70)+Z.dot(94,70)+Z.w([94,70],[170,70])+Z.t(16,58,'v'+sb('in'))+Z.cv(120,70,56,eng(C,'F'))+Z.gnd(120,126)+Z.box(170,46,74,48,N+' bit')+Z.ar(244,70,286,70)+Z.t(56,38,'√(kT/C) = '+eng(sg,'V'),'cap')+Z.t(160,120,'LSB = '+eng(D,'V'),'cap'));
 $('#adcOut').innerHTML=kv2(T('kT/C için en küçük sığa','Smallest capacitance for kT/C'),'300 K: '+eng(cm(N,300),'F'),eng(cm(N,t),'F'))+kv2(T('SNDR, 16 384 örnekten','SNDR from 16,384 samples'),'6,02N + 1,76 = '.replaceAll(',',T(',','.'))+fx(6.02*N+1.76,1),fx(sn,1)+' dB')+kv(T('Etkin bit sayısı','Effective bits'),fx(en,2),en>N-.6?'good':'bad')+kv(T('Bir dönüştürücünün gücü','Power of one converter'),eng(P1,'W'))+kv(T('Soğutma bütçesine sığan','Converters that fit the cooling budget'),B/P1>=1?say(Math.floor(B/P1),0):T('hiçbiri','none'),B/P1>=1?'':'bad')+kv(T('Eşleşme sınırı','Matching limit'),cm(N,t)<5e-15?T('birkaç fF altında sınırı ısı değil eşleşme koyar','below a few fF matching, not heat, sets the limit'):T('sınırı ısıl gürültü koyuyor','thermal noise sets the limit'))}
on('adN adV adT adC adE adF adB',adc);

// ================================================================ 21. okuma zinciri
function zin(){const L1=G('#ziL',3,0,60),Tn=G('#ziT',4,.001,5e3),Ga=G('#ziG',35,0,80),L2=G('#ziC',10,0,60),nf=G('#ziN',10,1e-3,1e9),kp=G('#ziK',1,1e-3,1e4)*1e6,f=G('#ziF',6,.1,300)*1e9,is=Gi('#ziI',2,0,5),lin=d=>10**(d/10),hf=HP*f/KB,Tr=100,kat=(g,Tx)=>{const r=[[T('ön kayıp','input loss'),(lin(L1)-1)*.02],['LNA',Tx*lin(L1)],[T('kablo','cable'),(lin(L2)-1)*150*lin(L1-g)],[T('oda','room'),Tr*lin(L1-g+L2)]];return r},A=kat(Ga,Tn),top=a=>a.reduce((s,v)=>s+v[1],0),Ts=top(A)+hf/2,Ps=nf*HP*f*TAU*kp/2,X=logsp(1e-8,1e-2,120),ts=T_=>10*KB*T_/Ps;
 plot($('#zinP1'),{x0:1e-8,x1:1e-2,xlog:1,y0:-3,y1:6,xl:T('okuma süresi (s)','readout time (s)'),yl:'log₁₀ SNR',lgl:1,s:[{x:X,y:cl(X.map(v=>l10(Ps*v/KB/Ts)),-3,6),c:'s1',l:T('bu zincir','this chain')},{x:X,y:cl(X.map(v=>l10(Ps*v/KB/(hf/2))),-3,6),c:'s4',l:T('kuantum sınırı','quantum limit')},{x:X,y:cl(X.map(v=>l10(Ps*v/KB/3890)),-3,6),c:'s2d',l:T('LNA 300 K\'de','LNA at 300 K')}],h:[{v:1,c:'vz'}],v:[{v:1e-4,c:'vm',l:'~T₁'}]});
 const g=rng(0,60,100),y1=Math.max(2,Math.ceil(l10(top(kat(0,Tn)))));plot($('#zinP2'),{x0:0,x1:60,y0:Math.min(0,Math.floor(l10(Tn*lin(L1)))),y1,xl:T('LNA kazancı (dB)','LNA gain (dB)'),yl:T('log₁₀ sistem sıcaklığı (K)','log₁₀ system temperature (K)'),s:[{x:g,y:g.map(v=>l10(top(kat(v,Tn)))),c:'s1',l:T('toplam','total')},{x:g,y:g.map(()=>l10(Tn*lin(L1))),c:'s2d',l:T('yalnız LNA','LNA alone')}],v:[{v:Ga,c:'vm'}]});
 const nl=1/Math.expm1(hf/Tn),s=v=>v>=100?fx(v,0):fx(v,v<1?2:1);draw('#zinSch',190,Z.box(6,70,50,36,T('kübit','qubit'))+Z.w([56,88],[74,88])+Z.box(74,70,46,36,is+'×⟳')+Z.w([120,88],[138,88])+`<path class="blk" d="M138 66V110L178 88Z"/>`+Z.t(142,58,'LNA '+Tk(Tn),'cap')+Z.w([178,88],[196,88])+Z.box(196,70,44,36,'−'+fx(L2,0))+Z.ar(240,88,290,88)+Z.t(74,58,'20 mK','cap')+Z.t(248,78,'300 K','cap')+`<path class="par" d="M150 122H40" marker-end="url(#anAh)"/>`+Z.t(48,140,T('LNA\'nın geri yaydığı gürültü','noise sent back by the LNA'),'cap'));$$('#zinSch .bt').forEach(e=>e.setAttribute('style','font-size:12px'));
 $('#zinOut').innerHTML=kv(T('Girişe indirgenmiş paylar','Contributions at the input'),A.map(a=>a[0]+' '+s(a[1])).join(' · ')+' K')+kv2(T('Sistem gürültü sıcaklığı','System noise temperature'),T('yalnız LNA ','LNA alone ')+fx(Tn*lin(L1),1)+' K',fx(top(A),1)+' K')+kv(T('LNA\'nın gürültü sayısı','Noise figure of the LNA'),fx(p10(1+Tn/290),2)+' dB')+kv(T('Sinyal gücü','Signal power'),fx(p10(Ps*1e3),1)+' dBm')+kv(T('SNR = 10 için süre','Time for SNR = 10'),eng(ts(Ts),'s'),ts(Ts)<2e-5?'good':'bad')+kv(T('Kübite ulaşan ısıl foton','Thermal photons reaching the qubit'),fx(nl,1)+' → '+say(nl*10**(-2*is),4),nl*10**(-2*is)<.01?'good':'bad')}
on('ziL ziT ziG ziC ziN ziK ziF ziI',zin);

// ================================================================ 22. salıngaç ve PLL
function sal(){const f0=G('#saF',6,.01,300)*1e9,Pw=G('#saP',1,1e-6,1e4)*1e-3,Q=G('#saQ',22,1,1e6),te=G('#saT',42,.01,2e3),fc=G('#saC',1.5,0,1e3)*1e6,bw=G('#saB',200,.01,1e5)*1e3,rf=G('#saR',-105,-200,-20),L=(d,T_,Q,fc)=>2*3*KB*T_/Pw*(1+(f0/(2*Q*d))**2)*(1+fc/d),X=logsp(1e3,1e8,200),kl=(d,b)=>{const s=b*b/(d*d+b*b);return L(d,te,Q,fc)*(1-s)+10**(rf/10)*s},db_=v=>p10(v),Y=X.map(d=>db_(L(d,te,Q,fc)));
 plot($('#salP1'),{x0:1e3,x1:1e8,xlog:1,y0:-180,y1:-20,xl:T('taşıyıcıdan uzaklık (Hz)','offset from carrier (Hz)'),yl:T('faz gürültüsü (dBc/Hz)','phase noise (dBc/Hz)'),s:[{x:X,y:Y,c:'s1',l:T('serbest salıngaç','free-running')},{x:X,y:X.map(d=>db_(kl(d,bw))),c:'s3',l:T('PLL içinde','inside the PLL')},{x:X,y:X.map(d=>db_(L(d,300,10,2e5))),c:'s2d',l:'300 K, Q = 10'},{x:X,y:X.map(d=>db_(L(d,4.2,Q,0))),c:'s1d',l:T('yalnız ısıl 4,2 K','thermal only 4.2 K')}],v:[{v:bw,c:'vm'}]});
 const J=b=>{let s=0;const F=logsp(1e3,1e8,240);for(let i=1;i<240;i++)s+=(kl(F[i],b)+kl(F[i-1],b))/2*(F[i]-F[i-1]);return Math.sqrt(2*s)},W=logsp(3e3,3e7,60),jj=W.map(b=>J(b)/TAU/f0*1e15);let m=0;jj.forEach((v,i)=>{if(v<jj[m])m=i});plot($('#salP2'),{x0:3e3,x1:3e7,xlog:1,y0:Math.floor(l10(jj[m])*2)/2-.5,y1:Math.ceil(l10(Math.max(...jj))*2)/2+.01,xl:T('döngü bandı (Hz)','loop bandwidth (Hz)'),yl:T('log₁₀ zaman titremesi (fs)','log₁₀ rms jitter (fs)'),s:[{x:W,y:jj.map(l10),c:'s1'}],v:[{v:bw,c:'vz'},{v:W[m],c:'vm',l:T('en iyi','best')}]});
 const o=(d)=>db_(L(d,te,Q,fc)),w=TAU*f0,j=J(bw);draw('#salSch',190,Z.box(8,28,50,34,'PFD')+Z.ar(58,45,84,45)+Z.box(84,28,50,34,'R, C')+Z.ar(134,45,160,45)+`<circle cx="180" cy="45" r="18"/><path class="blk" d="M170 47q5 -12 10 0t10 0"/>`+Z.ar(198,45,282,45)+Z.dot(230,45)+Z.w([230,45],[230,120],[170,120])+Z.box(116,104,54,32,'÷N')+Z.w([116,120],[33,120])+Z.ar(33,120,33,64)+Z.t(204,34,eng(f0,'Hz'))+Z.t(20,168,T('rezonatör yükü ωLQ @ 0,5 nH = ','tank ωLQ @ 0.5 nH = ')+fx(w*.5e-9*Q,0)+' Ω','cap'));$$('#salSch .bt').forEach(e=>e.setAttribute('style','font-size:12px'));
 $('#salOut').innerHTML=kv(T('1 MHz\'te serbest gürültü','Free-running noise at 1 MHz'),fx(o(1e6),1)+' dBc/Hz')+kv2(T('Oda sıcaklığına göre kazanç, 1 MHz','Gain over room temperature, 1 MHz'),T('yalnız ısıl ','thermal only ')+fx(db_(L(1e6,300,10,2e5)/L(1e6,4.2,Q,0)),1),fx(db_(L(1e6,300,10,2e5)/L(1e6,te,Q,fc)),1)+' dB')+kv(T('Aynı kazanç, 10 kHz','Same gain, 10 kHz'),fx(db_(L(1e4,300,10,2e5)/L(1e4,te,Q,fc)),1)+' dB')+kv(T('PLL ile faz hatası','Phase error with the PLL'),fx(deg(j),2)+'° · '+eng(j/w,'s'))+kv(T('Kapıya düşen hata','Gate error it causes'),pct(Math.min(1,j*j/4),3),j*j/4<1e-4?'good':'bad')+kv(T('En iyi döngü bandı','Best loop bandwidth'),eng(W[m],'Hz')+' → '+fx(jj[m],1)+' fs')}
on('saF saP saQ saT saC saB saR',sal);

// ================================================================ 23. iletim kapısı
function anh(){const V=G('#anV',.9,.2,5),v3=G('#anA',.33,.02,2),vc=G('#anB',.46,.02,2),t=G('#anT',4.2,.02,300),mu=G('#anM',2.5,.1,20),bs=G('#anS',0,0,3),C=G('#anC',100,.01,1e6)*1e-15,g=(v,t,vt,m,V,b)=>{const U=1.25*Math.hypot(KQ*t,t<290?.004:0);return m*4e-3*U*(l1e((V+b-v-vt)/U)+.5*l1e((v-vt)/U))},X=rng(0,V,240),A=X.map(v=>1/g(v,t,vc,mu,V,bs)),B=X.map(v=>1/g(v,300,v3,1,V,0)),mx=Math.max(...A),im=A.indexOf(mx);
 plot($('#anhP1'),{x0:0,x1:V,y0:1,y1:Math.min(14,Math.max(4,Math.ceil(l10(Math.max(mx,...B))+.3))),xl:T('giriş gerilimi (V)','input voltage (V)'),yl:T('log₁₀ iletim direnci (Ω)','log₁₀ on-resistance (Ω)'),s:[{x:X,y:X.map((_,i)=>Math.min(14,l10(A[i]))),c:'s1',l:Tk(t)},{x:X,y:B.map(l10),c:'s2',l:'300 K'}],v:[{v:X[im],c:'vm'}]});
 const W=rng(.3,1.8,90),kotu=(V,t,vt,m,b)=>{let r=0;for(let i=0;i<=60;i++)r=Math.max(r,1/g(V*i/60,t,vt,m,V,b));return r};plot($('#anhP2'),{x0:.3,x1:1.8,y0:1,y1:12,xl:T('besleme (V)','supply (V)'),yl:T('log₁₀ en kötü direnç (Ω)','log₁₀ worst resistance (Ω)'),s:[{x:W,y:W.map(v=>Math.min(12,l10(kotu(v,t,vc,mu,bs)))),c:'s1',l:Tk(t)},{x:W,y:W.map(v=>Math.min(12,l10(kotu(v,300,v3,1,0)))),c:'s2',l:'300 K'}],v:[{v:V,c:'vm'},{v:2*vc,c:'vz',l:'V_Tn+V_Tp'}]});
 draw('#anhSch',190,Z.w([20,95],[90,95])+Z.w([90,60],[90,130])+Z.w([190,60],[190,130])+Z.w([190,95],[240,95])+`<path d="M90 60H122V72M158 72V60H190M116 72H164M116 64M90 130H122V118M158 118V130H190M116 118H164"/><path class="blk" d="M118 80H162M118 110H162"/>`+Z.t(110,44,'NMOS: '+fx(V+bs,2)+' V','cap')+Z.t(116,152,'PMOS: 0 V','cap')+Z.cv(240,95,50,'C')+Z.gnd(240,145)+Z.t(10,84,'v'+sb('in')));
 const bo=V-2*vc+bs;$('#anhOut').innerHTML=kv(T('Uçlarda direnç','Resistance at the ends'),Tk(t)+': '+eng(Math.max(A[0],A[239]),'Ω')+' · 300 K: '+eng(Math.max(B[0],B[239]),'Ω'))+kv(T('En kötü direnç','Worst resistance'),Tk(t)+': '+eng(mx,'Ω')+' @ '+fx(X[im],2)+' V · 300 K: '+eng(Math.max(...B),'Ω'),mx>10*Math.max(...B)?'bad':'good')+kv(T('İki transistörün örtüşme payı','Overlap of the two devices'),'V_DD − V_Tn − V_Tp = '+fx(bo,2)+' V',bo>0?'good':'bad')+kv(T('%0,1 yerleşme süresi, 6,9·RC','0.1 % settling, 6.9·RC'),eng(6.9*mx*C,'s')+' · 300 K: '+eng(6.9*Math.max(...B)*C,'s'))+kv(T('Ortayı açacak kapı takviyesi','Gate boost that opens the middle'),fx(Math.max(0,2*vc-V+.15),2)+' V')}
on('anV anA anB anT anM anS anC',anh);

// ================================================================ 24. Bloch küresi
const KAP={X:[[1,0,0],PI],Y:[[0,1,0],PI],Z:[[0,0,1],PI],H:[[Math.SQRT1_2,0,Math.SQRT1_2],PI],S:[[0,0,1],PI/2],T:[[0,0,1],PI/4]},don3=(v,n,a)=>{const c=Math.cos(a),s=Math.sin(a),d=v[0]*n[0]+v[1]*n[1]+v[2]*n[2],x=[n[1]*v[2]-n[2]*v[1],n[2]*v[0]-n[0]*v[2],n[0]*v[1]-n[1]*v[0]];return v.map((q,i)=>q*c+x[i]*s+n[i]*d*(1-c))};
function blk(){let sr=[...$('#blS').value.toUpperCase()].filter(c=>KAP[c]).slice(0,40);const e=G('#blE',0,-50,50)/100,tg=G('#blG',30,.1,1e6)*1e-9,T1=G('#bl1',100,1e-3,1e9)*1e-6,T2=Math.min(2*T1,G('#bl2',60,1e-3,1e9)*1e-6);
 const yol=(e,son)=>{let v=[0,0,1];const P=[v];sr.forEach(k=>{const[n,a]=KAP[k];for(let i=0;i<16;i++){v=don3(v,n,a*(1+e)/16);if(son){const h=tg/16,g=Math.exp(-h/T2),q=Math.exp(-h/T1);v=[v[0]*g,v[1]*g,1-(1-v[2])*q]}P.push(v)}});return P},I=yol(0,0),A=yol(e,1),b=A[A.length-1],i0=I[I.length-1],F=(1+b[0]*i0[0]+b[1]*i0[1]+b[2]*i0[2])/2,X=A.map((_,i)=>i/16*tg*1e9),x1=Math.max(tg*1e9,X[X.length-1]);
 plot($('#blkP1'),{x0:0,x1,y0:0,y1:1.05,xl:T('zaman (ns)','time (ns)'),yl:T('1 okuma olasılığı','probability of reading 1'),lgl:1,s:[{x:X,y:A.map(v=>(1-v[2])/2),c:'s1',l:T('hatalı ve sönümlü','with error and decay')},{x:X,y:I.map(v=>(1-v[2])/2),c:'s2d',l:T('kusursuz','ideal')}],v:sr.length<13?sr.map((k,i)=>({v:(i+1e-6)*tg*1e9||1e-9,c:'vm',l:k})):[]});
 const E=logsp(1e-4,.3,120),inf=e=>2/3*Math.sin(PI*e/2)**2;plot($('#blkP2'),{x0:1e-2,x1:30,xlog:1,y0:-8,y1:0,xl:T('darbe genliği hatası (%)','pulse amplitude error (%)'),yl:T('log₁₀ kapı hatası','log₁₀ gate error'),lgl:1,s:[{x:E.map(v=>100*v),y:E.map(v=>l10(inf(v))),c:'s1',l:'X'}],h:[{v:l10((tg/T1+tg/T2)/3),c:'vz'},{v:-4,c:'vm'}],v:[{v:Math.abs(100*e),c:'vm'}]});
 const pr=v=>[150+76*(v[1]*.95-v[0]*.42),96-76*(v[2]*.96-v[0]*.24)],ok=(v,c)=>{const p=pr(v);return`<path class="${c}" d="M150 96L${p[0].toFixed(1)} ${p[1].toFixed(1)}" marker-end="url(#anAh)"/>`},el=[...Array(49)].map((_,i)=>pr([Math.cos(i/24*PI),Math.sin(i/24*PI),0])),yl=A.map(pr);draw('#blkSch',190,`<circle cx="150" cy="96" r="74" style="stroke-opacity:.4"/><path class="dash" d="M${el.map(p=>p.map(q=>q.toFixed(1)).join(' ')).join('L')}"/><path class="dash" d="M150 20V172"/>`+Z.t(156,16,'|0⟩')+Z.t(156,186,'|1⟩')+`<path class="blk" d="M${yl.map(p=>p.map(q=>q.toFixed(1)).join(' ')).join('L')}"/>`+ok(b,'par')+Z.t(6,20,sr.join(' ').slice(0,24)||T('kapı yok','no gate'),'cap')+Z.t(236,108,'y','cap')+Z.t(104,128,'x','cap'));
 const son=(1-b[2])/2,th=(tg/T1+tg/T2)/3;$('#blkOut').innerHTML=kv(T('Okuma: 0 · 1','Readout: 0 · 1'),pct(1-son,1)+' · '+pct(son,1))+kv(T('Bloch vektörü','Bloch vector'),b.map(v=>fx(Math.abs(v)<5e-4?0:v,2)).join(' · ')+T(' · boy ',' · length ')+fx(Math.hypot(...b),3))+kv(T('Dizinin toplam hatası 1−F','Total error of the sequence 1−F'),pct(Math.max(0,1-F),2),1-F<.01?'good':'bad')+kv2(T('Tek X kapısında genlik hatası','Amplitude error of one X gate'),'(π·e)²/6 = '+say((PI*e)**2/6),say(inf(e)))+kv(T('Kapı başına bekleme hatası','Decay error per gate'),say(th))+kv(T('T₂ içine sığan kapı','Gates that fit into T₂'),fx(T2/tg,0))}
on('blS blE blG bl1 bl2',blk);

// ================================================================ 25. darbe biçimi ve sızma
function surus(tg,soft,al,det,uc,amp=1,n=400){/* üç düzey, dönen çerçeve; tg ns, al ve det rad/ns; RK4 */const h=tg/n,O=t=>amp*PI/tg*(soft?1-Math.cos(TAU*t/tg):1),s2=uc?Math.SQRT2:0,E2=2*det+al,f=(y,t)=>{const o=O(t)/2;return[o*y[3],-o*y[2],det*y[3]+o*(y[1]+s2*y[5]),-det*y[2]-o*(y[0]+s2*y[4]),E2*y[5]+o*s2*y[3],-E2*y[4]-o*s2*y[2]]};let y=[1,0,0,0,0,0];for(let i=0;i<n;i++){const t=i*h,a=f(y,t),b=f(y.map((v,k)=>v+h/2*a[k]),t+h/2),c=f(y.map((v,k)=>v+h/2*b[k]),t+h/2),d=f(y.map((v,k)=>v+h*c[k]),t+h);y=y.map((v,k)=>v+h/6*(a[k]+2*b[k]+2*c[k]+d[k]))}return[y[0]**2+y[1]**2,y[2]**2+y[3]**2,y[4]**2+y[5]**2]}
function drb(){const tg=G('#drG',20,3,500),al=G('#drA',-300,-2e3,2e3),dn=G('#drD',100,-2e3,2e3),e=G('#drE',0,-90,100)/100,so=segv('#drS')==='s',w=v=>TAU*v/1e3,N=t=>Math.min(3e3,Math.max(200,Math.ceil(t*(Math.abs(w(al))+Math.abs(w(dn))*2+1)*1.6))),X=rng(4,Math.max(40,tg*1.2),70),sz=s=>X.map(t=>l10(Math.max(surus(t,s,w(al),0,1,1+e,N(t))[2],1e-9)));
 plot($('#drbP1'),{x0:4,x1:X[69],y0:-8,y1:0,xl:T('darbe süresi (ns)','pulse duration (ns)'),yl:T('log₁₀ 2 düzeyine sızma','log₁₀ leakage to state 2'),s:[{x:X,y:alt(sz(false),-8),c:'s2',l:T('dikdörtgen','square')},{x:X,y:alt(sz(true),-8),c:'s1',l:T('yumuşak','smooth')}],v:[{v:tg,c:'vm'}]});
 const D=rng(-250,250,121),kom=s=>D.map(d=>100*surus(tg,s,0,w(d),0,1+e,Math.min(900,Math.max(160,Math.ceil(tg*(Math.abs(w(d))+1)))))[1]);plot($('#drbP2'),{x0:-250,x1:250,y0:0,y1:105,xl:T('komşunun frekans farkı (MHz)','detuning of the neighbour (MHz)'),yl:T('komşunun dönme olasılığı (%)','neighbour flip probability (%)'),s:[{x:D,y:kom(false),c:'s2',l:T('dikdörtgen','square')},{x:D,y:kom(true),c:'s1',l:T('yumuşak','smooth')}],v:[{v:dn,c:'vm'}]});
 const r=surus(tg,so,w(al),0,1,1+e,3e3),k=surus(tg,so,0,w(dn),0,1+e,3e3)[1],Om=500/tg,ey=Om*Om/(Om*Om+dn*dn);let d='';for(let i=0;i<=80;i++)d+=(i?'L':'M')+(30+i*1.5)+' '+(110-(so?(1-Math.cos(TAU*i/80))*30:30)).toFixed(1);draw('#drbSch',190,`<path class="blk" d="${so?d:'M30 110V80H150V110'}"/>`+Z.ar(20,110,166,110)+Z.t(64,130,fx(tg,0)+' ns')+Z.w([200,150],[280,150])+Z.w([200,100],[280,100])+Z.w([200,58],[280,58])+Z.t(284,154,'0')+Z.t(284,104,'1')+Z.t(284,62,'2')+Z.ar(222,148,222,102)+`<path class="par" d="M250 98V60" marker-end="url(#anAh)"/>`+Z.t(188,38,'α = '+fx(al,0)+' MHz','cap'));
 $('#drbOut').innerHTML=kv(T('Darbe sonunda 0 · 1 · 2','After the pulse 0 · 1 · 2'),r.map(v=>pct(v,2)).join(' · '))+kv(T('2 düzeyine sızma','Leakage to state 2'),pct(r[2],2),r[2]<1e-4?'good':'bad')+kv(T('Dönme hatası','Rotation error'),pct(Math.max(0,1-r[1]),2))+kv(T('Gereken ortalama Rabi frekansı','Average Rabi frequency needed'),'1/2t = '+fx(Om,1)+' MHz')+kv2(T('Komşunun dönmesi','Neighbour flip'),T('en çok Ω²/(Ω²+Δ²) = ','at most Ω²/(Ω²+Δ²) = ')+pct(ey,1),pct(k,2),k<.001?'good':'bad')}
seg('#drS',drb);on('drG drA drD drE',drb);

// ================================================================ 26. iki kübit
function iki(){const J=G('#ikJ',3.873,0,40),ts=G('#ikT',1,.05,6),pc=G('#ikC',50,0,100)/100,km=G('#ikL',100,0,2e3),dbk=G('#ikA',.2,.01,20),R=G('#ikR',1e9,1,1e15),cev=(d,t)=>{const g=Math.hypot(1,d),a=PI*g*t/2,s=Math.sin(a)/g;return[[Math.cos(a),d*s],[0,-s]]},X=rng(0,Math.max(2,ts*1.2),300),p1=(d,t)=>{const u=cev(d,t)[1];return u[1]*u[1]};
 plot($('#ikiP1'),{x0:0,x1:X[299],y0:0,y1:1.25,xl:T('darbe süresi / π darbesi','pulse duration / π pulse'),yl:T('hedefin dönme olasılığı','target flip probability'),lgl:1,s:[{x:X,y:X.map(v=>p1(0,v)),c:'s1',l:T('denetim 1','control 1')},{x:X,y:X.map(v=>p1(J,v)),c:'s2',l:T('denetim 0','control 0')}],v:[{v:ts,c:'vm'}]});
 const K=rng(0,1e3,60),lg=k=>l10(R)-dbk*k/10;plot($('#ikiP2'),{x0:0,x1:1e3,y0:Math.max(-20,Math.floor(lg(1e3))),y1:Math.ceil(l10(R)),xl:T('lif boyu (km)','fibre length (km)'),yl:T('log₁₀ varan foton (1/s)','log₁₀ arriving photons (1/s)'),s:[{x:K,y:K.map(v=>Math.max(-20,lg(v))),c:'s1'}],h:[{v:0,c:'vz'}],v:[{v:km,c:'vm'}]});
 const a=cev(J,ts),b=cev(0,ts),es=cabs(csub(cmul(a[0],b[1]),cmul(a[1],b[0]))),con=2*Math.sqrt(pc*(1-pc))*es,q1=p1(0,ts),q0=p1(J,ts),pp=[(1-pc)*(1-q0),(1-pc)*q0,pc*(1-q1),pc*q1],kor=pp[0]+pp[3],ys=lg(km);
 draw('#ikiSch',190,Z.w([20,60],[280,60])+Z.w([20,120],[280,120])+Z.t(4,64,'0')+Z.t(4,124,'0')+`<rect class="blk" x="50" y="44" width="34" height="32"/>`+Z.t(60,65,pc==.5?'H':'R')+Z.dot(150,60)+Z.w([150,60],[150,134])+`<circle cx="150" cy="120" r="14"/>`+Z.w([136,120],[164,120])+`<rect class="blk" x="216" y="44" width="34" height="32"/><rect class="blk" x="216" y="104" width="34" height="32"/><path d="M223 66a10 10 0 0 1 20 0M233 66l7 -10M223 126a10 10 0 0 1 20 0M233 126l7 -10"/>`+Z.t(100,164,'00 01 10 11','cap')+Z.t(100,180,pp.map(v=>Math.round(100*v)+' %').join(' · '),'cap'));
 $('#ikiOut').innerHTML=kv(T('Hedef döner: denetim 1 · 0','Target flips: control 1 · 0'),pct(q1,1)+' · '+(q0<1e-8?'0 %':pct(q0,1)),q1>.99&&q0<.01?'good':'bad')+kv2(T('Denetim 0 iken en büyük sallanma','Largest wobble with control 0'),'1/(1+J²) = '+pct(1/(1+J*J),1),pct(Math.max(...X.map(v=>p1(J,v))),1))+kv(T('Tam dönüşler için J/Ω','J/Ω for complete turns'),'√(4n²−1): 1,73 · 3,87 · 5,92'.replaceAll(',',T(',','.')))+kv(T('Dolanıklık (eşzamanlılık)','Entanglement (concurrence)'),fx(con,3),con>.98?'good':'')+kv(T('İki sonucun aynı çıkması','Both readings agree'),pct(kor,1))+kv(T('Lif sonunda','At the end of the fibre'),ys>-3?(ys>=0?say(10**ys,1)+T(' foton/s',' photons/s'):T('bir foton arası ','one photon every ')+eng(10**-ys,'s')):T('bir foton için ','one photon in ')+us10(-ys-7.499)+T(' yıl',' years'),ys>3?'good':'bad')}
on('ikJ ikT ikC ikL ikA ikR',iki);

// ================================================================ 27. çoklama
function cok(){const N=Gi('#ckN',1024,1,1e7),m=Gi('#ckM',8,1,64),ka=G('#ckK',2,.001,1e3),ar=G('#ckA',50,.01,1e4),B=G('#ckB',500,1,1e5),ta=G('#ckT',1,1e-3,1e5),T1=G('#ck1',100,.01,1e7),R=G('#ckR',100,.001,1e6)*1e3,C=G('#ckC',500,.001,1e5)*1e-12,X=logsp(4,1e6,40),siz=d=>p10(1/(1+(2*d/ka)**2)),e=(k)=>1-Math.exp(-k*ta/T1);
 plot($('#cokP1'),{x0:4,x1:1e6,xlog:1,xf:v=>'10'+ust(Math.round(l10(v))),y0:0,y1:7,xl:T('kübit sayısı','number of qubits'),yl:T('log₁₀ hat sayısı','log₁₀ number of lines'),lgl:1,s:[{x:X,y:X.map(v=>l10(5*v)),c:'s2',l:T('kübit başına 5','5 per qubit')},{x:X,y:X.map(v=>l10(Math.ceil(v/m))),c:'s3',l:T('frekans paylaşımı','frequency sharing')},{x:X,y:X.map(v=>l10(4*Math.sqrt(v))),c:'s1',l:T('satır–sütun','row–column')},{x:X,y:X.map(v=>l10(4*Math.log2(v))),c:'s1d',l:T('kodlu seçici','coded multiplexer')}],v:[{v:N,c:'vm'}]});
 const F=rng(0,ar*Math.min(m,6),500),W=['s1','s2','s3','s4','s1','s2'];plot($('#cokP2'),{x0:0,x1:F[499],y0:-60,y1:4,xl:T('banttaki yer (MHz)','position in the band (MHz)'),yl:T('rezonatör yanıtı (dB)','resonator response (dB)'),s:[...Array(Math.min(m,6))].map((_,i)=>({x:F,y:F.map(f=>Math.max(-60,siz(f-ar*(i+.5)))),c:W[i]})),h:[{v:siz(ar),c:'vz'}]});
 const sg=Math.floor(B/ar),son=e(m-1),ort=[...Array(m)].reduce((s,_,k)=>s+e(k),0)/m,bw=1/(TAU*R*C);draw('#cokSch',190,[0,1,2,3].map(i=>Z.box(10,16+i*42,36,28,'Q'+(i+1))+Z.w([46,30+i*42],[92,30+i*42],[112,93])).join('')+Z.box(112,74,62,38,T('ortak','shared'))+Z.w([174,93],[210,93])+`<path class="blk" d="M210 72V114L246 93Z"/>`+Z.ar(246,93,290,93)+Z.t(116,136,m+T(' kübit / hat',' qubits / line'),'cap')+Z.t(116,154,ar+T(' MHz aralık',' MHz spacing'),'cap'));$$('#cokSch .bt').forEach(e=>e.setAttribute('style','font-size:12px'));
 $('#cokOut').innerHTML=kv(T('Hat: ayrı · satır–sütun · kodlu','Lines: separate · row–column · coded'),[5*N,Math.ceil(4*Math.sqrt(N)),Math.ceil(4*Math.log2(N))].map(v=>fx(v,0)).join(' · '))+kv(T('Frekans paylaşımında okuma hattı','Readout lines with frequency sharing'),fx(Math.ceil(N/m),0))+kv(T('Komşu kanaldan sızan','Leakage from the next channel'),fx(siz(ar),1)+' dB',siz(ar)<-30?'good':'bad')+kv(T('Banda sığan kanal','Channels that fit the band'),sg+(m>sg?T(' · yetmez',' · not enough'):''),m>sg?'bad':'good')+kv(T('m tonun ortalama · tepe gücü','Average · peak power of m tones'),'+'+fx(p10(m),1)+' · +'+fx(2*p10(m),1)+' dB')+kv(T('Sırayla okumada hata: ortalama · son','Error in sequential readout: mean · last'),pct(ort,1)+' · '+pct(son,1),son<.01?'good':'bad')+kv(T('Algılayıcı ve kablonun bandı 1/2πRC','Sensor and cable bandwidth 1/2πRC'),eng(bw,'Hz'))}
on('ckN ckM ckK ckA ckB ckT ck1 ckR ckC',cok);

// ================================================================ 28. hata düzeltme
function hat(){const p=G('#haP',.1,1e-4,5)/100,he=G('#haH',12,1,40),M=G('#haM',100,1,1e7),W=G('#haW',1.5,1e-6,1e6),pe=.01,pl=(p,d)=>Math.log10(.1)+(d+1)/2*Math.log10(p/pe),dd=p=>{if(p>=pe*.999)return Infinity;let d=Math.max(3,Math.ceil(2*(1-he)/Math.log10(p/pe)-1-1e-9));if(d%2<1)d++;return d},d=dd(p),n=2*d*d-1,X=rng(3,51,25);
 plot($('#hatP1'),{x0:3,x1:51,y0:-24,y1:1,xl:T('kod uzaklığı d','code distance d'),yl:T('log₁₀ mantıksal hata','log₁₀ logical error'),s:[[p,'s1'],[.002,'s4'],[.005,'s3'],[.012,'s2']].map(([q,c])=>({x:X,y:cl(X.map(v=>Math.min(0,pl(q,v))),-24,1),c,l:'p = '+fx(100*q,q<.001?3:1)+' %'})),h:[{v:-he,c:'vz'}],v:[{v:d,c:'vm'}]});
 const Q=logsp(1e-5,9.4e-3,120),g=Q.map(q=>l10(W/(M*(2*dd(q)**2-1))));plot($('#hatP2'),{x0:1e-3,x1:1,xlog:1,y0:Math.floor(Math.min(...g)),y1:Math.ceil(Math.max(...g)),xl:T('fiziksel hata (%)','physical error (%)'),yl:T('log₁₀ kübit başına güç (W)','log₁₀ power per qubit (W)'),s:[{x:Q.map(v=>100*v),y:g,c:'s1'}],v:[{v:100*p,c:'vm'}]});
 const o=isFinite(d),k=5;let s='';for(let i=0;i<k;i++)for(let j=0;j<k;j++){s+=`<circle class="dot" cx="${40+j*30}" cy="${32+i*30}" r="5"/>`;if(i<k-1&&j<k-1)s+=`<rect class="blk" x="${50+j*30}" y="${42+i*30}" width="10" height="10"${(i+j)%2?' style="stroke:var(--hot)"':''}/>`}draw('#hatSch',190,s+Z.ar(196,92,196,32)+Z.ar(196,92,196,152)+Z.t(206,88,'d = '+(o?d:'∞'))+Z.t(206,108,'2d² − 1','cap')+Z.t(206,126,o?'= '+n:'','cap')+Z.t(40,180,T('● veri  □ eşlik','● data  □ parity'),'cap'));
 $('#hatOut').innerHTML=kv(T('Gereken kod uzaklığı','Code distance needed'),o?'d = '+d:T('olanaksız: eşiğin üstünde','impossible: above threshold'),o?'':'bad')+kv(T('Mantıksal kübit başına fiziksel','Physical per logical qubit'),o?String(n):'∞')+kv(T('Toplam kübit','Total qubits'),o?say(M*n,0):'∞')+kv(T('Ulaşılan mantıksal hata','Logical error reached'),o?us10(pl(p,d)):'—')+kv(T('4 K\'de kübit başına güç','Power per qubit at 4 K'),o?eng(W/M/n,'W'):'0',o&&W/M/n>1e-5?'good':'bad')+kv(T('Hata yarıya inerse kübit başına güç','If the error halves, power per qubit'),(()=>{const e=dd(p/2),q=2*e*e-1;return isFinite(q)?'× '+(o?fx(n/q,1):'∞')+' ('+eng(W/M/q,'W')+')':'—'})(),'good')}
on('haP haH haM haW',hat);

// ================================================================ 29. kuantum ölçüm
function olc(){const f=G('#olF',70,.001,1e5)*1e9,t=G('#olT',4.2,.001,1e3),V=G('#olV',1,1e-6,1e4),N=G('#olN',100,1,1e12),T2=G('#ol2',1,1e-6,1e6)*1e-3,ta=G('#olS',1,1e-9,1e9),hk=f=>HP*f/KB,nt=(f,t)=>hk(f)*(.5+1/Math.expm1(Math.min(700,hk(f)/t))),X=logsp(1e8,1e13,160);
 plot($('#olcP1'),{x0:1e8,x1:1e13,xlog:1,y0:-3,y1:3,xl:T('frekans (Hz)','frequency (Hz)'),yl:T('log₁₀ gürültü sıcaklığı (K)','log₁₀ noise temperature (K)'),lgl:1,s:[{x:X,y:X.map(v=>l10(nt(v,t))),c:'s1',l:Tk(t)},{x:X,y:X.map(v=>l10(nt(v,300))),c:'s2',l:'300 K'},{x:X,y:cl(X.map(v=>l10(hk(v)/2)),-3,3),c:'s2d',l:T('boşluk hf/2k','vacuum hf/2k')}],v:[{v:f,c:'vm'}]});
 const K=logsp(1,1e6,60);plot($('#olcP2'),{x0:1,x1:1e6,xlog:1,y0:-6,y1:0,xl:T('algılayıcı sayısı','number of sensors'),yl:T('log₁₀ belirsizlik','log₁₀ uncertainty'),s:[{x:K,y:K.map(v=>-l10(v)/2),c:'s2',l:T('bağımsız 1/√N','independent 1/√N')},{x:K,y:K.map(v=>-l10(v)),c:'s1',l:T('dolanık 1/N','entangled 1/N')}],v:[{v:N,c:'vm'}]});
 const st=HP*f/(2*QE),n=Math.ceil(V/st),dB=1/(TAU*28.025e9*Math.sqrt(T2*Math.max(ta,T2)));let d='M50 160';for(let i=0;i<5;i++)d+=`H${70+i*40}V${134-i*26}`;draw('#olcSch',190,Z.ar(50,170,50,16)+Z.ar(44,160,284,160)+`<path class="blk" d="${d}H270"/>`+Z.t(58,24,'V')+Z.t(270,180,'I')+Z.t(172,120,'hf/2e = '+eng(st,'V'))+Z.t(58,46,'f = '+eng(f,'Hz'),'cap'));
 $('#olcOut').innerHTML=kv2(T('Gürültü sıcaklığı','Noise temperature'),'T = '+Tk(t),eng(nt(f,t),'K'))+kv(T('Isıl ve kuantum payın eşit olduğu frekans','Frequency where kT = hf'),eng(KB*t/HP,'Hz'))+kv(T('Josephson basamağı hf/2e','Josephson step hf/2e'),eng(st,'V',5))+kv(eng(V,'V')+T(' için seri eklem',' needs junctions in series'),say(n,0))+kv(T('Alan duyarlığı: tek · bağımsız · dolanık','Field sensitivity: single · independent · entangled'),[dB,dB/Math.sqrt(N),dB/N].map(v=>eng(v,'T')).join(' · '))+kv(T('Dolanıklığın kazancı √N','Gain from entanglement √N'),fx(Math.sqrt(N),1)+' ×','good')}
on('olF olT olV olN ol2 olS',olc);

// ================================================================ 30. tek foton algılayıcısı
function spd(){const r=G('#spR',1e6,1,1e12),ta=G('#spD',20,.01,1e6)*1e-9,t=G('#spT',250,60,350),tn=G('#spN',5,0,1e9),Ea=G('#spE',.1,.01,.5),et=G('#spV',50,.1,100)/100,isi=t=>1e3*(t/300)**2*Math.exp(-.56/KQ*(1/t-1/300)),sal=t=>1e-8*Math.exp(Ea/KQ*(1/t-1/300)),say_=(r,d)=>r/(1+r*d),X=logsp(1e3,1e10,100),dk=isi(t)+tn,ap=.05*Math.exp(-ta/sal(t));
 // sayımı tek tek fotonla sına: üstel aralıklar, ölü sürede gelen kaybolur
 const u=rnd(11),M=20000;let k=0,z=0,son=-1;for(let i=0;i<M;i++){z-=Math.log(1-u())/(r*et+dk);if(z>=son){k++;son=z+ta}}const mc=k/z,yl=say_(r*et+dk,ta);
 plot($('#spdP1'),{x0:1e3,x1:1e10,xlog:1,y0:0,y1:10,xl:T('gelen foton (1/s)','arriving photons (1/s)'),yl:T('log₁₀ sayılan (1/s)','log₁₀ counted (1/s)'),lgl:1,s:[{x:X,y:X.map(l10),c:'s2d',l:T('ideal','ideal')},{x:X,y:X.map(v=>l10(say_(v*et+dk,ta))),c:'s1',l:T('ölü süre ','dead time ')+eng(ta,'s')},{x:X,y:X.map(v=>l10(say_(v*et+dk,1e-6))),c:'s4',l:T('ölü süre 1 µs','dead time 1 µs')}],v:[{v:r,c:'vm'}]});
 const Q=rng(77,320,120);plot($('#spdP2'),{x0:77,x1:320,y0:-9,y1:4,xl:T('sıcaklık (K)','temperature (K)'),yl:'log₁₀',s:[{x:Q,y:Q.map(v=>l10(isi(v)+tn)),c:'s1',l:T('karanlık sayım (1/s)','dark counts (1/s)')},{x:Q,y:cl(Q.map(v=>l10(sal(v))),-9,4),c:'s2',l:T('tuzaktan salınma (s)','trap release (s)')}],h:[{v:l10(ta),c:'vz'}],v:[{v:t,c:'vm'}]});
 draw('#spdSch',190,Z.w([60,16],[60,30])+Z.t(68,22,'V'+sb('BR')+' + ΔV')+Z.di([60,96],[60,34])+Z.dot(60,96)+Z.rv(60,96,60,'R')+Z.gnd(60,156)+Z.w([60,96],[120,96])+Z.box(120,78,60,36,T('sayaç','counter'))+`<path class="par" d="M10 56q5 -7 10 0t10 0t10 0" marker-end="url(#anAh)"/><path class="blk" d="M190 150H206V112Q214 146 236 148H250V112Q258 146 284 150"/>`+Z.t(196,172,T('ölü süre ','dead time ')+eng(ta,'s'),'cap'));$$('#spdSch .bt').forEach(e=>e.setAttribute('style','font-size:12px'));
 $('#spdOut').innerHTML=kv2(T('Saniyede sayılan, 20 000 rastgele foton','Counts per second, 20,000 random photons'),'r/(1+r·τ) = '+say(yl,0),say(mc,0))+kv(T('Ölü sürede kaçan','Lost in the dead time'),pct(1-yl/(r*et+dk),1),yl/(r*et+dk)>.9?'good':'bad')+kv(T('En yüksek sayım 1/τ','Highest count rate 1/τ'),say(1/ta,0)+' /s')+kv(T('Karanlık sayım: ısıl + tünelleme','Dark counts: thermal + tunnelling'),say(isi(t),1)+' + '+fx(tn,0)+' /s')+kv(T('Tuzaktan salınma süresi','Trap release time'),eng(sal(t),'s'),sal(t)>ta*5?'bad':'good')+kv(T('Artçı darbe olasılığı (en çok %5)','Afterpulse probability (at most 5 %)'),pct(ap,2),ap<.005?'good':'bad')}
on('spR spD spT spN spE spV',spd);

// ================================================================ 31. spin okuma
const erfc=x=>{const z=Math.abs(x),t=1/(1+z/2),r=t*Math.exp(-z*z-1.26551223+t*(1.00002368+t*(.37409196+t*(.09678418+t*(-.18628806+t*(.27886807+t*(-1.13520398+t*(1.48851587+t*(-.82215223+t*.17087277)))))))));return x>=0?r:2-r};
function okm(){const dI=G('#okI',.3,1e-4,1e4)*1e-9,R=G('#okR',50,.01,1e6)*1e3,ta=G('#okS',1.7,1e-4,1e5)*1e-6,T1=G('#ok1',5,1e-4,1e6)*1e-3,t=G('#okT',4,.01,1e3),B=G('#okB',1,.001,50),te=G('#okE',.1,.001,50),sg=(x,t)=>Math.sqrt(4*KB*t/R/(2*x)),er=(x,t)=>.5*erfc(dI/(2*Math.SQRT2*sg(x,t)))+.5*(1-Math.exp(-x/T1)),X=logsp(1e-8,1e-2,240),opt=t=>{let m=X[0];for(const x of X)if(er(x,t)<er(m,t))m=x;return m},a=opt(t),b=opt(300);
 plot($('#okmP1'),{x0:1e-8,x1:1e-2,xlog:1,y0:-6,y1:0,xl:T('okuma süresi (s)','readout time (s)'),yl:T('log₁₀ okuma hatası','log₁₀ readout error'),s:[{x:X,y:X.map(v=>Math.max(-6,l10(er(v,t)))),c:'s1',l:T('yükselteç ','amplifier ')+Tk(t)},{x:X,y:X.map(v=>l10(er(v,300))),c:'s2',l:T('yükselteç 300 K','amplifier 300 K')},{x:X,y:X.map(v=>Math.max(-6,l10(.5*(1-Math.exp(-v/T1))))),c:'s1d',l:T('gevşeme T₁','relaxation T₁')}],v:[{v:ta,c:'vm'}]});
 const Ez=B*2*9.2740100783e-24/KB,yt=(E,t)=>1/(1+Math.exp(Math.min(700,E/(2*t)))),Q=logsp(.01,5,120);plot($('#okmP2'),{x0:.01,x1:5,xlog:1,y0:-8,y1:0,xl:T('elektron sıcaklığı (K)','electron temperature (K)'),yl:T('log₁₀ yanlış tünelleme','log₁₀ false tunnelling'),lgl:0,s:[[B,'s1'],[5*B,'s4']].map(([v,c])=>({x:Q,y:cl(Q.map(x=>l10(yt(v*Ez/B,x))),-8,0),c,l:fx(v,v<10?1:0)+' T'})),h:[{v:-2,c:'vz'}],v:[{v:te,c:'vm'}]});
 const E0=er(ta,t),F=yt(Ez,te),top=1-(1-E0)*(1-F);draw('#okmSch',190,`<rect class="blk" x="10" y="92" width="70" height="80"/>`+Z.t(16,186,T('hazne, ','reservoir, ')+Tk(te),'cap')+`<path d="M96 172V40M196 172V40"/>`+Z.w([100,68],[192,68])+Z.w([100,116],[192,116])+Z.t(204,72,'↓')+Z.t(204,120,'↑')+Z.dot(146,68)+`<path class="par" d="M138 68H86L64 84" marker-end="url(#anAh)"/>`+Z.ar(230,116,230,70)+Z.t(236,98,eng(Ez*KB/QE,'eV'))+Z.t(100,30,T('nokta','dot'),'cap'));
 $('#okmOut').innerHTML=kv(T('Akım gürültüsü','Current noise')+' σ',eng(sg(ta,t),'A')+' · ΔI/σ = '+fx(dI/sg(ta,t),1))+kv(T('Bu sürede okuma hatası','Readout error at this time'),pct(E0,3),E0<.001?'good':'bad')+kv(T('En iyi süre ve hata','Best time and error'),Tk(t)+': '+eng(a,'s')+', '+say(er(a,t))+' · 300 K: '+eng(b,'s')+', '+pct(er(b,300),1))+kv(T('Zeeman aralığı','Zeeman splitting'),eng(Ez*KB/HP,'Hz')+' = '+eng(Ez,'K'))+kv2(T('Yanlış tünelleme','False tunnelling'),'e^(−E_Z/2kT) = '+say(Math.exp(-Ez/2/te),4),pct(F,2),F<.01?'good':'bad')+kv(T('Toplam okuma hatası','Total readout error'),pct(top,2),top<.01?'good':'bad')}
on('okI okR okS ok1 okT okB okE',okm);

// ================================================================ 32. FDSOI
function fds(){const t=G('#fdT',5.5,2,350),vb=G('#fdB',1.5,-3,6),vg=G('#fdG',.6,-.5,1.2),x=G('#fdX',0,0,100)/100,u=t=>clamp(dVT(t),-.2,1),S=t=>1.05*KQ*(t**4+95**4)**.25,vt=(t,b)=>.30+.12*u(t)-.08*b,I=(g,t,b)=>{const n=S(t),v=2*n*l1e((g-vt(t,b))/(2*n)),k=2.6e-3*(1+u(t)),h=1.6+1.3*u(t);return k*v*v/(1+h*v)},W=rng(-.2,1,240),lg=(t,b)=>W.map(g=>Math.max(-12,l10(I(g,t,b))));
 plot($('#fdsP1'),{x0:-.2,x1:1,y0:-12,y1:-2,xl:'V_GS (V)',yl:'log₁₀ I_D (A/µm)',s:[{x:W,y:lg(t,0),c:'s1',l:Tk(t)+T(', arka kapı 0',', back gate 0')},{x:W,y:lg(t,vb),c:'s3',l:Tk(t)+', '+fx(vb,1)+' V'},{x:W,y:lg(300,0),c:'s2',l:'300 K'}],v:[{v:vg,c:'vm'}]});
 const ce=.4,ci=t=>.352+.004*u(t),gm=t=>TAU*(367+127*u(t))*1e9*(ci(t)+ce)*1e-15,ft=(t,x)=>gm(t)/(TAU*(ci(t)+ce*(1-x))*1e-15),X=rng(0,1,60);plot($('#fdsP2'),{x0:0,x1:100,y0:0,y1:1200,xl:T('azaltılan dış sığa (%)','extrinsic capacitance removed (%)'),yl:'f_T (GHz)',s:[{x:X.map(v=>100*v),y:X.map(v=>ft(t,v)/1e9),c:'s1',l:Tk(t)},{x:X.map(v=>100*v),y:X.map(v=>ft(300,v)/1e9),c:'s2',l:'300 K'}],v:[{v:100*x,c:'vm'}]});
 const h=1e-3,g=(I(vg+h,t,vb)-I(vg-h,t,vb))/2/h,ss=1e3*L10*S(t);draw('#fdsSch',190,`<rect class="blk" x="100" y="22" width="100" height="22"/><rect class="blk" x="40" y="54" width="220" height="16"/><rect x="40" y="74" width="220" height="20" fill="none" stroke="currentColor" stroke-dasharray="3 3"/><rect class="blk" x="40" y="98" width="220" height="44" style="stroke:var(--hot)"/>`+Z.t(128,38,T('kapı','gate'))+Z.t(46,67,'S')+Z.t(246,67,'D')+Z.t(120,68,T('6 nm silisyum','6 nm silicon'),'cap')+Z.t(120,89,T('gömülü oksit','buried oxide'),'cap')+Z.t(86,125,T('arka kapı ','back gate ')+fx(vb,1)+' V','par')+Z.t(40,170,'V'+sb('T')+' = '+fx(vt(t,vb),2)+' V'));
 $('#fdsOut').innerHTML=kv2(T('Eşik altı eğim','Subthreshold slope'),'ln10·kT/q = '+fx(1e3*L10*KQ*t,1),fx(ss,1)+T(' mV/ondalık',' mV/decade'))+kv(T('Eşik: arka kapı 0 → ','Threshold: back gate 0 → ')+fx(vb,1)+' V',fx(vt(t,0),3)+' → '+fx(vt(t,vb),3)+' V')+kv(T('300 K eşiğine dönmek için arka kapı','Back gate that restores the 300 K threshold'),fx((vt(t,0)-.3)/.08||0,2)+' V')+kv(T('Akım · g_m','Current · g_m'),eng(I(vg,t,vb),'A/µm')+' · '+eng(g,'S/µm'))+kv(T('Kapalı akım, V_GS = 0','Off current, V_GS = 0'),(()=>{const n=S(t),v=(0-vt(t,vb))/n;const l=v<-60?Math.log10(2.6e-3*(1+u(t))*4*n*n)+v/L10:l10(I(0,t,vb));return us10(l)+' A/µm'})())+kv(T('f_T, dış sığayla','f_T with extrinsic capacitance'),fx(ft(t,x)/1e9,0)+' GHz · 300 K: '+fx(ft(300,x)/1e9,0)+' GHz')+kv(T('Dış sığanın payı','Share of extrinsic capacitance'),pct(ce*(1-x)/(ci(t)+ce*(1-x)),0)+' · g_m = '+fx(gm(t)*1e3,2)+' mS/µm')}
on('fdT fdB fdG fdX',fds);

// ================================================================ 33. nano levha parazitleri
function prz(){const s=G('#prS',5,1,50),k=G('#prK',4.4,1,30),N=Gi('#prN',3,1,10),W=G('#prW',30,3,500),H=G('#prH',5,1,50),g=G('#prG',10,1,100),C=(s,k)=>2*k*EPS0*1e-9*(N*W*g/s+2*N*(W+H)*2/PI*Math.log(1+15/s)*.5)*1e18,X=rng(2,12,80),ym=C(2,Math.max(7,k));
 plot($('#przP1'),{x0:2,x1:12,y0:0,y1:ym*1.05,xl:T('ara parça kalınlığı (nm)','spacer thickness (nm)'),yl:T('parazit sığa (aF)','parasitic capacitance (aF)'),s:[{x:X,y:X.map(v=>C(v,k)),c:'s1',l:'εᵣ = '+fx(k,1)},{x:X,y:X.map(v=>C(v,7)),c:'s2d',l:T('nitrür, 7','nitride, 7')},{x:X,y:X.map(v=>C(v,1)),c:'s4',l:T('hava, 1','air, 1')}],v:[{v:s,c:'vm'}]});
 const V=rng(5,80,80),o=(w,n)=>n*2*(w+H)/(w+25);plot($('#przP2'),{x0:5,x1:80,y0:0,y1:Math.ceil(o(80,Math.max(N,3))+1),xl:T('levha genişliği (nm)','sheet width (nm)'),yl:T('etkin genişlik / taban','effective width / footprint'),lgl:1,s:[{x:V,y:V.map(w=>o(w,N)),c:'s1',l:N+T(' levha',' sheets')},{x:V,y:V.map(w=>o(w,1)),c:'s4',l:T('1 levha','1 sheet')}],h:[{v:106/28,c:'vz'}],v:[{v:W,c:'vm'}]});
 const ns=Math.min(N,5),wd=Math.min(180,60+W*1.6),dy=130/(ns+.5);draw('#przSch',190,`<rect class="blk" x="${150-wd/2-12}" y="14" width="${wd+24}" height="150"/>`+[...Array(ns)].map((_,i)=>`<rect x="${150-wd/2}" y="${(26+i*dy).toFixed(1)}" width="${wd}" height="${Math.min(16,4+H).toFixed(1)}" fill="none" stroke="var(--hot)" stroke-width="1.8"/>`).join('')+Z.t(120,184,fx(W,0)+' × '+fx(H,0)+' nm','cap')+Z.t(8,184,T('kapı sarar','gate all around'),'cap'));
 const We=N*2*(W+H),c=C(s,k),pl=2*k*EPS0*1e-9*N*W*g/s*1e18,ic=17.3e-3*We*1e-9*18e-9*1e18;$('#przOut').innerHTML=kv2(T('Parazit sığa','Parasitic capacitance'),T('yalnız paralel levha ','parallel plate only ')+fx(pl,1),fx(c,1)+' aF')+kv(T('Saçak alanın payı','Share of the fringe field'),pct(1-pl/c,0))+kv(T('Nitrüre göre azalma','Reduction from nitride'),fx(100*(1-k/7),0)+' %',k<7?'good':'bad')+kv(T('Etkin genişlik 2N(W+H)','Effective width 2N(W+H)'),fx(We,0)+' nm')+kv(T('Tabana oran: levha · yüzgeç','Per footprint: sheets · fin'),fx(o(W,N),2)+' · '+fx(106/28,2),o(W,N)>106/28?'good':'bad')+kv(T('18 nm kapının iç sığasına oran','Ratio to the intrinsic 18 nm gate'),fx(c/ic,2)+' ×')}
on('prS prK prN prW prH prG',prz);

// ================================================================ 34. kesişme noktası ve ısınma
function ztc(){const a=G('#ztA',300,4,500),b=G('#ztB',4,4,500),vg=G('#ztV',.7,.1,1.2),vd=G('#ztD',.8,.01,3),I0=G('#ztI',500,.1,1e4),d=G('#ztO',25,1,2e3),r=G('#ztM',.35,.02,.95),vt=t=>.30-.55e-3*((t**4+55**4)**.25-300),I=(v,t)=>{const n=1.05*KQ*(t**4+95**4)**.25;return muT(t,r)*n*l1e((v-vt(t))/n)},s0=I(.9,300),X=rng(.1,1,200),kes=(p,q)=>{if(Math.abs(p-q)<.5)q=p+1;const f=v=>Math.log(I(v,p)/I(v,q));let o=NaN,u=f(.2);for(let v=.21;v<1.6;v+=.01){const w=f(v);if((w>0)!==(u>0)){o=kok(f,v-.01,v);break}u=w}return o},z=kes(a,b);
 plot($('#ztcP1'),{x0:.1,x1:1,y0:0,y1:Math.max(I(1,a),I(1,b))/s0*1.05,xl:'V_GS (V)',yl:T('akım (oransal)','current (relative)'),lgl:1,s:[{x:X,y:X.map(v=>I(v,a)/s0),c:'s2',l:Tk(a)},{x:X,y:X.map(v=>I(v,b)/s0),c:'s1',l:Tk(b)}],v:[{v:z,c:'vz',l:T('kesişme','crossing')},{v:vg,c:'vm'}]});
 const TT=[2,4,10,20,50,77,100,200,300,400,900],KO=[.07,.1,.12,.17,.36,.5,.65,1.1,1.38,1.5,1.5],ko=x=>{let i=1;while(i<10&&TT[i]<x)i++;return x<=2?.07:KO[i-1]+(KO[i]-KO[i-1])*(Math.min(x,900)-TT[i-1])/(TT[i]-TT[i-1])},ka=(T0,P)=>{let x=T0,q=0;const D=P*d*1e-9/.3e-12,n=400,h=D/n;if(!(D>0))return T0;/* κ dT = dq: adım adım */for(let i=0;i<n;i++){const k1=h/ko(x),k2=h/ko(x+k1/2);x+=k2}return x},Pw=I(vg,b)/s0*I0*1e-6*vd,Q=rng(0,Math.max(500,Pw*1.3e6),80);
 const y=[b,300].map(T0=>Q.map(p=>ka(T0,p*1e-6)-T0));plot($('#ztcP2'),{x0:0,x1:Q[79],y0:0,y1:Math.max(...y[0],...y[1])*1.05+.1,xl:T('güç (µW/µm)','power (µW/µm)'),yl:T('kanal ısınması (K)','channel heating (K)'),lgl:1,s:[{x:Q,y:y[0],c:'s1',l:Tk(b)+T(' taban',' base')},{x:Q,y:y[1],c:'s2',l:T('300 K taban','300 K base')}],v:[{v:Pw*1e6,c:'vm'}]});
 const Tc=ka(b,Pw),dt=Tc-b,el=Pw*d*1e-9/(.3e-12*ko(b));draw('#ztcSch',190,`<rect class="blk" x="110" y="30" width="80" height="26" style="stroke:var(--hot)"/>`+Z.t(94,22,T('kanal ','channel ')+Tk(Tc))+`<rect class="blk" x="50" y="60" width="200" height="46"/>`+Z.t(56,98,T('oksit ','oxide ')+fx(d,0)+' nm','cap')+`<rect class="blk" x="30" y="110" width="240" height="50"/>`+Z.t(90,142,T('taban ','base ')+Tk(b))+[130,150,170].map(x=>`<path class="par" d="M${x} 62V102" marker-end="url(#anAh)"/>`).join(''));
 $('#ztcOut').innerHTML=kv(T('Kesişme gerilimi','Crossing voltage'),isFinite(z)?fx(z,3)+' V':T('yok','none'))+kv(T('Seçilen kapıda akım oranı','Current ratio at this gate voltage'),Tk(b)+' / '+Tk(a)+' = '+fx(I(vg,b)/I(vg,a),2)+' ×',I(vg,b)>I(vg,a)?'good':'bad')+kv(T('Tüketilen güç','Dissipated power'),eng(Pw,'W/µm'))+kv2(T('Kanal ısınması','Channel heating'),'P·R_th('+Tk(b)+') = +'+fx(el,0)+' K','+'+fx(dt,dt<10?1:0)+' K',dt<5?'good':'bad')+kv(T('Aynı güç 300 K tabanda','Same power on a 300 K base'),'+'+fx(ka(300,Pw)-300,1)+' K')+kv(T('Isı, çıkış iletkenliğini','Heat makes the output conductance'),!isFinite(z)?'—':vg>z?T('düşürür (kesişmenin üstünde)','lower (above the crossing)'):T('artırır (kesişmenin altında)','higher (below the crossing)'))}
on('ztA ztB ztV ztD ztI ztO ztM',ztc);

// ================================================================ 35. kısa kanalda tünelleme
function kks(){const L=G('#ksL',6,1,60),Eb=G('#ksE',.3,.02,1.2),t=G('#ksT',77,2,450),Vd=G('#ksV',.1,1e-3,1),m=G('#ksM',.19,.01,3),EC=-.12,e0=(L,E)=>HB/TAU*Math.sqrt(8*(E-EC)*QE/(m*ME*(L*1e-9)**2))/QE,arz=(E,t)=>KQ*t*l1e(-E/(KQ*t)),tayf=(L,Eb,t,n=1400)=>{const top=Math.min(1.4,Math.max(.05+25*KQ*t,.02)),h=(top-EC)/n,e=e0(L,Eb),X=[],Y=[];let s=0,u=0,mk=0;for(let i=0;i<=n;i++){const E=EC+h*i,D=1/(1+Math.exp(clamp((Eb-E)/e,-700,700))),j=D*(arz(E,t)-arz(E+Vd,t));X.push(E);Y.push(j);s+=j*h;if(E>Eb)u+=j*h;if(j>Y[mk])mk=i}return{X,Y,s,u,p:X[mk],mx:Y[mk]}},ss=(L,Eb,t,n)=>8/Math.log10(tayf(L,Eb-.004,t,n).s/tayf(L,Eb+.004,t,n).s),A=tayf(L,Eb,t),B=tayf(L,Eb,300);
 plot($('#kksP1'),{x0:EC,x1:Math.max(.5,Eb+.2),y0:0,y1:1.12,xl:T('elektron enerjisi (eV)','electron energy (eV)'),yl:T('akım tayfı (tepeye oran)','current spectrum (norm.)'),s:[{x:A.X,y:A.Y.map(v=>v/A.mx),c:'s1',l:Tk(t)},{x:B.X,y:B.Y.map(v=>v/B.mx),c:'s2',l:'300 K'}].map(q=>({...q,y:q.y.map((v,i)=>q.x[i]>Math.max(.5,Eb+.2)?NaN:v)})),v:[{v:Eb,c:'vz',l:T('engel','barrier')}]});
 const Q=[4,12,25,45,70,100,140,190,245,300],g=L=>Q.map(v=>ss(L,Eb,v,700)),y1=g(L),y2=g(14);plot($('#kksP2'),{x0:0,x1:300,y0:0,y1:Math.max(80,Math.ceil(Math.max(...y1)*1.4/40)*40),xl:T('sıcaklık (K)','temperature (K)'),yl:T('eğim (mV/ondalık)','slope (mV/decade)'),lgl:1,s:[{x:Q,y:y1,c:'s1',l:fx(L,1)+' nm'},{x:Q,y:y2,c:'s3',l:'14 nm'},{x:Q,y:Q.map(v=>1e3*L10*KQ*v),c:'s2d',l:'ln10·kT/q'}],v:[{v:t,c:'vm'}]});
 const Tc=e0(L,Eb)/KQ,w=-2*L*1e-9*Math.sqrt(2*m*ME*Eb*QE)/HB/L10,S=ss(L,Eb,t),pu=A.u/A.s,x0=150-Math.min(90,L*6),x1=150+Math.min(90,L*6);draw('#kksSch',190,`<path class="blk" d="M14 140H${x0-10}C${x0+16} 140 ${150-L} 50 150 50S${x1-16} 150 ${x1+10} 158H288"/>`+`<path class="${pu<.5?'par':'dash'}" d="M${Math.max(14,x0-16)} 118H${Math.min(286,x1+16)}"/>`+`<path class="${pu<.5?'dash':'par'}" d="M${Math.max(14,x0-16)} 130Q150 -30 ${Math.min(284,x1+16)} 140"/>`+Z.t(128,34,fx(Eb,2)+' eV','cap')+Z.t(122,182,'L = '+fx(L,1)+' nm','cap')+Z.t(14,166,'S')+Z.t(276,178,'D'));
 $('#kksOut').innerHTML=kv(T('Kritik sıcaklık','Critical temperature'),fx(Tc,0)+' K',t<Tc?'bad':'good')+kv(T('Engelin üstünden geçen pay','Share passing over the barrier'),pu<1e-4?'≈ 0':pct(pu,1),pu>.5?'good':'bad')+kv(T('Akımın tepe yaptığı enerji','Energy of peak current'),fx(A.p,2)+' eV · 300 K: '+fx(B.p,2)+' eV')+kv2(T('Eşik altı eğim','Subthreshold slope'),'ln10·kT/q = '+fx(1e3*L10*KQ*t,1),fx(S,1)+T(' mV/ondalık',' mV/decade'))+kv(T('Soğutmanın akımı düşürdüğü kat, 300 K → ','Current drop from 300 K to ')+Tk(t),say(B.s/A.s,1)+' ×')+kv(T('Dikdörtgen engelde WKB geçmesi','WKB transmission, square barrier'),us10(w))}
on('ksL ksE ksT ksV ksM',kks);

const hepsi=[fot,kuy,tun,bnt,fer,don,dir,kri,esk,gov,iyo,psn,mos,ssl,hrk,gmi,knk,cvv,gur,adc,zin,sal,anh,blk,drb,iki,cok,hat,olc,spd,okm,fds,prz,ztc,kks],yap=fn=>{try{fn()}catch(e){console.error(fn.name,e)}};
// ekrana yaklaşan modül hesaplanır; dil değişince görünenler yenilenir, kalanlar sırası gelince
const taze=new Set(),goz=new IntersectionObserver(z=>{for(const q of z)if(q.isIntersecting&&!taze.has(q.target.id)){taze.add(q.target.id);yap(hepsi.find(f=>f.name===q.target.id))}},{rootMargin:'600px 0px'});
hepsi.forEach(f=>goz.observe($('#'+f.name)));
// boşta kalan zamanda gerisi de sırayla hesaplanır; gözlemci çalışmasa da sayfa dolar
let sira=0;const kalan=()=>{clearTimeout(sira);const f=hepsi.find(f=>!taze.has(f.name));if(f){sira=setTimeout(()=>{if(!taze.has(f.name)){taze.add(f.name);yap(f)}kalan()},40)}};setTimeout(kalan,300);
document.addEventListener('langchange',()=>{const v=[...taze];taze.clear();v.forEach(id=>{const e=$('#'+id),r=e.getBoundingClientRect();if(r.bottom>-600&&r.top<innerHeight+600){taze.add(id);yap(hepsi.find(f=>f.name===id))}else{goz.unobserve(e);goz.observe(e)}});kalan()});
"""

CSS = ""
