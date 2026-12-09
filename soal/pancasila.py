"""Pembangkit soal Pendidikan Pancasila SD kelas 4.

Materi mengikuti buku siswa Kemendikbudristek "Pendidikan Pancasila untuk SD/MI Kelas IV"
(Dede Kurniawan, Dwi Nanta Priharto, Yusnawan Lubis, 2023 — Kurikulum Merdeka):
- Bab 1 "Mengenal Lingkungan Sekitar": identitas masyarakat, menghargai perbedaan,
  perangkat desa dan kelurahan, menjelajah lingkungan tempat tinggal.
- Bab 2 "Aku Anak yang Disiplin": aturan di lingkungan sekitar, membuat dan
  melaksanakan aturan, mendapatkan hak dan melakukan kewajiban.
- Bab 3 "Kerja Sama di Lingkunganku": keberagaman sosial dan budaya, gotong royong,
  kompak dan bersatu, bahasa Indonesia sebagai bahasa persatuan.

Bentuk soal mengikuti ``soal.umum``: dict berisi "teks", "pilihan", "benar",
"pembahasan".
"""

from .umum import JUMLAH_SOAL, buat_paket, dari_butir as _dari_butir, tandai_kunci as _k, teks_pilihan

B1 = "Bab 1 · Mengenal Lingkungan Sekitar"
B2 = "Bab 2 · Aku Anak yang Disiplin"
B3 = "Bab 3 · Kerja Sama di Lingkunganku"
GAB = "Gabungan"

TOPIK = [
    {"kode": "pp-identitas", "nama": "Identitas Masyarakat", "ikon": "🏠", "kelompok": B1,
     "ket": "Identitas diri & masyarakat, suku bangsa, agama, bahasa, adat istiadat"},
    {"kode": "pp-menghargai", "nama": "Menghargai Perbedaan Identitas", "ikon": "🤝", "kelompok": B1,
     "ket": "Toleransi, Bhinneka Tunggal Ika, dan pengamalan sila Pancasila"},
    {"kode": "pp-desa-kelurahan", "nama": "Perangkat Desa dan Kelurahan", "ikon": "🏛️", "kelompok": B1,
     "ket": "Perbedaan desa & kelurahan, kepala desa, lurah, BPD, RT/RW, lembaga desa"},
    {"kode": "pp-menjelajah", "nama": "Menjelajah Lingkungan Sekitar", "ikon": "🌳", "kelompok": B1,
     "ket": "Lingkungan alam & buatan, fasilitas umum, dan cara menjaganya"},
    {"kode": "pp-aturan", "nama": "Aturan di Lingkungan Sekitar", "ikon": "📋", "kelompok": B2,
     "ket": "Aturan tertulis & tidak tertulis, norma, aturan di rumah, sekolah, masyarakat"},
    {"kode": "pp-buat-aturan", "nama": "Membuat & Melaksanakan Aturan", "ikon": "✍️", "kelompok": B2,
     "ket": "Musyawarah membuat kesepakatan bersama dan sikap disiplin"},
    {"kode": "pp-hak-kewajiban", "nama": "Hak dan Kewajiban", "ikon": "⚖️", "kelompok": B2,
     "ket": "Hak & kewajiban di rumah, sekolah, masyarakat secara seimbang"},
    {"kode": "pp-keberagaman", "nama": "Keberagaman Sosial dan Budaya", "ikon": "🎭", "kelompok": B3,
     "ket": "Rumah adat, tarian, alat musik, makanan khas, dan pelestarian budaya"},
    {"kode": "pp-gotong-royong", "nama": "Gotong Royong", "ikon": "🤲", "kelompok": B3,
     "ket": "Makna, nilai, contoh gotong royong, dan tradisi gotong royong daerah"},
    {"kode": "pp-kompak-bersatu", "nama": "Kompak dan Bersatu", "ikon": "🌟", "kelompok": B3,
     "ket": "Persatuan dalam keberagaman, kerja sama tim, dan kerukunan"},
    {"kode": "pp-bahasa-persatuan", "nama": "Bahasa Indonesia Pemersatu", "ikon": "🗣️", "kelompok": B3,
     "ket": "Sumpah Pemuda, fungsi bahasa Indonesia, dan Trigatra Bangun Bahasa"},
    {"kode": "pp-bab-1", "nama": "Gabungan Bab 1", "ikon": "🏠", "kelompok": GAB,
     "ket": "Semua materi Mengenal Lingkungan Sekitar"},
    {"kode": "pp-bab-2", "nama": "Gabungan Bab 2", "ikon": "📋", "kelompok": GAB,
     "ket": "Semua materi Aku Anak yang Disiplin"},
    {"kode": "pp-bab-3", "nama": "Gabungan Bab 3", "ikon": "🤝", "kelompok": GAB,
     "ket": "Semua materi Kerja Sama di Lingkunganku"},
    {"kode": "pp-semua", "nama": "Campuran Semua Bab", "ikon": "🌈", "kelompok": GAB,
     "ket": "Gabungan Bab 1, Bab 2, dan Bab 3"},
]


# ---------------------------------------------------------------- alat bantu

def _pilih_satu(kelompok, tanya, bahas):
    """Pembangkit 'manakah yang termasuk X': satu contoh benar dari kelompok[X], tiga dari kelompok lain."""
    def buat(r):
        nama = r.choice(list(kelompok))
        benar = r.choice(kelompok[nama])
        lain = [c for n, cs in kelompok.items() if n != nama for c in cs]
        soal = teks_pilihan(r, tanya[nama] if isinstance(tanya, dict) else tanya.format(nama=nama),
                            benar, r.sample(lain, 3), bahas(nama, benar))
        return _k(soal, id(kelompok), nama, benar)
    return buat


def _golongkan(kelompok, tanya, bahas):
    """Pembangkit 'contoh ini termasuk apa': jawabannya nama kelompok (butuh >= 4 kelompok)."""
    def buat(r):
        nama = r.choice(list(kelompok))
        contoh = r.choice(kelompok[nama])
        lain = [n for n in kelompok if n != nama]
        return teks_pilihan(r, tanya.format(contoh=contoh), nama, r.sample(lain, 3), bahas(nama, contoh))
    return buat


# ======================================== Bab 1A · identitas masyarakat

# agama: (tempat ibadah, kitab suci, hari besar)
AGAMA = {
    "Islam": ("Masjid", "Al-Qur'an", "Idulfitri dan Iduladha"),
    "Kristen Protestan": ("Gereja", "Alkitab", "Natal dan Paskah"),
    "Katolik": ("Gereja", "Alkitab", "Natal dan Paskah"),
    "Hindu": ("Pura", "Weda", "Nyepi dan Galungan"),
    "Buddha": ("Vihara", "Tripitaka", "Waisak"),
    "Konghucu": ("Klenteng", "Si Shu Wu Jing", "Tahun Baru Imlek"),
}


def p_agama(r):
    mode = r.randrange(3)
    if mode == 0:
        # Tempat ibadah unik: Islam, Hindu, Buddha, Konghucu, Kristen/Katolik
        unik = [("Islam", "Masjid"), ("Kristen dan Katolik", "Gereja"), ("Hindu", "Pura"),
                ("Buddha", "Vihara"), ("Konghucu", "Klenteng")]
        agama, tempat = r.choice(unik)
        if r.random() < 0.5:
            return teks_pilihan(
                r, f"Tempat ibadah bagi umat beragama {agama} disebut …", tempat,
                r.sample([t for a, t in unik if a != agama], 3),
                f"{tempat} adalah tempat ibadah umat beragama {agama}.")
        return teks_pilihan(
            r, f"{tempat} merupakan tempat ibadah bagi umat beragama …", agama,
            r.sample([a for a, t in unik if a != agama], 3),
            f"{tempat} digunakan untuk beribadah oleh umat {agama}.")
    if mode == 1:
        unik = [("Islam", "Al-Qur'an"), ("Kristen dan Katolik", "Alkitab"), ("Hindu", "Weda"),
                ("Buddha", "Tripitaka"), ("Konghucu", "Si Shu Wu Jing")]
        agama, kitab = r.choice(unik)
        return teks_pilihan(
            r, f"Kitab suci umat beragama {agama} adalah …", kitab,
            r.sample([k for a, k in unik if a != agama], 3),
            f"Kitab suci agama {agama} adalah {kitab}.")
    unik = [("Islam", "Idulfitri dan Iduladha"), ("Kristen dan Katolik", "Natal dan Paskah"),
            ("Hindu", "Nyepi dan Galungan"), ("Buddha", "Waisak"), ("Konghucu", "Tahun Baru Imlek")]
    agama, hari = r.choice(unik)
    return teks_pilihan(
        r, f"Hari besar keagamaan yang dirayakan oleh umat {agama} adalah …", hari,
        r.sample([h for a, h in unik if a != agama], 3),
        f"{hari} merupakan hari besar keagamaan umat {agama}.")


SUKU_DAERAH = {
    "Suku Sunda": "Jawa Barat",
    "Suku Betawi": "DKI Jakarta",
    "Suku Batak": "Sumatera Utara",
    "Suku Minangkabau": "Sumatera Barat",
    "Suku Aceh": "Aceh",
    "Suku Bali": "Bali",
    "Suku Sasak": "Nusa Tenggara Barat",
    "Suku Dayak": "Kalimantan",
    "Suku Bugis": "Sulawesi Selatan",
    "Suku Minahasa": "Sulawesi Utara",
    "Suku Ambon": "Maluku",
    "Suku Asmat": "Papua",
}


def p_suku_daerah(r):
    suku, daerah = r.choice(list(SUKU_DAERAH.items()))
    if r.random() < 0.5:
        return teks_pilihan(
            r, f"{suku} merupakan salah satu suku bangsa yang berasal dari daerah …", daerah,
            r.sample([d for s, d in SUKU_DAERAH.items() if d != daerah], 3),
            f"{suku} berasal dari {daerah}.")
    return teks_pilihan(
        r, f"Salah satu suku bangsa yang berasal dari {daerah} adalah …", suku,
        r.sample([s for s, d in SUKU_DAERAH.items() if s != suku], 3),
        f"{suku} adalah suku bangsa dari daerah {daerah}.")


_IDENTITAS = [
    ("Ciri khas atau jati diri yang membedakan seseorang atau suatu kelompok masyarakat dengan yang lain disebut …",
     "identitas", ["aturan", "sanksi", "kewajiban"],
     "Identitas adalah ciri khas atau jati diri individu maupun kelompok masyarakat."),
    ("Contoh identitas diri yang bersifat fisik atau dibawa sejak lahir adalah …",
     "jenis kelamin, bentuk rambut, dan warna kulit",
     ["hobi bermain bola", "seragam sekolah", "merek sepatu"],
     "Identitas fisik seperti warna kulit dan bentuk rambut merupakan ciri bawaan."),
    ("Contoh identitas sosial budaya yang dimiliki masyarakat di lingkungan sekitar adalah …",
     "suku bangsa, bahasa daerah, agama, dan adat istiadat",
     ["nomor sepatu dan tinggi meja", "warna cat papan tulis", "jumlah kursi di kelas"],
     "Suku, bahasa daerah, agama, dan adat istiadat membentuk identitas sosial budaya masyarakat."),
    ("Jumlah agama yang diakui secara resmi di Indonesia adalah …", "6 agama",
     ["3 agama", "4 agama", "8 agama"],
     "Enam agama resmi di Indonesia: Islam, Kristen Protestan, Katolik, Hindu, Buddha, dan Konghucu."),
    ("Bahasa yang digunakan secara turun-temurun oleh masyarakat di suatu wilayah tertentu disebut …",
     "bahasa daerah", ["bahasa asing", "bahasa isyarat internasional", "bahasa sandi"],
     "Bahasa daerah (seperti bahasa Sunda, Jawa, Minang, Bugis) adalah bagian dari identitas daerah."),
    ("Kebiasaan turun-temurun yang dijunjung dan dijalankan suatu kelompok masyarakat disebut …",
     "adat istiadat", ["tata tertib lalu lintas", "undang-undang negara", "jadwal pelajaran"],
     "Adat istiadat merupakan tradisi dan tata cara hidup yang diwariskan antargenerasi."),
    ("Di kelas IV ada siswa bersuku Jawa, Sunda, Batak, dan Bali. Keberadaan berbagai suku tersebut menunjukkan …",
     "keberagaman identitas masyarakat di lingkungan sekitar",
     ["tidak adanya aturan di sekolah", "kesamaan semua budaya", "perpecahan antarwarga"],
     "Masyarakat Indonesia terdiri atas beragam suku bangsa yang hidup berdampingan."),
    ("Mengenal identitas teman-teman yang berbeda latar belakang di kelas bermanfaat untuk …",
     "menumbuhkan rasa saling memahami dan saling menghormati",
     ["mencari kelemahan teman", "memilih teman yang sama saja", "menimbulkan pertengkaran"],
     "Mengenal perbedaan membuat kita lebih menghargai dan rukun dengan sesama."),
    ("Kartu Tanda Penduduk (KTP) dan Kartu Identitas Anak (KIA) berfungsi untuk …",
     "menunjukkan data identitas resmi seseorang sebagai warga negara",
     ["menggantikan buku pelajaran", "membayar jajan di kantin", "mengatur jadwal ronda"],
     "KTP dan KIA memuat identitas resmi seperti nama, tempat/tanggal lahir, dan alamat."),
    ("Identitas yang terbentuk dari lingkungan pergaulan, kegemaran, atau profesi seseorang disebut identitas …",
     "sosial", ["alam", "geografis", "iklim"],
     "Identitas sosial terbentuk dari interaksi seseorang dalam keluarga, sekolah, dan masyarakat."),
    ("Makanan khas seperti rendang dari Sumatera Barat atau papeda dari Papua merupakan contoh identitas …",
     "budaya daerah", ["fisik individu", "perangkat desa", "norma hukum"],
     "Kuliner tradisional mencerminkan kekayaan budaya suatu daerah."),
    ("Suku Baduy yang menjaga tradisi leluhurnya dengan kuat tinggal di Provinsi …", "Banten",
     ["Bali", "Papua", "Maluku"],
     "Suku Baduy berasal dari Kabupaten Lebak, Provinsi Banten."),
    ("Suku Tengger yang mendiami kawasan sekitar Gunung Bromo berasal dari Provinsi …", "Jawa Timur",
     ["Aceh", "Kalimantan Barat", "Sulawesi Utara"],
     "Suku Tengger tinggal di pegunungan Tengger/Bromo, Jawa Timur."),
    ("Mengapa Indonesia memiliki banyak sekali identitas suku dan bahasa daerah?",
     "karena Indonesia negara kepulauan yang luas dengan kondisi alam dan sejarah yang beragam",
     ["karena setiap sekolah mewajibkan membuat bahasa baru", "karena Indonesia hanya punya satu pulau",
      "karena masyarakat tidak saling mengenal"],
     "Letak geografis berupa ribuan pulau melahirkan keragaman suku, bahasa, dan budaya."),
    ("Saat berkenalan dengan tetangga baru dari daerah lain, sikap yang baik adalah …",
     "menyambut dengan ramah dan saling mengenal tanpa membeda-bedakan",
     ["menjauh karena logat bicaranya berbeda", "menertawakan nama daerah asalnya",
      "tidak mau menyapa sama sekali"],
     "Keramahan dan keterbukaan mencerminkan sikap menghargai identitas sesama."),
    ("Perayaan Sekaten di Yogyakarta atau Ngaben di Bali adalah contoh identitas masyarakat berupa …",
     "upacara adat", ["aturan lalu lintas", "fasilitas umum", "perangkat kelurahan"],
     "Upacara adat merupakan bagian dari kekayaan tradisi masyarakat Indonesia."),
]


