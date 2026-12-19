"""Blog yazıları (TR/EN). build.py tarafından okunur.

Kural: sayılar yalnız kaynaktan; benzetim ve ölçüm her yerde ayrı yazılır.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATE = ("14 Aralık 2026", "14 December 2026")

# ------------------------------------------------------------------ Wilkinson
WPD_TR = r"""<p>Yüksek lisans tezimde X-bant (8–12 GHz) için filtreli bir Wilkinson güç bölücü tasarladım, ürettim ve 32 GHz'e kadar ölçtüm. Bu yazı tasarımın mantığını ve ölçümün bana öğrettiklerini özetliyor.</p>
<h2 id="sorun">Sorun: Wilkinson ikinci harmoniği görmez</h2>
<p>Klasik Wilkinson bölücünün çeyrek dalga kolları \(2f_0\)'da yarım dalga olur. Bölücü ikinci harmoniğe karşı şeffaflaşır, izolasyonu sağlayan tek mod dengesi de bozulur. Doyuma yakın sürülen bir GaN güç yükseltecinin ürettiği \(2f_0\) ve \(3f_0\) bileşenleri, 10 GHz merkez frekansında 20 ve 30 GHz civarına düşer. Olağan çözüm her çıkışa ayrı bir filtre koymaktır; bu da alan, ağırlık ve kayıp demektir. Kayıp LNA önündeyse doğrudan gürültü figürüne eklenir, PA arkasındaysa verimi düşürür.</p>
<h2 id="yapi">Yapı: üç mekanizma tek katmanda</h2>
<ul>
<li><b>İki kademeli binom transformatör.</b> Çift mod analizinde her yarı devre, 50 Ω port ile 100 Ω arasında iki kademeli bir çeyrek dalga transformatöre indirgenir. Kademeler 59.4 Ω ve 84.1 Ω; izolasyon dirençleri 141 Ω ve 100 Ω. İki kademe, tek kademeli bölücünün veremeyeceği %40 bağıl bant genişliğini sağlıyor.</li>
<li><b>Topraklı kısa devre saplamalar.</b> Giriş hattının iki yanındaki çeyrek dalga kısa devre saplamalar \(f_0\)'da açık devre gibi davranır, bandın altında enerjiyi toprağa çeker ve alt bant kenarını belirler. \(2f_0\)'da yarım dalga oldukları için kısa devreyi ana hatta taşır ve 20 GHz'te kendiliğinden bir iletim sıfırı üretirler.</li>
<li><b>Çiftler hâlinde açık saplamalar.</b> Her kolda dört açık saplama, 20/23 GHz ve 29/33 GHz'e iletim sıfırı koyar. Her saplama bağlandığı hattın empedansında (84.1, 59.4 ve 50 Ω) boyutlandı; böylece süzme işlevi ana yola genişlik basamağı eklemiyor. Toprak düzlemi kesintisiz, DGS yok.</li>
</ul>
<p>Açık saplamanın sıfır frekansı, çeyrek dalga olduğu frekanstır:</p>
$$L = \frac{c}{4 f_n \sqrt{\varepsilon_{\mathrm{eff}}}}$$
<p>RO4350B üzerinde \(\varepsilon_{\mathrm{eff}} \approx 2.64\) ile 20 GHz için \(L \approx 2.31\) mm çıkıyor. Açık uç saçak kapasitesini telafi etmek için tam dalga optimizasyonunda bu saplama 2.20 mm'ye kısaltıldı.</p>
<h2 id="neden-cift">Neden tek saplama değil de çift?</h2>
<p>Harmonik başına tek saplama dar bir çentik verir; sıfır biraz kayınca derinlik çöker. 20–33 GHz'te saplamalar yalnız 1.4–2.3 mm uzunluğunda; dispersiyon, saçak alanı ve T-birleşim reaktansı sıfırları hedefin hissedilir bir yüzdesi kadar kaydırıyor. İki saplamayla bir harmonik bölgesini kuşatınca komşu sıfırlar birleşip sürekli bir söndürme bandı oluşturuyor ve kaymayı tolere ediyor.</p>
<h2 id="olcum">Ölçüm</h2>
<p>Prototip 0.508 mm RO4350B üzerinde CNC ile üretildi (50 × 30 mm) ve 0.5–32 GHz arasında VNA ile ölçüldü.</p>
<table><thead><tr><th>Büyüklük (ölçüm)</th><th>Değer</th></tr></thead><tbody>
<tr><td>Dönüş kaybı, tüm portlar, 8–12 GHz</td><td>&gt; 12.7 dB</td></tr>
<tr><td>İzolasyon, 8 → 12 GHz</td><td>12.9 → 19.7 dB</td></tr>
<tr><td>İletim |S21|, 8–11.5 GHz</td><td>−4.2 ± 0.25 dB</td></tr>
<tr><td>Söndürme, 20–23 GHz / 29–32 GHz</td><td>&gt; 34 dB / &gt; 31 dB</td></tr>
<tr><td>Söndürme, 20–30 GHz sürekli</td><td>&gt; 29.8 dB</td></tr>
<tr><td>Ölçülen sıfırların hedeften sapması</td><td>%1.4–3.9 aşağı</td></tr></tbody></table>
<h2 id="dersler">Ölçümün öğrettikleri</h2>
<ul>
<li><b>Sıfırlar hep aşağı kaydı.</b> Geçiş bandı yerinde kaldığı için asıl neden aşırı aşındırma değil; yüksek frekansta artan \(\varepsilon_{\mathrm{eff}}\), saçak alanı ve konnektör geçişleri birlikte etkiliyor. Çift saplama yerleşimi bu kaymayı boşluk açmadan yuttu.</li>
<li><b>İzolasyonu topoloji sınırlıyor.</b> Hedef 20 dB idi; 8 GHz'te 12.9 dB kaldı. İdeal hat ve dirençlerle devre benzetimi de aynı sınırı gösteriyordu: frekanstan bağımsız iki direnç, %40 bantta değişen tek mod admitansını izleyemiyor. Çözüm dağıtık bir izolasyon ağı.</li>
<li><b>Giriş uyumunu saplama yüklemesi bozuyor.</b> Binom sentez yüksüz yarı devreyi varsayıyor; saplamaların T-birleşime eklediği reaktans hesapta yok. Bir sonraki sürümde bu yükleme sentezin içine alınmalı.</li>
</ul>
<blockquote>Tezdeki tasarım ve ölçüm verileri, hazırlanmakta olan dergi makalesinin konusudur; yazı yalnız ana sonuçları özetliyor.</blockquote>"""

WPD_EN = r"""<p>For my MSc thesis I designed, built and measured, up to 32 GHz, a filtering Wilkinson power divider for X-band (8–12 GHz). This post summarises the design logic and what the measurement taught me.</p>
<h2 id="sorun-en">The problem: a Wilkinson cannot see the second harmonic</h2>
<p>The quarter-wave arms of a classic Wilkinson divider become half-wave lines at \(2f_0\). The divider turns transparent to the second harmonic and loses the odd-mode balance its isolation relies on. A GaN power amplifier driven near saturation puts its \(2f_0\) and \(3f_0\) products around 20 and 30 GHz for a 10 GHz centre. The usual fix is a separate filter on each output, which costs area, mass and loss: ahead of an LNA the loss adds straight to the noise figure, after a PA it lowers efficiency.</p>
<h2 id="yapi-en">Structure: three mechanisms in one layer</h2>
<ul>
<li><b>Two-section binomial transformer.</b> Under even-mode excitation each half-circuit reduces to a two-section quarter-wave transformer between the 50 Ω port and 100 Ω. The sections are 59.4 Ω and 84.1 Ω; the isolation resistors are 141 Ω and 100 Ω. Two sections give the 40 % fractional bandwidth a single section cannot.</li>
<li><b>Grounded short stubs.</b> Quarter-wave short stubs on both sides of the input feed look open at \(f_0\), shunt energy to ground below the band and set the lower band edge. At \(2f_0\) they are half-wave long, transfer the short to the main line and add an intrinsic transmission zero at 20 GHz.</li>
<li><b>Open stubs in pairs.</b> Four open stubs per arm place zeros at 20/23 GHz and 29/33 GHz. Each stub is sized at the impedance of the line it loads (84.1, 59.4 and 50 Ω), so filtering adds no width step to the through path. The ground plane is continuous, with no DGS.</li>
</ul>
<p>An open stub creates a zero where it is a quarter-wave long:</p>
$$L = \frac{c}{4 f_n \sqrt{\varepsilon_{\mathrm{eff}}}}$$
<p>On RO4350B with \(\varepsilon_{\mathrm{eff}} \approx 2.64\) this gives \(L \approx 2.31\) mm for 20 GHz. Full-wave optimisation shortened it to 2.20 mm to compensate the open-end fringing capacitance.</p>
<h2 id="neden-cift-en">Why pairs instead of one stub?</h2>
<p>One stub per harmonic gives a narrow notch whose depth collapses once the zero moves. Between 20 and 33 GHz the stubs are only 1.4–2.3 mm long, and dispersion, fringing and junction reactance shift the zeros by a noticeable fraction of the target. Bracketing each harmonic region with two stubs merges neighbouring zeros into a continuous stopband that tolerates the shift.</p>
<h2 id="olcum-en">Measurement</h2>
<p>The prototype was CNC-milled on 0.508 mm RO4350B (50 × 30 mm) and measured with a VNA from 0.5 to 32 GHz.</p>
<table><thead><tr><th>Quantity (measured)</th><th>Value</th></tr></thead><tbody>
<tr><td>Return loss, all ports, 8–12 GHz</td><td>&gt; 12.7 dB</td></tr>
<tr><td>Isolation, 8 → 12 GHz</td><td>12.9 → 19.7 dB</td></tr>
<tr><td>Transmission |S21|, 8–11.5 GHz</td><td>−4.2 ± 0.25 dB</td></tr>
<tr><td>Rejection, 20–23 GHz / 29–32 GHz</td><td>&gt; 34 dB / &gt; 31 dB</td></tr>
<tr><td>Rejection, continuous 20–30 GHz</td><td>&gt; 29.8 dB</td></tr>
<tr><td>Measured zeros vs target</td><td>1.4–3.9 % low</td></tr></tbody></table>
<h2 id="dersler-en">What the measurement taught me</h2>
<ul>
<li><b>The zeros always moved down.</b> The passband stayed in place, so over-etching is not the main cause; rising \(\varepsilon_{\mathrm{eff}}\) at high frequency, fringing and the connector launches act together. The paired layout absorbed the shift without opening a gap.</li>
<li><b>The topology limits isolation.</b> The target was 20 dB; at 8 GHz it stayed at 12.9 dB. A circuit simulation with ideal lines and resistors showed the same limit: two frequency-independent resistors cannot follow an odd-mode admittance that changes across a 40 % band. The fix is a distributed isolation network.</li>
<li><b>Stub loading spoils the input match.</b> The binomial synthesis assumes an unloaded half-circuit; the reactance the stubs add at the T-junction is not in it. The next version should fold that loading into the synthesis.</li>
</ul>
<blockquote>The thesis design and measurements are the subject of a journal paper in preparation; this post only summarises the main results.</blockquote>"""

# ------------------------------------------------------------------ Doherty
DOH_TR = r"""<p>RAST 2026'da sunduğumuz bildiri 3.3–3.8 GHz için yüksek verimli bir Doherty güç yükselteci üzerineydi. Bu yazıda bildirinin sayılarını tekrarlamak yerine, böyle bir tasarımda kararları belirleyen temel fikirleri anlatıyorum. Ölçüm sonuçları için bildirinin kendisine bakabilirsiniz.</p>
<h2 id="neden">Neden Doherty?</h2>
<p>OFDM gibi modern sinyallerin tepe/ortalama güç oranı (PAPR) yüksektir; yükselteç zamanının çoğunu doyumun birkaç dB altında geçirir. Tek bir sınıf-B katın verimi çıkış genliğiyle orantılı düşer:</p>
$$\eta_B = \frac{\pi}{4}\,v, \qquad P_{\mathrm{out}} \propto v^2$$
<p>6 dB geri çekilmede bu %39.3 eder. Doherty, ikinci bir yükselteçle (tepe kolu) ana kolun gördüğü yükü güç seviyesine göre değiştirerek verimi geri çekilmede de yüksek tutar.</p>
<h2 id="yuk">Yük modülasyonu</h2>
<p>Düşük güçte tepe kolu kapalıdır; ana kol, çeyrek dalga empedans dönüştürücü üzerinden \(2R_{\mathrm{opt}}\) görür ve gerilimi daha erken doyar. Giriş arttıkça tepe kolu açılır ve akım enjekte ederek ana kolun gördüğü yükü \(R_{\mathrm{opt}}\)'a çeker. İdeal, kayıpsız, simetrik bir Doherty'de verim:</p>
$$\eta = \begin{cases} \dfrac{\pi}{4}\,2v, & v \le 0.5 \\[2mm] \dfrac{\pi}{2}\,\dfrac{v^2}{3v-1}, & v > 0.5 \end{cases}$$
<figure>{SVG}<figcaption>Şekil 1. İdeal simetrik Doherty ile tek sınıf-B katın dren verimi (kayıpsız model, <code>_araclar/doherty_svg.py</code>). Doherty tepe noktasında ve 6 dB geri çekilmede %78.5'e ulaşır; aradaki en düşük değer yaklaşık −3.5 dB'de %69.8'dir.</figcaption></figure>
<table><thead><tr><th>Geri çekilme</th><th>Sınıf-B</th><th>İdeal Doherty</th></tr></thead><tbody>
<tr><td>0 dB</td><td>%78.5</td><td>%78.5</td></tr>
<tr><td>6 dB</td><td>%39.3</td><td>%78.5</td></tr>
<tr><td>9 dB</td><td>%27.9</td><td>%55.7</td></tr>
<tr><td>12 dB</td><td>%19.7</td><td>%39.5</td></tr></tbody></table>
<h2 id="bant">Bant genişliği neden zor?</h2>
<p>Yük modülasyonunu sağlayan çeyrek dalga dönüştürücü yalnız merkez frekansta tam 90°'dir. 3.3–3.8 GHz bandı, 3.55 GHz merkezine göre yaklaşık %14 bağıl bant genişliğidir; bant kenarlarında hattın elektriksel uzunluğu 83.7° ve 96.3°'ye kayar. Bu sapma, düşük güçte ana kolun gördüğü yükü \(2R_{\mathrm{opt}}\)'tan uzaklaştırır ve geri çekilme verimi bant kenarlarında düşer. Genişletmek için kullanılan yollar:</p>
<ul>
<li>Dönüştürücüyü transistörün çıkış parazitikleriyle birlikte tasarlamak (parazitikleri hattın parçası saymak),</li>
<li>Çok kademeli veya düşük empedans oranlı empedans dönüştürücüler,</li>
<li>Kapalı tepe kolunun ana düğümü yüklememesi için ofset hatları ile çıkış empedansını yüksek göstermek,</li>
<li>Kollar arasındaki fazı bant boyunca hizalamak için girişte faz telafisi.</li>
</ul>
<h2 id="pratik">Pratikte</h2>
<ul>
<li><b>Tepe kolu sınıf-C'dir.</b> Geç açılsın diye düşük öngerilimlenir; bu yüzden aynı boyutta transistörde tam akıma ulaşamaz. Asimetrik giriş bölücü veya daha büyük tepe transistörü bunu dengeler.</li>
<li><b>Kazanç düşüktür.</b> Girişteki 3 dB bölücü ve tepe kolunun düşük kazancı yüzünden Doherty kazancı tek bir sınıf-AB'den genelde birkaç dB azdır; sürücü katı buna göre seçilir.</li>
<li><b>Doğrusallık ayrı bir iştir.</b> Yük modülasyonu AM/AM ve AM/PM bozulması getirir; sistemde genellikle dijital ön bozma (DPD) ile birlikte kullanılır.</li>
</ul>
<blockquote>Şekil ve tablo ideal modeldir; gerçek bir tasarımda dren kayıpları, transistör diz gerilimi ve çıkış ağının kaybı verimi düşürür. Bunlar ancak transistör modeliyle benzetim ve ölçümle görülür.</blockquote>"""

DOH_EN = r"""<p>Our RAST 2026 paper presented a high-efficiency Doherty power amplifier for 3.3–3.8 GHz. Rather than repeat the paper's numbers, this post explains the ideas that drive the decisions in such a design. For the measured results, please see the paper itself.</p>
<h2 id="neden-en">Why Doherty?</h2>
<p>Modern signals such as OFDM have a high peak-to-average power ratio (PAPR), so the amplifier spends most of its time several dB below saturation. The efficiency of a single class-B stage drops in proportion to the output amplitude:</p>
$$\eta_B = \frac{\pi}{4}\,v, \qquad P_{\mathrm{out}} \propto v^2$$
<p>At 6 dB back-off this is 39.3 %. A Doherty uses a second amplifier (the peaking arm) to change the load the main arm sees with power level, keeping efficiency high in back-off too.</p>
<h2 id="yuk-en">Load modulation</h2>
<p>At low power the peaking arm is off; the main arm sees \(2R_{\mathrm{opt}}\) through a quarter-wave impedance inverter and its voltage saturates earlier. As the drive rises the peaking arm turns on and injects current, pulling the main arm's load down to \(R_{\mathrm{opt}}\). For an ideal, lossless, symmetric Doherty:</p>
$$\eta = \begin{cases} \dfrac{\pi}{4}\,2v, & v \le 0.5 \\[2mm] \dfrac{\pi}{2}\,\dfrac{v^2}{3v-1}, & v > 0.5 \end{cases}$$
<figure>{SVG}<figcaption>Figure 1. Drain efficiency of an ideal symmetric Doherty and a single class-B stage (lossless model, <code>_araclar/doherty_svg.py</code>). The Doherty reaches 78.5 % at peak and at 6 dB back-off; the lowest value between them is 69.8 % near −3.5 dB.</figcaption></figure>
<table><thead><tr><th>Back-off</th><th>Class B</th><th>Ideal Doherty</th></tr></thead><tbody>
<tr><td>0 dB</td><td>78.5 %</td><td>78.5 %</td></tr>
<tr><td>6 dB</td><td>39.3 %</td><td>78.5 %</td></tr>
<tr><td>9 dB</td><td>27.9 %</td><td>55.7 %</td></tr>
<tr><td>12 dB</td><td>19.7 %</td><td>39.5 %</td></tr></tbody></table>
<h2 id="bant-en">Why is bandwidth hard?</h2>
<p>The quarter-wave inverter that performs load modulation is exactly 90° only at the centre frequency. The 3.3–3.8 GHz band is about 14 % fractional bandwidth around 3.55 GHz; at the band edges the electrical length drifts to 83.7° and 96.3°. That error moves the main arm's low-power load away from \(2R_{\mathrm{opt}}\), and back-off efficiency drops at the band edges. Common ways to widen it:</p>
<ul>
<li>designing the inverter together with the transistor's output parasitics (treating them as part of the line),</li>
<li>multi-section or low-impedance-ratio inverters,</li>
<li>offset lines so the idle peaking arm looks like a high impedance and does not load the main node,</li>
<li>input phase compensation to keep the two arms aligned across the band.</li>
</ul>
<h2 id="pratik-en">In practice</h2>
<ul>
<li><b>The peaking arm runs in class C.</b> It is biased low so it turns on late, which means a same-size transistor cannot reach full current. An asymmetric input split or a larger peaking device compensates.</li>
<li><b>Gain is low.</b> The 3 dB input split and the peaking arm's low gain usually leave a Doherty a few dB below a single class-AB stage; the driver is chosen accordingly.</li>
<li><b>Linearity is a separate job.</b> Load modulation brings AM/AM and AM/PM distortion; in a system it is usually paired with digital predistortion (DPD).</li>
</ul>
<blockquote>The figure and table are the ideal model; in a real design drain losses, the transistor knee voltage and output-network loss reduce efficiency. Only simulation with a transistor model and measurement show those.</blockquote>"""

# ------------------------------------------------------------------ Harmonik enjeksiyon
HI_TR = r"""<p>HSPA24, 2.4 GHz'te çalışan 10 W sınıfı bir GaN güç yükselteci kartı. Fikir basit: ana yükseltecin dren gerilimini, dışarıdan doğru faz ve genlikte enjekte edilen ikinci harmonikle şekillendirip verimi artırmak. Bu yazı fikrin neden çalıştığını ve hesap defterinin neden düşündüğümüz kadar cömert olmadığını anlatıyor.</p>
<figure><img src="../assets/img/pcb-hspa24.webp" alt="HSPA24 kartının KiCad 3B görünümü" loading="lazy"><figcaption>Şekil 1. HSPA24, 120 × 80 mm RO4350B kart (KiCad 3B görünüm).</figcaption></figure>
<h2 id="neden">Verim nereye gidiyor?</h2>
<p>Bir transistörde kaybedilen güç, dren akımı ile dren geriliminin aynı anda sıfırdan farklı olduğu anlardan gelir. Sınıf-B'de akım yarım sinüstür ve gerilim saf sinüsse ideal verim \(\pi/4 \approx \%78.5\)'te kalır. Gerilim dalgasına uygun fazda harmonikler eklenirse, akımın aktığı aralıkta gerilim daha uzun süre düşük kalır, örtüşme azalır ve aynı besleme geriliminde temel bileşen genliği büyür. Sınıf-F ve ters sınıf-F bunu pasif harmonik sonlandırmalarla yapar.</p>
<h2 id="ab">Yükte toplama mı, drene enjeksiyon mu?</h2>
<p>İkinci harmoniği iki yerden verebilirsiniz. İdeal dalga şekilleriyle yaptığımız karşılaştırmada:</p>
<ul>
<li><b>A, yükte toplama:</b> \(2f_0\) gücü çıkışta toplanır. Ana kolun dalga şeklini değiştirmediği için verimi artırmıyor.</li>
<li><b>B, drene enjeksiyon:</b> \(2f_0\), frekans katlayıcılı bir yardımcı koldan ana transistörün drenine verilir. İdeal hesapta, yardımcı kolun verimi %50 varsayılırsa ve yardımcı kolun DC'si dahil edilirse sistem dren verimi %86 (diz oranı k = 0) ve %79 (k = 0.1) oluyor; tek başına sınıf-B'de bu değerler %78.5 ve %70.7. En iyi nokta \(V_2/V_1 \approx 0.28\), düz tabanlı dren gerilimi.</li>
</ul>
<p>Bu yüzden B seçildi: ana kol bir diplexer üzerinden \(f_0\)'ı yüke, \(2f_0\)'ı kendi drenine görüyor.</p>
<h2 id="defter">Hesap defteri: yardımcı kolun DC'si</h2>
<p>Sistem verimi yalnız ana kolu değil, her iki kolun DC gücünü de saymak zorunda:</p>
$$\mathrm{PAE}_{\mathrm{sis}} = \frac{P_{\mathrm{out}} - P_{\mathrm{in}}}{P_{\mathrm{DC,ana}} + P_{\mathrm{DC,yard}}}$$
<p>Şartnamedeki %65 PAE hedefi, yardımcı kolun DC'si dahil edildiğinde ana kolun dren veriminin %73–77 olmasını gerektiriyordu (el hesabı). Frekans katlayıcı tek başına negatif dönüşüm kazancı verdiği için yardımcı kola +7…+9 dB'lik bir sürücü gerekti ve yardımcı kolun kendi verimi %14–23 aralığında kaldı. İdeal modelde B'nin işe yaraması için yardımcı kol veriminin %30–35'in üstünde olması gerekiyordu; %20'de enjeksiyon hiç yarar sağlamıyor. Asıl soru şuydu: enjekte edilen harmoniğin ana kolda kazandırdığı verim, yardımcı kolun yaktığı DC'yi geçiyor mu?</p>
<h2 id="sonuc">Sonuç: model düzeltmeli karşılaştırma</h2>
<p>Açık kaynak ASM-HEMT modeliyle (ngspice) yapılan ve modelin datasheet'e göre iyimserliği için düzeltilen benzetimde dört seçeneği yan yana koyduk:</p>
<table><thead><tr><th>Ana kol \(2f_0\) sonlandırması</th><th>PAE (benzetim, düzeltilmiş)</th></tr></thead><tbody>
<tr><td>Pasif reaktif \(2f_0\) sonlandırma</td><td>%63.5</td></tr>
<tr><td>B: drene aktif enjeksiyon</td><td>%62.1</td></tr>
<tr><td>\(2f_0\) kısa devre</td><td>%56.9</td></tr>
<tr><td>A: yükte toplama</td><td>%51.7</td></tr></tbody></table>
<p>Tablonun söylediği açık: doğru seçilmiş pasif bir harmonik sonlandırma, aktif enjeksiyonla aynı verimi yardımcı kol olmadan veriyor. Aktif enjeksiyonun asıl değeri, harmonik faz ve genliğini çalışma sırasında ayarlayabilmek; bu da bant genişliği veya sıcaklık değişimine karşı bir esneklik. Kart, ana kol tam devre benzetiminde 40–41 dBm çıkış, ≤ −53 dBc harmonik ve 10 MHz–18 GHz koşulsuz kararlılıkla üretime hazırlandı; verim iddiası ölçümle doğrulanacak.</p>
<blockquote>Tüm sayılar benzetim ve el hesabıdır. GaN modeli datasheet'e göre iyimser olduğu için dren verimine −9 puan, kazanca −3 dB düzeltme payı uygulandı.</blockquote>"""

