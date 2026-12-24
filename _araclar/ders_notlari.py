"""Ders notları bölümünü üretir (build.py sonunda çağrılır).

Kaynak: _araclar/ders_notlari/<ders>/videolar.tsv (video_id, kod, İngilizce başlık)
ve her ders için <kod>.md. .md dosyası ilk satırlarda "anahtar: değer" başlıkları,
boş satırdan sonra Markdown gövde içerir. Matematik: satır içi \\( \\), blok $$ $$.
Notlar yalnız Türkçe yazılır; sayfa iskeleti iki dilli.
"""
import html
import pathlib
import re

import markdown

SRC = pathlib.Path(__file__).resolve().parent / "ders_notlari"

COURSES = [
    dict(
        slug="razavi",
        title=("Razavi · Elektronik 1 ve 2", "Razavi · Electronics 1 & 2"),
        lead=("Behzad Razavi'nin (UCLA) temel elektronik derslerinden ders ders çalışma notları: yarıiletkenler, diyot, BJT, MOSFET, kuvvetlendirici katları, akım aynaları, fark kuvvetlendiricisi, frekans cevabı, geri besleme ve kararlılık.",
              "Lecture-by-lecture study notes from Behzad Razavi's (UCLA) fundamentals of electronics courses: semiconductors, diodes, BJTs, MOSFETs, amplifier stages, current mirrors, differential pairs, frequency response, feedback and stability."),
        playlist="https://www.youtube.com/playlist?list=PLyYrySVqmyVPzvVlPW-TTzHhNWg1J_0LU",
        parts={"E1": ("Elektronik 1", "Electronics 1"), "E2": ("Elektronik 2", "Electronics 2")},
    ),
    dict(
        slug="rfic",
        title=("Chatterjee · CMOS RF Entegre Devreler", "Chatterjee · CMOS RF Integrated Circuits"),
        lead=("Dr. Shouribrata Chatterjee'nin (IIT Delhi, NPTEL) RF entegre devreler dersinden ders ders çalışma notları: alıcı-verici mimarileri, yansıma ve uydurma, RLC tankları, çip üstü pasifler, iletim hatları, MOS kapasiteleri, bant genişliği, gürültü ve LNA, mikser, osilatör ve faz gürültüsü, PLL ve frekans sentezi, güç kuvvetlendiricileri.",
              "Lecture-by-lecture study notes from Dr. Shouribrata Chatterjee's (IIT Delhi, NPTEL) RF integrated circuits course: transceiver architectures, reflection and matching, RLC tanks, on-chip passives, transmission lines, MOS capacitances, bandwidth, noise and LNAs, mixers, oscillators and phase noise, PLLs and frequency synthesis, power amplifiers."),
        playlist="https://www.youtube.com/playlist?list=PLbMVogVj5nJQdGDSx243YPnNeLMBrhNE8",
        parts={"RF": ("CMOS RF entegre devreler", "CMOS RF integrated circuits")},
        credit=("Bu notlar Dr. Shouribrata Chatterjee'nin (IIT Delhi) NPTEL kapsamında YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Dr. Shouribrata Chatterjee's (IIT Delhi) NPTEL lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video."),
    ),
    dict(
        slug="mikrodalga",
        title=("Rumpf · Mikrodalga Mühendisliği", "Rumpf · Microwave Engineering"),
        lead=("Prof. Raymond C. Rumpf'un (UTEP, EMPossible) mikrodalga mühendisliği dersinden ders ders çalışma notları: elektromanyetik temeller, iletim hatları ve sayısal analizi, Smith abağı, dalga kılavuzları, ağ parametreleri ve S-matrisi, rezonatörler, güç bölücüler ve yönlü kuplörler, anten ve telsiz sistem bakışı.",
              "Lecture-by-lecture study notes from Prof. Raymond C. Rumpf's (UTEP, EMPossible) microwave engineering course: electromagnetic fundamentals, transmission lines and their numerical analysis, Smith charts, waveguides, network parameters and the S-matrix, resonators, power dividers and directional couplers, antennas and wireless systems."),
        playlist="https://empossible.net/academics/emp4301_5302/",
        playlist_lbl=("Ders sayfası (EMPossible)", "Course page (EMPossible)"),
        parts={"M1": ("1 · Elektromanyetik temeller", "1 · Review of electromagnetics"),
               "M2": ("2 · İletim hatları", "2 · Transmission lines"),
               "M3": ("3 · İletim hatlarının sayısal analizi", "3 · Numerical analysis of transmission lines"),
               "M4": ("4 · Smith abağı", "4 · Smith charts"),
               "M5": ("5 · Dalga kılavuzları", "5 · Waveguides"),
               "M6": ("6 · Ağ analizi", "6 · Network analysis"),
               "M7": ("7 · Mikrodalga tasarımı", "7 · Microwave design"),
               "M8": ("8 · Mikrodalga haberleşme", "8 · Microwave communications")},
        credit=("Bu notlar Prof. Raymond C. Rumpf'un (UTEP, EMPossible) YouTube'da ve empossible.net'te yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu ve dersin PDF notlarını esas alın.",
                "These are my own study notes written while watching Prof. Raymond C. Rumpf's (UTEP, EMPossible) lectures on YouTube and empossible.net; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video and the course PDF notes."),
    ),
    dict(
        slug="pa",
        title=("Güç Kuvvetlendiricisi Tasarımı", "Power Amplifier Design"),
        lead=("RF güç kuvvetlendiricisi (PA) tasarımına ayrılmış ücretsiz video derslerden ders ders çalışma notları: zaman bölgesinde güç ve verim, yük doğrusu, A/AB/B, F, E ve J sınıfları; ardından GaN transistörler, yüksek verimli ve geniş bantlı PA tasarımı, mm-dalga PA'lar, doğrusallaştırma ve yük modülasyonlu dengeli kuvvetlendirici; silisyumda mm-dalga PA, faz dışı sürme ve zarf izleme; son olarak GaN MMIC tasarımı. Her derste kendi hesaplarımız ve şekillerimiz var.",
              "Lecture-by-lecture study notes from free video lectures dedicated to RF power amplifier (PA) design: power and efficiency in the time domain, the load line, classes A/AB/B, F, E and J; then GaN transistors, high-efficiency and broadband PA design, mm-wave PAs, linearization and the load-modulated balanced amplifier; mm-wave PAs in silicon, outphasing and envelope tracking; and finally GaN MMIC design. Every lecture comes with our own calculations and figures."),
        playlist="https://www.youtube.com/playlist?list=PLtq84kH8xZ9GjCYai-C-2D6G-t6z5IEiH",
        part_playlist={"PA": "https://www.youtube.com/playlist?list=PLtq84kH8xZ9GjCYai-C-2D6G-t6z5IEiH",
                       "PG": "https://www.youtube.com/playlist?list=PLNTXen-GnlMhyt1BHObrSL7hPZYsYjsmU",
                       "PC": "https://www.youtube.com/playlist?list=PLh1BZSnFIpSp6RzsNNvzl3lH3FBQiPEaM",
                       "PD": "https://www.youtube.com/playlist?list=PLNTXen-GnlMjfAn41nWiNbonDkKEoAbpX"},
        parts={"PA": ("1 · Temeller ve PA sınıfları", "1 · Fundamentals and PA classes"),
               "PG": ("2 · GaN ve yüksek verimli PA tasarımı", "2 · GaN and high-efficiency PA design"),
               "PC": ("3 · mm-dalga ve verim artırma mimarileri", "3 · mm-wave and efficiency-enhancement architectures"),
               "PD": ("4 · GaN MMIC tasarımı", "4 · GaN MMIC design")},
        credit=("Bu notlar Keysight'ın \"How to Design an RF Power Amplifier\" video dizisini ile IEEE MTT-S ve SSCS'in YouTube'da yayımlanan PA web seminerlerini, çalıştay sunumlarını ve konuk konuşmalarını izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahiplerine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Keysight's \"How to Design an RF Power Amplifier\" video series and the PA webinars, workshop talks and guest lectures published on YouTube by IEEE MTT-S and SSCS; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owners. For exact statements refer to the video."),
    ),
    dict(
        slug="pll",
        title=("Saxena · Faz Kilitlemeli Döngüler (PLL)", "Saxena · Phase-Locked Loops"),
        lead=("Prof. Saurabh Saxena'nın (IIT Madras, NPTEL) faz kilitlemeli döngüler dersinden ders ders çalışma notları: temel PLL ve küçük işaret analizi, frekans yakalama, faz ve frekans algılayıcılar, yük pompalı PLL ve referans çıkıntısı, gürültü analizi, halka osilatörler, devre düzeyinde tasarım ve sayısal PLL.",
              "Lecture-by-lecture study notes from Prof. Saurabh Saxena's (IIT Madras, NPTEL) phase-locked loops course: the basic PLL and small-signal analysis, frequency acquisition, phase and frequency detectors, the charge-pump PLL and reference spurs, noise analysis, ring oscillators, circuit-level design and digital PLLs."),
        playlist="https://www.youtube.com/playlist?list=PLyqSpQzTE6M8Axqvu8_1UdSWXmaJutr2k",
        parts={"P1": ("1 · PLL temelleri", "1 · PLL fundamentals"),
               "P2": ("2 · Frekans yakalama", "2 · Frequency acquisition"),
               "P3": ("3 · Faz ve frekans algılayıcılar", "3 · Phase and frequency detectors"),
               "P4": ("4 · Yük pompalı PLL", "4 · Charge-pump PLL"),
               "P5": ("5 · Gürültü analizi", "5 · Noise analysis"),
               "P6": ("6 · Osilatörler", "6 · Oscillators"),
               "P7": ("7 · Devre düzeyinde tasarım", "7 · Circuit-level design"),
               "P8": ("8 · Sayısal PLL", "8 · Digital PLL")},
        credit=("Bu notlar Prof. Saurabh Saxena'nın (IIT Madras) NPTEL kapsamında YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Prof. Saurabh Saxena's (IIT Madras) NPTEL lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video."),
    ),
    dict(
        slug="anten",
        title=("Kumar · Antenler", "Kumar · Antennas"),
        lead=("Prof. Girish Kumar'ın (IIT Bombay, NPTEL) anten dersinden ders ders çalışma notları: anten temelleri, dipol, monopol, halka ve yarık antenler, doğrusal ve düzlemsel diziler, mikroşerit antenler, helisel, horn, Yagi-Uda, log-periyodik ve yansıtıcı antenler.",
              "Lecture-by-lecture study notes from Prof. Girish Kumar's (IIT Bombay, NPTEL) antennas course: antenna fundamentals, dipole, monopole, loop and slot antennas, linear and planar arrays, microstrip antennas, helical, horn, Yagi-Uda, log-periodic and reflector antennas."),
        playlist="https://nptel.ac.in/courses/108101092",
        playlist_lbl=("NPTEL ders sayfası", "NPTEL course page"),
        parts={"A1": ("1 · Anten temelleri", "1 · Antenna fundamentals"),
               "A2": ("2 · Tel ve yarık antenler", "2 · Wire and slot antennas"),
               "A3": ("3 · Anten dizileri", "3 · Antenna arrays"),
               "A4": ("4 · Mikroşerit antenler", "4 · Microstrip antennas"),
               "A5": ("5 · Kompakt, ayarlanabilir ve dairesel polarizasyonlu yamalar", "5 · Compact, tunable and circularly polarised patches"),
               "A6": ("6 · Helisel antenler", "6 · Helical antennas"),
               "A7": ("7 · Horn antenler", "7 · Horn antennas"),
               "A8": ("8 · Yagi-Uda ve log-periyodik antenler", "8 · Yagi-Uda and log-periodic antennas"),
               "A9": ("9 · Yansıtıcı antenler ve ölçüm", "9 · Reflector antennas and measurement")},
        credit=("Bu notlar Prof. Girish Kumar'ın (IIT Bombay) NPTEL kapsamında YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Prof. Girish Kumar's (IIT Bombay) NPTEL lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video."),
    ),
    dict(
        slug="kriyo",
        title=("Dasgupta · Kübitler için Kriyojenik Elektronik", "Dasgupta · Cryogenic Electronics for Qubits"),
        lead=("Prof. Sudeb Dasgupta'nın (IIT Roorkee, NPTEL) kuantum hesaplama için kriyojenik elektronik dersinden ders ders çalışma notları: kuantum ve katıhal temelleri, MOSFET, malzeme ve aygıtın düşük sıcaklıktaki davranışı, kriyojenik MOS modelleri, soğukta çalışan ADC, LNA ve osilatör, kübitler ve okuma arayüzü.",
              "Lecture-by-lecture study notes from Prof. Sudeb Dasgupta's (IIT Roorkee, NPTEL) course on cryogenic electronics for quantum computing: quantum and solid-state basics, the MOSFET, materials and devices at low temperature, cryogenic MOS models, cold ADCs, LNAs and oscillators, qubits and the readout interface."),
        playlist="https://www.youtube.com/playlist?list=PLLy_2iUCG87DCtRg90ZdWSbQQkprF8mHS",
        parts={"K1": ("1 · Kuantum ve katıhal temelleri", "1 · Quantum and solid-state basics"),
               "K2": ("2 · MOSFET temelleri", "2 · MOSFET basics"),
               "K3": ("3 · Düşük sıcaklıkta malzeme ve aygıt", "3 · Materials and devices at low temperature"),
               "K4": ("4 · Kriyojenik MOS modelleri", "4 · Cryogenic MOS models"),
               "K5": ("5 · Kriyojenik devreler", "5 · Cryogenic circuits"),
               "K6": ("6 · Kübitler ve arayüz", "6 · Qubits and their interface"),
               "K7": ("7 · Kriyojenik RF CMOS ve yeni aygıtlar", "7 · Cryogenic RF CMOS and new devices")},
        credit=("Bu notlar Prof. Sudeb Dasgupta'nın (IIT Roorkee) NPTEL kapsamında YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Prof. Sudeb Dasgupta's (IIT Roorkee) NPTEL lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video."),
    ),
    dict(
        slug="rezonator",
        merged_into="kuantum",  # dersler kendi adresinde kalır, liste Kuantum Devreler serisinde
        title=("Shahrjerdi · Süperiletken Rezonatörler", "Shahrjerdi · Superconducting Resonators"),
        lead=("Prof. Davood Shahrjerdi'nin NYU'daki grubunun süperiletken mikrodalga rezonatörler dizisinden ders ders çalışma notları: elektriksel rezonans, iletim hattı ve eşdüzlemsel dalga kılavuzu rezonatörleri, kinetik endüktans, tasarım ve benzetim, kriyojenik ölçüm ve kayıp kaynakları.",
              "Lecture-by-lecture study notes from the superconducting microwave resonator series by Prof. Davood Shahrjerdi's group at NYU: electrical resonance, transmission-line and coplanar waveguide resonators, kinetic inductance, design and simulation, cryogenic measurement and sources of loss."),
        playlist="https://www.youtube.com/playlist?list=PLGlyoYYcG7gD5o5cx2g5c_EkcxhC6WyG_",
        parts={"R1": ("1 · Temel kavramlar", "1 · Foundations"),
               "R2": ("2 · Tasarım ve benzetim", "2 · Design and simulation"),
               "R3": ("3 · Ölçüm ve kayıplar", "3 · Measurement and loss")},
        credit=("Bu notlar Prof. Davood Shahrjerdi'nin New York Üniversitesi'ndeki grubunun YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahiplerine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching the lectures published on YouTube by Prof. Davood Shahrjerdi's group at New York University; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owners. For exact statements refer to the video."),
    ),
    dict(
        slug="kuantum",
        title=("Kuantum Devreler, Rezonatörler ve Optomekanik", "Quantum Circuits, Resonators and Optomechanics"),
        lead=("İki ders serisinden tek yol: kuantum mekaniğinin temelleri, süperiletken devreler ve transmon, süperiletken mikrodalga rezonatörler, oyuk optomekaniği. Rezonatör bölümü Prof. Davood Shahrjerdi'nin NYU'daki grubunun, öbür bölümler Prof. Amarendra Kumar Sarma'nın (IIT Guwahati) derslerinden.",
              "One path through two lecture series: foundations of quantum mechanics, superconducting circuits and the transmon, superconducting microwave resonators, cavity optomechanics. The resonator part follows the lectures of Prof. Davood Shahrjerdi's group at NYU, the other parts those of Prof. Amarendra Kumar Sarma (IIT Guwahati)."),
        playlist="https://www.youtube.com/playlist?list=PLwdnzlV3ogoVGGv52O5biztwOcUewLEf5",
        parts={"Q1": ("1 · Kuantum temelleri", "1 · Quantum foundations"),
               "Q2": ("2 · Süperiletken devreler", "2 · Superconducting circuits"),
               "R": ("3 · Süperiletken rezonatörler", "3 · Superconducting resonators"),
               "Q3": ("4 · Oyuk optomekaniği", "4 · Cavity optomechanics")},
        list_names=["Sarma", "Shahrjerdi"],
        part_by={"Q1": "Amarendra Kumar Sarma, IIT Guwahati", "Q2": "Amarendra Kumar Sarma, IIT Guwahati",
                 "R": "Davood Shahrjerdi, New York University", "Q3": "Amarendra Kumar Sarma, IIT Guwahati"},
        credit=("Bu notlar Prof. Amarendra Kumar Sarma'nın (IIT Guwahati, NPTEL) YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahiplerine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching the lectures by Prof. Amarendra Kumar Sarma (IIT Guwahati, NPTEL) published on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owners. For exact statements refer to the video."),
    ),
    dict(
        slug="transistor",
        title=("Nath · Mikrodalga Transistörleri ve Diyotları", "Nath · Microwave Transistors and Diodes"),
        lead=("Prof. Digbijoy Nath'ın (IISc, NPTEL) mikrodalga yarı iletken aygıtları dersinden ders ders çalışma notları: heteroeklem ve nitrürler, mikrodalga diyotları, GaAs MESFET, HEMT, GaN HEMT, RF MOSFET ve LDMOS, bipolar ve heteroeklem bipolar transistörler, pasif yapılar ve pul üstü ölçüm.",
              "Lecture-by-lecture study notes from Prof. Digbijoy Nath's (IISc, NPTEL) course on semiconductor microwave devices: heterojunctions and nitrides, microwave diodes, the GaAs MESFET, the HEMT, the GaN HEMT, RF MOSFETs and LDMOS, bipolar and heterojunction bipolar transistors, passives and on-wafer measurement."),
        playlist="https://www.youtube.com/playlist?list=PLgMDNELGJ1CbQ-I36zJiYQU0g9oyRod1T",
        parts={"T1": ("1 · Giriş, heteroeklem ve nitrürler", "1 · Introduction, heterojunctions and nitrides"),
               "T2": ("2 · Mikrodalga diyotları", "2 · Microwave diodes"),
               "T3": ("3 · GaAs MESFET", "3 · GaAs MESFET"),
               "T4": ("4 · HEMT", "4 · HEMT"),
               "T5": ("5 · GaN HEMT", "5 · GaN HEMT"),
               "T6": ("6 · RF MOSFET ve LDMOS", "6 · RF MOSFET and LDMOS"),
               "T7": ("7 · BJT ve HBT", "7 · BJT and HBT"),
               "T8": ("8 · Mikrodalga temelleri ve pasif yapılar", "8 · Microwave basics and passives"),
               "T9": ("9 · Pul üstü ölçüm", "9 · On-wafer measurement")},
        credit=("Bu notlar Prof. Digbijoy Nath'ın (Indian Institute of Science, Bengaluru) NPTEL kapsamında YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu esas alın.",
                "These are my own study notes written while watching Prof. Digbijoy Nath's (Indian Institute of Science, Bengaluru) NPTEL lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video."),
    ),
]

