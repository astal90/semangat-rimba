# Kota Pusaka

Kota dibina sebagai model 3D dalam Blender (seni dan susun atur sendiri), dilukis sekali dari sudut kamera game, kemudian dipotong menjadi petak gambar.

- `asas.py` bahan, kamera, cahaya. `benda.py` bangunan, gerai, pokok. `kota.py` susun atur seluruh kota. `contoh.py` satu sudut sebagai contoh.
- Pasang Blender: `pip install bpy --target <folder>` dan jalankan dengan `BPY=<folder>`. Perlu juga `numpy` dan `opencv-python-headless`.

1. Pratonton (kira-kira 40 saat): `python3 kota.py lukis <folder> 16 8`
2. Data jalan, objek pelindung dan kedudukan: `python3 kota.py data kota.json`. Salin kedudukan px yang dicetak ke `Z.kota` dan pintu zon lain dalam `index.html`.
3. Lukisan penuh (kira-kira 25 minit pada 4 teras): `python3 kota.py lukis <folder> 72 20 5 3`. Petak yang sudah ada dilangkau, jadi ia boleh disambung.
4. `python3 pasang.py <folder> kota.json ../../map`, kemudian `python3 alat/manifest.py .` dari akar repo.

Langkah 2 dan 3 mesti guna `kota.py` yang sama, sebab kedudukan rawak pokok bergantung pada susunan kod.
