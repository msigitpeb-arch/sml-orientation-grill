# knowledge/

Tempat pengetahuan nyata Sinergis dan Greenwise yang menjadi dasar studi kasus. Siapa pun yang punya akses ke repo boleh menambah isinya. Caranya ada di `UPDATING.md` di root repo.

## Struktur

```
knowledge/
  sinergis/
    profile.md     apa yang SUDAH diketahui tentang Sinergis + sumbernya + gap yang belum terisi
    inbox/         taruh dokumen mentah di sini (proposal, quotation, RFP, laporan, MoM)
  greenwise/
    profile.md
    inbox/
```

## Tiga lapis pengetahuan

| Lapis | File | Isinya | Dipakai agent untuk |
|---|---|---|---|
| 1 · Mentah | `knowledge/<unit>/inbox/*` | dokumen asli (boleh ada nama klien dan harga, karena repo private) | dibaca sekali saat ingest |
| 2 · Profil unit | `knowledge/<unit>/profile.md` | layanan, klien tipikal, cara kerja, bukti; tiap fakta ada sumbernya | grill (rekomendasi jawaban) dan latar belakang modul |
| 3 · Pola kasus | `references/case-bank.md` | pola proyek siap pakai, tanpa nama klien dan harga | membangun kasus fiktif |

Modul hanya boleh mengambil dari lapis 2 dan 3. Nama nyata dari lapis 1 masuk ke `references/blocklist.txt`.

## Penamaan file di inbox

`<YYYYMMDD>_<jenis>_<klien-singkat>_<topik>.<ext>`, contoh: `20270110_proposal_klienA_rekrutmen-operator.pdf`.
Jenis: `proposal`, `quotation`, `rfp`, `report`, `mom`, `pitch`, `other`.

## Aturan

- Repo ini private. Tetap jangan masukkan data pribadi karyawan klien (daftar gaji, NIK, CV kandidat). Kalau dokumennya memuat itu, hapus atau samarkan bagian tersebut sebelum di-commit.
- File maksimal 50 MB (batas aman GitHub). File lebih besar: simpan di drive kantor dan cantumkan link-nya di `profile.md`.
- Setelah dokumen di-ingest, biarkan tetap di `inbox/` sebagai arsip dan catat di tabel "Dokumen yang sudah di-ingest" di `profile.md`.