CREDIT = ("Bu notlar Prof. Behzad Razavi'nin (UCLA) YouTube'da yayımlanan derslerini izleyerek kendi anlatımımla çıkardığım çalışma notlarıdır; transkript ya da slayt kopyası değildir. Konu anlatımının ve ders materyalinin hakları sahibine aittir. Ayrıntı ve kesin ifadeler için videoyu ve dersin kaynak kitabını (Razavi, <i>Fundamentals of Microelectronics</i>) esas alın.",
          "These are my own study notes written while watching Prof. Behzad Razavi's (UCLA) lectures on YouTube; they are not a transcript or a copy of the slides. All rights to the lectures belong to their owner. For exact statements refer to the video and the course textbook (Razavi, <i>Fundamentals of Microelectronics</i>).")


OGI = {"razavi": "assets/og/razavi.png"}  # kursa özel önizleme görseli (statik)

def parse(path):
    text = path.read_text(encoding="utf-8")
    head, _, body = text.partition("\n\n")
    meta = {}
    for line in head.splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta, body


IMG = SRC.parent.parent / "ders-notlari"
FIGN = [0]


def figure(m, course, lang="tr"):
    """'::sekil dosya.svg | açıklama' satırını satır içi SVG şekle çevirir."""
    FIGN[0] += 1
    word = "Figure" if lang == "en" else "Şekil"
    name, _, w = m.group(1).strip().partition("@")
    svg = (IMG / course / "img" / name).read_text(encoding="utf-8")
    # Koyu temada görünsün: siyah çizgi ve yazı metin rengini izler (Razavi'de açık dolgu üstündeki yazı siyah kalır)
    if not name.startswith("m5-04-kipler"):  # oklar açık renkli alan haritasının üstünde
        svg = re.sub(r"(stroke: *)#111111" if course == "razavi" else r"((?:stroke|fill)(?:: *|=\"))#111111", r"\1currentColor", svg)
    if w:  # '::sekil dosya.svg@60 | ...' -> şekli sütun genişliğinin %60'ına sınırla
        svg = svg.replace("<svg ", f'<svg style="max-width:{int(w)}%;margin:0 auto" ', 1)
    cap = m.group(2).strip()
    return f'\n<figure>{svg}<figcaption>{word} {FIGN[0]}. {cap}</figcaption></figure>\n'


