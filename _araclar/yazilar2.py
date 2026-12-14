# -*- coding: utf-8 -*-
"""Blog: "Tezgâhtan üretime" ölçüm serisi (3 yazı) ve açık PDK başlangıç rehberi.

Kural: yalnız ders kitabı/standart bağıntılar; örnek sayılar açıkça "örnek" diye
işaretlenir ve hesapla üretilir, ölçüm diye sunulmaz.
"""

SERI_TR = '<p class="series"><b>Tezgâhtan üretime</b> serisi: <a href="vna-kalibrasyonu.html">1. VNA kalibrasyonu</a> · <a href="y-faktor-gurultu-figuru.html">2. Y-faktör NF</a> · <a href="guc-sensoru-belirsizligi.html">3. Güç sensörü belirsizliği</a></p>'
SERI_EN = '<p class="series"><b>From bench to production</b> series: <a href="vna-kalibrasyonu.html">1. VNA calibration</a> · <a href="y-faktor-gurultu-figuru.html">2. Y-factor NF</a> · <a href="guc-sensoru-belirsizligi.html">3. Power-sensor uncertainty</a></p>'

# ------------------------------------------------------------------ 1. VNA
VNA_TR = SERI_TR + r"""
<p>Üretime giden bir RF kartında en çok tekrarlanan ölçüm S-parametredir; en çok hata da onun kalibrasyonunda yapılır. Bu yazı, kalibrasyonun neyi düzelttiğini, hangi yöntemin ne zaman seçileceğini ve "kalibrasyon bitti" demeden önce neye bakılacağını özetliyor.</p>
<h2 id="model">Kalibrasyon neyi düzeltir?</h2>
<p>VNA, DUT'u doğrudan görmez; kablolar, konnektörler ve yönlü kuplörlerden oluşan bir "hata kutusu"nun arkasından görür. Tek port için bu kutu üç terimle tanımlanır: yönlülük \(e_{00}\), kaynak uyumu \(e_{11}\) ve yansıma izlemesi \(e_{10}e_{01}\). Ölçülen yansıma gerçek yansımayla şöyle ilişkilidir:</p>
$$\Gamma_m = e_{00} + \frac{e_{10}e_{01}\,\Gamma}{1 - e_{11}\,\Gamma}$$
<p>Üç bilinmeyen için üç bilinen standart gerekir: kısa devre, açık devre ve yük (SOL). İki portta buna iletim terimleri eklenir ve klasik model 12 terimli olur (her yön için 6). TRL ailesi ise 8 terimli bir modelle çalışır ve standartlar hakkında daha az şey bilmeyi gerektirir.</p>
<h2 id="secim">SOLT mu, TRL mi?</h2>
<ul>
<li><b>SOLT</b>: Koaksiyel ölçümün standart yolu. Doğruluğu, standartların tanımlarının (ofset gecikmesi, açık devrenin saçak kapasitesi C0…C3, kısa devrenin endüktansı L0…L3, yükün kalitesi) ne kadar iyi bilindiğine bağlıdır. Kit dosyasını doğru seçmek, standardın kendisi kadar önemlidir.</li>
<li><b>TRL</b>: Thru, reflect ve line. Line'ın yalnız empedansı bilinmeli; reflect'in değeri bilinmek zorunda değildir (yalnız iki portta aynı olmalı). Fikstür ve kart üstü ölçümde, referans düzlemini doğrudan DUT'un kenarına taşımak için tercih edilir. Bir line, faz farkı yaklaşık 20° ile 160° arasında kaldığı bantta kullanılır; bu da tek line ile yaklaşık 8:1 bant demektir. Daha geniş bant için birden fazla line gerekir.</li>
<li><b>De-embedding</b>: Fikstürün modelini (ör. 2x-thru ile, IEEE P370 yaklaşımı) çıkarıp sonuçtan matematiksel olarak ayırmak. Kalibrasyonun yerine değil, koaksiyel kalibrasyonun üstüne yapılır.</li>
</ul>
<h2 id="artik">Artık hatalar ne kadar önemli?</h2>
<p>Kalibrasyon hatayı sıfırlamaz, "artık" hatalar bırakır. En sezgisel örnek yönlülük: artık yönlülük, ölçülen yansımaya vektörel olarak eklenir. Örnek: artık yönlülük −40 dB (\(|e_{00}'| = 0.01\)), DUT'un gerçek geri dönüş kaybı 20 dB (\(|\Gamma| = 0.1\)). En kötü durumda ölçülen değer 0.09 ile 0.11 arasında, yani <b>19.2 dB ile 20.9 dB</b> arasında görünür. Aynı kalibrasyonla 30 dB'lik iyi uyumlu bir parçayı ölçerken belirsizlik çok daha büyük olur; iyi uyum ölçmek, iyi kalibrasyon ister.</p>
<h2 id="pratik">Tezgâhta kontrol listesi</h2>
<ul>
<li>VNA'yı ısınmaya bırakın; frekans aralığı, nokta sayısı, IF bant genişliği ve güç seviyesi kalibrasyondan önce sabitlensin. Kalibrasyondan sonra değiştirilen ayar, interpolasyon ya da geçersiz kalibrasyon demektir.</li>
<li>Kabloları kalibrasyon ile ölçüm arasında olabildiğince az bükün; faz kararlı kablo kullanın.</li>
<li>Konnektörleri tork anahtarıyla sıkın (3.5 mm ve 2.92 mm için tipik 0.9 N·m) ve her bağlantıdan önce temizleyin, ölçün.</li>
<li>Kalibrasyonu bir doğrulama ile kapatın: thru bağlıyken S21 ≈ 0 dB ve faz ≈ 0°, S11 kalibrasyon kalitesine uygun derecede düşük olmalı. Mümkünse kalibrasyon kitinden bağımsız bir doğrulama parçası (hava hattı, uyumsuz yük) ölçün.</li>
<li>Kalibrasyon dosyasını ve doğrulama ekran görüntüsünü ölçüm verisiyle birlikte saklayın. Üretimde "bu ölçüm hangi kalibrasyonla alındı?" sorusunun cevabı her zaman olmalı.</li>
</ul>
<p>Serinin devamı: <a href="y-faktor-gurultu-figuru.html">Y-faktör yöntemiyle gürültü figürü</a>.</p>
"""

