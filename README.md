## GIT DAN GITHUB – PROYEK DOKTER_HAMA_BOT

### A. Pengertian Git dan GitHub

**1. Git**

Git adalah sistem pengontrol versi (Version Control System) yang digunakan untuk mencatat dan mengelola perubahan pada file proyek.

Fungsi Git:
- Mencatat perubahan kode program.
- Menyimpan riwayat perubahan.
- Membantu mengembalikan versi sebelumnya.
- Mempermudah kerja sama dalam pengembangan proyek.

**2. GitHub**

GitHub adalah platform online untuk menyimpan repository Git dan berkolaborasi dengan anggota kelompok.

Fungsi GitHub:
- Menyimpan proyek secara online.
- Membagikan kode kepada anggota kelompok.
- Mengelola branch.
- Melakukan penggabungan kode melalui Pull Request.

**Perbedaan Git dan GitHub:**
- Git digunakan untuk mengelola perubahan kode di komputer.
- GitHub digunakan untuk menyimpan dan membagikan repository secara online.

---

### B. Istilah Penting dalam Git dan GitHub

**1. Repository**

Tempat penyimpanan file proyek beserta riwayat perubahannya.

**2. Branch**

Cabang pengembangan yang digunakan untuk memisahkan pekerjaan.

Dalam proyek Dokter_Hama_Bot terdapat dua branch:

- `main`: branch utama yang berisi versi utama proyek.
- `development`: branch untuk mengembangkan dan memperbarui fitur.

**3. Commit**

Proses menyimpan perubahan ke dalam riwayat Git. Setiap commit memiliki pesan sebagai keterangan perubahan.

**4. Push**

Proses mengirim perubahan dari repository lokal ke GitHub.

**5. Pull**

Proses mengambil pembaruan dari repository online dan menggabungkannya ke branch lokal.

**6. Merge**

Proses menggabungkan perubahan dari satu branch ke branch lainnya.

**7. Pull Request (PR)**

Permintaan untuk menggabungkan perubahan dari satu branch atau repository ke repository tujuan.

**8. Fork**

Membuat salinan repository milik orang lain ke akun GitHub sendiri agar dapat dikembangkan secara terpisah.

---

### C. Perintah Dasar Git

| Perintah | Fungsi |
|---|---|
| `git init` | Membuat repository Git lokal |
| `git clone` | Menyalin repository dari GitHub |
| `git add .` | Menambahkan semua perubahan ke staging area |
| `git commit -m "pesan"` | Menyimpan perubahan |
| `git status` | Memeriksa kondisi repository |
| `git branch` | Melihat branch lokal |
| `git branch -a` | Melihat branch lokal dan remote |
| `git switch main` | Berpindah ke branch main |
| `git switch development` | Berpindah ke branch development |
| `git remote -v` | Melihat alamat repository remote |
| `git push` | Mengirim perubahan ke GitHub |
| `git pull` | Mengambil dan menggabungkan pembaruan |

---

### D. Langkah-Langkah Menggunakan Git dan GitHub

**1. Membuat repository lokal**

```bash
git init
```

Digunakan untuk menginisialisasi folder proyek agar dapat dikelola menggunakan Git.

**2. Menambahkan file**

```bash
git add .
```

Digunakan untuk memasukkan perubahan file ke staging area sebelum disimpan.

**3. Membuat commit**

```bash
git commit -m "Menambahkan file baru"
```

Digunakan untuk menyimpan perubahan ke riwayat Git.

**4. Memeriksa status repository**

```bash
git status
```

Digunakan untuk melihat apakah terdapat perubahan yang belum di-commit.

**5. Mengambil repository dari GitHub**

```bash
git clone -b development URL_REPOSITORY
```

Digunakan untuk menyalin repository GitHub sekaligus memilih branch development.

**6. Masuk ke folder repository**

```bash
cd Dokter_Hama_Bot
```

**7. Memeriksa branch**

```bash
git branch
```