def md_to_html(body, course="razavi", lang="tr"):
    """Matematiği Markdown'dan koruyarak HTML'e çevirir."""
    store = []
    FIGN[0] = 0

    raw = []

    def keep(m):
        store.append(m.group(0))
        return f"\x00{len(store) - 1}\x00"

    def keep_raw(h):
        raw.append(h)
        return f"\n\n\x01{len(raw) - 1}\x01\n\n"

    body = re.sub(r"\$\$.+?\$\$|\\\(.+?\\\)", keep, body, flags=re.S)
    body = re.sub(r"^::sekil\s+([^|\n]+)\|(.*)$", lambda m: keep_raw(figure(m, course, lang)), body, flags=re.M)
    out = markdown.markdown(body, extensions=["tables", "sane_lists"])
    out = re.sub(r"(?:<p>)?\x01(\d+)\x01(?:</p>)?", lambda m: raw[int(m.group(1))], out)
    out = re.sub(r"\x00(\d+)\x00", lambda m: html.escape(store[int(m.group(1))], quote=False), out)
    return out


def slugify(s):
    s = s.lower().translate(str.maketrans("çğıöşüâî", "cgiosuai"))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def add_ids(h, pre=""):
    """h2'lere kimlik ekler, içindekiler listesini döndürür."""
    toc, seen = [], set()

    def rep(m):
        txt = re.sub(r"<[^>]+>", "", m.group(1))
        i = pre + (slugify(txt) or "b")
        while i in seen:
            i += "-2"
        seen.add(i)
        toc.append((i, m.group(1)))
        return f'<h2 id="{i}">{m.group(1)}</h2>'

    return re.sub(r"<h2>(.+?)</h2>", rep, h), toc


