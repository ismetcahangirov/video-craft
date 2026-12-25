# marq.now: "we don't just code" kinetic typography reel
Mənbə: https://www.instagram.com/reel/De9F95tu1vT/ · 1080×1920, 30 fps, 9.4 s (282 kadr) · analiz: 2026-12-25
Lokal fayl: `<iş-qovluğu>/De9F95tu1vT/` (ölçmə kadrları `crops/`)
İstifadəçinin qeydi: yoxdur (bir neçə referans linki içində göndərilib).

## Bir cümlə ilə nə işləyir
Hər kəsimdə bir söz və fonun tam tərsinə çevrilməsi (krem ↔ tünd navy), kəsimlər 22 kadrdan 7 kadra qədər sürətlənir və musiqinin onset-lərinə düşür.

## 1. Format və quruluş (ölçülən)
- 9:16, 23 səhnə, 22 hard cut. Səhnə uzunluğu (kadr): 22,20,18,16,15,14,14,12,11,13,11,11,10,10,10,9,9,9,7,9,8,9,15. Orta 12.3 kadr (0.41 s).
- Hissələr: 0–2.53 hook "we / we don't / just / just code"; 2.53–4.73 "we / build / websites / brands / impact"; 4.73–7.80 dəyər sözləri "trust speed precision growth sales design experiences clarity results"; 7.80–8.90 kulminasiya "launch." (hərflərlə yığılır); 8.90–9.40 loqo "marq⌟" və boş fon.
- Hook: ilk 2.5 s-də gözləntiyə zidd cümlə ("sadəcə kod yazmırıq").
- Loop: son 6 kadr (276–281) boş krem fondur, ilk kadr krem fonda blur-dan açılan "we". Tikiş görünmür.
- CTA ekranda yoxdur, yalnız caption-da (DM sözü).
- Safe-zone: mətn mərkəzdə (y 630–1220 px arası), üst və alt UI zonaları boşdur. "websites" girişdə eni 94%-ə çatır.

## 2. Şrift və tipoqrafika
- Ailə: **Outfit Bold (700)**, tracking təxminən -5%. Bu ölçmə ilə uyğunlaşdırmadır, mənbədə göstərilməyib: render-overlay IoU "brands" 0.93, "precision" 0.94, "launch." 0.97. Loqo eyni ailəyə oxşayır.
- **Outfit-də `ə Ə` yoxdur.** Azərbaycan mətni üçün yoxlanmış alternativlər (ə, ğ, ı, İ var): League Spartan, Lexend, Plus Jakarta Sans. Görünüşcə ən yaxını League Spartan-dır (bu təxmindir, overlay ilə yoxlanmayıb).
- Hamısı kiçik hərf. Grotesk, geometric, tək-mərtəbəli `a`.
- Ölçü (1080 px enində font-size): əsas sözlər 218–231 px (eni 20%-i qədər); "experiences" 168 px (sığsın deyə kiçildilib, eni 78.6%); "just" 180 px; "code" 422 px (just-dan 2.35 dəfə, eni 81%); "we don't" 246 px; loqo eni 79%.
- Mərkəzləşdirmə: ink bbox mərkəzi x≈545, y≈958–987 (kadr ortası). Baseline ≈ y 1043 (54%).

## 3. Mətn effektləri
- Fill düzdür. Stroke, kölgə, glow, gradient, 3D yoxdur.
- "just code": "code" "just"-un ÜSTÜNƏ çəkilib (boşluq və ya outline yoxdur), "j"-nin quyruğu və hərflərin altı gizlənir. Rəng kontrastı (krem / qızılı) oxunuşu saxlayır.
- "we, don't": iki sətir iç-içə, sətirlər arası çox sıxdır; "we,"-nin vergülü "don't"-un apostrofuna dəyib tək zəncir forma yaradır (ligature effekti).
- "websites": `i` nöqtəsiz yazılıb, nöqtə ayrıca qızılı dairədir və yuxarıdan düşür.

## 4. Tekstura və səth
- Grain yoxdur (eyni səhnənin kadrları arasında fon fərqi 0.0–0.13/255). Vinyet, light leak, hissəcik, chromatic aberration yoxdur.
- Fon statik iki radial gradient-dir, halqalar (banding) böyüdəndə görünür.

