# Peta lukisan

Setiap zon ialah satu lukisan. Kota Pusaka tidak dibuat di sini: lihat `alat/kota/BACA.md`. `geo.py` menanda laluan dan halangan, `depan.py` menanda objek yang melindungi watak,
dan `bina.py` menghasilkan `map/map.js` serta petak gambar. Semua kedudukan dalam piksel lukisan asal.

1. Besarkan lukisan 4x (Real-ESRGAN x4plus) dan simpan sebagai `big_<id>.png`.
2. Tambah zon dalam `geo.py`, kemudian jalankan `python3 bina.py <folder gambar besar> ../../map`.
3. Tambah zon yang sama dalam `Z` dan `SKY` (index.html), `MAP_UNSUR` (pet.js) dan `DUNIA` (antaramuka.js).
4. Jalankan `python3 alat/manifest.py .` dari akar repo.
