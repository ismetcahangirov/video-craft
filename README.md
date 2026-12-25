# video-craft

Claude Code üçün video hazırlama skill-i. Referans videolar kadr-kadr parçalanır (şrift, mətn effekti, motion, keçid, kamera, rəng, səs, quruluş) və təkrar istehsal oluna bilən texnika kitabxanasına yazılır. Yeni video bu kitabxanadan qurulur.

*A Claude Code skill that dissects reference videos frame by frame into a technique library and builds new videos from it. Notes are in Azerbaijani.*

## Quruluş
| yol | nə var |
|---|---|
| `SKILL.md` | iş axını: mənbədən öyrənmək və video hazırlamaq |
| `references/index.md` | analiz olunmuş mənbələrin indeksi |
| `references/library/` | texnikalar (status: müşahidə / sınanıb) |
| `references/sources/` | hər mənbənin səhnə-səhnə qeydi |
| `themes/` | janr üzrə alt-skill-lər |
| `scripts/dissect.py` | video analizi (kəsim, kamera, palitra, səs səviyyəsi, BPM, nitq) |
| `scripts/recipes.py` | sınaqdan keçmiş effektlər |

## Quraşdırma
```bash
git clone https://github.com/ismetcahangirov/video-craft ~/.claude/skills/video-craft
pip install pillow numpy opencv-python librosa faster-whisper imageio-ffmpeg yt-dlp
```

## Qayda
Referans üslubdur, kopya deyil. Repoda video, kadr və ya üçüncü tərəf materialı yoxdur; yalnız öz analiz qeydlərimiz və mənbə linkləri.
