# Analiz siyahısı

Hər bənd doldurulur və ya "yoxdur". Vaxtlar saniyə + kadr, ölçülər kadr eninin/hündürlüyünün %-i.

## İstehsal üsulu
- [ ] Hər səhnə necə hazırlanıb: çəkiliş / 2D motion / Blender tipli 3D / three.js, CSS 3D / AI video model. Əlamətlər (AI: forma sürüşməsi, mətn pozulması, davamlılıq; real-time 3D: sərt kölgə, aliasing). Mənbə demirsə "ehtimal".
- [ ] AI video ehtimalıdırsa: təxmini prompt (subyekt, kamera hərəkəti, işıq, lens) və klip uzunluğu.

## 1. Format və quruluş
nisbət, ölçü, fps, uzunluq; hook (ilk 3 s: nə tutur); hissələr; səhnə sayı və orta uzunluğu; temp dəyişməsi; kulminasiya; son kart/CTA; loop edirmi; platforma safe-zone.

## 2. Şrift və tipoqrafika (hər mətn növü ayrıca)
sinif (grotesk, serif, script, display); ehtimal olunan ailə + pulsuz alternativ (Azərbaycan `ə ğ ı ö ü ç ş` dəstəyi); çəki, en (condensed/expanded), italic; hərf hündürlüyü (%); tracking, sətir arası; böyük/kiçik hərf; ierarxiya (sözlər arası ölçü nisbəti); düzləndirmə və yer; rəng.

## 3. Mətn effektləri
fill (düz, gradient + istiqamət, şəkil/video dolğu); stroke (qalınlıq, neçə qat); kölgə (ofset, blur, rəng); glow/bloom; 3D extrude, perspektiv; knockout/maska; obyektin arxasında/önündə; hərəkət izlənməsi (tracking) ilə yapışma; highlight qutusu, altxətt, karaoke.

## 4. Tekstura və səth
grain (ölçü, güc, hərəkətli/sabit); kağız, metal, neon, şüşə, parça; halftone; scanline, VHS, chromatic aberration; light leak, toz, hissəcik; vinyet; blend rejimi (ehtimal).

## 5. Animasiya və motion (hər element)
giriş / dayanma / çıxış; xassə (mövqe, miqyas, fırlanma, opacity, blur, maska, hərf-hərf/söz-söz); müddət kadrla; easing (kadrlar üzrə mövqedən: linear, ease-out, spring + overshoot %); stagger intervalı; motion blur; anticipation; ikinci dərəcəli hərəkət; fonla parallax; boş vaxtda nə tərpənir.

## 6. Keçidlər (hər biri)
tip (hard cut, dissolve, whip, zoom-through, mask/obyekt wipe, match cut, flash, glitch, morph, speed ramp); müddət kadrla; istiqamət; A-nın son, B-nin ilk kadrında nə baş verir; nəyi birləşdirir (forma, hərəkət, rəng); səslə sinxron.

## 7. Kamera və kadr
plan (extreme wide … macro); rakurs (eye, low, high, bird, worm, dutch, POV, OTS); hərəkət (static, pan, tilt, dolly in/out, truck, crane, orbit, handheld, FPV, zoom, dolly-zoom); lens təəssüratı (mm, ehtimal), DOF, rack focus; kompozisiya (üçdəbir, mərkəz, simmetriya, leading lines, negative space); ekran istiqaməti; obyektlərin ölçü nisbəti.

## 8. Rəng və işıq
palitra (hex + pay); grade (kontrast, qara səviyyə, temperatur, teal-orange və s.); işıq istiqaməti, sərtliyi, praktik mənbələr; səhnələr arası rəng keçidi.

## 9. Səs (ölçülən)
LUFS, true peak; BPM; kəsimlərin zərbəyə düşmə %-i; SFX anları (onset + ekrandakı hadisə); sükut; drop/riser (spektroqramdan); nitq: tempi, subtitr ilə sinxron.

## 10. Hazırlanma ehtimalı
canlı çəkiliş / 3D / AI video / 2D motion / screen capture; AI izləri; ehtimal olunan alətlər; bizim stack-də necə edilər; nə edilə bilmir.

---
## Mənbə faylının şablonu (`sources/<mövzu>-<nə-öyrədir>-<ID>.md`)
```markdown
# <ad>
Mənbə: <url/fayl> · <w>×<h>, <fps> fps, <s> s · analiz: <tarix>
İstifadəçinin qeydi: <nə xoşuna gəlib, deyilibsə>

## Bir cümlə ilə nə işləyir
## Səhnələr
| # | vaxt | plan/rakurs/kamera | mətn + şrift + effekt | motion | keçid (çıxış) | rəng | səs hadisəsi |
## Ümumi sistem (şrift, palitra, ritm, təkrarlanan motivlər)
## Kitabxanaya əlavə olunanlar
## Əminliksiz / soruşulmalı
```

## Texnika qeydinin şablonu (`library/*.md`)
```markdown
### <texnikanın adı>
Status: müşahidə | sınanıb · Mənbə: [sources/...] <vaxt>
Görünüş: ...
Ölçülər: müddət (kadr), easing, ölçü/rəng
Resept: <kod və ya addımlar; sınaq klipinin yolu>
Nə vaxt işlət / işlətmə:
```