HI_EN = r"""<p>HSPA24 is a 10 W class GaN power amplifier board at 2.4 GHz. The idea is simple: shape the main amplifier's drain voltage with a second harmonic injected from outside, at the right phase and amplitude, and raise efficiency. This post explains why the idea works and why the accounting is less generous than it first looks.</p>
<figure><img src="../assets/img/pcb-hspa24.webp" alt="KiCad 3D view of the HSPA24 board" loading="lazy"><figcaption>Figure 1. HSPA24, 120 × 80 mm RO4350B board (KiCad 3D view).</figcaption></figure>
<h2 id="neden-en">Where does efficiency go?</h2>
<p>Power lost in a transistor comes from the moments when drain current and drain voltage are both non-zero. In class B the current is a half-sine, and with a pure sinusoidal voltage the ideal efficiency stops at \(\pi/4 \approx 78.5\,\%\). Adding harmonics to the voltage at the right phase keeps the voltage low for longer while current flows, cuts the overlap and increases the fundamental amplitude for the same supply. Class F and inverse class F do this with passive harmonic terminations.</p>
<h2 id="ab-en">Combine at the load, or inject into the drain?</h2>
<p>The second harmonic can be applied in two places. Comparing ideal waveforms:</p>
<ul>
<li><b>A, combining at the load:</b> the \(2f_0\) power is summed at the output. It does not change the main arm's waveform, so it does not raise efficiency.</li>
<li><b>B, drain injection:</b> \(2f_0\) from a frequency-doubler auxiliary arm is fed into the main transistor's drain. In the ideal calculation, assuming 50 % auxiliary-arm efficiency and counting its DC, system drain efficiency reaches 86 % (knee ratio k = 0) and 79 % (k = 0.1), against 78.5 % and 70.7 % for plain class B. The optimum is \(V_2/V_1 \approx 0.28\), a flat-bottomed drain voltage.</li>
</ul>
<p>So B was chosen: through a diplexer the main arm delivers \(f_0\) to the load and sees \(2f_0\) at its own drain.</p>
<h2 id="defter-en">The accounting: auxiliary DC power</h2>
<p>System efficiency has to count the DC power of both arms, not just the main one:</p>
$$\mathrm{PAE}_{\mathrm{sys}} = \frac{P_{\mathrm{out}} - P_{\mathrm{in}}}{P_{\mathrm{DC,main}} + P_{\mathrm{DC,aux}}}$$
<p>With the auxiliary DC included, the 65 % PAE target in the specification required a main-arm drain efficiency of 73–77 % (hand calculation). A frequency doubler alone has negative conversion gain, so the auxiliary arm needed a +7…+9 dB driver, and its own efficiency stayed at 14–23 %. In the ideal model B only pays off if the auxiliary arm is more than 30–35 % efficient; at 20 % injection brings no benefit at all. The real question became: does the efficiency the injected harmonic buys in the main arm exceed the DC the auxiliary arm burns?</p>
<h2 id="sonuc-en">Result: a model-corrected comparison</h2>
<p>Using the open-source ASM-HEMT model in ngspice, corrected for the model's optimism against the datasheet, we compared four options side by side:</p>
<table><thead><tr><th>Main-arm \(2f_0\) termination</th><th>PAE (simulation, corrected)</th></tr></thead><tbody>
<tr><td>Passive reactive \(2f_0\) termination</td><td>63.5 %</td></tr>
<tr><td>B: active drain injection</td><td>62.1 %</td></tr>
<tr><td>\(2f_0\) short</td><td>56.9 %</td></tr>
<tr><td>A: combining at the load</td><td>51.7 %</td></tr></tbody></table>
<p>The table is clear: a well-chosen passive harmonic termination gives the same efficiency as active injection without an auxiliary arm. The real value of active injection is that harmonic phase and amplitude can be tuned in operation, which buys flexibility against bandwidth or temperature changes. In full-circuit simulation of the main arm the board reaches 40–41 dBm output, ≤ −53 dBc harmonics and unconditional stability from 10 MHz to 18 GHz, and it is ready for fabrication; the efficiency claim will be checked by measurement.</p>
<blockquote>All numbers are simulation and hand calculation. Because the GaN model is optimistic against the datasheet, corrections of −9 points on drain efficiency and −3 dB on gain were applied.</blockquote>"""

