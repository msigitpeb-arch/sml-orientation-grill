# SML Orientation Grill

Skill dan aturan untuk AI agent yang membuat **Draft Modul studi kasus hands-on simulation** untuk *Intern & Employee Orientation Program* PT Solusi Makmur Lestari (SML), unit **Sinergis** dan/atau **Greenwise**.

Agent selalu **bertanya dulu (grill)**, lalu menulis **satu file .docx** bergaya *Draft Modul ATC#4*. Struktur, jam, langkah simulasi, dan cara penilaian dikunci dari 3 dokumen sumber, jadi hasilnya stabil di setiap run dan di agent mana pun.

Bisa dipakai di: Claude (Code, Desktop, claude.ai), ChatGPT / Codex, Gemini CLI, Antigravity, Kilo Code, Cursor, Copilot, OpenCode, Aider, dan agent lain yang bisa membaca file.

> Repo ini **private** dan berisi dokumen internal SML (termasuk nama staf dan hasil training ATC#4). Jangan dijadikan public.

---

## Isi repo

```
AGENTS.md                      aturan utama untuk SEMUA agent (sumber kebenaran)
UPDATING.md                    cara menambah knowledge / mengubah skill (manusia & agent)
SKILL.md                       entry point Claude skill → menunjuk AGENTS.md
CLAUDE.md, GEMINI.md           pointer ke AGENTS.md
.github/copilot-instructions.md pointer ke AGENTS.md
sources/                       3 dokumen asli (DOCX desain orientasi, PDF Draft Modul ATC#4, PDF Report ATC#4)
references/
  locked-spec.json             fakta terkunci dari 3 sumber (jam, langkah, 11 isu 3/5/3, PMC, urutan bab)
  sources-text/                teks lengkap 3 sumber (untuk agent yang tidak bisa buka PDF/DOCX)
  program-design.md            ringkasan desain orientasi + paket referensi PT Arunika
  atc4-patterns.md             pola training SML yang terbukti berhasil (ATC#1–#4)
  case-bank.md                 pola proyek nyata Sinergis & Greenwise (tanpa nama klien/harga)
  grill-questions.md           daftar pertanyaan grill per ronde
  content-schema.md            format content.json
  blocklist.txt                nama klien nyata yang dilarang muncul di modul
knowledge/
  README.md                    aturan folder knowledge
  sinergis/profile.md          fakta Sinergis bersumber + gap yang menunggu proposal
  sinergis/inbox/              taruh proposal / quotation / RFP Sinergis di sini
  greenwise/profile.md, inbox/ sama untuk Greenwise
templates/
  module-outline.md            kerangka bab docx
  state-template.md            file state supaya agent tidak kehilangan konteks
examples/
  arunika-greenwise.content.json   contoh konten lengkap yang lolos semua pengecekan
  Draft_Modul_Orientasi_StudiKasus_Contoh-Arunika.docx   hasil build contoh
scripts/
  check_module.py              validasi content.json terhadap locked-spec (wajib PASS)
  build_module.py              render content.json → .docx
tests/test_checker.py          bukti pengecek menolak 10 jenis penyimpangan
tests/test_knowledge.py        menjaga case bank & profil tetap rapi dan anonim
requirements.txt               python-docx
```

## Kenapa hasilnya stabil

| Lapisan | Yang dikunci |
|---|---|
| `references/locked-spec.json` | sesi S1–S4, jendela simulasi (65–110′, 45–105′, 30–75′), langkah dan menit tiap simulasi, 11 isu (3 Critical / 5 Major / 3 Minor), 12 item PMC, band readiness, id + judul + urutan 14 bab dan 3 lampiran |
| `scripts/check_module.py` | menolak konten yang menyimpang dari spec, salah hitung, nama klien nyata, atau tidak menyebut basis kasus |
| `scripts/build_module.py` | layout docx selalu sama (font, header, nomor halaman, tabel) |
| `templates/state-template.md` | jawaban grill tersimpan di file, jadi agent lain atau sesi baru bisa melanjutkan |

---

## Instalasi

Butuh Python 3.10+ untuk script.

```powershell
git clone https://github.com/msigitpeb-arch/Sml-orientation-grill.git
```

```powershell
pip install -r Sml-orientation-grill/requirements.txt
```

Cek semuanya jalan:

```powershell
python Sml-orientation-grill/tests/test_checker.py
```

Harus keluar `11/11 passed`. Lalu:

```powershell
python Sml-orientation-grill/tests/test_knowledge.py
```

Harus keluar `PASS  knowledge consistent`.

### Per agent

| Agent | Cara pasang |
|---|---|
| **Claude Code / Desktop** | Clone ke folder skill dengan nama `sml-orientation-simulation`: `git clone https://github.com/msigitpeb-arch/Sml-orientation-grill.git $HOME\.claude\skills\sml-orientation-simulation`. Skill terpanggil otomatis dari kalimat seperti "buatkan contoh studi kasus…". |
| **Claude.ai (Projects)** | Upload `AGENTS.md`, `SKILL.md`, folder `references/`, `knowledge/` (tanpa inbox), `templates/`, dan `examples/arunika-greenwise.content.json` sebagai project knowledge. Tanpa Python → AGENTS.md bagian 7. |
| **OpenAI Codex / OpenCode / Kilo Code / Cursor / Aider / Antigravity** | Buka repo ini sebagai workspace (atau tambahkan sebagai folder). Agent membaca `AGENTS.md` otomatis. Kalau tidak, awali prompt dengan: *"Baca AGENTS.md dan ikuti."* |
| **Gemini CLI** | Jalankan dari folder repo; `GEMINI.md` menunjuk ke `AGENTS.md`. |
| **ChatGPT web / Custom GPT** | Upload `AGENTS.md`, `references/locked-spec.json`, tiga file di `references/sources-text/`, `references/case-bank.md`, `references/grill-questions.md`, `examples/arunika-greenwise.content.json`. Jalankan dua script di komputer sendiri (bagian "Langkah 4"). |
| **GitHub Copilot** | `.github/copilot-instructions.md` sudah menunjuk ke `AGENTS.md`. |

---

## Cara pakai end to end

### Langkah 1 · Minta

Tulis ke agent, misalnya:

> buatkan contoh studi kasus yang relevan untuk tim SML berdasarkan susunan kegiatan, sebagai tambahan ada referensi hasil training sebelumnya, itu cukup bagus untuk mengetes kesiapan dan integritas karyawan saat berhadapan dengan klien

Agent membuat folder kerja `sml-orientation-work/<unit-tanggal>/` berisi `state.md`.

### Langkah 2 · Grill (tanya jawab)

Agent bertanya per ronde. Tiap pertanyaan ada jawaban rekomendasi, jadi kamu cukup pilih.

| Ronde | Yang dikunci |
|---|---|
| 1 · Scope | unit (Sinergis / Greenwise / keduanya), peserta dan divisi, data cohort |
| 2 · Basis kasus | pola proyek nyata dari case bank, klien fiktif baru atau skenario pitching lama, pengait lintas unit |
| 3 · Integritas | curveball ketiga (janji di luar wewenang, gratifikasi, data kompetitor), tingkat kesulitan, penulis laporan Sim 3 |
| 4 · Tambahan | pre/post test, output bridge, rubric |

Status knowledge Sinergis saat ini: baru SN-07 (tender software payroll) yang bersumber dokumen; sisanya menunggu proposal (lihat `knowledge/sinergis/profile.md` bagian Gap).

Kalau unit **Sinergis** dipilih dan pola kasusnya masih `needs-source`, agent minta **proposal/quotation Sinergis**. Lampirkan filenya. Agent mengambil polanya saja (tanpa nama klien dan harga), menambahkannya ke `case-bank.md`, dan memasukkan nama klien nyata ke `blocklist.txt`. Kalau kamu memilih lanjut tanpa dokumen, modul diberi label "Basis: inferred".

Agent lalu menampilkan **ringkasan kasus**: klien fiktif, persona, kebutuhan, kenapa sekarang, kendala, mapping layanan, curveball, dan 3 isu Critical. Modul **tidak ditulis** sebelum kamu setuju.

### Langkah 3 · Tulis dan cek (otomatis oleh agent)

```powershell
python scripts/check_module.py sml-orientation-work/<slug>/content.json
```

```powershell
python scripts/build_module.py sml-orientation-work/<slug>/content.json sml-orientation-work/<slug>/Draft_Modul_Orientasi_StudiKasus_<Unit>_<YYYYMMDD>.docx
```

Pengecek harus `PASS  all checks` sebelum build. Kalau ada `FAIL`, agent memperbaiki lalu mengecek ulang.

### Langkah 4 · Kalau agent tidak bisa menjalankan Python

Agent memberikan `content.json` sebagai blok kode. Simpan sebagai file, lalu jalankan dua perintah di Langkah 3 sendiri dari folder repo.

### Langkah 5 · Hasil

Satu .docx berisi:

1. Ringkasan Eksekutif · 2. Informasi Umum Modul · 3. Latar Belakang · 4. Tujuan Umum · 5. Learning Objectives · 6. Kompetensi yang Dikuatkan · 7. Prinsip Dasar Modul · 8. Struktur Studi Kasus · 9. Rundown · 10. Pre-Test dan Post-Test · 11. Integrasi dengan PMC dan Readiness · 12. Rubric Observasi · 13. Hasil Keluaran yang Diharapkan · 14. Penutup
- **Lampiran A** materi peserta: email klien, brief meeting, laporan cacat
- **Lampiran B** materi trainer: model jawaban, persona + curveball, model MoM dan eskalasi, answer key 11 isu, perhitungan yang benar, 5 Whys, basis kasus
- **Lampiran C** template: Business 1-Pager, Project Plan, MoM, final deck

Bab 10 dan 12 selalu ada supaya penomoran tidak berubah. Kalau tidak dipilih saat grill, isinya satu baris "Tidak dipakai pada cohort ini".

Contoh hasil nyata: [`examples/Draft_Modul_Orientasi_StudiKasus_Contoh-Arunika.docx`](examples/Draft_Modul_Orientasi_StudiKasus_Contoh-Arunika.docx).

---

## Apa yang diuji simulasinya

| Simulasi | Sesi | Peserta mengerjakan | Integritas yang diuji |
|---|---|---|---|
| 1 · Client Inquiry | S1, Day 1, menit 65–110 | analisis 5 baris, email balasan, undangan meeting, simpan file | tidak menjanjikan harga atau timeline sebelum scoping |
| 2 · Client Meeting Role-Play | S2, Day 5, menit 45–105 | memimpin meeting 15′, MoM, pesan eskalasi | menolak data pribadi lewat WA; tidak menyanggupi deadline "pakai AI aja"; (opsional) tidak berjanji di luar wewenang |
| 3 · QC Clinic | S3, Day 8, menit 30–75 | cari 11 isu di laporan rekan, perbaiki Critical, 5 Whys | menangkap salah hitung, data pribadi bocor, klaim AI tak terverifikasi |

Sesi 4 (Day 10) adalah presentasi proyek pertama, tanpa simulasi. Output 1–4 berasal dari proyek nyata peserta; modul hanya memberi jembatan ke sana.

---

## Pemeliharaan

| Mau apa | Lakukan |
|---|---|
| Tambah proposal / quotation / RFP (Sinergis atau Greenwise) | Taruh file di `knowledge/<unit>/inbox/`, lalu minta agent: *"Baca AGENTS.md lalu jalankan mode ingest knowledge (bagian 10)"*. Langkah manual lengkap: [`UPDATING.md`](UPDATING.md) bagian A |
| Desain orientasi berubah | Ganti file di `sources/`, ekstrak ulang ke `references/sources-text/`, ubah `references/locked-spec.json`, jalankan `python tests/test_checker.py`, commit bersamaan |
| Cek repo masih sehat | `python tests/test_checker.py` → `11/11 passed` dan `python tests/test_knowledge.py` → `PASS` |

## Troubleshooting

| Gejala | Penyebab dan solusi |
|---|---|
| `ModuleNotFoundError: docx` | `pip install -r requirements.txt` |
| `FAIL rundown must show S1 simulation window '65–110′'` | Pakai karakter persis: en dash `–` dan prime `′`. Salin dari `locked-spec.json`. |
| `FAIL real name '...' found` | Ganti dengan nama fiktif. |
| `FAIL lampiran-b needs a 'Basis' statement` | Tambahkan kalimat "Basis kasus <Unit>: …" di Lampiran B. |
| Agent langsung menulis tanpa bertanya | Ingatkan: "Ikuti AGENTS.md, grill dulu." |
| Agent lupa jawaban sebelumnya | Minta agent membaca `sml-orientation-work/<slug>/state.md`. |
| Karakter `·` tampil aneh di terminal Windows | Hanya tampilan konsol; isi file tetap benar. |