VNA_EN = SERI_EN + r"""
<p>The measurement repeated most often on an RF board headed for production is the S-parameter, and its calibration is where most mistakes are made. This post covers what calibration corrects, which method to choose when, and what to check before saying "calibration done".</p>
<h2 id="model-en">What does calibration correct?</h2>
<p>The VNA does not see the DUT directly; it sees it behind an "error box" of cables, connectors and directional couplers. For one port the box is described by three terms: directivity \(e_{00}\), source match \(e_{11}\) and reflection tracking \(e_{10}e_{01}\). The measured reflection relates to the true one as</p>
$$\Gamma_m = e_{00} + \frac{e_{10}e_{01}\,\Gamma}{1 - e_{11}\,\Gamma}$$
<p>Three unknowns need three known standards: short, open and load (SOL). With two ports, transmission terms are added and the classic model has 12 terms (6 per direction). The TRL family works with an 8-term model and needs to know less about its standards.</p>
<h2 id="secim-en">SOLT or TRL?</h2>
<ul>
<li><b>SOLT</b>: the standard route for coaxial measurements. Its accuracy depends on how well the standard definitions are known (offset delay, open fringing capacitance C0…C3, short inductance L0…L3, load quality). Picking the right kit file matters as much as the standards themselves.</li>
<li><b>TRL</b>: thru, reflect and line. Only the line impedance must be known; the reflect value need not be (it only has to be the same on both ports). It is preferred in fixtures and on-board measurements to move the reference plane right to the edge of the DUT. A line is used where its phase difference stays roughly between 20° and 160°, which gives about 8:1 bandwidth for one line; wider bands need more lines.</li>
<li><b>De-embedding</b>: extracting a model of the fixture (e.g. with a 2x-thru, the IEEE P370 approach) and removing it mathematically. It goes on top of a coaxial calibration, not instead of it.</li>
</ul>
<h2 id="artik-en">How much do residual errors matter?</h2>
<p>Calibration does not zero the error; it leaves "residual" errors. Directivity is the most intuitive example: residual directivity adds vectorially to the measured reflection. Example: residual directivity −40 dB (\(|e_{00}'| = 0.01\)) and a DUT with a true return loss of 20 dB (\(|\Gamma| = 0.1\)). In the worst case the reading lies between 0.09 and 0.11, i.e. between <b>19.2 dB and 20.9 dB</b>. Measuring a well-matched 30 dB part with the same calibration gives a much larger uncertainty: measuring good match takes a good calibration.</p>
<h2 id="pratik-en">Bench checklist</h2>
<ul>
<li>Let the VNA warm up; fix frequency range, number of points, IF bandwidth and power level before calibrating. A setting changed afterwards means interpolation or an invalid calibration.</li>
<li>Bend cables as little as possible between calibration and measurement; use phase-stable cables.</li>
<li>Tighten connectors with a torque wrench (typically 0.9 N·m for 3.5 mm and 2.92 mm) and clean and gauge them before each connection.</li>
<li>Close the calibration with a verification: with the thru connected, S21 ≈ 0 dB and phase ≈ 0°, and S11 as low as the calibration quality implies. If possible, measure a verification part independent of the cal kit (airline, mismatched load).</li>
<li>Keep the calibration file and a verification screenshot with the measurement data. In production there must always be an answer to "which calibration was this taken with?".</li>
</ul>
<p>Next in the series: <a href="y-faktor-gurultu-figuru.html">noise figure with the Y-factor method</a>.</p>
"""

