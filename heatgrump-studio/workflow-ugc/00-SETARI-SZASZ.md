# ÎNLOCUIT (12 dec 2026): modelul video e acum **Happy Wan** (`happy_wan`, mode generate, 720p, 9:16, doar image_references, ≈2 cr/s; teste noi la 480p).
# Sursa corectă: `workflow-ugc/METODA-NOASTRA.md` §2/§2b și `docs/03-rules.md` (12 dec). Mai jos e doar istoric.

# Setări Szasz pentru workflow-ul UGC (10 dec 2026) — au prioritate peste restul kitului

- **Video: Seedance 2.0** (`model: seedance_2_0`), NU Seedance 2.5.
  - Parametri: `mode: "std"`, `resolution: "720p"`, `aspect_ratio: "9:16"`, `generate_audio: true`.
  - Seedance 2.0 nu are `omni_reference`: referințele se dau direct în `medias` cu rolurile
    `image_references` (max 9 imagini în total, inclusiv start/end), `start_image`, `end_image`,
    `video_references` (2–15 s, max 3), `audio_references`. În prompt: @Image1, @Image2...
  - Durată 4–15 s.
- **Rezoluție: 720p** pentru teste ȘI pentru varianta de lucru. Upscale doar pe montajul final aprobat.
- **Cost (cotat 10 dec):** Seedance 2.0, 5 s, 720p, std = **22,5 credite** (~4,5 cr/s).
  Hook de 5 s ≈ 22,5 cr; clip de 8 s ≈ 36 cr; clip de 14 s ≈ 63 cr. Se verifică mereu cu `estimate_video_cost`.
- Imagini: GPT Image 2.6 (`gpt_image_2_6`), cum scrie în kit.
- Restul regulilor din kit (`reguli/`, `sabloane/`, `exemple/`) rămân valabile.
  Unde kitul zice „Seedance 2.5 / omni_reference / 35 cr”, se citește „Seedance 2.0 / std / 22,5 cr”.
