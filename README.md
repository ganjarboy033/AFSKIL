# Kruzen Prompt Fusion v3.0 (`kruzen-prompt-fusion-v3`)

**Ultimate 26-Slash AI Prompt Studio, 40-Preset Library, 10-Studio Room Pack, Voice/Silent Audio Switcher & Algorithmic Fusion Engine** (by **DEV BAGJA / KruzenLab** — `bagja.dev`).

## Fitur Baru di v3.0
1. **Algoritma Kalkulasi & Randomizer Fusion (`fusion/fusion_engine.py` + `/random`)**:
   - Menghitung otomatis total kombinasi unik lintas modul (`7 mode model/muka × 10 studio × 8 gerakan/pose × 8 gerakan kamera × 6 mode JJ × 6 mode audio × 4 pencahayaan = 26.880 kombinasi unik`).
   - **Auto Conflict-Resolution**: Mencegah bentrok logika secara otomatis (misal `/faceless` tidak akan digabung dengan `tersenyum`, dan kombinasi `orbit` + `JJ berat` otomatis diberi panduan *post-edit* agar kain baju tidak meleleh).
2. **40 Preset Siap Pakai (`/preset P01` – `/preset P40`)**:
   - Tinggal panggil nomor preset (`P01` sampai `P40`) untuk langsung dapat *prompt* lengkap tanpa perlu merangkai satu per satu.
3. **10 Pilihan Ruangan Studio Estetik (`/studio 01` – `/studio 10`)**:
   - `01_karpet_bulu_cream`, `02_korea_minimalist`, `03_kamar_estetik`, `04_streetwear_loft`, `05_kafe_aesthetic`, `06_walk_in_closet`, `07_rooftop_golden_hour`, `08_taman_bunga_soft`, `09_neon_cyber_studio`, `10_vintage_wood_gallery`.
4. **Mode Suara (`/voice`) & Mode Non-Suara (`/silent`)**:
   - **Mode Suara**: `review_jujur`, `racun_energetic`, `soft_aesthetic`, `lip_sync` (bicara langsung ke kamera).
   - **Mode Non-Suara**: `mute` (100% visual tanpa suara buat diisi musik viral TikTok) atau `asmr` (suara gesekan kain halus tanpa ngomong).

## Cara Pakai Cepat
- **Tampilkan Semua Menu**: `/fusion-hub`
- **Pakai Preset Jadi**: `/preset P01 gamis ceruty sage dari screenshot`
- **Acak Otomatis Pakai Algoritma**: `/random 3 variasi kemeja linen putih, mode non-suara`
- **Gabung Manual + Mode Suara**: `/faceswap + /studio 01_karpet_bulu_cream + /action melambai_tersenyum + /camera follow + /jj tipis + /voice review_jujur`