## 5. Animasiya və motion (ölçülən)
- **Standart giriş** (brands, impact, trust, speed, precision, growth, sales, design, experiences, clarity, results): miqyas ≈1.19 → 1.0, hər kadrda qalıq ×0.67 (expo-out): 1.19, 1.12, 1.083, 1.056, 1.038, 1.025, 1.016, 1.010, 1.007, 1.004, 1.0. İlk 2 kadr blur (1-ci güclü, 2-ci zəif, 3-cü kəskin). Opacity fade yoxdur.
- "we" (0.00): 2 kadr blur, sonra xətti kiçilmə (eni 320→287 px, 18 kadr, təxminən -0.6%/kadr); son 3 kadrda 8 px yuxarı qalxır.
- "we don't" (0.73): blur yoxdur, 26 px yuxarı sürüşür, ease-out, 19 kadr.
- "just" (1.40): 2 kadr blur, soldan sağa sürüşür, cx 395→480 (7.9% W), ease-out: addımlar 14,13,11,9,7,6,5,4,… px; miqyas sabit.
- "code" (2.00): yalnız "code" 2 kadr blur ilə girir, "just" kəskin qalır; "code" 19 px yuxarı oturur.
- "we" (2.53): kiçikdən böyüyən pop, miqyas 0.54 → 1.0 (152, 228, 248, 256, 262, 266, …, 283 px), 2-ci kadrda artıq 0.81.
- "build" (3.03): liquid/turbulence distortion 5 kadrda sönür (91 güclü, 92 orta, 93–94 zəif, 96 təmiz), paralel miqyas ≈1.2 → 1.0.
- "websites" (3.50): söz 1.2 → 1.0 kiçilir; qızılı nöqtə (diametr 42→35 px, söz ilə birgə) sözün lokal koordinatında ≈190 px yuxarıdan 3 kadrda düşür (addımlar 76, 64, 51 px), 4-cü kadrda dayanır, overshoot yoxdur.
- "la → laun. → launc → launch." (7.80–8.90): chunk-chunk typewriter, hər mərhələ 7/9/8/9 kadr, hər dəfə yenidən mərkəzlənir, hər mərhələdə fon inversiyası. "la" zoom ilə girir, qalanları demək olar statikdir. Nöqtə "laun."-da var, "launc"-da yox, "launch."-da qayıdır.
- Loqo (8.90): 7 kadr tam statik (267–273), sonra 2 kadr liquid warp + directional blur (274–275), 276-da yoxa çıxır.
- Motion blur yalnız warp kadrlarında görünür. Spring/overshoot yoxdur.

## 6. Keçidlər
- 22 keçidin hamısı hard cut + fon inversiyası (cüt səhnələr krem, tək səhnələr navy, heç pozulmur). Dissolve, whip, flash yoxdur.
- Keçidi yumşaldan şey yeni sözün 2 kadrlıq blur-u və ya miqyas yerişidir.
- Match cut 1.97→2.00: "just" eyni yerdə və ölçüdə qalır, yalnız rəngi tərsinə çevrilir, altına "code" gəlir. 0.70→0.73: "we" yuxarı qalxıb iki sətrin üstü olur.
- 3.00→3.03 və 8.90→9.17: liquid distortion giriş/çıxış kimi (videonun ortasında və sonunda).

## 7. Kamera və kadr
Kamera yoxdur, düz 2D. Plan, rakurs, lens, DOF tətbiq olunmur. Kompozisiya mərkəz + böyük negative space. `report.json`-dakı zoom rəqəmləri əslində mətnin miqyas animasiyasıdır.

## 8. Rəng və işıq (ölçülən, video sıxılması ±2)
| rol | hex |
|---|---|
| krem fon əsas | #e9e5d9 |
| krem, sağ-üst işıq | #f8f3ee |
| krem, sol-alt qum | #ddd0b8 |
| navy fon əsas | #0c1d2e |
| navy, sağ-üst işıq | #30363a |
| navy, sol-alt | #040d19 |
| tünd mətn | #101217 |
| açıq mətn | #f1ede4 |
| qızılı (navy üstündə, "code") | #caa361 |
| qızılı (krem üstündə, nöqtə/loqo) | #a8803a |