# =================================== Bab 1B · menghargai perbedaan identitas

SIKAP_BEDA = {
    "menghargai perbedaan": [
        "berteman dengan semua anak tanpa membeda-bedakan suku atau agamanya",
        "tidak membuat kegaduhan saat tetangga sedang menjalankan ibadah",
        "mengucapkan selamat kepada teman yang merayakan hari besar agamanya sesuai keyakinan",
        "mendengarkan teman berbicara dengan sopan meskipun logat daerahnya berbeda",
        "ikut mencicipi dan memuji makanan khas dari daerah teman",
        "memberi kesempatan teman beribadah sebelum melanjutkan kerja kelompok",
        "menyapa tetangga dari suku berbeda dengan ramah dan sopan",
        "menghormati upacara adat atau tradisi yang berlangsung di lingkungan sekitar",
        "membantu tetangga yang kesulitan tanpa memandang latar belakangnya",
        "menyaksikan pertunjukan seni daerah lain dengan antusias dan tertib",
    ],
    "tidak menghargai perbedaan": [
        "mengejek logat bahasa daerah teman yang baru pindah sekolah",
        "hanya mau bermain dengan teman yang satu suku saja",
        "membuat keributan di depan tempat ibadah saat orang lain beribadah",
        "merendahkan makanan atau pakaian adat dari daerah lain",
        "memaksakan agama atau keyakinan sendiri kepada teman",
        "menolak satu kelompok belajar dengan teman yang berbeda agama",
        "menertawakan tradisi adat daerah tetangga",
        "tidak mau menolong tetangga hanya karena berbeda suku",
        "menganggap budaya daerah sendiri paling hebat dan budaya lain buruk",
        "mengganggu teman yang sedang menjalankan puasa atau ibadah",
    ],
}

