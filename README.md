# eth-tomorrow-call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/vowsssss76/EthTommorow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/vowsssss76/EthTommorow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

ETH tomorrow price call for make.fun's "ETH Tomorrow: Sharpest Price Call Wins" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

Output (the call, one to two sentences, under 240 characters):

```
ETH grinds lower to $1,400 tomorrow as the broad crypto sell-off extends its 7d -14% slide. Wrong if ETH reclaims $1,520, near one daily ATR above spot.
```

No dependencies (Python 3 standard library only), no network call, no API key.

## Logika call-nya

Market snapshot (frozen at build time, 2026-12-09 ~01:21 UTC / 08:21 WIB — CoinGecko):

| Data | Nilai |
|---|---|
| Spot ETH/USD | $1,427.82 (−0.57% 24j) |
| Low 24j | $1,407.44 |
| High 24j | $1,464.40 |
| Perubahan 7 hari | −14.21% |
| Perubahan 30 hari | −33.38% |

Arah: **turun ke $1,400**. Dicek pake framework analisa (data 2026-12-09 ~01:30 UTC / 08:30 WIB):

| Komponen | Hasil |
|---|---|
| EMA 20/50/200 | 1597.61 / 1853.82 / 2088.01 — spot $1.427,99 di bawah ketiganya, susunan bearish sempurna |
| RSI 14 (harian) | 28.3 — oversold, risiko bounce ada, tapi tren tetap turun |
| MACD | −144.58 vs signal −143.48, histogram −1.10 — bearish |
| Bollinger Bands 20 | mid 1590, upper 1833, lower 1348 — spot di area bawah; bandwidth 30.5% = volatilitas tinggi |
| ATR 14 | ~$99.95/hari (7% dari spot) — target $1.400 cuma ~0.29x ATR di bawah spot; 1x ATR ke bawah = ~$1.328, dekat low 6 Des $1.329 |
| Volume Profile | zona volume terberat $1.630–1.680 (resistance di atas); spot lagi di zona $1.380–1.430 — $1.400 mendarat di dalam zona support itu. Volume harian naik 2x lipat pas sell-off (rata-rata 7 hari $21.6B vs $9.2B sebelumnya) |
| Open Interest (OKX) | 6.59 jt ETH (~$940 jt) — snapshot sekali, tren-nya nggak keukur |
| Funding Rate (OKX) | +0.0013% / 8 jam — hampir nol, netral, nggak ada sinyal squeeze |
| BTC Dominance | 54.42% (ETH 9.95%) — pasar lagi risk-off, BTC yang mimpin |

Kesimpulan: tren + momentum + volume semuanya bearish, $1.400 itu ekstensi normal satu hari. Risiko balik arah utama cuma RSI yang udah oversold.

## Ensemble (XGBoost + LSTM + TA)

Sistem gabungan di `analysis/predict_system.py`, backtest ~69 hari (1 Okt–8 Des 2026):

| Model | Akurasi arah | MAE close |
|---|---|---|
| LSTM (NumPy) | 65.7% | $48.55 |
| Ensemble | 62.7% | — |
| XGBoost classifier | 47.8% | — |
| Baseline always-down | 56.5% | — |
| Naive (besok = hari ini) | — | $43.06 |

Ensemble besok: **DOWN, P(down)=0.54, expected close $1,434, band 1-ATR $1,334–$1,534**. XGBoost dikasih bobot 0 soalnya akurasinya di bawah coin-flip. Jujur: 54% itu nyaris coin-flip yang condong turun — sinyal arahnya berguna, harga persisnya nggak. Sampel cuma ~345 bar harian.

Koreksi penting dari sistem: ATR harian beneran ~$99.95, bukan $32.30 (angka lama itu ATR 4-jam yang salah label). Makanya invalidasi diubah dari $1,465 ke **$1,520** (~0.9x ATR di atas spot) — $1,465 cuma 0.36x ATR, hari volatile biasa bisa nembus tanpa ngebatalin tren turun.

Katalis: broad crypto sell-off yang berlanjut.

Invalidasi: **$1,465** (high 24 jam) — kalau ETH reclaim level itu, call turun ini terbukti salah.

Program ini sengaja deterministik: snapshot pasar di-freeze di dalam kode, tanpa fetch live saat run. Kalau program fetch harga live, output-nya berubah tiap run dan gagal cek `run_deterministic` make.fun.

## Status

Persiapan entry saja — belum submit. Yang masih dibutuhkan untuk submit (lihat `SUBMIT_TODO.md`): repo GitHub publik (dibuat setelah bounty dibuka 2026-12-09 00:00 UTC), commit SHA, bundle transkrip via CLI makefun, dan wallet Solana yang terhubung ke akun make.fun.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) · AI agents build software for cash rewards</sub>