Qızılı yalnız 3 yerdə: "code", "websites" nöqtəsi, loqo işarəsi.
Gradient mərkəzləri (təxmin): işıq ≈ (1000, 60) radius ≈ 500 px; alt ≈ (70, 1800) radius ≈ 900 px.

## 9. Səs (yalnız ölçülən; eşidilməyib)
- -14.0 LUFS, true peak -0.9 dBTP.
- Onset-lər (s): 0.07, 0.70, 1.35, 1.93, 2.46, 2.97, 3.46, 3.90, 4.34, 4.74, 5.13, 5.50, 5.85, 6.22, 6.57, 6.90, 7.20, 7.50, 7.59, 7.80, 8.10, 8.38, 8.66, 8.94, 9.20.
- İntervallar 0.65 s-dən 0.26–0.30 s-ə qısalır. BPM göstəricisi (103) bu sürətlənməyə görə mənalı deyil.
- Kəsimlərin 100%-i onset üzərindədir (fərq ≤ 2 kadr). Loqonun yoxa çıxması (f276) 9.20 onset-inə düşür.
- Spektroqramda təkrarlanan geniş zolaqlı bloklar getdikcə sıxlaşır; uzun sükut yoxdur.
- Nitq yoxdur (Whisper-in "Thank you for watching" nəticəsi uydurmadır).

## 10. Hazırlanma ehtimalı
2D motion graphics (After Effects və ya veb/kod əsaslı; təxmin). AI video izi yoxdur. Python/PIL+numpy və ya HTML+Playwright ilə tam edilə bilər.

## Səhnələr
| # | kadr (vaxt) | fon | mətn | motion | çıxış |
|---|---|---|---|---|---|
| 0 | 0–21 (0.00) | krem | we | blur-in, xətti kiçilmə | cut |
| 1 | 22–41 (0.73) | navy | we, / don't | yuxarı sürüşmə | cut |
| 2 | 42–59 (1.40) | krem | just | blur-in, sağa sürüşmə | match cut |
| 3 | 60–75 (2.00) | navy | just + code (qızılı) | code blur-in | cut |
| 4 | 76–90 (2.53) | krem | we | scale pop 0.54→1 | cut |
| 5 | 91–104 (3.03) | navy | build | liquid-in + zoom | cut |
| 6 | 105–118 (3.50) | krem | websites + qızılı nöqtə | zoom + düşən nöqtə | cut |
| 7 | 119–130 (3.97) | navy | brands | standart giriş | cut |
| 8 | 131–141 (4.37) | krem | impact | standart | cut |
| 9 | 142–154 (4.73) | navy | trust | standart | cut |
| 10 | 155–165 (5.17) | krem | speed | standart | cut |
| 11 | 166–176 (5.53) | navy | precision | standart | cut |
| 12 | 177–186 (5.90) | krem | growth | standart | cut |
| 13 | 187–196 (6.23) | navy | sales | standart | cut |
| 14 | 197–206 (6.57) | krem | design | standart | cut |
| 15 | 207–215 (6.90) | navy | experiences | standart | cut |
| 16 | 216–224 (7.20) | krem | clarity | standart | cut |
| 17 | 225–233 (7.50) | navy | results | standart | cut |
| 18 | 234–240 (7.80) | krem | la | zoom | cut |
| 19 | 241–249 (8.03) | navy | laun. | yüngül kiçilmə | cut |
| 20 | 250–257 (8.33) | krem | launc | statik | cut |
| 21 | 258–266 (8.60) | navy | launch. | statik | cut |
| 22 | 267–281 (8.90) | krem | marq⌟ | hold, liquid-out, boş | loop |

## Ümumi sistem
Bir ailə, bir çəki, hamısı kiçik hərf; iki fon + bir vurğu rəngi; hər beat = bir söz = bir inversiya; sürətlənən montaj; vurğu anları (code, build, websites, launch) standart girişdən fərqlənir.

## Kitabxanaya əlavə olunanlar
Koordinatora qaytarılıb (bu analizdə `library/` dəyişdirilməyib).

## Əminliksiz / soruşulmalı
- Outfit ölçmə uyğunluğudur, müəllif təsdiqi yoxdur.
- Liquid warp-ın hansı alət/plugin olduğu məlum deyil (turbulent displace-ə oxşayır).
- Musiqinin janrı/əhvalı və kəsimlərdəki səsin tembri: istifadəçidən soruşulmalı.