def course_rows(c):
    """Serinin (video, kod, başlık, kaynak seri) satırları; birleşik seride bölüm sırasıyla."""
    srcs = [c] + [x for x in COURSES if x.get("merged_into") == c["slug"]]
    rows = [(*l.split("\t"), x) for x in srcs
            for l in (SRC / x["slug"] / "videolar.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(srcs) == 1:
        return rows
    return [r for p in c["parts"] for r in rows if r[1].startswith(p)]


def build(page, t, b, katex):
    katex2 = katex.replace('"../assets', '"../../assets')
    course_cards = []
    for c in COURSES:
        if c.get("merged_into"):
            (IMG / c["slug"] / "index.html").write_text(
                f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>{c["title"][0]}</title>'
                f'<meta http-equiv="refresh" content="0; url=../{c["merged_into"]}/index.html#r">'
                f'<link rel="canonical" href="https://dorukyldn.github.io/ders-notlari/{c["merged_into"]}/"></head>'
                f'<body><a href="../{c["merged_into"]}/index.html#r">{c["title"][0]}</a></body></html>\n', encoding="utf-8")
            continue
        rows = course_rows(c)
        merged = any(x is not c for *_, x in rows)
        # Birleşik seride ders numarası baştan sona sürer; tek seride koddaki numaradır
        number = {kod: i + 1 if merged else int(kod.split("-")[1]) for i, (_, kod, _, _) in enumerate(rows)}
        lectures = []
        for vid, kod, en_title, src in rows:
            d = SRC / src["slug"]
            f = d / f"{kod}.md"
            if f.exists():
                meta, body = parse(f)
                fe = d / f"{kod}.en.md"
                meta_en, body_en = parse(fe) if fe.exists() else ({}, None)
                lectures.append(dict(vid=vid, kod=kod, en=en_title, meta=meta, body=body, meta_en=meta_en, body_en=body_en,
                                     src=src, url=f"{kod.lower()}.html"))
        for i, L in enumerate(lectures):
            src, no = L["src"], number[L["kod"]]
            part = next(p for p in c["parts"] if L["kod"].startswith(p))
            ptr, pen = c["parts"][part]
            home = "index.html" if src is c else f"../{c['slug']}/index.html"

            def href(M):
                return M["url"] if M["src"] is src else f"../{M['src']['slug']}/{M['url']}"

            def TT(L, key):
                return t(L["meta"].get(key, ""), L["meta_en"].get(key) or L["meta"].get(key, ""))

            def plain(L, lang):
                return html.escape((L["meta_en"].get("baslik") if lang == "en" else None) or L["meta"]["baslik"])

            h, toc = add_ids(md_to_html(L["body"], src["slug"], "tr"))
            toc_html = "".join(f'<li><a href="#{a}">{x}</a></li>' for a, x in toc)
            if L["body_en"]:
                he, toce = add_ids(md_to_html(L["body_en"], src["slug"], "en"), "en-")
                toce_html = "".join(f'<li><a href="#{a}">{x}</a></li>' for a, x in toce)
                tocs = (f'<nav class="toc tr"><strong>Başlıklar</strong><ol>{toc_html}</ol></nav>\n'
                        f'<nav class="toc en"><strong>Contents</strong><ol>{toce_html}</ol></nav>')
                prose = f'<div class="prose tr">{h}</div>\n<div class="prose en">{he}</div>'
            else:
                tocs = f'<nav class="toc"><strong>{t("Başlıklar", "Contents")}</strong><ol>{toc_html}</ol></nav>'
                prose = f'<div class="prose">{h}</div>'
            prev = lectures[i - 1] if i else None
            nxt = lectures[i + 1] if i + 1 < len(lectures) else None
            nav = (f'<a href="{href(prev)}">← {t(plain(prev, "tr"), plain(prev, "en"))}</a>' if prev else '<span></span>') + \
                  (f'<a href="{href(nxt)}">{t(plain(nxt, "tr"), plain(nxt, "en"))} →</a>' if nxt else f'<a href="{home}">' + t("Ders listesi", "Lecture list") + '</a>')
            yt = f'https://www.youtube.com/watch?v={L["vid"]}'
            body = f"""<article>
<header class="post-header">
  <div class="meta"><a href="{home}">{t(*c["title"])}</a> · {t(ptr, pen)} · {t("Ders", "Lecture")} {no}{(" · " + TT(L, "sure")) if L["meta"].get("sure") else ""}</div>
  <h1>{t(plain(L, "tr"), plain(L, "en"))}</h1>
  <p class="lead">{TT(L, "ozet")}</p>
  <div class="tags"><a href="{yt}">▶ {t("Videoyu YouTube'da izle", "Watch on YouTube")}</a><a href="{c.get("part_playlist", {}).get(part, src["playlist"])}">{t(*c.get("playlist_lbl", ("Oynatma listesi", "Playlist")))}</a></div>
</header>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{L["vid"]}" title="{html.escape(L["en"])}" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
<p class="meta">{t("Orijinal başlık", "Original title")}: <i>{html.escape(L["en"])}</i></p>
{tocs}
{prose}
<p class="meta credit">{t(*src.get("credit", CREDIT))}</p>
<div class="post-nav">{nav}</div>
</article>"""
            page(f"ders-notlari/{src['slug']}/{L['url']}",
                 (f"{L['meta']['baslik']} · Ders Notları", f"{L['meta_en'].get('baslik') or L['en']} · Lecture Notes"),
                 L["meta"].get("ozet", "")[:150].replace('"', "'"), body, "ders", katex2, og=OGI.get(c["slug"], "assets/og/site.png"))

        groups = []
        for part, (ptr, pen) in c["parts"].items():
            items = []
            for vid, kod, en_title, src in rows:
                if not kod.startswith(part):
                    continue
                L = next((x for x in lectures if x["kod"] == kod), None)
                no = number[kod]
                if L:
                    items.append(f'<li><span class="no">{no:02d}</span><div><a class="title" href="{L["url"] if src is c else "../" + src["slug"] + "/" + L["url"]}">{t(html.escape(L["meta"]["baslik"]), html.escape(L["meta_en"].get("baslik") or L["meta"]["baslik"]))}</a>'
                                 f'<p>{t(L["meta"].get("ozet", ""), L["meta_en"].get("ozet") or L["meta"].get("ozet", ""))}</p></div></li>')
                else:
                    items.append(f'<li class="soon"><span class="no">{no:02d}</span><div><span class="title">{html.escape(en_title)}</span>'
                                 f'<p>{t("Notlar hazırlanıyor.", "Notes in progress.")}</p></div></li>')
            done = sum(1 for x in lectures if x["kod"].startswith(part))
            total = sum(1 for r in rows if r[1].startswith(part))
            by = f'<p class="meta">{c["part_by"][part]}</p>\n' if c.get("part_by") else ""
            groups.append(f'<h2 class="area-title" id="{part.lower()}">{t(ptr, pen)} <small>{done}/{total}</small></h2>\n{by}<ol class="lecture-list">{"".join(items)}</ol>')
        srcs = list({x["slug"]: x for *_, x in rows}.values())
        credits = "\n".join(f'<p class="meta credit">{t(*x.get("credit", CREDIT))}</p>' for x in srcs)
        lists = (f'<a href="{x["playlist"]}">{t("Oynatma listesi", "Playlist")} · {n}</a>' for x, n in zip(srcs, c.get("list_names", [])))
        idx = f"""<div class="page-head"><h1 class="page-title">{t(*c["title"])}</h1>
{b("p", c["lead"][0], c["lead"][1], 'class="intro"')}</div>
<nav class="jump">{"".join(f'<a href="#{p.lower()}">{t(*n)}</a>' for p, n in c["parts"].items())}{"".join(f'<a href="{u}">{t("Oynatma listesi", "Playlist")} {i + 1}</a>' for i, u in enumerate(c["part_playlist"].values())) if c.get("part_playlist") else "".join(lists) if merged else f'<a href="{c["playlist"]}">{t(*c.get("playlist_lbl", ("YouTube oynatma listesi", "YouTube playlist")))}</a>'}</nav>
{"".join(groups)}
{credits}"""
        page(f"ders-notlari/{c['slug']}/index.html", (c["title"][0] + " · Ders Notları", c["title"][1] + " · Lecture Notes"),
             c["lead"][1][:150], idx, "ders", og=OGI.get(c["slug"], "assets/og/site.png"))
        n = len(lectures)
        course_cards.append(f'<article class="card"><span class="tag">{t(f"{n} ders notu", f"{n} lecture notes")}</span>'
                            f'<h3><a href="{c["slug"]}/index.html">{t(*c["title"])}</a></h3><p>{t(*c["lead"])}</p></article>')

    top = f"""<div class="page-head"><h1 class="page-title">{t("Ders <em>Notları</em>", "Lecture <em>Notes</em>")}</h1>
{b("p", "İzlediğim ders serilerinden ders ders, başlık başlık çıkardığım çalışma notları.", "Study notes I take from lecture series, organised by lecture and topic.", 'class="intro"')}</div>
<div class="cards two" style="margin-top:40px">{"".join(course_cards)}</div>"""
    page("ders-notlari/index.html", ("Ders Notları · Doruk Yıldön", "Lecture Notes · Doruk Yıldön"), "Ders notları / Lecture notes", top, "ders")
