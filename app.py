# app.py
# Aplikasi Web Sistem Pakar TaniCabai (Layout Elegan + Pilihan Radio Horizontal Ramah Pengguna)

import streamlit as st
import pandas as pd
from datetime import datetime
from knowledge_base import GEJALA, PENYAKIT

# Konfigurasi Halaman
st.set_page_config(
    page_title="Sistem Pakar TaniCabai",
    page_icon="🌶️",
    layout="wide"
)

# Sentuhan CSS ringan agar tombol utama tegas & nyaman dibaca semua kalangan
st.markdown("""
<style>
    div.stButton > button:first-child {
        background-color: #2E7D32 !important;
        color: white !important;
        font-size: 18px !important;
        font-weight: 700 !important;
        padding: 12px 24px !important;
        border-radius: 10px !important;
        border: none !important;
    }
    div.stButton > button:first-child:hover {
        background-color: #1B5E20 !important;
    }
    div[role="radiogroup"] {
        gap: 16px;
        margin-top: 4px;
    }
</style>
""", unsafe_allow_html=True)

# Skala pilihan bahasa sehari-hari (sesuai lampiran kedua)
PILIHAN_KEYAKINAN = {
    "Tidak Ada": 0.0,
    "Sedikit / Ragu": 0.5,
    "Yakin Ada": 0.8,
    "Sangat Jelas": 1.0
}

IKON_KATEGORI = {
    "Daun": "🍃 Bagian Daun",
    "Batang & Akar": "🌱 Bagian Batang & Akar",
    "Buah & Pertumbuhan": "🌶️ Bagian Buah & Pertumbuhan",
    "Hama Vektor": "🦟 Keberadaan Hama Vektor"
}

# ==========================================
# MESIN INFERENSI (FORWARD CHAINING & CF)
# ==========================================
def hitung_diagnosis(input_user: dict):
    hasil_diagnosis = []

    for kode_p, data_p in PENYAKIT.items():
        rules = data_p["rules"]
        cf_combine = 0.0
        gejala_cocok = []

        for kode_g, cf_pakar in rules.items():
            cf_user = input_user.get(kode_g, 0.0)

            if cf_user > 0:
                cf_gejala = cf_pakar * cf_user
                if cf_combine == 0.0:
                    cf_combine = cf_gejala
                else:
                    cf_combine = cf_combine + cf_gejala * (1.0 - cf_combine)

                gejala_cocok.append({
                    "kode": kode_g,
                    "gejala": GEJALA[kode_g]["nama"],
                    "cf_pakar": cf_pakar,
                    "cf_user": cf_user,
                    "cf_hasil": round(cf_gejala, 4)
                })

        if gejala_cocok:
            hasil_diagnosis.append({
                "kode": kode_p,
                "nama": data_p["nama"],
                "penyebab": data_p["penyebab"],
                "deskripsi": data_p["deskripsi"],
                "cf_akhir": round(cf_combine, 4),
                "persentase": round(cf_combine * 100, 2),
                "gejala_cocok": gejala_cocok,
                "total_aturan": len(rules),
                "solusi": data_p["solusi"]
            })

    hasil_diagnosis.sort(key=lambda x: x["cf_akhir"], reverse=True)
    return hasil_diagnosis


def buat_laporan_teks(hasil: list, input_user: dict) -> str:
    waktu = datetime.now().strftime("%d-%m-%Y %H:%M WIB")
    lines = [
        "====================================================",
        "LAPORAN HASIL KONSULTASI SISTEM PAKAR TANICABAI",
        f"Waktu Konsultasi : {waktu}",
        "Metode Inferensi : Forward Chaining & Certainty Factor",
        "====================================================\n",
        "1. GEJALA YANG DIAMATI:"
    ]
    for kode_g, cf_u in input_user.items():
        if cf_u > 0:
            lines.append(f"   - [{kode_g}] {GEJALA[kode_g]['nama']} (Keyakinan: {int(cf_u*100)}%)")

    utama = hasil[0]
    lines.extend([
        "\n2. HASIL DIAGNOSIS PENYAKIT:",
        f"   Diagnosis Utama  : {utama['nama']} ({utama['kode']})",
        f"   Tingkat Keyakinan: {utama['persentase']}%",
        f"   Agen Penyebab    : {utama['penyebab']}",
        f"   Deskripsi        : {utama['deskripsi']}\n",
        "3. REKOMENDASI PENGENDALIAN:",
        "   [A] Tindakan Sanitasi & Mekanis:"
    ])
    for item in utama["solusi"]["sanitasi"]:
        lines.append(f"       * {item}")
    lines.append("   [B] Pengendalian Biologis & Kultur Teknis:")
    for item in utama["solusi"]["biologis"]:
        lines.append(f"       * {item}")
    lines.append("   [C] Pengendalian Kimiawi (Opsi Terakhir):")
    for item in utama["solusi"]["kimiawi"]:
        lines.append(f"       * {item}")

    return "\n".join(lines)