# ------------------------------------------------------------------ 2. Y-faktör
NF_TR = SERI_TR + r"""
<p>Gürültü figürü (NF), LNA ve alıcı zincirlerinde şartnamenin en sık sorulan satırıdır ve ölçmesi en kolay yanlış yapılan sayılardan biridir. Bu yazıda en yaygın yöntemi, Y-faktör yöntemini ve hatanın nereden geldiğini örnek bir hesapla anlatıyorum.</p>
<h2 id="fikir">Fikir</h2>
<p>DUT'un girişine kalibre bir gürültü kaynağı bağlanır. Kaynak kapalıyken \(T_0 = 290\) K'deki bir yük gibi davranır; açıkken eşdeğer gürültü sıcaklığı yükselir. Bu farkı ENR (excess noise ratio) tanımlar:</p>
$$\mathrm{ENR} = \frac{T_{\text{sıcak}} - T_0}{T_0}$$
<p>Ölçüm cihazı çıkıştaki gürültü gücünü iki durumda ölçer ve oranlar: \(Y = N_{\text{açık}}/N_{\text{kapalı}}\). Soğuk sıcaklık \(T_0\) ise gürültü faktörü doğrudan çıkar:</p>
$$F = \frac{\mathrm{ENR}}{Y - 1}, \qquad \mathrm{NF} = 10\log_{10}F$$
<h2 id="ornek">Örnek hesap</h2>
<p>Örnek sayılar (ölçüm değil, hesap): ENR = 15 dB (31.6), ölçülen Y = 13.2 dB (20.9). Buradan sistem gürültü faktörü \(F_{\text{sis}} = 31.6/19.9 = 1.59\), yani <b>2.01 dB</b>. Bu, DUT ile ölçüm cihazının birlikte gürültüsüdür. Friis bağıntısıyla ikinci kat düzeltilir:</p>
$$F_1 = F_{\text{sis}} - \frac{F_2 - 1}{G_1}$$
<p>Ölçüm cihazının kendi NF'i 10 dB (\(F_2 = 10\)) ve DUT kazancı 20 dB (\(G_1 = 100\)) ise düzeltme 0.09'dur: DUT'un NF'i <b>1.76 dB</b> çıkar. Çeyrek dB'lik bu fark, ikinci kat düzeltmesini unutmanın bedelidir.</p>
<h2 id="hatalar">Belirsizlik nereden gelir?</h2>
<ul>
<li><b>ENR belirsizliği</b> neredeyse bire bir NF'e geçer: yukarıdaki örnekte ENR 0.2 dB yüksek alınırsa sonuç 2.21 dB olur. Kaynağın kalibrasyon tablosunu frekansa göre doğru girmek şarttır.</li>
<li><b>Düşük kazançlı DUT</b> ikinci kat hatasını büyütür. Kazancı 10 dB olan bir DUT'ta kazançtaki 0.5 dB'lik bir hata, aynı örnekte sonucu 1.76 dB'den 1.43 dB'e kaydırır (0.33 dB). Düşük kazançlı ya da kayıplı DUT'ta önüne düşük gürültülü bir ön yükselteç konur ve kazanç ayrıca dikkatle ölçülür.</li>
<li><b>Soğuk sıcaklık 290 K değilse</b> düzeltme gerekir. Kaynak 300 K'deyse ve düzeltme yapılmazsa örnekte fark yaklaşık 0.1 dB'dir:
$$F = \frac{\mathrm{ENR} - Y\left(\frac{T_c}{T_0} - 1\right)}{Y - 1}$$</li>
<li><b>Uyumsuzluk</b>: gürültü kaynağının yansıması açık ve kapalı durumda biraz değişir; DUT'un girişi de 50 Ω değildir. Düşük NF ölçümünde kaynakla DUT arasına izolatör ya da düşük ENR'li (iyi uyumlu) kaynak tercih edilir.</li>
<li><b>Doğrusallık ve istatistik</b>: Sıcak durumda gürültü artı DUT kazancı, ölçüm cihazını sıkıştırmamalı. Gürültü ölçümü istatistiksel olduğu için bant genişliği ve ortalama sayısı tekrarlanabilirliği belirler.</li>
</ul>
<h2 id="pratik">Pratik</h2>
<p>Ölçümden önce sistemi DUT'suz kalibre edin (ikinci kat düzeltmesi için), kabloları ve adaptörleri kayıp olarak hesaba katın ve parazit sinyallere karşı ortamı kontrol edin (Wi-Fi ya da mobil bantlar düşük NF ölçümünü bozar). Bilinen bir yükselteçle periyodik doğrulama, kaynak ya da cihaz bozulduğunda bunu ilk fark ettirecek şeydir.</p>
<p>Serinin devamı: <a href="guc-sensoru-belirsizligi.html">Güç sensörü belirsizliği</a>.</p>
"""

NF_EN = SERI_EN + r"""
<p>Noise figure (NF) is the most asked-about line of an LNA or receiver specification, and one of the easiest numbers to measure wrongly. This post covers the most common method, the Y-factor method, and where its errors come from, with a worked example.</p>
<h2 id="fikir-en">The idea</h2>
<p>A calibrated noise source is connected to the DUT input. Off, it looks like a load at \(T_0 = 290\) K; on, its equivalent noise temperature rises. The excess noise ratio (ENR) defines the difference:</p>
$$\mathrm{ENR} = \frac{T_{\text{hot}} - T_0}{T_0}$$
<p>The instrument measures the output noise power in both states and takes the ratio \(Y = N_{\text{on}}/N_{\text{off}}\). With the cold temperature at \(T_0\), the noise factor follows directly:</p>
$$F = \frac{\mathrm{ENR}}{Y - 1}, \qquad \mathrm{NF} = 10\log_{10}F$$
<h2 id="ornek-en">Worked example</h2>
<p>Example numbers (calculated, not measured): ENR = 15 dB (31.6), measured Y = 13.2 dB (20.9). The system noise factor is then \(F_{\text{sys}} = 31.6/19.9 = 1.59\), i.e. <b>2.01 dB</b>. That is the noise of the DUT and the instrument together. The second stage is removed with Friis:</p>
$$F_1 = F_{\text{sys}} - \frac{F_2 - 1}{G_1}$$
<p>If the instrument's own NF is 10 dB (\(F_2 = 10\)) and the DUT gain is 20 dB (\(G_1 = 100\)), the correction is 0.09 and the DUT NF comes out at <b>1.76 dB</b>. That quarter of a dB is the cost of forgetting second-stage correction.</p>
<h2 id="hatalar-en">Where does the uncertainty come from?</h2>
<ul>
<li><b>ENR uncertainty</b> passes almost one-to-one into NF: in the example, an ENR taken 0.2 dB too high gives 2.21 dB. Entering the source's calibration table correctly versus frequency is essential.</li>
<li><b>A low-gain DUT</b> magnifies second-stage error. For a DUT with 10 dB gain, a 0.5 dB gain error moves the same example's result from 1.76 dB to 1.43 dB (0.33 dB). Low-gain or lossy DUTs get a low-noise preamplifier in front, and their gain is measured carefully on its own.</li>
<li><b>A cold temperature other than 290 K</b> needs correcting. If the source sits at 300 K and no correction is made, the example is off by about 0.1 dB:
$$F = \frac{\mathrm{ENR} - Y\left(\frac{T_c}{T_0} - 1\right)}{Y - 1}$$</li>
<li><b>Mismatch</b>: the noise source's reflection changes slightly between on and off, and the DUT input is not 50 Ω. For low-NF measurements, an isolator between source and DUT or a low-ENR (well-matched) source is preferred.</li>
<li><b>Linearity and statistics</b>: in the hot state, noise plus DUT gain must not compress the instrument. Noise measurement is statistical, so bandwidth and averaging set the repeatability.</li>
</ul>
<h2 id="pratik-en">In practice</h2>
<p>Calibrate the system without the DUT before measuring (for second-stage correction), account for cables and adapters as losses, and control the environment against interferers (Wi-Fi or mobile bands ruin low-NF measurements). Periodic verification with a known amplifier is what tells you first when the source or the instrument has drifted.</p>
<p>Next in the series: <a href="guc-sensoru-belirsizligi.html">power-sensor uncertainty</a>.</p>
"""