# ------------------------------------------------------------------ Açık PDK
PDK_TR = r"""<p>Son bir yılda dört mm-dalga ve RF IC bloğunu yalnız açık araçlarla, IHP'nin açık SG13G2 SiGe BiCMOS PDK'sıyla tasarladım: 24 GHz güç yükselteci, DC–50 GHz dijital adımlı zayıflatıcı, 165 GHz SPDT anahtar ve 24–44 GHz I/Q upconverter. Ticari ADS/Cadence/Momentum yok; ngspice, Xyce, openEMS ve KLayout var. Bu yazı o akıştan çıkardığım notlar.</p>
<figure><img src="../assets/img/pa24-layout.webp" alt="PA24 layout: tek hücre ve 4-yollu PA" loading="lazy"><figcaption>Şekil 1. PA24 layout: (a) tek hücre, (b) toplu elemanlı Wilkinson ağıyla 4-yollu birleştirilmiş PA.</figcaption></figure>
<h2 id="akis">Akış</h2>
<table><thead><tr><th>Adım</th><th>Araç</th></tr></thead><tbody>
<tr><td>Şematik ve DC/AC/geçici benzetim</td><td>ngspice (PDK'nın HBT modelleriyle)</td></tr>
<tr><td>Harmonik denge, bağımsız doğrulama</td><td>Xyce</td></tr>
<tr><td>Pasif yapılar: endüktör, hat, ped</td><td>openEMS (FDTD)</td></tr>
<tr><td>Layout, DRC, LVS</td><td>KLayout</td></tr>
<tr><td>Son işleme, S-parametre, grafik</td><td>Python (scikit-rf, numpy)</td></tr></tbody></table>
<h2 id="ders1">1. Her pasif yapıyı EM'e sokun, pedler dahil</h2>
<p>mm-dalgada endüktör ve birleştirici kaybı ve pedlerin parazitik kapasitesi bloğun performansını belirler. DSA50'de pedler dahil EM-kalibreli modelle 50 GHz'te referans kayıp 6.0 dB, RMS genlik hatası 0.35 dB ve RMS faz hatası 5.3° çıktı. Pedsiz bir şematik bu sayıları göstermez.</p>
<h2 id="ders2">2. Teknoloji değişince hedef de değişir</h2>
<p>PA24, lisans tezimdeki 0.25 µm GaAs pHEMT güç yükseltecinin SiGe HBT'ye taşınması. GaAs tasarım (AWR benzetimi) 8.1 dB kazanç, 24.8 dBm P1dB ve %37.3 PAE veriyordu. SG13G2'de EM'li benzetim 10.4 dB kazanç, 22.2 dBm OP1dB, 25.0 dBm Psat ve %19.0 PAE verdi. Fark tasarım hatası değil, teknoloji farkı: HBT'nin düşük kırılma gerilimi kat başına çıkış gücünü sınırlar; gücü dört hücreyi toplu elemanlı bir Wilkinson ağıyla birleştirerek toplamak gerekir, birleştirici kaybı da PAE'den yer.</p>
<h2 id="ders3">3. Sonucu iki bağımsız çözücüyle sağlayın</h2>
<p>Açık araçlarda "simülatör doğru mu?" sorusunu siz yanıtlarsınız. PA24'te ngspice geçici analiz sonucunu Xyce harmonik dengeyle karşılaştırdım; fark ≤ 0.03 dB kaldı. SPDT165'te önce HBT'yi karakterize edip yayımlanmış makaleyle karşılaştırdım: Ron 3.45 Ω / Coff 32.9 fF, makalede 3.47 Ω / 32.7 fF.</p>
<h2 id="ders4">4. Yeniden üretmek en iyi öğretmen</h2>
<p>SPDT165, yayımlanmış bir 140–200 GHz anahtarı ticari akış yerine açık akışla yeniden kurma denemesi. openEMS'te 9 portlu pasif ağ (5.45 M hücre) 165 GHz'te −2.09 dB S21 verdi; makalede yaklaşık −2.3 dB. Farkların kaynağını duyarlılık analiziyle tek tek ayırmak, kendi tasarımına geçmeden önce akışa güven kazandırıyor.</p>
<h2 id="ders5">5. Geçişleri de tasarlayın</h2>
<p>Bir dijital adımlı zayıflatıcıda bitler değişirken kısa süreli kazanç sıçramaları (glitch) olur. DSA50'de gecikme zinciri ve ölçekli kapı direnciyle bu sıçrama +8.9 dB'den ≤ +0.34 dB'e indi. Statik S-parametreler bunu göstermez; geçici benzetim gerekir.</p>
<h2 id="sinirlar">Sınırlar</h2>
<ul>
<li>FDTD büyük ve ince yapılarda yavaş; ağ yoğunluğu ve port tanımı için yakınsama testi şart.</li>
<li>Yoğunluk dolgusu (fill) gibi son adımlar açık akışta hâlâ elle uğraştırıyor; PA24 DRC temiz, yoğunluk dolgusu hariç.</li>
<li>Sonuçların hepsi benzetim; ölçüm, üretim (MPW) sonrasına kalıyor.</li>
</ul>
<blockquote>Ayrıntılı sayılar ve görseller <a href="../projeler/index.html#rfic">Projeler</a> sayfasında.</blockquote>"""