p_sikap_beda = _pilih_satu(
    SIKAP_BEDA, "Berikut ini yang merupakan contoh sikap {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh sikap {nama}.')


SILA_SIKAP = {
    "Sila ke-1 (Ketuhanan Yang Maha Esa)": [
        "menghormati teman yang berbeda agama saat sedang beribadah",
        "tidak memaksakan agama sendiri kepada orang lain",
        "berdoa sebelum belajar sesuai agama dan kepercayaan masing-masing",
        "menjaga kerukunan antarumat beragama di lingkungan tempat tinggal",
    ],
    "Sila ke-2 (Kemanusiaan yang Adil dan Beradab)": [
        "menolong teman yang terjatuh tanpa membeda-bedakan suku atau asal daerah",
        "bersikap sopan dan tidak mengejek kekurangan fisik orang lain",
        "menjenguk tetangga yang sedang sakit dengan tulus",
        "memperlakukan semua teman di kelas dengan adil dan hormat",
    ],
    "Sila ke-3 (Persatuan Indonesia)": [
        "mengutamakan kerukunan bersama di atas kepentingan pribadi",
        "bangga memakai batik dan melestarikan budaya daerah Indonesia",
        "bekerja sama dalam kerja bakti lingkungan tanpa memandang perbedaan suku",
        "menjaga nama baik bangsa dan menggunakan bahasa Indonesia sebagai pemersatu",
    ],
    "Sila ke-4 (Kerakyatan yang Dipimpin oleh Hikmat Kebijaksanaan dalam Permusyawaratan/Perwakilan)": [
        "bermusyawarah memilih ketua kelas dan menerima hasilnya dengan lapang dada",
        "menghargai pendapat teman saat berdiskusi kelompok",
        "tidak memaksakan kehendak pribadi ketika mengambil keputusan bersama",
        "mengikuti rapat warga atau diskusi kelas dengan tertib",
    ],
    "Sila ke-5 (Keadilan Sosial bagi Seluruh Rakyat Indonesia)": [
        "membagi tugas piket kelas secara adil kepada seluruh siswa",
        "mengantre dengan tertib dan tidak menyerobot hak orang lain",
        "bersikap hemat dan tidak bergaya hidup boros di hadapan sesama",
        "menghargai hasil karya teman tanpa merusaknya",
    ],
}

p_sila_sikap = _golongkan(
    SILA_SIKAP, 'Sikap "{contoh}" merupakan pengamalan Pancasila, khususnya …',
    lambda nama, contoh: f"Sikap tersebut sesuai dengan nilai {nama}.")

p_contoh_sila = _pilih_satu(
    SILA_SIKAP, "Contoh pengamalan {nama} dalam kehidupan sehari-hari adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" mencerminkan {nama}.')


_MENGHARGAI = [
    ("Sikap saling menghormati, menghargai, dan menerima perbedaan suku, agama, serta budaya disebut …",
     "toleransi", ["diskriminasi", "egoisme", "intoleransi"],
     "Toleransi adalah sikap saling menghargai dan menghormati perbedaan di antara sesama."),
    ("Semboyan bangsa Indonesia yang tertulis pada pita di kaki Garuda Pancasila adalah …",
     "Bhinneka Tunggal Ika", ["Tut Wuri Handayani", "Ing Ngarsa Sung Tuladha", "Sumpah Pemuda"],
     "Bhinneka Tunggal Ika berarti 'Berbeda-beda tetapi tetap satu jua'."),
    ("Arti semboyan 'Bhinneka Tunggal Ika' adalah …",
     "berbeda-beda tetapi tetap satu jua",
     ["sama semua tanpa ada perbedaan", "setiap daerah berjalan sendiri-sendiri", "hanya satu suku yang paling utama"],
     "Meski terdiri atas beragam suku, agama, dan budaya, bangsa Indonesia tetap satu kesatuan."),
    ("Semboyan Bhinneka Tunggal Ika diambil dari Kitab Sutasoma karangan …", "Mpu Tantular",
     ["Mpu Prapanca", "Ki Hajar Dewantara", "Ir. Soekarno"],
     "Bhinneka Tunggal Ika berasal dari Kitab Sutasoma karya Mpu Tantular pada masa Majapahit."),
    ("Perlakuan membeda-bedakan orang lain berdasarkan suku, agama, atau warna kulit disebut …",
     "diskriminasi", ["toleransi", "musyawarah", "gotong royong"],
     "Diskriminasi adalah sikap tidak adil yang membeda-bedakan sesama dan harus dihindari."),
    ("Manfaat utama dari sikap saling menghargai perbedaan di lingkungan masyarakat adalah …",
     "terciptanya kehidupan yang rukun, damai, dan harmonis",
     ["munculnya permusuhan antarwarga", "hilangnya budaya daerah", "semua orang menjadi sombong"],
     "Saling menghargai mencegah konflik dan mempererat persaudaraan."),
    ("Akibat yang timbul apabila masyarakat tidak mau menghargai perbedaan identitas adalah …",
     "mudah terjadi perselisihan dan perpecahan",
     ["lingkungan semakin tenteram", "kerja sama semakin kompak", "persatuan semakin kuat"],
     "Kurangnya toleransi memicu prasangka, pertengkaran, dan perpecahan."),
    ("Ketika sedang belajar kelompok dan tiba waktu salat bagi teman yang beragama Islam, sikap kita sebaiknya …",
     "memberi waktu kepadanya untuk beribadah terlebih dahulu",
     ["melarangnya beribadah agar tugas cepat selesai", "mengejeknya di depan teman lain",
      "mengeluarkan dia dari kelompok"],
     "Memberi kesempatan teman menjalankan ibadah adalah bentuk toleransi beragama."),
    ("Sikap menganggap suku atau budaya sendiri paling unggul dan merendahkan suku lain harus dihindari karena …",
     "dapat merusak persatuan dan kesatuan bangsa",
     ["membuat bangsa semakin rukun", "sesuai dengan Bhinneka Tunggal Ika", "menambah banyak teman"],
     "Sikap primordialisme/etnosentrisme berlebihan bertentangan dengan nilai persatuan."),
    ("Ketika teman baru dari daerah lain berbicara dengan logat khasnya, sikap yang tepat adalah …",
     "mendengarkan dengan baik dan tidak menertawakannya",
     ["menirukan logatnya untuk bahan ejekan", "memintanya tidak usah berbicara", "menjauhinya saat istirahat"],
     "Logat daerah adalah kekayaan identitas yang patut dihormati."),
    ("Di sekolah ada acara pentas seni budaya Nusantara. Sikap menghargai perbedaan saat menonton adalah …",
     "menyaksikan semua penampilan daerah dengan tertib dan memberi tepuk tangan",
     ["hanya menonton tarian daerah sendiri lalu pulang", "mengejek pakaian adat daerah lain",
      "membuat gaduh saat tarian daerah lain tampil"],
     "Mengapresiasi seni daerah lain menumbuhkan cinta tanah air dan persatuan."),
    ("Toleransi beragama dalam kehidupan bertetangga diwujudkan dengan cara …",
     "saling menghormati perayaan hari besar dan menjaga ketenangan saat ibadah",
     ["mencampuradukkan tata cara ibadah semua agama", "melarang tetangga merayakan hari besarnya",
      "memaksa tetangga mengikuti keyakinan kita"],
     "Toleransi berarti saling menghormati kebebasan beribadah tanpa saling mengganggu."),
    ("Lambang negara Indonesia yang di dadanya terdapat perisai lima sila Pancasila adalah …",
     "Garuda Pancasila", ["Bintang Tunggal", "Pohon Beringin", "Padi dan Kapas"],
     "Garuda Pancasila adalah lambang negara Republik Indonesia."),
    ("Menghargai perbedaan pendapat saat berdiskusi di kelas dapat dilakukan dengan cara …",
     "mendengarkan pendapat teman sampai selesai tanpa memotong pembicaraan",
     ["langsung membantah dengan suara keras", "meninggalkan ruangan jika usul tidak diterima",
      "menertawakan usulan teman"],
     "Menghargai pendapat orang lain adalah kunci musyawarah yang rukun."),
    ("Perbedaan makanan kesukaan, hobi, dan suku di antara teman sekelas seharusnya membuat kita …",
     "saling melengkapi dan belajar hal baru satu sama lain",
     ["membentuk kelompok yang saling bermusuhan", "merasa paling benar sendiri", "enggan bekerja sama"],
     "Keberagaman adalah kekayaan yang memperluas wawasan jika disikapi dengan positif."),
    ("Nilai persatuan dan toleransi dalam menghadapi keberagaman di Indonesia paling erat kaitannya dengan …",
     "semboyan Bhinneka Tunggal Ika dan Pancasila",
     ["persaingan antardaerah", "larangan mengenal budaya lain", "sistem barter"],
     "Pancasila dan Bhinneka Tunggal Ika menjadi pedoman hidup rukun dalam keberagaman."),
]


# ======================================== Bab 1C · perangkat desa dan kelurahan

PERANGKAT = {
    "Kepala Desa": "memimpin penyelenggaraan pemerintahan desa dan dipilih langsung oleh warga desa",
    "Lurah": "memimpin pemerintahan kelurahan dan merupakan ASN/PNS yang diangkat oleh bupati atau wali kota",
    "Sekretaris Desa": "membantu kepala desa di bidang administrasi, surat-menyurat, dan pengelolaan arsip desa",
    "Kepala Dusun (Kadus)": "membantu kepala desa menjalankan pemerintahan di wilayah bagian desa (dusun)",
    "Ketua RT": "membantu pelayanan warga, kerukunan, dan pendataan penduduk di tingkat Rukun Tetangga",
    "Ketua RW": "mengkoordinasikan beberapa Rukun Tetangga (RT) di wilayahnya",
    "BPD (Badan Permusyawaratan Desa)": "menampung aspirasi warga desa serta membahas peraturan desa bersama kepala desa",
    "Camat": "memimpin wilayah kecamatan yang membawahi beberapa desa atau kelurahan",
}


def p_perangkat(r):
    nama = r.choice(list(PERANGKAT))
    if r.random() < 0.5:
        return teks_pilihan(
            r, f"Pejabat atau lembaga yang bertugas {PERANGKAT[nama]} adalah …", nama,
            r.sample([n for n in PERANGKAT if n != nama], 3),
            f"{nama} bertugas {PERANGKAT[nama]}.")
    return teks_pilihan(
        r, f"Tugas utama {nama} adalah …", PERANGKAT[nama],
        r.sample([d for n, d in PERANGKAT.items() if n != nama], 3),
        f"Tugas {nama} yaitu {PERANGKAT[nama]}.")


LEMBAGA_DESA = {
    "Posyandu": "memberikan layanan kesehatan dasar bagi ibu hamil, bayi, balita, dan lansia di lingkungan warga",
    "Karang Taruna": "wadah organisasi pemuda desa atau kelurahan untuk kegiatan sosial, olahraga, dan keterampilan",
    "PKK (Pemberdayaan Kesejahteraan Keluarga)": "menggerakkan keluarga dan ibu-ibu dalam kegiatan kesejahteraan, gizi, dan kebersihan",
    "Linmas / Hansip": "membantu menjaga keamanan, ketertiban, dan perlindungan masyarakat di lingkungan desa atau kelurahan",
    "LPM (Lembaga Pemberdayaan Masyarakat)": "membantu merencanakan dan menggerakkan partisipasi warga dalam pembangunan desa atau kelurahan",
    "BUMDes": "badan usaha milik desa yang mengelola potensi ekonomi untuk meningkatkan kesejahteraan warga desa",
}


def p_lembaga_desa(r):
    nama = r.choice(list(LEMBAGA_DESA))
    if r.random() < 0.5:
        return teks_pilihan(
            r, f"Lembaga di desa atau kelurahan yang berperan {LEMBAGA_DESA[nama]} adalah …", nama,
            r.sample([n for n in LEMBAGA_DESA if n != nama], 3),
            f"{nama} berperan {LEMBAGA_DESA[nama]}.")
    return teks_pilihan(
        r, f"Peran {nama} di lingkungan desa atau kelurahan adalah …", LEMBAGA_DESA[nama],
        r.sample([d for n, d in LEMBAGA_DESA.items() if n != nama], 3),
        f"{nama} bertugas {LEMBAGA_DESA[nama]}.")


CIRI_DESA_KEL = {
    "desa": [
        "dipimpin oleh seorang Kepala Desa yang dipilih langsung oleh masyarakat melalui Pilkades",
        "memiliki Badan Permusyawaratan Desa (BPD) sebagai mitra pemerintah desa",
        "wilayahnya umumnya berada di perdesaan dengan hak asal-usul dan adat setempat",
        "bagian wilayah di bawahnya biasanya disebut dusun",
        "masa jabatan pemimpinnya ditentukan berdasarkan hasil pemilihan warga desa",
        "mengelola anggaran dana desa bersama masyarakat melalui musyawarah desa",
    ],
    "kelurahan": [
        "dipimpin oleh seorang Lurah yang berstatus Aparatur Sipil Negara (PNS)",
        "pemimpinnya diangkat oleh bupati atau wali kota, bukan dipilih langsung melalui pemilu",
        "umumnya berada di wilayah perkotaan yang padat penduduk",
        "merupakan perangkat kecamatan yang bertanggung jawab kepada camat",
        "tidak memiliki Badan Permusyawaratan Desa (BPD)",
        "staf administrasinya terdiri atas pegawai negeri sipil (ASN)",
    ],
}

p_ciri_desa_kel = _pilih_satu(
    CIRI_DESA_KEL, "Berikut ini yang merupakan ciri pemerintahan {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah ciri khas {nama}.')


_DESA_KEL = [
    ("Pemimpin pemerintahan tingkat desa disebut …", "Kepala Desa",
     ["Lurah", "Camat", "Gubernur"],
     "Desa dipimpin oleh Kepala Desa yang dipilih langsung oleh warganya."),
    ("Pemimpin pemerintahan tingkat kelurahan disebut …", "Lurah",
     ["Kepala Desa", "Bupati", "Kepala Dusun"],
     "Kelurahan dipimpin oleh seorang Lurah berstatus PNS/ASN."),
    ("Perbedaan cara pengangkatan Kepala Desa dan Lurah adalah …",
     "Kepala Desa dipilih langsung warga desa, sedangkan Lurah diangkat bupati atau wali kota",
     ["Kepala Desa diangkat presiden, sedangkan Lurah dipilih siswa",
      "Lurah dipilih langsung warga, sedangkan Kepala Desa ditunjuk camat",
      "keduanya tidak memiliki pemimpin"],
     "Kepala Desa dipilih melalui pemilihan kepala desa (Pilkades), sedangkan Lurah adalah ASN yang diangkat."),
    ("Urutan wilayah pemerintahan dari yang terkecil ke yang lebih besar adalah …",
     "RT → RW → Desa/Kelurahan → Kecamatan",
     ["Kecamatan → Desa/Kelurahan → RW → RT",
      "Desa/Kelurahan → RT → RW → Kecamatan",
      "RW → RT → Kecamatan → Desa/Kelurahan"],
     "Beberapa keluarga membentuk RT, beberapa RT membentuk RW, lalu Desa/Kelurahan, dan Kecamatan."),
    ("Kepanjangan dari RT dan RW dalam lingkungan tempat tinggal adalah …",
     "Rukun Tetangga dan Rukun Warga",
     ["Rumah Tangga dan Rumah Warga", "Rapat Tetangga dan Rapat Warga", "Ruang Tamu dan Ruang Warga"],
     "RT = Rukun Tetangga, RW = Rukun Warga."),
    ("Beberapa desa atau kelurahan bergabung membentuk wilayah yang lebih besar, yaitu …", "kecamatan",
     ["provinsi", "dusun", "RT"],
     "Kecamatan membawahi beberapa desa dan/atau kelurahan serta dipimpin oleh Camat."),
    ("Lembaga di desa yang berfungsi menampung aspirasi warga dan bermitra dengan Kepala Desa disebut …",
     "BPD (Badan Permusyawaratan Desa)", ["DPR RI", "KPU", "MK"],
     "BPD menyalurkan aspirasi masyarakat desa dan membahas peraturan desa bersama Kepala Desa."),
    ("Dalam struktur perangkat desa, pihak yang membantu Kepala Desa dalam urusan administrasi dan surat-menyurat adalah …",
     "Sekretaris Desa", ["Ketua Karang Taruna", "Penjaga Sekolah", "Dokter Puskesmas"],
     "Sekretaris Desa memimpin sekretariat desa untuk urusan administrasi, keuangan, dan perencanaan."),
    ("Kantor tempat warga mengurus surat pengantar kependudukan seperti domisili di tingkat desa disebut …",
     "kantor balai desa", ["kantor pos", "stasiun kereta", "gedung olahraga"],
     "Pelayanan administrasi warga desa dilaksanakan di kantor kepala desa / balai desa."),
    ("Wilayah kelurahan berada di bawah koordinasi dan bertanggung jawab langsung kepada …", "Camat",
     ["Presiden", "Ketua RT", "Kepala Sekolah"],
     "Kelurahan adalah perangkat daerah kabupaten/kota yang berada di bawah kecamatan (Camat)."),
    ("Dalam perangkat desa terdapat Kaur (Kepala Urusan) dan Kasi (Kepala Seksi) yang bertugas membantu …",
     "Kepala Desa dalam bidang administrasi dan pelayanan masyarakat",
     ["Gubernur di tingkat provinsi", "Presiden di ibu kota negara", "guru di dalam kelas"],
     "Kaur membantu di bidang kesekretariatan, sedangkan Kasi membantu pelaksanaan teknis seperti pemerintahan dan kesejahteraan."),
    ("Kepanjangan dari ASN atau PNS yang menjadi status kepegawaian seorang Lurah adalah …",
     "Aparatur Sipil Negara / Pegawai Negeri Sipil",
     ["Anggota Sekolah Nasional", "Asosiasi Siswa Nusantara", "Alat Satuan Negara"],
     "Lurah adalah pegawai pemerintah berstatus ASN/PNS."),
    ("Jika keluarga baru pindah ke sebuah kelurahan, langkah awal yang tepat untuk melapor adalah menemui …",
     "Ketua RT dan Ketua RW setempat",
     ["Gubernur langsung", "Kepala Sekolah", "Menteri Pendidikan"],
     "Warga baru melapor kepada Ketua RT/RW agar tercatat dalam data kependudukan lingkungan."),
    ("Musyawarah di tingkat desa yang melibatkan Kepala Desa, BPD, dan tokoh masyarakat disebut …",
     "Musyawarah Desa (Musdes)", ["Ujian Nasional", "Upacara Bendera", "Pekan Olahraga"],
     "Musyawarah Desa membahas hal-hal strategis untuk pembangunan dan kepentingan warga desa."),
    ("Contoh layanan yang bisa diurus masyarakat di kantor desa atau kelurahan adalah …",
     "surat keterangan domisili dan surat pengantar pembuatan KTP atau KK",
     ["tiket pesawat terbang", "ijazah kelulusan SD", "surat izin mengemudi (SIM)"],
     "Kantor desa/kelurahan melayani administrasi kependudukan dasar warga setempat."),
    ("Bagian wilayah di dalam sebuah desa yang dipimpin oleh Kepala Dusun (Kadus) disebut …", "dusun",
     ["provinsi", "kabupaten", "negara"],
     "Desa biasanya terbagi menjadi beberapa dusun yang masing-masing dipimpin Kepala Dusun."),
]


# =================================== Bab 1D · menjelajah lingkungan tempat tinggal

LINGKUNGAN_JENIS = {
    "kenampakan alam": [
        "sungai yang mengalir di pinggir desa", "gunung dan perbukitan", "pantai dan laut",
        "danau alami", "hutan lindung", "air terjun", "lembah hijau", "teluk",
        "dataran tinggi", "padang rumput alami",
    ],
    "kenampakan buatan": [
        "jalan raya beraspal", "jembatan penghubung antardesa", "gedung sekolah",
        "pasar tradisional dan minimarket", "puskesmas atau klinik kesehatan",
        "taman bermain warga", "waduk atau bendungan buatan", "kantor balai desa",
        "pos ronda (siskamling)", "stasiun dan terminal bus",
    ],
}

p_jenis_lingkungan = _pilih_satu(
    LINGKUNGAN_JENIS, "Berikut ini yang merupakan contoh {nama} di lingkungan sekitar adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh {nama}.')


FASILITAS = {
    "Puskesmas": "memberikan pelayanan kesehatan, imunisasi, dan pengobatan dasar bagi warga",
    "Sekolah": "tempat anak-anak menuntut ilmu dan belajar bersama guru",
    "Pasar": "tempat warga melakukan kegiatan jual beli kebutuhan sehari-hari",
    "Pos ronda (Poskamling)": "tempat warga berjaga secara bergiliran untuk menjaga keamanan lingkungan malam hari",
    "Balai desa atau kantor kelurahan": "tempat pelayanan administrasi dan musyawarah masyarakat setempat",
    "Taman lingkungan": "ruang terbuka hijau tempat warga berolahraga, bersantai, dan anak-anak bermain",
    "Tempat ibadah": "tempat masyarakat menjalankan ibadah sesuai agama dan kepercayaannya",
    "Perpustakaan umum atau taman baca": "tempat masyarakat membaca dan meminjam buku untuk menambah pengetahuan",
}


def p_fasilitas(r):
    nama = r.choice(list(FASILITAS))
    if r.random() < 0.5:
        return teks_pilihan(
            r, f"Fasilitas umum di lingkungan sekitar yang berfungsi untuk {FASILITAS[nama]} adalah …", nama,
            r.sample([n for n in FASILITAS if n != nama], 3),
            f"{nama} berfungsi untuk {FASILITAS[nama]}.")
    return teks_pilihan(
        r, f"Fungsi fasilitas umum berupa {nama} di lingkungan tempat tinggal adalah …", FASILITAS[nama],
        r.sample([d for n, d in FASILITAS.items() if n != nama], 3),
        f"{nama} digunakan untuk {FASILITAS[nama]}.")


SIKAP_LINGKUNGAN = {
    "menjaga lingkungan dan fasilitas umum": [
        "membuang sampah pada tempatnya sesuai jenis sampah",
        "tidak mencoret-coret dinding sekolah, jembatan, atau pos ronda",
        "ikut kerja bakti membersihkan selokan agar tidak tersumbat",
        "merawat tanaman di taman lingkungan dan tidak memetik bunga sembarangan",
        "menggunakan alat permainan di taman dengan tertib agar tidak cepat rusak",
        "menghemat penggunaan air bersih dan listrik di fasilitas umum",
        "menanam pohon di halaman atau sekitar rumah agar udara sejuk",
        "menjaga kebersihan sungai dengan tidak membuang sampah ke aliran air",
    ],
    "merusak lingkungan dan fasilitas umum": [
        "membuang sampah plastik ke selokan atau sungai",
        "mencoret-coret tembok halte bus dan dinding balai desa",
        "merusak ayunan atau bangku di taman bermain warga",
        "menginjak-injak tanaman hias di taman kota",
        "membiarkan keran air di tempat umum terbuka terus-menerus",
        "membakar sampah plastik sembarangan hingga asap mengganggu tetangga",
        "menebang pohon peneduh di pinggir jalan tanpa izin",
        "membuang bungkus jajanan di jalan saat berjalan kaki",
    ],
}

p_sikap_lingkungan = _pilih_satu(
    SIKAP_LINGKUNGAN, "Berikut ini yang merupakan perilaku {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" termasuk perilaku {nama}.')


_MENJELAJAH = [
    ("Segala sesuatu yang ada di sekitar tempat tinggal kita, baik alam maupun buatan manusia, disebut …",
     "lingkungan sekitar", ["tata tertib", "identitas diri", "bahasa persatuan"],
     "Lingkungan sekitar mencakup kenampakan alam, buatan, serta masyarakat yang hidup di dalamnya."),
    ("Sarana yang dibangun untuk digunakan bersama oleh seluruh warga masyarakat disebut …",
     "fasilitas umum", ["barang pribadi", "harta warisan", "kebutuhan tersier"],
     "Fasilitas umum (jalan, taman, puskesmas, jembatan) adalah milik bersama yang harus dijaga bersama."),
    ("Perbedaan antara lingkungan alam dan lingkungan buatan adalah …",
     "lingkungan alam terbentuk secara alami, sedangkan lingkungan buatan dibuat oleh manusia",
     ["lingkungan alam dibuat manusia, sedangkan lingkungan buatan tercipta sendiri",
      "lingkungan alam hanya ada di kota, lingkungan buatan hanya di laut",
      "keduanya tidak bermanfaat bagi manusia"],
     "Gunung dan sungai terbentuk alami; jalan, jembatan, dan gedung dibuat manusia."),
    ("Mengapa kita perlu mengenal lingkungan sekitar tempat tinggal kita?",
     "agar mengetahui potensi, fasilitas umum, dan cara ikut menjaga kebersihan serta keamanannya",
     ["agar bisa merusak fasilitas yang jarang dijaga", "supaya tidak perlu berteman dengan tetangga",
      "agar dapat membuang sampah di tempat tersembunyi"],
     "Mengenal lingkungan menumbuhkan rasa memiliki dan kepedulian terhadap sekitar."),
    ("Siapakah yang bertanggung jawab menjaga kebersihan dan keutuhan fasilitas umum di desa atau kelurahan?",
     "seluruh warga masyarakat bersama pemerintah setempat",
     ["hanya petugas kebersihan saja", "hanya Kepala Desa atau Lurah seorang diri", "warga dari desa lain saja"],
     "Fasilitas umum dipakai bersama, sehingga seluruh warga bertanggung jawab merawatnya."),
    ("Dampak jika warga sering membuang sampah ke sungai atau selokan adalah …",
     "aliran air tersumbat sehingga mudah terjadi banjir dan air menjadi tercemar",
     ["air sungai menjadi lebih jernih", "ikan semakin banyak dan sehat", "jalan raya menjadi lebih bersih"],
     "Sampah menyumbat saluran air dan mencemari lingkungan."),
    ("Kegiatan menanam pohon di sekitar lingkungan tempat tinggal bermanfaat untuk …",
     "membuat udara lebih sejuk, menyerap air hujan, dan mencegah banjir",
     ["menghalangi jalan warga", "membuat lingkungan menjadi gersang", "mengurangi oksigen"],
     "Pohon menghasilkan oksigen dan akarnya membantu menyerap air hujan ke dalam tanah."),
    ("Tindakan mencoret-coret tembok fasilitas umum seperti jembatan atau halte secara sembarangan disebut …",
     "vandalisme (perusakan fasilitas umum)", ["gotong royong", "musyawarah", "pelestarian"],
     "Vandalisme merusak keindahan dan kenyamanan fasilitas milik bersama."),
    ("Memilah sampah organik (sisa makanan/daun) dan anorganik (plastik/botol) bertujuan untuk …",
     "memudahkan pengolahan kompos dan daur ulang sampah",
     ["membuat tempat sampah lebih penuh", "mencampur semua limbah", "mempersulit petugas kebersihan"],
     "Sampah organik dapat dijadikan kompos, sedangkan sampah anorganik dapat didaur ulang."),
    ("Manfaat adanya jembatan di lingkungan desa yang dilalui sungai adalah …",
     "memudahkan warga menyeberangi sungai dan melancarkan kegiatan sehari-hari",
     ["menghentikan aliran sungai", "membuat perjalanan semakin jauh", "mengurangi lahan sekolah"],
     "Jembatan menghubungkan dua wilayah terpisah sungai untuk akses sekolah, pasar, dan warga."),
    ("Ketika melihat teman hendak membuang bungkus makanan di taman warga, sikap yang baik adalah …",
     "mengingatkannya dengan sopan agar membuang sampah di tempat sampah",
     ["ikut membuang sampah di rumput", "membiarkannya karena bukan halaman rumah kita",
      "memarahinya dengan kata-kata kasar"],
     "Mengingatkan dengan sopan menumbuhkan kesadaran menjaga lingkungan bersama."),
    ("Contoh lingkungan alam yang banyak dimanfaatkan petani untuk mengairi sawah adalah …",
     "sungai dan mata air", ["jalan tol", "gedung bertingkat", "jembatan layang"],
     "Air sungai dan mata air alami dimanfaatkan untuk irigasi pertanian."),
    ("Ketika menjelajah lingkungan sekitar bersama kelompok, sikap yang perlu diterapkan adalah …",
     "tertib, sopan kepada warga, dan tidak merusak tanaman atau barang di sekitar",
     ["berlari-lari di tengah jalan raya", "memetik buah milik warga tanpa izin",
      "berteriak-teriak mengganggu tetangga"],
     "Pengamatan lingkungan dilakukan dengan tertib, aman, dan menghormati warga setempat."),
    ("Contoh tempat umum yang berperan menyediakan layanan kesehatan bagi warga di tingkat kecamatan atau kelurahan adalah …",
     "Puskesmas", ["Stasiun", "Pasar Hewan", "Terminal"],
     "Puskesmas (Pusat Kesehatan Masyarakat) melayani pemeriksaan kesehatan dan imunisasi warga."),
]


# ======================================== Bab 2A · aturan di lingkungan sekitar

ATURAN_TEMPAT = {
    "di rumah": [
        "merapikan tempat tidur setelah bangun pagi",
        "berpamitan kepada orang tua sebelum berangkat ke sekolah",
        "meletakkan sepatu dan tas pada tempatnya setelah pulang sekolah",
        "belajar pada waktu yang sudah dijadwalkan setiap malam",
        "membantu orang tua membersihkan rumah sesuai pembagian tugas",
        "mengucapkan salam saat masuk atau keluar rumah",
        "mematikan televisi dan lampu sebelum tidur malam",
        "makan bersama keluarga dengan tertib dan berdoa terlebih dahulu",
    ],
    "di sekolah": [
        "datang ke sekolah sebelum bel masuk berbunyi",
        "memakai seragam sekolah lengkap dan rapi sesuai jadwal hari",
        "mengikuti upacara bendera hari Senin dengan khidmat",
        "melaksanakan tugas piket kebersihan kelas sesuai jadwal",
        "mendengarkan penjelasan guru dengan tenang dan tidak gaduh",
        "meminta izin kepada guru apabila hendak ke kamar kecil saat pelajaran",
        "mengembalikan buku perpustakaan tepat waktu",
        "mengerjakan ulangan dengan jujur tanpa menyontek",
    ],
    "di masyarakat": [
        "ikut serta dalam kerja bakti membersihkan lingkungan sekitar",
        "tamu yang menginap lebih dari 24 jam wajib melapor kepada Ketua RT",
        "menjaga ketenangan lingkungan pada malam hari agar tidak mengganggu tetangga",
        "membuang sampah di tempat sampah lingkungan yang telah disediakan",
        "mengikuti kegiatan ronda malam bagi warga dewasa sesuai jadwal",
        "tidak memarkir kendaraan menghalangi jalan umum atau gerbang tetangga",
        "menghormati warga yang sedang melaksanakan kegiatan adat atau ibadah",
        "menjaga kebersihan dan keutuhan fasilitas umum milik warga",
    ],
    "di jalan raya": [
        "berhenti saat lampu lalu lintas menyala merah",
        "menyeberang jalan melalui zebra cross atau jembatan penyeberangan",
        "memakai helm berstandar SNI saat dibonceng sepeda motor",
        "berjalan kaki di trotoar sebelah kiri dan tidak bermain di badan jalan",
        "mematuhi rambu larangan parkir dan rambu lalu lintas lainnya",
        "menggunakan sabuk pengaman saat naik mobil",
        "tidak menerobos palang pintu perlintasan kereta api",
        "mendahulukan pejalan kaki yang sedang menyeberang di zebra cross",
    ],
}

p_tempat_aturan = _golongkan(
    ATURAN_TEMPAT, 'Aturan "{contoh}" berlaku di lingkungan …',
    lambda nama, contoh: f'"{contoh.capitalize()}" merupakan contoh aturan {nama}.')

p_contoh_aturan = _pilih_satu(
    ATURAN_TEMPAT, "Berikut ini yang merupakan contoh aturan {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah aturan yang berlaku {nama}.')


NORMA = {
    "norma agama": [
        "beribadah sesuai ajaran agama dan menjauhi larangan Tuhan",
        "berdoa sebelum dan sesudah melakukan kegiatan",
        "bersyukur kepada Tuhan dan berkata jujur sesuai perintah kitab suci",
        "menghormati orang tua sebagaimana diajarkan dalam agama",
    ],
    "norma kesusilaan": [
        "berkata jujur karena dorongan hati nurani meski tidak ada yang melihat",
        "merasa bersalah dan meminta maaf setelah berbuat salah kepada teman",
        "mengembalikan barang temuan kepada pemiliknya dengan tulus",
        "berempati dan menolong orang yang kesusahan dari panggilan hati nurani",
    ],
    "norma kesopanan": [
        "mengucapkan permisi dan membungkuk sedikit saat berjalan di depan orang yang lebih tua",
        "mengucapkan terima kasih saat menerima bantuan dan tolong saat meminta bantuan",
        "makan tidak sambil berbicara keras atau mengecap",
        "menyapa guru dan tetangga dengan bahasa yang santun",
    ],
    "norma hukum": [
        "mematuhi lampu lalu lintas dan memakai helm saat berkendara di jalan raya",
        "memiliki SIM bagi pengendara kendaraan bermotor yang sudah cukup umur",
        "dilarang mencuri atau merusak barang milik orang lain sesuai undang-undang",
        "membayar pajak tepat waktu sesuai peraturan negara",
    ],
}

p_golong_norma = _golongkan(
    NORMA, 'Perilaku "{contoh}" merupakan contoh pelaksanaan …',
    lambda nama, contoh: f"Perilaku tersebut termasuk {nama}.")

p_contoh_norma = _pilih_satu(
    NORMA, "Berikut ini yang merupakan contoh pelaksanaan {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh {nama}.')


_ATURAN = [
    ("Ketentuan atau petunjuk yang dibuat untuk mengatur perilaku agar kehidupan berjalan tertib disebut …",
     "aturan", ["hadiah", "hobi", "identitas"],
     "Aturan adalah pedoman bertindak yang disepakati agar tercipta ketertiban dan kenyamanan."),
    ("Tujuan utama dibuatnya aturan di rumah, sekolah, maupun masyarakat adalah …",
     "menciptakan kehidupan yang tertib, aman, nyaman, dan rukun",
     ["membatasi kebebasan anak untuk bermain", "membuat suasana menjadi tegang",
      "memberi hukuman sebanyak-banyaknya"],
     "Aturan dibuat demi kebaikan bersama agar semua orang merasa aman dan nyaman."),
    ("Perbedaan aturan tertulis dan aturan tidak tertulis adalah …",
     "aturan tertulis dicatat resmi dalam dokumen/papan tata tertib, sedangkan tidak tertulis berupa kebiasaan lisan",
     ["aturan tertulis hanya di rumah, aturan tidak tertulis hanya di jalan raya",
      "aturan tidak tertulis boleh dilanggar kapan saja",
      "aturan tertulis tidak memiliki tujuan"],
     "Contoh aturan tertulis: tata tertib sekolah & UU; contoh tidak tertulis: kebiasaan sopan santun."),
    ("Contoh aturan TERTULIS di lingkungan sekolah adalah …",
     "tata tertib sekolah yang ditempel di dinding kelas",
     ["kebiasaan menyapa teman sambil tersenyum", "adat makan bersama keluarga",
      "kebiasaan mengetuk pintu rumah tetangga"],
     "Tata tertib sekolah dicatat secara tertulis dan diketahui seluruh warga sekolah."),
    ("Contoh aturan TIDAK TERTULIS di lingkungan masyarakat adalah …",
     "mengucapkan permisi saat lewat di depan orang yang lebih tua",
     ["rambu lalu lintas di jalan raya", "peraturan perundang-undangan", "tata tertib perpustakaan tertulis"],
     "Kebiasaan sopan santun hidup di masyarakat secara turun-temurun tanpa selalu dibukukan."),
    ("Norma yang bersumber dari wahyu atau ajaran Tuhan Yang Maha Esa disebut norma …", "agama",
     ["kesopanan", "hukum", "adat"],
     "Norma agama berasal dari perintah dan larangan Tuhan yang tertulis dalam kitab suci."),
    ("Norma yang bersumber dari suara hati nurani manusia tentang baik dan buruk disebut norma …", "kesusilaan",
     ["hukum", "kesopanan", "lalu lintas"],
     "Norma kesusilaan bersumber dari hati nurani; pelanggarnya merasa menyesal atau bersalah."),
    ("Norma yang bersumber dari pergaulan dan tata krama masyarakat setempat disebut norma …", "kesopanan",
     ["hukum", "agama", "kesusilaan"],
     "Norma kesopanan mengatur tata krama dalam bergaul, berpakaian, dan bertutur kata."),
    ("Norma yang dibuat oleh lembaga negara yang berwenang dan memiliki sanksi tegas (denda/penjara) adalah norma …",
     "hukum", ["kesopanan", "kesusilaan", "kebiasaan"],
     "Norma hukum bersifat mengikat, tertulis, dan memiliki sanksi tegas dari aparat negara."),
    ("Sanksi bagi seseorang yang melanggar norma kesopanan di masyarakat biasanya berupa …",
     "teguran, cemoohan, atau dikucilkan dari pergaulan",
     ["hukuman penjara", "denda tilang polisi", "diberi hadiah"],
     "Pelanggaran kesopanan mendapat sanksi sosial seperti teguran atau rasa malu."),
    ("Sanksi bagi pelanggar norma kesusilaan yang berasal dari dalam diri sendiri adalah …",
     "perasaan bersalah, malu, dan penyesalan di hati nurani",
     ["surat tilang", "hukuman kurungan", "piagam penghargaan"],
     "Karena bersumber dari hati nurani, pelanggaran kesusilaan menimbulkan rasa bersalah."),
    ("Arti warna lampu lalu lintas merah, kuning, dan hijau secara berurutan adalah …",
     "berhenti, hati-hati, jalan",
     ["jalan, berhenti, hati-hati", "hati-hati, jalan, berhenti", "berhenti, jalan, hati-hati"],
     "Merah = berhenti, kuning = bersiap/hati-hati, hijau = boleh berjalan."),
    ("Akibat yang terjadi jika tidak ada aturan di kelas adalah …",
     "suasana kelas menjadi kacau dan kegiatan belajar terganggu",
     ["semua siswa menjadi lebih fokus belajar", "kelas otomatis bersih sendiri", "nilai semua siswa naik"],
     "Tanpa aturan, siswa sulit belajar dengan tenang dan tertib."),
    ("Aturan di rumah dibuat oleh orang tua bersama anggota keluarga agar …",
     "kehidupan keluarga rukun, disiplin, dan saling menghormati",
     ["anak tidak boleh beristirahat", "orang tua tidak perlu bekerja", "rumah selalu sepi"],
     "Aturan keluarga melatih kemandirian, tanggung jawab, dan kerukunan di rumah."),
    ("Siapakah yang wajib mematuhi tata tertib di sekolah?",
     "seluruh warga sekolah (siswa, guru, dan karyawan)",
     ["hanya siswa kelas 1 sampai 3 saja", "hanya ketua kelas saja", "hanya penjaga sekolah saja"],
     "Aturan berlaku untuk semua warga sekolah tanpa terkecuali."),
    ("Jika sebuah aturan di rumah atau sekolah dilanggar, tujuan pemberian sanksi yang mendidik adalah …",
     "agar pelanggar menyadari kesalahannya dan tidak mengulanginya lagi",
     ["untuk mempermalukan pelanggar di depan umum", "agar pelanggar takut masuk sekolah",
      "untuk membalas dendam"],
     "Sanksi mendidik melatih rasa tanggung jawab dan perbaikan sikap."),
]


# =================================== Bab 2B · membuat dan melaksanakan aturan

SIKAP_DISIPLIN = {
    "disiplin dan taat aturan": [
        "bangun pagi tepat waktu sehingga tidak terlambat datang ke sekolah",
        "mengerjakan pekerjaan rumah (PR) sebelum bermain",
        "melaksanakan jadwal piket kelas tanpa harus disuruh guru",
        "mengantre dengan sabar saat membeli makanan di kantin",
        "memakai helm dan mematuhi rambu lalu lintas saat bepergian",
        "mengembalikan alat belajar atau buku pinjaman tepat waktu",
        "menjaga ketenangan saat membaca di perpustakaan",
        "membuang sampah di tempat sampah meski tidak ada orang yang mengawasi",
        "mengikuti kesepakatan kelas yang sudah diputuskan bersama",
        "merapikan kembali mainan dan buku setelah selesai digunakan",
    ],
    "tidak disiplin dan melanggar aturan": [
        "sering datang terlambat ke sekolah karena bangun kesiangan",
        "tidak melaksanakan tugas piket kelas dan langsung pulang",
        "menyerobot antrean di kantin agar cepat dilayani",
        "bermain gawai hingga larut malam sampai lupa mengerjakan PR",
        "menyontek pekerjaan teman saat ulangan berlangsung",
        "bercanda dan mengobrol keras saat upacara bendera",
        "meninggalkan meja belajar dalam keadaan berantakan",
        "menerobos lampu merah saat jalanan terlihat sepi",
        "tidak memakai seragam sesuai ketentuan hari di sekolah",
        "melanggar kesepakatan kelas begitu guru keluar ruangan",
    ],
}

p_sikap_disiplin = _pilih_satu(
    SIKAP_DISIPLIN, "Berikut ini yang merupakan contoh sikap {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh sikap {nama}.')


SIKAP_MUSYAWARAH = {
    "sesuai aturan musyawarah": [
        "mengacungkan tangan terlebih dahulu sebelum menyampaikan pendapat",
        "mendengarkan usulan teman dengan tenang hingga selesai",
        "menerima keputusan bersama dengan lapang dada walau usul kita tidak terpilih",
        "menyampaikan pendapat dengan bahasa yang sopan dan jelas",
        "mengutamakan kepentingan seluruh anggota kelas di atas kepentingan pribadi",
        "melaksanakan aturan hasil kesepakatan bersama dengan penuh tanggung jawab",
        "menghargai suara terbanyak apabila mufakat belum tercapai",
        "tidak memotong pembicaraan saat teman sedang mengemukakan ide",
    ],
    "tidak sesuai aturan musyawarah": [
        "memaksakan pendapat sendiri agar selalu diikuti semua teman",
        "marah dan meninggalkan ruangan karena usulnya tidak diterima",
        "memotong pembicaraan teman yang berbeda pendapat",
        "menolak melaksanakan keputusan bersama yang sudah disepakati",
        "mengejek usulan teman yang dianggap kurang menarik",
        "mengobrol sendiri dan tidak memperhatikan jalannya musyawarah",
        "membuat aturan sepihak tanpa berdiskusi dengan anggota lain",
        "hanya mau menyetujui usulan dari sahabat dekatnya saja",
    ],
}

p_sikap_musyawarah = _pilih_satu(
    SIKAP_MUSYAWARAH, "Dalam membuat kesepakatan kelas, sikap yang {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" termasuk sikap yang {nama}.')


_BUAT_ATURAN = [
    ("Cara terbaik untuk membuat kesepakatan atau aturan kelas agar diterima semua siswa adalah melalui …",
     "musyawarah bersama", ["paksaan satu orang", "undian acak", "pertengkaran"],
     "Musyawarah melibatkan seluruh anggota agar aturan adil dan dilaksanakan dengan sukarela."),
    ("Kegiatan membuat aturan bersama melalui musyawarah mencerminkan pengamalan Pancasila sila ke-…", "4",
     ["1", "2", "3"],
     "Sila ke-4 Pancasila menekankan permusyawaratan untuk mencapai mufakat."),
    ("Keputusan yang disetujui secara bulat oleh seluruh peserta musyawarah disebut …", "mufakat",
     ["sanksi", "barter", "diskriminasi"],
     "Mufakat adalah kesepakatan bersama hasil musyawarah tanpa paksaan."),
    ("Apabila dalam musyawarah kelas tidak langsung tercapai mufakat, cara adil yang dapat ditempuh adalah …",
     "pemungutan suara terbanyak (voting)",
     ["membatalkan semua aturan", "membiarkan anak yang paling keras suaranya menang", "bertengkar di kelas"],
     "Voting (suara terbanyak) digunakan bila mufakat belum tercapai setelah berdiskusi."),
    ("Mengapa aturan kelas sebaiknya dibuat bersama-sama oleh guru dan seluruh siswa?",
     "agar semua siswa merasa memiliki dan bertanggung jawab melaksanakannya",
     ["agar aturan mudah dilanggar", "supaya guru tidak perlu mengajar", "agar hanya ketua kelas yang patuh"],
     "Keterlibatan dalam menyusun aturan menumbuhkan rasa tanggung jawab untuk menaatinya."),
    ("Sikap kita apabila usulan aturan kita tidak terpilih dalam musyawarah kelas adalah …",
     "menerima hasil keputusan bersama dengan lapang dada dan tetap melaksanakannya",
     ["menolak mematuhi aturan kelas", "memusuhi teman yang usulnya terpilih", "pindah kelas"],
     "Keputusan bersama wajib dihormati dan dilaksanakan oleh seluruh peserta musyawarah."),
    ("Contoh pelaksanaan aturan yang menunjukkan kesadaran diri (bukan karena takut dihukum) adalah …",
     "tetap tertib dan membuang sampah pada tempatnya meski tidak ada guru yang melihat",
     ["hanya diam saat guru berada di depan kelas", "memakai helm hanya jika melihat polisi",
      "mengerjakan piket hanya saat diawasi kepala sekolah"],
     "Disiplin sejati lahir dari kesadaran diri, bukan karena takut hukuman."),
    ("Contoh sanksi yang MENDIDIK bagi siswa yang lupa melaksanakan piket kelas adalah …",
     "melaksanakan tugas piket pengganti pada hari berikutnya sesuai kesepakatan",
     ["dilarang masuk kelas selama sebulan", "diejek oleh seluruh teman", "diminta membayar denda mahal"],
     "Sanksi mendidik bersifat adil, melatih tanggung jawab, dan tidak merendahkan siswa."),
    ("Manfaat membiasakan sikap disiplin sejak kecil bagi seorang pelajar adalah …",
     "terbiasa hidup teratur, mandiri, dan lebih mudah meraih cita-cita",
     ["tidak punya waktu bermain sama sekali", "menjadi takut pada aturan", "sulit bekerja sama"],
     "Disiplin melatih pengelolaan waktu, tanggung jawab, dan ketekunan."),
    ("Langkah pertama saat keluarga ingin menyusun jadwal dan aturan belajar di rumah adalah …",
     "berdiskusi bersama orang tua dan anggota keluarga mengenai waktu belajar dan bermain",
     ["membiarkan setiap orang bertindak sesuka hati", "melarang semua kegiatan bermain",
      "menunggu sampai nilai ulangan turun"],
     "Kesepakatan keluarga dibuat melalui diskusi agar semua anggota dapat menjalaninya."),
    ("Jika melihat teman lupa melaksanakan aturan kesepakatan kelas, sikap yang bijak adalah …",
     "mengingatkannya dengan bahasa yang baik dan ramah",
     ["langsung memarahinya di depan semua orang", "ikut melanggar aturan bersama", "menjauhinya"],
     "Saling mengingatkan secara santun membantu menjaga kedisiplinan bersama."),
    ("Hal yang harus dicantumkan agar kesepakatan kelas jelas dan mudah diingat semua siswa adalah …",
     "menuliskannya dengan kalimat singkat yang jelas lalu menempelkannya di dinding kelas",
     ["menyembunyikannya di dalam laci", "membuat kalimat yang sangat rumit", "hanya diingat oleh satu siswa"],
     "Kesepakatan kelas yang tertulis dan terpajang memudahkan semua siswa mengingatnya."),
    ("Anak yang selalu menepati janji, datang tepat waktu, dan mematuhi aturan disebut anak yang …",
     "disiplin dan bertanggung jawab", ["ceroboh", "egois", "pemalas"],
     "Disiplin adalah kepatuhan dan ketekunan menjalankan aturan dengan tanggung jawab."),
    ("Ketika kesepakatan kelas sudah ditandatangani atau disetujui bersama, aturan tersebut mengikat …",
     "semua anggota kelas tanpa terkecuali",
     ["hanya siswa yang mengusulkannya", "hanya siswa yang pernah melanggar", "hanya pengurus kelas"],
     "Setiap kesepakatan bersama berlaku adil bagi seluruh anggota."),
    ("Salah satu ciri aturan yang baik adalah …",
     "adil, jelas, mudah dipahami, dan bermanfaat bagi semua pihak",
     ["hanya menguntungkan satu orang", "sulit dimengerti", "sering diubah tanpa musyawarah"],
     "Aturan yang jelas dan adil mudah dipatuhi oleh semua anggota."),
    ("Saat bermusyawarah memilih kegiatan kelas, pemimpin musyawarah sebaiknya bersikap …",
     "adil, bijaksana, dan memberi kesempatan semua peserta berpendapat",
     ["memihak teman dekatnya saja", "langsung memutuskan sendiri tanpa diskusi", "melarang peserta bertanya"],
     "Pemimpin musyawarah menjaga diskusi tetap tertib, adil, dan demokratis."),
]


# =================================== Bab 2C · hak dan kewajiban

HAK_WAJIB_KEL = {
    "hak anak di rumah": [
        "mendapatkan kasih sayang dan perhatian dari orang tua",
        "mendapatkan makanan bergizi, pakaian, dan tempat tinggal yang layak",
        "mendapatkan perlindungan dan rasa aman di dalam keluarga",
        "mendapatkan waktu bermain dan beristirahat yang cukup",
        "mendapatkan bimbingan belajar dan perawatan saat sakit",
        "menyampaikan pendapat secara sopan dalam diskusi keluarga",
        "mendapatkan nama dan identitas diri dari orang tua",
    ],
    "kewajiban anak di rumah": [
        "menghormati, menyayangi, dan mematuhi nasihat orang tua",
        "membantu orang tua merapikan tempat tidur dan menjaga kebersihan rumah",
        "belajar dengan tekun dan mengerjakan tugas sekolah",
        "menjaga kerukunan dengan kakak dan adik",
        "menghemat penggunaan listrik dan air di rumah",
        "berpamitan kepada orang tua saat hendak keluar rumah",
        "menjaga nama baik keluarga di mana pun berada",
    ],
    "hak siswa di sekolah": [
        "mendapatkan pelajaran dan bimbingan dari guru dengan adil",
        "menggunakan fasilitas sekolah seperti perpustakaan dan ruang kelas",
        "bertanya kepada guru jika ada pelajaran yang belum dipahami",
        "mendapatkan nilai sesuai hasil usaha dan kerja keras sendiri",
        "bermain dan berteman dengan nyaman saat jam istirahat",
        "mendapatkan lingkungan belajar yang bersih, aman, dan tenang",
        "mengikuti kegiatan ekstrakurikuler sesuai minat dan bakat",
    ],
    "kewajiban siswa di sekolah": [
        "mematuhi tata tertib sekolah dan datang tepat waktu",
        "menghormati guru, karyawan, serta menyayangi sesama teman",
        "mengikuti pelajaran dengan tertib dan mengerjakan tugas sekolah",
        "melaksanakan piket kebersihan kelas sesuai jadwal",
        "menjaga kebersihan dan tidak merusak fasilitas sekolah",
        "memakai seragam sekolah sesuai aturan yang berlaku",
        "mengikuti upacara bendera dengan tertib dan khidmat",
    ],
}

p_golong_hak_wajib = _golongkan(
    HAK_WAJIB_KEL, '"{contoh}" merupakan contoh …',
    lambda nama, contoh: f'"{contoh.capitalize()}" termasuk {nama}.')

p_pilih_hak_wajib = _pilih_satu(
    HAK_WAJIB_KEL, "Berikut ini yang merupakan contoh {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh {nama}.')


HAK_WAJIB_MASY = {
    "hak di masyarakat": [
        "menggunakan fasilitas umum seperti jalan raya, taman, dan puskesmas",
        "hidup dengan aman, tenteram, dan nyaman di lingkungan tempat tinggal",
        "mendapatkan lingkungan yang bersih dan sehat",
        "mendapatkan pelayanan administrasi dari RT, RW, desa, atau kelurahan",
        "menjalankan ibadah dan tradisi sesuai keyakinan dengan tenang",
        "berpendapat dalam musyawarah lingkungan secara sopan",
    ],
    "kewajiban di masyarakat": [
        "ikut kerja bakti menjaga kebersihan lingkungan sekitar",
        "menjaga keamanan dan ketenangan lingkungan tempat tinggal",
        "menghormati tetangga yang berbeda suku, agama, dan kebiasaan",
        "merawat fasilitas umum dan tidak merusaknya",
        "mematuhi peraturan yang berlaku di lingkungan RT/RW",
        "membuang sampah pada tempatnya agar lingkungan tetap bersih",
    ],
}

p_hak_wajib_masy = _pilih_satu(
    HAK_WAJIB_MASY, "Berikut ini yang merupakan contoh {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh {nama}.')


_HAK_WAJIB = [
    ("Segala sesuatu yang layak diterima atau dimiliki oleh seseorang sejak lahir disebut …", "hak",
     ["kewajiban", "sanksi", "hukuman"],
     "Hak adalah sesuatu yang seharusnya kita dapatkan, seperti kasih sayang dan pendidikan."),
    ("Segala sesuatu yang harus dilaksanakan dengan penuh rasa tanggung jawab disebut …", "kewajiban",
     ["hak", "hadiah", "keinginan"],
     "Kewajiban adalah tugas atau tanggung jawab yang harus kita lakukan."),
    ("Pelaksanaan hak dan kewajiban dalam kehidupan sehari-hari harus dilakukan secara …", "seimbang",
     ["berat sebelah", "semau sendiri", "tanpa aturan"],
     "Hak dan kewajiban harus seimbang: laksanakan kewajiban dengan baik agar hak dapat diterima."),
    ("Sebelum menuntut hak mendapatkan ruang kelas yang bersih, kewajiban siswa yang harus dilakukan adalah …",
     "ikut menjaga kebersihan dan melaksanakan piket kelas",
     ["membuang sampah di kolong meja", "menunggu kelas bersih sendiri", "mencoret-coret papan tulis"],
     "Dengan menjalankan kewajiban menjaga kebersihan, semua siswa mendapat hak belajar di kelas bersih."),
    ("Sebelum menuntut hak mendapatkan nilai ulangan yang bagus, kewajiban siswa adalah …",
     "belajar dengan sungguh-sungguh dan mengerjakan soal secara jujur",
     ["menyontek jawaban teman", "tidak pernah membuka buku", "bermain sepanjang malam"],
     "Nilai yang baik adalah hak yang diperoleh setelah melaksanakan kewajiban belajar."),
    ("Saat menggunakan hak bermain bersama teman di taman, hal yang tidak boleh dilupakan adalah …",
     "tidak mengganggu hak orang lain dan tetap menjaga kebersihan taman",
     ["menguasai semua mainan sendiri", "merusak tanaman di taman", "berteriak di depan rumah warga yang sakit"],
     "Hak kita dibatasi oleh hak orang lain agar semua warga sama-sama nyaman."),
    ("Akibat apabila seseorang hanya menuntut hak tanpa mau melaksanakan kewajibannya adalah …",
     "menimbulkan ketidakadilan, merugikan orang lain, dan memicu perselisihan",
     ["semua orang merasa sangat senang", "lingkungan menjadi makin tertib", "pekerjaan cepat selesai"],
     "Mengabaikan kewajiban mengganggu hak orang lain dan merusak kerukunan."),
    ("Contoh pelaksanaan hak dan kewajiban secara seimbang di rumah adalah …",
     "mendapatkan makanan bergizi sekaligus membantu merapikan meja makan",
     ["hanya meminta uang jajan tanpa mau membantu orang tua",
      "menonton televisi terus tanpa pernah belajar",
      "tidak mau merapikan kamar sendiri"],
     "Keseimbangan hak dan kewajiban membuat suasana keluarga harmonis."),
    ("Di jalan raya, pejalan kaki memiliki hak untuk menyeberang dengan aman. Kewajiban pengendara adalah …",
     "memperlambat kendaraan dan berhenti di belakang zebra cross",
     ["melaju semakin kencang", "membunyikan klakson terus-menerus", "naik ke atas trotoar"],
     "Pengendara wajib menghormati hak pejalan kaki di tempat penyeberangan."),
    ("Siswa memiliki hak meminjam buku di perpustakaan sekolah. Kewajiban yang menyertainya adalah …",
     "merawat buku agar tidak rusak dan mengembalikannya tepat waktu",
     ["mencoret-coret halaman buku", "menyimpan buku selamanya di rumah", "merobek gambar di dalam buku"],
     "Merawat dan mengembalikan buku tepat waktu menjaga hak siswa lain untuk membacanya."),
    ("Mendapatkan lingkungan yang aman dan nyaman merupakan hak warga. Kewajiban warga agar hak itu terwujud adalah …",
     "menjaga ketertiban, mengikuti ronda/siskamling, dan saling peduli",
     ["membiarkan sampah menumpuk", "membuat keributan tengah malam", "merusak lampu jalan"],
     "Keamanan dan kenyamanan lingkungan terwujud jika seluruh warga menjalankan kewajibannya."),
    ("Anak-anak Indonesia memiliki hak memperoleh pendidikan dasar. Kewajiban anak di sekolah adalah …",
     "belajar dengan rajin dan menaati tata tertib sekolah",
     ["sering membolos sekolah", "tidak mau mendengarkan guru", "merusak bangku kelas"],
     "Belajar rajin adalah kewajiban utama seorang pelajar."),
    ("Manfaat melaksanakan kewajiban dengan penuh tanggung jawab adalah …",
     "dipercaya orang lain dan hak-hak kita pun terpenuhi dengan baik",
     ["dijauhi oleh teman-teman", "mendapat banyak teguran", "pekerjaan makin menumpuk"],
     "Tanggung jawab menumbuhkan kepercayaan dan keharmonisan bersama."),
    ("Setiap siswa berhak menyampaikan pendapat saat diskusi kelas. Kewajiban siswa lain saat teman berpendapat adalah …",
     "mendengarkan dengan sopan dan menghargai pendapat tersebut",
     ["menertawakan teman", "memotong pembicaraan dengan keras", "tidak peduli sama sekali"],
     "Menghormati hak berbicara orang lain adalah kewajiban dalam diskusi."),
    ("Orang tua telah memenuhi hak anak berupa tempat tinggal yang bersih. Kewajiban anak di rumah adalah …",
     "ikut menjaga kebersihan dan kerapian rumah setiap hari",
     ["membuang sampah sembarangan di ruang tamu", "membiarkan kamar selalu kotor",
      "mencoret-coret dinding rumah"],
     "Menjaga kebersihan rumah adalah bentuk tanggung jawab anak sebagai anggota keluarga."),
    ("Mengapa kita dianjurkan mendahulukan kewajiban sebelum menuntut hak?",
     "agar tanggung jawab terpenuhi dulu sehingga hak diterima secara adil dan tidak merugikan orang lain",
     ["karena anak tidak memiliki hak sama sekali", "agar kita tidak boleh mendapatkan hak",
      "supaya orang lain tidak perlu bekerja"],
     "Mendahulukan kewajiban menumbuhkan sikap adil dan saling menghargai."),
]


# ======================================== Bab 3A · keberagaman sosial dan budaya

BUDAYA_ASAL = {
    "Rumah Gadang": ("Sumatera Barat", "rumah adat"),
    "Rumah Joglo": ("Jawa Tengah", "rumah adat"),
    "Rumah Tongkonan": ("Sulawesi Selatan", "rumah adat"),
    "Rumah Honai": ("Papua", "rumah adat"),
    "Tari Saman": ("Aceh", "tarian tradisional"),
    "Tari Kecak": ("Bali", "tarian tradisional"),
    "Tari Piring": ("Sumatera Barat", "tarian tradisional"),
    "Tari Jaipong": ("Jawa Barat", "tarian tradisional"),
    "Angklung": ("Jawa Barat", "alat musik tradisional"),
    "Sasando": ("Nusa Tenggara Timur", "alat musik tradisional"),
    "Tifa": ("Maluku", "alat musik tradisional"),
    "Kolintang": ("Sulawesi Utara", "alat musik tradisional"),
    "Rendang": ("Sumatera Barat", "makanan khas"),
    "Pempek": ("Sumatera Selatan", "makanan khas"),
    "Gudeg": ("DI Yogyakarta", "makanan khas"),
    "Papeda": ("Papua", "makanan khas"),
}


def p_budaya_asal(r):
    budaya, (asal, jenis) = r.choice(list(BUDAYA_ASAL.items()))
    semua_asal = list(dict.fromkeys(v[0] for v in BUDAYA_ASAL.values() if v[0] != asal))
    return teks_pilihan(
        r, f"{budaya} adalah {jenis} yang berasal dari …", asal, r.sample(semua_asal, 3),
        f"{budaya} merupakan {jenis} khas dari {asal}.")


KERAGAMAN_JENIS = {
    "rumah adat": ["Rumah Gadang", "Rumah Joglo", "Rumah Tongkonan", "Rumah Honai", "Rumah Lamin", "Rumah Bolon"],
    "tarian tradisional": ["Tari Saman", "Tari Kecak", "Tari Piring", "Tari Jaipong", "Tari Tor-Tor", "Tari Pendet"],
    "alat musik tradisional": ["Angklung", "Sasando", "Tifa", "Gamelan", "Kolintang", "Gondang"],
    "makanan khas daerah": ["Rendang", "Pempek", "Gudeg", "Papeda", "Kerak Telor", "Soto Banjar"],
}

p_golong_budaya = _golongkan(
    KERAGAMAN_JENIS, "{contoh} merupakan salah satu contoh keberagaman budaya Indonesia berupa …",
    lambda nama, contoh: f"{contoh} adalah contoh {nama} di Indonesia.")

p_pilih_budaya = _pilih_satu(
    KERAGAMAN_JENIS, "Berikut ini yang merupakan contoh {nama} Indonesia adalah …",
    lambda nama, benar: f"{benar} adalah salah satu {nama} Nusantara.")


_KEBERAGAMAN = [
    ("Keberagaman yang berkaitan dengan pekerjaan, mata pencaharian, pendidikan, dan peran di masyarakat disebut keberagaman …",
     "sosial", ["iklim", "cuaca", "geologi"],
     "Keberagaman sosial meliputi perbedaan profesi/pekerjaan, status sosial, dan peran masyarakat."),
    ("Keberagaman yang meliputi bahasa daerah, rumah adat, tarian, pakaian adat, dan makanan khas disebut keberagaman …",
     "budaya", ["cuaca", "tanah", "musim"],
     "Keberagaman budaya adalah kekayaan tradisi dan hasil karya masyarakat tiap daerah."),
    ("Masyarakat di daerah pesisir pantai banyak yang bekerja sebagai nelayan, sedangkan di dataran tinggi sebagai petani sayur. "
     "Hal ini dipengaruhi oleh perbedaan …",
     "kondisi geografis atau kenampakan alam tempat tinggal",
     ["warna seragam sekolah", "jenis alat musik", "nama hari besar"],
     "Kondisi alam suatu daerah memengaruhi jenis mata pencaharian penduduknya."),
    ("Contoh keberagaman sosial berupa profesi atau pekerjaan di lingkungan sekitar adalah …",
     "petani, nelayan, guru, dokter, dan pedagang",
     ["gunung, sungai, dan pantai", "angklung, tifa, dan sasando", "rendang, gudeg, dan pempek"],
     "Beragam profesi saling melengkapi kebutuhan masyarakat sehari-hari."),
    ("Mengapa keberagaman pekerjaan di masyarakat membuat warga saling membutuhkan?",
     "karena tidak semua orang bisa memenuhi seluruh kebutuhannya sendiri tanpa jasa profesi lain",
     ["karena hanya satu profesi yang berguna", "karena pekerjaan tidak ada manfaatnya",
      "karena setiap orang dilarang bekerja sama"],
     "Petani menyediakan pangan, penjahit membuat pakaian, dokter melayani kesehatan — semua saling melengkapi."),
    ("Salah satu cara generasi muda melestarikan budaya daerah Indonesia adalah …",
     "mempelajari tarian, lagu daerah, atau bangga memakai pakaian batik",
     ["malu menggunakan bahasa daerah", "melupakan tradisi daerah sendiri", "menghapus pelajaran seni budaya"],
     "Mempelajari, menampilkan, dan mencintai budaya lokal menjaga warisan bangsa tetap lestari."),
    ("Pakaian tradisional Indonesia yang telah diakui UNESCO sebagai warisan budaya dunia dan sering dipakai di sekolah adalah …",
     "batik", ["jas hujan", "baju astronot", "jaket kulit"],
     "Batik ditetapkan UNESCO sebagai Warisan Budaya Takbenda sejak 2 Oktober 2009."),
    ("Alat musik tradisional dari bambu asal Jawa Barat yang dimainkan dengan cara digoyangkan dan diakui UNESCO adalah …",
     "angklung", ["sasando", "tifa", "piano"],
     "Angklung berasal dari Jawa Barat dan dimainkan bersama-sama secara kompak."),
    ("Manfaat keberagaman budaya Indonesia bagi bidang pariwisata adalah …",
     "menjadi daya tarik wisata yang unik dan meningkatkan perekonomian masyarakat",
     ["membuat wisatawan tidak tertarik datang", "mengurangi pendapatan daerah", "menghilangkan adat setempat"],
     "Keunikan budaya daerah menarik wisatawan lokal maupun mancanegara."),
    ("Sikap yang tepat ketika melihat teman mengenakan pakaian adat daerahnya saat peringatan Hari Kartini adalah …",
     "memuji keindahannya dan menghargainya sebagai kekayaan budaya bangsa",
     ["mengejek bentuk pakaiannya", "merasa hanya pakaian daerah sendiri yang bagus",
      "menertawakannya bersama teman"],
     "Semua pakaian adat daerah adalah bagian dari kekayaan budaya Indonesia."),
    ("Lagu daerah 'Ampar-Ampar Pisang' berasal dari Provinsi …", "Kalimantan Selatan",
     ["Bali", "Papua", "Aceh"],
     "'Ampar-Ampar Pisang' merupakan lagu tradisional terkenal dari Kalimantan Selatan."),
    ("Lagu daerah 'Apuse' dan 'Yamko Rambe Yamko' berasal dari …", "Papua",
     ["Sumatera Barat", "Jawa Barat", "Sulawesi Utara"],
     "'Apuse' adalah lagu daerah terkenal yang berasal dari Papua."),
    ("Lagu daerah 'Manuk Dadali' dan 'Tokecang' berasal dari Provinsi …", "Jawa Barat",
     ["Jawa Timur", "Bali", "Maluku"],
     "'Manuk Dadali' dan 'Tokecang' merupakan lagu daerah berbahasa Sunda dari Jawa Barat."),
    ("Lagu daerah 'Gundul-Gundul Pacul' berasal dari Provinsi …", "Jawa Tengah",
     ["Aceh", "Papua", "Kalimantan Timur"],
     "'Gundul-Gundul Pacul' adalah lagu tradisional dari Jawa Tengah."),
    ("Dampak positif keberagaman sosial budaya jika dikelola dengan sikap saling menghargai adalah …",
     "memperkaya khazanah budaya nasional dan memperkuat persatuan bangsa",
     ["menimbulkan permusuhan antardaerah", "membuat daerah saling menutup diri", "menghilangkan rasa cinta tanah air"],
     "Keberagaman budaya adalah modal berharga pembentuk jati diri bangsa Indonesia."),
    ("Salah satu contoh sikap melestarikan makanan tradisional daerah adalah …",
     "ikut mencicipi, mengenalkan, dan menghargai kuliner khas daerah Indonesia",
     ["hanya mau makan makanan cepat saji luar negeri", "mengejek rasa makanan khas daerah lain",
      "membuang makanan tradisional"],
     "Menghargai dan menikmati kuliner Nusantara membantu melestarikan warisan budaya."),
]


# ======================================== Bab 3B · gotong royong

GR_TEMPAT = {
    "di rumah": [
        "ayah, ibu, dan anak bekerja sama membersihkan rumah pada hari Minggu",
        "kakak dan adik bekerja sama merapikan ruang bermain bersama",
        "anggota keluarga bergotong royong menyiapkan hidangan untuk acara keluarga",
        "membersihkan halaman rumah dan menyiram tanaman bersama keluarga",
        "bersama-sama menata buku dan perabotan saat pindah rumah",
        "saling membantu mencuci piring dan membersihkan meja makan setelah makan",
    ],
    "di sekolah": [
        "siswa satu kelas bekerja sama membersihkan ruang kelas dan halaman sekolah",
        "bekerja sama menghias kelas menjelang peringatan Hari Kemerdekaan",
        "saling membantu mengumpulkan sumbangan bagi teman yang terkena musibah",
        "menanam tanaman obat di kebun sekolah bersama guru dan teman-teman",
        "bersama-sama menata kursi dan panggung untuk pentas seni sekolah",
        "bekerja sama merapikan buku-buku di sudut baca kelas",
    ],
    "di masyarakat": [
        "warga bekerja bakti membersihkan selokan dan jalan desa bersama-sama",
        "warga bergotong royong membangun pos ronda atau memperbaiki jembatan rusak",
        "tetangga saling membantu menyiapkan tenda saat ada warga mengadakan hajatan",
        "warga bekerja sama membersihkan lingkungan setelah terjadi banjir",
        "bergotong royong menanam pohon penghijauan di pinggir jalan kampung",
        "warga bersama-sama membantu tetangga yang tertimpa musibah kebakaran",
    ],
    "bukan contoh gotong royong yang baik": [
        "bekerja sama menyontek jawaban saat ulangan harian di kelas",
        "bersama-sama mencoret-coret dinding sekolah atau taman kota",
        "bekerja sama mengerjai teman baru hingga menangis",
        "kompak tidak mengerjakan tugas piket kelas",
        "bekerja sama mengambil buah di kebun tetangga tanpa izin",
        "bersama-sama membolos sekolah untuk bermain",
    ],
}

p_golong_gr = _golongkan(
    GR_TEMPAT, 'Kegiatan "{contoh}" termasuk gotong royong …',
    lambda nama, contoh: f'"{contoh.capitalize()}" termasuk {nama}.')

p_pilih_gr = _pilih_satu(
    GR_TEMPAT, "Berikut ini yang merupakan contoh gotong royong {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah contoh gotong royong {nama}.')


TRADISI_GR = {
    "Gugur Gunung": "Jawa Tengah dan DI Yogyakarta",
    "Ngayah": "Bali",
    "Mapalus": "Minahasa (Sulawesi Utara)",
    "Marsiadapari": "Batak (Sumatera Utara)",
    "Sabilulungan": "Sunda (Jawa Barat)",
    "Masohi": "Maluku",
}


def p_tradisi_gr(r):
    nama, daerah = r.choice(list(TRADISI_GR.items()))
    if r.random() < 0.5:
        return teks_pilihan(
            r, f"Tradisi gotong royong '{nama}' berasal dari daerah …", daerah,
            r.sample([d for n, d in TRADISI_GR.items() if n != nama], 3),
            f"Tradisi gotong royong {nama} dikenal di daerah {daerah}.")
    return teks_pilihan(
        r, f"Istilah tradisi gotong royong yang dikenal di daerah {daerah} adalah …", nama,
        r.sample([n for n in TRADISI_GR if n != nama], 3),
        f"Di {daerah}, tradisi gotong royong disebut {nama}.")


_GOTONG_ROYONG = [
    ("Kegiatan bekerja bersama-sama secara sukarela untuk mencapai tujuan bersama disebut …",
     "gotong royong", ["persaingan", "barter", "egoisme"],
     "Gotong royong adalah ciri khas bangsa Indonesia berupa kerja sama sukarela demi kepentingan bersama."),
    ("Manfaat utama dari kegiatan gotong royong adalah …",
     "pekerjaan berat terasa lebih ringan, cepat selesai, dan mempererat persaudaraan",
     ["pekerjaan menjadi semakin lama selesai", "membuat warga saling bermusuhan",
      "menghabiskan biaya sangat besar"],
     "Gotong royong meringankan pekerjaan sekaligus menumbuhkan rasa kekeluargaan."),
    ("Berikut ini yang merupakan kegiatan yang TIDAK BOLEH dilakukan dengan cara bekerja sama (gotong royong) adalah …",
     "mengerjakan soal ulangan atau ujian sekolah",
     ["membersihkan ruang kelas", "menghias sekolah untuk lomba", "membantu korban bencana alam"],
     "Ulangan mengukur kemampuan masing-masing siswa sehingga harus dikerjakan sendiri dengan jujur."),
    ("Gotong royong dilakukan dengan penuh keikhlasan dan sukarela, artinya …",
     "dilakukan tanpa mengharapkan imbalan uang demi kepentingan bersama",
     ["hanya mau ikut jika dibayar mahal", "dilakukan karena dipaksa", "hanya menolong keluarga sendiri"],
     "Semangat gotong royong berlandaskan keikhlasan dan rasa kebersamaan."),
    ("Nilai-nilai luhur yang terkandung dalam gotong royong antara lain …",
     "kebersamaan, tolong-menolong, kekeluargaan, dan persatuan",
     ["keegoisan, iri hati, dan permusuhan", "sombong dan mau menang sendiri", "acuh tak acuh terhadap sesama"],
     "Gotong royong memupuk kebersamaan, kepedulian sosial, dan persatuan."),
    ("Peribahasa yang menggambarkan semangat gotong royong adalah …",
     "berat sama dipikul, ringan sama dijinjing",
     ["bagaikan air di daun talas", "tong kosong nyaring bunyinya", "air beriak tanda tak dalam"],
     "'Berat sama dipikul, ringan sama dijinjing' berarti suka dan duka serta pekerjaan ditanggung bersama."),
    ("Gotong royong merupakan pengamalan nilai Pancasila yang sangat erat dengan sila ke-…",
     "3 (Persatuan Indonesia)", ["tidak ada silanya", "aturan lalu lintas", "kebutuhan tersier"],
     "Gotong royong mempererat persatuan dan kebersamaan warga sesuai Sila ke-3 Pancasila."),
    ("Ketika ada kerja bakti di lingkungan rumah pada hari Minggu, peran yang bisa dilakukan anak kelas 4 SD adalah …",
     "membantu menyapu daun kering, mengumpulkan sampah ringan, atau membawakan air minum",
     ["mengangkat batu besar yang sangat berat sendirian", "bermain di tengah lumpur dan mengganggu warga",
      "tidur sepanjang hari tanpa peduli"],
     "Anak dapat ikut bergotong royong sesuai kemampuan dan keselamatannya."),
    ("Bentuk gotong royong berupa kerja bakti membersihkan selokan sebelum musim hujan bermanfaat untuk …",
     "mencegah genangan air, banjir, dan sarang nyamuk penyebab penyakit",
     ["membuat selokan tersumbat", "menambah tumpukan sampah", "mengotori jalan desa"],
     "Selokan yang bersih melancarkan aliran air hujan dan menjaga kesehatan warga."),
    ("Kegiatan membantu korban bencana alam seperti banjir atau gempa secara bersama-sama disebut gotong royong …",
     "tolong-menolong", ["persaingan", "jual beli", "tawar-menawar"],
     "Gotong royong tolong-menolong wujud kepedulian terhadap sesama yang mengalami musibah."),
    ("Mengapa dalam kegiatan gotong royong sebaiknya ada pembagian tugas yang jelas?",
     "agar setiap orang tahu perannya sehingga pekerjaan berjalan lancar dan adil",
     ["agar hanya satu orang yang bekerja", "agar pekerjaan semakin lambat", "supaya terjadi pertengkaran"],
     "Pembagian tugas yang adil membuat kerja sama tertib dan efisien."),
    ("Sikap yang harus dihindari saat mengikuti kegiatan gotong royong adalah …",
     "bermalas-malasan dan hanya menonton orang lain bekerja",
     ["datang tepat waktu", "membawa peralatan yang diperlukan", "bekerja sama dengan gembira"],
     "Setiap peserta gotong royong hendaknya ikut berperan aktif sesuai kemampuan."),
    ("Di sekolah, pembagian jadwal piket kelas setiap hari melatih siswa untuk membiasakan sikap …",
     "gotong royong dan tanggung jawab bersama",
     ["saling menyalahkan", "mengandalkan petugas kebersihan saja", "tidak peduli kebersihan"],
     "Piket kelas adalah latihan nyata gotong royong di lingkungan sekolah."),
    ("Gotong royong yang dilakukan tanpa membeda-bedakan suku, agama, atau status ekonomi akan menciptakan …",
     "persatuan dan rasa kekeluargaan yang kuat",
     ["perpecahan antarwarga", "kesenjangan sosial", "persaingan tidak sehat"],
     "Kebersamaan dalam gotong royong menumbuhkan rasa saling percaya antarwarga."),
    ("Siskamling atau ronda malam merupakan wujud gotong royong warga dalam bidang …",
     "keamanan lingkungan", ["perdagangan", "olahraga", "kesenian"],
     "Siskamling (Sistem Keamanan Lingkungan) menjaga keamanan wilayah secara bergiliran."),
    ("Selain mempercepat pekerjaan, gotong royong juga menghemat tenaga dan biaya karena …",
     "dikerjakan bersama secara sukarela dengan memanfaatkan tenaga warga sendiri",
     ["semua peralatan dibuang setelah dipakai", "warga harus menyewa pekerja mahal",
      "pekerjaan dibiarkan terbengkalai"],
     "Tenaga bersama warga membuat banyak pekerjaan lingkungan selesai tanpa biaya besar."),
]


# ======================================== Bab 3C · kompak dan bersatu

SIKAP_BERSATU = {
    "memperkuat kekompakan dan persatuan": [
        "bermain bersama semua teman di halaman sekolah tanpa pilih-pilih",
        "saling mendukung dan menyemangati anggota tim saat mengikuti lomba",
        "membagi tugas kelompok secara adil dan saling membantu menyelesaikannya",
        "segera meminta maaf dan memaafkan ketika terjadi kesalahpahaman",
        "mendengarkan ide semua anggota kelompok sebelum mengambil keputusan",
        "ikut menjaga nama baik kelas dengan bersikap tertib dan sopan",
        "menghibur teman yang sedang sedih dan membantunya saat kesulitan",
        "menghargai kemenangan lawan secara sportif dan tidak sombong saat menang",
        "mau bekerja sama dengan siapa saja yang ditunjuk guru dalam satu kelompok",
        "menyelesaikan perbedaan pendapat dengan tenang melalui diskusi",
    ],
    "merusak kekompakan dan persatuan": [
        "menyalahkan teman satu tim ketika kalah dalam perlombaan",
        "hanya mau berkelompok dengan teman yang berasal dari daerah yang sama",
        "mengerjakan tugas kelompok sendirian sambil mengejek teman yang kurang paham",
        "saling mengejek dan bertengkar hanya karena perbedaan pendapat kecil",
        "menyebarkan berita bohong yang membuat teman-teman saling bermusuhan",
        "bersikap egois dan tidak mau mengalah demi kepentingan bersama",
        "menolak membantu teman satu kelompok yang sedang kesulitan",
        "membuat geng yang suka mengucilkan siswa lain di kelas",
        "bermain curang saat lomba antarkelas",
        "menyimpan dendam dan tidak mau berdamai setelah berselisih",
    ],
}

p_sikap_bersatu = _pilih_satu(
    SIKAP_BERSATU, "Berikut ini yang merupakan contoh sikap {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" adalah sikap yang {nama}.')


_SITUASI_KOMPAK = [
    ("Dalam lomba tarik tambang antarkelas, agar tim bisa menang, hal utama yang diperlukan adalah …",
     "kekompakan menarik bersama dalam satu irama komando",
     ["setiap anak menarik sesuka hatinya sendiri", "saling menyalahkan saat mulai tergeser",
      "melepaskan tali karena lelah"],
     "Tarik tambang membutuhkan tenaga yang bersatu dan serempak agar menghasilkan tarikan kuat."),
    ("Saat sedang mengerjakan proyek kelompok membuat poster, satu anggota kelompok tampak kesulitan menggambar. "
     "Sikap kelompok yang kompak adalah …",
     "membantunya atau membagi tugas sesuai kelebihan masing-masing anggota",
     ["mengeluarkannya dari kelompok", "mengejek hasil gambarnya", "membiarkannya sendirian"],
     "Kekompakan berarti saling melengkapi kelebihan dan membantu kekurangan anggota tim."),
    ("Ketika tim sepak bola kelas kalah dalam pertandingan persahabatan, sikap kompak yang tepat adalah …",
     "tetap saling menyemangati, berjabat tangan dengan lawan, dan berlatih lebih giat lagi",
     ["saling menyalahkan penjaga gawang", "memarahi wasit dan lawan", "membubarkan tim sambil bertengkar"],
     "Sportivitas dan saling mendukung menjaga kekompakan tim baik saat menang maupun kalah."),
    ("Di rumah, adik dan kakak ingin menonton acara televisi yang berbeda pada jam yang sama. "
     "Cara menjaga kerukunan dan kekompakan adalah …",
     "berdiskusi untuk bergantian menonton secara adil",
     ["berebut remote hingga rusak", "bertengkar dengan suara keras", "mematikan listrik rumah"],
     "Saling mengalah dan bergantian secara adil menjaga kerukunan keluarga."),
    ("Dalam latihan paduan suara atau permainan angklung sekolah, agar suara terdengar merdu dan harmonis, "
     "seluruh peserta harus …",
     "kompak mengikuti aba-aba pemimpin dan menjaga tempo bersama",
     ["bernyanyi sekeras-kerasnya sendiri", "mengabaikan aba-aba dirigen", "bermain dengan tempo masing-masing"],
     "Harmoni musik hanya tercipta jika semua anggota kompak dan saling mendengarkan."),
    ("Saat dua teman di kelas sedang bertengkar karena salah paham, sikap kita untuk menjaga persatuan adalah …",
     "melerai dengan tenang dan membantu mereka berdamai",
     ["ikut memanasi suasana agar makin ramai", "menyoraki mereka", "memihak salah satu lalu mengejek yang lain"],
     "Menjadi penengah yang adil membantu memulihkan persatuan di kelas."),
    ("Sebatang lidi mudah dipatahkan, tetapi seikat sapu lidi sangat sulit dipatahkan. Makna perumpamaan ini adalah …",
     "persatuan dan kekompakan membuat kita jauh lebih kuat",
     ["bekerja sendirian lebih kuat daripada bersama", "sapu lidi tidak berguna",
      "perbedaan selalu menimbulkan kelemahan"],
     "Ibarat sapu lidi, kekuatan besar lahir ketika banyak orang bersatu dan kompak."),
    ("Ketika kelas mengikuti lomba kebersihan sekolah, wujud kekompakan seluruh siswa adalah …",
     "semua siswa berbagi tugas menyapu, mengelap kaca, dan menata kelas bersama",
     ["hanya ketua kelas yang membersihkan ruangan", "sebagian siswa bermain di luar sambil menonton",
      "saling melempar tanggung jawab"],
     "Partisipasi seluruh anggota menunjukkan kekompakan sejati."),
    ("Agar kerja kelompok selesai tepat waktu dan hasilnya memuaskan, setiap anggota harus …",
     "aktif berkontribusi, saling menghargai ide, dan bertanggung jawab pada bagiannya",
     ["mengandalkan satu anak yang paling pintar", "bermain sendiri saat yang lain bekerja",
      "tidak mau menerima masukan"],
     "Kerja sama yang kompak membutuhkan tanggung jawab seluruh anggota."),
    ("Ketika ada tetangga berbeda suku yang sedang mengalami kesulitan, sikap warga yang bersatu adalah …",
     "segera datang membantu bersama-sama tanpa membeda-bedakan",
     ["membiarkannya karena bukan kerabat", "menunggu desa lain membantu", "hanya menonton dari kejauhan"],
     "Persatuan masyarakat teruji melalui kepedulian nyata kepada sesama."),
]

_KOMPAK = [
    ("Makna peribahasa 'Bersatu kita teguh, bercerai kita runtuh' adalah …",
     "jika bersatu kita menjadi kuat, tetapi jika terpecah belah kita menjadi lemah",
     ["bekerja sendiri membuat kita semakin kuat", "perpecahan membawa kemajuan",
      "persatuan hanya dibutuhkan saat upacara"],
     "Persatuan adalah sumber kekuatan dalam keluarga, sekolah, masyarakat, dan negara."),
    ("Kompak berarti bekerja sama secara serasi, sejalan, dan …", "saling mendukung satu sama lain",
     ["saling menjatuhkan", "mementingkan diri sendiri", "saling mencurigai"],
     "Kekompakan terwujud saat semua anggota sejalan dan saling mendukung."),
    ("Manfaat utama dari hidup kompak dan bersatu di lingkungan sekolah adalah …",
     "suasana belajar menjadi nyaman, akrab, dan prestasi bersama lebih mudah diraih",
     ["teman-teman menjadi saling bermusuhan", "tugas kelompok tidak pernah selesai", "sering terjadi pertengkaran"],
     "Kerukunan dan kekompakan menciptakan lingkungan belajar yang menyenangkan."),
    ("Sikap mementingkan diri sendiri tanpa memedulikan orang lain disebut …", "egois",
     ["kompak", "toleran", "sportif"],
     "Sikap egois menjadi penghambat utama kekompakan dan persatuan."),
    ("Kerukunan di lingkungan masyarakat dapat dipererat melalui kegiatan bersama seperti …",
     "peringatan Hari Kemerdekaan, kerja bakti, dan musyawarah warga",
     ["persaingan tidak sehat antar-RT", "saling menyebarkan gosip", "menutup diri dari tetangga"],
     "Kegiatan bersama mempererat silaturahmi dan rasa persatuan warga."),
    ("Persatuan dan kesatuan bangsa Indonesia tertuang dalam Pancasila sila ke-…", "3",
     ["1", "2", "5"],
     "Sila ke-3 Pancasila berbunyi 'Persatuan Indonesia' dengan lambang pohon beringin."),
    ("Lambang sila ke-3 Pancasila (Persatuan Indonesia) pada perisai Garuda Pancasila adalah …",
     "Pohon Beringin", ["Bintang", "Rantai", "Kepala Banteng"],
     "Pohon beringin yang rindang dan berakar kuat melambangkan tempat berteduh serta persatuan bangsa."),
    ("Dampak negatif apabila siswa di suatu kelas tidak kompak dan sering bertengkar adalah …",
     "suasana kelas tidak nyaman dan sulit bekerja sama dalam kegiatan apa pun",
     ["kelas selalu menang lomba", "pertemanan makin akrab", "belajar menjadi lebih tenang"],
     "Ketidakkompakan menghambat kerja sama dan merusak ketenangan kelas."),
    ("Salah satu kunci utama menjaga kekompakan dalam keberagaman adalah sikap …",
     "saling percaya, menghormati, dan rela bekerja sama",
     ["saling curiga dan iri hati", "merasa paling pintar sendiri", "tidak mau mendengarkan teman"],
     "Saling menghormati dan percaya membuat tim tetap solid meski berbeda latar belakang."),
    ("Wujud persatuan di dalam keluarga antara lain …",
     "saling menyayangi, membantu pekerjaan rumah, dan berdiskusi saat ada masalah",
     ["kakak dan adik selalu berebut mainan", "tidak mau mendengarkan nasihat orang tua",
      "makan sendiri-sendiri sambil marah"],
     "Persatuan dimulai dari lingkungan terkecil, yaitu keluarga yang rukun."),
    ("Mengapa Indonesia dapat meraih kemerdekaan pada 17 Agustus 1945 dari penjajahan?",
     "karena rakyat dari berbagai suku dan daerah bersatu padu berjuang bersama",
     ["karena setiap daerah berjuang sendiri-sendiri tanpa kerja sama", "karena bantuan penjajah",
      "karena tidak ada persatuan"],
     "Semangat persatuan seluruh rakyat Indonesia menjadi kekuatan utama meraih kemerdekaan."),
    ("Sikap sportif saat mengikuti perlombaan bersama teman ditunjukkan dengan cara …",
     "bermain jujur, mematuhi aturan, dan menerima hasil pertandingan dengan lapang dada",
     ["bermain curang agar menang", "mengejek tim yang kalah", "marah saat tim sendiri kalah"],
     "Sportivitas menjaga persahabatan dan persatuan tetap utuh setelah perlombaan."),
    ("Ketika teman sekelompok memiliki usul yang lebih baik daripada usul kita, sikap yang kompak adalah …",
     "mendukung usul tersebut demi keberhasilan bersama",
     ["menolaknya karena bukan ide kita", "berhenti ikut mengerjakan tugas", "merusak hasil kerja kelompok"],
     "Mengutamakan keberhasilan tim di atas ego pribadi adalah ciri anak yang kompak."),
    ("Menghindari perundungan (bullying) dan selalu menyayangi semua teman merupakan wujud menjaga …",
     "kerukunan dan persatuan di sekolah", ["persaingan antarsiswa", "diskriminasi", "ketidakadilan"],
     "Sekolah yang bebas perundungan membuat semua siswa merasa aman dan bersatu."),
]


# =========================== Bab 3D · bahasa Indonesia sebagai bahasa persatuan

SIKAP_BAHASA = {
    "mendukung dan membanggakan bahasa Indonesia": [
        "menggunakan bahasa Indonesia yang baik dan santun saat berbicara dengan guru",
        "berkomunikasi memakai bahasa Indonesia ketika berkumpul dengan teman dari berbagai suku",
        "membaca buku cerita dan karya sastra berbahasa Indonesia untuk memperkaya kosakata",
        "menulis kalimat dengan ejaan bahasa Indonesia yang rapi dan benar",
        "tetap melestarikan bahasa daerah sekaligus mengutamakan bahasa Indonesia di ruang publik",
        "bangga memperkenalkan bahasa Indonesia kepada teman dari luar negeri",
        "menggunakan kata-kata bahasa Indonesia yang sopan saat berdiskusi di kelas",
        "tidak mengejek teman yang masih belajar melafalkan bahasa Indonesia dengan lancar",
        "mengikuti lomba membaca puisi atau menulis karangan berbahasa Indonesia",
    ],
    "kurang tepat dalam menggunakan bahasa": [
        "berbicara dengan bahasa kasar dan tidak sopan kepada teman atau orang tua",
        "malu menggunakan bahasa Indonesia karena menganggap bahasa asing lebih keren",
        "sengaja memakai bahasa daerah sendiri untuk mengucilkan teman dari suku lain",
        "mengejek teman yang berbicara bahasa Indonesia dengan logat daerahnya",
        "mencampuradukkan kata-kata kasar saat presentasi resmi di depan kelas",
        "menolak belajar menulis dan membaca bahasa Indonesia dengan benar",
        "memaksakan bahasa daerahnya sendiri di forum pertemuan antarsuku",
        "melupakan bahasa daerah sama sekali karena dianggap kuno",
        "berbicara memotong kalimat guru dengan kata-kata yang tidak santun",
    ],
}

p_sikap_bahasa = _pilih_satu(
    SIKAP_BAHASA, "Berikut ini yang merupakan sikap yang {nama} adalah …",
    lambda nama, benar: f'"{benar.capitalize()}" termasuk sikap yang {nama}.')


PERAN_BAHASA = {
    "bahasa persatuan": [
        "menghubungkan siswa dari suku Jawa, Sunda, Batak, dan Papua agar saling memahami",
        "menjadi alat komunikasi bersama antarmasyarakat dari berbagai daerah di Nusantara",
        "menyatukan seluruh rakyat Indonesia yang memiliki ratusan bahasa daerah berbeda",
        "memudahkan anak dari Sumatera dan anak dari Maluku berteman akrab saat bertemu",
    ],
    "bahasa resmi negara": [
        "digunakan dalam pidato kenegaraan, undang-undang, dan surat-surat resmi pemerintah",
        "dipakai pada rapat pemerintahan, upacara kenegaraan, dan dokumen KTP/KK",
        "menjadi bahasa resmi administrasi di kantor desa, kelurahan, hingga kementerian",
        "digunakan dalam penyusunan peraturan daerah dan peraturan negara",
    ],
    "bahasa pengantar pendidikan": [
        "digunakan guru untuk menjelaskan pelajaran di sekolah dari SD hingga perguruan tinggi",
        "dipakai dalam buku pelajaran, soal ujian, dan kegiatan belajar mengajar di kelas",
        "memudahkan siswa di seluruh Indonesia mempelajari ilmu pengetahuan dari buku yang sama",
        "digunakan saat presentasi tugas kelompok dan diskusi di sekolah",
    ],
    "bahasa daerah (kekayaan lokal)": [
        "digunakan dalam percakapan keluarga dan upacara adat di daerah setempat",
        "melestarikan lagu daerah, pantun, dan cerita rakyat warisan leluhur",
        "dipelajari dalam muatan lokal di sekolah seperti bahasa Sunda, Jawa, atau Bali",
        "menunjukkan identitas budaya khas suatu suku bangsa di Indonesia",
    ],
}

p_golong_peran_bhs = _golongkan(
    PERAN_BAHASA, 'Peran "{contoh}" menunjukkan kedudukan bahasa sebagai …',
    lambda nama, contoh: f"Peran tersebut mencerminkan fungsi sebagai {nama}.")


_BAHASA_PERSATUAN = [
    ("Peristiwa bersejarah lahirnya ikrar bahasa Indonesia sebagai bahasa persatuan adalah …",
     "Sumpah Pemuda", ["Perang Diponegoro", "Konferensi Meja Bundar", "Bandung Lautan Api"],
     "Bahasa Indonesia diikrarkan sebagai bahasa persatuan pada Kongres Pemuda II (Sumpah Pemuda)."),
    ("Tanggal diperingatinya Hari Sumpah Pemuda setiap tahun adalah …", "28 Oktober",
     ["17 Agustus", "1 Juni", "2 Mei"],
     "Sumpah Pemuda diikrarkan pada tanggal 28 Oktober 1928 di Jakarta."),
    ("Tahun terjadinya peristiwa Sumpah Pemuda adalah …", "1928",
     ["1945", "1908", "1998"],
     "Kongres Pemuda II yang melahirkan Sumpah Pemuda berlangsung pada 28 Oktober 1928."),
    ("Bunyi ikrar ketiga Sumpah Pemuda yang berkaitan dengan bahasa persatuan adalah …",
     "Kami putra dan putri Indonesia menjunjung bahasa persatuan, bahasa Indonesia",
     ["Kami putra dan putri Indonesia mengaku bertumpah darah yang satu, tanah air Indonesia",
      "Kami putra dan putri Indonesia mengaku berbangsa yang satu, bangsa Indonesia",
      "Bhinneka Tunggal Ika tan hana dharma mangrwa"],
     "Ikrar ke-1 tentang tanah air, ke-2 tentang bangsa, dan ke-3 menjunjung bahasa persatuan, bahasa Indonesia."),
    ("Bahasa Indonesia tumbuh dan berkembang berasal dari akar bahasa …", "Bahasa Melayu",
     ["Bahasa Belanda", "Bahasa Inggris", "Bahasa Portugis"],
     "Bahasa Melayu telah lama menjadi bahasa perhubungan (lingua franca) di kepulauan Nusantara."),
    ("Mengapa Bahasa Melayu dipilih menjadi dasar Bahasa Indonesia pada masa Sumpah Pemuda?",
     "karena sudah lama digunakan sebagai bahasa perhubungan antarpulau dan bersifat egaliter (tidak bertingkat-tingkat)",
     ["karena hanya dipakai di satu desa kecil", "karena paling sulit dipelajari",
      "karena berasal dari benua Eropa"],
     "Bahasa Melayu mudah dipahami berbagai suku dan sudah tersebar luas lewat perdagangan Nusantara."),
    ("Kedudukan Bahasa Indonesia sebagai bahasa negara tercantum dalam UUD 1945 Pasal …", "Pasal 36",
     ["Pasal 1", "Pasal 28", "Pasal 33"],
     "Pasal 36 UUD 1945 menyatakan: 'Bahasa Negara ialah Bahasa Indonesia'."),
    ("Bunyi semboyan Trigatra Bangun Bahasa yang tepat adalah …",
     "utamakan bahasa Indonesia, lestarikan bahasa daerah, kuasai bahasa asing",
     ["tinggalkan bahasa daerah, utamakan bahasa asing saja",
      "hapus bahasa Indonesia, gunakan bahasa daerah saja",
      "gunakan bahasa asing di semua rapat desa"],
     "Trigatra Bangun Bahasa mengajak kita mengutamakan bahasa Indonesia, menjaga bahasa daerah, dan menguasai bahasa asing."),
    ("Arti 'utamakan bahasa Indonesia' dalam Trigatra Bangun Bahasa adalah …",
     "menggunakan bahasa Indonesia dengan baik dan benar di ruang publik, pendidikan, dan komunikasi antarsuku",
     ["melarang penggunaan bahasa daerah di rumah", "melarang siswa belajar bahasa Inggris",
      "hanya berbicara memakai bahasa isyarat"],
     "Mengutamakan bahasa Indonesia berarti memakainya sebagai bahasa utama di forum resmi dan antardaerah."),
    ("Arti 'lestarikan bahasa daerah' dalam Trigatra Bangun Bahasa adalah …",
     "tetap menjaga dan menggunakan bahasa daerah sebagai warisan budaya agar tidak punah",
     ["mengganti bahasa Indonesia dengan satu bahasa daerah", "melupakan bahasa ibu",
      "memakai bahasa daerah untuk mengejek orang lain"],
     "Bahasa daerah adalah kekayaan budaya bangsa yang harus dirawat bersama bahasa Indonesia."),
    ("Arti 'kuasai bahasa asing' dalam Trigatra Bangun Bahasa adalah …",
     "mempelajari bahasa asing untuk memperluas ilmu pengetahuan dan pergaulan dunia tanpa melupakan jati diri bangsa",
     ["mengganti bahasa negara dengan bahasa asing", "malu berbicara bahasa Indonesia",
      "melarang penggunaan bahasa daerah"],
     "Menguasai bahasa asing membantu belajar ilmu global sambil tetap bangga pada bahasa Indonesia."),
    ("Dalam pertemuan anak-anak dari Aceh, Jawa, Kalimantan, dan Papua, bahasa yang paling tepat digunakan agar semua saling mengerti adalah …",
     "bahasa Indonesia", ["bahasa daerah masing-masing", "bahasa sandi", "tidak berbicara sama sekali"],
     "Bahasa Indonesia berfungsi sebagai bahasa pemersatu antarsuku bangsa."),
    ("Lagu kebangsaan Indonesia yang pertama kali diperdengarkan pada Kongres Pemuda II (28 Oktober 1928) adalah …",
     "Indonesia Raya", ["Halo-Halo Bandung", "Garuda Pancasila", "Maju Tak Gentar"],
     "Lagu 'Indonesia Raya' ciptaan W.R. Supratman pertama kali dikumandangkan pada Kongres Pemuda II."),
    ("Bulan yang diperingati setiap tahun di Indonesia sebagai Bulan Bahasa dan Sastra adalah bulan …",
     "Oktober", ["Januari", "April", "Desember"],
     "Bulan Bahasa diperingati setiap bulan Oktober bertepatan dengan peringatan Sumpah Pemuda (28 Oktober)."),
    ("Menggunakan bahasa Indonesia yang BAIK berarti …",
     "menyesuaikan pilihan kata dan kesopanan dengan lawan bicara serta situasinya",
     ["selalu berbicara sangat cepat", "memakai kata-kata sulit agar tidak dimengerti",
      "berbicara dengan suara sangat keras"],
     "Bahasa yang baik sesuai situasi dan santun; bahasa yang benar sesuai kaidah ejaan dan tata bahasa."),
    ("Menggunakan bahasa Indonesia yang BENAR berarti …",
     "sesuai dengan kaidah tata bahasa dan ejaan bahasa Indonesia yang baku",
     ["menyingkat semua kata sesuka hati", "mencampur semua kata dengan bahasa gaul saat pidato resmi",
      "tidak memakai tanda baca sama sekali"],
     "Bahasa yang benar mengikuti kaidah tata bahasa dan Ejaan Bahasa Indonesia yang Disempurnakan (EYD)."),
    ("Contoh manfaat bahasa Indonesia sebagai bahasa pemersatu dalam kehidupan sehari-hari adalah …",
     "warga dari berbagai daerah dapat saling berkomunikasi, bekerja sama, dan bertukar informasi dengan mudah",
     ["setiap provinsi tidak bisa memahami berita nasional", "siswa harus memakai penerjemah di kelas",
      "bahasa daerah tidak boleh lagi dipakai di rumah"],
     "Tanpa bahasa pemersatu, komunikasi antardaerah di negara kepulauan akan sangat sulit."),
    ("Di sekolah, jika ada teman baru yang belum lancar berbahasa daerah setempat, sikap yang tepat adalah …",
     "berkomunikasi dengannya menggunakan bahasa Indonesia agar ia merasa diterima",
     ["tetap memakai bahasa daerah yang tidak ia pahami", "menertawakannya saat bertanya",
      "tidak mengajaknya berbicara"],
     "Memakai bahasa Indonesia menciptakan rasa kebersamaan dan tidak mengucilkan teman."),
    ("Tiga hal yang diikrarkan para pemuda dalam Sumpah Pemuda 28 Oktober 1928 adalah satu …",
     "tanah air, bangsa, dan bahasa (Indonesia)",
     ["suku, agama, dan makanan", "pulau, gunung, dan sungai", "rumah adat, tarian, dan pakaian"],
     "Sumpah Pemuda menegaskan satu tanah air, satu bangsa, dan bahasa persatuan: Indonesia."),
    ("Sikap bangga terhadap bahasa Indonesia sebagai identitas nasional dapat ditunjukkan siswa dengan cara …",
     "gemar membaca, menulis, dan bertutur kata santun menggunakan bahasa Indonesia",
     ["menganggap pelajaran Bahasa Indonesia tidak penting", "sering mengejek kosakata bahasa Indonesia",
      "menolak mengikuti kegiatan literasi sekolah"],
     "Kebanggaan pada bahasa Indonesia diwujudkan lewat kebiasaan berbahasa yang santun dan cinta literasi."),
]


# ------------------------------------------------------------------- perakit

PEMBANGKIT = {
    "pp-identitas": [p_agama, p_agama, p_suku_daerah, p_suku_daerah,
                     _dari_butir(_IDENTITAS), _dari_butir(_IDENTITAS), _dari_butir(_IDENTITAS)],
    "pp-menghargai": [p_sikap_beda, p_sikap_beda, p_sila_sikap, p_contoh_sila,
                      _dari_butir(_MENGHARGAI), _dari_butir(_MENGHARGAI)],
    "pp-desa-kelurahan": [p_perangkat, p_perangkat, p_lembaga_desa, p_ciri_desa_kel, p_ciri_desa_kel,
                          _dari_butir(_DESA_KEL), _dari_butir(_DESA_KEL)],
    "pp-menjelajah": [p_jenis_lingkungan, p_jenis_lingkungan, p_fasilitas, p_fasilitas,
                      p_sikap_lingkungan, p_sikap_lingkungan, _dari_butir(_MENJELAJAH), _dari_butir(_MENJELAJAH)],
    "pp-aturan": [p_tempat_aturan, p_tempat_aturan, p_contoh_aturan, p_golong_norma, p_contoh_norma,
                  _dari_butir(_ATURAN), _dari_butir(_ATURAN)],
    "pp-buat-aturan": [p_sikap_disiplin, p_sikap_disiplin, p_sikap_musyawarah, p_sikap_musyawarah,
                       _dari_butir(_BUAT_ATURAN), _dari_butir(_BUAT_ATURAN), _dari_butir(_BUAT_ATURAN)],
    "pp-hak-kewajiban": [p_golong_hak_wajib, p_golong_hak_wajib, p_pilih_hak_wajib, p_hak_wajib_masy,
                         _dari_butir(_HAK_WAJIB), _dari_butir(_HAK_WAJIB)],
    "pp-keberagaman": [p_budaya_asal, p_budaya_asal, p_golong_budaya, p_pilih_budaya,
                       _dari_butir(_KEBERAGAMAN), _dari_butir(_KEBERAGAMAN)],
    "pp-gotong-royong": [p_golong_gr, p_golong_gr, p_pilih_gr, p_tradisi_gr,
                         _dari_butir(_GOTONG_ROYONG), _dari_butir(_GOTONG_ROYONG)],
    "pp-kompak-bersatu": [p_sikap_bersatu, p_sikap_bersatu, _dari_butir(_SITUASI_KOMPAK),
                          _dari_butir(_SITUASI_KOMPAK), _dari_butir(_KOMPAK), _dari_butir(_KOMPAK)],
    "pp-bahasa-persatuan": [p_sikap_bahasa, p_sikap_bahasa, p_golong_peran_bhs, p_golong_peran_bhs,
                            _dari_butir(_BAHASA_PERSATUAN), _dari_butir(_BAHASA_PERSATUAN),
                            _dari_butir(_BAHASA_PERSATUAN)],
}

GABUNGAN = {
    "pp-bab-1": ["pp-identitas", "pp-menghargai", "pp-desa-kelurahan", "pp-menjelajah"],
    "pp-bab-2": ["pp-aturan", "pp-buat-aturan", "pp-hak-kewajiban"],
    "pp-bab-3": ["pp-keberagaman", "pp-gotong-royong", "pp-kompak-bersatu", "pp-bahasa-persatuan"],
    "pp-semua": list(PEMBANGKIT),
}

KODE_TOPIK = [t["kode"] for t in TOPIK]


def buat_latihan(topik, jumlah=JUMLAH_SOAL, rng=None):
    """Buat ``jumlah`` soal Pendidikan Pancasila berbeda untuk satu subtopik atau satu paket gabungan."""
    return buat_paket(KODE_TOPIK, PEMBANGKIT, GABUNGAN, topik, jumlah=jumlah, rng=rng)