# ------------------------------------------------------------------ 3. Güç sensörü
_BUT_TR = """<div class="tbl"><table class="data"><thead><tr><th>Katkı</th><th>Sınır</th><th>Dağılım</th><th>Standart belirsizlik</th></tr></thead><tbody>
<tr><td>Uyumsuzluk (|Γ<sub>s</sub>| 0.2, |Γ<sub>l</sub>| 0.07)</td><td>±%2.81</td><td>U (÷√2)</td><td>%1.99</td></tr>
<tr><td>Kalibrasyon faktörü</td><td>±%1.6 (k = 2)</td><td>normal (÷2)</td><td>%0.80</td></tr>
<tr><td>Doğrusallık</td><td>±%1.0</td><td>dikdörtgen (÷√3)</td><td>%0.58</td></tr>
<tr><td>Sıfır ve gürültü</td><td>±%0.5</td><td>dikdörtgen (÷√3)</td><td>%0.29</td></tr>
<tr><td>Referans osilatörü</td><td>±%0.6 (k = 2)</td><td>normal (÷2)</td><td>%0.30</td></tr>
<tr><td><b>Birleşik (RSS)</b></td><td></td><td></td><td><b>%2.26</b></td></tr>
<tr><td><b>Genişletilmiş (k = 2)</b></td><td></td><td></td><td><b>±%4.5 ≈ +0.19 / −0.20 dB</b></td></tr>
</tbody></table></div>"""
_BUT_EN = """<div class="tbl"><table class="data"><thead><tr><th>Contribution</th><th>Limit</th><th>Distribution</th><th>Standard uncertainty</th></tr></thead><tbody>
<tr><td>Mismatch (|Γ<sub>s</sub>| 0.2, |Γ<sub>l</sub>| 0.07)</td><td>±2.81 %</td><td>U (÷√2)</td><td>1.99 %</td></tr>
<tr><td>Calibration factor</td><td>±1.6 % (k = 2)</td><td>normal (÷2)</td><td>0.80 %</td></tr>
<tr><td>Linearity</td><td>±1.0 %</td><td>rectangular (÷√3)</td><td>0.58 %</td></tr>
<tr><td>Zero and noise</td><td>±0.5 %</td><td>rectangular (÷√3)</td><td>0.29 %</td></tr>
<tr><td>Reference oscillator</td><td>±0.6 % (k = 2)</td><td>normal (÷2)</td><td>0.30 %</td></tr>
<tr><td><b>Combined (RSS)</b></td><td></td><td></td><td><b>2.26 %</b></td></tr>
<tr><td><b>Expanded (k = 2)</b></td><td></td><td></td><td><b>±4.5 % ≈ +0.19 / −0.20 dB</b></td></tr>
</tbody></table></div>"""