PDK_EN = r"""<p>Over the last year I designed four mm-wave and RF IC blocks with open tools only, using IHP's open SG13G2 SiGe BiCMOS PDK: a 24 GHz power amplifier, a DC–50 GHz digital step attenuator, a 165 GHz SPDT switch and a 24–44 GHz I/Q upconverter. No commercial ADS, Cadence or Momentum; just ngspice, Xyce, openEMS and KLayout. These are my notes from that flow.</p>
<figure><img src="../assets/img/pa24-layout.webp" alt="PA24 layout: single cell and four-way PA" loading="lazy"><figcaption>Figure 1. PA24 layout: (a) single cell, (b) four-way PA combined with a lumped Wilkinson network.</figcaption></figure>
<h2 id="akis-en">The flow</h2>
<table><thead><tr><th>Step</th><th>Tool</th></tr></thead><tbody>
<tr><td>Schematic and DC/AC/transient simulation</td><td>ngspice (with the PDK's HBT models)</td></tr>
<tr><td>Harmonic balance, independent check</td><td>Xyce</td></tr>
<tr><td>Passives: inductors, lines, pads</td><td>openEMS (FDTD)</td></tr>
<tr><td>Layout, DRC, LVS</td><td>KLayout</td></tr>
<tr><td>Post-processing, S-parameters, plots</td><td>Python (scikit-rf, numpy)</td></tr></tbody></table>
<h2 id="ders1-en">1. Put every passive through EM, pads included</h2>
<p>At mm-wave, inductor and combiner loss and pad parasitic capacitance set the block's performance. For DSA50 the EM-calibrated model with pads gave a 6.0 dB reference loss at 50 GHz, 0.35 dB RMS amplitude error and 5.3° RMS phase error. A schematic without pads does not show these numbers.</p>
<h2 id="ders2-en">2. A new technology means a new target</h2>
<p>PA24 ports the 0.25 µm GaAs pHEMT power amplifier from my BSc thesis to SiGe HBTs. The GaAs design (AWR simulation) gave 8.1 dB gain, 24.8 dBm P1dB and 37.3 % PAE. In SG13G2 the EM-backed simulation gave 10.4 dB gain, 22.2 dBm OP1dB, 25.0 dBm Psat and 19.0 % PAE. The gap is technology, not a design mistake: the HBT's low breakdown voltage limits output power per stage, so power has to be combined from four cells through a lumped Wilkinson network, and combiner loss eats into PAE.</p>
<h2 id="ders3-en">3. Check results with two independent solvers</h2>
<p>With open tools, you answer "is the simulator right?" yourself. For PA24 I compared the ngspice transient result with Xyce harmonic balance; they agreed within 0.03 dB. For SPDT165 I first characterised the HBT against the published paper: Ron 3.45 Ω / Coff 32.9 fF versus 3.47 Ω / 32.7 fF in the paper.</p>
<h2 id="ders4-en">4. Reproducing is the best teacher</h2>
<p>SPDT165 rebuilds a published 140–200 GHz switch with an open flow instead of a commercial one. The 9-port passive network in openEMS (5.45 M cells) gave −2.09 dB S21 at 165 GHz against about −2.3 dB in the paper. Separating the causes of each gap with a sensitivity analysis builds trust in the flow before moving on to your own design.</p>
<h2 id="ders5-en">5. Design the transitions too</h2>
<p>A digital step attenuator shows short gain spikes (glitches) while bits change. In DSA50 a delay chain and scaled gate resistance brought the spike down from +8.9 dB to ≤ +0.34 dB. Static S-parameters do not show this; it takes transient simulation.</p>
<h2 id="sinirlar-en">Limits</h2>
<ul>
<li>FDTD is slow for large, fine structures; convergence tests on mesh density and port definition are a must.</li>
<li>Final steps such as density fill still take manual effort in an open flow; PA24 is DRC clean except density fill.</li>
<li>All results are simulation; measurement waits for fabrication (MPW).</li>
</ul>
<blockquote>Detailed numbers and images are on the <a href="../projeler/index.html#rfic">Projects</a> page.</blockquote>"""


