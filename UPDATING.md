# UPDATING.md · cara memperbarui knowledge dan skill

Untuk siapa pun yang punya akses ke repo ini, manusia maupun AI agent. Ada tiga jenis update:

| Jenis | Contoh | Bagian |
|---|---|---|
| A · Tambah knowledge | proposal/quotation Sinergis baru, RFP Greenwise baru | A |
| B · Ubah aturan atau struktur modul | desain orientasi berubah, jumlah isu Sim 3 berubah | B |
| C · Perbaiki teks atau script | typo, penjelasan kurang jelas, bug script | C |

Sebelum dan sesudah update apa pun, jalankan:

```powershell
python tests/test_checker.py
```

```powershell
python tests/test_knowledge.py
```

Keduanya harus lulus semua.

---

## A · Tambah knowledge (paling sering)

### Cara cepat: suruh agent

1. Clone repo dan masuk ke foldernya.
2. Taruh dokumen di `knowledge/<sinergis|greenwise>/inbox/` dengan nama `<YYYYMMDD>_<jenis>_<klien-singkat>_<topik>.<ext>` (aturan lengkap di `knowledge/README.md`).
3. Buka agent apa pun (Claude, Codex, Gemini, Antigravity, Kilo, dll.) di folder repo, lalu kirim prompt ini:

```text
Baca AGENTS.md lalu jalankan mode "ingest knowledge" (bagian 10) untuk file baru di knowledge/sinergis/inbox/. Tunjukkan perubahan sebelum commit.
```

4. Periksa perubahan yang ditunjukkan agent, lalu setujui commit dan push.

### Cara manual (tanpa agent)

1. Taruh dokumen di `knowledge/<unit>/inbox/`.
2. Baca dokumennya, lalu catat di `knowledge/<unit>/profile.md`:
   - fakta baru di tabel "Fakta yang sudah bersumber" (nomor F berikutnya, kolom sumber berisi nama file);
   - baris baru di "Dokumen yang sudah di-ingest";
   - hapus baris di "Gap" yang sekarang sudah terjawab.
3. Di `references/case-bank.md`:
   - kalau dokumen mendukung entri `needs-source` yang ada (mis. SN-02 rekrutmen), ganti status jadi `sourced`, tambahkan baris `- Source:`, dan perbaiki isi entri sesuai dokumen;
   - kalau polanya baru, tambahkan entri baru dengan nomor berikutnya (format di akhir file).
   - **Jangan** tulis nama klien, nama orang, harga, atau nilai kontrak. Tulis jenis kliennya saja ("perusahaan manufaktur garmen 1.200 karyawan").
4. Tambahkan nama klien nyata (dan nama proyek yang khas) ke `references/blocklist.txt`, satu per baris.
5. Jalankan dua tes di atas.
6. Commit:

```powershell
git add knowledge references
```

```powershell
git commit -m "Ingest <jenis> <unit>: <topik singkat>"
```

```powershell
git push
```

### Checklist ingest

- [ ] Dokumen ada di `inbox/` dengan nama standar, tanpa data pribadi karyawan klien
- [ ] `profile.md`: fakta baru + sumber, tabel ingest, gap diperbarui
- [ ] `case-bank.md`: entri baru atau `needs-source` → `sourced`, tanpa nama dan harga
- [ ] `blocklist.txt`: nama klien nyata ditambahkan
- [ ] `python tests/test_knowledge.py` dan `python tests/test_checker.py` lulus

---

## B · Ubah aturan atau struktur modul

Struktur modul dikunci dari 3 dokumen sumber. Urutan mengubahnya:

1. Ganti dokumen di `sources/` (simpan versi lama di riwayat git; jangan ganti nama file kecuali perlu).
2. Ekstrak ulang teksnya ke `references/sources-text/` (01 desain, 02 Draft Modul, 03 Report). Untuk DOCX dan PDF bisa minta agent: "ekstrak ulang teks sumber ke references/sources-text sesuai format file yang ada".
3. Ubah nilai yang berubah di `references/locked-spec.json`.
4. Sesuaikan `examples/arunika-greenwise.content.json` sampai `python scripts/check_module.py examples/arunika-greenwise.content.json` → `PASS`.
5. Build ulang contoh docx:

```powershell
python scripts/build_module.py examples/arunika-greenwise.content.json examples/Draft_Modul_Orientasi_StudiKasus_Contoh-Arunika.docx
```

6. Perbarui ringkasan di `references/program-design.md`, aturan di `AGENTS.md`, dan `README.md` bila angkanya disebut di sana.
7. Jalankan kedua tes, lalu commit semuanya dalam satu commit.

---

## C · Perbaiki teks atau script

- Aturan agent ada di `AGENTS.md`. File lain (`SKILL.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`) hanya menunjuk ke sana; jangan menyalin aturan ke file-file itu.
- Mengubah `scripts/check_module.py`: tambahkan mutasi baru di `tests/test_checker.py` yang membuktikan cek barunya bekerja.
- Mengubah `scripts/build_module.py`: build ulang contoh docx dan buka hasilnya sekali di Word.

---

## Memakai versi terbaru

| Lokasi | Perintah |
|---|---|
| Claude Code / Desktop (skill di `~/.claude/skills/sml-orientation-simulation`) | `git -C $HOME\.claude\skills\sml-orientation-simulation pull` |
| Folder clone lain | `git pull` di folder itu |
| Claude.ai Project / ChatGPT | upload ulang file yang berubah (lihat `README.md` bagian Instalasi) |