PS_TR = SERI_TR + r"""
<p>Bir PA'nın çıkış gücü, bir verici modülün kabul testinde çoğu zaman güç ölçer ve sensörle tek bir sayı olarak okunur. O sayının yanında hiç yazılmayan ± kısmı ise çoğu zaman sensörün kendisinden değil, kaynakla sensör arasındaki uyumsuzluktan gelir.</p>
<h2 id="uyumsuzluk">En büyük kalem: uyumsuzluk</h2>
<p>Kaynağın yansıması \(\Gamma_s\), sensörünki \(\Gamma_l\) ise ikisi arasında gidip gelen dalgalar sensöre ulaşan gücü fazlarına bağlı olarak artırır ya da azaltır. Fazlar bilinmediği için yalnız sınırlar bilinir:</p>
$$\mathrm{MU} = 20\log_{10}\left(1 \pm |\Gamma_s||\Gamma_l|\right)\ \text{dB}$$
<p>Örnek: VSWR 1.5 olan bir kaynak (\(|\Gamma_s| = 0.2\)) ve VSWR 1.15 olan bir sensör (\(|\Gamma_l| \approx 0.07\)): çarpım 0.014, belirsizlik <b>+0.12 / −0.12 dB</b>. Kaynak VSWR'ı 2.0 olsa (0.33) bu ±0.2 dB'e yaklaşır. Kaynağın uyumunu iyileştirmek (ör. iyi uyumlu bir zayıflatıcı eklemek) çoğu zaman daha pahalı bir sensör almaktan daha etkilidir.</p>
<h2 id="butce">Bütçe: kalemleri doğru toplamak</h2>
<p>Her kalemin sınırı aynı türden değildir. GUM yaklaşımında her katkı önce standart belirsizliğe çevrilir, sonra karelerin toplamının karekökü (RSS) alınır. Uyumsuzluk faz bilinmediği için U-biçimli dağılım kabul edilir (sınır ÷ √2); datasheet'te k = 2 ile verilen değerler 2'ye, yalnız sınırı bilinen değerler dikdörtgen dağılımla √3'e bölünür.</p>
<p>Aşağıdaki tablo <b>örnek değerlerle</b> kurulmuştur; gerçek bir bütçe, kullanılan sensörün ve kaynağın datasheet'inden ve kalibrasyon sertifikasından alınan değerlerle yapılır.</p>
""" + _BUT_TR + r"""
<p>Aynı kalemleri en kötü durum olarak doğrudan toplasaydık ±%6.5 (≈ ±0.28 dB) bulurduk. RSS, kalemlerin aynı anda en kötü değerlerini almasının olası olmadığını hesaba katar; ama hangisinin kullanıldığı rapora yazılmalıdır. Bütçede açıkça görülen şey de şu: uyumsuzluk tek başına birleşik belirsizliğin büyük kısmını oluşturuyor.</p>
<h2 id="pratik">Pratik</h2>
<ul>
<li>Sensörü kullanmadan önce sıfırlayın ve 1 mW referansla (sensör destekliyorsa) kalibre edin; sıcaklık değişince tekrarlayın.</li>
<li>Kalibrasyon faktörünü ölçülen frekansa göre girin; geniş bantlı sinyalde orta frekansı kullanmanın getirdiği hatayı not edin.</li>
<li>Darbeli ya da modülasyonlu sinyalde sensör tipinin (termal, diyot, tepe güç) ölçtüğü şeyin "ortalama güç" mü yoksa "tepe/zarf" mı olduğuna dikkat edin.</li>
<li>Yüksek gücü zayıflatıcıyla düşürüyorsanız zayıflatıcının kaybını VNA ile aynı frekansta ölçün ve onun belirsizliğini bütçeye ekleyin.</li>
</ul>
<p>Serinin başı: <a href="vna-kalibrasyonu.html">VNA kalibrasyonu</a>. Bu hesapların bir kısmı <a href="../araclar/hesap/index.html">RF hesap makinesi</a>nde de var.</p>
"""

PS_EN = SERI_EN + r"""
<p>A PA's output power, in the acceptance test of a transmitter module, is often read as a single number from a power meter and sensor. The ± part never written next to that number usually comes not from the sensor itself but from the mismatch between source and sensor.</p>
<h2 id="uyumsuzluk-en">The biggest item: mismatch</h2>
<p>With source reflection \(\Gamma_s\) and sensor reflection \(\Gamma_l\), waves bouncing between the two raise or lower the power reaching the sensor depending on their phases. The phases are unknown, so only the limits are known:</p>
$$\mathrm{MU} = 20\log_{10}\left(1 \pm |\Gamma_s||\Gamma_l|\right)\ \text{dB}$$
<p>Example: a source with VSWR 1.5 (\(|\Gamma_s| = 0.2\)) and a sensor with VSWR 1.15 (\(|\Gamma_l| \approx 0.07\)): the product is 0.014 and the uncertainty <b>+0.12 / −0.12 dB</b>. With a source VSWR of 2.0 (0.33) it approaches ±0.2 dB. Improving the source match (for example with a well-matched attenuator) is often more effective than buying a more expensive sensor.</p>
<h2 id="butce-en">Budget: adding items correctly</h2>
<p>Not every limit is of the same kind. In the GUM approach each contribution is first converted to a standard uncertainty, then combined as the root sum of squares (RSS). Mismatch is taken as U-shaped because the phase is unknown (limit ÷ √2); datasheet values given at k = 2 are divided by 2; values with only a known limit are divided by √3 as rectangular.</p>
<p>The table below is built with <b>example values</b>; a real budget uses the values from the datasheets and calibration certificates of the sensor and source in use.</p>
""" + _BUT_EN + r"""
<p>Adding the same items as a worst case would give ±6.5 % (≈ ±0.28 dB). RSS accounts for how unlikely it is that all items hit their worst value at once, but the report should say which one was used. What the budget also shows clearly: mismatch alone makes up most of the combined uncertainty.</p>
<h2 id="pratik-en">In practice</h2>
<ul>
<li>Zero the sensor before use and calibrate it against the 1 mW reference (if the sensor supports it); repeat when the temperature changes.</li>
<li>Enter the calibration factor for the measured frequency; note the error from using the centre frequency on a wideband signal.</li>
<li>For pulsed or modulated signals, check whether the sensor type (thermal, diode, peak power) measures "average power" or "peak/envelope".</li>
<li>If you bring high power down with an attenuator, measure its loss with a VNA at the same frequency and add its uncertainty to the budget.</li>
</ul>
<p>Start of the series: <a href="vna-kalibrasyonu.html">VNA calibration</a>. Some of these calculations are also in the <a href="../araclar/hesap/index.html">RF calculator</a>.</p>
"""