def _svg(name, tr_label=None, en_label=None):
    return (ROOT / "assets" / name).read_text()


_doh = _svg("doherty-verim.svg")
_doh_en = (_doh.replace('aria-label="İdeal Doherty ve sınıf-B verimi, çıkış geri çekilmesine göre"',
                        'aria-label="Ideal Doherty and class-B efficiency versus output back-off"')
           .replace("Çıkış geri çekilmesi (dB)", "Output back-off (dB)")
           .replace("Dren verimi (%)", "Drain efficiency (%)")
           .replace("Sınıf-B", "Class B"))

POSTS = [
    dict(url="blog/acik-pdk-mm-dalga.html",
         title=("Açık PDK ile mm-dalga IC tasarımı: dört bloktan notlar", "mm-wave IC design with an open PDK: notes from four blocks"),
         read=("7 dk okuma", "7 min read"),
         lead=("IHP SG13G2 ve yalnız açık araçlarla (ngspice, Xyce, openEMS, KLayout) 24 GHz PA, 50 GHz zayıflatıcı, 165 GHz anahtar ve upconverter tasarlarken öğrendiklerim.",
               "What I learned designing a 24 GHz PA, a 50 GHz attenuator, a 165 GHz switch and an upconverter with IHP SG13G2 and open tools only (ngspice, Xyce, openEMS, KLayout)."),
         tags=("open-pdk", "rfic", "mm-wave"),
         toc_tr=[("akis", "Akış"), ("ders1", "EM ve pedler"), ("ders2", "Teknoloji ve hedef"), ("ders3", "İki çözücü"), ("ders4", "Yeniden üretmek"), ("ders5", "Geçişler"), ("sinirlar", "Sınırlar")],
         toc_en=[("akis-en", "The flow"), ("ders1-en", "EM and pads"), ("ders2-en", "Technology and target"), ("ders3-en", "Two solvers"), ("ders4-en", "Reproducing"), ("ders5-en", "Transitions"), ("sinirlar-en", "Limits")],
         tr=PDK_TR, en=PDK_EN),
    dict(url="blog/harmonik-enjeksiyon-verim.html",
         title=("Harmonik enjeksiyonla PA verimi: fikir ve hesap defteri", "PA efficiency with harmonic injection: the idea and the accounting"),
         read=("6 dk okuma", "6 min read"),
         lead=("Drene enjekte edilen ikinci harmonik GaN PA'nın verimini neden artırır, yardımcı kolun DC'si sayılınca geriye ne kalır? HSPA24 tasarımından bir karşılaştırma.",
               "Why does a second harmonic injected into the drain raise a GaN PA's efficiency, and what is left once the auxiliary arm's DC is counted? A comparison from the HSPA24 design."),
         tags=("power-amplifier", "gan", "harmonic-injection"),
         toc_tr=[("neden", "Verim nereye gidiyor?"), ("ab", "Yükte mi, drende mi?"), ("defter", "Hesap defteri"), ("sonuc", "Sonuç")],
         toc_en=[("neden-en", "Where does efficiency go?"), ("ab-en", "Load or drain?"), ("defter-en", "The accounting"), ("sonuc-en", "Result")],
         tr=HI_TR, en=HI_EN),
    dict(url="blog/doherty-pa-temelleri.html",
         title=("3.3–3.8 GHz Doherty PA: yük modülasyonu ve bant genişliği", "A 3.3–3.8 GHz Doherty PA: load modulation and bandwidth"),
         read=("6 dk okuma", "6 min read"),
         lead=("RAST 2026 bildirimizin arkasındaki temel fikirler: Doherty neden geri çekilmede verimli kalır, %14 bant genişliğinde çeyrek dalga dönüştürücü neden zorlanır?",
               "The ideas behind our RAST 2026 paper: why a Doherty stays efficient in back-off, and why the quarter-wave inverter struggles over a 14 % bandwidth."),
         tags=("doherty", "power-amplifier", "sub-6ghz"),
         toc_tr=[("neden", "Neden Doherty?"), ("yuk", "Yük modülasyonu"), ("bant", "Bant genişliği"), ("pratik", "Pratikte")],
         toc_en=[("neden-en", "Why Doherty?"), ("yuk-en", "Load modulation"), ("bant-en", "Bandwidth"), ("pratik-en", "In practice")],
         tr=DOH_TR.replace("{SVG}", _doh), en=DOH_EN.replace("{SVG}", _doh_en)),
    dict(url="blog/x-bant-filtreli-wilkinson.html",
         title=("X-bant filtreli Wilkinson bölücü: harmonikleri bölücünün içinde bastırmak", "An X-band filtering Wilkinson divider: suppressing harmonics inside the divider"),
         read=("7 dk okuma", "7 min read"),
         lead=("Yüksek lisans tezim: 8–12 GHz iki kademeli Wilkinson bölücüye, tek katmanda ve DGS kullanmadan ikinci ve üçüncü harmonik bastırma eklemek. Tasarım, ölçüm ve dersler.",
               "My MSc thesis: adding second- and third-harmonic suppression to an 8–12 GHz two-section Wilkinson divider in one layer, without DGS. Design, measurement and lessons."),
         tags=("wilkinson", "x-band", "filter"),
         toc_tr=[("sorun", "Sorun"), ("yapi", "Yapı"), ("neden-cift", "Neden çift saplama?"), ("olcum", "Ölçüm"), ("dersler", "Dersler")],
         toc_en=[("sorun-en", "The problem"), ("yapi-en", "Structure"), ("neden-cift-en", "Why pairs?"), ("olcum-en", "Measurement"), ("dersler-en", "Lessons")],
         tr=WPD_TR, en=WPD_EN),
]
for p in POSTS:
    p["date"] = DATE

from yazilar2 import POSTS2  # noqa: E402
for p in POSTS2:
    p["date"] = DATE
POSTS = POSTS2 + POSTS

from yazilar3 import POSTS3
POSTS = POSTS3 + POSTS
