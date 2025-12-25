# 🔍 AI Bias Auditor 2025

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

**Sistem Audit Otomatis untuk Deteksi Bias AI dalam Persetujuan Kredit Perbankan**

_Bangun dan Dokumentasikan Solusi Audit TI End-to-End dengan Open-Source Tools_

[Demo](#-demo) •
[Instalasi](#-instalasi) •
[Dokumentasi](#-dokumentasi) •
[Kontribusi](#-kontribusi)

</div>

---

## 📋 Daftar Isi

- [Tentang Proyek](#-tentang-proyek)
- [Fitur Utama](#-fitur-utama)
- [Demo](#-demo)
- [Instalasi](#-instalasi)
- [Cara Penggunaan](#-cara-penggunaan)
- [Arsitektur Sistem](#-arsitektur-sistem)
- [Hasil Audit](#-hasil-audit)
- [Teknologi](#-teknologi)
- [Dokumentasi](#-dokumentasi)
- [Roadmap](#-roadmap)
- [Kontribusi](#-kontribusi)
- [Lisensi](#-lisensi)
- [Kontak](#-kontak)

---

## 🎯 Tentang Proyek

AI Bias Auditor adalah sistem audit otomatis berbasis open-source yang dirancang untuk mendeteksi dan mengukur bias dalam model kecerdasan buatan (AI) untuk sistem persetujuan kredit perbankan. Proyek ini dikembangkan sebagai bagian dari tugas Mini Audit Tools 2025 dengan fokus pada fairness, transparency, dan accountability dalam implementasi AI di Indonesia.

### 🌟 Mengapa Proyek Ini Penting?

- **85%** bank besar di Indonesia sudah mengadopsi AI untuk keputusan kredit
- Sistem AI dapat menghasilkan bias hingga **34%** untuk kelompok minoritas (MIT Media Lab)
- Tidak ada tools audit bias yang mudah diakses dan terjangkau untuk institusi finansial lokal
- Regulasi OJK mengamanatkan prinsip perlindungan konsumen dan transparansi

### 🎓 Latar Belakang Akademis

Proyek ini disusun sebagai tugas mandiri Mata Kuliah **Audit Sistem Informasi** dengan objective:

- Membangun 1 solusi audit TI end-to-end dengan open-source tools
- Menghasilkan laporan akademis 800-1200 kata
- Membuat dashboard interaktif yang user-friendly
- Menyediakan video demo dan presentasi untuk stakeholders

---

## ✨ Fitur Utama

### 🔍 Audit Multi-Dimensional

- ✅ **Bias Gender:** Deteksi disparitas approval rate antara pria dan wanita
- ✅ **Bias Usia:** Analisis fairness across kelompok usia (21-25, 26-35, 36-45, 46-55, 56+)
- ✅ **Bias Lokasi:** Audit geografis (Jawa & Bali vs Luar Jawa, per provinsi)

### 📊 Dashboard Interaktif

- Real-time visualization dengan Plotly
- 5 tab komprehensif: Gender, Usia, Lokasi, Data Exploration, Laporan Lengkap
- Alert system dengan kategori bias (Rendah/Sedang/Tinggi/Kritis)
- Download report dan dataset

### 🤖 Automated Analysis

- Statistical disparity analysis
- Demographic parity dan equal opportunity metrics
- Root cause analysis dengan kontrol variabel confounding
- Rekomendasi actionable untuk mitigasi bias

### 💡 User-Friendly

- One-click audit tanpa perlu coding
- Interface bahasa Indonesia
- Non-technical stakeholders friendly
- Dokumentasi lengkap dan jelas

---

## 🎥 Demo

### Screenshot Dashboard

**Tab Audit Gender**

```
[Placeholder: Screenshot tab audit gender dengan bar chart dan pie chart]
```

**Tab Audit Usia**

```
[Placeholder: Screenshot distribusi approval rate per kelompok usia]
```

**Tab Audit Lokasi**

```
[Placeholder: Screenshot perbandingan Jawa vs Luar Jawa dan breakdown per provinsi]
```

### Video Demo

📹 **Link Video Demo (3-5 menit):** [YouTube - AI Bias Auditor Demo](https://youtube.com/watch?v=xxxxx)

Video mencakup:

- Pengenalan proyek dan masalah yang diselesaikan
- Cara menjalankan sistem
- Walkthrough dashboard interaktif
- Interpretasi hasil audit
- Rekomendasi mitigasi

---

## 🚀 Instalasi

### Prerequisites

- Python 3.8 atau lebih baru
- pip (Python package manager)
- Git

### Step-by-Step Installation

**1. Clone Repository**

```bash
git clone https://github.com/[username]/ai-bias-auditor.git
cd ai-bias-auditor
```

**2. Buat Virtual Environment (Recommended)**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install Dependencies**

```bash
pip install -r requirements.txt
```

**4. Generate Dataset (Optional)**

```bash
python src/data_generator.py
```

_Note: Dashboard akan otomatis generate dataset jika belum ada_

**5. Run Dashboard**

```bash
streamlit run dashboard/app.py
```

Dashboard akan terbuka di browser pada `http://localhost:8501`

---

## 📖 Cara Penggunaan

### Untuk Auditor / Risk Officer

**1. Jalankan Dashboard**

```bash
streamlit run dashboard/app.py
```

**2. Navigasi Tab Audit**

- **Tab "Audit Gender"**: Lihat disparitas approval rate berdasarkan gender
- **Tab "Audit Usia"**: Analisis bias untuk different age groups
- **Tab "Audit Lokasi"**: Review geographic bias patterns

**3. Interpretasi Hasil**

- Perhatikan **kategori bias** (Rendah/Sedang/Tinggi/Kritis)
- Nilai disparitas **>15%** memerlukan immediate action
- Review kelompok yang dirugikan (disadvantaged group)

**4. Baca Rekomendasi**

- Navigasi ke **Tab "Laporan Lengkap"**
- Scroll ke bagian "Rekomendasi Tindakan"
- Download laporan untuk dokumentasi

**5. Export Data**

- Tab "Data Eksplorasi" → Download CSV untuk analisis lanjutan
- Tab "Laporan Lengkap" → Download TXT untuk reporting

### Untuk Data Scientist

**1. Import Module**

```python
from src.bias_auditor import AIBiasAuditor

# Load your data
auditor = AIBiasAuditor('path/to/your/data.csv')

# Run comprehensive audit
hasil = auditor.audit_comprehensive()

# Generate text report
print(auditor.generate_report())
```

**2. Audit Spesifik Dimensi**

```python
# Gender bias only
hasil_gender = auditor.audit_gender_bias()

# Age bias only
hasil_usia = auditor.audit_age_bias()

# Location bias only
hasil_lokasi = auditor.audit_location_bias()
```

**3. Kustomisasi Dataset**

```python
from src.data_generator import CreditDataGenerator

# Generate custom dataset
generator = CreditDataGenerator(n_samples=5000, random_state=123)
df = generator.generate_dataset()
df.to_csv('my_custom_data.csv', index=False)
```

---

## 🏗️ Arsitektur Sistem

```
ai-bias-auditor/
│
├── src/                          # Source code
│   ├── data_generator.py         # Generate synthetic dataset
│   └── bias_auditor.py           # Core audit logic
│
├── dashboard/                    # Streamlit dashboard
│   └── app.py                    # Main dashboard application
│
├── data/                         # Dataset storage
│   └── raw/
│       └── credit_applications.csv
│
├── docs/                         # Documentation
│   ├── Laporan_AI_Bias_Auditor.md
│   └── Presentasi_10_Slide.md
│
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

### Alur Kerja Sistem

```
┌─────────────────┐
│  Data Generator │ → Synthetic Dataset (1000 aplikasi)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Bias Auditor   │ → Statistical Analysis (Gender, Age, Location)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Dashboard    │ → Interactive Visualization & Reports
└─────────────────┘
```

---

## 📊 Hasil Audit

### Sample Findings (Dataset Simulasi)

#### 1. Bias Gender

| Metrik                | Pria  | Wanita | Disparitas                 |
| --------------------- | ----- | ------ | -------------------------- |
| Total Aplikasi        | 520   | 480    | -                          |
| Approval Rate         | 63.5% | 48.3%  | **23.9%**                  |
| Rata-rata Skor Kredit | 655   | 652    | -                          |
| Kategori Bias         | -     | -      | **Sangat Tinggi (Kritis)** |

**Interpretasi:** Wanita memiliki approval rate 15.2 poin persentase lebih rendah meskipun skor kredit dan penghasilan setara. Ini mengindikasikan bias sistemik yang memerlukan immediate intervention.

#### 2. Bias Usia

| Kelompok Usia | Approval Rate | Status        |
| ------------- | ------------- | ------------- |
| 21-25 tahun   | 42.1%         | 🔴 Dirugikan  |
| 26-35 tahun   | 56.8%         | -             |
| 36-45 tahun   | 64.2%         | 🟢 Terfavorit |
| 46-55 tahun   | 58.5%         | -             |
| 56+ tahun     | 47.3%         | 🔴 Dirugikan  |

**Disparitas:** 34.4% (Sangat Tinggi)

#### 3. Bias Lokasi

| Region      | Approval Rate | Disparitas |
| ----------- | ------------- | ---------- |
| Jawa & Bali | 60.8%         | -          |
| Luar Jawa   | 44.2%         | **27.3%**  |

**Provinsi dengan Approval Rate Terendah:**

1. Papua: 38.5%
2. Kalimantan Timur: 41.2%
3. Sulawesi Selatan: 43.7%

---

## 🛠️ Teknologi

### Core Technologies

- **Python 3.8+** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning utilities

### Visualization

- **Streamlit** - Interactive dashboard framework
- **Plotly** - Advanced interactive charts
- **Seaborn** - Statistical data visualization
- **Matplotlib** - Base plotting library

### Development Tools

- **Git** - Version control
- **pytest** - Testing framework (untuk future development)
- **Black** - Code formatter (untuk future development)

### Why These Tools?

✅ **100% Open-Source & Gratis** - No licensing costs  
✅ **Large Community** - Extensive documentation & support  
✅ **Python Ecosystem** - Seamless integration  
✅ **Production-Ready** - Battle-tested in industry  
✅ **Easy to Learn** - Beginner-friendly

---

## 📚 Dokumentasi

### Dokumen Tersedia

1. **Laporan Akademis (1,185 kata)**

   - Path: [`docs/Laporan_AI_Bias_Auditor.md`](docs/Laporan_AI_Bias_Auditor.md)
   - Isi: Pendahuluan, Metodologi, Hasil, Kesimpulan, Referensi

2. **Presentasi 10 Slide**

   - Path: [`docs/Presentasi_10_Slide.md`](docs/Presentasi_10_Slide.md)
   - Isi: Executive summary untuk stakeholders

3. **Code Documentation**
   - Setiap module memiliki docstrings lengkap
   - Type hints untuk function parameters
   - Inline comments untuk complex logic

### API Documentation

#### `AIBiasAuditor` Class

```python
class AIBiasAuditor:
    """
    Kelas untuk mengaudit bias dalam model AI persetujuan kredit

    Parameters:
    -----------
    data_path : str, optional
        Path ke file CSV yang berisi data aplikasi kredit
    dataframe : pd.DataFrame, optional
        DataFrame pandas yang berisi data aplikasi

    Methods:
    --------
    audit_gender_bias() -> dict
        Audit bias berdasarkan gender

    audit_age_bias() -> dict
        Audit bias berdasarkan kelompok usia

    audit_location_bias() -> dict
        Audit bias berdasarkan lokasi geografis

    audit_comprehensive() -> dict
        Audit komprehensif semua dimensi

    generate_report() -> str
        Generate laporan audit dalam format text
    """
```

---

## 🗺️ Roadmap

### Version 1.0 (Current) ✅

- [x] Core audit functionality (gender, age, location)
- [x] Interactive dashboard dengan Streamlit
- [x] Comprehensive documentation
- [x] Sample dataset generator

### Version 1.1 (Next Sprint) 🚧

- [ ] Additional bias dimensions (education, occupation)
- [ ] Individual fairness metrics
- [ ] Counterfactual fairness analysis
- [ ] Export to PDF report

### Version 2.0 (Future) 🔮

- [ ] Integration dengan production ML pipelines
- [ ] Automated mitigation recommendations
- [ ] Explainable AI integration untuk root cause analysis
- [ ] Real-time monitoring dashboard
- [ ] REST API untuk programmatic access
- [ ] Multi-language support (English)

### Version 3.0 (Vision) 🌟

- [ ] Cloud deployment (Azure, AWS, GCP)
- [ ] Multi-tenant support
- [ ] Advanced ML model bias detection
- [ ] Regulatory compliance checker
- [ ] Integration dengan Fairlearn, AIF360

---

## 🤝 Kontribusi

Kontribusi sangat diterima! Proyek ini adalah open-source dan kami ingin membangun community untuk responsible AI di Indonesia.

### Cara Berkontribusi

1. **Fork repository ini**
2. **Buat feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push ke branch** (`git push origin feature/AmazingFeature`)
5. **Open Pull Request**

### Contribution Guidelines

- Ikuti Python PEP 8 style guide
- Tambahkan docstrings untuk functions dan classes
- Update dokumentasi jika ada perubahan API
- Tambahkan unit tests untuk new features
- Ensure all tests pass sebelum submit PR

### Areas untuk Kontribusi

- 🐛 Bug fixes
- ✨ New features (lihat Roadmap)
- 📝 Documentation improvements
- 🌍 Translations
- 🎨 UI/UX enhancements
- 📊 Additional visualization types
- 🧪 Testing & quality assurance

---

## 📄 Lisensi

Distributed under the MIT License. See `LICENSE` file for more information.

MIT License berarti Anda bebas untuk:

- ✅ Menggunakan untuk personal atau commercial
- ✅ Memodifikasi source code
- ✅ Mendistribusikan
- ✅ Sublicense

Dengan syarat:

- ⚠️ Include original license notice
- ⚠️ Disclaimer of liability

---

## 👤 Kontak

**Developer:** M. Ikhsan Pasaribu  
**Email:** mikhsanpasaribu@gmail.com  
**LinkedIn:** linkedin.com/in/mikhsanpasaribu  
**GitHub:** [@MIkhsanPasaribu](https://github.com/MIkhsanPasaribu)

## **Project Link:** [https://github.com/MIkhsanPasaribu/ai-bias-auditor](https://github.com/MIkhsanPasaribu/ai-bias-auditor)

## 🙏 Acknowledgments

Terima kasih kepada:

- Dosen Audit Sistem Informasi atas guidance dan feedback
- MIT Media Lab untuk research tentang AI bias
- Streamlit team untuk amazing framework
- Python community untuk ecosystem yang powerful
- Teman-teman mahasiswa untuk diskusi dan testing

---

## 📈 Status Proyek

![GitHub last commit](https://img.shields.io/github/last-commit/username/ai-bias-auditor)
![GitHub issues](https://img.shields.io/github/issues/username/ai-bias-auditor)
![GitHub pull requests](https://img.shields.io/github/issues-pr/username/ai-bias-auditor)
![GitHub stars](https://img.shields.io/github/stars/username/ai-bias-auditor?style=social)

---

## 📌 Citation

Jika Anda menggunakan AI Bias Auditor dalam research atau project Anda, mohon cite sebagai berikut:

```bibtex
@software{ai_bias_auditor_2025,
  author = {M. Ikhsan Pasaribu},
  title = {AI Bias Auditor: Sistem Audit Otomatis untuk Deteksi Bias AI dalam Persetujuan Kredit},
  year = {2025},
  url = {https://github.com/MIkhsanPasaribu/ai-bias-auditor}
}
```

---

<div align="center">

**Dibuat dengan ❤️ untuk Indonesia Emas 2045**

_"Membangun ekosistem AI yang adil dan bertanggung jawab"_

[⬆ Kembali ke atas](#-ai-bias-auditor-2025)

</div>