# ------------------------------------------------------------------ 4. Açık PDK rehberi
PDK_TR = r"""
<p>Bu rehber, hiç çip tasarlamamış ama RF bilen biri için yazıldı: IHP SG13G2 açık PDK'sını kurup ilk RF devresini şematikten layout'a götürmenin adımları. Kendi projelerimde (24 GHz PA, 50 GHz zayıflatıcı, 165 GHz anahtar) kullandığım akışın sadeleştirilmiş hâli. Komutlar PDK'nın <a href="https://ihp-open-pdk-docs.readthedocs.io/en/latest/install/installation.html">kurulum belgesinden</a> alındı; sürüm ayrıntıları değişebileceği için her adımda o belgeye bakın.</p>
<h2 id="neden">Neden SG13G2?</h2>
<p>SG13G2, 130 nm SiGe BiCMOS bir süreç: f<sub>T</sub>/f<sub>max</sub> yüzlerce GHz mertebesinde HBT'ler, CMOS, MIM kapasitörler ve kalın üst metaller. Tasarım kuralları, modeller ve hücre kütüphaneleri açık; IHP'nin ücretsiz MPW koşularıyla çip üretmek de mümkün. Kısacası, mm-dalga devreyi gerçekten öğrenmek için kâğıt üstünde değil gerçek bir süreçte çalışmanın en kolay yolu.</p>
<h2 id="araclar">Araç seti</h2>
<div class="tbl"><table class="data"><thead><tr><th>İş</th><th>Araç</th></tr></thead><tbody>
<tr><td>Şematik</td><td>xschem</td></tr>
<tr><td>Devre benzetimi</td><td>ngspice (AC, transient, S-parametre), Xyce (harmonik denge)</td></tr>
<tr><td>Layout, DRC, LVS</td><td>KLayout</td></tr>
<tr><td>EM (endüktör, hat, ped)</td><td>openEMS</td></tr>
<tr><td>Son işleme</td><td>Python: numpy, scikit-rf, matplotlib</td></tr>
</tbody></table></div>
<h2 id="kurulum">Kurulum</h2>
<p>PDK'yı alt modülleriyle birlikte klonlayın. Belge, ngspice örneklerinin çalışması için <code>dev</code> dalını öneriyor:</p>
<pre><code>git clone --branch dev --recurse-submodules https://github.com/IHP-GmbH/IHP-Open-PDK.git
cd IHP-Open-PDK</code></pre>
<p>Ortam değişkenlerini tanımlayın (yolu kendinize göre düzeltin):</p>
<pre><code>export PDK_ROOT=$HOME/IHP-Open-PDK
export PDK=ihp-sg13g2
export KLAYOUT_PATH="$HOME/.klayout:$PDK_ROOT/$PDK/libs.tech/klayout"
export KLAYOUT_HOME=$HOME/.klayout</code></pre>
<p>Verilog-A modellerini bir kez derleyin. <code>openvaf</code> ngspice için OSDI dosyalarını, <code>adms</code> Xyce için eklentileri üretir:</p>
<pre><code>cd $PDK_ROOT/$PDK/libs.tech/verilog-a
source openvaf-compile-va.sh
source adms-compile-va.sh</code></pre>
<p>Her aracı tek tek kurmak istemiyorsanız açık kaynak IC araçlarını hazır paketleyen konteyner imajları da var; ilk deneme için bu çoğu zaman en hızlı yoldur.</p>
<h2 id="ilk-devre">İlk RF devresi: tek katlı kaskod yükselteç</h2>
<ol>
<li><b>Tranzistörü tanıyın.</b> Bir npn13G2 HBT için kolektör akımına karşı f<sub>T</sub> eğrisini çıkarın (AC benzetimi, h21'in 0 dB'i kestiği frekans). Akım yoğunluğunu f<sub>T</sub> tepesinin biraz altında seçmek iyi bir başlangıçtır.</li>
<li><b>Bias.</b> Bazı bir akım aynasıyla, kolektörü bir RF şok endüktörüyle besleyin. Kaskodun üst tranzistörü çıkışta gerilim salınımını paylaşır ve kararlılığa yardım eder.</li>
<li><b>Kararlılık.</b> S-parametre benzetiminde K ve μ'yü yalnız çalışma bandında değil, düşük frekanstan f<sub>max</sub>'a kadar tarayın. Girişte küçük seri direnç ya da RC ağı çoğu kararsızlığı çözer.</li>
<li><b>Eşleme.</b> Giriş ve çıkış için L-ağları kurun (değerleri sitedeki <a href="../araclar/smith/index.html">Smith abağı aracı</a>yla da bulabilirsiniz). mm-dalgada endüktörler birkaç yüz pH, kapasitörler birkaç yüz fF mertebesindedir.</li>
<li><b>Pasifleri EM ile değiştirin.</b> İdeal endüktör ve hatların yerine openEMS'ten çıkan S-parametre modellerini koyun. Bu adımda kazanç ve uyum genelde birkaç dB kayar; bu normaldir ve tasarımın gerçek hâlidir.</li>
<li><b>Layout.</b> KLayout'ta HBT'yi PDK hücresinden yerleştirin, en kısa yoldan bağlayın, GSG pedlerini ekleyin. DRC'yi temiz çalıştırın, LVS ile şematikle eşleştiğini doğrulayın.</li>
<li><b>Layout sonrası benzetim.</b> Bağlantı hatlarını ve pedleri modele ekleyip benzetimi tekrarlayın. Hedefi sağlamıyorsa geri dönün: genellikle sorun birkaç pikohenrilik bir bağlantıdadır.</li>
</ol>
<h2 id="tuzaklar">Sık düşülen tuzaklar</h2>
<ul>
<li><b>Pedler devrenin parçasıdır.</b> 50 GHz üstünde bir GSG pedinin kapasitesi eşlemeyi tek başına bozabilir; baştan modele koyun.</li>
<li><b>EM modeli pasif olmalı.</b> Pasif olmayan bir S-parametre dosyası kararlılık analizini yanıltır; pasifliği kontrol edin.</li>
<li><b>İki simülatör, iki model okuması.</b> ngspice ve Xyce aynı model kartındaki bayrakları farklı yorumlayabilir; karşılaştırma yaparken eşitleyin.</li>
<li><b>Yoğunluk kuralları.</b> DRC'de en son kalan hata genellikle metal yoğunluğudur; dolgu en sonda eklenir ama RF hatların yakınına dikkatle.</li>
</ul>
<p>Bu akışla yaptığım projelerin ayrıntıları: <a href="../projeler/pa24.html">PA24</a>, <a href="../projeler/dsa50.html">DSA50</a>, <a href="../projeler/spdt165.html">SPDT165</a>. Genel dersler için: <a href="acik-pdk-mm-dalga.html">Açık PDK ile mm-dalga IC tasarımı</a>.</p>
"""

