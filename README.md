# 📝 Blogger AI Agent Dashboard

**Blogger AI Agent Dashboard** adalah aplikasi web internal berbasis antarmuka grafis (GUI) yang dirancang untuk mempercepat dan mengotomatiskan pembuatan draf artikel tutorial teknis. Aplikasi ini menggunakan model Large Language Models (LLM) untuk mengonversi topik, kategori, dan instruksi khusus menjadi artikel berformat HTML siap pakai, lalu mengirimkannya secara otomatis sebagai draf ke Google Blogger menggunakan integrasi API v3.

Proyek ini dibangun dengan **Streamlit** dan menyediakan antarmuka WYSIWYG yang interaktif, meniadakan kebutuhan untuk menggunakan CLI dalam pembuatan dan publikasi konten teknis.

---

## ✨ Fitur Utama
- **AI Content Generator:** Menulis artikel tutorial teknis berformat HTML yang rapi menggunakan berbagai model AI.
- **Multiple AI Providers:** Mendukung model dari **OpenRouter**, **Groq**, **ZenMux**, **OpenAI**, dan **Anthropic** (dapat diatur secara dinamis).
- **Google Blogger Integration:** Terhubung langsung dengan akun Google Blogger Anda via otentikasi OAuth 2.0 yang aman.
- **Visual Preview (WYSIWYG):** Lihat pratinjau hasil HTML yang digenerate sebelum di-push ke Blogger.
- **Safety First (`isDraft=True`):** Artikel selalu di-push sebagai status "Draft" sehingga tidak langsung dipublikasikan sebelum ditinjau ulang oleh Anda di dashboard Blogger.
- **Usage & Cost Analytics:** Lacak penggunaan token model, riwayat pembuatan artikel, dan estimasi biaya secara akumulatif.

## 🚧 Status Pengembangan (Development Progress)
Saat ini proyek masih dalam tahap pengembangan aktif dengan pembagian fase sebagai berikut:

### ✅ Selesai (Fase 1: UI/UX & Frontend)
- Desain antarmuka utama menggunakan Streamlit.
- Sistem navigasi sidebar dan layouting (Responsive).
- Halaman form pembuatan draf artikel (Topik, Kategori, Instruksi Khusus).
- Visualisasi Analytics & Usage (Mock data tracking).
- Pengaturan Global & UI integrasi API Keys.

### ⏳ Belum Selesai / Akan Datang (Fase 2 & Fase 3)
- **Integrasi Backend AI (Fase 2):** Menghubungkan form UI dengan panggilan API LLM (OpenAI/Anthropic) yang sesungguhnya.
- **Otentikasi OAuth Blogger (Fase 2):** Alur login Google API dan pengiriman draf artikel ke Blogger secara live.
- **Database Lokal (Fase 3):** Implementasi SQLite3 untuk menyimpan riwayat pembuatan artikel secara permanen.
- **Load History (Fase 3):** Memuat kembali draf lama ke dalam editor.

---

## 🛠️ Teknologi yang Digunakan
- **Frontend & UI:** [Streamlit](https://streamlit.io/) (Python)
- **Backend & Logic:** Python 3.10+
- **AI Integration:** SDK OpenAI & Anthropic
- **Google API:** Google Auth OAuthLib & Google API Python Client (Blogger API v3)
- **Manajemen Environment:** `python-dotenv`

---

## 🚀 Cara Instalasi dan Setup

### 1. Clone Repository
```bash
git clone https://github.com/username-anda/blogger-ai-agent.git
cd blogger-ai-agent
```

### 2. Buat Virtual Environment & Install Dependencies
Pastikan Anda menggunakan Python 3.10 atau lebih baru.
```bash
python -m venv .venv
# Aktifkan virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install semua kebutuhan
pip install -r requirements.txt
```

### 3. Konfigurasi Environment Variables (`.env`)
Buat berkas `.env` di root direktori proyek, dan isikan kredensial berikut (sesuaikan dengan API Key yang Anda miliki):

```env
OPENAI_API_KEY=sk-proj-xxxxxxxx
ANTHROPIC_API_KEY=ant-api-xxxxxxxx
ZENMUX_API_KEY=zm-xxxxxxxx
BLOG_ID=1234567890123456789
BLOGGER_CLIENT_ID=xxxxxxxx-xxxxxxxx.apps.googleusercontent.com
BLOGGER_CLIENT_SECRET=GOCSPX-xxxxxxxx
```

### 4. Setup Otentikasi Google Cloud (Blogger API v3)
Untuk dapat melakukan push otomatis ke Blogger, Anda harus memiliki kredensial OAuth 2.0:
1. Pergi ke [Google Cloud Console](https://console.cloud.google.com/).
2. Buat proyek baru dan aktifkan **Blogger API v3**.
3. Buat kredensial OAuth 2.0 Client ID (jenis aplikasi: Desktop atau Web).
4. Unduh berkas JSON kredensial tersebut, ubah namanya menjadi `credentials.json`, dan letakkan di dalam folder `credentials/`.

> **Catatan:** Saat aplikasi pertama kali dijalankan dan dikoneksikan ke Blogger, browser akan terbuka untuk otentikasi. Setelah berhasil, berkas `token.json` akan otomatis dibuat di folder `credentials/`.

---

## 🏃‍♂️ Menjalankan Aplikasi
Anda dapat menjalankan aplikasi menggunakan skrip yang sudah disediakan atau langsung menggunakan Streamlit.

**Menjalankan melalui batch file (Windows):**
Klik ganda pada file `run_local.bat` atau jalankan lewat terminal:
```bash
run_local.bat
```

**Menjalankan langsung via Streamlit:**
```bash
streamlit run app.py
```
Aplikasi akan secara otomatis terbuka di browser default Anda (biasanya di `http://localhost:8501`).

---

## 📂 Struktur Proyek
```text
blogger-ai-agent/
├── .env                  # Konfigurasi environment (diabaikan oleh git)
├── .gitignore            # Daftar file/folder yang diabaikan Git
├── requirements.txt      # Daftar dependensi library Python
├── app.py                # File utama (Streamlit Dashboard & Controller)
├── run_local.bat         # Script cepat untuk menjalankan aplikasi lokal
├── doc/                  # Berisi dokumen panduan, spesifikasi (PRD.md), dan log (progress.md)
└── credentials/          # (Opsional) Tempat meletakkan credentials.json Google OAuth
```

---

## 🔒 Keamanan & Praktik Terbaik
- **JANGAN** pernah mengkomit file `.env`, `credentials.json`, atau `token.json` ke repositori publik. Semuanya telah didaftarkan dalam `.gitignore`.
- Selalu tinjau draf yang telah di-push di dasbor Blogger asli sebelum memublikasikannya secara online.

## 📄 Lisensi
Proyek ini dibuat untuk keperluan utilitas otomatisasi blogging (Internal/Pribadi).
