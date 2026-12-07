# knowledge_base.py
# Basis Pengetahuan Sistem Pakar TaniCabai (Gejala, Aturan CF, dan Solusi)

GEJALA = {
    "G01": {
        "nama": "Daun bagian bawah menguning lalu layu mendadak pada siang hari (segar kembali di pagi/sore hari)",
        "kategori": "Daun"
    },
    "G02": {
        "nama": "Daun mengeriting, melengkung ke atas seperti mangkuk, dan terasa kaku/menebal",
        "kategori": "Daun"
    },
    "G03": {
        "nama": "Warna daun menguning belang-belang (mosaik) dan ukuran daun mengecil",
        "kategori": "Daun"
    },
    "G04": {
        "nama": "Muncul bercak kecil basah pada daun yang berubah menjadi cokelat tua dengan tepi kuning",
        "kategori": "Daun"
    },
    "G05": {
        "nama": "Daun yang berbercak menguning dan mudah rontok sebelum waktunya",
        "kategori": "Daun"
    },
    "G06": {
        "nama": "Pangkal batang membusuk, berwarna cokelat kehitaman, dan jaringan pembuluh tampak cokelat saat dibelah",
        "kategori": "Batang & Akar"
    },
    "G07": {
        "nama": "Muncul bercak cokelat kehitaman pada ranting dan pucuk tanaman",
        "kategori": "Batang & Akar"
    },
    "G08": {
        "nama": "Buah cabai membusuk dengan bercak melingkar cekung berwarna hitam atau oranye",
        "kategori": "Buah & Pertumbuhan"
    },
    "G09": {
        "nama": "Pertumbuhan tanaman terhambat (kerdil) dan bunga rontok",
        "kategori": "Buah & Pertumbuhan"
    },
    "G10": {
        "nama": "Ditemukan koloni kutu kebul kecil berwarna putih di balik permukaan daun",
        "kategori": "Hama Vektor"
    }
}

# Bobot tingkat keyakinan pengamatan pengguna (CF User)
PILIHAN_KEYAKINAN = {
    "Tidak Dialami": 0.0,
    "Kurang Yakin (40%)": 0.4,
    "Cukup Yakin (60%)": 0.6,
    "Yakin (80%)": 0.8,
    "Sangat Yakin (100%)": 1.0
}

# Basis Aturan (Production Rules IF-THEN + Nilai CF Pakar) dan Solusi
PENYAKIT = {
    "P01": {
        "nama": "Layu Fusarium",
        "penyebab": "Jamur tanah (Fusarium oxysporum)",
        "deskripsi": "Infeksi jamur tular tanah yang menyumbat jaringan pembuluh xilem sehingga aliran air dan nutrisi dari akar ke daun terhenti.",
        "rules": {
            "G01": 0.80,
            "G06": 0.90,
            "G09": 0.40
        },
        "solusi": {
            "sanitasi": [
                "Cabut dan musnahkan (bakar) tanaman yang terinfeksi beserta tanah di sekitar perakaran agar spora tidak menyebar lewat air siraman.",
                "Bersihkan gulma inang di sekitar bedengan."
            ],
            "biologis": [
                "Gunakan agen hayati seperti jamur antagonis Trichoderma sp. atau Gliocladium sp. saat pengolahan lahan.",
                "Lakukan pengapuran (dolomit) jika pH tanah masam (di bawah 6,0).",
                "Lakukan rotasi tanaman dengan famili non-Solanaceae (bukan tomat atau terung)."
            ],
            "kimiawi": [
                "Kocor pangkal batang tanaman sehat di sekitarnya dengan fungisida sistemik berbahan aktif benomil, karbendazim, atau propamokarb hidroklorida sesuai dosis anjuran."
            ]
        }
    },
    "P02": {
        "nama": "Antraknosa (Patek)",
        "penyebab": "Jamur (Colletotrichum capsici)",
        "deskripsi": "Penyakit pascapanen dan lapangan yang menyerang buah cabai hingga membusuk kering/basah dan menular cepat saat kelembapan tinggi.",
        "rules": {
            "G05": 0.40,
            "G07": 0.70,
            "G08": 0.95
        },
        "solusi": {
            "sanitasi": [
                "Petik segera buah cabai yang berbercak busuk, masukkan ke kantong tertutup, lalu bakar atau kubur jauh dari lahan.",
                "Pangkas daun bagian bawah untuk mengurangi kelembapan berlebih di sekitar tajuk."
            ],
            "biologis": [
                "Atur jarak tanam agar sirkulasi udara lancar, terutama saat musim hujan.",
                "Perbaiki saluran drainase bedengan agar air tidak menggenang.",
                "Gunakan benih sehat atau lakukan perlakuan benih (seed treatment) sebelum semai."
            ],
            "kimiawi": [
                "Semprot secara bergilir menggunakan fungisida kontak dan sistemik berbahan aktif mankozeb, klorotalonil, azoksistrobin, atau difenokonazol dengan interval 5–7 hari."
            ]
        }
    },
    "P03": {
        "nama": "Virus Kuning / Gemini (Curl Virus)",
        "penyebab": "Pepper Yellow Leaf Curl Virus (Vektor: Kutu Kebul Bemisia tabaci)",
        "deskripsi": "Infeksi virus yang ditularkan oleh hama kutu kebul sehingga mengganggu proses fotosintesis dan pembentukan buah.",
        "rules": {
            "G02": 0.80,
            "G03": 0.90,
            "G09": 0.75,
            "G10": 0.80
        },
        "solusi": {
            "sanitasi": [
                "Cabut tanaman muda yang sudah terserang berat sejak awal fase vegetatif agar tidak menjadi sumber penularan.",
                "Pasang perangkap likat kuning (yellow sticky trap) untuk menangkap kutu kebul dewasa."
            ],
            "biologis": [
                "Tanam tanaman pembatas (barrier) seperti jagung di sekeliling kebun cabai.",
                "Berikan pupuk berimbang (unsur N, P, K, dan unsur mikro) untuk memperkuat ketahanan tanaman.",
                "Manfaatkan musuh alami seperti kepik predator (Menochilus sexmaculatus)."
            ],
            "kimiawi": [
                "Virus tidak dapat disembuhkan dengan obat; pengendalian difokuskan pada vektor kutu kebul menggunakan insektisida berbahan aktif abamektin, imidakloprid, atau tiametoksam secara bijak."
            ]
        }
    },
    "P04": {
        "nama": "Bercak Daun Bakteri (Bacterial Spot)",
        "penyebab": "Bakteri (Xanthomonas campestris)",
        "deskripsi": "Infeksi bakteri pada permukaan daun yang menyebabkan jaringan nekrotik, daun menguning, dan gugur prematur.",
        "rules": {
            "G04": 0.85,
            "G05": 0.70
        },
        "solusi": {
            "sanitasi": [
                "Pangkas dan buang daun-daun tua yang menunjukkan gejala bercak basah.",
                "Hindari bekerja atau memanen saat kondisi daun masih basah oleh embun/hujan karena bakteri mudah menular lewat sentuhan."
            ],
            "biologis": [
                "Hindari penyiraman dari atas tajuk tanaman (overhead sprinkler); gunakan sistem kocor di perakaran.",
                "Gunakan mulsa plastik hitam perak untuk mencegah percikan tanah yang mengandung bakteri ke daun bawah."
            ],
            "kimiawi": [
                "Semprotkan bakterisida berbahan aktif tembaga hidroksida (copper hydroxide), streptomisin sulfat, atau oksitetrasiklin sesuai takaran label."
            ]
        }
    }
}