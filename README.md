# Perahu dari Pintu — Cerita Pendek Terbaik untuk Animasi AI

Entry for the make.fun bounty
`u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6`
("Cerita Pendek Terbaik untuk Animasi AI", $2, 1st place only).

## What it does

`main.py` writes one short story to `/output/entry.txt` — 770 characters,
inside the 1–1000 character gate. The story is shipped as `story.txt`
(the source of truth); the same text is embedded in `main.py` as a fallback.

## The story

> Banjir datang setiap tahun ke kampung Bimo, dan setiap tahun air mengambil
> satu rumah. Tahun ini Bimo, sembilan tahun, mengumpulkan pintu-pintu rumah
> yang ditinggalkan: pintu biru Bu RT, pintu merah rumah kosong di ujung gang,
> pintu kayu jati yang beratnya dua kali tubuhnya. Ia mengikatnya dengan tali
> rafia menjadi rakit. Ketika air naik setinggi dada, Bimo mendayung dari
> rumah ke rumah, mengangkut nenek, kucing, dan satu karung beras. Di rumah
> terakhir, hanya tersisa satu pintu — pintu rumahnya sendiri. Bimo menatap
> ayahnya. Ayah mengangguk dan melepas engsel terakhir. "Rumah bisa dibangun
> lagi," katanya. "Tapi tetangga cuma sekali." Rakit itu mengapung, penuh
> orang, dan di atas air yang menelan kampung, pintu-pintu yang dulu menutup
> rumah kini menjadi rumah.

## How it was chosen

Ten candidate stories (Indonesian and English) were drafted and played in a
proxy-judge tournament (pairwise, both orders, scored like the real judge:
winner 0.5 + margin/10). "Perahu dari Pintu" won the round-robin among the
five round-1 winners and the final against the runner-up "The Fog Keeper",
then was lightly polished (7 characters changed, same plot and ending).

## Run it

```sh
python3 main.py   # writes /output/entry.txt (770 chars, UTF-8)
```

## License

MIT — see `LICENSE`.
