# Semangat Rimba

Game ini dihoskan di GitHub Pages: https://astal90.github.io/semangat-rimba/

App PC (EXE) dan Android (APK) menyemak `version.json` di sini setiap kali dibuka,
dan memuat turun fail yang berubah sahaja. Kemas kini wajib: game tidak dibuka sehingga ia lengkap dan sah.

## Cara terbitkan versi baru
1. Ganti fail game (index.html, *.js, *.jpg, map/...).
2. Jika `alat/bahasa/bahasa.txt` berubah, jalankan `python3 alat/bahasa/bina.py`.
3. Jalankan `python3 alat/manifest.py .` untuk jana `version.json` baru.
4. Commit dan push ke `main`.
