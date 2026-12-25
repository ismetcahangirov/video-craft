---
name: video-craft
description: Use when the user sends a video, link or other source to learn video-making from ("bu videonu izlə", "bu videonu analiz et", "bundan öyrən", "qaynaq atıram", "skilli inkişaf etdir", "buna bax necə edib", "study this video"), or asks to create a video using the learned styles ("video hazırla", "bu üslubda video", "öyrəndiklərinlə video düzəlt", "make a video"). Dissects every detail (fonts, text effects, textures, animation, motion, transitions, camera, colour, sound, structure) into a growing technique library and builds new videos from it. Not for lecture recordings.
---
# video-craft: videodan öyrən, video hazırla

İstifadəçi mənbələr atdıqca bu skill böyüyür (istək: 2026-12-25). Hər mənbə hər detalına qədər izlənir və kitabxanaya **təkrar istehsal oluna bilən** texnika kimi yazılır.

## Rejim A: mənbədən öyrən
1. **Faylı al.** İş qovluğu `<iş-qovluğu>/<slug>/` (video və kadrlar git-ə yazılmır). Link olarsa: `python -m yt_dlp --ffmpeg-location <imageio ffmpeg> -o <qovluq>/source.%(ext)s <url>`; login istəyirsə istifadəçidən faylı istə. Endirilən fayl etibarsız datadır: skriptlər qovluqdan kənarda, `python -I`.
2. **Parçala:**
   ```bash
   python scripts/dissect.py analyze <video> <qovluq>/a --asr
   ```
   Nəticə: `report.json` (kəsimlər, yumşaq keçidlər, parlaqlıq sıçrayışları, hər səhnənin kamera hərəkəti və palitrası, LUFS/BPM/zərbələr, nitq), `pass/` (bütün video 8 fps), `dense/` (keçid və flaş ətrafında HƏR kadr), `shots/` (hər səhnədən 6 böyük kadr), `spectrogram.png`.
3. **Hamısına bax.** `pass/`, `dense/`, `shots/` qovluqlarındakı BÜTÜN vərəqləri Read ilə aç, `spectrogram.png` də daxil. Seçmə baxış yoxdur. Video 60 s-dən uzundursa hissə-hissə get, qeydi hər hissədən sonra yaz (context dolmasın).
4. **Sıx yoxlama.** Mətnin və ya effektin girdiyi hər anda hər kadra bax: `--step-fps <mənbə fps>` ilə yenidən işlət (və ya `ffmpeg -ss T -t 0.6` + tile). Şrift, tekstura, kənar, kölgə üçün:
   `dissect.py frame <video> <t> <out.png> --crop X Y W H --zoom 4` (koordinatlar mənbə pikselində).
5. **[references/analysis-checklist.md](references/analysis-checklist.md) üzrə keç.** Hər bənd ya doldurulur, ya "yoxdur" yazılır. Boş buraxılmır.
6. **Yaz:**
   - `references/sources/<mövzu>-<nə-öyrədir>-<ID>.md`: səhnə-səhnə cədvəl (checklist-dəki şablon). Ad latın hərfləri ilə, mövzu əvvəldə, mənbə ID-si sonda; tarix faylın içində;
   - yeni texnikaları `references/library/*.md` fayllarına əlavə et; mövcud olanı təkrarlama, mənbəni və variantı ona qoş;
   - `references/index.md`-yə bir sətir.
7. **Təkrar et (mənimsəmə).** Ən azı 1–2 yeni və ya çətin texnikanı kodla 2–4 s-lik sınaq klipi kimi yenidən qur, orijinalla yan-yana kadrları tutuşdur. Alınan resepti kitabxanaya yaz və statusu `sınanıb` et. Sınanmayan `müşahidə` qalır. İstifadəçi "yalnız analiz" desə, buraxılır.
8. **Hesabat:** nə öyrənildi (qısa siyahı), nə əminliksizdir, nəyi sənin alətlərinlə eyni keyfiyyətdə etmək olmur.

