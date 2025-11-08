# **WORKSHOP ADMINISTRASI JARINGAN**

**NAMA:** Renaldy Izza Briliandin Tino Saputra  
**NRP:** 3123600026  
**KELAS:** 2 D4 IT A

---

## **Deskripsi**

Repositori ini berisi kumpulan tugas dan laporan dari mata kuliah Workshop Administrasi Jaringan. Setiap folder `Tugas` mencakup topik-topik spesifik yang relevan dengan administrasi jaringan, mulai dari analisis protokol hingga konfigurasi server.

---

## **Isi Repositori**

### **[Tugas 1: Analisis Protokol Jaringan](./Tugas1/TugasReview.md)**

- **Analisis File `http.cap` dengan Wireshark:** Menganalisis lalu lintas HTTP untuk mengidentifikasi IP server dan klien, versi HTTP, serta waktu yang dibutuhkan untuk *request* dan *response*.
- **Tinjauan Lapisan OSI:** Penjelasan mengenai komunikasi *node-to-node*, *host-to-host*, dan *process-to-process*.
- **Rangkuman TCP:** Meliputi tahapan koneksi, transfer data, dan terminasi koneksi menggunakan protokol TCP.

### **[Tugas 4: Konfigurasi DNS Server](./Tugas4/konfigurasi-bind9.md)**

- **Instalasi dan Konfigurasi BIND9:** Panduan langkah demi langkah untuk menginstal dan mengonfigurasi server DNS BIND9 di Debian.
- **Pengaturan Zona DNS:** Konfigurasi zona DNS untuk domain `kelompok7.com` serta zona *reverse* DNS.
- **Konfigurasi Firewall:** Pengaturan `iptables` untuk mengizinkan lalu lintas DNS (port 53) dan mengaktifkan NAT (*Network Address Translation*).

### **[Tugas 5: Manajemen Server Email](./Tugas5/Review.md)**

- **Protokol Email:** Rangkuman protokol email seperti SMTP, POP3, IMAP, dan POP3S, beserta fungsi dan nomor port yang digunakan.
- **MX Record:** Penjelasan mengenai cara kerja *MX Record* untuk menentukan server email dalam sebuah domain.
- **Dasar-Dasar Email:** Pengenalan komponen dan alur kerja sistem email, dari *Mail User Agent* (MUA) hingga *Mail Delivery Agent* (MDA).

---

## **Validasi Dokumentasi**

Repositori ini dilengkapi dengan skrip Python untuk memeriksa tautan yang rusak dalam file Markdown. Untuk menjalankan pemeriksaan, gunakan perintah berikut:

```bash
python3 test_links.py
```