PDK_EN = r"""
<p>This guide is for someone who knows RF but has never designed a chip: the steps to install the IHP SG13G2 open PDK and take a first RF circuit from schematic to layout. It is a simplified version of the flow I used in my own projects (24 GHz PA, 50 GHz attenuator, 165 GHz switch). The commands come from the PDK's <a href="https://ihp-open-pdk-docs.readthedocs.io/en/latest/install/installation.html">installation guide</a>; version details can change, so check that guide at every step.</p>
<h2 id="neden-en">Why SG13G2?</h2>
<p>SG13G2 is a 130 nm SiGe BiCMOS process: HBTs with f<sub>T</sub>/f<sub>max</sub> in the hundreds of GHz, CMOS, MIM capacitors and thick top metals. Design rules, models and cell libraries are open, and chips can be made through IHP's free MPW runs. In short, it is the easiest way to learn mm-wave circuits in a real process rather than on paper.</p>
<h2 id="araclar-en">Tool set</h2>
<div class="tbl"><table class="data"><thead><tr><th>Job</th><th>Tool</th></tr></thead><tbody>
<tr><td>Schematic</td><td>xschem</td></tr>
<tr><td>Circuit simulation</td><td>ngspice (AC, transient, S-parameters), Xyce (harmonic balance)</td></tr>
<tr><td>Layout, DRC, LVS</td><td>KLayout</td></tr>
<tr><td>EM (inductors, lines, pads)</td><td>openEMS</td></tr>
<tr><td>Post-processing</td><td>Python: numpy, scikit-rf, matplotlib</td></tr>
</tbody></table></div>
<h2 id="kurulum-en">Installation</h2>
<p>Clone the PDK with its submodules. The guide recommends the <code>dev</code> branch for the ngspice examples to work:</p>
<pre><code>git clone --branch dev --recurse-submodules https://github.com/IHP-GmbH/IHP-Open-PDK.git
cd IHP-Open-PDK</code></pre>
<p>Set the environment variables (adjust the path):</p>
<pre><code>export PDK_ROOT=$HOME/IHP-Open-PDK
export PDK=ihp-sg13g2
export KLAYOUT_PATH="$HOME/.klayout:$PDK_ROOT/$PDK/libs.tech/klayout"
export KLAYOUT_HOME=$HOME/.klayout</code></pre>
<p>Compile the Verilog-A models once. <code>openvaf</code> produces OSDI files for ngspice and <code>adms</code> produces plugins for Xyce:</p>
<pre><code>cd $PDK_ROOT/$PDK/libs.tech/verilog-a
source openvaf-compile-va.sh
source adms-compile-va.sh</code></pre>
<p>If you would rather not install every tool one by one, there are container images that package the open-source IC tools; for a first try that is often the fastest route.</p>
<h2 id="ilk-devre-en">First RF circuit: a single-stage cascode amplifier</h2>
<ol>
<li><b>Get to know the transistor.</b> For an npn13G2 HBT, plot f<sub>T</sub> versus collector current (AC simulation, the frequency where h21 crosses 0 dB). A current density a little below the f<sub>T</sub> peak is a good start.</li>
<li><b>Bias.</b> Feed the base from a current mirror and the collector through an RF choke inductor. The top transistor of the cascode shares the output voltage swing and helps stability.</li>
<li><b>Stability.</b> In S-parameter simulation sweep K and μ not only in band but from low frequency up to f<sub>max</sub>. A small series resistor or RC network at the input fixes most instabilities.</li>
<li><b>Matching.</b> Build L-networks at the input and output (the site's <a href="../araclar/smith/index.html">Smith chart tool</a> can find the values). At mm-wave, inductors are a few hundred pH and capacitors a few hundred fF.</li>
<li><b>Replace the passives with EM.</b> Swap ideal inductors and lines for S-parameter models from openEMS. Gain and match usually shift by a few dB here; that is normal and it is the real design.</li>
<li><b>Layout.</b> In KLayout place the HBT from the PDK cell, connect it along the shortest path and add GSG pads. Run DRC clean and confirm with LVS that it matches the schematic.</li>
<li><b>Post-layout simulation.</b> Add interconnect lines and pads to the model and re-simulate. If it misses the target, go back: usually the problem is a connection of a few picohenries.</li>
</ol>
<h2 id="tuzaklar-en">Common traps</h2>
<ul>
<li><b>Pads are part of the circuit.</b> Above 50 GHz the capacitance of a GSG pad can break the match on its own; put it in the model from the start.</li>
<li><b>An EM model must be passive.</b> A non-passive S-parameter file misleads stability analysis; check passivity.</li>
<li><b>Two simulators, two readings of a model.</b> ngspice and Xyce can interpret flags in the same model card differently; align them when comparing.</li>
<li><b>Density rules.</b> The last DRC error left is usually metal density; fill goes in at the end, but carefully near RF lines.</li>
</ul>
<p>Details of the projects I built with this flow: <a href="../projeler/pa24.html">PA24</a>, <a href="../projeler/dsa50.html">DSA50</a>, <a href="../projeler/spdt165.html">SPDT165</a>. For the general lessons: <a href="acik-pdk-mm-dalga.html">mm-wave IC design with an open PDK</a>.</p>
"""