Digunakan untuk melihat branch yang tersedia di komputer.

**8. Berpindah branch**

```bash
git switch development
```

Digunakan untuk berpindah ke branch development.

---

### E. Cara Memperbarui File Proyek

Jika ingin memperbarui kode yang sudah pernah dikirim ke GitHub, lakukan langkah berikut:

1. Buka folder repository lokal.
2. Pastikan berada di branch development.
3. Buka file Python yang ingin diperbarui.
4. Lakukan perubahan kode.
5. Simpan menggunakan `Ctrl + S`.
6. Periksa perubahan menggunakan `git status`.

Contoh file yang diperbarui pada proyek Dokter_Hama_Bot:
- `Keyboard.py`
- `service_logic.py`

Jika muncul status `modified`, artinya file tersebut telah mengalami perubahan.

Setelah itu jalankan:

```bash
git add .
```

```bash
git commit -m "Memperbarui logika chatbot dan keyboard"
```

```bash
git push origin development
```

Perintah terakhir digunakan untuk mengirim perubahan ke branch development di GitHub.

---

### F. Memahami Pull Request

Pull Request merupakan proses pengajuan penggabungan perubahan ke branch tujuan.

Pada proyek Dokter_Hama_Bot, terdapat dua repository:

**Repository asli kelompok:**
`utcupp/Dokter_Hama_Bot`

**Repository fork pribadi:**
`zufartsabitamatullah-ux/Dokter_Hama_Bot`

Jika ingin mengirim perubahan dari repository fork ke repository asli kelompok, pengaturannya adalah:

- Base repository: `utcupp/Dokter_Hama_Bot`
- Base branch: `main`
- Head repository: `zufartsabitamatullah-ux/Dokter_Hama_Bot`
- Compare branch: `development`

Arah penggabungan:

`development → main`

Langkah membuat Pull Request:

1. Buka repository fork pribadi.
2. Pilih branch development.
3. Klik Compare & pull request.
4. Pastikan pengaturan Base dan Compare benar.
5. Isi judul dan deskripsi.
6. Klik Create pull request.
7. Tunggu pemeriksaan dan persetujuan pengelola repository asli.
8. Jika disetujui, perubahan dapat di-merge ke main.

**Catatan penting:**

Pull Request belum berarti perubahan sudah masuk ke branch main. Perubahan baru masuk setelah proses merge berhasil.

---

### G. Cara Teman Mengambil Pembaruan

Setelah perubahan berhasil di-merge ke repository asli kelompok, anggota lain dapat mengambil pembaruan dengan perintah:

```bash
git switch main
```

Kemudian:

```bash
git pull origin main
```

Dengan begitu, file terbaru dari repository utama akan diperbarui di komputer masing-masing.

---

### H. Alur Kerja Git dan GitHub

Urutan kerja yang perlu diingat:

1. Membuka repository proyek.
2. Berpindah ke branch development.
3. Mengubah kode program.
4. Menyimpan perubahan.
5. Menjalankan `git status`.
6. Menjalankan `git add .`.
7. Menjalankan `git commit`.
8. Menjalankan `git push origin development`.
9. Membuat Pull Request.
10. Menunggu persetujuan pengelola.
11. Melakukan merge ke main.
12. Anggota kelompok mengambil pembaruan menggunakan git pull.

---

### I. Kesimpulan

Git dan GitHub sangat membantu dalam pengembangan proyek secara berkelompok. Git digunakan untuk mencatat perubahan kode, sedangkan GitHub digunakan untuk menyimpan dan membagikan proyek secara online.

Dengan adanya branch main dan development, pekerjaan pengembangan dapat dilakukan secara terpisah dari versi utama proyek.

Melalui proses add, commit, push, Pull Request, dan merge, setiap perubahan dapat dikelola dengan lebih teratur sehingga memudahkan anggota kelompok dalam bekerja sama mengembangkan Bot Telegram Dokter_Hama_Bot.
