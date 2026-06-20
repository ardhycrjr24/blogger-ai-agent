@echo off
echo ===================================================
echo [Blogger AI Agent] Menyiapkan Lingkungan Lokal...
echo ===================================================

if exist ".venv" goto venv_exists

echo [1/3] Membuat Virtual Environment .venv...
python -m venv .venv
if %ERRORLEVEL% neq 0 (
    echo ERROR: Gagal membuat virtual environment. Pastikan Python 3 telah terinstal.
    pause
    exit /b 1
)
goto install_deps

:venv_exists
echo [1/3] Virtual Environment .venv sudah ada.

:install_deps
echo [2/3] Menginstal dependensi dari requirements.txt...
.venv\Scripts\python.exe -m pip install --upgrade pip
if %ERRORLEVEL% neq 0 (
    echo Warning: Gagal memperbarui pip, mencoba langsung menginstal paket...
)

.venv\Scripts\pip.exe install -r requirements.txt
if %ERRORLEVEL% neq 0 (
    echo ERROR: Gagal menginstal dependensi.
    pause
    exit /b 1
)

echo [3/3] Menjalankan Dashboard Streamlit...
echo Dashboard akan terbuka otomatis di browser Anda.
echo Tekan Ctrl+C di terminal ini untuk menghentikan server.
echo ---------------------------------------------------
.venv\Scripts\python.exe -m streamlit run app.py

pause