# ==========================================
# ANTARMUKA PENGGUNA (STREAMLIT UI)
# ==========================================
st.title("🌶️ Sistem Pakar Diagnosis Penyakit Tanaman Cabai")
st.markdown(
    "Aplikasi konsultasi cerdas berbasis aturan (**Forward Chaining**) dan tingkat kepastian (**Certainty Factor**) "
    "untuk mengidentifikasi penyakit tanaman cabai serta memberikan rekomendasi pengendalian."
)

# Sidebar Informasi
with st.sidebar:
    st.header("Tentang Sistem")
    st.info(
        "**TaniCabai Expert System** menganalisis gejala fisik pada daun, batang, buah, dan keberadaan hama vektor "
        "untuk menghitung probabilitas penyakit berdasarkan basis pengetahuan agronomi."
    )
    st.markdown("### Panduan Pilihan Gejala")
    st.markdown(
        "- **Tidak Ada** (`0.0`) : Gejala tidak terlihat\n"
        "- **Sedikit / Ragu** (`0.5`) : Tanda masih samar\n"
        "- **Yakin Ada** (`0.8`) : Gejala tampak nyata\n"
        "- **Sangat Jelas** (`1.0`) : Gejala sangat parah/khas"
    )

# Navigasi Tab Utama
tab_konsultasi, tab_basis_pengetahuan = st.tabs([
    "🩺 Konsultasi & Diagnosis",
    "📚 Basis Pengetahuan (Aturan Pakar)"
])