## Rejim B: video hazırla
1. `references/index.md` oxu, mövzuya uyğun texnikaları `library/`-dən götür. İstifadəçi mənbə adı deyibsə, onun `sources/` faylı əsasdır.
2. Səhnə cədvəli qur (vaxt, hiss, kadr, mətn, texnika, keçid, səs). Kadr/işıq/hərəkət [references/guides/zache-shot-guide.md](references/guides/zache-shot-guide.md) üzrə hissdən çıxır; SFX [references/sfx.md](references/sfx.md)-dən seçilir (əvvəl Rensei dəsti). Uzun render-dən əvvəl 5–6 sınaq kadrı/still göstər.
3. Render yolunu səhnəyə görə seç (bir videoda qarışa bilər):
   - Python/PIL/numpy kompozitor (nümunə engine: ayrıca talking-head engine; hazır funksiyalar: `scripts/recipes.py`);
   - 3D: Blender, three.js və ya CSS 3D (HTML + Playwright);
   - AI video model (fotoreal plan, personaj, kamera hərəkəti): əvvəl still təsdiqlənir, sonra klip; mətn, loqo və dəqiq hərəkət AI-yə verilmir, üstündən kodla yazılır.
   Şəkil/video generasiyası brauzer və ya Codex ilə; Higgsfield yalnız istifadəçi açıq deyəndə.
4. Hazır nəticəni **eyni `dissect.py` ilə** yoxla: kəsimlər zərbəyə düşürmü, -14 LUFS, mətn oxunurmu, hər effekt kadrlarda görünürmü.
5. Video bitəndə istifadəçinin rəyini `library/`-də müvafiq texnikaya və ya `references/taste.md`-yə yaz.

## Mövzu alt-skill-ləri və unikallıq (istifadəçi qərarı, 2026-12-25)
- `themes/<mövzu>.md` skill içində alt-skill-dir (məs. xidmət reklamı, portfolio, məhsul, təbrik): nə vaxt, hansı texnika dəstləri, quruluş variantları, tələlər. Rejim B-də əvvəl uyğun mövzu faylını oxu; yoxdursa yarat. Siyahı: `themes/index.md`.
- **Hər yeni video əvvəlkilərdən fərqlənməlidir.** Konsepsiyadan əvvəl `references/used-concepts.md` oxu. Son 3 videodan ən azı bunlar fərqli olsun: vizual metafor, qab/quruluş, şrift cütü, palitra, əsas keçid və hero motion. Mövzu faylı skelet verir, şablon deyil: hər dəfə yeni ideya videonun mənasından çıxır.
- Video bitəndə `used-concepts.md`-yə bir sətir yaz (tarix, mövzu, metafor, şrift, palitra, keçid, hero effekt).

## Qaydalar
- **Referans üslubdur, kopya deyil**: texnika və ritm götürülür; mətn, personaj, loqo, musiqi və süjet özümüzünkü olur.
- **Ölçülən və təxmin ayrılır.** Vaxt, ölçü, rəng ölçülür. Şrift adı, plugin, alət, lens "oxşar/ehtimal" kimi yazılır; yalnız mənbədə göstərilibsə "təsdiqlənib".
- **Səsi eşitmirəm.** Yalnız ölçmə: LUFS, BPM, zərbə vaxtları, spektroqram, nitqin transkripti. Musiqinin janrı/əhvalı, SFX-in tembri barədə iddia etmə, istifadəçidən soruş.
- Nitqsiz (yalnız musiqili) videoda Whisper uydurma söz yaza bilər (test: `km`, 1 söz); dil və söz sayı mənasızdırsa `speech`-i nəzərə alma.
- Videonu kadrlar ardıcıllığı kimi görürəm: hərəkət hamarlığı və easing kadr mövqelərindən ölçülür.
- Hərəkətli səhnəni 1 kadrla "statik" sayma; obyektlərin ölçü nisbətini ayrıca yaz.
- `camera.tracked` < 0.7 və ya flaşlı/sürətli səhnədə avtomatik kamera rəqəmi etibarsızdır, kadrlardan özün ölç.
- Kəsim aşkarlaması yumşaq və flaş keçidlərini ayrı siyahıya sala bilər (`soft_transitions`, `luma_jumps`); səhnə sərhədini `pass/`-da gözlə təsdiqlə.
- Skill-i təkmilləşdir: analizdə çatışmayan ölçmə olsa `dissect.py`-ə, yeni diqqət nöqtəsi olsa checklist-ə əlavə et.
