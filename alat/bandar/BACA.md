# Map besar Kota Pusaka (762 x 762 unit)

Map ini tidak dilukis sebagai satu gambar. Game menyusunnya semasa berjalan (`lukisan.js`) daripada tekstur lantai berulang dan keping objek, jadi muat turunnya kecil walaupun mapnya luas. Semua gambar dibuat untuk game ini.

1. `python3 sprit.py <folder gambar asal> ../../map` memotong gambar, menyusun atlas `map/bandar_a*.webp` dan tekstur `map/bandar_t*.webp`. Gambar asal: `/mnt/project-files/bandar-besar/gambar/`. Saiz setiap objek (unit) ada dalam `s(...)` dan `G`.
2. `python3 bandar.py ../../map` menulis `map/bandar.js` (laluan, senarai objek), `bandar_bahan.webp` (jenis lantai) dan `bandar_bayang.webp`. Semua susun atur ada dalam fail ini. Ia mencetak TERPUTUS jika tempat penting tidak boleh sampai.
3. `node kecil.js <url game> kecil.png 3000` melukis seluruh map; kecilkan kepada 2048 x 1024 sebagai `map/bandar_kecil.webp` (peta mini). Perlu Playwright.

- Unit x ke kanan-bawah skrin, z ke kiri-bawah. Kamera map ini 30 darjah (`d3:1`), map lain 36.
- Jenis objek: 0 dilihat dari atas, 1 rata, 2 berdiri menghadap kamera (pokok), 3 dilipat pada bucu hadapan (bangunan, tembok, tebing), 4 tangga tebing.
- Kedudukan NPC, pintu dan raksasa: `Z.kota` dalam `index.html`. Jika susun atur berubah banyak, naikkan `kv` dalam `snap()` dan `begin()` supaya simpanan lama bermula semula di dataran.
- Tekstur dan atlas mengambil fail sementara di `/tmp/k`.
- `alat/kota/` ialah kota lama (Blender) yang sudah digantikan.