with tab_konsultasi:
    st.subheader("Langkah 1: Pilih Gejala yang Terlihat pada Tanaman Cabai")
    st.caption("Pilih kondisi yang paling sesuai di bawah setiap pertanyaan. Biarkan 'Tidak Ada' jika tanaman sehat pada bagian tersebut.")

    input_gejala_user = {}
    nomor_urut = 1

    for kategori, judul_kategori in IKON_KATEGORI.items():
        with st.container(border=True):
            st.markdown(f"### {judul_kategori}")
            gejala_kategori = {k: v for k, v in GEJALA.items() if v["kategori"] == kategori}

            items_list = list(gejala_kategori.items())
            for idx, (kode_g, info_g) in enumerate(items_list):
                st.markdown(f"**{nomor_urut}. [{kode_g}] {info_g['nama']}**")
                pilihan = st.radio(
                    f"Keyakinan {kode_g}",
                    options=list(PILIHAN_KEYAKINAN.keys()),
                    horizontal=True,
                    key=f"radio_{kode_g}",
                    label_visibility="collapsed"
                )
                input_gejala_user[kode_g] = PILIHAN_KEYAKINAN[pilihan]
                nomor_urut += 1

                if idx < len(items_list) - 1:
                    st.divider()

    st.write("")
    submit_btn = st.button("🔍 Proses Diagnosis Penyakit", type="primary", use_container_width=True)

    # Proses dan Tampilkan Hasil
    if submit_btn:
        total_dipilih = sum(1 for v in input_gejala_user.values() if v > 0)

        if total_dipilih == 0:
            st.warning("⚠️ Silakan pilih minimal satu gejala yang terlihat pada tanaman cabai sebelum memproses diagnosis.")
        else:
            hasil = hitung_diagnosis(input_gejala_user)

            st.divider()
            st.subheader("Langkah 2: Hasil Analisis & Rekomendasi")
            utama = hasil[0]

            # Kartu Diagnosis Utama
            col_metrik1, col_metrik2, col_metrik3 = st.columns(3)
            col_metrik1.metric("Diagnosis Utama", f"{utama['nama']} ({utama['kode']})")
            col_metrik2.metric("Tingkat Keyakinan (CF)", f"{utama['persentase']}%")
            col_metrik3.metric("Gejala Cocok", f"{len(utama['gejala_cocok'])} dari {utama['total_aturan']} aturan")

            st.success(f"**Agen Penyebab:** {utama['penyebab']} — {utama['deskripsi']}")

            # Penjelasan Rincian Perhitungan (Explanation Facility)
            with st.expander("🔎 Lihat Rincian Perhitungan Certainty Factor (Explanation Facility)", expanded=True):
                df_detail = pd.DataFrame(utama["gejala_cocok"])
                df_detail.columns = ["Kode", "Gejala Teramati", "CF Pakar", "CF User", "CF(H,E) = Pakar × User"]
                st.dataframe(df_detail, use_container_width=True, hide_index=True)
                st.caption(
                    f"Nilai kombinasi akhir diperoleh menggunakan rumus berantai "
                    f"CF_combine = CF_lama + CF_baru × (1 - CF_lama) menghasilkan nilai akhir **{utama['cf_akhir']} ({utama['persentase']}%)**."
                )

            # Rekomendasi Solusi Terstruktur
            st.markdown("### 🛠️ Rekomendasi Tindakan Pengendalian")
            col_s1, col_s2, col_s3 = st.columns(3)

            with col_s1:
                st.info("**1. Sanitasi & Mekanis**")
                for s in utama["solusi"]["sanitasi"]:
                    st.markdown(f"- {s}")

            with col_s2:
                st.info("**2. Biologis & Kultur Teknis**")
                for b in utama["solusi"]["biologis"]:
                    st.markdown(f"- {b}")

            with col_s3:
                st.warning("**3. Kimiawi (Opsi Terakhir)**")
                for k in utama["solusi"]["kimiawi"]:
                    st.markdown(f"- {k}")

            # Kemungkinan Penyakit Lain
            if len(hasil) > 1:
                st.divider()
                st.markdown("#### 📊 Kemungkinan Penyakit Lain (Diagnosis Banding)")
                data_banding = [
                    {
                        "Kode": h["kode"],
                        "Nama Penyakit": h["nama"],
                        "Agen Penyebab": h["penyebab"],
                        "Gejala Cocok": f"{len(h['gejala_cocok'])}/{h['total_aturan']}",
                        "Persentase Keyakinan": f"{h['persentase']}%"
                    }
                    for h in hasil[1:]
                ]
                st.table(pd.DataFrame(data_banding))

            # Tombol Unduh Laporan
            teks_laporan = buat_laporan_teks(hasil, input_gejala_user)
            st.download_button(
                label="📥 Unduh Ringkasan Hasil Diagnosis (.txt)",
                data=teks_laporan,
                file_name=f"Diagnosis_TaniCabai_{utama['kode']}.txt",
                mime="text/plain"
            )

with tab_basis_pengetahuan:
    st.subheader("Daftar Aturan & Bobot Pakar dalam Sistem")
    st.markdown("Tabel di bawah ini menunjukkan pemetaan aturan produksi (`IF-THEN`) dan nilai *Certainty Factor* pakar untuk setiap penyakit.")

    for kode_p, data_p in PENYAKIT.items():
        with st.expander(f"**{kode_p} — {data_p['nama']}** ({data_p['penyebab']})", expanded=True):
            st.write(data_p["deskripsi"])
            baris_aturan = []
            for kode_g, cf_p in data_p["rules"].items():
                baris_aturan.append({
                    "Kode Gejala": kode_g,
                    "Kategori": GEJALA[kode_g]["kategori"],
                    "Deskripsi Gejala": GEJALA[kode_g]["nama"],
                    "Bobot CF Pakar": cf_p
                })
            st.dataframe(pd.DataFrame(baris_aturan), use_container_width=True, hide_index=True)