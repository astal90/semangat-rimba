# Semangat Rimba

Game ini dihoskan di GitHub Pages: https://astal90.github.io/semangat-rimba/

App PC (EXE) dan Android (APK) menyemak `version.json` di sini setiap kali dibuka,
dan memuat turun fail yang berubah sahaja.

## Cara terbitkan versi baru
1. Ganti fail game (index.html, *.js, *.jpg, map/...).
2. Jalankan `python3 alat/manifest.py .` untuk jana `version.json` baru.
3. Commit dan push ke `main`.
