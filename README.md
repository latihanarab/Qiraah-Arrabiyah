# Belajar Qira'ah Arab, bab 1-10

Situs statis untuk belajar dari buku *Al-Qira'ah Al-Arabiyyah lin-Nathiqin bi Ghairiha* (Ubaidah Khalil Asy-Syabli).

- `index.html`: beranda
- `reader.html`: teks Arab berharakat, kosakata, dan terjemahan Indonesia bab 1-10
- `latihan.html`: sekitar 1.100 soal pilihan ganda gaya TOAFL dengan pembahasan

Cukup buka `index.html` di browser, atau aktifkan GitHub Pages (branch `main`, folder root).

`src/` berisi sumber: teks per bab (`out_*.md`), soal per bab (`q/babN.py`), dan skrip pembangun (`build.py` untuk reader, `q/build_all.py` untuk latihan). Skrip dijalankan dari folder kerja asalnya, jadi path relatif perlu disesuaikan.

Catatan: teks Arab disalin dari gambar halaman buku, sehingga ada harakat yang bisa meleset. Isi buku bukan milik pembuat repo ini; repo dibuat privat.