POSTS2 = [
    dict(url="blog/acik-pdk-baslangic.html",
         title=("Açık PDK'ya başlangıç: IHP SG13G2 ile ilk RF devresi", "Getting started with an open PDK: a first RF circuit in IHP SG13G2"),
         read=("8 dk okuma", "8 min read"),
         lead=("RF bilen ama çip tasarlamamış biri için: SG13G2'yi kurmak, araç setini hazırlamak ve ilk kaskod yükselteci şematikten layout'a götürmek, adım adım.",
               "For someone who knows RF but has never designed a chip: installing SG13G2, setting up the tools and taking a first cascode amplifier from schematic to layout, step by step."),
         tags=("open-pdk", "rfic", "guide"),
         toc_tr=[("neden", "Neden SG13G2?"), ("araclar", "Araç seti"), ("kurulum", "Kurulum"), ("ilk-devre", "İlk RF devresi"), ("tuzaklar", "Tuzaklar")],
         toc_en=[("neden-en", "Why SG13G2?"), ("araclar-en", "Tool set"), ("kurulum-en", "Installation"), ("ilk-devre-en", "First RF circuit"), ("tuzaklar-en", "Traps")],
         tr=PDK_TR, en=PDK_EN),
    dict(url="blog/guc-sensoru-belirsizligi.html",
         title=("Tezgâhtan üretime 3: güç sensörü ölçüm belirsizliği", "From bench to production 3: power-sensor measurement uncertainty"),
         read=("6 dk okuma", "6 min read"),
         lead=("Güç ölçerdeki tek sayının ± kısmı: uyumsuzluk belirsizliği, GUM ile bütçe kurmak ve RSS ile en kötü durum arasındaki fark.",
               "The ± part of the single number on a power meter: mismatch uncertainty, building a budget with GUM, and RSS versus worst case."),
         tags=("measurement", "power-meter", "uncertainty"),
         toc_tr=[("uyumsuzluk", "Uyumsuzluk"), ("butce", "Bütçe"), ("pratik", "Pratik")],
         toc_en=[("uyumsuzluk-en", "Mismatch"), ("butce-en", "Budget"), ("pratik-en", "In practice")],
         tr=PS_TR, en=PS_EN),
    dict(url="blog/y-faktor-gurultu-figuru.html",
         title=("Tezgâhtan üretime 2: Y-faktör yöntemiyle gürültü figürü", "From bench to production 2: noise figure with the Y-factor method"),
         read=("6 dk okuma", "6 min read"),
         lead=("ENR, Y oranı, ikinci kat düzeltmesi ve NF ölçümünü sessizce bozan hatalar; örnek bir hesapla.",
               "ENR, the Y ratio, second-stage correction and the errors that quietly ruin an NF measurement, with a worked example."),
         tags=("measurement", "noise-figure", "lna"),
         toc_tr=[("fikir", "Fikir"), ("ornek", "Örnek hesap"), ("hatalar", "Belirsizlik"), ("pratik", "Pratik")],
         toc_en=[("fikir-en", "The idea"), ("ornek-en", "Worked example"), ("hatalar-en", "Uncertainty"), ("pratik-en", "In practice")],
         tr=NF_TR, en=NF_EN),
    dict(url="blog/vna-kalibrasyonu.html",
         title=("Tezgâhtan üretime 1: VNA kalibrasyonu", "From bench to production 1: VNA calibration"),
         read=("6 dk okuma", "6 min read"),
         lead=("Hata modeli, SOLT ile TRL arasındaki seçim, artık hataların ölçüme etkisi ve kalibrasyonu kapatmadan önceki kontrol listesi.",
               "The error model, choosing between SOLT and TRL, how residual errors affect a measurement, and the checklist before closing a calibration."),
         tags=("measurement", "vna", "calibration"),
         toc_tr=[("model", "Hata modeli"), ("secim", "SOLT mu, TRL mi?"), ("artik", "Artık hatalar"), ("pratik", "Kontrol listesi")],
         toc_en=[("model-en", "Error model"), ("secim-en", "SOLT or TRL?"), ("artik-en", "Residual errors"), ("pratik-en", "Checklist")],
         tr=VNA_TR, en=VNA_EN),
]
