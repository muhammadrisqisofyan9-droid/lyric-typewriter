# Lyric Typewriter

Animasi lirik di terminal: tiap karakter diketik satu per satu dengan jeda yang bisa diatur, lalu tiap baris menunggu sebelum baris berikutnya muncul. Cocok buat intro video, screen recording, atau sekadar iseng di terminal.

## Cara kerja

- Daftar baris lirik disimpan sebagai list `(teks, kecepatan_ketik, jeda_baris)`
- Tiap karakter ditulis dengan `sys.stdout.write` + `flush()` supaya muncul real-time, bukan sekaligus
- Tanpa dependensi eksternal

## Menjalankan

```bash
python lyric_typewriter.py
```

## Stack

- Python 3 (stdlib: `sys`, `time`)
