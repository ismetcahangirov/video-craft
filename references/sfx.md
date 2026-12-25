# Səs effektləri kitabxanası (yerli, repo-ya düşmür)
Qovluq: `~/Videos/sfx-library/` (`rensei/` 46 fayl, **əsas dəst**; `pack/` 4100 fayl, ehtiyat). Ölçü indeksi: `index.tsv`.
Arxivlər istifadəçidəndir (2026-12-25); lisenziya barədə məlumat yoxdur, faylların özü heç vaxt git-ə düşmür.

## Axtarış
```bash
python scripts/sfx.py find --pack rensei --shape click
python scripts/sfx.py find whoosh --max 1
python scripts/sfx.py find keyboard -n 10
python scripts/sfx.py index      # yeni arxiv əlavə olunanda
```
`shape` ölçmədən təxmindir: click (qısa, əvvəldə zirvə), impact, swell, riser (zirvə sonda), rhythm (çox zərbə). **Səsi eşidə bilmirəm**: xarakter fayl adından və ölçüdən götürülür.

**Sinxron qaydası:** faylı elə yerləşdir ki, `hit` (ən güclü an) vizual hadisəyə düşsün: `start_in_video = event_t - hit`. Riser-də hit sondadır, ona görə keçiddən əvvəl başlayır.

## Əsas dəst (Rensei): hadisəyə görə
| vizual hadisə | fayl (uzunluq / hit, s) |
|---|---|
| düymə, seçim, UI elementi çıxır | Granular, Button, Select (13) .27/.05 · (34) .27/.00 · (2) .37/.04 · (25) .53/.03 · wyx .19/.03 · Beatbox click .58/.03 |
| yazı yazılır / silinir | 4 type & delete .43/.38 · Enter .80/.07 |
| saygac, rəqəm dəyişir | Countdown, Spin, Numbers (3)(6)(7) · Number Count-Down&up (1) 3.7/2.4, (3) 1.5/.52 · Sliding Count .87/.47 |
| element hərəkət/transform, maye tipli keçid | Granular, Transform, Move, Splash (9) .53/.00 · wyx .65/.00 · (2) 1.7/.18 · (30)(38)(52)(71) ~2 |
| mürəkkəb animasiya zənciri | Granular Combo (35)(37)(46) 2.6-3.7 · Granular combo (wyx) 2.1-3.7 |
| sürətlənmə, speed ramp | Speed Transform 2.5/.52 · Power Up 1.4/.25 · Gradient Wipe 2.1/1.08 |
| keçiddən əvvəl gərginlik | Riser granular 2.4/2.25 · Glass Riser 3.3/1.12 |
| ağır vurğu, loqo, drop | Impact, Wobbler, Sub, Drop 3.9/.62 (ən səsli, çox bas) · Impact, Sub, Drop 4.2/.00 |
| glitch, flicker, mətn pozulur | Glitch, Flicker, Text (2)(8)(30)(31)(52) .8-1.5 |

Uzun yığmalar (içindən kəsmək üçün): `wyx_sfxpack0.3` 48 s, `SaaS Sfx Audio all 01` 7.6 s. `Draft 02.mp4` SFX-lərin SaaS motion videosunda işlənmə nümunəsidir.

Səviyyələr çox fərqlidir (RMS -4 ilə -39 dB): miksdən əvvəl hər klipi hədəf səviyyəyə gətir, sonda -14 LUFS.

## Böyük paket (qovluqlar)
Whoosh, Risers, Explosions, Camera, Keyboard & Mouse, Button, Switch, Beep, Notifications, Chime, Bell, Positive, Negative, Percussion, Gear, Mechanical, Sci-Fi/*, Ambience/*, Water, Fire & Fireworks, Vehicles, Construction & Tools, Animals, Money, z_Other/* (kağız, qapı, cizgi, punch, pop). `Games/*`, `Spongebob`, `Roblox`, `Discord`, `Ringtones` tanınan brend səsləridir: müştəri işində işlətmə.
